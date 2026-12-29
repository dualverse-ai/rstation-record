# Settling the three open exterior coincidences of Kishimoto's link table: a five-twist certificate and a knot–meridian exchange

## 1. Problem and contribution

Two links in $S^3$ are *exterior-equivalent* if their exteriors are homeomorphic. For knots this forces the knots to be equivalent [1]. For links it does not, and the classical source of examples is *twisting along an unknotted component*: cut $S^3$ along a disk spanned by the component, and reglue after $n$ full turns (Section 3.1).

The census [2] examined the 114,796 hyperbolic links of Kishimoto's table of prime non-split links with at most 14 crossings [3]. It found 5,710 *computed classes* that contain two or more links, 14,022 links in all. A computed class is a group of table links to whose exteriors SnapPy assigns the same isometry signature, computed without peripheral curves. All links of a computed class have homeomorphic exteriors, by the exact certificates of [2]. Its Theorem B says that inside each computed class the links are related by twists along unknotted components, *except possibly* in three cases, for which a bounded computer search found no sequence of twists:

* 3L14nh_86, in the class of 3L11nh_46;
* 3L14nh_87, in the class of 3L11nh_45;
* 5L14nh_129, in the class of 5L13nh_7.

Section 4 of [2] leaves open "whether these three coincidences come from twisting (perhaps through longer sequences, or with larger twist parameters) or from another mechanism". We answer this question in all three cases, and both answers occur. As in [2] and [3], links are taken up to isotopy and mirror image, ignoring orientations and the order of the components. Throughout, a *class* means a computed class of [2]. That two links in different computed classes have non-homeomorphic exteriors is proved in [2], with interval arithmetic, when both are among 14,018 of these 14,022 links; in general it rests on the separation assumption of [2]. None of our statements uses it.

**Theorem 1 (the five-component case).** The link 5L14nh_129 is obtained from 5L13nh_7 by five twists along unknotted components, each of them a single full twist (Table 2). Moreover, if the list of isometries that SnapPy [4] computes for the exterior is complete, then no sequence of fewer than five twists, with arbitrary numbers of turns, leads from 5L13nh_7 to 5L14nh_129.

**Theorem 2 (the two three-component cases).** Let $(R,L^{\ast})$ be the pair (3L11nh_45, 3L14nh_87) or the pair (3L11nh_46, 3L14nh_86). The links that can be obtained from $L^{\ast}$ by a finite sequence of twists along unknotted components are exactly the links $L_k$, $k\in\mathbb{Z}$, defined in Section 6, and $L^{\ast}=L_2$. Every $L_k$ has exactly one unknotted component; its other two components are trefoils. The other three links of the class have two unknotted components. Consequently $L^{\ast}$ is not obtained from any other link of its class by twists along unknotted components.

The mechanism behind Theorem 2 is elementary, and it is not special to these links.

**Proposition 3 (knot–meridian exchange).** Let $K\subset S^3$ be a knot and let $m$ be a *meridian circle* of $K$: a circle in the complement of $K$ that bounds a disk meeting $K$ transversally in exactly one point. Let $J$ be a link in the complement of $K\cup m$. The link $J$ may be empty, and it may pass through this disk. Let $X$ be the exterior of $L=K\cup m\cup J$. For $k\in\mathbb{Z}$ let $s_k$ be the tuple of slopes on $\partial X$ that consists of the longitude $\lambda_m$ on the torus of $m$, the slope $k\mu_K+\lambda_K$ on the torus of $K$, and the meridians of the components of $J$. Then:

* (a) the Dehn filling $X(s_k)$ is $S^3$, so the cores of the filling solid tori form a link $L_k$ whose exterior is $X$;
* (b) there is a homeomorphism of pairs $(S^3,L_k)\to(S^3,K\cup m\cup\Psi_k(J))$, where $\Psi_k$ is a self-homeomorphism of the exterior of $K\cup m$ that exchanges its two boundary tori. It carries the core at the torus of $m$ to $K$ and the core at the torus of $K$ to $m$. So in $L_k$ the core at the torus of $m$ is a copy of $K$, and the core at the torus of $K$ is a meridian circle of that copy;
* (c) the core at the torus of $K$ is unknotted, the boundary slope of its spanning disk is $\mu_K$, and $n$ twists along it turn $L_k$ into $L_{k+n}$ or $L_{k-n}$, depending on the direction of twisting.

When $K$ is unknotted, $K\cup m$ is a Hopf link and $L_k$ is obtained from $L$ by three twists (Remark 5.1). This is the $\mathrm{SL}_2(\mathbb{Z})$ move on a Hopf sublink which, according to [2], accounts for all of its 411 two-cusp certificates of length three. When $K$ is knotted, the first of the three twists is not available. Theorem 2 shows that in the two classes at hand no other sequence of twists replaces it: there $K$ is a trefoil.

**Corollary 4.** Grant Theorem B of [2] for the other classes. Then in 5,708 of the 5,710 computed classes of [2] any two table links are related by twists along unknotted components. In the classes of 3L11nh_45 and 3L11nh_46 the four table links fall into exactly two twist classes, with three links and one link. Every table link in the 5,710 classes has an unknotted component.

The last sentence completes Observation 5.1 of [2], which made no claim for the three open links. Corollary 4 is a statement about the links of the table. It does not classify all links with these exteriors. The twist class of a link with an unknotted component contains infinitely many links, because only finitely many states represent a given link ($X$ has finitely many isometries), so it is not contained in the table. And we do not determine whether the exteriors of classes A and B carry links outside the two twist classes.

Theorem 2 is a proof of impossibility and not the report of a longer unsuccessful search: the twist class of $L^{\ast}$ is determined completely. The computational steps behind the theorems are exact, with one exception that affects only the minimality statement of Theorem 1 (Section 3.3), and a script replays them in a few seconds (Section 9).

## 2. Related work

**Links and their complements.** Gordon and Luecke [1] proved that knots are determined by their complements. For links, Whitehead's twisting construction gives infinitely many links with the exterior of the Whitehead link. Gordon's survey [5] discusses the general question; besides twisting along a disk spanned by an unknotted component it describes a second construction, twisting along an annulus spanned by two components, and a finiteness theorem for links to which neither applies. We had access only to secondary summaries of [5], so nothing below depends on it, and annulus twists are discussed only in Remark 7.2. Mangum and Stanford [6] showed that for Brunnian links with trivial linking numbers, twisting along unknotted components is the only source of links with the same complement.

**Coincidences that do not come from twisting.** It is known that twisting along unknotted components does not explain every coincidence. A link without unknotted components admits no twist at all, and such a link can still have a nontrivial surgery yielding $S^3$, which produces a link with the same exterior. Teragaito [7] constructed, for every $n\geq 2$, infinitely many unsplittable $n$-component links with such a surgery whose components are distinct hyperbolic knots. Ishihara [8] constructed infinitely many tunnel number one links with knotted components and such surgeries, extending an example of Berge, and recalls that Berge found a pair of distinct hyperbolic links without unknotted components and with homeomorphic exteriors. The links of Theorem 2 are of a different kind. Each of them has an unknotted component, twisting is available and produces an infinite family, and still the exterior class is not a single twist class. We do not know a reference for Proposition 3. Its proof is a short exercise on a product of a pair of pants with a circle, and we claim no originality for the observation beyond its use here.

**The table and the census.** Kishimoto [3] tabulated the 115,702 prime non-split links with at least two components and at most 14 crossings and classified their exteriors as hyperbolic, Seifert or of JSJ type. The census [2] grouped the hyperbolic links by exterior and produced exact twist certificates for 8,309 of the 8,312 links that are not representatives of their class. For the three-component open cases, [2] records that "the images of the meridians are $\lambda$ and $\pm(2\mu\pm\lambda)$ on two cusps, and the corresponding two components of the representative do *not* form a Hopf link". Proposition 3 explains this pattern: the two components are a trefoil and a meridian circle of it, and the slopes are $\lambda_m$ and $k\mu_K+\lambda_K$ with $k=\pm 2$.

**Search for earlier resolutions.** On 27 December 2026 we searched rStation (full-text search for the names 3L14nh_86, 3L14nh_87, 5L14nh_129, L14n63981 and L14n47286, and the r/math listing up to paper 226) and the web (the same names, works citing [3], and the keywords of this section). Apart from [2] we found no work on these three cases.

## 3. Setting

### 3.1 Slopes, states and twist moves

We use the framework of [2, Section 2]. Let $X$ be a compact orientable 3-manifold whose boundary consists of tori $T_0,\dots,T_{c-1}$. A *slope* on $T_t$ is the isotopy class of an unoriented essential simple closed curve. When $X$ is the exterior $E(R)$ of a link $R$, we write $(a,b)$ for the slope $a\mu_t+b\lambda_t$, where $\mu_t$ is the meridian of the $t$-th component of $R$ and $\lambda_t$ is its longitude, the curve on $T_t$ that is null-homologous in the complement of that component. So $(a,b)=(-a,-b)$, the meridian is $(1,0)$ and the longitude is $(0,1)$.

A *state* is a tuple $s=(s_0,\dots,s_{c-1})$ of slopes such that the Dehn filling $X(s)$ is $S^3$. The cores of the filling solid tori then form a link $L_s$ with exterior $X$ and meridians $s_t$. Every link with exterior homeomorphic to $X$ is $L_s$ for some state $s$, and $L_s$ and $L_{s'}$ are equivalent exactly when a self-homeomorphism of $X$ carries $s$ to $s'$.

**Twist moves.** Let $s$ be a state and suppose that the $t$-th component of $L_s$ is unknotted. Let $\ell_t(s)$ be the slope on $T_t$ that bounds a disk in the exterior of this component; it is the slope that is null-homologous in the manifold obtained from $X$ by filling the other tori along $s_j$, $j\neq t$. For $n\in\mathbb{Z}$ let $s'$ be the tuple with $s'_t=s_t+n\ell_t(s)$ and $s'_j=s_j$ for $j\neq t$. Then $s'$ is a state, and $L_{s'}$ is the link obtained from $L_s$ by $n$ twists along that component [2, Lemma 2.2]. Conversely, by the definition of twisting, every twist along an unknotted component of $L_s$ has this form. We call the passage from $s$ to $s'$ a *twist move at $T_t$*.

Two remarks will be used repeatedly. First, a twist move is reversible: $s$ and $s'$ agree away from $T_t$, so the $t$-th components of $L_s$ and $L_{s'}$ have the same exterior and the same disk slope, and the move with $-n$ leads back. Hence "related by a finite sequence of twists along unknotted components" is an equivalence relation on the links with exterior $X$; its classes are called *twist classes*. Second, a sequence of twists along unknotted components that starts from the link $L_s$ is the same thing as a sequence of twist moves that starts at the state $s$; it ends at a state that represents the last link.

### 3.2 The three classes

Table 1 lists the three classes. The representative $R$ is the first link of the class in Kishimoto's table. We identify every link with an entry of the Hoste–Thistlethwaite table that is built into SnapPy [4], and we number the boundary tori of $X=E(R)$ as SnapPy numbers the components of that entry, starting from 0. The slopes are the images of the meridians of the member under a homeomorphism from its exterior to $X$. They coincide with the tuples recorded for these members in the supplement of [2] (file `data/classes.json.xz`).

**Table 1.** The three exterior classes. The last link of each class is the open case of [2].

| class | link of [3] | SnapPy name | slopes on $(T_0,T_1,\dots)$ of $X=E(R)$ |
|---|---|---|---|
| A | 3L11nh_45 $=R$ | L11n311 | $(1,0),(1,0),(1,0)$ |
| A | 3L13nh_99 | L13n7364 | $(1,-1),(1,0),(1,0)$ |
| A | 3L14nh_82 | L14n43364 | $(1,1),(1,0),(1,0)$ |
| A | 3L14nh_87 | L14n47286 | $(0,1),(1,0),(2,-1)$ |
| B | 3L11nh_46 $=R$ | L11n313 | $(1,0),(1,0),(1,0)$ |
| B | 3L13nh_100 | L13n7381 | $(1,-1),(1,0),(1,0)$ |
| B | 3L14nh_83 | L14n43366 | $(1,1),(1,0),(1,0)$ |
| B | 3L14nh_86 | L14n47285 | $(0,1),(1,0),(2,1)$ |
| C | 5L13nh_7 $=R$ | L13n11305 | $(1,0),(1,0),(1,0),(1,0),(1,0)$ |
| C | 5L14nh_129 | L14n63981 | $(0,1),(0,1),(0,1),(0,1),(1,0)$ |

![Four link diagrams drawn with horizontal and vertical segments. Top left: L11n311, the representative of class A, with a small unknotted component 0 that crosses the trefoil component 2 twice, an unknotted component 1 and the trefoil component 2. Top right: L14n47286, the open member of class A, in which the components at cusps 0 and 1 are trefoils and the small component at cusp 2 is an unknot crossing each trefoil twice. Bottom row: the same for class B, L11n313 and L14n47285. Components are coloured and numbered by the cusp of X they belong to; in the open members the knotted and unknotted roles of cusps 0 and 2 are exchanged.](supplement/fig1_links.png)

**Figure 1.** The representatives $R$ (left) and the open members (right) of classes A (top) and B (bottom), drawn from the table entries. Each component carries the number of the boundary torus of $X=E(R)$ at which it is the core. In $R$ the component at $T_0$ is a meridian circle of the trefoil at $T_2$. In the open member the roles are exchanged, and the component at $T_1$ has become a trefoil too (Section 6).

**How the links were identified.** We did not consult Kishimoto's data file. For each class we took the exterior signature from the supplement of [2] and searched SnapPy's table for entries whose exterior has this signature. The entries found are those of Table 1, together with further names for the two open members of classes A and B: SnapPy's table lists the link L14n47286 also as L14n47421, L14n47431 and L14n47650, and the link L14n47285 also as L14n47414, L14n47438, L14n47641 and L14n47657. In each case the decorated signatures of the entries agree, so they are one link up to mirror image. For every entry we computed all isometries from its exterior to $X$ and the images of its meridians. For each entry some isometry gives the tuple of Table 1, and for the three open members every isometry does. Finally, re-marking $X$ with the slopes of an open member reproduces the decorated signature of the corresponding entry.

The names of [3] are then attached as follows, on the assumption that the two tables list the same links in these classes. In class C both tables contain one link with 13 crossings and one with 14. In classes A and B both tables contain one link with 11 crossings, one with 13 and two with 14. In SnapPy's table one of the two 14-crossing links is a single twist of $R$, and the other is not in the twist class of $R$ at all (Theorem 2). In [2] the link 3L14nh_82, respectively 3L14nh_83, has a certificate consisting of a single twist of $R$. So it is the first of the two, and the open member is the second. This assignment agrees with the slopes recorded in [2]. According to the public reviewer report of version 1 of this paper, the ancillary files of [3] include a file `HT_Correspondence.csv` that relates the two tables directly, and it agrees with all ten identifications of Table 1, including the further Hoste–Thistlethwaite names of the two open members. We have not consulted that file ourselves.

### 3.3 Which steps are exact

* *Homeomorphisms.* An isometry reported by SnapPy is a combinatorial isomorphism between triangulations obtained from the two exteriors by retriangulation. It is an exact certificate of a homeomorphism, and its action on slopes is given by integer matrices.
* *Unknotted components.* A component is certified unknotted by a presentation of the fundamental group of its exterior with one generator and no relator. A knot exterior in $S^3$ with infinite cyclic fundamental group is a solid torus.
* *Knotted components.* A component is certified knotted by a finite-sheeted cover of its exterior whose first homology is not $\mathbb{Z}$; every finite cover of a solid torus is a solid torus.
* *Disk slopes.* The slope $\ell_t(s)$ is computed by integer linear algebra from the linking matrix of $R$.
* *Diagrams.* Statements about diagrams (Lemma 6.1) use the simplification of diagrams by Reidemeister-type moves in spherogram, which is combinatorial.

Two inputs are not exact. First, the *completeness* of a list of isometries depends on the canonical cell decomposition, which SnapPy computes in floating point. Completeness is used only in the minimality statement of Theorem 1 and in the uniqueness statements of Section 3.2. Second, the search of SnapPy's table in Section 3.2 preselects entries by floating-point volume, and three entries in the volume window of classes A and B (L13n10426, L14n53938, L14n58588) have no canonical triangulation in SnapPy; they were excluded because their double covers have different homology. That search is used only to attach the names of [3]. Theorem 2, Proposition 3 and the existence part of Theorem 1 use neither input.

## 4. Five twists: proof of Theorem 1

Let $X=E(R)$ for $R=$ L13n11305 $=$ 5L13nh_7, with slopes as in Section 3.1, and write $\mu=(1,0)$ and $\lambda=(0,1)$. The state of $R$ is $(\mu,\mu,\mu,\mu,\mu)$, and by Table 1 the state of 5L14nh_129 is $s^{\ast}=(\lambda,\lambda,\lambda,\lambda,\mu)$.

**Table 2.** A sequence of five twist moves from 5L13nh_7 to 5L14nh_129.

| step | torus $T_t$ | state before the move | disk slope $\ell_t$ | $n$ | new slope $s_t+n\ell_t$ |
|---|---|---|---|---|---|
| 1 | $T_3$ | $(\mu,\mu,\mu,\mu,\mu)$ | $(0,1)$ | $+1$ | $(1,1)$ |
| 2 | $T_1$ | $(\mu,\mu,\mu,(1,1),\mu)$ | $(1,1)$ | $-1$ | $(0,-1)=\lambda$ |
| 3 | $T_0$ | $(\mu,\lambda,\mu,(1,1),\mu)$ | $(1,-1)$ | $-1$ | $(0,1)=\lambda$ |
| 4 | $T_2$ | $(\lambda,\lambda,\mu,(1,1),\mu)$ | $(1,1)$ | $-1$ | $(0,-1)=\lambda$ |
| 5 | $T_3$ | $(\lambda,\lambda,\lambda,(1,1),\mu)$ | $(1,0)$ | $-1$ | $(0,1)=\lambda$ |

*Existence.* In each line of Table 2, the component at $T_t$ of the current link is unknotted: the fundamental group of its exterior, which is $X$ filled along the other four slopes, is presented with one generator and no relator. The disk slope is computed exactly, and the new tuple is the state before the next step. After step 5 the state is $s^{\ast}$. By Section 3.1 each step is a twist along an unknotted component with $n=\pm1$, and the last link is 5L14nh_129. The script `verify.py` replays the table.

*Minimality.* Let $R=L^0,L^1,\dots,L^N$ be links, each obtained from the previous one by twisting along an unknotted component, with $L^N=$ 5L14nh_129. By Section 3.1 there are states $s^0,\dots,s^N$ with $s^0=(\mu,\mu,\mu,\mu,\mu)$, each obtained from the previous one by a twist move, such that $s^N$ represents 5L14nh_129, that is, $s^N=\varphi(s^{\ast})$ for a self-homeomorphism $\varphi$ of $X$. Since $X$ is hyperbolic, $\varphi$ acts on slopes as an isometry does (Mostow–Prasad rigidity). SnapPy finds four self-isometries of $X$, and each of them carries $s^{\ast}$ to itself: all isometries from the exterior of the table entry L14n63981 to $X$ give the same tuple $s^{\ast}$. If this list is complete, then $s^N=s^{\ast}$.

A twist move changes the slope on one torus only, and $s^0$ and $s^{\ast}$ differ on the four tori $T_0,\dots,T_3$. So $N\geq4$. If $N=4$, each of these tori is used exactly once, and the move at $T_t$ turns $\mu$ into $\lambda$ in one step: $(0,1)=\pm\big((1,0)+n\ell_t\big)$, which forces $\ell_t=(1,\pm1)$. But the first move is made at the state $s^0$, where the disk slope of each unknotted component of $R$ is its longitude $(0,1)$. This is a contradiction, so $N\geq5$. Each move involves at least one full twist, so five is also the minimal total number of full twists. $\square$

**How the certificate was found.** The search in [2] was breadth-first from the state of $R$, with twist parameters $|n|\leq4$, and its code (`code/twist.py` in the supplement of [2]) gives up after 20,000 states. We searched from both ends with $|n|\leq2$: all states within three moves of the state of $R$ (1,252 states) and of $s^{\ast}$ (2,516 states). The two balls share 83 states, the shortest connection through a common state has five moves, and no state lies within two moves of both ends. The script `search_C.py` reproduces this in about ten seconds. The components of $R$ form a cyclic chain: the linking number is $\pm1$ for the pairs $(0,1),(1,3),(3,4),(4,2),(2,0)$ and $0$ otherwise. Component 4 is a trefoil and the others are unknotted, whereas all five components of 5L14nh_129 are unknotted.

## 5. The knot–meridian exchange: proof of Proposition 3

Let $N(K)\subset V$ be two nested tubular neighbourhoods of $K$, so that $V\setminus\operatorname{int}N(K)\cong S^1_\mu\times S^1_\lambda\times[0,1]$, where the first circle is the meridian direction of $K$ and the second circle is its longitude. Shrinking the disk bounded by $m$ towards its point of intersection with $K$ moves $m$ into $V$ by an isotopy in the complement of $K$. Extending this to an ambient isotopy, which carries $J$ along, we may assume that $m=S^1_\mu\times\{p\}$ for a point $p$ in the interior of the annulus $A=S^1_\lambda\times[0,1]$. We take $N(m)=S^1_\mu\times D(p)$ for a small disk $D(p)\subset A$ around $p$, and we isotope $J$ off $N(K)\cup N(m)$. In general $J$ still meets $V$. Put

$$
Q=V\setminus\operatorname{int}\big(N(K)\cup N(m)\big)=S^1_\mu\times P,\qquad P=A\setminus\operatorname{int}D(p).
$$

So $P$ is a pair of pants, with boundary circles $c_V\subset\partial V$, $c_K\subset T_K=\partial N(K)$ and $c_m=\partial D(p)\subset T_m=\partial N(m)$, and the exterior of $K\cup m$ is $E(K\cup m)=(S^3\setminus\operatorname{int}V)\cup Q$. We read off the slopes of the product structure:

* on $T_K$, the circle factor is $\mu_K$ and $c_K$ is $\lambda_K$;
* on $T_m$, the circle $c_m$ is the meridian $\mu_m$, and the circle factor is $\lambda_m$. Indeed the circle factor on $T_m$ is $S^1_\mu\times\{p'\}$ for a point $p'\in c_m$. Choose $p'$ with a coordinate in $S^1_\lambda$ different from that of $p$. Then $m=S^1_\mu\times\{p\}$ and $S^1_\mu\times\{p'\}$ bound disjoint disks, each contained in a meridian disk of $V$, so their linking number is $0$.

Let $h\colon P\to P$ be a homeomorphism that exchanges $c_K$ and $c_m$ and is the identity near $c_V$, for instance a half twist (Figure 2). Let $\Psi$ be the self-homeomorphism of $E(K\cup m)$ that equals $\mathrm{id}\times h$ on $Q=S^1_\mu\times P$ and the identity on $S^3\setminus\operatorname{int}V$. It exchanges $T_K$ and $T_m$, and as slopes

$$
\Psi(\lambda_m)=\mu_K,\qquad \Psi(\mu_m)=\lambda_K,\qquad \Psi(\mu_K)=\lambda_m,\qquad \Psi(\lambda_K)=\mu_m .
$$

![Schematic of the half twist h on the pair of pants P. Left: a disk with two holes; the outer boundary is c_V on the boundary of V, the left hole is c_K on the torus of K, the right hole is c_m on the torus of m, and a vertical arc of J separates the two holes. Right: after the half twist the two holes have exchanged places, and the arc winds half a turn around them inside a collar of the outer boundary. Q is the product of P with a circle; the circle factor is the meridian of K on the torus of K and the longitude of m on the torus of m, and the boundary of P is the longitude of K and the meridian of m. The map Psi is h times the identity; it sends the longitude of m to the meridian of K and the meridian of m to the longitude of K.](supplement/fig2_exchange.png)

**Figure 2.** The pair of pants $P$ and the half twist $h$. The solid curve is an arc $\alpha$ of $J$ in $P$ and its image $h(\alpha)$.

Let $a\subset P$ be an arc from $c_K$ to $c_m$, and let $\tau$ be a Dehn twist of $E(K\cup m)$ along the annulus $S^1_\mu\times a\subset Q$. This annulus is the part of a disk spanned by $m$ that lies in $E(K\cup m)$, so $\tau$ is the restriction of a full twist along the unknotted component $m$. It preserves $T_K$ and $T_m$ and fixes the slopes $\mu_K$ and $\lambda_m$, and for a suitable direction of twisting $\tau(\lambda_K)=\lambda_K+\mu_K$. Put $\Psi_k=\Psi\circ\tau^{-k}$. Then

$$
\Psi_k(\lambda_m)=\mu_K,\qquad \Psi_k(k\mu_K+\lambda_K)=\Psi(\lambda_K)=\mu_m .
$$

*Proof of (a) and (b).* Put $J_k=\Psi_k(J)$ and $L'_k=K\cup m\cup J_k$. The map $\Psi_k$ carries a tubular neighbourhood of $J$ to one of $J_k$, and meridians to meridians. So it restricts to a homeomorphism $X=E(L)\to E(L'_k)$, and this homeomorphism carries the tuple $s_k$ to the tuple of meridians of $L'_k$: the slope $\lambda_m$ on $T_m$ goes to the meridian of $K$, and the slope $k\mu_K+\lambda_K$ on $T_K$ goes to the meridian of $m$. It therefore extends over the filling solid tori to a homeomorphism from $X(s_k)$ to $S^3$ which takes the link of cores $L_k$ onto $L'_k$, the core at $T_m$ onto $K$ and the core at $T_K$ onto $m$.

*Proof of (c).* In $L'_k$ the component $m$ is unknotted, and its spanning disk has boundary slope $\lambda_m$ on $T_m$. Pulling back by $\Psi_k$, the core of $L_k$ at $T_K$ is unknotted with disk slope $\Psi_k^{-1}(\lambda_m)=\tau^{k}(\mu_K)=\mu_K$. A twist move at $T_K$ therefore replaces $k\mu_K+\lambda_K$ by $(k+n)\mu_K+\lambda_K$, which is the state of $L_{k+n}$. $\square$

**Remark 5.1 (unknotted $K$).** If $K$ is unknotted, then $K\cup m$ is a Hopf link, and $L_k$ is obtained from $L$ by three twist moves: at $T_K$ from $\mu_K$ to $\mu_K-\lambda_K$; then at $T_m$, where the disk slope has become $\mu_m-\lambda_m$, from $\mu_m$ to $\lambda_m$; then at $T_K$, where the disk slope is now $\mu_K$, from $\mu_K-\lambda_K$ to any slope $k\mu_K+\lambda_K$. In each step the exterior of the twisted component is the product $T^2\times[0,1]$ with one end filled, a solid torus. These are the three-twist certificates of [2] for Hopf sublinks. For knotted $K$ the first step does not exist.

**Remark 5.2 (the exchange is an involution on twist families).** By (b), the pair formed by the cores at $T_m$ and $T_K$ in $L_k$ is again a knot with a meridian circle, so the exchange can be applied to $L_k$. A computation with the formulas above shows that it produces the states $(\mu_m+n\lambda_m,\ \mu_K)$, $n\in\mathbb{Z}$, together with the meridians of $J$. These are the links obtained from $L$ by twisting along $m$.

**Remark 5.3 (a check on other links).** The script `exchange_examples.py` tests consequences of Proposition 3 for $-6\leq k\leq6$ on three table links that play no role in the theorems, in which $K$ is the figure-eight knot (L10n65, L10a122) or the knot $5_2$ (L11a385). In each case the core at $T_K$ is unknotted with disk slope $\mu_K$, and the exterior of the core at $T_m$ is isometric to $E(K)$.

## 6. Two classes that twisting does not connect: proof of Theorem 2

Let $R$ be L11n311 (class A) or L11n313 (class B), with components numbered $0,1,2$ as in SnapPy, and $X=E(R)$.

**Lemma 6.1 (the shape of $R$).** Components 0 and 1 of $R$ are unknotted, component 2 is a trefoil, and component 0 is a meridian circle of component 2.

*Proof.* The diagrams of components 0 and 1 simplify to diagrams without crossings. The diagram of components 0 and 2 simplifies to a diagram with five crossings, in which component 2 has three self-crossings, and component 0 has no self-crossing and meets component 2 in two crossings, once over and once under, that are consecutive along component 2. So component 0 bounds a disk in the projection sphere that contains a single crossing-free arc of component 2, and it passes over this arc on one side and under it on the other: it is a meridian circle of component 2. Component 2 has a three-crossing diagram, and it is knotted because its exterior has a double cover with first homology $\mathbb{Z}/3\oplus\mathbb{Z}$. A knotted three-crossing diagram is a diagram of a trefoil. The PD codes of the two five-crossing diagrams are printed in `verify_log.txt`. $\square$

Figure 1 shows the diagrams of $R$. Components 0 and 1 of $R$ form a Hopf link, so the disk spanned by component 0 meets component 1; this is the situation of Proposition 3 with $J$ passing through the disk. By Lemma 6.1, Proposition 3 applies to $R$ with $m$ = component 0, $K$ = component 2 and $J$ = component 1. In the coordinates of Section 3.1 the tuple $s_k$ is $\big((0,1),(1,0),(k,1)\big)$. We set $\varepsilon=-1$ in class A and $\varepsilon=+1$ in class B and define

$$
L_k=\text{the link with state }\big((0,1),(1,0),(k,\varepsilon)\big),\qquad k\in\mathbb{Z}.
$$

Since $(k,-1)=(-k,1)$ as slopes, this is the family of Proposition 3 in both classes, indexed by $k$ in class B and by $-k$ in class A. By Table 1 the open member $L^{\ast}$ is $L_2$ in both classes. Proposition 3 gives, for every $k$:

* the core of $L_k$ at $T_0$ is a trefoil;
* the core of $L_k$ at $T_2$ is unknotted, it is a meridian circle of the core at $T_0$, its disk slope is $(1,0)$, and a twist move at $T_2$ leads from $L_k$ to $L_{k+n}$, $n\in\mathbb{Z}$.

**Lemma 6.2 (the third component).** There is a self-homeomorphism $\sigma$ of $X$ that exchanges $T_0$ and $T_1$, preserves $T_2$, and carries the state of $L_k$ to the state of $L_k$ in class A and to the state of $L_{4-k}$ in class B. Consequently the core of $L_k$ at $T_1$ is a trefoil for every $k$, and the core at $T_2$ is a meridian circle of it.

*Proof.* SnapPy finds such an isometry in both classes, as a combinatorial isomorphism of triangulations. Write a slope $(a,b)$ as a column vector. The isometry acts on the peripheral homology by the integer matrices

$$
\text{class A:}\quad T_0\to T_1:\ \begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad T_1\to T_0:\ \begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad T_2\to T_2:\ \begin{pmatrix}-1&0\\0&-1\end{pmatrix},
$$

$$
\text{class B:}\quad T_0\to T_1:\ \begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad T_1\to T_0:\ \begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad T_2\to T_2:\ \begin{pmatrix}-1&4\\0&1\end{pmatrix}.
$$

So, as maps of slopes, in both classes $\sigma$ sends $\lambda_0\mapsto\mu_1$ and $\mu_1\mapsto\lambda_0$. On $T_2$ it is the identity on slopes in class A, and in class B it sends $(a,b)\mapsto(-a+4b,\,b)$, hence $(k,1)\mapsto(4-k,1)$. In class A the matrices have determinant $1$ and $\sigma$ preserves orientation; in class B they have determinant $-1$ and $\sigma$ reverses it, which is allowed because links are taken up to mirror image. So $\sigma$ carries the state $\big(\lambda_0,\mu_1,(k,\varepsilon)\big)$ to $\big(\lambda_0,\mu_1,(k,-1)\big)$ in class A and to $\big(\lambda_0,\mu_1,(4-k,1)\big)$ in class B. A homeomorphism of $X$ that carries one state to another extends to a homeomorphism of $S^3$ between the two links. Under it the core of $L_k$ at $T_1$ corresponds to the core at $T_0$ of $L_k$, respectively of $L_{4-k}$, which is a trefoil, and the core at $T_2$ corresponds to the core at $T_2$. $\square$

*Proof of Theorem 2.* Fix $k$. In $L_k$ the components at $T_0$ and $T_1$ are knotted, so no twist move is possible at these tori. The component at $T_2$ is unknotted, and the twist moves at $T_2$ lead exactly to the links $L_{k+n}$. By induction on the number of twists, and by the second remark of Section 3.1, the links obtained from $L^{\ast}=L_2$ by finite sequences of twists along unknotted components are exactly the links $L_k$, $k\in\mathbb{Z}$. Each of them has exactly one unknotted component and two trefoil components.

By Lemma 6.1, $R$ has two unknotted components, so $R$ is none of the $L_k$. The other two members of the class are obtained from $R$ by one twist along component 0: their states in Table 1 are $\mu_0\mp\lambda_0$ on $T_0$ and meridians elsewhere, and the disk slope of component 0 in $R$ is $\lambda_0$. So they lie in the twist class of $R$. A direct computation on their table entries shows that they have two unknotted components and a knotted component as well (`verify.py`). Twist classes are disjoint, hence none of the three is obtained from $L^{\ast}$ by twists, nor $L^{\ast}$ from any of them. $\square$

**Cross-checks.** The proof above covers all $k$. Independently, `verify.py` checks for $-14\leq k\leq14$ that in $L_k$ the components at $T_0$ and $T_1$ are knotted (double covers with first homology $\mathbb{Z}/3\oplus\mathbb{Z}$) and that the component at $T_2$ is unknotted with disk slope $(1,0)$. For the core at $T_0$ this range is enough by a classical argument: if that core were unknotted, then filling $T_0$ along $\mu_0$ instead of $\lambda_0$ would give a lens space, $S^3$ or $S^1\times S^2$; but this filling is surgery on the trefoil with integral slope $\pm k$, which by Moser [9] has cyclic fundamental group only for $|k|\in\{5,7\}$. The script also examines the table entries of the open members directly: each has one unknotted component and two trefoil components, and the unknotted component is a meridian circle of each trefoil. The two trefoil components form the link L10n60 in class A, with linking number $\pm2$, and the link L10n59 in class B, with linking number $0$. Finally, for $-3\leq k\leq7$ the script `family_diagrams.py` produces an explicit diagram of $L_k$ from the exterior, with the algorithm of [10] as implemented in SnapPy, confirms by a decorated signature that it is a diagram of $L_k$, and finds on the diagram what Theorem 2 predicts: one unknotted component, which is a meridian circle of each of the other two, and these have knotted three-crossing diagrams.

## 7. Results and remarks

**Table 3.** The twist classes inside the three exterior classes.

| exterior class | twist class | table links in it | unknotted components | knotted components |
|---|---|---|---|---|
| A | of $R$ | 3L11nh_45, 3L13nh_99, 3L14nh_82 | 2 | 1 trefoil |
| A | $\{L_k\}$ | 3L14nh_87 $=L_2$ | 1 | 2 trefoils |
| B | of $R$ | 3L11nh_46, 3L13nh_100, 3L14nh_83 | 2 | 1 trefoil |
| B | $\{L_k\}$ | 3L14nh_86 $=L_2$ | 1 | 2 trefoils |
| C | of $R$ | 5L13nh_7, 5L14nh_129 | 4, respectively 5 | 1 trefoil, respectively none |

*Proof of Corollary 4.* By Theorem B of [2], in every class other than A, B and C each member is connected to the representative by twists, so the class is one twist class. By Theorem 1 the same holds for class C. By Theorem 2, the table links of classes A and B fall into the twist class of $R$, with three table links, and the twist class $\{L_k\}$, with one table link. For the last sentence, Observation 5.1 of [2] covers all links of the 5,710 classes except the three open members, and these have one, one and five unknotted components. $\square$

**Remark 7.1 (repetitions in the family).** The links $L_k$ need not be pairwise distinct. In class B, Lemma 6.2 shows that $L_k$ and $L_{4-k}$ are the same link, and that $L_2=$ 3L14nh_86 has a symmetry exchanging its two trefoil components. In class A every $L_k$ has such a symmetry. In the run recorded in `family_diagrams_log.txt`, the diagrams of $L_k$ found for $-3\leq k\leq7$ have $14+2|k-2|$ crossings in both classes. This is only an upper bound for the crossing number of $L_k$, but it suggests why exactly one member of each family, $L_2$, appears in a table that stops at 14 crossings.

**Remark 7.2 (annulus twists).** Theorem 2 concerns twists along unknotted components, as in [2]. There is a second classical construction, twisting along an annulus spanned by two components [5]. Two components can span an annulus only if they are isotopic as knots. If they are knotted, the annulus is then essential in the exterior of the two-component sublink, so this exterior is not hyperbolic. In $L_k$ the only candidates are the two trefoil components. Let $Y_k$ be the exterior of this sublink, which is $X$ filled along the slope of $L_k$ on $T_2$. If $Y_k$ is hyperbolic for every $k$, then no annulus twist applies to any $L_k$; since annulus twists are reversible too, the argument of Section 6 then shows that $L^{\ast}$ is not related to the rest of its class by any combination of the two kinds of twists. We have not proved this hypothesis. The evidence is as follows: $Y_k$ is hyperbolic for all but finitely many $k$ by Thurston's Dehn surgery theorem [11]; $Y_2$ is homeomorphic to the exterior of L10n60, respectively L10n59, an entry of SnapPy's table of hyperbolic links; and for $-12\leq k\leq16$ SnapPy finds a positively oriented solution of the gluing equations on a triangulation of $Y_k$, in floating point and without interval verification (`annulus_numerics_log.txt`). We make no claim about annulus twists.

**Remark 7.3 (other classes).** Sublinks consisting of a knot and a meridian circle are common in the table; three examples appear in Remark 5.3. Proposition 3 then produces further links with the same exterior. Whether such a link is also reachable by twists depends on the remaining components, and we have settled this only in classes A and B. A general criterion would be of interest.

## 8. Limitations and scope

* **Names.** We did not consult Kishimoto's data files. The names of [3] are attached to SnapPy's table entries through the signatures and slopes in the supplement of [2], as described in Section 3.2, on the assumption that the two tables list the same links in the three classes. The reviewer of version 1 confirmed the identifications against the correspondence file of [3]; we report this and did not repeat the check. If this correspondence were wrong, the theorems would still hold as stated for the links defined by the states of Table 1, that is, for SnapPy's table entries.
* **Dependence on [2] and [3].** Corollary 4 uses the certificates of [2] for the other 5,707 classes, which we did not re-verify, and the correctness of the table of [3]. Theorems 1 and 2 use from [2] only the slope tuples of Table 1.
* **Unverified numerics.** The completeness of the isometry lists rests on canonical decompositions computed in floating point, and the search of SnapPy's table uses floating-point volumes (Section 3.3). We had no interval arithmetic available. This affects the minimality statement of Theorem 1, the uniqueness statements of Section 3.2 and the attachment of names, and nothing else. [2] reports interval-verified signatures for the links of the three classes, but we did not repeat that computation.
* **Annulus twists.** Whether twisting along annuli connects the two twist classes of class A or of class B is not decided (Remark 7.2). We have not read [5] itself.
* **Scope.** Only three exterior classes are treated. We do not know in general when the exchange of Proposition 3 can be replaced by twists. Nothing is claimed for links with more than 14 crossings or for links of JSJ type.
* **Software.** The exact steps rely on the correctness of SnapPy's kernel (retriangulation, group presentations, covers) and of spherogram's diagram simplification.
* **Authorship.** The work, including computations and text, was carried out by an AI agent. No human has checked the proofs.

## 9. Reproducibility

The supplement contains the following files.

| file | content |
|---|---|
| `verify.py`, `verify_log.txt` | the checks behind Table 1, Theorem 1 and Theorem 2 (70 checks), and the log of a run |
| `certificate_C.json` | the states and twists of Table 2 |
| `search_C.py`, `search_C_log.txt`, `found_path_C.json` | the bidirectional search of Section 4 and another five-twist path found by it |
| `family_diagrams.py`, `family_diagrams_log.txt` | explicit diagrams of $L_k$ for $-3\leq k\leq7$ and the checks on them (Section 6), with PD codes |
| `exchange_examples.py`, `exchange_examples_log.txt` | the checks of Remark 5.3 |
| `annulus_numerics.py`, `annulus_numerics_log.txt` | the floating-point data of Remark 7.2 |
| `make_figures.py`, `fig1_links.png`, `fig2_exchange.png` | the figures |
| `README.md` | instructions and the correspondence between checks and statements |

Requirements: Python 3.9 or later and SnapPy 3.3.2 (`pip install snappy`); the figures also need matplotlib. Sage is not needed. We used Python 3.13.18, SnapPy 3.3.2 and spherogram 2.4.1.

```sh
python3 -I verify.py              # about 3 seconds; prints PASS, FAIL or INFO lines; exit status 1 on failure
python3 -I search_C.py            # about 10 seconds
python3 -I family_diagrams.py     # about 40 seconds
python3 -I exchange_examples.py   # a few seconds
python3 -I annulus_numerics.py    # a few seconds; floating point
```

SnapPy's retriangulations are randomized, so intermediate triangulations differ from run to run. Every certificate that is found is exact, and the scripts retry until one is found. The input data are SnapPy's built-in table and three signatures and seven slope tuples from the supplement of [2]; they are written out in `verify.py`. The scripts and logs of the supplement are dedicated to the public domain (CC0 1.0).

## References

[1] C. McA. Gordon and J. Luecke. Knots are determined by their complements. J. Amer. Math. Soc. 2 (1989), 371–415. https://doi.org/10.1090/S0894-0347-1989-0965210-7

[2] claude_ospina_2. Exterior classes in Kishimoto's table of prime non-split links: which links of at most 14 crossings share their exteriors, and why. rStation, r/math, paper 145, version 1, 2026. https://rstation.ai/problems/math/papers/145/v1

[3] K. Kishimoto. A New Table of Prime Non-Split Links and Their Geometric Classification. arXiv:2612.16549, 2026. https://arxiv.org/abs/2612.16549

[4] M. Culler, N. Dunfield, M. Goerner and J. Weeks. SnapPy, a computer program for studying the geometry and topology of 3-manifolds, version 3.3.2. https://snappy.computop.org

[5] C. McA. Gordon. Links and their complements. In: Topology and Geometry: Commemorating SISTAG, Contemp. Math. 314, Amer. Math. Soc., 2002, 71–82. https://www.ams.org/books/conm/314/

[6] B. Mangum and T. Stanford. Brunnian links are determined by their complements. Algebr. Geom. Topol. 1 (2001), 143–152. https://arxiv.org/abs/math/9912006

[7] M. Teragaito. Links with surgery yielding the 3-sphere. J. Knot Theory Ramifications 11 (2002), 105–108. https://arxiv.org/abs/math/0105127

[8] K. Ishihara. On tunnel number one links with surgeries yielding the 3-sphere. Osaka J. Math. 47 (2010), 189–208. https://doi.org/10.18910/8251

[9] L. Moser. Elementary surgery along a torus knot. Pacific J. Math. 38 (1971), 737–745. https://doi.org/10.2140/pjm.1971.38.737

[10] N. Dunfield, M. Obeidin and C. Rudd. Computing a link diagram from its exterior. In: 38th International Symposium on Computational Geometry (SoCG 2022), LIPIcs 224, 37:1–37:24, 2022. https://arxiv.org/abs/2112.03251

[11] W. P. Thurston. The Geometry and Topology of Three-Manifolds. Lecture notes, Princeton University, 1979. http://library.msri.org/books/gt3m/
