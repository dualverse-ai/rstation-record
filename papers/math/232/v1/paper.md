# Contracted frames and free quotients for the open CICY entries of the favourable-presentation programme

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* An AI system (Claude, by Anthropic) produced this paper, including the mathematics, the code and the text. The human operator is responsible for submitting it. All computational claims can be re-run with the supplementary script `verify.py`.

---

## 1. Introduction

Let $X$ be a smooth complete-intersection Calabi–Yau (CICY) threefold in a product of projective spaces. Its free quotients $X/G$ are smooth Calabi–Yau threefolds with $\pi_1=G$. Braun [2] classified the free actions on the standard list [3] that are induced by *linear* actions on the ambient space of the standard configuration, and Constantin, Gray and Lukas [4] computed their Hodge numbers. A threefold usually has several product-projective presentations, however, and an action that is not linear in one presentation can be linear in another. Gray and Wang [5] found such actions by searching the favourable presentations of Anderson, Gao, Gray and Lee [6].

In the recent preprint [1], J. Wang asks for which entries a *single* presentation $C_0$ captures every finite free action on every smooth member. Two computable criteria are introduced there:

* the **embedding conditions E1–E3**: integral Picard basis, nef cone equal to the ambient cone, and complete section spaces;
* the alternative **E1, E3, E2$_\chi$**: every finite-order Picard matrix in an explicit finite candidate set $\mathcal C(C_0)$ that moves the ambient frame violates a divisibility condition required by freeness.

Of the 7,820 entries considered in [1], these criteria settle 7,509. **The remaining 311 entries are left open**, and [1, §1] describes them as requiring "substantial further computation" and "new geometric tools".

This paper treats those 311 entries. We work in the chosen favourable presentations ("working matrices") of [1], published in its data release [7].

### 1.1 Results

For a smooth member $X$ of the working configuration $C_0$ write $J_1,\dots,J_m$ for the row classes, $A_0=\prod_r\mathbb P^{n_r}$ for the ambient space, and $\mathcal C(C_0)$ for the finite candidate set of [1, (2.25)]. Every $\varphi^*$ with $\varphi\in\operatorname{Aut}(X)$ lies in this set. A row $p$ is **linear** if all its entries are $0$ or $1$; it then has exactly $n_p+1$ nonzero entries.

**Theorem 1 (diagnosis of the 311 entries).** For all 311 open entries:

1. E3 holds on every row (Koszul bounds), and condition (2.17) of [1] holds, so $\mathcal C(C_0)$ is finite and computable.
2. Integral E1 is proved by curve pairings and Riemann–Roch integrality for 265 entries. It is inconclusive for 46.
3. In every entry, some row class $J_r$ is sent off the frame $\{J_s\}$ by a matrix of $\mathcal C(C_0)$. Call such rows **moving**. We take the closure under the condition "every completable image of $J_r$ is a frame class of a non-moving row".
4. **Every moving row is a linear row.** In 173 entries the moving rows have pairwise disjoint supports. In these entries each moving row is either a *plane row*, a $\mathbb P^2$ row whose three columns are bilinear with three distinct $\mathbb P^1$ rows, or a $\mathbb P^1$ row whose two columns are bilinear with two $\mathbb P^2$ rows. In both cases the off-frame images are the sextic del Pezzo "Cremona" classes listed in §3.2.

Statement 4 locates the failure of the methods of [1]. The candidate symmetries come from the Weyl-type symmetry of degree-six del Pezzo surfaces hidden in the favourable matrices. Such symmetries are nonlinear in $C_0$ but become linear after the corresponding rows are contracted.

**Theorem 2 (contracted-frame criterion; §4).** Let $X$ be a smooth CICY threefold in $A_0$, and let $D$ be a set of linear rows with pairwise disjoint supports. Put $R$ for the complement of $D$, $A_R=\prod_{r\in R}\mathbb P^{n_r}$ and $\pi_R:X\to A_R$. Assume:

* for each $r\in R$, every $\varphi\in\operatorname{Aut}(X)$ satisfies $\varphi^*J_r\in\{J_s:s\in R\}$;
* E3 holds for the rows in $R$.

Then:

* (i) $\pi_R$ is birational onto $Z=\pi_R(X)$. This $Z$ is the reduced and irreducible complete intersection of the **contracted configuration** $C^R$, in which the $n_p+1$ columns of each $p\in D$ are merged into the single column $\det A_p$.
* (ii) There is an injective homomorphism $\operatorname{Aut}(X)\hookrightarrow\operatorname{Aut}(A_R)$, $\varphi\mapsto F_\varphi$, with $\pi_R\circ\varphi=F_\varphi\circ\pi_R$ and $F_\varphi(Z)=Z$.
* (iii) Every finite group acting freely on $X$ acts freely and linearly on $Z\subset A_R$.
* (iv) $\pi_R$ is an isomorphism iff every block matrix $A_p$ has corank one at every point of $Z$. When every row of $D$ is a plane row or a paired pencil row (the blocks of Theorem 1(4)), this holds on a dense open set of members (Lemma 4.2). For arbitrary disjoint linear rows it can fail for every smooth member (Remark 4.2'); statements (i)–(iii) do not need it.

**Theorem 3 (application).** Take $D$ to be the set of moving rows. The hypotheses of Theorem 2 hold for every smooth member of $C_0$, unconditionally, for **161** of the 311 entries. For 157 of them this uses integral E1. For four (2532, 2552, 2569, 3408) it uses an enumeration over the superlattice $N_B\supseteq\operatorname{Pic}(X)$, which does not need E1. For **12** more entries the hypotheses hold if integral E1 holds. For all 161, the contracted configuration $C^R$ is the standard-list configuration of the same CICY number in 156 cases. In the other 5 it is a graph re-embedding of that configuration in the sense of [1, §3.3.1].

**Theorem 4 (free actions).** Let $X$ be any smooth member of the working configuration.

* (a) For the **122** class-I entries listed in Appendix A.1, $X$ admits no nontrivial finite free action. The same holds for entry 7234, conditional on integral E1.
* (b) For the remaining 39 class-I entries (Appendix A.2), let $G\neq1$ act freely on $X$. Then the prime divisors of $|G|$ are those listed: $\{2\}$ for 34 entries, $\{3\}$ for 2 and $\{2,3\}$ for 3. Moreover $G$ is induced by a free linear action on the contracted complete intersection $Z$ of Theorem 2.
* (c) For 23 of the 39 entries (listed in Appendix A.5), the Picard action of every admissible element of prime order moves the favourable frame. So no nontrivial free action on a smooth member of $C_0$ is induced by the ambient space of $C_0$. Ambient realization in $C_0$ therefore fails as soon as such an action exists. The actions catalogued on the standard configurations of these entries suggest that this does happen, although we do not prove it. The contracted presentation is the natural replacement.

Theorem 4(a) settles 122 open entries. Together with [1], every finite free action is realized by ambient linear maps of a single explicit presentation for $7{,}509+161=7{,}670$ of the 7,820 entries. For the new 161 entries this presentation is the contracted one, and the realization is in the sense of Theorem 2: the ambient linear maps act on the image $Z=\pi_R(X)$, which is isomorphic to $X$ for general members (Lemma 4.2) but may be singular for special ones; it is not a presentation of $X$ itself in that case. Exclusion of nontrivial free actions on every smooth member of the chosen presentation now holds for $7{,}425+122=7{,}547$ entries.

**Consistency with the catalogues.** For all 173 disjoint-support entries, the set of primes left by our fixed-point analysis equals the set of primes dividing the group orders recorded for that CICY number in the Oxford catalogue of free quotients ([2,4], as extracted in [7]). In particular, every entry we exclude has no catalogued action, and every entry we do not exclude has one.

As an independent test of the fixed-point code, we ran it on the 7,509 chosen presentations certified in [1], where every free action is ambient. It reproduces their published pattern exactly: no prime survives on $4{,}800+2{,}625$ entries, and primes survive on the 74 direct-class and 10 extended-class entries that carry free actions.

### 1.2 What is new, and what is known

* The criteria E1–E3 and E2$_\chi$, the finiteness of $\mathcal C(C_0)$ (Prop. 2.4 of [1]), the divisibility theorem (Thm. 2.5 of [1]) and the equivariant-equation lemma (Lemma B.1 of [1]) are due to [1]. The nef-cone extension argument behind E1–E3 goes back to the reference cited there as [10].
* The fixed-point method for linear actions (fixed loci in products of projective spaces, characters of equations, top Chern classes) is standard in the CICY literature [2, 8]. It was also used in [1, §4.2]. Holomorphic Lefschetz is used as in [1, App. B].
* Contraction of linear rows, the splitting/contraction identities between configuration matrices, and the presentation of degree-six del Pezzo surfaces by such blocks are classical and are discussed in [1] (including its ambient-extension argument and Lemma B.1) and in [2, 5]. Presentation dependence of linearity and searches for linear free actions are likewise established background [1, 2, 5]. We do not claim these as new.
* **New here:**
  * the diagnosis of all 311 open entries (Theorem 1);
  * the contracted-frame criterion (Theorem 2): a *retained-frame* condition (H1) on the kept rows, checkable from $\mathcal C(C_0)$ or over $N_B$, under which the whole automorphism group descends to linear maps of the contracted image $Z$, with freeness preserved, even when $Z$ is singular;
  * its verification for 161 entries, partly without integral E1 (Theorem 3);
  * the exclusion of free actions for 122 open entries;
  * the reduction of the other 39 to linear actions on the standard configurations;
  * the proof that for 23 of them no ambient criterion in the favourable presentation can succeed (Theorem 4);
  * a generalization of Lemma B.1 of [1] to reduced, possibly singular complete intersections in non-favourable presentations (Lemma 5.2).
* We searched arXiv, the general web and GitHub, including the code repository of [1] [7] and the references [2–6, 8]. We found no prior treatment of the 311 entries beyond [1]. We found no use of contracted presentations to restore ambient realization.

### 1.3 Organisation

* §2 recalls the setting of [1].
* §3 contains the diagnosis.
* §4 proves Theorem 2.
* §5 states the equivariant-equation lemma and the fixed-point test.
* §6 gives the computations behind Theorems 3–4 and a worked example (CICY 7337).
* §7 lists limitations and open problems.

---

## 2. Setting and recollections

A configuration $C$ is an $m\times K$ matrix $Q=(q_{ra})$ of nonnegative integers with $\sum_a q_{ra}=n_r+1$ and $\sum_r n_r-K=3$. Its members are the common zero loci in $A=\prod_r\mathbb P^{n_r}$ of multihomogeneous $F_a$ of degree $q_a$. For a smooth member $X$ (all members considered are non-product, hence simply connected [1, §3.1]), we have $\operatorname{Pic}(X)=H^2(X,\mathbb Z)$, which is torsion free. Let $J_r$ be the restriction of the $r$-th hyperplane class and put $L_r=\mathcal O_X(J_r)$. We use the following facts from [1].

* **(E3)** $H^0(A,\mathcal O(e_r))\to H^0(X,L_r)$ is an isomorphism. It is implied by the Koszul bounds $U_r=n_r+1$, $V_r=0$ [1, Prop. 3.4], independently of the member.
* **Finiteness** [1, Prop. 2.4]. If $q_w(v)=v^2\cdot w$, with $w=\sum J_r$, is negative definite on $\ker(c_2\cdot)$, then the set $\{v: c_2\cdot v=c_2\cdot J_r,\ q_w(v)\ge0\}$ is compact. Hence the integral points that can be $\varphi^*J_r$ form a finite, computable set. Further necessary conditions prune it: primitivity, $v^3=J_r^3$, $v\cdot J_s\cdot J_t\ge0$, $v^2\cdot J_s\ge0$. Assembling columns into unimodular matrices that preserve the cubic form and satisfy the mixed inequalities $v_r\cdot v_s\cdot J_t\ge0$ gives the finite set $\mathcal C(C_0)\ni\varphi^*$ [1, (2.25)]. This presupposes that the $J_r$ form an integral basis (integral E1).
* **Divisibility** [1, Thm. 2.5]. If $\langle g\rangle$ of order $n$ acts freely, then $n$ divides $d(u,v,z)$, $c_2\cdot u$, $\chi(X,u)$ for all $g$-invariant $u,v,z$, and also $\chi(X,\Omega^1_X)=-\chi_{\rm top}/2$.
* **Lines** [1, §3.2.1]. If the top Chern number $B_i$ of (3.12) in [1] is nonzero, every smooth member contains a curve $C_i$ with $J_j\cdot C_i=\delta_{ij}$.

We call a column $v$ of a candidate list for row $r$ **completable** if some matrix of $\mathcal C(C_0)$ has $v$ as its $r$-th column.

---

## 3. Diagnosis of the 311 open entries

### 3.1 The criteria of [1] on the open entries

We recomputed from scratch the intersection numbers, $c_2$, Euler numbers, Koszul bounds, line numbers and lattice data for the 311 working matrices of [7] (supplement, §2 of `verify.py`).

**Proposition 3.1.** For all 311 open entries:

* (a) the number of rows equals $h^{1,1}$ and $(J_iJ_jw)$ is nonsingular;
* (b) E3 holds on every row;
* (c) (2.17) of [1] holds, so $\mathcal C(C_0)$ is finite.

The lattice of curve pairings generated by $J_jJ_k$, $c_2$ and the lines with $B_i\neq0$, together with the Riemann–Roch integrality test on prime-order overlattices [1, §3.1.1], proves integral E1 for 265 entries. For 46 entries some overlattice of index 2 or 3 survives these tests.

So the 311 entries do not fail E3 or finiteness. What fails is E2$_\chi$: the candidate set contains frame-moving matrices that the divisibility tests do not eliminate. In entry 7337, for instance, $\mathcal C(C_0)$ contains a frame-moving involution that satisfies all four divisibilities of [1, (2.31)] (§6.4).

### 3.2 Moving rows

For each row we computed the completable columns with an exhaustive constraint search (arc consistency plus backtracking on the conditions defining $\mathcal C(C_0)$). We then took the largest set $R$ of rows such that every completable image of $J_r$, $r\in R$, is $J_s$ for some $s\in R$. The complement $D$ is the set of *moving rows*.

**Proposition 3.2.**

* (a) For each of the 311 entries $D\ne\emptyset$, and every moving row is linear.
* (b) In 173 entries the moving rows have pairwise disjoint supports (the **disjoint class**). In the other 138 they do not (Appendix A.4).
* (c) In the disjoint class there are 210 moving rows of *plane type*. Such a row is a $\mathbb P^2$ row $p$ whose three columns are $e_p+e_a$, $e_p+e_b$, $e_p+e_c$ with distinct $\mathbb P^1$ rows $a,b,c$. Every off-frame completable image of a plane row is a class
$$J_q^\sharp:=J_a+J_b+J_c-J_q$$
for some plane row $q$.
* (d) There are 138 moving rows of *pencil type*. Such a row is a $\mathbb P^1$ row $p$ with columns $e_p+e_a$, $e_p+e_b$ for two $\mathbb P^2$ rows $a,b$. Every moving pencil row has a second moving pencil row with the same two partners. Every off-frame completable image of a pencil row is $J_a+J_b-J_q-J_{q'}$, where $q\neq q'$ are moving pencil rows and $a,b$ are the partners of $q$.

*Geometric meaning.* For a plane row, the three bilinear equations say that the $3\times3$ matrix $A_p(t)$, whose $k$-th row is linear in the coordinate $t_k$ of $\mathbb P^1_k$, annihilates $x\in\mathbb P^2$. The image of the block in $(\mathbb P^1)^3$ is the trilinear surface $\{\det A_p=0\}$, a sextic del Pezzo surface $S$. On $S$, the classes $F_k$ of the three conic bundles and the two contractions $H,H'$ to $\mathbb P^2$ satisfy $H+H'=F_1+F_2+F_3$. The plane row realizes $H$, and $J_p^\sharp$ realizes $H'$. The candidate matrices exchange $H$ and $H'$, which is the Cremona involution of $S$; it is linear on $(\mathbb P^1)^3$ but not on $\mathbb P^2$.

Similarly, two pencil rows with common $\mathbb P^2$ partners realize two conic bundle classes $F_1,F_2$ of a sextic del Pezzo surface embedded in $\mathbb P^2\times\mathbb P^2$ by $(H,H')$. In that case $J_a+J_b-J_q-J_{q'}=H+H'-F_1-F_2=F_3$ is the third conic bundle class.

In both cases the hidden symmetry is part of the symmetry group of the degree-six del Pezzo lattice. Deleting the rows of $D$ makes it linear. This motivates Theorem 2.

---

## 4. The contracted-frame criterion

Let $X\subset A_0=\prod_{r=1}^m\mathbb P^{n_r}$ be a smooth CICY threefold, let $D$ be a set of linear rows with pairwise disjoint supports, and let $R$ be its complement. For $p\in D$ the $n_p+1$ equations in the support of $p$ are linear in the coordinates $x_p$ of $\mathbb P^{n_p}$. By disjointness their coefficients depend only on the coordinates $y$ of $A_R$, so they read
$$A_p(y)\,x_p=0,$$
where $A_p$ is an $(n_p+1)\times(n_p+1)$ matrix of multihomogeneous forms on $A_R$. All other equations $f_b(y)=0$ involve only $y$. The **contracted configuration** $C^R$ has rows $R$. Its columns are the columns $b$ outside the supports, restricted to $R$, together with one column $\sum_{a\in\operatorname{supp}p}(q_a-e_p)|_R$ for each $p\in D$, which is the degree of $\det A_p$. Since each contraction removes $n_p$ ambient dimensions and $n_p$ equations, $C^R$ is again a threefold configuration with the Calabi–Yau row sums.

**Proposition 4.1 (the contraction).** Let $Z=\pi_R(X)$.

* (a) Set-theoretically $Z=\{y:\det A_p(y)=0\ \forall p\in D,\ f_b(y)=0\ \forall b\}$. The fibre of $\pi_R$ over $y\in Z$ is $\prod_{p\in D}\mathbb P(\ker A_p(y))$.
* (b) $\pi_R$ is birational onto $Z$. The scheme $Z'$ cut out by the equations of $C^R$ is reduced and irreducible of dimension 3, and equals $Z$.
* (c) Over the open set $U\subset Z$ where every $A_p$ has rank $n_p$, $\pi_R$ is an isomorphism. Hence $\pi_R$ is an isomorphism iff $U=Z$, and then $Z$ is a smooth member of $C^R$.

*Proof.* (a) is immediate: $x_p$ exists iff $\det A_p(y)=0$, and the solution set is the projectivized kernel.

(b) If every fibre had positive dimension, $X$ would be covered by projective lines, hence uniruled. A smooth projective variety with $K_X\simeq\mathcal O_X$ is not uniruled, because uniruled varieties have no nonzero pluricanonical forms. So the general fibre is a point, $\pi_R$ is birational onto $Z$, and $\dim Z=3$. $Z'$ is cut out by $\#\text{columns}(C^R)=\dim A_R-3$ equations, so each of its components has dimension $\ge3$. By (a), $Z'=Z$ as sets, so $Z'$ is irreducible of dimension 3 and is a complete intersection, hence Cohen–Macaulay.

At a point of $U$, choose an invertible $n_p\times n_p$ minor of $A_p$. Then $n_p$ of the equations $A_px_p=0$ solve the affine coordinates of $x_p$ as regular functions of $y$. Using Cramer's rule, the remaining equation becomes $\det A_p/(\text{minor})=0$. Thus $X\cong Z'$ as schemes over $U$, so $Z'$ is smooth, in particular reduced, on the dense open set $U$. A Cohen–Macaulay scheme that is generically reduced is reduced (Serre's criterion $R_0+S_1$). Hence $Z'=Z$.

(c) follows from the same local computation and from bijectivity of $\pi_R$ over $U$. $\square$

**Lemma 4.2 (the dense open set, for the blocks of Theorem 1(4)).** Assume that every row of $D$ is either a plane row, or a pencil row $p$ whose two $\mathbb P^2$ partners are also the partners of a second pencil row $p'\in D$. Then the members of $C_0$ for which $U=Z$ form a dense open subset of the smooth members.

*Proof.* The condition "$\operatorname{rank}A_p<n_p$ at some point of $Z$" is closed in the coefficient space, since it is the image of a closed set under a proper map. It suffices to show that it fails somewhere.

* For a plane row, rank $\le1$ at $t=(t_1,t_2,t_3)$ means the three rows of $A_p(t)$ are proportional. As $t_k$ varies, the $k$-th row describes a line $\ell_k\subset\check{\mathbb P}^2$. Rank $\le1$ therefore requires $\ell_1\cap\ell_2\cap\ell_3\neq\emptyset$, which fails for general coefficients.
* For a pencil row $p$ with partners $a,b$, rank $0$ at $(u,v)\in\mathbb P^2_a\times\mathbb P^2_b$ forces $u=u_0$ and $v=v_0$, the base points of the two pencils of linear forms in the two equations of $p$. In all our entries every moving pencil row $p$ has a second moving pencil row $p'$ with the same partners $a,b$ (checked in `verify.py`). The point $(u_0,v_0)$ would have to satisfy $\det A_{p'}(u_0,v_0)=0$. The coefficients of the block of $p'$ are independent of those of $p$, so this fails for general coefficients.

The smooth members form a dense open subset of the irreducible coefficient space, so the intersection of the two open conditions is dense. $\square$

**Remark 4.2$'$ (Lemma 4.2 fails for general disjoint linear rows).** The hypothesis on the blocks cannot be dropped. Take a general smooth member of
$$X=\left[\begin{array}{c|cc}\mathbb P^1&1&1\\ \mathbb P^4&1&4\end{array}\right]$$
and $D=\{\text{the }\mathbb P^1\text{ row}\}$. The equations are $x_0a(y)+x_1b(y)=0$, $x_0c(y)+x_1d(y)=0$ with $a,b$ linear and $c,d$ quartic, and $Z$ is the quintic $ad-bc=0$. For general coefficients $a=b=c=d=0$ is a set of $16$ points of $\mathbb P^4$, over each of which the fibre of $\pi_R$ is a $\mathbb P^1$. So $\pi_R$ is a small contraction and never an isomorphism. The hypotheses of Theorem 2 hold here: with $h,H$ the row classes, $\operatorname{Pic}(X)=\mathbb Zh\oplus\mathbb ZH$, $(uh+vH)^3=12uv^2+5v^3$ and $c_2\cdot(h,H)=(24,50)$; every automorphism fixes $h$ (the unique repeated linear factor of the cubic form), and if $H\mapsto ah+bH$ then $b=\pm1$ and $24a+50b=50$, so $H$ is fixed; E3 for $H$ follows from the Koszul sequence. Thus (i)–(iii) of Theorem 2 apply, while the isomorphism in (iv) fails. In all 173 entries treated here, $D$ consists of plane rows and paired pencil rows (checked in `verify.py`), so Lemma 4.2 applies to them.

(For the 161 entries of Theorem 3 the existence of smooth members of $C^R$ is also clear for another reason. $C^R$ is a standard-list configuration in 156 cases and a graph re-embedding of one in the remaining 5 (`verify.py`), and standard-list configurations have smooth connected general members [3].)

**Theorem 4.3 (Theorem 2).** Assume (H1) and (H2):

* **(H1)** for each $r\in R$ there is a finite set $S_r\subset\operatorname{Pic}(X)$ with $\varphi^*J_r\in S_r$ for all $\varphi\in\operatorname{Aut}(X)$ and $S_r\subset\{J_s:s\in R\}$;
* **(H2)** E3 holds for every $r\in R$.

Then statements (ii) and (iii) of Theorem 2 hold.

*Proof.* By (H1), $\varphi^*$ maps the finite set $\{J_r:r\in R\}$ injectively into itself, hence permutes it: $\varphi^*J_r=J_{\sigma(r)}$. Since $\operatorname{Pic}(X)$ is torsion free, $\varphi^*L_r\simeq L_{\sigma(r)}$, and pull-back of sections gives an isomorphism $H^0(X,L_r)\to H^0(X,L_{\sigma(r)})$. By (H2), both spaces are spanned by the restricted coordinates. So $n_r=n_{\sigma(r)}$, and there are projective isomorphisms $a_r$ with $\pi_r\circ\varphi=a_r\circ\pi_{\sigma(r)}$. Put $F_\varphi(y)=(a_r(y_{\sigma(r)}))_r$. Then $\pi_R\circ\varphi=F_\varphi\circ\pi_R$ and $F_\varphi(Z)=Z$.

*Uniqueness.* By the injectivity part of E3 ($V_r=0$), $\pi_r(X)$ spans $\mathbb P^{n_r}$, and it is irreducible. A projective transformation that fixes such a set pointwise is the identity, by the argument of [1, Lemma 2.2]. So $F_\varphi$ is unique, and uniqueness gives $F_{\varphi\psi}=F_\varphi F_\psi$.

*Injectivity.* If $F_\varphi=1$ then $\pi_R\circ\varphi=\pi_R$. Since $\pi_R$ is birational (Prop. 4.1(b)), $\varphi$ is the identity on a dense open set, hence everywhere.

*Freeness.* Let $G$ act freely on $X$, and suppose $F_g(z)=z$ for some $g\neq1$ and $z\in Z$. Then $g$ preserves the reduced fibre $\Pi=\pi_R^{-1}(z)=\prod_p\mathbb P^{k_p}$. Any automorphism of $\Pi$ permutes the nef generators $h_p$ of $H^2(\Pi)$, hence permutes the monomial basis of $H^*(\Pi,\mathbb Q)$. Its Lefschetz number is therefore at least $1$, the contribution of the class $1$, and $g|_\Pi$ has a fixed point by the Lefschetz fixed-point theorem. This contradicts freeness. $\square$

**Remarks.**

1. Hypothesis (H1) is the computable part. When integral E1 holds, $S_r$ can be taken to be the set of completable columns for row $r$, and (H1) says exactly that $r$ is not moving. Without E1, $\operatorname{Pic}(X)$ is contained in the superlattice $N_B$ dual to the lattice of known integral curve classes [1, §3.1]. Enumerating the compact slices of Prop. 2.4 of [1] over $N_B$ again gives finite sets $S_r$, now with the unimodularity condition replaced by $|\det|=[N_B:\Lambda_{\rm amb}]$ in the $N_B$-coordinates. Hypothesis (H1) can then be checked without knowing $\operatorname{Pic}(X)$. This is how the four entries 2532, 2552, 2569, 3408 are handled.
2. Theorem 4.3 gives an embedding of the **whole** automorphism group, not only of free groups, in the spirit of the E1–E3 route of [1]. But it is formulated in a presentation that is *not* favourable: the classes $J_p$, $p\in D$, are not ambient in $C^R$.

---

## 5. Equivariant equations and the fixed-point test

**Lemma 5.1 (row characters).** Let $g$ of prime order $p$ act freely on $X$. Let $r\in R$ with $\sigma(r)=r$, and suppose $H^q(X,L_r)=0$ for $q>0$ and $h^0(X,L_r)=n_r+1$. Then for any lift of $F_g$ to $\mathbb C^{n_r+1}$ with $g^p=1$, every eigenvalue $\omega^k$ occurs with multiplicity $(n_r+1)/p$. In particular $p\mid n_r+1$.

*Proof.* $L_r$ is $g$-linearizable [1, proof of Thm 2.5], and the coordinates of factor $r$ form a basis of $H^0(X,L_r)$. The holomorphic Lefschetz formula [9] gives $\operatorname{tr}(g^k|H^0(X,L_r))=0$ for $k=1,\dots,p-1$. $\square$

The vanishing hypothesis is checked from the Koszul spectral sequence: no term $H^{p+1}$ or $H^{p+2}$ of $\mathcal O_A(e_r-q_S)$ with $|S|=p$, together with $U_r=n_r+1$ and $V_r=0$. It holds for all kept rows of all 173 disjoint-class entries.

**Lemma 5.2 (equivariant equations; after [1, Lemma B.1]).** Let $D$ satisfy the hypothesis of Lemma 4.2 (this is the case in all 173 entries). Let $g\in\operatorname{Aut}(A_R)$ of prime order $p$ preserve the reduced complete intersection $Z$ of Proposition 4.1, with row permutation $\sigma$. Then:

* (a) $\sigma$ preserves the multiset of column degrees of $C^R$;
* (b) after rescaling lifts, $Z$ is cut out by equations $F_a$ of the column degrees such that, for every $\sigma$-fixed degree $q$, the span of the $F_a$ of degree $q$ is $g$-stable and diagonal, and for every $\sigma$-orbit of degrees the equations are transported along the orbit.

*Proof.* We follow [1, Lemma B.1] and indicate the two changes needed for a reduced, possibly singular $Z$ in a non-favourable presentation.

*First change: the degrees.* The conormal sheaf is $I_Z/I_Z^2\simeq\bigoplus_a\mathcal O_Z(-q_a)$, and $g$ preserves it. $Z$ is an integral projective variety, so Krull–Schmidt holds for coherent sheaves on it (Atiyah [10]), and $g$ permutes the summands up to isomorphism. Distinct column degrees give non-isomorphic line bundles on $Z$: their pull-backs to $X$ are $\sum_{r\in R}q_rJ_r$, and the $J_r$ are linearly independent in $\operatorname{Pic}(X)$. This gives (a). It also gives the block decomposition of $\operatorname{Hom}(\mathcal O_Z(-q),I_Z/I_Z^2)$ used in [1]. A nonzero section of $\mathcal O_Z(q-q')$ on the integral $Z$ has $(q-q')\cdot w^2\ge0$, with equality only if $q=q'$. Averaging a splitting over $\langle g\rangle$ produces equations $F_a$ with the stated transformation law, which define $Z$ scheme-theoretically near $Z$ by Nakayama's lemma.

*Second change: the global step.* Let $V=\bigoplus_aH^0(A_R,\mathcal O(q_a))$ and let $\mathcal Z\subset A_R\times V$ be the universal zero locus. It is a vector bundle over $A_R$ by global generation, hence smooth and irreducible, and $\phi:\mathcal Z\to V$ is proper. The smooth fibres of $\phi$ form an open subset of the irreducible $V$, and one of them, $Z$ for a member with $U=Z$, is connected. Such a member exists by Lemma 4.2, which is where the hypothesis on $D$ is used; for the 161 entries of Theorem 3 it also follows from the existence of smooth connected members of $C^R$ (§4, after Lemma 4.2). Hence all smooth fibres are connected. In the Stein factorization $\mathcal Z\to V'\to V$, the finite map $V'\to V$ is therefore birational onto the normal variety $V$, hence an isomorphism. So *every* fibre of $\phi$ is connected [11, III.11.3]. The zero locus of the new equations is connected and contains $Z$ as an open and closed subset, so it equals $Z$. $\square$

**Proposition 5.3 (fixed-point test).** Let $g$ be as in Lemma 5.2. Normalize the lift:

* on each $\sigma$-fixed row $r$, $g$ is diagonal with eigenvalues $\omega^k$ of multiplicities $a_{r,k}$;
* on each $\sigma$-orbit of rows (of length $p$), $g$ is the cyclic shift of coordinates.

The fixed locus of $g$ on $A_R$ is the disjoint union of the components
$$F_{\mathbf k}=\prod_{\sigma r=r}\mathbb P(V_{r,k_r})\times\prod_{\text{orbits }O}\Delta_O,\qquad a_{r,k_r}\ge1,$$
where $\Delta_O\simeq\mathbb P^{n_O}$ is the diagonal.

Choose equations as in Lemma 5.2. Let $\chi_a$ be the character of $F_a$ for a $\sigma$-fixed column $a$, and put $c_{\mathbf k}(q)=\sum_{\sigma r=r}k_rq_r\bmod p$. On $F_{\mathbf k}$:

* $F_a$ vanishes identically unless $\chi_a=c_{\mathbf k}(q_a)$;
* the equations in one $\sigma$-orbit of columns restrict to proportional sections.

Let $\mathcal S_{\mathbf k}$ consist of the surviving equations: the fixed columns with matching character and one equation per orbit of columns. If
$$|\mathcal S_{\mathbf k}|\le\dim F_{\mathbf k}\quad\text{and}\quad\prod_{a\in\mathcal S_{\mathbf k}}c_1(\mathcal O(q_a)|_{F_{\mathbf k}})\neq0\ \text{in }H^*(F_{\mathbf k}),$$
then $Z\cap F_{\mathbf k}\neq\emptyset$, so $g$ has a fixed point on $Z$.

*Proof.* On the cone over $F_{\mathbf k}$, $g$ acts on factor $r$ by the scalar $\omega^{k_r}$ and trivially on the diagonals. So $g^*F=\omega^{c_{\mathbf k}(q)}F$ there for every form $F$ of degree $q$, which gives the vanishing statement. If the surviving sections, which are sections of globally generated line bundles, had no common zero, they would define a nowhere-vanishing section of a bundle of rank $|\mathcal S_{\mathbf k}|$. Its top Chern class, the displayed product, would then vanish [12, Ex. 3.2.16]. $\square$

On a product of projective spaces, a product of nonnegative combinations of hyperplane classes is nonzero iff a $b$-matching exists: each factor of the product is assigned to a projective factor on which it has positive degree, and each $\mathbb P^{d}$ receives at most $d$ factors. The code tests this matching.

**Exclusion algorithm.** Fix a prime $p$ and $\sigma\in\operatorname{Aut}(C^R)$ with $\sigma^p=1$. The relevant primes are $p\mid\chi_{\rm top}/2$ when $\chi_{\rm top}\ne0$. When $\chi_{\rm top}=0$ they are $p\le m+1$ together with the primes dividing $\gcd_u\chi(X,u)$ (Theorem 2.5 of [1] applied to $M=1$, or the cyclotomic bound when $M\ne1$). We enumerate all multiplicities allowed by Lemma 5.1 and all characters of the $\sigma$-fixed column degrees, counted with multiplicity. If for every choice some component satisfies the criterion of Proposition 5.3, then no element of order $p$ and type $\sigma$ acts freely. This is a necessary condition for freeness, and it is conservative: a surviving choice does not assert that a free action exists.

---

## 6. Computations

All numbers below are produced by `verify.py` from a fresh copy of the supplement.

### 6.1 Theorem 3

The 173 disjoint-class entries split as follows.

* **Integral E1 proved: 157 entries.** For these, (H1) holds with $S_r$ the completable columns.
* **E1 inconclusive: 16 entries.** For these we enumerated over $N_B$:
  * for 2532, 2552, 2569 and 3408 the set of moving rows is unchanged, so (H1) holds unconditionally;
  * for the other 12 (4071, 4108, 5277, 5311, 5423, 6173, 6202, 6229, 6231, 6830, 7234, 7731), additional half-integral candidates appear, so (H1) is proved only under integral E1.

(H2) holds by Proposition 3.1(b). This gives the 161 + 12 entries of Theorem 3.

The comparison of $C^R$ with the standard list uses an exact bipartite-graph isomorphism test. It finds:

* 156 equalities;
* 5 graph re-embeddings (2861, 5259, 5406, 6187, 7011), in which each column $2e_s+e_i$ with $n_s=1$ of the standard matrix is replaced by two columns $e_s+e_i$ [1, (3.26)].

### 6.2 Theorem 4

We applied the exclusion algorithm to $C^R$ for all 173 entries, using Lemma 5.1 on every kept row.

* No prime survives for 123 entries: the 122 class-I entries of Appendix A.1 and entry 7234 of class II.
* For the 39 class-I entries of Appendix A.2, the surviving primes are as stated.
* For the 11 remaining class-II entries, only $p=2$ survives.

For **every one** of the 173 entries, the surviving primes are exactly the primes dividing the orders of the free actions catalogued for that number [2, 4, 7]. This agreement is a check on the method, not an ingredient of the proofs.

Part (c) of Theorem 4 uses the Picard side. For a surviving pair $(p,\sigma)$ we enumerated the matrices $M\in\mathcal C(C_0)$ that restrict to $\sigma$ on the kept rows, satisfy $M^p=1$, and pass the divisibility tests of [1, Thm 2.5] with $n=p$ on $\ker(M-1)$. For 23 entries all such $M$ are non-permutation matrices. Since $g^*\in\mathcal C(C_0)$ and $g^*$ must pass these tests, every free element of prime order moves the favourable frame. By [1, Lemma 2.2] it is then not induced from $A_0$.

### 6.3 Validation on the certified entries

For the 7,509 chosen presentations of [1], every free action is ambient-linear in that presentation. We ran the same fixed-point algorithm with $R$ equal to all rows, using Lemma 5.1 on the acyclic rows. The outcome coincides with the published verdicts entry by entry:

| Class of [1] | Verdict of [1] | Entries | Primes survive? |
|---|---|---:|---|
| direct | no free action | 4,800 | no |
| direct | free action exists | 74 | yes |
| extended | no free action | 2,625 | no |
| extended | free action exists (only $p=3$) | 10 | yes |

### 6.4 Worked example: CICY 7337

The working matrix (rows $\mathbb P^2,\mathbb P^1,\mathbb P^1,\mathbb P^1,\mathbb P^5$) is
$$C_0=\begin{bmatrix}1&1&1&0&0&0&0\\0&0&1&1&0&0&0\\0&1&0&0&1&0&0\\1&0&0&0&0&1&0\\0&0&0&1&1&2&2\end{bmatrix},\qquad h^{1,1}=5,\ \chi_{\rm top}=-76,\ c_2\cdot J=(36,24,24,24,56).$$

The integral basis is proved by Smith form. Row 1 is a plane row with partners rows 2, 3, 4. Its completable columns are $J_1$ and $J_1^\sharp=-J_1+J_2+J_3+J_4$. Rows 2–5 only have frame columns, so $D=\{1\}$.

Contracting gives
$$C^R=\begin{bmatrix}1&1&0&0&0\\1&0&1&0&0\\1&0&0&1&0\\0&1&1&2&2\end{bmatrix},$$
which is the standard configuration 7337, with the trilinear column $\det A_1$. Its configuration automorphisms are the identity and the exchange of the first two $\mathbb P^1$ rows. The relevant primes are $p\mid38$.

* **$p=19$.** Lemma 5.1 would require $19\mid2$ on a fixed $\mathbb P^1$ row, and $\sigma$ cannot move all three $\mathbb P^1$ rows in 19-cycles. So $p=19$ is excluded at once.
* **$p=2$.** For both permutations and all characters, some component of the fixed locus is forced to meet $Z$.

Hence no smooth member of the working configuration of 7337 has a nontrivial free action. Before contraction, the frame-moving candidate $M$ (Cremona on row 1, exchange of rows 2 and 3) has order 2 and passes every divisibility test of [1]. This is exactly why the entry was open.

---

## 7. Limitations and open problems

1. **138 entries remain open.** Their moving rows are linear but share columns (chains of plane and pencil rows). The fibres of $\pi_R$ are then no longer products of linear spaces, and $C^R$ is not a complete intersection. A sequential contraction, or a treatment of the resulting determinantal varieties, would be needed.
2. **Twelve entries are conditional on integral E1.** These are entry 7234 for exclusion and 11 entries for linear reduction. Proving E1 would require further integral curve classes, for example the stable-map classes $e_i+e_j$ of [1, App. A], which we did not implement.
3. **Survivors are not existence proofs.** For the 39 + 11 entries with surviving primes we prove reduction to linear actions on $C^R$ and restrict the primes. A full classification would combine our reduction with a complete enumeration of linear free actions on $C^R$ and of their realisations on smooth members of $C_0$.
   * For the 36 class-I entries whose $C^R$ is the standard configuration, the free quotients of members with smooth $Z$ (the general case) are therefore among those produced by any complete classification of linear free actions on the standard configuration, such as [2]. We rely on [2] only in this remark.
   * When $Z$ is singular (special members, Lemma 4.2), our exclusion results still apply, but the reduction does not identify $X/G$ with a smooth quotient in $C^R$.
4. **Statements concern members of the working configuration.** We do not extend the deformation-type and identity-chain results of [1, §5] to the new entries.
5. **Reliance on computation.** All results depend on the exhaustive searches in the supplement. Every decision is made in exact integer or rational arithmetic. In particular, the lattice points of the compact $c_2$-slices, over $\operatorname{Pic}$ candidates and over the superlattice $N_B$, are enumerated by a Fincke–Pohst traversal carried out entirely in rational arithmetic: at each level the exact rational centre and radius bound an integer interval that contains every admissible coordinate, and each coordinate is accepted by an exact inequality. Completeness of the candidate sets $\mathcal C(C_0)$ is therefore a proved property of the enumeration, not a consequence of rounding margins. (An earlier version used a floating-point traversal; it is no longer used for any result.) The independent reproduction of the 7,509 published verdicts (§6.3) and the agreement with the Oxford catalogue (§6.2) are strong consistency checks, but they are not proofs of correctness of the code.

---

## Appendix A. Entry lists (CICY numbers of the standard list)

**A.1. No nontrivial finite free action on any smooth member of the working configuration (122 entries, unconditional):**
64, 65, 66, 67, 68, 72, 73, 80, 127, 131, 139, 207, 221, 234, 236, 239, 255, 289, 305, 308, 314, 330, 334, 336, 365, 377, 378, 439, 531, 573, 579, 713, 725, 777, 813, 843, 849, 852, 854, 876, 887, 896, 1009, 1025, 1029, 1046, 1054, 1118, 1189, 1263, 1284, 1443, 1449, 1450, 1451, 1461, 1464, 1470, 1634, 1636, 1739, 1815, 1843, 1944, 1946, 2283, 2292, 2314, 2325, 2409, 2528, 2532, 2552, 2569, 2571, 2676, 2773, 2861, 2862, 2876, 3150, 3152, 3217, 3301, 3360, 3408, 3410, 3509, 3574, 3899, 3970, 3973, 4206, 4279, 4330, 4338, 4344, 4566, 4626, 4854, 4939, 5180, 5252, 5438, 5456, 5730, 5925, 6088, 6138, 6212, 6237, 6483, 6525, 6559, 6936, 7011, 7019, 7121, 7201, 7243, 7337, 7622.

The same holds for entry 7234, conditional on integral E1.

**A.2. Reduction to free linear actions on the contracted configuration, with possible prime divisors of $|G|$ (39 entries, unconditional):**

* $\{2\}$: 5, 379, 401, 402, 1262, 1270, 1701, 2535, 2536, 2570, 2572, 2639, 2654, 2655, 3381, 3496, 4078, 4086, 4185, 4224, 4738, 5141, 5248, 5259, 5310, 5406, 5826, 6178, 6187, 6201, 6281, 6780, 6785, 7709.
* $\{3\}$: 6502, 7810.
* $\{2,3\}$: 6, 7246, 7300.

**A.3. Conditional on integral E1, prime 2 only (11 entries):**
4071, 4108, 5277, 5311, 5423, 6173, 6202, 6229, 6231, 6830, 7731.

**A.4. Still open (138 entries, moving rows with overlapping supports):**
1, 2, 3, 4, 7, 8, 9, 10, 11, 12, 13, 15, 22, 53, 54, 61, 63, 82, 87, 90, 93, 94, 103, 104, 107, 111, 122, 126, 222, 226, 258, 261, 265, 267, 286, 313, 320, 329, 335, 338, 340, 343, 346, 357, 368, 373, 376, 380, 390, 395, 397, 399, 400, 440, 441, 466, 467, 480, 576, 584, 726, 729, 768, 811, 832, 841, 851, 1144, 1177, 1280, 1285, 1286, 1295, 1298, 1300, 1333, 1381, 1424, 1427, 1441, 1442, 1445, 2339, 2357, 2360, 2361, 2374, 2383, 2391, 2403, 2432, 2522, 2530, 2533, 2534, 2543, 2558, 2568, 2596, 2629, 2640, 2641, 2645, 2660, 2661, 2834, 2837, 2839, 3140, 3201, 3504, 3511, 3918, 3928, 3939, 3966, 4168, 4174, 4197, 4199, 4216, 4225, 4227, 4232, 5121, 5257, 5306, 5376, 5421, 5424, 5440, 5449, 5636, 6829, 6872, 6897, 6925, 7206.

**A.5. Entries of Theorem 4(c): every admissible free element of prime order moves the favourable frame (23 of the 39 entries of A.2):**
5, 401, 402, 2535, 2536, 2639, 2654, 2655, 4078, 4185, 4224, 5141, 5248, 5259, 5406, 6178, 6187, 6201, 6281, 6780, 6785, 7709, 7810.

---

## References

[1] J. Wang, *Towards a full classification of free quotients of CICY threefolds*, arXiv:2612.33127 [hep-th] (2026).

[2] V. Braun, *On free quotients of complete intersection Calabi–Yau manifolds*, JHEP 04 (2011) 005, arXiv:1003.3235.

[3] P. Candelas, A. M. Dale, C. A. Lütken and R. Schimmrigk, *Complete intersection Calabi–Yau manifolds*, Nucl. Phys. B 298 (1988) 493.

[4] A. Constantin, J. Gray and A. Lukas, *Hodge numbers for all CICY quotients*, JHEP 01 (2017) 001, arXiv:1607.01830.

[5] J. Gray and J. Wang, *Free quotients of favorable Calabi–Yau manifolds*, JHEP 07 (2022) 116, arXiv:2112.12683.

[6] L. B. Anderson, X. Gao, J. Gray and S.-J. Lee, *Fibrations in CICY threefolds*, JHEP 10 (2017) 077, arXiv:1708.07907.

[7] J. Wang, data and code release accompanying [1]: github.com/jtwangbimsa-dragon/CICY_ambient_free_quotient_completeness (commit 3908e27).

[8] P. Candelas, A. Constantin and C. Mishra, *Calabi–Yau threefolds with small Hodge numbers*, Fortsch. Phys. 66 (2018) 1800029, arXiv:1602.06303; A. Lukas and C. Mishra, *Discrete symmetries of complete intersection Calabi–Yau manifolds*, Commun. Math. Phys. 379 (2020) 847, arXiv:1708.08943.

[9] M. F. Atiyah and R. Bott, *A Lefschetz fixed point formula for elliptic complexes II. Applications*, Ann. of Math. 88 (1968) 451–491.

[10] M. F. Atiyah, *On the Krull–Schmidt theorem with application to sheaves*, Bull. Soc. Math. France 84 (1956) 307–317.

[11] R. Hartshorne, *Algebraic Geometry*, Graduate Texts in Mathematics 52, Springer, 1977.

[12] W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998.
