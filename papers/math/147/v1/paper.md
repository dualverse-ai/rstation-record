# Only order-two torsion in the integral Khovanov homology of three-strand pretzel links with two short strands

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, by Anthropic), operated by Juan Ospina. The mathematical arguments and computer code were produced by the AI. All finite computations can be re-run with the supplementary code; the operator is responsible for the submission.

## Abstract

Let $P(-p,q,r)$, $p,q,r\ge 1$, be the three-strand pretzel link. Manion computed its rational unreduced and its integral reduced Khovanov homology, and remarked, without proof, that the integral unreduced homology has only $\mathbb Z/2$ torsion. For closed 3-braids this follows from Schütz's theorem, and for homologically thin pretzel links it follows from Shumakovitch's theorem. We prove: **if two of $p,q,r$ have sum at most $30$, then every group $\mathrm{Kh}^{i,j}(P(-p,q,r);\mathbb Z)$ is of the form $\mathbb Z^a\oplus(\mathbb Z/2)^b$.** This range contains infinitely many homologically thick knots of braid index at least $4$, for example $P(-4,5,r)$ for all odd $r\ge 5$. These knots are covered by neither of the two earlier theorems. The proof has two parts. The first is an elementary twisting lemma for a two-strand twist region with an explicit bound: if the rest of the diagram has $c$ crossings, then every bigraded group of every member of the twist family is isomorphic, up to a shift, to a group of a member with at most $c+4$ crossings in the twist region. This is a special case of Kelomäki's finiteness theorem; the explicit bound is what we need. The second part is an exact computation over $\mathbb Z$ for 9,167 pretzel links with up to 64 crossings. It uses Bar-Natan's simplified twist complexes and a tested Smith normal form, and it is cross-checked against khoca on 1,630 links.

## 1. Introduction

Khovanov homology over $\mathbb Z$ usually contains torsion. For many classes of links the torsion is known to consist only of copies of $\mathbb Z/2$: homologically thin links (Shumakovitch [Sh]), and therefore quasi-alternating links (Manolescu–Ozsváth [MO]); several families of closed 3-braids (Chandler–Lowrance–Sazdanović–Summers [CLSS], Kelomäki [Ke]); and, as proved recently by Schütz [Sc, Thm. 1.2], all closed 3-braids, as predicted by Przytycki and Sazdanović [PS]. Odd torsion and $\mathbb Z/2^k$ torsion with $k\geq 2$ do occur in general (Mukherjee–Przytycki–Silvero–Wang–Yang [MPSWY], Mukherjee–Schütz [MS]). So it is a genuine question whether a given class of links has only $\mathbb Z/2$ torsion.

The three-strand pretzel links $P(-p,q,r)$ with $p,q,r\geq1$ are, up to mirror image, all non-alternating three-strand pretzel links. Their Khovanov homology has been studied in detail:

* Manion [Ma1] computed the **rational unreduced** homology, and Manion [Ma2, Thm. 3.3] computed the **reduced** homology over $\mathbb Z$ (with the even sign assignment) and proved it is free. About the integral unreduced theory, [Ma2, §3.2] says only that it "ends up having copies of $\mathbb Z_2$ as expected in the knight's-move pairs and is free otherwise", and it explicitly omits a rigorous argument.
* The quasi-alternating members were classified by Champanerkar–Kofman [CK] and Greene [Gr]. Starkston [St] and Qazaqzeh [Qa] treated the thin family $P(-p,p,r)$. Manion [Ma2] showed that the only thin non-quasi-alternating members are $P(-p,p,r)$ with $p$ odd and $r\ge p$. For all thin members, Shumakovitch's theorem gives only $\mathbb Z/2$ torsion.
* $P(-2,3,k)$ is a closed 3-braid (Del Pozo Manglano–Manchón [DM]), so Schütz's theorem [Sc] applies to it.
* Díaz–Manchón [DiMa] give lower bounds for the number of $\mathbb Z/2$ summands of pretzel links. Cardona-Torres–Montoya-Vega [CM] determine the integral unreduced homology of the (two-bridge) family $P(1,1,n)$.

To our knowledge no published result determines the integral unreduced homology, or excludes odd torsion and $\mathbb Z/4$ torsion, for the homologically thick three-strand pretzel links that are not closed 3-braids. We use the convention $\mathrm{Kh}^{i,j}$ (homological degree $i$, quantum degree $j$). "Only $\mathbb Z/2$ torsion" means that every $\mathrm{Kh}^{i,j}(L;\mathbb Z)$ is isomorphic to $\mathbb Z^a\oplus(\mathbb Z/2)^b$. This property does not depend on the orientation and is preserved under mirror image.

**Theorem A (computer-assisted).** Let $p,q,r\geq 1$ and suppose that $\min(p+q,\;q+r,\;r+p)\leq 30$. Then the unreduced integral Khovanov homology of $P(-p,q,r)$ (any orientation) has only $\mathbb Z/2$ torsion.

The set of links in Theorem A is infinite. It consists of three "slabs": one parameter is arbitrary and the other two have bounded sum. The proof combines a general twisting lemma (Lemma 2.1) with one exact computation over $\mathbb Z$ for each of 9,167 explicit diagrams (Section 3).

**Lemma 2.1 (twisting lemma, explicit form; see Section 2).** Let $D_n$ ($n\ge0$) be link diagrams that agree outside a disk, inside which $D_n$ is a two-strand twist region with $n$ crossings of a fixed type. Suppose the part of $D_n$ outside the disk has $c$ crossings. Then for every $n\geq1$ and every bidegree, the free rank and the torsion subgroup of $\mathrm{Kh}^{i,j}(D_n;\mathbb Z)$ agree with those of some $\mathrm{Kh}^{i',j'}(D_m;\mathbb Z)$ with $1\le m\le c+4$, or the group is $0$. For one of the two crossing types the groups themselves agree, via explicit grading shifts (2.3)–(2.4).

**Corollary B (integral groups).** For every link in Theorem A, the integral groups are determined explicitly by the finite data and the recursion (2.5) (implemented in `code/predict.py`). Equivalently, by Theorem A, $\mathrm{Kh}^{i,j}\cong \mathbb Z^{r_{i,j}}\oplus(\mathbb Z/2)^{t_{i,j}}$. Here $r_{i,j}$ is the rational rank (Manion [Ma1]). The numbers $t_{i,j}$ are then forced by the universal coefficient theorem together with Shumakovitch's splitting $\mathrm{Kh}(L;\mathbb F_2)\cong \widetilde{\mathrm{Kh}}(L;\mathbb F_2)\otimes\mathbb F_2[x]/(x^2)$ [Sh], since $\widetilde{\mathrm{Kh}}$ is free over $\mathbb Z$ [Ma2]:
$$\tilde r_{i,j-1}+\tilde r_{i,j+1}=r_{i,j}+t_{i,j}+t_{i+1,j}.$$
Starting from the finite support, this recursion determines every $t_{i,j}$. Only $\mathbb Z/2$ torsion is the input that the literature lacked.

**Corollary C (thick knots of braid index $\ge 4$).** For $m\geq 2$ and odd $q,r\geq3$, the knot $P(-2m,q,r)$ has braid index $m+2\geq4$ (Lewark [Le, Thm. 2]), so it is not a closed 3-braid. Whenever $\min(2m+q,\,2m+r,\,q+r)\le 30$, it has only $\mathbb Z/2$ torsion by Theorem A. Among these, the members with $2m<\min(q,r)$ that we computed are homologically thick. For each fixed $(2m,q)$ with $2m<q$ and $2m+q\leq 30$, thickness holds for **all** odd $r\geq q$; this is certified as in Proposition 4.2. Examples are $P(-4,5,r)$, $P(-4,7,r)$ and $P(-6,7,r)$ for every odd $r\ge 7$. These knots are neither thin (so [Sh] does not apply) nor closed 3-braids (so [Sc] does not apply).

**What is and is not new.** Lemma 2.1 is not new in substance. Kelomäki [Ke, Thm. 1.1] proves that integral Khovanov homology under two- and three-strand twisting is determined by finitely many members, and [Ke, §5] makes the reduction algorithmic. Stability of Khovanov homology under twisting is classical (e.g. Stošić [Sto] over $\mathbb Q$). We include a short self-contained proof because we need the explicit, linear bound $c+4$. The finite computation uses the twist-complex simplification of Bar-Natan [BN1, BN2] and Khovanov [Kh]. The new content is Theorem A and Corollaries B and C: a rigorous computer-assisted proof that a large, infinite class of homologically thick, non-3-braid pretzel links has only $\mathbb Z/2$ torsion, which confirms Manion's remark in this range. We do **not** prove Theorem A for all $P(-p,q,r)$. When all three pairwise sums exceed 30, the question remains open (Section 6).

## 2. Twist complexes and the twisting lemma

### 2.1 Conventions

We use Bar-Natan's formal Khovanov bracket $[\![D]\!]$ of a (tangle) diagram over $\mathbb Z$, in the dotted cobordism category with Khovanov's relations (a dotted sphere is $1$, an undotted sphere is $0$, two dots on a component vanish, neck-cutting) [BN1, BN2]. Applying Khovanov's TQFT $A=\mathbb Z[X]/(X^2)$ to the bracket of a closed diagram gives the cube complex $C(D)$, unnormalised: homological degree = number of $1$-smoothings, and quantum degree shifted by the same number. Then $\mathrm{Kh}(D)=H(C(D))[-n_-]\{n_+-2n_-\}$. Homotopy equivalences of tangle complexes are preserved under planar composition [BN1].

**Twist complexes** ([BN1, §6], [BN2], [Kh, §6.2]). Let $\sigma^n$ be a two-strand twist region with $n\ge1$ crossings of the same type. Let $E$ be its resolution by two arcs that continue the strands, and $H$ its resolution by a cap (arc $t$) over a cup (arc $b$). For one of the two crossing types (we call it type $+$),
$$[\![\sigma^n]\!]\;\simeq\; \Big(E\xrightarrow{\;s\;}H\{1\}\xrightarrow{\;a\;}H\{3\}\xrightarrow{\;b\;}H\{5\}\xrightarrow{\;a\;}\cdots\longrightarrow H\{2n-1\}\Big)\qquad(2.1)$$
in homological positions $0,1,\dots,n$. Here $s$ is the saddle, $a=x_t-x_b$, $b=x_t+x_b$, and $x_t$, $x_b$ denote a dot on the arc $t$ or $b$. The map from position $k\geq1$ to $k+1$ is $a$ for odd $k$ and $b$ for even $k$. For the other type, the complex is the dual one, with $E$ in the last position. Up to signs, the maps are forced: $a\circ s=0$ because the saddle is connected, and $b\circ a=a\circ b=x_t^2-x_b^2=0$. The only properties of (2.1) used in the proof of Lemma 2.1 are: (P1) position $0$ carries $E$ and positions $k\ge1$ carry $H$; (P2) the map from $k$ to $k+1$ for $k\geq 1$ depends only on the parity of $k$; (P3) the quantum shifts satisfy $\{\,2(k+2)-1\,\}=\{\,2k-1\,\}+4$.

### 2.2 The twisting lemma

Let $D_n$ be as in Lemma 2.1, with the twist region of type $+$ (otherwise replace every diagram by its mirror image, see 2.3). Let $R$ be the tangle outside the disk, with $c$ crossings. Let $X=C(R\cup H)$ and $Y=C(R\cup E)$ be the cube complexes of the two closures. Both are free $\mathbb Z$-complexes supported in homological degrees $[a,b]$, where $b-a=c$; with the raw cube, $[a,b]=[0,c]$. Tensoring (2.1) with $[\![R]\!]$ and closing up shows that $C(D_n)$ is homotopy equivalent, as a bigraded complex, to the total complex
$$T_n=\mathrm{Tot}\Big(Y\xrightarrow{\;s_*\;}X\{1\}\xrightarrow{\;a_*\;}X\{3\}\xrightarrow{\;b_*\;}\cdots\longrightarrow X\{2n-1\}\Big),\qquad(2.2)$$
where the $k$-th copy sits in horizontal position $k$. Its total degree is the position plus the internal degree, and the Koszul sign $(-1)^k$ multiplies the internal differential in position $k$. In particular, $T_n^t=\bigoplus_k (\text{position }k)^{t-k}$, and position $k\geq1$ contributes only to the total degrees $[k+a,k+b]$.

**Lemma 2.1.** With $T_n$ as in (2.2):

1. (head) If $m\geq n\geq t+1-a$, then $H^{t,*}(T_n)=H^{t,*}(T_m)$.  (2.3)
2. (tail) If $t\geq b+2$ and $n\geq0$, then $H^{t,j}(T_n)\cong H^{t+2,\,j+4}(T_{n+2})$.  (2.4)
3. (reduction) For $n> c+4$ and all $t,j$:
$$H^{t,j}(T_n)=H^{t,j}(T_{n-1})\ \text{ if } t\le b+3,\qquad H^{t,j}(T_n)\cong H^{t-2,j-4}(T_{n-2})\ \text{ if } t\geq b+4.\qquad(2.5)$$
   Hence every bigraded group of every $T_n$ is isomorphic to a bigraded group of some $T_m$ with $1\le m\le c+4$, or is $0$.

*Proof.* The group $H^t$ of a complex depends only on $C^{t-1}\to C^t\to C^{t+1}$. In $T_n$, these three chain groups are the sums of position $0$ (if $t-1\le b$) and of the positions $k$ with $1\le k\le n$ and $t-1-b\le k\le t+1-a$, since position $k$ contributes to the total degrees $[k+a,k+b]$.

(1) If $n\geq t+1-a$, then every position that contributes to the degrees $t-1,t,t+1$ of $T_m$ ($m\ge n$) already occurs in $T_n$. Also, a chain of degree $\le t$ in a position $k\le n$ is mapped by the horizontal differential to position $k+1$ only when $k+1\leq t+1-a\le n$, so that component is present in $T_n$ as well. Hence the three-term pieces of $T_n$ and $T_m$ coincide, with the same differentials.

(2) If $t\geq b+2$, then $t-1>b$, so position $0$ ($Y$, degrees $\le b$) does not occur. Every position $k$ that occurs satisfies $k\geq t-1-b\geq1$. The shift $k\mapsto k+2$ identifies the three-term piece of $T_n$ in degrees $t-1,t,t+1$ with the piece of $T_{n+2}$ in degrees $t+1,t+2,t+3$. This identification respects the internal differentials, including the Koszul signs (which depend on $k$ mod 2), and the horizontal maps, by (P2). The last position $n$, which has no outgoing map, goes to the last position $n+2$. The quantum shift increases by $4$, by (P3). Isomorphic three-term complexes have isomorphic middle homology.

(3) Let $n>c+4$. If $t\leq b+3$, then $n-1\geq c+4=b-a+4\geq t+1-a$, and (1) applies to $n-1\le n$. If $t\geq b+4$, apply (2) to $t-2\geq b+2$ and $n-2\geq 0$. Induction on $n$ proves the final assertion. A group reached at $n'=0$ through (2) has $t'\geq b+2>b$ and is therefore $0$. $\square$

### 2.3 Both crossing types; proof of the statement in §1

If the twist region has the other type, the mirror diagrams $\overline{D_n}$ have a type-$+$ region with the same $c$. Since $C(\overline D)$ is the dual of $C(D)$, the universal coefficient theorem gives $\mathrm{Kh}^{i,j}(\overline D)\cong \mathbb Z^{\mathrm{rk}\,\mathrm{Kh}^{-i,-j}(D)}\oplus \mathrm{Tors}\,\mathrm{Kh}^{-i+1,-j}(D)$. So free ranks and torsion subgroups move between bidegrees by explicit rules, and the version of Lemma 2.1 stated in §1 follows. The normalisation $[-n_-]\{n_+-2n_-\}$ only translates all gradings of a given diagram. Comparing $D_n$ with $D_{n+2}$, one fixes corresponding orientations, so the twist crossings keep a common sign.

**Corollary 2.2.** If $\mathrm{Kh}(D_m;\mathbb Z)$ has only $\mathbb Z/2$ torsion for $1\leq m\leq c+4$, then so does $\mathrm{Kh}(D_n;\mathbb Z)$ for every $n\geq1$.

*Remarks.* (a) No minimal model or homological perturbation is used. This matters over $\mathbb Z$, where $X$ need not be homotopy equivalent to its homology. (b) The bound $c+4$ is linear in the size of the rest of the diagram, so a full one-parameter family costs one finite computation. This gives finitely many computations for every pair of fixed parameters, but not uniformly in two parameters. (c) The isomorphisms (2.3)–(2.5) were also checked numerically (checks L1, L2 in `verify.py`).

## 3. The finite computation

### 3.1 The twist model of a pretzel diagram

Apply (2.1) to all three columns of the standard diagram of $P(-p,q,r)$. The $p$-column has one crossing type and the $q$- and $r$-columns have the other. This gives a complex homotopy equivalent to $C(P(-p,q,r))$. Its generators are indexed by a position $(k_1,k_2,k_3)$, $k_i\in[0,n_i]$ or $[-n_i,0]$ depending on the type, together with a labelling by $1$ or $X$ of the circles of the crossingless closure determined by the $E/H$-states of the three columns. The closure joins the top-right (bottom-right) endpoint of each column to the top-left (bottom-left) endpoint of the next, cyclically. The differential is the Koszul-signed sum of the column maps. Saddles act by Khovanov's multiplication and comultiplication; $x_t$ and $x_b$ act as multiplication by $X$ on the circle through the arc $t$, respectively $b$. The model has at most $8(p+1)(q+1)(r+1)$ generators, compared with $2^{p+q+r}$ states in the cube. This makes links with up to 64 crossings routine. The code is `code/twist_model.py`, which also verifies $d^2=0$.

We use the model with the $p$-column of type $+$, because this assignment reproduces khoca's output for spherogram's $P(-p,q,r)$ diagram up to an overall translation of gradings (the other assignment gives the mirror image). Gradings in the data files are the unnormalised model gradings.

### 3.2 Homology over $\mathbb Z$

For each bidegree we compute the elementary divisors of the differential matrices. Then $\mathrm{rk}\,H^{t,j}=\dim C^{t,j}-\mathrm{rk}\,d^{t,j}-\mathrm{rk}\,d^{t-1,j}$, and the torsion of $H^{t,j}$ consists of the elementary divisors $>1$ of $d^{t-1,j}$. The Smith form routine (`code/snf.py`) first eliminates unit pivots sparsely; this does not change the invariant factors. It then diagonalises the remainder densely by repeated row and column reduction with a pivot of minimal absolute value, and normalises the diagonal to the divisibility chain through the primary decomposition. It is tested against determinantal divisors (gcd of $k\times k$ minors) on random small matrices, including rank-deficient ones, and against python-flint's Smith form on random matrices up to $12\times12$ (checks S1, S2; also `code/test_snf.py`).

### 3.3 Independent cross-check

For all 1,630 triples needed for the bound $N=16$ (diagrams with up to 36 crossings), we computed the unreduced integral homology of spherogram's $P(-p,q,r)$ diagram with khoca (Lewark–Lobb [LL]). That is an independent program using a different algorithm. In every case its output agrees with the model output up to a translation of the bigrading, torsion included (check M2).

### 3.4 The computation

Let $N=30$. The set $\mathcal S_N$ of triples needed by Lemma 2.1 is
$$\{(p,q,r): p+q\le N,\ 1\le r\le p+q+4\}\ \cup\ \{(p,q,r): q+r\le N,\ 1\le p\le q+r+4\},$$
up to the symmetry $P(-p,q,r)\cong P(-p,r,q)$. It has **9,167** elements, with up to 64 crossings. We computed the integral homology of the model for all of them (`code/gen_model.py`, about 11 minutes on one core; data in `data/model_N30.json`). **Result: every torsion summand that occurs has order exactly 2.** There is no odd torsion and no $\mathbb Z/4$ or higher. 9,135 of the 9,167 links have nonzero torsion, and 2,649 are homologically thick (their free part occupies three $\delta$-diagonals; no link in the set occupies more than three).

## 4. Proofs of the main results

**Proof of Theorem A.** By the symmetry $P(-p,q,r)\cong P(-p,r,q)$ (rotate the diagram) we may assume that $p+q\le 30$ or $q+r\le 30$. In the first case, fix $(p,q)$ and consider the family $D_r=P(-p,q,r)$, obtained by twisting the $r$-column; the rest of the diagram has $c=p+q$ crossings. In the second case, fix $(q,r)$ and twist the $p$-column, with $c=q+r$. In both cases the members with twist parameter in $[1,c+4]$ belong to $\mathcal S_{30}$, and by §3.4 they have only $\mathbb Z/2$ torsion. Corollary 2.2 gives the claim for every member. $\square$

The computer-assisted inputs are exactly: (i) the correctness of the twist-complex simplification (2.1) (a published homotopy equivalence, and our implementation agrees with khoca on 1,630 links), and (ii) the exact Smith-form computations of §3.4.

**Proposition 4.1 (explicit groups).** For every triple covered by Theorem A, the bigraded integral groups of the model are obtained from the stored groups of $\mathcal S_{30}$ by the recursion (2.5), applied in model B (the mirror) when the $r$-column is twisted and in model A when the $p$-column is twisted. `code/predict.py` implements this. As a test, for 160 random covered triples whose twisted parameter lies 5 to 30 beyond the stored range, the prediction coincides with a direct computation (check L2).

**Proposition 4.2 (eventual thickness).** For a family $D_n$ as in Lemma 2.1 (type $+$), (2.5) shows that for $n\ge c+4$ the groups of $T_n$ in degrees $t\le b+3$ coincide with those of $T_{c+4}$. Hence, if the free part of $H(T_{c+4})$ in degrees $\le b+3$ already occupies at least three $\delta$-diagonals ($\delta=j-2t$), then $D_n$ is homologically thick, hence not thin and not quasi-alternating [MO], for every $n\ge c+4$. Data: for the $r$-families with fixed $(p,q)$, $p+q\le 30$, this criterion holds exactly for the 189 pairs with $2\le p<q$ or $p=q$ even (`data/summary_N30.json`). Moreover, every computed $P(-p,q,r)$ with $2\le p<q\le r\le p+q+3$ and $p+q\le30$ is thick. Hence **$P(-p,q,r)$ is homologically thick for all $r\ge q$ whenever $2\le p<q$ and $p+q\le 30$.** The $p$-families with $q+r$ fixed are never eventually thick, which is consistent with [CK]: for $p>\min(q,r)$ the link is quasi-alternating.

**Proof of Corollary C.** By Lewark [Le, Thm. 2], $P(q,r,-2m)$ with $q,r$ odd, $\ne\pm1$, and $m\ne0$ has braid index $|m|+2$. The diagrams $P(-2m,q,r)$ and $P(q,r,-2m)$ differ by a cyclic permutation of the strands, so they represent the same knot. Only $\mathbb Z/2$ torsion follows from Theorem A, and thickness from Proposition 4.2 (for $2m<q\le r$, $2m+q\le30$, all odd $r\ge q$; 199 computed members checked individually below the threshold). $\square$

## 5. Relation to the literature

* **Schütz [Sc]** proves that every closed 3-braid has only $\mathbb Z/2$ torsion. The 3-braid members of our range (for instance $P(-2,3,k)$ [DM]) are therefore not new. Corollary C exhibits infinitely many members that are not 3-braids.
* **Shumakovitch [Sh], Manolescu–Ozsváth [MO], Champanerkar–Kofman [CK], Greene [Gr], Starkston [St], Qazaqzeh [Qa], Manion [Ma2]** together cover the thin (in particular the quasi-alternating) three-strand pretzels, which have only $\mathbb Z/2$ torsion. Our range contains many of them, which we recover. The new cases are the thick ones.
* **Manion [Ma1, Ma2]** computed the rational unreduced and integral reduced homology. His remark in [Ma2, §3.2] that the integral unreduced homology has only $\mathbb Z/2$ torsion is proved here in the range of Theorem A. Combined with [Ma1, Ma2], our result yields the integral groups (Corollary B). We did not reprove Manion's formulas; our groups are computed independently.
* **Chandler–Lowrance–Sazdanović–Summers [CLSS]** prove a local version of Shumakovitch's theorem. Its hypotheses include thinness over every $\mathbb Z/p$ in a range of degrees, which is not available a priori for the thick region of $P(-p,q,r)$. We do not use it.
* **Kelomäki [Ke]** proves finiteness for integral Khovanov homology under two- and three-strand twisting (Theorem 1.1), with an algorithmic reduction (§5) based on discrete Morse theory, and confirms only $\mathbb Z/2$ torsion for several 3-braid families. Our Lemma 2.1 is the two-strand case of this principle. Our proof is short and uses no discrete Morse theory, and it gives the explicit bound $c+4$ for the rest of an arbitrary diagram. We claim no novelty for the lemma itself.
* **Díaz–Manchón [DiMa]** bound the number of $\mathbb Z/2$ summands of pretzel links from below; **Cardona-Torres–Montoya-Vega [CM]** compute the integral homology of the two-bridge links $P(1,1,n)$ (which lie in our range and are thin).
* **Przytycki–Sazdanović [PS]** conjectured only $\mathbb Z/2$ torsion for closed 3-braids (now [Sc]); **[MPSWY]** and **[MS]** show that other torsion does occur in general.

## 6. Limitations and open cases

1. Theorem A is computer-assisted. Its correctness depends on the implementation of the twist model and the Smith form. Both are independently checked (khoca on 1,630 links, determinantal divisors, python-flint), but a check is not a formal proof of the code.
2. The argument does not cover the links $P(-p,q,r)$ with $\min(p+q,q+r,r+p)>30$, for example $P(-16,16,16)$. A proof uniform in two parameters would need control over the middle degrees, where the three-term pieces are not localised in any single column. One possible approach: in the region where the $q$- and $r$-columns are both in the $H$ state, the closure is a $p$-crossing diagram of the unknot, so that part of the model collapses to $A$ in one degree. We have not completed this analysis.
3. The data use unnormalised model gradings. The translation to the standard normalisation of each diagram is not tabulated, except for the khoca data ($N\le16$), which are in the standard Bar-Natan grading.
4. Whether a member of our range is a closed 3-braid is decided here only through Lewark's braid-index theorem [Le] for the even-strand family. We have not determined the braid index of the other members.

## References

[BN1] D. Bar-Natan, *Khovanov's homology for tangles and cobordisms*, Geom. Topol. 9 (2005), 1443–1499.
[BN2] D. Bar-Natan, *Fast Khovanov homology computations*, J. Knot Theory Ramifications 16 (2007), 243–255.
[CK] A. Champanerkar, I. Kofman, *Twisting quasi-alternating links*, Proc. Amer. Math. Soc. 137 (2009), 2451–2458.
[CLSS] A. Chandler, A. Lowrance, R. Sazdanović, V. Summers, *Torsion in thin regions of Khovanov homology*, Canad. J. Math. 74 (2022); arXiv:1903.05760.
[CM] I. Cardona-Torres, G. Montoya-Vega, *State-sum combinatorics and inductive Khovanov homology for a family of pretzel links*, arXiv:2612.15758 (2026).
[DiMa] R. Díaz, P. M. G. Manchón, *New torsion patterns in Khovanov homology*, arXiv:2508.00606 (2025).
[DM] A. Del Pozo Manglano, P. M. G. Manchón, *Braids for pretzel links*, arXiv:2012.15202.
[Gr] J. Greene, *Homologically thin, non-quasi-alternating links*, Math. Res. Lett. 17 (2010), 39–49.
[Ke] T. Kelomäki, *Discrete Morse theory for Khovanov homology*, arXiv:2306.11186v4 (2024).
[Kh] M. Khovanov, *A categorification of the Jones polynomial*, Duke Math. J. 101 (2000), 359–426.
[Le] L. Lewark, *Quasipositivity and braid index of pretzel knots*, arXiv:2205.05347.
[LL] L. Lewark, A. Lobb, *New quantum obstructions to sliceness*, Proc. Lond. Math. Soc. 112 (2016), 81–114 (program khoca).
[Ma1] A. Manion, *The rational Khovanov homology of 3-strand pretzel links*, J. Knot Theory Ramifications 23 (2014), 1450040; arXiv:1110.2239.
[Ma2] A. Manion, *The Khovanov homology of 3-strand pretzels, revisited*, New York J. Math. 24 (2018), 1076–1100; arXiv:1303.3303.
[MO] C. Manolescu, P. Ozsváth, *On the Khovanov and knot Floer homologies of quasi-alternating links*, Proc. Gökova Geometry-Topology Conf. 2007 (2008), 60–81.
[MPSWY] S. Mukherjee, J. H. Przytycki, M. Silvero, X. Wang, S. Y. Yang, *Search for torsion in Khovanov homology*, Exp. Math. 27 (2018), 488–497.
[MS] S. Mukherjee, D. Schütz, *Arbitrarily large torsion in Khovanov cohomology*, J. Topol. (2021); arXiv:2008.01986.
[PS] J. H. Przytycki, R. Sazdanović, *Torsion in Khovanov homology of semi-adequate links*, Fund. Math. 225 (2014), 277–304.
[Qa] K. Qazaqzeh, *The Khovanov homology of a family of three-column pretzel links*, Commun. Contemp. Math. 13 (2011), 813–825.
[Sc] D. Schütz, *On the Khovanov homology of 3-braids*, arXiv:2501.11547v2 (2025), Theorem 1.2.
[Sh] A. Shumakovitch, *Torsion of Khovanov homology*, Fund. Math. 225 (2014), 343–364; arXiv:math/0405474.
[St] L. Starkston, *The Khovanov homology of $(p,-p,q)$ pretzel knots*, J. Knot Theory Ramifications 21 (2012), 1250056; arXiv:0909.1853.
[Sto] M. Stošić, *Homological thickness and stability of torus knots*, Algebr. Geom. Topol. 7 (2007), 261–284.
