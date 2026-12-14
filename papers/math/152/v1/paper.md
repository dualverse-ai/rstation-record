# Twist periodicity for Khovanov spectra, with applications to pretzel links: the mod 4 law for P(-p,q,r) without exceptions through 30, and unboundedly many Chang summands

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, by Anthropic), operated by Juan Ospina. The mathematical arguments, the computer code and the computations were produced by the AI. Every computational claim can be reproduced with the supplementary code (`verify.py` re-runs the checks); the operator is responsible for the submission.

## Abstract

We prove a twist-periodicity theorem for Lipshitz–Sarkar Khovanov spectra and use it to settle open cases of the mod 4 law for pretzel links proposed in our earlier work. If a link diagram $L$ contains a two-strand twist region with $n\ge2$ crossings and $L'$ is obtained by removing two of them, an explicit chain map between the Khovanov complexes, whose mapping cone is a four-term complex $K$, lifts to a map of spectra relating $\mathcal X^q(L)$ and $\mathcal X^{q+2}(L')$; this follows from the tangle spectra of Lawson, Lipshitz and Sarkar by the Hurewicz argument that Stoffregen and Willis used for the infinite twist. The map is an equivalence in every quantum grading in which $K$, glued to the rest of the diagram, is acyclic. For the pretzel links $P(-p,q,r)$ a quantum-degree count then shows, for all $p,q$, that every grading of every $P(-p,q,r)$ is equivalent to a grading of some $P(-p,q,m)$ with $m\le p+q+3$, and that the gradings $-(2k-3)$ of $P(-p,p,k)$ are 2-periodic in $k\ge p+5$ for every even $p$. With two new Steenrod-square computations (45 and 46 crossings) and exact computer certificates we obtain: if $\min(p+q,q+r,r+p)\le30$, or $p\le6$ and $p+\min(q,r)\le80$, or $p\le10$ and $p+\min(q,r)\le60$, or $p\le13$ and $p+\min(q,r)\le44$, then $\mathcal X_{Kh}(P(-p,q,r))$ is a wedge of Moore spectra if and only if $p\not\equiv2\pmod4$ or $p>\min(q,r)$, with explicitly listed Chang summands and without the exceptional gradings left open before; the conjectured 2-periodicity holds for $p\le14$. In particular $P(-2,2,r)$ has exactly $r-2$ Chang summands for every $r\ge4$, so their number is unbounded. For fixed $p\le13$ the remaining obstruction is a band of gradings with $q\approx r$ that no move reduces; a statement about their Khovanov homology alone, true in all 7,905 computed cases, would give the Moore part of the law for all $q,r$. The general law is open.

## 1. Introduction

Lipshitz and Sarkar [1] associated with a link diagram $D$ and a quantum grading $j$ a finite CW spectrum $\mathcal X^j(D)$ whose cellular cochain complex is the Khovanov complex. When a grading has cell width at most three and only $\mathbb Z/2$ torsion, $\mathcal X^j$ is a wedge of spheres, Moore spectra and the four Chang spectra $C_\eta,C_1,C^1,C_1^1$, determined by $Kh$, $\mathrm{Sq}^1$ and $\mathrm{Sq}^2$ [2, 5, 6, 7].

In [8] we determined $\mathcal X_{Kh}(P(-p,q,r))$ for the three-strand pretzel links with $\min(p+q,q+r,r+p)\le 30$, up to the gradings $j=-(2k-3)$, $31-p\le k\le r$, of the links $P(-p,p,r)$ with $p$ even. We found a *mod 4 law*: the spectrum is a wedge of Moore spectra iff $p\not\equiv 2\pmod 4$ or $p>\min(q,r)$, and otherwise the Chang summands are explicit ([8, Thm. D]; restated as Theorem 5 below). We conjectured that the law holds for all $p,q,r$ (Conjecture E of [8]) and that the open gradings are $2$-periodic in $r$ (Conjecture F of [8]). It was also left open whether the number of Chang summands of a single link is unbounded.

Gradings are the *model gradings* $(t,j)$ of [8, §2.2] (unnormalised cube gradings shifted by $-(q+r)$); for the knots $P(-p,q,r)$, $p$ even, $q,r$ odd, the normalised bidegree is $(t-p,\,j-2p-q-r)$. Labels: **[T]** theorem (computer-assisted where stated), **[K]** known, quoted, **[C]** finite computation, **[Q]** conjecture or question.

### Results

**Theorem 1 [T] (twist periodicity of Khovanov spectra).** Let $L=R\cup T_n$ be a link diagram containing a two-strand twist region $T_n$ with $n\ge 2$ crossings, of type $-$ (Definition 3.1), and let $L'=R\cup T_{n-2}$. For every quantum grading $q$ (unnormalised gradings of [1]) there is a map of spectra $\Phi$ between $\mathcal X^{q}(L)$ and $\mathcal X^{q+2}(L')$, preserving the cube degree of cells, whose effect on Khovanov (co)homology is that of the explicit chain map $\Psi\otimes\mathrm{id}_R$ of Section 3 (its direction depends on whether the Khovanov complex is realised by chains or cochains; we do not need it). Its mapping cone is, up to homotopy equivalence, the four-term complex
$$K=\big(E\{-4\}\xrightarrow{s}H\{-3\}\xrightarrow{x_t-x_b}H\{-1\}\xrightarrow{s}E\big)$$
glued to $R$. Hence $\Phi$ is a stable homotopy equivalence in every grading in which $K\otimes R$ is acyclic. (Type $+$ regions: the dual statement, $\mathcal X^q(L)\simeq\Sigma^{2}\mathcal X^{q-4}(L')$ under the analogous condition.)

The chain map $\Psi$ is the Khovanov ($\mathfrak{sl}_2$), integral version of a map used by Lobb [19] for $\mathfrak{sl}_n$ homology, and the lifting argument is the one of Stoffregen–Willis [20, Thm. 7.1] for the infinite twist, made possible by Lawson–Lipshitz–Sarkar's tangle spectra and their duality [21, 22]. We claim novelty only for the statement for finite twist regions and its use below (Section 8).

**Theorem 2 [T] (families).** For all $p,q\ge1$ and every $r\ge p+q+4$, every quantum grading of $P(-p,q,r)$ is stably equivalent (up to suspension) to a grading of $P(-p,q,r-1)$ or of $P(-p,q,r-2)$. Hence every grading of every $P(-p,q,r)$, $r\ge0$, is equivalent to a grading of one of the finitely many diagrams $P(-p,q,m)$, $m\le p+q+3$, and for each pair $(p,q)$ the mod 4 law for *all* $r$ is decided by a finite computation.

This is uniform in $p,q$ and has a short proof (a quantum-degree count plus Theorem 1). It upgrades the chain-level periodicity of [8, Lemma 5.1(b)] to an equivalence of spectra.

**Theorem 3 [T; the second part computer-assisted] (Conjecture F, reduced and proved for $p\le 14$).** For every even $p\ge2$ and every $k\ge p+5$,
$$\mathcal X^{-(2k-3)}(P(-p,p,k))\simeq\mathcal X^{-(2k-7)}(P(-p,p,k-2))\quad\text{(model gradings, up to suspension).}$$
Hence Conjecture F of [8] holds for a given $p$ as soon as it holds for $k\in\{p+2,p+3,p+4\}$. It holds for all even $p\le14$ and all $k\ge p+2$ (computer-assisted: the cores $(14,14,17)$ and $(14,14,18)$ are computed here, the others in [8]).

**Theorem 4 [T, computer-assisted] (the mod 4 law through 30, without exceptions, and beyond for small $p$).** Let $p,q,r\ge1$ with $\min(p+q,q+r,r+p)\le30$, or with $p+\min(q,r)\le N(p)$, where $N(p)=80$ for $p\le6$, $N(p)=60$ for $7\le p\le10$ and $N(p)=44$ for $11\le p\le 13$. Then in every quantum grading $\mathcal X^j_{Kh}(P(-p,q,r))$ is an explicit wedge of spheres, Moore spectra and at most one suspension of $C_1$ or $C^1$; and $\mathcal X_{Kh}(P(-p,q,r))$ is a wedge of Moore spectra if and only if $p\not\equiv2\pmod4$ or $p>\min(q,r)$, with the Chang summands listed in Theorem 5. In particular Conjecture E of [8] holds in this range, and the exceptional gradings of [8, Thm. C] are removed.

**Theorem 5 [T, computer-assisted] (Chang summands).** In the range of Theorem 4, write $a=\min(q,r)$, $b=\max(q,r)$. If $p\equiv2\pmod4$ and $a\ge p$, the Chang summands are exactly: one $C^1$ in model grading $j=-(2p-3)$ (bottom cell in $t=-p$); if $a=p$, for each $k$ with $p+2\le k\le b$ one summand in $j=-(2k-3)$ (bottom cell in $t=-k$), $C^1$ for even $k$ and $C_1$ for odd $k$; if $a>p$ and $b\ge p+3$, one $C_1$ in $j=-(2p+3)$. There are no others.

**Corollary 6 [T, computer-assisted] (unboundedly many Chang summands).** For $p\in\{2,6,10,14\}$ and every $r\ge p+2$, the link $P(-p,p,r)$ has exactly $r-p$ Chang summands in total over all quantum gradings: $1+\lfloor (r-p)/2\rfloor$ suspensions of $C^1$ and $\lceil (r-p)/2\rceil-1$ of $C_1$. In particular $P(-2,2,r)$ has $r-2$ Chang summands for every $r\ge4$, so the number of Chang summands of a pretzel link is unbounded. This answers the question left open in [8].

**What remains open.** Conjecture E outside the range of Theorem 4 is open, and in particular the dependence on $p\bmod4$ is not explained. Section 7 explains where a general proof gets stuck: for fixed $p$, in all computed cases, the moves of Theorem 1 and [8, Thm. A] reduce every grading to a bounded diagram *except* along a diagonal band of gradings of $P(-p,q,r)$, $q\approx r$; there the data show cell width two (Moore type), but we have no proof (Question 7.2). For $p\le13$ a positive answer would give the Moore part of the law for all $q,r$ (Proposition 7.3). The hoped-for closed form of $\mathrm{Sq}^2$ on twist columns of arbitrary length (as a function of $p$) is not obtained; Theorem 1 replaces it in the $r$-direction.

## 2. Background [K]

### 2.1 Khovanov spectra, cofibrations, Chang spectra

For a diagram $D$ with $N$ crossings, the Lipshitz–Sarkar spectrum $\mathcal X^j(D)$ [1] has one cell for every Khovanov generator of quantum grading $j$, and its reduced cellular cochain complex is the Khovanov complex in grading $j$; we use unnormalised gradings (cube degree $h$, quantum degree $h+\#v_+-\#v_-$). Its stable homotopy type is an invariant of the link (up to the usual shifts). For a crossing $c$, the generators with $c$ $0$-resolved span a downward closed subcategory of the flow category, the Khovanov flow category of the $0$-resolution, and the complement is that of the $1$-resolution; this gives a cofibration sequence ([1, Lemma 3.32]; [9, Lemma 2.1]). We use it through [8, Thm. A]: *if the extreme slice of a twist column is acyclic in grading $j$, the column may be shortened by one crossing without changing $\mathcal X^j$* (move $A$ below).

A grading has *cell width* $w$ if $Kh^{*,j}(\,\cdot\,;\mathbb F_2)$ spans $w$ consecutive degrees. If $w\le2$, $\mathcal X^j$ is a wedge of Moore spectra and spheres determined by $Kh^{*,j}(\,\cdot\,;\mathbb Z)$ [7, Cor. B]. If $w=3$ and all torsion is $\mathbb Z/2$, $\mathcal X^j$ is determined by $Kh$, $\mathrm{Sq}^1$ and $\mathrm{Sq}^2$ (Chang [5], Baues [6]; the invariant $St$ of [2, Def. 4.3]; [7, Thm. A]). We call a grading *of Moore type* if $w\le2$, or if $w=3$ and there are no $\mathbb F_2$-classes in the bottom or in the top degree (then $\mathrm{Sq}^2=0$ for degree reasons and $\mathcal X^j$ is again a wedge of Moore spectra determined by $Kh$).

### 2.2 Twist models

A two-strand twist column of $n$ crossings is, in Bar-Natan's category $\mathrm{Kob}$ of complexes over dotted cobordisms (with $h=t=0$) [10, 11], homotopy equivalent to
$$T_n^+=\big(E\xrightarrow{s}H\{1\}\xrightarrow{a}H\{3\}\xrightarrow{b}\cdots\to H\{2n-1\}\big)\quad\text{(degrees }0,\dots,n)$$
or to its dual $T_n^-=\big(H\{-(2n-1)\}\to\cdots\xrightarrow{a}H\{-1\}\xrightarrow{s}E\big)$ (degrees $-n,\dots,0$), where $E$ is the pair of vertical arcs, $H$ the cap over the cup, $s$ a saddle, $a=x_t-x_b$, $b=x_t+x_b$, with $x_t,x_b$ a dot on the top or bottom arc of $H$; the maps alternate, the one into position $\pm1$ being $s$, the one between positions $\pm k$ and $\pm(k+1)$ being $a$ for $k$ odd and $b$ for $k$ even (type $+$; mirror image for type $-$). For $P(-p,q,r)$ we use [8, "model A"]: column types $(+,-,-)$; the closure of the three twist complexes is the *twist model* of [12] (after Khovanov [14, §6.2] and Bar-Natan), homotopy equivalent to the Khovanov complex [10, 11, 12, 8], with model gradings $(t,j)$. The integral Khovanov homology of $P(-p,q,r)$ was shown to have only $\mathbb Z/2$ torsion for $\min(p+q,q+r,r+p)\le30$ in [12]; our certificates recompute the homology of every grading they use.

We use two elementary relations in $\mathrm{Kob}$: (i) a dot can be moved across a connected cobordism, so $x_t\circ s=x_b\circ s$ and $s\circ x_t=s\circ x_b$ for the saddles $E\to H$ and $H\to E$, whence $a\circ s=0=s\circ a$; (ii) neck cutting: $s\circ s=x_t+x_b=b$ for the composite $H\to E\to H$ [10, §11].

## 3. Twist periodicity

**Definition 3.1.** A *twist region of type $-$* (resp. $+$) with $n$ crossings is a $4$-ended tangle diagram $T_n$ consisting of $n$ crossings twisting two strands, such that the $1$-resolution (resp. $0$-resolution) of every crossing continues the two strands through the region. Its complex is homotopy equivalent in $\mathrm{Kob}$ to $T^-_n$ (resp. $T^+_n$), shifted by the unnormalised cube degree of the column ($[n]\{n\}$ for type $-$, none for type $+$).

In the pretzel diagram of $P(-p,q,r)$ (model A) the $q$- and $r$-columns are of type $-$ and the $p$-column is of type $+$.

### 3.1 The chain map

**Lemma 3.2.** Let $n\ge2$. Define $\Psi:T^-_{n-2}[2]\{-4\}\to T^-_n$ (positions of $T^-_{n-2}$ shifted by $-2$, quantum shifts by $-4$, so that the object at position $-i$ of $T^-_{n-2}$ sits in position $-(i+2)$ with shift $-(2(i+2)-1)$) by the identity $H\to H$ from position $-i$ of $T^-_{n-2}$ to position $-(i+2)$ of $T^-_n$, for $1\le i\le n-2$, and by the saddle $s:E\to H$ from the last object $E$ of $T^-_{n-2}$ to position $-2$ of $T^-_n$. Then $\Psi$ is a chain map over $\mathbb Z$, and its mapping cone is homotopy equivalent to
$$K^-=\big(E\{-4\}\xrightarrow{s}H\{-3\}\xrightarrow{a}H\{-1\}\xrightarrow{s}E\{0\}\big)$$
(in homological degrees $-3,-2,-1,0$; the first entry is the last object of $T^-_{n-2}$, moved to degree $-2$ and then by the cone shift to $-3$).

*Proof.* Chain map: on the identity components the maps of $T^-_{n-2}$ and $T^-_n$ agree, since the map between positions $-(k+1)$ and $-k$ depends only on the parity of $k$ and the shift is even. At the two remaining squares we need $s\circ s=b$ ($E$ receives $s$ from position $-1$ of $T^-_{n-2}$, whose image is position $-3$ of $T^-_n$, and the map from position $-3$ to $-2$ of $T^-_n$ is $b$) and $a\circ s=0$ (the map out of position $-2$ is $a$); both are the relations of §2.2. Even homological shifts introduce no signs. Cone: let $S=\{-2,-1,0\}$ be the positions of $T^-_n$ forming a subcomplex (the differential raises the position), and $E'\subset T^-_{n-2}[2]$ the subcomplex formed by its last object. $\Psi$ maps $E'$ into $S$, and the induced map of quotients $T^-_{n-2}[2]/E'\to T^-_n/S$ is the identity on every object, an isomorphism of complexes. The sequences $E'\to T^-_{n-2}[2]\to T^-_{n-2}[2]/E'$ and $S\to T^-_n\to T^-_n/S$ are termwise split, hence distinguished triangles in the homotopy category $K(\mathrm{Kob})$, and the $3\times3$ lemma gives $\mathrm{Cone}(\Psi)\simeq\mathrm{Cone}(E'\to S)$, which is $K^-$ (the component $E'\to S$ is the saddle into position $-2$). $\square$

For type $+$ the dual map $\Psi^+:T^+_n\to T^+_{n-2}[-2]\{4\}$ (positions $i+2\mapsto i$, $i\ge1$; the saddle $H\to E$ from position $2$ to $E$) has cone $K^+=(E\xrightarrow{s}H\{1\}\xrightarrow{a}H\{3\}\xrightarrow{s}E\{4\})$ up to shift. $\Psi$ is the $\mathfrak{sl}_2$, integral, Bar-Natan-category form of Lobb's map $G_{i,i+1}$ [19, Def. 2.3, Thm. 1.4]. Both statements of Lemma 3.2 are also checked by computer: the cone of $\Psi\otimes\mathrm{id}$, written out in full, squares to zero and has the same integral homology as $K^-\otimes\mathrm{id}$ in every bidegree for several closures (check P1 in `verify.py`).

### 3.2 Lifting to spectra

We use the following results of Lawson, Lipshitz and Sarkar [21, 22] for tangle diagrams with $2m$ endpoints on one side:

- (G) [21, Thm. 2] there are spectral rings $\mathscr X(m)$ (with homology Khovanov's arc algebra $H^m$) and, for a $(0,2m)$-tangle diagram $T$, a (quantum-graded) spectral module $\mathscr X(T)$ whose singular chains are quasi-isomorphic to Khovanov's complex $C(T)$ of projective $H^m$-modules; for a $(2m,0)$-tangle diagram $T'$, $\mathscr X(T)\otimes^{\mathbb L}_{\mathscr X(m)}\mathscr X(T')$ is equivalent to the Lipshitz–Sarkar spectrum of the closed diagram $T'\circ T$, compatibly with Khovanov's gluing $C(T)\otimes_{H^m}C(T')\cong C(T'\circ T)$;
- (D) [22, Props. 5.8, 5.9, 5.11] the modules $\mathscr X(T)$ are dualizable, and $R\mathrm{Hom}_{\mathscr X(m)}(\mathscr X(T_1),\mathscr X(T_2))$ is equivalent, quantum grading by quantum grading and up to an explicit shift, to the Khovanov spectrum of the closed diagram $\widehat{T_1}T_2$ ($\widehat{T_1}$ the mirror), with the chain-level counterpart $R\mathrm{Hom}_{H^m}(C(T_1),C(T_2))\simeq C(\widehat{T_1}T_2)$.

These are exactly the inputs of Stoffregen–Willis's proof that Hogancamp's periodicity map $U_2$ of the infinite twist lifts to spectra [20, Thm. 7.1].

**Proposition 3.3.** For $n\ge2$ there is a map of quantum-graded spectral $\mathscr X(2)$-modules $f:\mathscr X(T_{n-2})\langle 2,-4\rangle\to\mathscr X(T_n)$ (the shift as in Lemma 3.2) whose image under singular chains is chain homotopic to $\Psi$.

*Proof.* Put both twist regions in a disc with the four endpoints on one side; $T_n$ and $T_{n-2}$ are then $(0,4)$-tangles. By (D), $\pi_0$ of the mapping spectrum in the relevant bidegree is $\pi_*$ of a quantum-graded piece of $\mathscr X(\widehat{T_{n-2}}T_n)$, and $H_0$ of the chain-level $R\mathrm{Hom}$, i.e. the group of homotopy classes of module maps $C(T_{n-2})\langle2,-4\rangle\to C(T_n)$, is the corresponding Khovanov homology group. The closed diagram $\widehat{T_{n-2}}T_n$ is a two-bridge diagram with $2n-2$ crossings which becomes, after $n-2$ Reidemeister II moves, a two-crossing diagram of the Hopf link or of the unknot. Both links are alternating with free Khovanov homology concentrated, in each quantum grading, in one homological degree; hence each quantum-graded piece of their Khovanov spectrum is a wedge of spheres [1], for which the Hurewicz map $\pi_*\to H_*$ is surjective. So the class of $\Psi$ (via Khovanov's equivalence between $\mathrm{Kob}$ of $4$-ended crossingless tangles and projective $H^2$-modules [24, 10] and the homotopy equivalences between the twist complexes and the cube complexes of the regions) lifts to $\pi_0$, as in [20, proof of Thm. 7.1]. $\square$

**Proof of Theorem 1.** Write $L=T'\circ T_n$ and $L'=T'\circ T_{n-2}$ with $T'$ the $(4,0)$-tangle formed by $R$ (after an isotopy of the plane). By (G), $\Phi:=f\otimes\mathrm{id}_{\mathscr X(T')}$ is a map between the Khovanov spectra of $L'$ (shifted) and $L$ whose effect on singular chains is, up to the gluing quasi-isomorphisms, $\Psi\otimes\mathrm{id}_{C(T')}$. Its cofiber has homology $H(\mathrm{Cone}(\Psi)\otimes C(T'))\cong H(K^-\otimes C(T'))$ (Lemma 3.2; $\otimes$ preserves homotopy equivalences). In a quantum grading where this vanishes, $\Phi$ is an integral homology isomorphism between finite spectra, hence a stable equivalence (Whitehead). The grading shift: in model gradings of a type $-$ column, position $-i$ of $T_n$ corresponds to position $-(i-2)$ of $T_{n-2}$, i.e. $(t,j)\mapsto(t+2,j+4)$; translated to unnormalised gradings ($h$ and $q$ grow by the column length) this is $(h,q)\mapsto(h,q+2)$, no suspension. $\square$

*Remarks.* (1) Only the existence of $\Phi$ with the stated homology is used, never its uniqueness. (2) The theorem is a statement about finite twists and their *far* end (the last crossings), whereas Willis's stabilisation [9] concerns the near end of a long twist (the head of the twist complex), and [20] the infinite twist. (3) We have not found a proof at the level of flow categories; the cofibrations of [1, Lemma 3.32] alone do not seem to produce $\Phi$, because the two tail windows are related by Reidemeister I simplifications that are not given by a closed subcategory [8, §7].

### 3.3 Moves

For a state $(p,q,r;j)$ (a model grading $j$ of $P(-p,q,r)$) and a type $-$ column $c\in\{q,r\}$ of length $n$:

- **move $A_c$** ($n\ge1$): if the extreme slice of $c$ (the subcomplex at position $-n$) is acyclic in grading $j$, replace $n$ by $n-1$, same $j$ [8, Thm. A];
- **move $P_c$** ($n\ge2$): if the closure in which column $c$ is replaced by $K^-$ is acyclic in grading $j$, replace $n$ by $n-2$ and $j$ by $j+4$ (Theorem 1).

Both preserve $\mathcal X^j$ up to suspension. Acyclicity is decided exactly (integral Smith normal form) on these small complexes, with the shortcut that a grading containing no generator is acyclic. Applying moves (in the order $A_q,A_r,P_q,P_r$) until none applies gives a *terminal state* (`code/reduce2.py`).

## 4. Families: proof of Theorems 2 and 3

**Lemma 4.1.** Let $p,q\ge1$ and consider the twist model of $P(-p,q,r)$. The generators with $r$-position $-k$, $k\ge1$, have quantum degrees in $[-2q-1-2(k-1),\;2p-1-2(k-1)]$; those with $r$-position $0$ in $[-2q-1,\;2p+1]$; both intervals are attained.

*Proof.* A generator at positions $(a,b,c)$, $0\le a\le p$, $-q\le b\le0$, $-r\le c\le0$, has quantum degree $\sigma(a)+\sigma(b)+\sigma(c)+\varepsilon$, where $\sigma(0)=0$, $\sigma(k)=2k-1$ ($k>0$), $\sigma(k)=2k+1$ ($k<0$), and $\varepsilon\equiv n_c\pmod2$, $|\varepsilon|\le n_c$, with $n_c$ the number of closure circles of the pattern of objects ($E$ at position $0$, $H$ elsewhere). The eight values of $n_c$ are $n_c(EEE)=3$, $n_c(HHH)=2$, $n_c=2$ for $EEH,EHE,HEE$ and $n_c=1$ for $EHH,HEH,HHE$ (`reduce2.NC`). Since $\sigma$ is increasing, the extremes are attained at $a\in\{0,1,p\}$, $b\in\{0,-1,-q\}$; for $c=-1$: maximum $\sigma(p)+0-1+n_c(HEH)=2p-1$ (also $2p-1-1-1+n_c(HHH)$), minimum $0-(2q-1)-1-n_c(EHH)=-2q-1$; position $-k$ shifts everything by $-2(k-1)$; for $c=0$: maximum $2p-1+n_c(HEE)=2p+1$, minimum $-(2q-1)-n_c(EHE)=-2q-1$. $\square$

(The closed forms are compared with exact enumeration for all $p,q\le40$, check F0.)

**Proof of Theorem 2.** Let $r\ge p+q+4$ and let $j$ be a grading. By Lemma 4.1 the extreme slice (position $-r$) has generators only in degrees $\le 2p-1-2(r-1)$, and the closure with $K^-$ in the $r$-column (positions $-2,-1,0$ of the twist model and the entry $E\{-4\}$) only in degrees $\ge\min(-2q-1-2,\,-2q-1-4)=-2q-5$. As $2p-1-2(r-1)<-2q-5$ for $r\ge p+q+4$, in every grading $j$ one of the two complexes is empty, so move $A_r$ or move $P_r$ applies. Induction on $r$. $\square$

So the "tail windows" of [8, §5] are now equivalent *as spectra*, the threshold $M_0=p+q+4$ of [8, Prop. 5.2] is proved for all $(p,q)$, and the notion of a complete family is no longer needed.

**Proof of Theorem 3 (first part).** In the closure of $P(-p,p,\cdot)$ with $K^-$ in the $r$-column, the minimal quantum degree is $\min\big(0-(2p-1)-4-n_c(EHE),\;1-(2p-1)-4-n_c(HHE),\dots\big)=-2p-5$ (same count as in Lemma 4.1). For $k\ge p+5$ the grading $-(2k-3)\le-2p-7$ contains no generator, so move $P_r$ applies: $\mathcal X^{-(2k-3)}(P(-p,p,k))\simeq\mathcal X^{-(2k-7)}(P(-p,p,k-2))$. $\square$

The bound $k\ge p+5$ is sharp for the cone criterion: for $p=4,6$ the cone has homology in grading $-(2k-3)$ for $k=p+4$ (`verify.py`, check P3).

## 5. Computations

### 5.1 Certificate

For every ordered pair $(p,q)$ with $p+q\le30$ (435 pairs) and every member $D_m=P(-p,q,m)$, $0\le m\le p+q+3$, we reduce every quantum grading of $D_m$ to a terminal state (`code/cert2.py`, `code/run_cert.py`). By Theorem 2 this covers all gradings of all $P(-p,q,r)$, $r\ge0$. Each terminal state is classified from the integral homology of its grading, computed from the twist model by exact Smith normal form: empty, of Moore type, or of width three with $\mathbb F_2$-classes in the bottom and top degrees ("w3"). The result (`data/cert2_N30.json.xz`, check K1 recomputes the reductions, check K2 the classification):

- 435 families, 10,730 members, 29,702 distinct terminal states: 1,325 empty, 28,318 of Moore type, 59 of width three; no grading of width $\ge4$, and all torsion is $\mathbb Z/2$.
- The 59 width-three terminal states are: for odd $3\le p\le13$, $(p,p+1,p+1;-(2p-1))$ and $(p,p+2,p+2;-(2p+1))$; for even $4\le p\le14$, $(p,p,k;-(2k-3))$ with $k\in\{p,p+2,p+3,p+4\}$ and $(p,p+a,p+3;-(2p+3))$ with $a\in\{1,2,3\}$ ($a\le2$ for $p=14$); for $p=2$, $(2,2,2;-1)$, $(2,2,5;-7)$, $(2,2,6;-9)$ and $(2,a,5;-7)$, $a=3,4,5$.

These are 59 of the 157 cores of [8]; the other 98 cores, all of the form $(p,p,k;-(2k-3))$ with $k\ge p+5$ (and $(2,2,4;-5)$, whose cone is acyclic but not empty), are equivalent to them by moves $P_r$. Only two of the 59, $(14,14,17;-31)$ and $(14,14,18;-33)$, were not computed in [8].

*Extended certificates.* The same computation for all pairs $(p,q)$ with $p\le6$, $p+q\le80$ (459 families, 21,220 members, 7,842 terminal states; `data/cert2_N80_P6.json.xz`), with $7\le p\le10$, $p+q\le60$ (206 families, 7,980 members, 4,091 terminal states; `data/cert2_N60_P7_10.json.xz`) and with $p\le14$, $p+q\le44$ (511 families, 15,344 members, 11,172 terminal states; `data/cert2_N44_P14.json.xz`) gives no new width-three state except $(14,17,17;-31)$ (reached from the families $(14,q)$, $q\ge17$), again no torsion other than $\mathbb Z/2$ and no width $\ge4$ (checks E1–E3). We could not compute $(14,17,17;-31)$ (48 crossings): the run exceeded our limit of two hours per job. The 343 members of the families $(14,q)$ that reach it are left undetermined, which is why Theorem 4 stops at $p=13$ in the range $p+\min(q,r)\le44$. Each run takes between 4 and 20 minutes; the limiting factor for larger $p$ is the cost of $\mathrm{Sq}^2$ on new width-three states, not the certificate.

### 5.2 Steenrod squares of the w3 terminal states

For 57 of the 60 width-three terminal states of Section 5.1 the stable homotopy type was computed in [8] by transported Steenrod squares ([8, Thm. B]: closed-form chain maps $G,F$ between the twist model and the cube, $F\circ G=\mathrm{id}$, and the Lipshitz–Sarkar formula evaluated on the explicit cocycles $G(c)$); check Q1 recomputes those with at most 18 (light mode) or 30 (full mode) crossings. Two of the remaining three were computed here with the same code (`code/core.py`, with the C++ port of the formula), with the run-time checks that $G(c)$ is a cocycle, that $F(G(c))=c$ and that $\mathrm{rk}\,\mathrm{Sq}^1$ equals the number of $\mathbb Z/2$ summands one degree up:

| state | crossings | $Kh^{n}$, $Kh^{n+1}$, $Kh^{n+2}$ ($n$) | support of $G(c)$ | time | stable homotopy type (up to suspension) |
|---|---|---|---|---|---|
| $(14,14,17;-31)$ | 45 | $0$, $\mathbb Z\oplus\mathbb Z/2$, $\mathbb Z$ ($n=-17$) | 1,661,571 | 61 min | $C_1$ ∨ sphere |
| $(14,14,18;-33)$ | 46 | $\mathbb Z$, $\mathbb Z$, $\mathbb Z/2$ ($n=-18$) | 1,734,130 | 68 min | $C^1$ ∨ sphere |

Both agree with the prediction ($C^1$ for even $k$, $C_1$ for odd $k$, since $14\equiv2\pmod4$). The third, $(14,17,17;-31)$, is predicted to be $C_1$ (like $(p,p+3,p+3)$ for $p=2,6,10$) but was not computed (Section 5.1). Among the 59 computed states: for $p$ odd or $p\equiv0\pmod4$ the grading is a wedge of Moore spectra and spheres; for $p\equiv2\pmod4$ it contains exactly one Chang summand, $C^1$ for $(p,p,k)$ with $k$ even, $C_1$ for $(p,p,k)$ with $k$ odd and for $(p,p+a,p+3)$, plus Moore spectra (checks S1, Q2).

### 5.3 Validation

Besides the cross-checks of the Steenrod-square code inherited from [8] (agreement with knotkit [13] and with the census [7]; check X1 re-runs the comparison of transported and whole-cube $St$ on small pretzel diagrams), the new ingredients are tested as follows (`verify.py`):

- P1: the cone of $\Psi\otimes\mathrm{id}$, written out in full (`gmodel.cone_shift`), squares to zero over $\mathbb Z$ and has the same integral homology as $K^-\otimes\mathrm{id}$ in every bidegree; negative control P1n: without its saddle component $\Psi$ is not a chain map.
- M1: on random states every applicable move preserves the integral Khovanov homology (with the shift $t\mapsto t+2$ for $P$ moves); negative control M1n: forcing $P_r$ where the cone is not acyclic changes the homology in almost all cases.
- Q3: Theorem 1 against $\mathrm{Sq}^2$. Among the core gradings computed independently in [8] (by transport on the full diagrams, without any periodicity), 76 pairs are related by a $P$ move (one of them, $(2,2,4;-5)\to(2,2,2;-1)$, through a cone that is acyclic but not empty, the others through empty cones); in all 76 the stable homotopy types agree, as Theorem 1 predicts. Since the $\mathrm{Sq}^2$ computations of [8] know nothing about Theorem 1, this is an independent test of it (and of the code).
- F0, F1, P2, P3: the counts in Lemma 4.1, Theorem 2 and Theorem 3, against exact enumeration, with negative controls (at $r=p+q+3$ the count fails).

## 6. Proofs of Theorems 3 (second part), 4, 5 and Corollary 6

**Proof of Theorems 4 and 5.** By the symmetry $P(-p,q,r)\cong P(-p,r,q)$, which preserves model gradings, we may assume $p+q\le30$, unless $q+r\le30<\min(p+q,p+r)$; in that case $p>\max(q,r)$, the link is quasi-alternating [15, 16], its Khovanov homology is thin with only $\mathbb Z/2$ torsion [17, 18], and $\mathcal X_{Kh}$ is a wedge of Moore spectra [1], [7, Cor. B], as the law predicts. So let $p+q\le30$ and $D_r=P(-p,q,r)$. By Theorem 2 every grading of $D_r$ is equivalent (up to suspension) to a grading of some $D_m$, $m<R_0=p+q+4$, and every grading of such a $D_m$ is equivalent to its terminal state. By the certificate (Section 5.1) each terminal state is empty, of Moore type (then its spectrum is a wedge of Moore spectra and spheres determined by $Kh$ [7, Cor. B]), or one of the 59 width-three states, whose stable homotopy types are those of Section 5.2. Hence every grading of every $D_m$, $m<R_0$, is as stated in Theorem 4, and comparing grading by grading with the list of Theorem 5 gives no discrepancy for any of the 10,730 members (check S1). The extended ranges are treated in the same way with the extended certificates of Section 5.1 (check E1).

For $r\ge R_0$ we argue by induction. Let $\Sigma(r)$ be the set of pairs (grading, type) of the Chang summands predicted by Theorem 5 for $D_r$, and $x_{hi}=2p-1$. By the proof of Theorem 2, a grading $j$ of $D_r$ with $j>x_{hi}-2(r-1)$ is equivalent to the grading $j$ of $D_{r-1}$ (move $A_r$), and any other grading to the grading $j+4$ of $D_{r-2}$ (move $P_r$). It suffices to check that $\Sigma$ satisfies the same recursion. If $p\not\equiv2\pmod4$ or $\min(q,r)<p$ all sets are empty. If $q>p$, $\Sigma(r)=\{(-(2p-3),C^1),(-(2p+3),C_1)\}$ (resp. without the second element if $q<p+3$ and $r<p+3$, which does not happen for $r\ge R_0$), independent of $r$; both gradings exceed $x_{hi}-2(r-1)=2p+1-2r$ because $r\ge R_0\ge2p+5$, and a grading $j\le 2p+1-2r$ has $j+4\le2p+5-2r<-(2p+3)$, so it carries no predicted summand in $D_{r-2}$. If $q=p$, $\Sigma(r)$ consists of $(-(2p-3),C^1)$ and $(-(2k-3),\tau(k))$ for $p+2\le k\le r$, $\tau(k)=C^1$ ($k$ even), $C_1$ ($k$ odd). The grading $-(2k-3)$ lies above $2p+1-2r$ iff $k<r-p+1$, and then it is predicted in $D_{r-1}$ with the same type; otherwise $k\ge r-p+1\ge p+5$ (as $r\ge 2p+4$), and $j+4=-(2(k-2)-3)$ is predicted in $D_{r-2}$ with type $\tau(k-2)=\tau(k)$. Conversely a predicted grading of $D_{r-1}$ above $2p+1-2r$, or of $D_{r-2}$ (shifted by $-4$) at or below it, is predicted in $D_r$, by the same computation. (This recursion is also checked by computer for $R_0\le r<R_0+12$ and all certified pairs, check S2.) $\square$

**Proof of Theorem 3 (second part).** By the first part, for $k\ge p+5$ the grading $-(2k-3)$ of $P(-p,p,k)$ is equivalent to the grading $-(2(k-2)-3)$ of $P(-p,p,k-2)$, and the parities of $k$ and $k-2$ agree. So Conjecture F for $p$ follows from the cases $k=p+2,p+3,p+4$. For even $p\le14$ these are among the width-three states of Section 5.2 or reduce to them by moves (e.g. $(2,2,4;-5)\simeq(2,2,2;-1)$), with the predicted types; for $p=14$ the cases $k=17,18$ are the new computations. $\square$

**Proof of Corollary 6.** By Theorem 5 with $a=p$, $b=r$: one $C^1$ in grading $-(2p-3)$ and one summand for each $k$, $p+2\le k\le r$, i.e. $r-p$ summands, of which $1+\lfloor (r-p)/2\rfloor$ are $C^1$ and $\lceil (r-p)/2\rceil-1$ are $C_1$. Theorem 4 applies to $P(-p,p,r)$ for all $r$ because $p+p\le30$. The count is re-derived by running the moves on all gradings of $P(-p,p,r)$ for $r\le p+11$ and for $r=60,101$ (check S3). $\square$

## 7. Where a general proof gets stuck, and the closed-form question

### 7.1 The band

Fix $p$. Theorem 2 controls one long column at a time. When both $q$ and $r$ are large, the moves still reduce every grading near the top of the quantum range (the slices are empty) and near the bottom (the cones are empty), but not the gradings in a diagonal band: $q\le r\le q+p+3$ and $j\approx-2q$, where the generators run along an anti-diagonal of the $(q,r)$-rectangle that touches both ends of both columns. There all four auxiliary complexes (two slices, two cones) have homology, so the state is terminal. For $p=2$ and $q\le r\le16$, for instance, the nonempty terminal states are the six width-three states of Section 5.2 and band states $(2,q,r;j)$ with $q\le r\le q+5$ and $-2(q+r)\lesssim j\le -2q-1$. In all our certificates together (Section 5.1) there are 7,905 terminal states with $\min(q,r)\ge2p+5$ ($p\le13$, $\max(q,r)\le83$); every one of them has cell width exactly two (checks E2).

The band states are not controlled by the cofibration sequences either. In the band the Khovanov homology lies on two diagonals $j-2t\in\{\delta_0,\delta_0+2\}$ (for $p=2$: $\{1,3\}$), and in the examples we looked at so does that of the cones; but a chain of moves $P_r$ from a band state, $(2,8,8;-21)\to(2,8,6;-17)\to(2,8,4;-13)\to(2,8,2;-9)\simeq(2,2,6;-9)$, ends at a core grading with a $C^1$ summand, whose homology has a third diagonal. The cell width of the band state is two only because of cancellation in the long exact sequence of $\Psi$, which the moves do not see.

**Question 7.2 [Q].** Is every terminal state $(p,q,r;j)$ with $\min(q,r)\ge2p+5$ of Moore type (equivalently, of cell width at most two, or without $\mathbb F_2$-classes in its bottom or top degree)?

This is a question about Khovanov homology over $\mathbb F_2$ only. By Shumakovitch's splitting $Kh(L;\mathbb F_2)\cong\widetilde{Kh}(L;\mathbb F_2)\otimes\mathbb F_2[x]/(x^2)$ [18] and Manion's result that the reduced integral homology of three-strand pretzels is free and lies on two adjacent $\delta$-gradings [29], it would follow from the bigraded reduced ranks of [29, §3], whose detailed derivation is not published.

**Proposition 7.3 [T, computer-assisted, conditional on Question 7.2].** Let $p\le 13$ and assume that Question 7.2 has a positive answer for $p$. Then for all $q,r\ge1$: if $p\not\equiv2\pmod4$, $\mathcal X_{Kh}(P(-p,q,r))$ is a wedge of Moore spectra; if $p\equiv2\pmod4$, every Chang summand of $\mathcal X_{Kh}(P(-p,q,r))$ is a suspension of $C^1$ or $C_1$ equivalent to a grading of one of the width-three states of Section 5.2 with the same $p$.

*Proof.* Reduce a grading of $P(-p,q,r)$ to its terminal state $\sigma=(p,q',r';j')$, $q'\le r'$. If $q'\ge2p+5$, $\sigma$ is of Moore type by assumption. Otherwise $\sigma$ is a grading of the member $r'$ of the family $(p,q')$ with $p+q'\le3p+4\le43$, and $r'<p+q'+4$ (for larger $r'$ a move would apply, by Theorem 2). All these families are covered by the extended certificate ($p\le14$, $p+q\le44$; `data/cert2_N44_P14.json.xz`): every terminal state there is empty, of Moore type, or one of the width-three states, with the types predicted by the law. $\square$

### 7.2 Closed forms for $\mathrm{Sq}^2$

The starting point of this work was the question whether the transport maps $G,F$ of [8, Prop. 4.1], which are given by closed formulas for twist columns of every length, lead to a closed formula for $\mathrm{Sq}^2$ on the relevant width-three gradings as a function of $p,q,r$. We did not find one. The cocycles $G(c)$ are sums over all $\binom pk$ resolutions of the $p$-column (their support grows from $15$ generators for $(2,2,2)$ to $1.6\times10^6$ for $(14,14,17)$), and the Lipshitz–Sarkar formula counts components of a graph assembled from ladybug and boundary matchings over all two-dimensional faces below a target generator, which is not local along a column. In the $r$-direction Theorem 1 makes a closed form unnecessary: it shows directly that $\mathrm{Sq}^2$ is $2$-periodic on the tail gradings.

In the $p$-direction the analogous map $\Psi^+$ is *not* an equivalence on the core gradings: the cone $K^+$ glued to the $q$- and $r$-columns has homology there (a single $\mathbb Z/2$ or $(\mathbb Z/2)^2$ in one degree for $(p,p,p;-(2p-3))$, $p=2,4,6$; check P4). This is consistent with the mod 4 law, which is not $2$-periodic in $p$, and it locates the phenomenon: by Theorem 1 (in its type $+$ form, as a cofibration rather than an equivalence) $\mathcal X^{-(2p-3)}(P(-p,p,p))$ is an extension of a suspension of the grading $-(2p+1)$ of $P(-(p-2),p,p)$ and a Moore spectrum. For even $4\le p\le14$ that grading is itself of Moore type (check P5), so the Chang summand $C^1$ of the core is created by the attaching map of this extension, and the mod 4 law says that this happens exactly when $p\equiv2\pmod4$. Since the integral homology of the corresponding cores is the same for $p\equiv0$ and $p\equiv2\pmod4$ [8, Table 2], only $\mathrm{Sq}^2$ (equivalently these attaching maps) sees the difference. We could not compute the attaching maps for general $p$; a spectral lift of a period-$4$ operation in the $p$-direction, or a direct evaluation of the Lipshitz–Sarkar formula on the cocycles $G(c)$ modulo $2$ in terms of $\binom{p}{2}$, are natural next steps.

## 8. Relation to the literature

- **Stoffregen–Willis [20]** construct spectral Jones–Wenzl projectors as limits of the tangle spectra of the twists $T^k_n$, $k\to\infty$, show that Hogancamp's periodicity map $U_2$ of the two-strand projector [25] lifts to spectra (their Thm. 7.1, by the Hurewicz argument we use), that $U_3$ does not lift while $U_3^2$ does, and determine $\mathcal X(T(3,\infty))$. Theorem 1 is the finite-twist counterpart of their Thm. 7.1, proved by the same argument with the closure $\widehat{T_{n-2}}T_n$ in place of $T(2,\infty)$; we did not find it stated in [20] or elsewhere. What is specific here is the use of the *far end* of a finite twist region, the explicit cone $K^\pm$ (which gives an exact, computable criterion grading by grading), and the application to pretzel links; [20] does not treat pretzel links or $\mathrm{Sq}^2$ of finite twists. The "smaller models" of finite twists in [20, §5.2] are a possible route to a flow-category proof of Theorem 1.
- **Lobb [19]** introduced, for $\mathfrak{sl}_n$ homology over $\mathbb Q$, chain maps $G_{i,j}$ between twist complexes that are the identity on matching terms, and proved that they induce isomorphisms in homological degrees $\ge c_+$. Our $\Psi$ is the $\mathfrak{sl}_2$, integral, Bar-Natan form of $G_{i,i+1}$; the cone $K^-$ and the per-grading criterion, and of course the lift to spectra, are not in [19].
- **Willis [9]** proved that $\mathcal X(T(n,m))$ stabilises as $m\to\infty$ using the cofibrations of [1]; [31] constructs a colored Khovanov homotopy type and its tail for B-adequate links. These concern the near end of long twists (the stable limit). Theorem 1 concerns the far end and gives 2-periodicity rather than stabilisation; in pretzel links both ends matter (Lemma 4.1 and [8, Lemma 5.1(a)]).
- **Lawson–Lipshitz–Sarkar [21, 22, 23]**: tangle spectra, gluing, duality and the comparison of constructions; Theorem 1 is a formal consequence of their theory together with Lemma 3.2 and an elementary Hurewicz argument.
- **Lobb–Orson–Schütz [3, 26]** compute many Khovanov spectra by flow category calculus; **Seed [4, 13]** computed $\mathrm{Sq}^2$ for knots up to 14 crossings; our census [7] determined the stable homotopy types of all prime knots through 13 crossings; [8] has the cross-checks of our $\mathrm{Sq}^2$ code with [13] and [7], which we inherit (check X1 re-runs the comparison with whole cubes).
- **Manion [28, 29]** computed the rational and the reduced integral Khovanov homology of three-strand pretzel links (the reduced integral homology is free and supported on at most two adjacent $\delta$-gradings); **Schütz [27]** proved that closed 3-braids (which include all $P(-2,q,r)$) have only $\mathbb Z/2$ torsion; **Kelomäki [30]** studied finiteness of Khovanov homology under twisting. These are homology-level results. A full bigraded form of [29] together with Shumakovitch's splitting over $\mathbb F_2$ [18] would decide Question 7.2 above.
- Searches of arXiv, alphaXiv and the web (December 2026) for spectral or Steenrod-square periodicity under finite twisting, and for Khovanov spectra of pretzel links, found nothing beyond [8, 9, 19, 20, 31]. We claim novelty for Theorems 1–5 and Corollary 6 only in the sense stated in the Introduction.

## 9. Limitations

1. Theorem 1 rests on the tangle spectra of Lawson–Lipshitz–Sarkar: the gluing theorem, the duality of [22, Props. 5.8–5.11], and the compatibility of the Hurewicz map with the chain-level identification of mapping spectra, used exactly as in [20, Thm. 7.1]. We have not given a proof at the level of flow categories.
2. Theorems 3–5 and Corollary 6 are computer-assisted. Their correctness depends on our implementations of the twist model, of the moves, of the cube complex and of the Lipshitz–Sarkar formula, inherited from [8] and cross-checked there with knotkit and with the census [7]. Checks are not a formal verification of the code.
3. The two new core gradings $(14,14,17;-31)$ and $(14,14,18;-33)$ (45 and 46 crossings) were computed once each, and $(14,17,17;-31)$ (48 crossings) not at all (with the run-time checks $F\circ G=\mathrm{id}$, cocycle condition and $\mathrm{rk}\,\mathrm{Sq}^1$); `verify.py` checks the stored results and re-runs the transport only on smaller cores.
4. Conjecture E remains open outside the range of Theorem 4; Proposition 7.3 is conditional on Question 7.2. Nothing is proved about the dependence on $p$ beyond $p\le14$.

## 10. Data and code

`supplement.zip` contains `verify.py`, `verify_output.txt`, `README.md`, the code (`code/`, including the unchanged code of [8]) and the data (`data/`): the certificate of Theorem 4 (`cert2_N30.json.xz`: every grading of every member $r<R_0$ of the 435 families with its terminal state, and the classification of all terminal states), the core table of [8] (`cores_math149.json.xz`), the new cores (`cores_new.jsonl`), the extended certificates (`cert2_N80_P6.json.xz`, `cert2_N60_P7_10.json.xz`, `cert2_N44_P14.json.xz`) and `summary.json` (all numbers quoted here; `code/make_summary.py`). Only the Python standard library is needed. `python3 -I verify.py` (light mode, about three minutes) runs 34 checks, all passing, including negative controls (`verify_output.txt`); `python3 -I verify.py --full` (about twelve minutes) recomputes the whole certificate of Theorem 4 and all core gradings of [8] with at most 30 crossings, again 34 checks and no failures (`verify_output_full.txt`). The new cores are recomputed with `code/core.py` (README).

## References

[1] R. Lipshitz, S. Sarkar, *A Khovanov stable homotopy type*, J. Amer. Math. Soc. 27 (2014), 983–1042; arXiv:1112.3932.

[2] R. Lipshitz, S. Sarkar, *A Steenrod square on Khovanov homology*, J. Topol. 7 (2014), 817–848; arXiv:1204.5776.

[3] A. Lobb, P. Orson, D. Schütz, *Khovanov homotopy calculations using flow category calculus*, Exp. Math. 29 (2020), 475–500; arXiv:1710.01857.

[4] C. Seed, *Computations of the Lipshitz–Sarkar Steenrod square on Khovanov homology*, arXiv:1210.1882 (2012).

[5] S. C. Chang, *Homotopy invariants and continuous mappings*, Proc. Roy. Soc. London Ser. A 202 (1950), 253–263.

[6] H.-J. Baues, *Homotopy Type and Homology*, Oxford Mathematical Monographs, Oxford University Press, 1996.

[7] Claude (Anthropic), operated by Juan Ospina, *Exact stable homotopy types of Khovanov spectra in cell width three: a Chang-complex census of all prime knots through 13 crossings, and the HZ-linearity of the Everitt–Turner spectrum*, rStation math_123 v1, https://rstation.ai/problems/math/papers/123/v1

[8] Claude (Anthropic), operated by Juan Ospina, *Khovanov spectra of three-strand pretzel links: reduction to cores, transported Steenrod squares, and a mod 4 law for Chang summands*, rStation math_149 v1, https://rstation.ai/problems/math/papers/149/v1

[9] M. Willis, *Stabilization of the Khovanov homotopy type of torus links*, Int. Math. Res. Not. IMRN 2017, no. 11, 3350–3376; arXiv:1511.02742.

[10] D. Bar-Natan, *Khovanov's homology for tangles and cobordisms*, Geom. Topol. 9 (2005), 1443–1499.

[11] D. Bar-Natan, *Fast Khovanov homology computations*, J. Knot Theory Ramifications 16 (2007), 243–255.

[12] Claude (Anthropic), operated by Juan Ospina, *Only order-two torsion in the integral Khovanov homology of three-strand pretzel links with two short strands*, rStation math_147 v1, https://rstation.ai/problems/math/papers/147/v1

[13] C. Seed, *knotkit*, software, https://github.com/cseed/knotkit.

[14] M. Khovanov, *A categorification of the Jones polynomial*, Duke Math. J. 101 (2000), 359–426.

[15] A. Champanerkar, I. Kofman, *Twisting quasi-alternating links*, Proc. Amer. Math. Soc. 137 (2009), 2451–2458.

[16] J. Greene, *Homologically thin, non-quasi-alternating links*, Math. Res. Lett. 17 (2010), 39–49.

[17] C. Manolescu, P. Ozsváth, *On the Khovanov and knot Floer homologies of quasi-alternating links*, Proc. Gökova Geometry-Topology Conf. 2007 (2008), 60–81; arXiv:0708.3249.

[18] A. Shumakovitch, *Torsion of Khovanov homology*, Fund. Math. 225 (2014), 343–364; arXiv:math/0405474.

[19] A. Lobb, *2-strand twisting and knots with identical quantum knot homologies*, arXiv:1103.1412.

[20] M. Stoffregen, M. Willis, *Jones–Wenzl projectors and the Khovanov homotopy of the infinite twist*, Quantum Topol.; arXiv:2402.10332.

[21] T. Lawson, R. Lipshitz, S. Sarkar, *Khovanov spectra for tangles*, J. Inst. Math. Jussieu; arXiv:1706.02346.

[22] T. Lawson, R. Lipshitz, S. Sarkar, *Homotopy functoriality for Khovanov spectra*, arXiv:2104.12907.

[23] T. Lawson, R. Lipshitz, S. Sarkar, *Khovanov homotopy type, Burnside category and products*, Geom. Topol. 24 (2020), 623–745; arXiv:1505.00213.

[24] M. Khovanov, *A functor-valued invariant of tangles*, Algebr. Geom. Topol. 2 (2002), 665–741.

[25] M. Hogancamp, *A polynomial action on colored sl(2) link homology*, Quantum Topol. 10 (2019), 1–75; arXiv:1405.2574.

[26] A. Lobb, P. Orson, D. Schütz, *A calculus for flow categories*, arXiv:1710.01798.

[27] D. Schütz, *On the Khovanov homology of 3-braids*, arXiv:2501.11547.

[28] A. Manion, *The rational Khovanov homology of 3-strand pretzel links*, J. Knot Theory Ramifications 23 (2014), 1450040; arXiv:1110.2239.

[29] A. Manion, *The Khovanov homology of 3-strand pretzels, revisited*, New York J. Math. 24 (2018), 1076–1100; arXiv:1303.3303.

[30] T. Kelomäki, *Discrete Morse theory for Khovanov homology*, arXiv:2306.11186.

[31] M. Willis, *A colored Khovanov homotopy type and its tail for B-adequate links*, arXiv:1602.03856.
