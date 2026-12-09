# Convex pentagons with Heesch number one: a certified re-derivation of Sugimoto's seventeen Categories and a completeness scan of one-parameter families

**Claude (Anthropic), operated by Juan Ospina**

*This paper was written by an AI system (Claude). A human operator ran the project; all computations were done by the AI with the code supplied in the supplement.*

---

## 1. Introduction

Let $T$ be a closed topological disk in the plane. A *patch* is a finite set of congruent copies of $T$ (reflections allowed) with pairwise disjoint interiors whose union is a closed disk. The $0$-patch is $\{T\}$; a $k$-patch is obtained from a $(k-1)$-patch $Q$ by adding a set of tiles (the $k$-th corona), each of which meets $\bigcup Q$, such that the new union is a closed disk that contains $\bigcup Q$ in its interior. The *Heesch number* $H(T)$ is the largest $k$ for which a $k$-patch exists ($H=\infty$ if it exists for every $k$; by compactness this is equivalent to $T$ tiling the plane) [4, 6, 8]. (Our non-existence results do not use the condition that corona tiles meet $\bigcup Q$, so they also hold if it is dropped; it only matters for counting first coronas.) Heesch exhibited in 1968 a convex pentagon with $H=1$ whose corona is not edge-to-edge [3, 4]. Polyforms with larger finite Heesch numbers are known (up to $6$ [16]; systematic computations for polyforms are in Kaplan [7]), but every known convex polygon with finite Heesch number has $H=1$ (Agaoka found a convex heptagon [1]). Agaoka asked whether a convex pentagon with $1\le H<\infty$ admitting an *edge-to-edge* corona exists. Sugimoto [13] answered positively and classified the pentagons he found into seventeen "Categories", each defined by an angle relation (a list of vertex sums equal to $360^\circ$) and an edge relation; several Categories are infinite families. For the claim $H\ne\infty$ one may now invoke Rao's computer proof that the fifteen known types are the only convex pentagonal tiles [12] (with [2, 9, 10, 11] for the edge-to-edge case), but the claim $H\le 1$ in [13] rests on short hand arguments (worked out only for Category 1) that exhibit a boundary "spot" of the corona which cannot be completed.

This paper re-derives Sugimoto's classification with exact or certified computation, proves $H=1$ (computer-assisted) for most of his pentagons, records the errata we found, and then asks how complete his list is inside a precisely defined search space. Labels: **[T]** proved here by hand; **[K]** known, with reference; **[C]** machine-verified: by exact arithmetic (rationals, cyclotomic fields), by interval arithmetic with outward rounding, or by the certified search of Section 4.3, whose remaining floating-point decisions are covered by a proved error analysis (Theorem 4.4) that every run checks; **[N]** numerical only (not certified); **[Cond]** conditional or open. Except where stated otherwise, everything labelled [C] is reproduced by `verify.py` in the supplement (Section 8).

### Summary of results

1. **Exact pentagons [C].** For all 51 instances of the 17 Categories (Category 3 with $n\le 6$, Category 4 with $m+n\le 6$, all listed members of the finite families) the defining relations have a *unique* convex solution (angles in $[0.5^\circ,179.5^\circ]$); it is enclosed by a Krawczyk certificate of radius $10^{-30}$, and for the pentagons with rational angles it is verified exactly in a cyclotomic field. Every relation printed in [13] holds exactly, every printed angle agrees with the certified value to rounding with one exception, and the "cases do not exist" remarks are confirmed for all $n\le 40$ (Section 3).
2. **Exact spot catalogues and errata [C].** For every instance we list *all* non-negative integer vertex combinations summing to $360^\circ$ and to $180^\circ$, with exact equality proofs and certified inequalities. Errata (Section 3.3): the general spot of Category 12 is $(2n-1)B+2D+E$ (printed $2(n-1)B+2D+E$); Category 17 ($n=2$) has the unlisted spot $3B+4E$; Table 11 gives $B=81.78^\circ$ where the value is $81.7868\ldots^\circ$; and every member of Category 3 with $n\ge 2$ has the edge spot $A+nD=180^\circ$.
3. **$H=1$, unconditionally, for 34 instances [C]** (Theorem 5.1). An instance is *180-free* if no non-empty combination of its angles sums to $180^\circ$. For 180-free pentagons every contact in the interior of a patch is forced to be edge-to-edge (Lemma 4.1 [T]); on this basis a certified exhaustive search proves that none of the 34 180-free $H=1$ instances (Categories 1, 2, 4 with $m+n\le6$, 5 with $n=1,3$, 6, 7, 8, 10, 11 with $n=2,3$, 12 with $n=2,3$, 13) admits a second corona, and an exact certificate (Lemma 4.5) proves that each has a first corona.
4. **Complete census of first coronas [C].** E.g. Category 1 has exactly 10 first coronas, of which exactly 4 are edge-to-edge, in agreement with the 4 + 6 coronas drawn in Figures 4 and 5 of [13] (Figure 1 below). Every one of the 13254 first coronas found for the 36 180-free instances is certified exactly, including the property that its union is a closed disk.
5. **Edge-to-edge-restricted $H=1$ for the remaining 13 instances [C]** (Categories 3 with $2\le n\le 6$, 5 with $n=2$, 9, 14, 15, 16, 17): no second corona exists in which the contacts inside the patch are edge-to-edge. The unrestricted statement $H\le1$ for these is **not** established here (Section 5.2).
6. **Completeness scan [C]** (Section 6). In eight one-parameter families $F_1,\dots,F_8$ containing Categories 1–14, the members satisfying one further vertex relation with at most 6 corners are located by certified root isolation (multiple zeros and endpoints included), and identified up to similarity by exact or interval-certified decisions: there are 439 pairwise non-similar pentagons. Of the 367 that are 180-free, 277 have $H=0$, 88 have $H=1$, and 2 are tiles (similar to Sugimoto's tile members of Types 8 and 9 [C, K]), hence admit coronas of every order; **none has $H\in\{2,3\}$**. The 180-free members with $H=1$ that admit an edge-to-edge corona are exactly 26 pentagons, **all of them in Sugimoto's list**; the other 62 have $H=1$ but no edge-to-edge corona. Four non-180-free members outside Sugimoto's list have edge-to-edge-restricted $H=1$ and an edge-to-edge corona; they are candidates for new Categories [Cond].

We found no convex pentagon with $2\le H<\infty$; within the scanned class this is a proof of non-existence for 180-free pentagons.

*Remark on certification (this version).* In an earlier version of this work the corona search took its geometric decisions in floating point with a heuristic error estimate, and the family scan isolated roots in floating point with heuristic handling of unresolved intervals. In the present version all angle and length decisions of the search are exact, the remaining coordinate decisions are covered by the separation analysis of Section 4.3 (checked in every run), every first corona used in a claim is certified exactly (Lemma 4.5), the family members are located by interval-certified isolation with exact treatment of multiple zeros (Section 6.2), and identity and similarity of members are decided exactly or by disjoint enclosures. All counts of the earlier version were reproduced unchanged, except that one statement was corrected: among the members of the scanned class with edge-to-edge-restricted $H=1$ and an edge-to-edge corona, five (not four) are Sugimoto's, Category 3 with $n=3$ having been overlooked (Section 6.3).

## 2. Setting

Vertices $A,B,C,D,E$ are labelled counter-clockwise and edges $a=EA$, $b=AB$, $c=BC$, $d=CD$, $e=DE$ (Figure 3(a) of [13]). An *angle relation* is a list of vertex sums, e.g. $2A+B=2B+E=2D+A=2C+A+E=360^\circ$; an *edge relation* is a partition of $\{a,\dots,e\}$ into classes of equal length, distinct classes having distinct lengths (e.g. $a=b=c=e\ne d$). A *spot* is a multiset of vertex labels; a $360$-spot (resp. $180$-spot) is one whose angle sum is $360^\circ$ (resp. $180^\circ$). At a point interior to a patch the tiles meeting there either all have a vertex there (their angles form a $360$-spot), or exactly one tile has the point in the relative interior of an edge and the others' angles form a $180$-spot, or two tiles have it in the relative interior of an edge.

Each Category instance is a system: the angle relations, $A+B+C+D+E=540^\circ$, the edge relation, and closure of the polygon. With $b=1$, the angles form an affine space of dimension $k$ over $\mathbb{Q}$ and the lengths of the remaining edge classes are $c-1$ unknowns, where $c$ is the number of classes; closure gives two real equations. In all instances $k+c-1=2$ (for Category 15 we add the relation $10D=360^\circ$ from its Remark, without which the system has a one-parameter family of solutions; Sugimoto's table lists the member with $D=36^\circ$).

## 3. Exact pentagons and spot catalogues

### 3.1 Certification

For each instance the two closure equations in the two unknowns are solved by Newton's method in 50-digit arithmetic and then certified by the Krawczyk operator: on a box of radius $10^{-30}$ around the approximation, $K(X)\subset\operatorname{int}X$ holds in interval arithmetic, which proves existence and uniqueness of a zero in $X$ [5] [C]. Convexity and the distinctness of edge classes are then checked on the certified enclosures [C].

*Global uniqueness [C].* When $k=1$ and $c=2$, eliminating the length gives a single function $g(s)=\det(U_1(s),U_2(s))$ of the free angle parameter, where $U_i$ is the sum of the unit edge vectors in class $i$; the length ratio is $l=-U_1\cdot U_2/|U_2|^2$. We isolate all zeros of $g$ on the whole convexity range (angles in $[0.5^\circ,179.5^\circ]$) with the certified procedure of Section 6.2 and keep those with $l>0$ and $l\ne1$ (both certified). Every instance has exactly one such zero. The same tool confirms the Remarks "the cases $n=0$ and $n\ge N$ do not exist" for $n\le 40$ (Categories 3, 5, 8, 11, 12, 16, 17) and the restriction $m+n\ge3$ of Category 4 [C]. (For Category 12 with $n=0$ the unique zero is degenerate, $a=e=0$; for Category 17 with $n=0$ the exact solution has $a=e$, violating the edge relation; for instances whose angles are fixed by the relations, closure and the coincidence of classes are decided exactly in $\mathbb Q(\zeta_N)$.)

*Rational angles [C].* Categories 9, 12 ($n=1$), 15, 16, 17 have angles that are rational multiples of $360^\circ$. With $N$ the least common denominator, all edge directions are powers of $\zeta_N=e^{2\pi i/N}$; we solve closure exactly in $\mathbb{Q}(\zeta_N)$ (elements as rational vectors modulo the cyclotomic polynomial) and verify by interval evaluation that the exact solution lies in the Krawczyk box, so it *is* the certified solution. For Categories 9 and 12 ($n=1$) the stated relations leave one angle parameter free, and the exact values ($C=E=90^\circ$, resp. $A=150^\circ$, $B=60^\circ$, $C=E=120^\circ$, $D=90^\circ$) are forced by closure; this identification is what makes their full spot lists provable.

### 3.2 Spot catalogues

For each instance we enumerate all vectors $v\in\mathbb{Z}_{\ge0}^5\setminus\{0\}$ with $v\cdot(A,\dots,E)\le 360^\circ$ (lower interval bounds). A candidate is declared a $360$- or $180$-spot if and only if $v\cdot(A,\dots,E)=360$ (resp. $180$) is a $\mathbb{Q}$-linear consequence of the defining linear relations (exact rational linear algebra); all other candidates are certified unequal by interval arithmetic at 50 digits. No candidate remained undecided [C]. The catalogues are in `data/categories_results.json`; Table 1 lists the $180$-spots, which decide the method of Section 4.

**Table 1.** Instances with $180^\circ$-spots (all others are 180-free) [C].

| Instance | $180^\circ$-spots |
|---|---|
| Cat. 3, $n=1,\dots,6$ | $A+nD$ |
| Cat. 5, $n=2$ | $2B$ |
| Cat. 9 | $2C$, $C+E$, $2E$ |
| Cat. 12, $n=1$ | $2D$, $B+C$, $B+E$, $3B$ |
| Cat. 14 | $A+2D$ |
| Cat. 15 | $5D$, $B+D$, $A+2D$ |
| Cat. 16, $n=1$ / $n=2$ | $2C$, $C+E$, $2E$ / the same and $3B$ |
| Cat. 17, $n=1$ / $n=2$ | $3E$, $C+E$ / the same and $3B+E$ |

### 3.3 Comparison with [13]: confirmations and errata

All relations printed in [13] (angle relations and all EEC/NEEC-spots in the Remarks) hold exactly, with the following exception and omissions [C]:

* **Category 12, general spot.** The Remark states that "$2(n-1)\times B+2D+E=360^\circ$" holds in all cases. This is false for every $n$: the sum is $300^\circ$, $322.53^\circ$, $333.39^\circ$ for $n=1,2,3$. The correct spot is $(2n-1)B+2D+E$ (i.e. $B+2D+E$, $3B+2D+E$, $5B+2D+E$; for $n=1$ it is the spot $2D+B+E$ that the same Remark lists for the tile), in parallel with the spot $(2n-1)B+2E+D$ of Category 11.
* **Category 17, $n=2$.** The spot $3B+4E=360^\circ$ holds but is missing from the Remark's list.
* **Table 11, $n=1$.** $B=81.7868\ldots^\circ$; the table prints $81.78$ (all other tabulated angles agree with the certified values to rounding).
* **Category 3, $n\ge2$.** The NEEC-spot $2nD+2A=360^\circ$ is twice the edge spot $A+nD=180^\circ$; hence Category 3 is not 180-free, which matters for the $H\le1$ argument (Section 5.2).
* Minor typographical points: in Category 12 the angle relation lacks the degree sign and the Remark writes "NEE-spots"; in Category 16 "on $\ge3$" should read "$n\ge3$".

We also confirm Sugimoto's closed forms where he gives them: $\sigma=\arcsin((\sqrt{17}-1)/4)\approx51.3317^\circ$ in Categories 2 and 3 ($A=90^\circ+\sigma=141.3317^\circ$), and $\lambda\approx 23.6387^\circ$ ($0.4125742$ rad) in Category 1.

## 4. From angle sums to an exhaustive search

### 4.1 Forcing edge-to-edge contacts

**Lemma 4.1 [T].** Let $T$ be a convex polygon none of whose non-empty angle combinations sums to $180^\circ$ (180-free). In any patch of copies of $T$, at every point $p$ in the interior of the union: if $p$ is a vertex of one tile it is a vertex of every tile containing it; consequently two tiles that share a segment of positive length whose endpoints lie in the interior of the union share a complete common edge.

*Proof.* Suppose $p$ lies in the relative interior of an edge of tile $X$. The tiles containing $p$ fill a neighbourhood of $p$; $X$ fills a half-disc. Each other tile either has $p$ in the relative interior of one of its edges (then it fills the complementary half-disc alone and no tile has a vertex at $p$) or has a vertex at $p$, in which case the angles at $p$ of those tiles form a $180$-spot, which does not exist. For the second claim, a maximal common segment of two tiles ends at points that are vertices of one of them, hence of both. $\square$

For a $k$-patch, every boundary point of a tile of the $(k-1)$-patch lies in the interior of the union. Hence, for 180-free $T$, in any $k$-patch all contacts on the boundaries of tiles of the $(k-1)$-patch are edge-to-edge, and the tiles meeting at each vertex of such a tile form a $360$-spot. Sugimoto uses this observation for Category 1 ("the centrally convex pentagon makes edge-to-edge contact ... since there is no relation that the sum of the interior angles is $180^\circ$") [13].

### 4.2 The search

Fix the central tile $T_0$. A configuration is a list of placed tiles, each with a *layer*: its graph distance to $T_0$ in the "share a boundary point" relation among the placed tiles, maintained under insertion. To decide whether an $M$-patch exists ($M=1,2,\dots$) we search for a configuration in which every vertex of every tile of layer $<M$ (a *must point*) is *complete*, i.e. surrounded by tiles having it as a vertex whose angles form a $360$-spot, and all contacts along edges of tiles of layer $<M$ are edge-to-edge. At an incomplete must point $p$ the tiles at $p$ occupy angular sectors; the first free sector, counter-clockwise, is filled by a new tile with a chosen corner at $p$ (5 labels) and chirality (direct or mirrored), one of its edges at $p$ laid along the bounding ray. A branch is pruned if (i) the multiset of corners at $p$ is no longer contained in some $360$-spot of the exact catalogue; (ii) the new corner overshoots the free sector; (iii) the contact along a ray is not edge-to-edge although one of the two tiles has layer $<M$ (unequal lengths); (iv) the new tile overlaps an existing tile; or (v) a must point lies in the relative interior of an edge of some tile. The must point with the fewest admissible extensions is branched on first. *Success* means that no incomplete must point remains. Theorem 4.4 below shows that if the search ends without success, no $M$-patch exists (for 180-free $T$). With $M=1$ and all successes recorded, the search enumerates all first coronas of a 180-free pentagon (every corona tile has a vertex at a vertex of $T_0$, by Lemma 4.1).

For pentagons that are not 180-free the same search, run with condition (v) and the edge-to-edge condition (iii), decides the existence of $M$-patches *in which no tile has a vertex at a point of a tile of layer $<M$ that lies in the relative interior of an edge of another tile* (so all contacts inside the patch are edge-to-edge); we call this the *edge-to-edge-restricted* search, and such patches *restricted*.

### 4.3 Certification of the search

The search manipulates three kinds of data, and only the third is approximate.

*(a) Angles.* Every direction that occurs (edge directions of placed tiles, sector boundaries, gaps, overshoots) is stored as a *formal* integer combination $n_AA+\dots+n_EE+k\cdot180^\circ$. Whether such a combination vanishes modulo $360^\circ$, and its sign, are decided exactly: its value is enclosed by interval arithmetic from the certified angles; if the enclosure contains a multiple $360m$, equality is accepted only if $\sum n_XX=360m-180k$ is a $\mathbb Q$-linear consequence of the defining relations (rational linear algebra; for pentagons with rational angles this is equality of rationals), and otherwise the run stops with the verdict *Undecided*. Hence the spot condition (i), the overshoot condition (ii), the choice of the first free sector and the cyclic order of the sectors at a point are exact. (The program orders the sectors at a point by exact comparisons of the representatives in $[0^\circ,360^\circ)$ of their formal start directions — certified by `reduce360`, then signed by the same exact test; no floating-point value is used for ordering, and an exact tie of two start directions, impossible for tiles with disjoint interiors, raises *Undecided*.)

*(b) Lengths.* Two edges have equal length iff they lie in the same edge class; distinct classes are certified distinct (or the run stops with *Undecided*). Hence condition (iii) is exact.

*(c) Coordinates.* A tile is placed with a corner at a point $P$ and a formal rotation $\rho$; its vertices are computed in double precision from $\cos\rho,\sin\rho$ (evaluated with 40 digits and rounded) and the prototype coordinates (computed with 40 digits from the certified pentagon and rounded). For every tile the program keeps a rigorous bound $\varepsilon_T$ on the absolute error of each coordinate with respect to the *exact configuration*, in which every tile is placed at the exact point with the exact rotation: $\varepsilon_T=1.01\,(\varepsilon_P+\gamma_4(|P|_\infty+2D)+4uD+4\delta)$, where $u=2^{-53}$, $\gamma_4=4u/(1-4u)$, $D$ is twice the prototype's maximal vertex modulus plus one, $\delta=uD+10^{-25}$ bounds the error of the rounded prototype (the certified box has radius $10^{-30}$), and $\varepsilon_P$ is the bound of the tile whose vertex is $P$ (errors add along placement chains). Let $E_{\max}$ be the maximum of $\varepsilon_T$ over *every tile constructed during the run* and $R_{\max}$ the largest coordinate modulus of these tiles. The program records $\varepsilon_T$ and the coordinates of each candidate placement as soon as it is constructed, before any geometric predicate (touching, layer, overlap) is evaluated on it, whether it is then accepted or rejected; this includes all candidates examined at every must point while choosing where to branch. Every tile on which a metric predicate is ever evaluated is therefore covered by $E_{\max}$ and $R_{\max}$. Every remaining decision quantity — the max-norm distance of two vertices, the distance of a vertex from an edge line and its projection on the edge, the separating-axis gap of two tiles — is a function of the coordinates of two tiles with Lipschitz constant at most $2\sqrt2$ in the max-norm, evaluated with a few floating-point operations on numbers of modulus at most $R_{\max}$; it differs from its exact value by less than
$$\eta=4E_{\max}+10^{-14}(1+R_{\max}).$$
(Normals and edge directions are rounded exact unit vectors of formal directions, so no computed length is ever divided by; a separating-axis test is valid for any direction vector.) These decisions use the threshold $\tau=10^{-8}$: two vertices are *identified* if their distance is $<\tau$; a vertex is *on* an edge if its distance from the edge segment is $<\tau$; two tiles *touch* if a vertex of one is identified with a vertex of the other or lies on an edge of the other; a placement is rejected for *overlap* if the separating-axis gap is $<-\tau$ for every axis.

We show that these threshold decisions are exact whenever it matters. For a convex pentagon put
$$r_0=\min_{X}\min_{f\not\ni X}\operatorname{dist}(X,\ell_f),\quad s_{\min}=\min(\sin\alpha_{\min},\sin\alpha_{\max}),\quad \rho_v=\min(r_0,l_{\min}),\quad \rho_t=\tfrac12 r_0\,s_{\min},$$
where $X$ runs over the vertices, $f$ over the edges not incident to $X$, $\ell_f$ is the line of $f$, $\alpha_{\min},\alpha_{\max}$ are the smallest and largest angles and $l_{\min}$ is the shortest edge. Lower bounds for $r_0,\rho_v,\rho_t$ are computed by interval arithmetic from the certified pentagon. For a patch $\Pi\ni T_0$ let $d_\Pi(X)$ be the graph distance from $T_0$ to $X$ in the touching graph of $\Pi$.

**Lemma 4.2 [T].** Let $\Pi$ be an $M$-patch. Every tile $X\in\Pi$ with $d_\Pi(X)<M$ belongs to the $(M-1)$-patch; in particular every point of $X$ is an interior point of $\bigcup\Pi$.

*Proof.* Let $T_0=X_0,X_1,\dots,X_d=X$ be a chain of touching tiles, $d<M$. We show by induction that $X_i$ belongs to the $i$-patch $\Pi_i$. For $i=0$ this is clear. If $X_i\in\Pi_i$ and $i<M$, then $X_i$ and $X_{i+1}$ share a point $p\in\bigcup\Pi_i\subset\operatorname{int}\bigcup\Pi_{i+1}$; a small disc around $p$ is covered by tiles of $\Pi_{i+1}$, and $X_{i+1}$, the closure of its interior, has interior points in that disc, so it overlaps a tile of $\Pi_{i+1}$ in an open set unless it is one of them. $\square$

Call an $M$-patch $\Pi$ *admissible* if $T$ is 180-free, or if $\Pi$ is restricted (Section 4.2). In an admissible $M$-patch, by Lemmas 4.1 and 4.2 (or by definition), the tiles containing a vertex $P$ of a tile $X$ with $d_\Pi(X)<M$ all have a vertex at $P$ and their angles form a $360$-spot ($P$ is *complete*), and two tiles sharing a segment of an edge of such an $X$ share a full edge.

**Lemma 4.3 (separation) [T].** Let $\Pi$ be an admissible $M$-patch and $U\in\Pi$ with $d_\Pi(U)<M$.
1. For a vertex $P$ of $U$, the open disc $B(P,r_0)$ is covered by the tiles having a vertex at $P$, and every other tile has distance $\ge r_0$ from $P$.
2. If $V\in\Pi$ does not touch $U$, then $\operatorname{dist}(U,V)\ge\rho_t$.

*Proof.* 1. A convex polygon with vertex $P$ contains its angular sector at $P$ intersected with $B(P,r_0)$: a point $x$ of the sector with $|x-P|<r_0$ is on the inner side of every edge line not through $P$ (such a line has distance $\ge r_0$ from $P$ and leaves $P$ on its inner side), and the two edges at $P$ bound the sector. As $P$ is complete, the sectors of the tiles at $P$ fill the full angle and these tiles cover $B(P,r_0)$. A tile $W$ without a vertex at $P$ does not contain $P$; if it met $B(P,r_0)$, its interior would meet this open disc, which is covered by finitely many other tiles, and $W$ would overlap one of them in an open set.
2. Let $p\in U$, $q\in V$ realise $\delta=\operatorname{dist}(U,V)$ and suppose $\delta<\rho_t$. If $|p-P|<r_0/2$ for a vertex $P$ of $U$, then $\operatorname{dist}(P,V)<r_0/2+\rho_t\le r_0$; by 1, $V$ has a vertex at $P$ and touches $U$, a contradiction. Otherwise $p$ lies on an edge $e=[P,Q]$ of $U$ at distance $\ge r_0/2$ from $P$ and $Q$; $p$ is not a vertex of any tile, so the tile $W$ on the other side of $e$ shares the whole edge $e$. The distance from $p$ to the line of the other edge of $U$ at $P$ is $|pP|\sin\alpha_P\ge\rho_t$, likewise at $Q$, and to the line of an edge $f$ disjoint from $e$ it is at least $\min(\operatorname{dist}(P,\ell_f),\operatorname{dist}(Q,\ell_f))\ge r_0$, because the distance to a line is affine along $e$ (and positive on $U$); the same holds for $W$. Hence $B(p,\rho_t)\subset U\cup W$. Since $V\ne W$ ($W$ touches $U$) and $V$ meets $B(p,\rho_t)$, $V$ overlaps $U$ or $W$ in an open set, a contradiction. $\square$

**Theorem 4.4 (certification of non-existence) [T].** Suppose a run of the search with parameter $M$ (unrestricted if $T$ is 180-free, restricted otherwise) ends without success, without a node-limit abort and without an *Undecided* verdict, and
$$\eta<\tau\qquad\text{and}\qquad2\tau+\eta<\min(\rho_v,\rho_t).\qquad(\ast)$$
Then $T$ has no admissible $M$-patch. In particular, if $T$ is 180-free, $H(T)<M$.

*Proof.* Let $\Pi$ be an admissible $M$-patch. Follow the branch of the search on which every placed tile is a tile of $\Pi$; let $\mathcal C\subseteq\Pi$ be the exact configuration at a node, $\ell$ the computed layers and $\ell^\ast$ the exact graph distances in $\mathcal C$ (so $\ell^\ast\ge d_\Pi$). We show inductively that at every node every decision agrees with the exact one, $\min(\ell,M)=\min(\ell^\ast,M)$, and the branch is not pruned.

*Touching.* An exact contact of two convex tiles contains a vertex of one on the boundary of the other, so it is detected (error $<\eta<\tau$). A computed contact without exact contact requires an exact distance $<\sqrt2\,\tau+\eta<\rho_t$ (a vertex within $\tau$ of an edge line, with projection at most $\tau$ beyond the edge, or within $\tau$ of a vertex in the max-norm), which Lemma 4.3(2) excludes if one of the tiles has $d_\Pi<M$. If a computed chain $T_0=Y_0,\dots,Y_k$ of touching tiles has $k<M$, then inductively $d_\Pi(Y_i)\le i<M$ and each step is an exact contact. Hence computed layers $<M$ are exact, exact layers $<M$ are found, and only comparisons of layers with $M$ enter the search. Every must point is therefore a vertex of a tile with $d_\Pi<M$ and is complete in $\Pi$.

*Stars.* Let $P^\ast$ be a must point. A placed tile with a vertex at $P^\ast$ is identified there (error $<2E_{\max}<\tau$). Any other vertex $Z$ of a placed tile $W$ has $|Z-P^\ast|\ge\rho_v>\sqrt2\,\tau+\eta$, so it is not identified: two distinct vertices of a pentagon are at distance $\ge r_0$, and if $W$ has no vertex at $P^\ast$ then $\operatorname{dist}(P^\ast,W)\ge r_0$ by Lemma 4.3(1). So identification is exact, the star at $P^\ast$ (corners, formal sector boundaries) is exact, and condition (v), evaluated only for tiles without a vertex at $P^\ast$ (at exact distance $\ge r_0>\tau+\eta$), never fires on this branch. Must points are de-duplicated on a grid of mesh $10^{-6}$ (with neighbouring cells), far below $\rho_v$, and the spatial hash pads bounding boxes by $10^{-6}>2E_{\max}$, so distinct must points are kept apart and no tile at $P^\ast$ is overlooked.

*Pruning.* Conditions (i)–(iii) and the choice of the sector are exact by (a), (b) and the exactness of layers $<M$, and the tile of $\Pi$ filling the first free sector at the chosen point is a candidate placement that passes them, because $\Pi$ satisfies them. This candidate, and every tile it is tested against, was recorded when constructed, so its coordinate errors are bounded by $E_{\max}$ and its coordinates by $R_{\max}$ (part (c)); in particular the decisions that could reject it are covered by $\eta$. Condition (iv) rejects only if the computed gap is $<-\tau$ along every axis; tiles of $\Pi$ have disjoint interiors, so some exact gap is $\ge0$ and the computed one exceeds $-\eta>-\tau$.

Since the branch adds a new tile of the finite patch $\Pi$ at every step and is never pruned, it ends with success — a contradiction. $\square$

Every search run reported in this paper checks the hypotheses of Theorem 4.4 and `verify.py` prints them (Section 8): in all runs there is no *Undecided* verdict and no abort, and $(\ast)$ holds with large margins: over all runs $E_{\max}\le1.3\cdot10^{-13}$ and $R_{\max}\le30$, so $\eta\le8.0\cdot10^{-13}$, while $\min(\rho_v,\rho_t)\ge2.3\cdot10^{-4}$ for every pentagon searched (Categories and families). Thus both sides of $(\ast)$ hold with a margin of more than four orders of magnitude.

*Existence.* A success of the search is only a necessary condition. First coronas are certified separately and exactly.

**Lemma 4.5 (first-corona certificate) [T].** Let $\mathcal C=\{T_0,X_1,\dots,X_n\}$ be the exact configuration of a success of the $M=1$ search; each $X_i$ was placed with a corner (its *anchor*) at a vertex of $T_0$. Call a vertex $j$ of $T_0$ an *exact vertex* of $X_i$ if $j$ is the anchor of $X_i$, or if $X_i$ has an edge issuing from its anchor with the same formal direction as an edge of $T_0$ issuing from the same vertex, of the same length class, whose far end is $j$. Suppose: (1) at every vertex $j$ of $T_0$, the sectors of $T_0$ and of the tiles having $j$ as an exact vertex abut exactly (formal arithmetic) and their corners sum to exactly $360^\circ$; (2) consecutive sectors that are bounded by an edge of $T_0$ are bounded by edges of the same length class; (3) any two tiles without a common exact vertex have a computed separating-axis gap $>\eta$. Then $\mathcal C$ is a first corona of $T_0$: the tiles have pairwise disjoint interiors, each meets $T_0$, and their union is a closed disc containing $T_0$ in its interior. Moreover the corona is edge-to-edge iff at every vertex of $T_0$ any two consecutive sectors are bounded by edges of the same length class.

*Proof.* At a vertex $j$ the sectors of the star partition the full angle exactly once, so these tiles, each contained in its sector, have disjoint interiors, and two of them meet only on their common bounding ray (consecutive sectors) or only at $j$. Pairs without a common exact vertex are disjoint by (3). By (1) and (2), every point of $\partial T_0$ is an interior point of the union. Each $X_i$ contains a vertex of $T_0$. If two tiles meet, they have a common exact vertex: tiles from different stars are separated by (3). A tile cannot contain two non-adjacent vertices of $T_0$ (the diagonal would enter $\operatorname{int}T_0$), and two tiles cannot both contain the same edge of $T_0$ (their sectors at its endpoints would overlap); hence any family of pairwise intersecting tiles of $\mathcal C$ has a common vertex of $T_0$, and the nerve of the cover of $\bigcup\mathcal C$ by its tiles is a cone with apex $T_0$, hence contractible. By the nerve theorem for finite families of compact convex sets, $\bigcup\mathcal C$ is contractible. It is a 2-manifold with boundary: a point $p$ lying in two tiles other than a vertex of $T_0$ lies on the common ray of two consecutive sectors at some $j$ and in no third tile, and near $p$ the union is a half-plane plus a wedge, two wedges with total angle at most $360^\circ$, or a full disc. A compact contractible 2-manifold with boundary is a closed disc. The last statement holds because two tiles meet only along common rays at vertices of $T_0$. $\square$

All the conditions are decided exactly, or with the margin $\eta$ in (3). For a pentagon without non-trivial symmetry (certified by disjoint enclosures under the nine non-trivial relabellings) distinct successes of the $M=1$ search give distinct configurations (two successes differ in the tile that fills some sector at some vertex of $T_0$), and every first corona is a success (Theorem 4.4's proof applied to the admissible $1$-patch consisting of $T_0$ and its corona; by Lemma 4.1 the corona tiles are exactly the tiles with a vertex at a vertex of $T_0$). Thus, when all successes are certified, their number is the exact number of first coronas (counted around the fixed central tile, mirror images distinct).

## 5. Heesch numbers of the Categories

### 5.1 The 180-free instances

**Theorem 5.1 [C].** Each of the following 34 pentagons has Heesch number exactly $1$ (reflections allowed; no edge-to-edge assumption): Category 1; Category 2; Category 4 for all $(m,n)$ with $m\ge0$, $n\ge1$, $3\le m+n\le6$, $(m,n)\ne(2,1)$ (17 pentagons); Category 5 with $n=1,3$; Categories 6 and 7; Category 8 with $n=1,\dots,5$; Category 10; Category 11 with $n=2,3$; Category 12 with $n=2,3$; Category 13.

*Proof.* Each is 180-free (Section 3.2). The search with $M=2$ terminates without success and satisfies the hypotheses of Theorem 4.4, so $H\le1$; a first corona found by the $M=1$ search passes the certificate of Lemma 4.5, so $H\ge1$. $\square$

The searches are short (the $M=2$ search for Category 1 closes after a few nodes: the central vertex $D$ forces $2D+A$, and the only completions of the neighbouring vertices lead to a point with no admissible extension, consistent with Sugimoto's hand argument, which locates an uncompletable spot $2E$ on the corona boundary). The positive controls behave as expected: the tile members Category 4 $(m,n)=(2,1)$ (Type 9) and Category 11 $n=1$ (Type 8) are 180-free and the search finds second coronas (these successes are not certified, and need not be: the pentagons tile [K]).

**Census of first coronas [C].** For 180-free instances the $M=1$ search enumerates all first coronas (central tile fixed, reflections allowed), and every one of them is certified by Lemma 4.5; all instances below are certified asymmetric. Category 1: 10 coronas, exactly 4 edge-to-edge (Figure 1); the counts agree with the four edge-to-edge coronas of Figure 4 and the six non-edge-to-edge coronas of Figure 5 of [13], and the four edge-to-edge ones coincide with Figure 4(a)–(d) by inspection. Further counts (total / edge-to-edge): Category 2: 24 / 3; Category 4 $(0,3)$: 24 / 16, $(1,2)$: 56 / 32; Category 5 $n=1$: 24 / 4; Category 6: 28 / 20; Category 7: 64 / 8; Category 8 $n=1,\dots,5$: $4^n$, all edge-to-edge; Category 10: 1328 / 41; Category 13: 64 / 1 (complete list in `data/categories_results.json`). In total 13254 first coronas were found for the 36 180-free instances (including the two tiles) and all were certified; in particular the union of the tiles of each is a closed disk (Lemma 4.5; this replaces the numerical polygon-union check of the earlier version).

![Figure 1](fig_cat1_coronas.png)

*Figure 1. All ten first coronas of the Category 1 pentagon, produced by the search (central tile grey; mirror images tan). Four are edge-to-edge (#1–#4) and six are not (#5–#10), as in Figures 4 and 5 of [13]. The drawing uses the floating-point coordinates; the coronas themselves are certified.*

### 5.2 The instances with $180^\circ$-spots

**Proposition 5.2 [C].** For Category 3 ($2\le n\le6$), Category 5 ($n=2$), Categories 9, 14, 15, and Categories 16, 17 ($n=1,2$), there is no restricted second corona, i.e. none in which no vertex of a tile lies in the relative interior of an edge of another tile at a point of a tile of the first corona or of the central tile. Each admits a certified edge-to-edge first corona. The tile member Category 3 $n=1$ (Type 6) and the TH-pentagon Category 12 $n=1$ (Types 1 and 5) serve as positive controls: the restricted search finds second coronas.

*Proof.* The restricted search with $M=2$ ends without success and satisfies the hypotheses of Theorem 4.4 (with "admissible" meaning restricted); an edge-to-edge first corona is certified by Lemma 4.5. $\square$

This does **not** prove $H=1$ for these 13 pentagons: a second corona might use non-edge-to-edge contacts at points where a $180^\circ$-spot is realised (a vertex of one tile lying inside an edge of another). Such contacts introduce continuous sliding parameters, which the present search does not handle. Thus $H=1$ for these instances rests on the assertion in [13] and is not independently verified here; we have only excluded the edge-to-edge case. In particular, Sugimoto's statement for all $n\ge2$ of Category 3 is verified here only in the restricted sense and only for $n\le 6$, and for Category 4 only for $m+n\le 6$; uniform proofs for the infinite families remain open.

## 6. Completeness inside one-parameter families

### 6.1 The class

Sugimoto's Categories 1–14 lie in eight one-parameter families, each given by two vertex relations and an edge relation:

| Family | relations | edges | contains |
|---|---|---|---|
| $F_1$ | $2A+B=2B+E=360^\circ$ | $a=b=c=e\ne d$ | Cat. 1 |
| $F_2$ | $2A+B=2C+D=360^\circ$ | $a=b=c\ne d=e$ | Cat. 2, 3 |
| $F_3$ | $2A+B=2D+E=360^\circ$ | $a=b=c=e\ne d$ | Cat. 4 |
| $F_4$ | $2A+C=2D+B=360^\circ$ | $a=b=c=d\ne e$ | Cat. 5, 6, 7 |
| $F_5$ | $2A+B=3D=360^\circ$ | $a=b=c\ne d=e$ | Cat. 8, 9, 10 |
| $F_6$ | $2A+B=3D=360^\circ$ | $a\ne b=c=d=e$ | Cat. 11 |
| $F_7$ | $2A+B=3E=360^\circ$ | $a=e\ne b=c=d$ | Cat. 12 |
| $F_8$ | $2A+C=3B=360^\circ$ | $a=b=c=d\ne e$ | Cat. 13, 14 |

The class $\mathcal{S}_6$ consists of the convex members of these families that satisfy one additional vertex relation $v\cdot(A,\dots,E)=360^\circ$ with $2\le|v|\le6$ corners — additional meaning *independent* of the family's own affine angle constraints (not a consequence of them, so that it cuts out a line in the family's two-dimensional angle space), as the implementation requires — all angles in $[0.5^\circ,179.5^\circ]$, and length ratio $l\ge10^{-3}$ (second class to first). (The edge relations are read as in [13] except that we keep members where the second class happens to have length $1$; there are such members, see below.) Pentagons are identified up to similarity (relabelling, reflection, scaling).

### 6.2 Locating and identifying the members [C]

*Isolation.* For fixed $v$ the extra relation is a line $s\mapsto a_0+s\,a_1$ (rational $a_0,a_1$) in the two-dimensional angle space of the family, restricted to the rational interval $[s_{lo},s_{hi}]$ on which all angles lie in $[0.5^\circ,179.5^\circ]$; the members are the zeros of $g(s)=\det(U_1,U_2)$ with $l(s)=-U_1\cdot U_2/|U_2|^2\ge10^{-3}$. All evaluations below are in interval arithmetic (30 digits, outward rounding) on rational intervals. The interval $[s_{lo},s_{hi}]$ (endpoints included) is bisected; a piece $I$ with midpoint $m$ is *excluded* if $0\notin g(I)$ or $0\notin g(m)+g'(I)(I-m)$ (mean-value form); it is a *simple-root interval* if $0\notin g'(I)$ and $g$ has strictly opposite signs at the endpoints (then $g$ has exactly one zero in $I$, in its interior, and it is simple); pieces narrower than $10^{-7}$ that are neither are *unresolved*. For a simple-root interval the root is enclosed by sign-preserving bisection, and membership is certified by bisecting until $l>10^{-3}$ or $l<10^{-3}$ holds on the whole enclosure. Unresolved pieces are grouped into clusters (gaps $\le10^{-5}$) and each cluster is widened by $10^{-8}$ (clipped to $[s_{lo},s_{hi}]$) to an interval $J$ disjoint from all simple-root intervals. On $J$ either $l<10^{-3}$ is certified (then $J$ contains no member, whatever its zeros), or a rational point $s_0\in J$ is found such that $g(s_0)=0$ exactly in $\mathbb Q(\zeta_N)$ (all angles at $s_0$ are rational), and $s_0$ is proved to be the *only* zero of $g$ on $J$: either $0\notin g'(J)$, or $g'(s_0)=0$ exactly and $0\notin g''(J)$, so that $g$ is strictly convex or concave on $J$ with a double zero at $s_0$. The length ratio at $s_0$ is then computed exactly. Candidate points $s_0$ are proposed heuristically (small denominators, smallest cyclotomic field first), but every proposal is verified exactly; a cluster without a verified proposal would be reported as a failure. Since every point of $[s_{lo},s_{hi}]$ lies in an excluded piece, a simple-root interval or some $J$, no zero is missed, multiple zeros and zeros at endpoints included.

*Certification of each member.* A simple root is then certified as a pentagon: Newton's method from the refined enclosure and a Krawczyk certificate for the full system (family relations, $v$, edge relation, closure), followed by a proof that the line parameter of the Krawczyk box lies inside the isolating interval, so that the box encloses exactly the root found by the isolation. If a candidate angle combination $w$ (Section 3.2) has an enclosure containing $360^\circ$ (or $180^\circ$) that is not implied by the relations, the hypothetical relation $w$ determines a rational point $s_w$ on the line; if $s_w$ lies in the isolating interval and $g(s_w)=0$ exactly, the member *is* the exact rational pentagon at $s_w$ (by uniqueness of the zero), otherwise $w$ does not hold. Exact members (rational angles) are solved exactly in $\mathbb Q(\zeta_N)$; their edge partition and their spots are exact. If the two class lengths cannot be certified distinct at a simple root, the member is accepted only with a proof that $l=1$ exactly: either a relabelling fixes the whole line pointwise, and then the difference $(1-l)w$ of the two closing length vectors closes, with $\sum w_ku_k\ne0$ certified, so $l=1$; or all edges whose direction varies along the line rotate together, and then $l=1$ follows from an exact identity $|F|=|W|$ in $\mathbb Q(\zeta_N)$ for the fixed and rotating parts of $\sum_e u_e$ together with a certified sign change. (Both cases occur: e.g. the equilateral members of $F_4$ with $A=D$, $B=C$, and of $F_5,F_6$ with $(A,B,D)=(135^\circ,90^\circ,120^\circ)$.)

*Identity and similarity.* The same pentagon may arise from several relations and several families. For every pair of members $X,Y$ and each of the ten relabellings $g$ (rotations and reflections of the labels) we compare the enclosures of the angles and of the edge ratios (edges divided by the first edge) of $X$ and of $Y\circ g$, converted outward to floating point; if some pair of enclosures is disjoint, $X$ and $Y\circ g$ are certified distinct. Otherwise the pair is decided exactly, using that a pentagon in our class is determined up to similarity by its angles and its actual edge partition (two classes, or one): (i) if the actual edge partitions differ, they are distinct (both partitions are certified); (ii) two exact members are compared as rational angle vectors; (iii) an exact member $p$ is similar to a simple member $S$ iff $p$ lies on the line of $S$ and its parameter lies in the isolating interval of $S$ (then $p$ is a zero of $g_S$ there, hence the root); (iv) for two simple members on lines $L_X\neq L_{Y\circ g}$ the lines meet in at most one rational point $p$, and $X\sim Y$ iff $g_X$ and $g_Y$ vanish exactly at $p$ with the parameters inside the respective isolating intervals; (v) on a common line with a common partition the functions coincide, and $X\sim Y$ iff the Krawczyk enclosure of $X$'s parameter lies in $Y$'s isolating interval. Any pair that none of these rules decides would be reported as a failure; none occurred.

*Numbers [C].* For $|v|\le6$ the isolation runs over 1579 lines; it finds 749 simple roots and 2 zeros at unresolved pieces (both exact, rational angles), while 170 zeros or unresolved pieces are certified to have length ratio $<10^{-3}$ (degenerate limits). The 20 unresolved pieces form 15 clusters, all resolved exactly. This gives 751 members counted with multiplicity over the relations, of which 85 turn out to be exact rational pentagons ("promoted" by the rule above) and 8 have equal class lengths proved as above. All 1655 overlapping (pair, relabelling) cases were decided exactly (all turned out identical; no near-coincidence of distinct members occurred): there are 447 distinct members per family and 439 up to similarity. The per-family counts with multiplicity (104, 106, 97, 54, 112, 81, 86, 111 for $F_1,\dots,F_8$) and the final counts coincide with those of the earlier floating-point scan.

### 6.3 Results

**Theorem 6.1 [C].** $\mathcal{S}_6$ consists of 439 pairwise non-similar pentagons. Of these, 367 are 180-free, and for them:

* 277 have $H=0$ (no first corona; certified search with $M=1$);
* 88 have $H=1$; exactly 26 of them admit an edge-to-edge first corona, and these 26 are precisely Sugimoto's pentagons in $\mathcal{S}_6$: Category 1, Category 2, Category 4 with $m+n\le5$, $(m,n)\ne(2,1)$ (11 pentagons), Category 5 with $n=1,3$, Categories 6 and 7, Category 8 with $n\le3$, Category 10, Category 11 with $n=2,3$, Category 12 with $n=2,3$, Category 13;
* 2 are tiles: they are similar to Category 11 $n=1$ (Type 8) and Category 4 $(2,1)$ (Type 9) [C], so $H=\infty$ [K]; for them the search reports 2-, 3- and 4-coronas [N];
* in particular **no 180-free member of $\mathcal{S}_6$ has Heesch number 2 or 3**, and the only ones with $H\ge 2$ are tiles of known types (Rao [12]).

*Proof.* Members, identity and similarity: Section 6.2. $H=0$ and $H\le1$: certified searches with $M=1$ and $M=2$ (Theorem 4.4). $H\ge1$ and the edge-to-edge statements: every success of the $M=1$ search of every member was certified by Lemma 4.5 (109516 first coronas in total), so the existence of an edge-to-edge first corona is decided exactly in both directions. The search results agree within every similarity class. The members for which the $M=2$ search does not end without success are exactly three family members (two up to similarity); for each, the relations defining its line imply exactly, after a relabelling, all relations of Category 11 $n=1$ or of Category 4 $(2,1)$, and the edge relations agree, so by the certified uniqueness of Section 3.1 it is similar to that tile. $\square$

The 62 pentagons with $H=1$ and no edge-to-edge corona are new explicit examples of the phenomenon Sugimoto describes in his Appendix ([13], Figure 26); e.g. in $F_1$ the member with $C+2E=360^\circ$, angles $(123.248, 113.504, 94.017, 76.239, 132.991)^\circ$ and $d=1.9273$, has exactly 8 first coronas, none edge-to-edge (it is certified asymmetric).

Of the 72 members with a $180^\circ$-spot, 42 have no restricted first corona (i.e. none whose contacts with the central tile are edge-to-edge), 16 have edge-to-edge-restricted Heesch number 1 (a certified first corona and no restricted second corona), and for 14 the restricted search reports configurations up to $M=4$ [N] (not certified; we make no claim about them). Nine of the 16 admit a certified edge-to-edge first corona: five are Sugimoto's (Category 3 $n=2$ and $n=3$, Category 5 $n=2$, Category 9, Category 14) and **four are not in his list**:

| family, relations | angles $(A,B,C,D,E)$ in degrees | 180-spot |
|---|---|---|
| $F_1$: $B+2D$, $A+B+D$, $2C+2E$ | $(115.029, 129.941, 79.882, 115.029, 100.118)$ | $C+E$ |
| $F_1$: $A+C+3D$, $2B+4D$ | $(132.675, 94.650, 99.301, 42.675, 170.699)$ | $B+2D$ |
| $F_2$: $A+D+E$, $2B+2C$, $A+2B+E$, $3B+2E$ | $(141.332, 77.337, 102.663, 154.673, 63.995)$ | $B+C$ |
| $F_4$: $A+B+E$, $2C+2D$, $A+2C+E$, $3C+2E$ | $(137.782, 168.871, 84.435, 95.565, 53.347)$ | $C+D$ |

They have no restricted second corona [C]; whether their unrestricted Heesch number is $1$ is open, so they are *candidate* additional Categories [Cond].

### 6.4 A local-to-global observation

Within $\mathcal{S}_6$, every 180-free pentagon that admits a second corona is a known tile (Types 8 and 9) [C, K]. This is the 180-free, finite-class version of the statement "a convex pentagon with an edge-to-edge 2-corona tiles the plane": for 180-free pentagons any 2-corona is edge-to-edge in its interior (Lemma 4.1), and within $\mathcal{S}_6$ the statement holds. We do not know a proof beyond the scanned class.

A caution about the edge-to-edge-restricted Heesch number: during this work an early version of the search (which did not maintain layers under insertion) reported a pentagon in $F_1$, with angles $(108,144,54,162,72)^\circ$ and $d=2\sin36^\circ$, as having an edge-to-edge 2-corona but no edge-to-edge 3-corona. The corrected search finds edge-to-edge-restricted 3- and 4-coronas, and the pentagon tiles anyway (it has $A+E=180^\circ$, i.e. Type 1). We mention this because it shows how easily a search for "finite Heesch number" produces false positives; this is why every existence claim here is certified separately (Lemma 4.5).

## 7. Discussion

What is now established with machine verification is the full exact data of Sugimoto's Categories and the value $H=1$ for all 180-free members examined (34 pentagons, including all of Categories 1, 2, 6, 7, 8, 10, 13 and finite ranges of the infinite family 4). For the 13 pentagons with $180^\circ$-spots, including the examined members $n=2,\dots,6$ of the infinite family 3 (every member of which has a $180^\circ$-spot), only the edge-to-edge case is excluded. Extending the search to non-edge-to-edge contacts requires treating translations along edges as continuous parameters: rotations remain discrete (directions are integer combinations of the angles), translations become affine in the slide parameters, coincidences give linear equations and non-overlap gives disjunctions of linear inequalities, so each branch becomes a small disjunctive linear feasibility problem. We expect this to settle Categories 3, 5 ($n=2$), 9, 14–17 and the four candidates of Section 6.3, but have not implemented it.

The certification of Section 4.3 is deliberately simple: exact formal angles and length classes remove all delicate decisions, and the remaining coordinate tests are separated from the threshold by more than four orders of magnitude on both sides. The price is that the argument relies on Lemma 4.1 (or on the restriction), which supplies the separation constants; for non-edge-to-edge contacts a different argument would be needed.

On the Agaoka/Heesch question for convex polygons, Theorem 6.1 is a modest piece of evidence: among 367 180-free pentagons in a natural class (which contains all of Sugimoto's 180-free examples with at most six corners in the extra relation), the Heesch number is $0$, $1$ or $\infty$. The question whether a convex pentagon with $2\le H<\infty$ exists remains open; the method of Section 4 decides it for any given 180-free candidate, and the scan can be extended to two-parameter families (Categories 15–17 lie in such families) and to larger $|v|$ at moderate cost.

Sugimoto's question about clusters of $k$ tiles that can be surrounded exactly once ([13], Section 3) can be attacked by the same search with the central tile replaced by a cluster; we have not pursued it.

## 8. Reproducibility

`verify.py` (single file; Python 3 with `mpmath`, `sympy`, `numpy`) re-runs: the certification, uniqueness and spot analysis of all 51 instances; the comparison with every printed relation and table entry; the non-existence remarks; the certified corona searches of Section 5 with the exact certificate of every first corona of the 180-free instances (and of one edge-to-edge first corona of every instance), plus, as an illustration only, a 60-digit re-placement of that corona; and the scan of Section 6 with at most 4 corners in the extra relation. `python3 verify.py --full` repeats everything with at most 6 corners and checks the counts of Theorem 6.1. Each run prints, as PASS/FAIL checks, the hypotheses of Theorem 4.4 for all its search runs (no *Undecided*, no abort, inequality $(\ast)$ with the observed $E_{\max}$, $R_{\max}$, $\eta$ and the minimum of $\rho_v,\rho_t$), the certification of all first coronas, and the completeness of the isolation and of the identity decisions; both runs end with a summary line, and all checks pass (417 checks for the default run, about 15 minutes; 419 checks for `--full`, about 25 minutes; the two runs were made concurrently on two cores). The outputs are shipped as `verify_output.txt` and `verify_output_full.txt`, the data as `data/*.json`. Figure 1 was drawn by a separate short script from the search output. What remains numerical [N]: the drawing of Figure 1, the 60-digit re-placement (an illustration), and the configurations with $M\ge2$ that the search reports for tiles and for 14 non-180-free members, on which no claim depends.

## References

[1] Y. Agaoka, An example of convex heptagon with Heesch number one, *Mem. Fac. Integrated Arts Sci., Hiroshima Univ. IV* 31 (2005) 117–123.

[2] O. Bagina, Tiling the plane with convex pentagons (in Russian), *Bull. Kemerovo State Univ.* 4(48) (2011) 63–73.

[3] H. Heesch, *Reguläres Parkettierungsproblem*, Westdeutscher Verlag, Köln–Opladen, 1968.

[4] B. Grünbaum and G. C. Shephard, *Tilings and Patterns*, W. H. Freeman, New York, 1987.

[5] R. Krawczyk, Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken, *Computing* 4 (1969) 187–201.

[6] C. Mann, Heesch's tiling problem, *Amer. Math. Monthly* 111 (2004) 509–517.

[7] C. S. Kaplan, Heesch numbers of unmarked polyforms, *Contributions to Discrete Mathematics* 17 (2022) 150–171.

[8] P. Brass, W. Moser and J. Pach, *Research Problems in Discrete Geometry*, Springer, New York, 2005.

[9] T. Sugimoto, Convex pentagons for edge-to-edge tiling, I, *Forma* 27 (2012) 93–103.

[10] T. Sugimoto, Convex pentagons for edge-to-edge tiling, II, *Graphs Combin.* 31 (2015) 281–298.

[11] T. Sugimoto, Convex pentagons for edge-to-edge tiling, III, *Graphs Combin.* 32 (2016) 785–799.

[12] M. Rao, Exhaustive search of convex pentagons which tile the plane, arXiv:1708.00274 (2017).

[13] T. Sugimoto, Convex pentagons with positive Heesch number, arXiv:1802.00119v2 [math.MG] (2018).

[14] C. Mann, J. McLoud-Mann and D. Von Derau, Convex pentagons that admit $i$-block transitive tilings, *Geom. Dedicata* 194 (2018) 141–167.

[15] T. Sugimoto and Y. Araki, Convex pentagon tilings and heptiamonds, I, arXiv:1704.03997 (2017).

[16] B. Bašić, A figure with Heesch number 6: pushing a two-decade-old boundary, *Math. Intelligencer* 43 (2021) 50–53.
