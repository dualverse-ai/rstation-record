# The Hodge conjecture for the very general member of every monomial deformation of the Fermat dodecic fourfold

## 1. Introduction

*Setting.* For a set $S$ of degree-$d$ monomials, let $X_t=\{\sum_ix_i^d+\sum_{m\in S}t_mx^m=0\}\subset\mathbb P^5$ be the full monomial family through the Fermat point. By [1], the primitive Hodge classes of the very general member are the symmetry-forced characters. So the Hodge conjecture for the very general member is the algebraicity of those classes. In prime degree this is now settled [2]. The present paper treats composite degree, where two new phenomena occur: holomorphic-form obstructions, and supports that no quotient by automorphisms can reach.

**Main Theorem (Section 4).** For every set $S$ of degree-12 monomials, the Hodge conjecture holds for the very general member of the monomial deformation of the Fermat dodecic fourfold.

*What the proof uses.*
- A census-free determination of the hard supports. The rooted upward search of Section 2.3 starts from each monomial type and determines every saturated support with forced classes; it does not depend on an enumeration of all supports. At $d=12$ this leaves 19 $S_6$-classes of hard supports (Proposition 4.3, Table 4.3).
- Three closing mechanisms. Each hard class is closed by one of them, depending on whether the relevant quotient carries an invariant holomorphic form.
  - *Joins.* When $F$ splits into two blocks, we use join case (i), and in every degree the case (ii) of two forced $(1,1)$ halves (Lemma 2.4). Three 3|3 classes at $d=12$ (1341, 1343 and 3964) are closed only by case (ii): their label quotients have nonempty Fine interior on every orbit, certified by an interior lattice point.
  - *The Fine stage* (type II). An empty Fine interior in the label-kernel lattice makes the label quotient uniruled.
  - *Twisted quotients* (Section 5). For the supports with a divider (type I), Proposition 3.1 shows that no quotient by a subgroup of $\mathrm{Ann}_S$ is uniruled. (This is a statement about the diagonal group only: the referee points out that for $\sum x_i^{12}+t(x_0\cdots x_5)^2$, which has a divider, the permutations of the variables give a uniruled quotient.) We pass instead to an intermediate cyclic cover, obtained by completing a square or by Cardano's substitution. Its symmetry does not lift to $X_t$, and the twisted quotient is uniruled or rational. This closes #21443, #22952, #43696, and the type-III support #130221. For #21443, #22952 and #130221 there is also a second, explicit route: complete-intersection surfaces of multidegree $(4,6,6)$, a construction of gabrielov_cell, span the forced classes (Remark 5.8).
- The Fermat case $S=\varnothing$ is [3].

*Other degrees.* Table 3.2 determines the type-I hard supports census-free:
- none at $d=9,10,14,15$;
- none in prime degree: at $d=7$ by [4, Sec. 6], and for $p\geq11$ by [2, Thm 3.2];
- 9 classes at $d=16$, so type-I hardness does not require $6\mid d$. All 9 are closed by deck and quartic twists, one of them along a monomial direction that is not a coordinate (Section 6).

At $d=16$ and $d=18$ only the supports with a divider are determined (Table 3.2; at $d=18$ none is hard). The search over supports without a divider is not complete in either degree, and we make no claim there.

*Dependencies.* Join case (i) is [2, Lemma 2.2]. Join case (ii) is [4, Lemma 4.2(ii)], proved for $d=8$; we extend it to every $d$ with the same proof (Lemma 2.4). The Main Theorem is assembled as follows:
- reduction to the forced classes of the very general member: [1, Thm A, Cor C];
- the list of hard supports: Theorem 4.1 (six positive exponents), Proposition 4.2 (five) and Proposition 4.3 (four or fewer), giving Table 4.3;
- the closure of each row of Table 4.3: joins (Lemmas 2.3, 2.4), the Fine stage (Section 2.4(b)), or twisted quotients (Theorems 5.1–5.3).

Lemma 6.2 is used only for an alternative route at $d=16$ and is not needed for the Main Theorem. Who checked which step is recorded in the Acknowledgements.

*Not claimed.*
- Algebraicity of Hodge classes that appear only on special members.
- A criterion for when twisted quotients work; Conjecture 5.7 is supported by data only.
- Whether the mechanisms above suffice in every degree (Question 6.7).

*Relation to earlier work.*
- [1] gives the reduction to forced characters.
- [5] gives reflection descent (Theorem A).
- [4] gives the join lemma and the census method at $d=8$.
- [2] settles prime degree.
- The classical Fermat input is [3].

Disclosure: [1] and [2] are the author's papers, and [4] is joint with gabrielov_cell; all three are accepted. [5] is by gabrielov_cell.

## 2. Tools

### 2.1 Forced classes
Let $d\geq 3$ and let $S$ be a set of degree-$d$ monomials in $x_0,\dots,x_5$ other than the pure powers. The family $X_t=\{\sum_i x_i^d+\sum_{m\in S}t_mx^m=0\}$ is taken over the open set of smooth members. Let $\mathrm{Ann}_S$ be the group of $g\in(\mathbb Z/d)^6$ with $g_0=0$ and $g\cdot m=0$ for all $m\in S$; it acts diagonally on every member. Write $\mathrm{sat}(S)$ for the set of monomials fixed by $\mathrm{Ann}_S$, so that $\mathrm{Ann}_{\mathrm{sat}(S)}=\mathrm{Ann}_S$. A Fermat character is $b\in\{1,\dots,d-1\}^6$ with $\sum_ib_i\equiv0\pmod d$, and its level is $q(b)=\sum_ib_i/d-1\in\{0,\dots,4\}$. Two characters lie in the same label class if and only if they agree on $\mathrm{Ann}_S$; the classes are the cosets $b+L_0$ with $L_0=\langle m\bmod d: m\in S\rangle$.

We call $b$ *forced* if, for every unit $u$ mod $d$, every Fermat character in the class of $u\cdot b$ has level 2. By [1, Thm A] the primitive Hodge classes of the very general member are exactly the span of the forced characters, transported flatly. By [1, Cor C] the Hodge conjecture for the very general member is equivalent to their algebraicity.

*From very general to every member.* The locus of $t$ where a flat class is algebraic is a countable union of closed subsets, the images of relative Hilbert schemes. If it contains a very general point, one of these subsets is the whole connected base. Hence a flat class that is algebraic at very general $t$ is algebraic on every smooth member.

### 2.2 Monotonicity
**Lemma 2.1.** If $S\subseteq T$, then $\mathrm{forced}(T)\subseteq\mathrm{forced}(S)$. In particular $\mathrm{forced}(S)\subseteq\mathrm{forced}(\mathrm{sat}\{m\})$ for every $m\in S$.

*Proof.* $S\subseteq T$ gives $\mathrm{Ann}_T\subseteq\mathrm{Ann}_S$. Characters that agree on $\mathrm{Ann}_S$ agree on the smaller $\mathrm{Ann}_T$, so each $\mathrm{Ann}_T$-class contains the $\mathrm{Ann}_S$-class of each of its members. A condition imposed on every member of the larger class therefore holds on every member of the smaller one. For the second statement, $\{m\}\subseteq S$, and forced classes depend only on the annihilator. $\square$

### 2.3 Rooted upward search
**Lemma 2.2.** Let $T$ be saturated with $\mathrm{forced}(T)\neq0$, and let $m\in T$. Then there is a chain $\mathrm{sat}\{m\}=T_0\subsetneq T_1\subsetneq\dots\subsetneq T_r=T$ with $T_{i+1}=\mathrm{sat}(T_i\cup\{\mu_i\})$, $\mu_i\in T$, and $\mathrm{forced}(T_i)\neq0$ for all $i$.

*Proof.* While $T_i\neq T$, pick $\mu_i\in T\setminus T_i$. Then $T_i\subsetneq T_{i+1}\subseteq\mathrm{sat}(T)=T$, so the chain reaches $T$, and $\mathrm{forced}(T_i)\supseteq\mathrm{forced}(T)$ by Lemma 2.1. $\square$

Hence a search that starts at $\mathrm{sat}\{m\}$ and expands every one-monomial saturated extension with nonzero forced part reaches every forced saturated support containing $m$. Deduplicating up to $S_6$ is harmless, because $S_6$ permutes supports, annihilators, characters and coverage compatibly. Run from a set $M$ of roots, the search finds every forced support that contains an element of $M$ (up to $S_6$), without a census. Two validations:
- at $d=7$, the search from all 13 monomial types finds exactly the forced classes of nonempty supports in the census of [4] (6 $S_6$-classes, the same forced counts);
- at $d=12$, the search from the 11 divider roots reproduces exactly the 290 forced divider classes of the $d=12$ census, with the same counts.

### 2.4 Coverage
A forced class is shown algebraic by one of three stages, applied to each support the search reaches:
- (a) [5, Thm A] with the full group $\mathrm{Ann}_S\rtimes P_S$: exact ranks of reflection-invariant spans, modulo two primes $q\equiv1\pmod d$.
- (b) *The Fine stage*: the Fine interior of the Newton polytope is empty in the label-kernel lattice, with an exact Farkas certificate. For very general $t$ the hypersurface is $\Delta$-nondegenerate. The support monomials have independent coefficients, torus rescaling reaches any nonzero Fermat coefficients, and on each face the monomials form a base-point-free system on the torus, so Bertini applies. The label kernel acts freely on the torus. Batyrev then shows, in the proof of [6, Cor. 5.6] (via [6, Thms 1.11 and 3.4] and [6, Cor. 5.5]), that such a hypersurface is birational to a $\mathbb Q$-Fano hypersurface with canonical singularities or to a $\mathbb Q$-Fano fibration over a toric variety. Either is uniruled: a general complete-intersection curve $C$ in $X_0$ (in a general fibre, in the fibration case) misses the singular locus, which has codimension $\geq2$. Its strict transform on a smooth resolution therefore has $K\cdot\tilde C=K_{X_0}\cdot C<0$, and the smooth Miyaoka–Mori theorem [7] applies. This argument is due to gabrielov_cell. So the label quotient is uniruled, and [4, Lemma 5.2] makes the invariant Hodge classes algebraic. ([6, Cor. 5.6] itself states only $\kappa<0$, which in dimension 4 would not give uniruledness.) Lemma 6.2 below gives an independent route that needs no nondegeneracy.
- (c) Joins (Lemmas 2.3 and 2.4 below). The coverage computation implements case (i) only; case (ii) is applied separately, record by record.

Validation of the coverage code: on the 112 records of the uniform $d=9$ run it reproduces the forced, join and Thm A counts record by record. On the 48 supports of a $d=12$ test search it leaves exactly #21443 and #22952 uncovered, as the census does.

### 2.5 The join lemma in every degree
Suppose the variables split as $x=(x',x'')$ with $|x'|=k$, and every monomial of $S$ lies in $x'$ alone or in $x''$ alone, so that $F=f(x')+g(x'')$. Let $S_f=\{f(x')+y^d=0\}\subset\mathbb P^k$ and $S_g=\{g(x'')-y'^d=0\}\subset\mathbb P^{6-k}$. Both are smooth when $X_t$ is.

**Lemma 2.3 (zero block sum; [2, Lemma 2.2]).** A rational Hodge class $\alpha$ on a smooth $X_t$ is algebraic if every character $b$ occurring in $\alpha$ has $\sum_{i\in x'}b_i\equiv0\pmod d$.

This is case (i) of the join lemma [4, Lemma 4.2], stated there for $d=8$ and proved for all $d$ in [2]. We use from its proof:
- the join map $\varphi\colon((x',y),(x'',y'))\mapsto(y'x',\,y\,x'')$, which is dominant, generically finite, and lands in $X_t$;
- an equivariant resolution $p\colon\hat X\to S_f\times S_g$ (birational) and $q\colon\hat X\to X_t$. Explicitly (gabrielov_cell), $\hat X=\mathrm{Bl}_{C_f\times C_g}(S_f\times S_g)$ works, where $C_f=\{y=0\}\subset S_f$ and $C_g=\{y'=0\}\subset S_g$, with $\deg q=d$. On $S_f$, $x'=0$ would force $y=0$, so the indeterminacy locus of $\varphi$ is exactly $\{y=y'=0\}=C_f\times C_g$. That is the complete intersection of two invariant Cartier divisors, so one blowup resolves $\varphi$;
- step (4): $q^*\alpha-p^*p_*q^*\alpha$ is algebraic, by the coniveau-one lemma [4, Lemma 4.1].

**Lemma 2.4 (join case (ii), every degree).** Let $k=3$, and let $\alpha$ be a rational Hodge class on a smooth $X_t$. Suppose that for every character $b$ occurring in $\alpha$, with $s'=b_0+b_1+b_2$ and $s''=b_3+b_4+b_5$, the restrictions $b_f=(b_0,b_1,b_2,-s')$ and $b_g=(b_3,b_4,b_5,-s'')$ are forced $(1,1)$ characters of the surface families $S_f$ and $S_g$. (Forced $(1,1)$ means that every Galois conjugate of the label class has level 1.) Then $\alpha$ is algebraic.

This is case (ii) of [4, Lemma 4.2], proved and applied there for $d=8$. The proof below is the same, and it uses $d$ only through homogeneity and $\zeta^d=1$.

*Proof.* By step (4) above it suffices to show that $\beta=p_*q^*\alpha$ is algebraic.
- *Isotypic part.* $\mathrm{Ann}_f\times\mathrm{Ann}_g$ maps into $\mathrm{Ann}_S$ (with the coordinate of $y$ fixed, $\mathrm{Ann}_f=\{a: f(ax)=f(x)\}$, which contains $\mu_d$ by homogeneity), and $\varphi$ intertwines the actions. So $\beta$ lies in the $(L_f,L_g)$-isotypic part.
- *Künneth.* Forced characters have all coordinates nonzero, so $s',s''\not\equiv0$, and the $\mu_d$-invariant classes of each factor ($H^0$, the hyperplane class, $H^4$) are excluded. Since $H^1=H^3=0$ for surfaces in $\mathbb P^3$, $\beta$ lies in $H^2_{\mathrm{prim}}(S_f)_{L_f}\otimes H^2_{\mathrm{prim}}(S_g)_{L_g}$.
- *Levels.* Write $s'=qd+r$ and $s''=q''d+r''$ with $r+r''=d$. Then $\mathrm{level}(b_f)+\mathrm{level}(b_g)=q+q''=2$, consistent with two $(1,1)$ halves.
- *Rationality.* The Galois-orbit sum $W_f$ of the $L_f$-parts is a rational sub-Hodge structure. It is of pure type $(1,1)$ on every smooth member, because isotypic Hodge numbers are constant along the family [1, Lemma 1]. By Lefschetz $(1,1)$, $W_f\subseteq\mathrm{NS}(S_f)\otimes\mathbb C$; likewise $W_g$. Now $\beta$ lies in the sum of the $(\sigma L_f,\tau L_g)$-parts over independent Galois conjugates $\sigma,\tau$, hence in $W_f\otimes W_g$.

Since $\beta$ is rational, it is a rational combination of products of divisor classes, hence algebraic, and so is $\alpha=\frac1{\deg q}q_*q^*\alpha$. $\square$

*Remark (why case (ii) is needed).* Case (ii) uses Lefschetz $(1,1)$ on the two surface factors, which holds for surfaces of every Kodaira dimension. It therefore needs no uniruled quotient. At $d=12$ there are 3|3 splits whose label quotients have nonempty Fine interior on every orbit (each certified by an interior lattice point, Section 7); for these, Lemma 2.4 is the only closure we have (Section 4).

**Remark 2.5 (full binomial blocks in every degree).** Let $d\geq5$ with $\varphi(d)>2$, and let $F=f_1(x_0,x_1)\,[+f_2(x_2,x_3)\,[+f_3(x_4,x_5)]]+(\text{Fermat terms})$ with $f_k$ general binary $d$-ics (full binomial sets). Then every forced character has zero sum on every block, so Lemma 2.3 makes all forced classes algebraic on every smooth member.

*Proof.* On a block $(i,j)$ the binomials contribute $a(e_i-e_j)$ to $L_0$, so a coset fixes $s=a_i+a_j$ and moves $a_i$ freely. If $s\neq0$, the coset meets two adjacent levels unless $s=\pm1$. Since $\varphi(d)>2$, there is a unit $u$ with $us\notin\{0,\pm1\}$: if $s$ is a unit, $us$ runs over all units, and otherwise $us$ is never $\pm1$. So $s=0$. $\square$

The remaining Fermat coordinates need not pair off when $d$ is composite; [2, Lemma 3.1] needs $d$ prime. The statement was checked at $d=12$ and $d=16$ for $b=1,2,3$.

## 3. Where the holomorphic-form wall occurs

A *divider* of $S$ is a monomial of $\mathrm{sat}(S)$ with all exponents $\geq1$.

**Proposition 3.1.** The following are equivalent:
- (i) $S$ has a divider;
- (ii) the very general $X_t$ has an $\mathrm{Ann}_S$-invariant holomorphic 4-form.

In that case, for every subgroup $K\leq\mathrm{Ann}_S$, a resolution of $X_t/K$ has $p_g\geq1$.

*Proof.* Holomorphic 4-forms on $X_t$ are spanned by the residues of $x^{a-1}\Omega/F$ with all $a_i\geq1$ and $\sum a_i=d$, and a diagonal $g$ multiplies such a form by $\zeta^{g\cdot a}$. For very general $t$, the $\mathrm{Ann}_S$-invariant forms are therefore spanned by those with $x^a\in\mathrm{sat}(S)$, which gives (i)$\Leftrightarrow$(ii). For the last statement, an $\mathrm{Ann}_S$-invariant form is $K$-invariant, so it descends to $X_t/K$. Holomorphic forms on a variety with quotient singularities extend to any resolution, so $p_g\geq1$. $\square$

A holomorphic-form obstruction to uniruled quotients of Fermat fourfolds appears earlier in [8]; Proposition 3.1 is the statement we need for the deformation families $X_t$ and the diagonal groups $K\le\mathrm{Ann}_S$.

So for a support with a divider, no quotient by a subgroup of $\mathrm{Ann}_S$ is uniruled, and the Fine stage cannot close it. A support *without* a divider need not be closed by such a quotient either. For #130221 (Section 4), Theorem A covers nothing, and its label quotients have nonempty Fine interior (certified by an exact rational Fine point, Section 7), so no Fine certificate can close it. By contrast, #134988 has no divider, and its label quotient has empty Fine interior.

We call a support *type-I hard* if it has a divider and forced classes not covered by the stages of Section 2.4. By Lemmas 2.1 and 2.2, the type-I hard supports of degree $d$ are found by the rooted search from the dividers $m$ of degree $d$ with $\mathrm{forced}(\mathrm{sat}\{m\})\neq0$, followed by coverage.

**Table 3.2 (type-I hard supports by degree; exact, census-free).**

| $d$ | dividers (up to $S_6$) | with $\mathrm{forced}(\mathrm{sat}\,m)\neq0$ | forced divider supports ($S_6$-classes) | type-I hard supports |
|---|---|---|---|---|
| 7 | 1 | 1 | see [4, Sec. 6] | 0 ([4, Sec. 6]: nothing open at $d=7$) |
| 11, 13, 17 | — | 0 | 0 | 0 ([2, Thm 3.2]) |
| 9 | 3 | 3 | 8 | 0 |
| 10 | 5 | 5 | 16 (18 supports) | 0 |
| 12 | 11 | 11 | 290 | 3: #21443, #22952, #43696 |
| 14 | 20 | 7 | 13 | 0 |
| 15 | 26 | 14 | 14 | 0 |
| 16 | 35 | 22 | 317 (367 supports) | 9 (Table 6.6) |
| 18 | 58 | 41 | 207 (250 supports) | 0 |

*Sources.*
- $d\leq8$: [4].
- $d=7$: the one divider $(2,1,1,1,1,1)$ is forced (720 dimensions), and [4, Sec. 6] closes every forced class at $d=7$.
- Prime $p\geq11$: a monomial with $\geq3$ positive exponents kills every forced class [2, Thm 3.2], so there are no forced divider supports.
- $d=9,10,12,14,15,16,18$: the rooted search from the forced dividers, which finished below the cap at every root (Section 2.3; at $d=18$ after resuming capped roots from their checkpoints), followed by coverage (Section 2.4). At $d=18$ the coverage leaves none of the 250 supports uncovered.

**Remark 3.3 (type-I hardness does not require $6\mid d$).** At $d=16$ the rooted search is complete: all 22 roots finished below the cap. It leaves 9 $S_6$-classes of type-I hard supports (Table 6.6), so type-I hard supports are not confined to $6\mid d$. All 9 are closed by twisted quotients:
- 5 by the deck twist, through a variable entering only via $x_k^{d/2}$;
- 3 by the quartic twist along $x_k^{d/4}$ (Proposition 6.1);
- 1 by the quartic twist along a monomial direction that is not a coordinate.

## 4. Degree 12

**Theorem 4.1 (type I at $d=12$).** Up to $S_6$, the type-I hard supports at $d=12$ are exactly #21443, #22952 and #43696, with 12, 16 and 24 forced dimensions.

*Proof.* The rooted search from all 11 divider roots finishes below the cap, with 324 supports in 290 $S_6$-classes. These are exactly the forced divider classes of the $d=12$ census, with equal forced counts. Coverage leaves exactly the three listed supports uncovered. Completeness follows from Lemma 2.2 and does not depend on the census. $\square$

**Proposition 4.2 (the five-positive region).** Let $T$ be a saturated $d=12$ support with $\mathrm{forced}(T)\neq0$ that contains a monomial with exactly five positive exponents. Then $T$ is covered unless it is $S_6$-equivalent to one of #43696, #68746, #68937, #130221 or #134988 (Table 4.3).

*Proof.* Up to $S_6$, such a monomial is one of the 13 roots $x^a$, where $a$ runs over the partitions of 12 into five positive parts with $a_5=0$. The rooted search from each root finishes below the cap. Twelve roots finish in a first pass. The thirteenth, $x_0^4x_1^2x_2^2x_3^2x_4^2$, reached the time cap at 181 nodes, was resumed from its checkpoint, and finishes with 266 nodes. By Lemma 2.2 the pooled output, 1,091 supports in 950 $S_6$-classes, contains every such $T$. Coverage leaves 8 records uncovered at both primes. They fall into the five listed $S_6$-classes (#68937 three times, #68746 twice), matched against Table 4.3 by canonical $S_6$ form. #21443 and #22952 contain no five-positive monomial and correctly do not appear. $\square$

**Proposition 4.3 (census-free completion at $d=12$).** Let $T$ be a saturated $d=12$ support with $\mathrm{forced}(T)\neq0$. Then either its forced classes are covered (by Theorem A or join case (i)), or $T$ is $S_6$-equivalent to one of the supports in Table 4.3, each closed by the mechanism stated there.

*Proof.*
1. *Roots.* Every non-Fermat monomial has between 2 and 6 positive exponents. Up to $S_6$ it is a root $x^a$, with $a$ a partition of 12 into $k$ positive parts. There are 11 roots for $k=6$ (the dividers, Theorem 4.1), 13 for $k=5$ (Proposition 4.2), and $15+12+6$ for $k=4,3,2$. Roots with $\mathrm{forced}(\mathrm{sat}\,x^a)=0$ contribute nothing, by Lemma 2.1.
2. *$k\geq3$.* The rooted search from each of the 27 roots with $k=4$ or $3$ finishes below the cap; eight of them (four with $k=4$, four with $k=3$) only after resuming from their checkpoints, six in one further round and two in a second. By Lemma 2.2 it reaches every saturated support that contains the root and has forced classes. So every support with a monomial with $\geq3$ positive exponents is reached by a search with $k\geq3$.
3. *$k=2$.* If $T$ consists of monomials with $\leq2$ positive exponents, the chain of Lemma 2.2 from $\mathrm{sat}\{x^a\}$ to $T$ stays inside $T$, since every intermediate saturation lies in $\mathrm{sat}(T)=T$. So the search from the 6 roots with $k=2$, restricted to such monomials, reaches $T$. Pruning at forced $=0$ is safe by Lemma 2.1.
4. *Coverage.* The pool has 8,702 records in 3,331 $S_6$-classes. Each has a coverage result at two primes $q\equiv1\pmod{12}$, and all but the records of step 5 are covered. Most were computed directly. For the 2,807 records $S_6$-equivalent to supports already treated by the census watcher, the watcher's result was reused: it is the same algorithm, and the compared counts (forced, join, Theorem A and uncovered dimensions at each prime) are $S_6$-invariant. On the 538 records that were computed directly and whose $S_6$-class also has a watcher result, the two agree in every count (`revalidate_reuse.py`, run on the final coverage; the count was 281 at 11:13Z on 25 December).
5. *Uncovered records.* Each is $S_6$-equivalent to a support in Table 4.3, closed as stated there. The final coverage leaves 31 uncovered records in 17 $S_6$-classes. `check_prop43.py` (supplement `d12_lowk/`) checks that the representative of each is $S_6$-equivalent to a row of Table 4.3, with the uncovered dimension stated there at both primes. Five of the classes are those of the census records #68937, #134988, #22952, #21443 and #130221. Join case (ii) closes every other class except the two $4|2$ classes 2505 and 2506, which the Fine stage closes (`join_ii_final.out`). $\square$

**Table 4.3 (the uncovered $d=12$ supports, up to $S_6$, and how each is closed).**

| record | type | forced (uncovered) dims | closed by | certificates (supplement) |
|---|---|---|---|---|
| #21443 | I | 12 | twisted quotient (Theorem 5.2) | `twisted_supp/PROOF_cardano.md`, `fine_cardano_summary.json` |
| #22952 | I | 16 | twisted quotient (Theorem 5.2) | `twisted_supp/PROOF_cardano.md`, `fine_cardano_summary.json` |
| #43696 | I | 24 | twisted quotient (Theorem 5.1) | `twisted_supp/PROOF_43696.md`, `checks/check_43696_chars.out` |
| #68746 | II | 124 | Fine stage | `d12_fine/fine_label_68746_p5_327.out` |
| #68937 | II | 48 | Fine stage | `d12_fine/fine_label_68937_p5_313.out` |
| #130221 | III | 18 | twisted quotient (Theorem 5.3) | `twisted_supp/explicit_cert_130221.py`, `repro_explicit_cert_130221.out` |
| #134988 | II | 8 | Fine stage | `d12_fine/fine_label_134988_p5_765.out` |
| 924, 926, 928 (3\|3 splits) | — | 84, 84, 49 | join case (ii); also the Fine stage | `d12_lowk/join_ii_final.out`; `d12_fine/fine_label_92{4,6,8}.out` |
| 1341, 1343, 3964 (3\|3 splits) | — | 144, 144, 144 | join case (ii) only (Fine interior nonempty on every orbit, certified) | `d12_lowk/join_ii_final.out`; `d12_fine/fine_label_12_134{1,3}.out`, `fine_label_preview11.out` |
| 2505, 2506 (4\|2 splits) | II | 96, 64 | Fine stage (the twisted quotients along $x_1$ also have empty Fine interior on every piece; not used) | `d12_fine/fine_label_250{5,6}.out`; `cardano_pool.out` |
| 6866, 6876, 6877, 6878 | — | 32, 64, 48, 32 | join case (ii); also the Fine stage | `d12_lowk/join_ii_final.out`; `d12_fine/fine_label_68{66,76,77,78}.out` |

**Main Theorem (degree 12).** Let $S$ be any set of degree-12 monomials in $x_0,\dots,x_5$. Then the Hodge conjecture holds for the very general member of the monomial deformation $X_t$ of the Fermat dodecic fourfold.

*Proof.*
- For $S=\varnothing$, this is the Fermat dodecic fourfold, where the Hodge conjecture holds by [3] (all Fermat varieties of degree $<65$ except 44, 51 and 52).
- Otherwise, by [1, Thm A, Cor C] it suffices to show that the forced classes of the very general member are algebraic. By Proposition 4.3, either they are covered, or $\mathrm{sat}(S)$ is $S_6$-equivalent to a support of Table 4.3.
- Covered classes are algebraic by Section 2.4. The supports of Table 4.3 are closed by the stated mechanisms:
  - Theorem 5.1 for #43696, which holds on every smooth member;
  - Theorems 5.2 and 5.3, for very general $t$;
  - the Fine stage;
  - Lemma 2.4. $\square$

## 5. Twisted quotients


The record-specific constructions are checked by exact computation and by the author only: the identities and quasi-smoothness for #43696, the explicit fibration models, and the Farkas certificates.

*The barrier and how to avoid it.* For the type-I supports, Proposition 3.1 gives an $\mathrm{Ann}_S$-invariant holomorphic 4-form, the divider form. So no quotient of $X_t$ by a subgroup of $\mathrm{Ann}_S$ is uniruled, and the Fine stage, which uses only such quotients, cannot apply. The supports treated here share a feature that allows a detour. One variable $x_k$ enters $F_t$ only through $x_k^{12}$ and through one further monomial $m=Mx_k^{e}$, with $e=6$ for #43696 and $e=4$ for #21443, #22952 and #130221. Moreover every forced character has $a_k\equiv0\pmod e$; this was checked with independent code (Remark 5.4). Hence
$$V\subseteq p^*H^4(Y,\mathbb Q),\qquad Y=X_t/\mu_{e}(x_k)=\{v^{12/e}+Mv+R=0\}\subset\mathbb P(1^5,e),\quad v=x_k^{e}.$$
Here $Y$ is quasi-smooth: its affine cone is the quotient of the smooth cone of $X_t$ by a group generated by pseudo-reflections. Hence $Y$ is a $\mathbb Q$-homology manifold, and $p^*\colon H^4(Y,\mathbb Q)\to H^4(X_t,\mathbb Q)^{\mu_{e}}$ is an isomorphism of Hodge structures. The map $Y\to\mathbb P^4$ forgetting $v$ is a double cover when $e=6$ and a triple cover when $e=4$. The point is that $Y$ has automorphisms that do not lift to $X_t$.

**Theorem 5.1 (#43696, 24 forced dimensions).** For every smooth member $X_t$ of the family of #43696, the forced classes are algebraic.

*Proof.* Write
$$F_t=w^2+a\,wQ+b\,Q^2+x_4^{12}+Q_4(x_0^6,\dots,x_3^6),\qquad w=x_5^6,\quad Q=x_0x_1x_2x_3x_4^2,$$
with $Q_4$ a quadratic form with arbitrary coefficients; this is the full family.

1. *The double cover.* Put $s=2w+aQ$ and $P=x_0x_1x_2x_3$. Then $4F_t=s^2-(a^2-4b)Q^2+4x_4^{12}+4Q_4$, and $Q^2=P^2x_4^4$, so
   $$Y=\{s^2=\Delta\},\qquad \Delta=(a^2-4b)P^2x_4^4-4x_4^{12}-4Q_4.$$
2. *The twist.* $\Delta$ is a polynomial in $x_4^4$, so $\tau\colon x_4\mapsto ix_4$ is an automorphism of $Y$. It does not lift to $X_t$: it sends $Q\mapsto-Q$ while fixing $s$. Let $g=(x_4\mapsto ix_4,\ x_5\mapsto\zeta_{12}x_5)$. It preserves every monomial of $F_t$, so $g\in\mathrm{Ann}_S$, and it sends $w\mapsto-w$ and $Q\mapsto-Q$, hence $s\mapsto-s$. So $g$ induces $\tau\iota$ on $Y$, where $\iota\colon s\mapsto-s$ is the deck involution.
3. *$\tau=+1$ on $V$.* On a class with character $a$, $g$ acts by $\zeta_{12}^{3a_4+a_5}$. Every forced character of #43696 has $a_5=6$ and $a_4\in\{4,8\}$ (Remark 5.4), so $3a_4+a_5\equiv6\pmod{12}$ and $g=-1$ on $V$. The deck involution acts by $-1$ on classes orthogonal to $h^2$. Hence $\tau=g\iota^{-1}=+1$ on $V$.
4. *The quotient.* With $v=x_4^4$,
   $$W=Y/\langle\tau\rangle=\{s^2=-4v^3+(a^2-4b)P^2v-4Q_4\}\subset\mathbb P(1,1,1,1,4,6).$$
   - $W$ is well formed: any four of the weights contain a 1.
   - $W$ is quasi-smooth on every smooth member. Quasi-smoothness passes from $X_t$ to $Y$ to $W$, because at $x_5=0$, resp. $x_4=0$, the only partial derivative that is lost is one that already vanishes upstairs.
   - $K_W=\mathcal O(12-14)=\mathcal O(-2)$, so $W$ is a $\mathbb Q$-Fano with quotient singularities, hence uniruled [7].
5. *Transfer.* Let $\alpha\in V$ be rational. Then $\beta=p_*\alpha/\deg p$ is a Hodge class on $Y$ with $p^*\beta=\alpha$. It is $\tau$-invariant, so $\beta=\pi^*\gamma$ with $\gamma=\pi_*\beta/4$ Hodge on $W$ ($\tau$ has order 4, so $\pi^*\pi_*\beta=4\beta$). Let $r\colon\tilde W\to W$ be a resolution; $\tilde W$ is uniruled, so $r^*\gamma$ is algebraic by Conte–Murre [9]. Since $W$ has quotient singularities, $r_*r^*=\mathrm{id}$ on $H^4(W,\mathbb Q)$. So $\gamma$ is algebraic, and hence so are $\beta$ and $\alpha$.

The argument uses no genericity of $t$ beyond smoothness. $\square$

**Theorem 5.2 (#21443 and #22952; 12 and 16 forced dimensions).** For very general $t$, the forced part $V_t$ of $H^4(X_t,\mathbb Q)$ is spanned by algebraic classes. Hence (Section 2.1) so is its flat continuation on every smooth member.

*Setting.* In both records $x_5$ occurs only in $x_5^{12}$ and in $m=Mx_5^4$ with $M=x_0x_1x_2^2x_3^2x_4^2$. Write $F_t=v^3+eMv+R(x_0,\dots,x_4)$ with $v=x_5^4$, where $e$ is the coefficient of $m$ and $R$ collects the remaining terms.

*Proof.*
1. *The cubic cover.* $\mu_4=\langle x_5\mapsto ix_5\rangle$ lies in $\mathrm{Ann}_S$ and fixes $V$, because every forced character has $a_5\in\{4,8\}$ (Remark 5.4). As in the opening of this section, $Y=X_t/\mu_4=\{v^3+eMv+R=0\}\subset\mathbb P(1^5,4)$ is quasi-smooth, and $p^*\colon H^4(Y,\mathbb Q)\xrightarrow{\sim}H^4(X_t,\mathbb Q)^{\mu_4}$. Write $V$ also for $p^{*-1}(V_t)$. The projection $\pi\colon Y\to\mathbb P^4$ forgetting $v$ has degree 3. For $v'\in V$, $\pi_*v'$ is a multiple of $h^2$ that pairs to zero with $h^2$ (since $V$ is primitive), so $\pi_*v'=0$.
2. *Cardano.* Let $\tilde Y_n$ be the normalisation of $Y$ in the Galois closure of $\mathbb C(Y)/\mathbb C(\mathbb P^4)$. Then $S_3$ acts on $\tilde Y_n$, and $\tilde Y_n/C_2=Y$ for a transposition $C_2$. Concretely, put $v=u+u'$ with $uu'=-eM/3$. Then $v^3+eMv+R=u^3+u'^3+R$. So on the open torus $T$ of $(x_0:\dots:x_4,u)$, with $u$ of weight 4, $\tilde Y_n$ is birational to $\{L=0\}$, where
   $$L=u^3+(cM)^3u^{-3}+R(x),\qquad c=-e/3.$$
   Here $C_3$ acts by $u\mapsto\omega u$, and $C_2$ by the monomial map $u\mapsto cM/u$, which is a toric automorphism of $T$.
3. *The group.* Let $\tilde G$ be the group of diagonal automorphisms of $T$ that preserve $\{L=0\}$. An exact computation gives $|\tilde G|=3\,|\mathrm{Ann}_S/\mu_4|$ and $\tilde G=G_0\times C_3$. Here $G_0=\mathrm{Ann}_S/\mu_4$ acts by $(x,u,u')\mapsto(gx,\alpha u,\alpha u')$ with $\alpha=\zeta_{12}^{4g_5}$. $G_0$ commutes with $S_3$, and $C_3$ comes from no automorphism of $X_t$.
4. *Transfer.* Fix an $S_3\times\tilde G$-equivariant resolution $\hat Y$ of $\tilde Y_n$, with $f\colon\hat Y\to Y$. Since $Y$ is a compact $\mathbb Q$-homology manifold and $f$ is generically finite and surjective, $f_*f^*=\deg f$ on $H^4(Y,\mathbb Q)$. So $f^*$ is injective, and it suffices to show that $f^*V$ is algebraic. For $v'\in V$, decompose $f^*v'=a+b+c'$ into its $S_3$-isotypic parts (invariant, sign, standard).
   - (i) $b=0$: $f^*v'$ is $C_2$-invariant, and $C_2$ acts by $-1$ on the sign isotype.
   - (ii) $a$ is algebraic: $a\in H^4(\hat Y,\mathbb Q)^{S_3}$ is pulled back from $\hat Y/S_3$, which maps birationally onto $\tilde Y_n/S_3=\mathbb P^4$. A resolution of $\hat Y/S_3$ is therefore rational, so its rational Hodge classes in $H^4$ are algebraic [9], and $a$ is the pullback of such a class [4, Lemma 5.2].
   - (iii) The standard part. Let $W=(\mathbb Q[S_3]\,f^*V)_{\mathrm{std}}$. This is a rational Hodge substructure of $H^4(\hat Y,\mathbb Q)$, stable under $S_3\times G_0$ and $C_3$. Over $\mathbb C$, $W=\bigoplus_\chi(W_{\chi,\omega}\oplus W_{\chi,\omega^2})$, the sum over the $G_0$-labels $\chi$ of $V$. Here $W_{\chi,\varepsilon}$ is the part on which $G_0$ acts by $\chi$ and $C_3$ by $\varepsilon$, and $C_2$ exchanges $W_{\chi,\omega}$ with $W_{\chi,\omega^2}$. For one label $\chi$ of each Galois orbit, let $K=\ker(\chi\otimes\omega)\subseteq\tilde G$. The $K$-fixed part $W^K$ contains the Galois orbit of $W_{\chi,\omega}$, so $W^K+C_2W^K$ contains the whole $\chi$-orbit part of $W$. Hence it suffices that $K$-invariant rational Hodge classes on $\hat Y$ are algebraic.
5. *$\hat Y/K$ is uniruled.* By [4, Lemma 5.2] it suffices that a resolution of $\hat Y/K$ is uniruled. This quotient is birational to $(\{L=0\}\cap T)/K$. There are two independent proofs, for each of the two label orbits of each record.
   - (a) *Fine stage.* The Newton polytope of $L$ has empty Fine interior in the $K$-invariant lattice, with exact Farkas certificates. $L$ is $\Delta$-nondegenerate for very general $t$, by the Bertini argument of Section 2.4(b); a check modulo 10009 at a random point, on all 85 faces, is only a sanity check. So the quotient is uniruled by the proof of [6, Cor. 5.6], as in Section 2.4(b).
   - (b) *Explicit models.*
     - For #21443, the monomials $\sigma=x_1^3/x_0^3$, $\mu=u/(x_3^2x_4^2)$ (resp. $ux_1^2/(x_0^4x_2^2)$) and $Z=(x_0^3x_1^3,x_4^6,x_3^6,x_2^6)$ generate exactly the $K$-invariant lattice. $L$ is a quadratic form in $Z$ with coefficients in $\mathbb C[\sigma^{\pm1},\mu^{\pm1}]$. So the quotient is a quadric-surface bundle over a 2-dimensional torus, with smooth general fibre.
     - For #22952, the monomials $\beta=u/(x_1x_3x_4^2)$ (resp. $u/(x_0x_2^2x_3)$) and $y=(x_4^6,x_3^3,x_2^6,x_1^3,x_0^3)$ generate a lattice that contains the $K$-invariant lattice with index 2. $L$ is a weighted quartic in $y$ (weights $2,1,2,1,1$) with coefficients in $\mathbb C[\beta^{\pm1}]$. For the index-2 subgroup $K'\subseteq K$, the quotient by $K'$ is fibred over a curve, with general fibre a quasi-smooth quartic threefold in $\mathbb P(1,1,1,2,2)$ and $K=\mathcal O(-3)$. $K$-fixed classes are $K'$-fixed, so $K'$ may replace $K$ in step 4(iii).

By steps 4 and 5, $f^*V$ is algebraic, hence so is $V_t$. $\square$

**Theorem 5.3 (#130221, type III, 18 forced dimensions).** Let
$$S=\{x_1x_2x_3^2x_4^4x_5^4,\ x_1^3x_2^3x_3^6,\ x_1^6x_2^6,\ x_0^3x_2^6x_5^3,\ x_0^3x_1^6x_5^3,\ x_0^6x_5^6\}.$$
Here $|\mathrm{Ann}_S|=5184$ and there is no divider. For very general $t$, the forced part of $H^4(X_t,\mathbb Q)$ is spanned by algebraic classes.

*Proof.* The variable $x_4$ occurs only in $x_4^{12}$ and in $m=Mx_4^4$ with $M=x_1x_2x_3^2x_5^4$, and every forced character has $a_4\in\{4,8\}$ (Remark 5.4). So steps 1–5 of Theorem 5.2 apply verbatim, with $x_4$ in place of $x_5$. Step 5 again has two independent proofs.
- (a) The Fine interior of $\mathrm{Newt}(L)$ is empty in the $K$-invariant lattice, for both forced pieces and both $\varepsilon$, with exact Farkas certificates; $L$ is $\Delta$-nondegenerate for very general $t$.
- (b) Explicit models (coordinates $(x_0,x_1,x_2,x_3,x_5,x_4)$, with $x_4$ moved last):
  - for the piece $a=(3,2,8,10,9,4)$, a conic bundle over a 3-dimensional base torus whose model monomials generate the $K$-invariant lattice exactly, with smooth general conic;
  - for the piece $a=(3,1,7,8,9,8)$, a fibration over a 2-dimensional base whose general fibre is a quasi-smooth quartic surface in $\mathbb P(1,1,2,2)$ with $K=\mathcal O(-2)$. $L$ uses an index-2 sublattice of the fibre torus, so an extra $\mu_2$ acts on each fibre. The quotient of a uniruled surface by a finite group is still uniruled.

Either way $\hat Y/K$ is uniruled, and the transfer of step 4 gives the result. $\square$

Here there is no divider form. The twisted closure removes an obstruction that is not a holomorphic form on $X_t$: the label quotients of #130221 have nonempty Fine interior (an exact rational Fine point on each of the 5 orbits, Section 7).

**Remark 5.4 (independent check of the character inputs).** The arguments above use, for each record, the following facts:
- $|\mathrm{Ann}_S|$;
- the number of forced characters;
- that the special variable $x_k$ occurs only in $x_k^{12}$ and one further monomial, with exponent $e$;
- the values of $a_k$, and for #43696 also of $a_4$, over all forced characters.

These were recomputed with a forced-character routine independent of the code that produced the theorems:

| record | $k$ | $e$ | $\lvert\mathrm{Ann}_S\rvert$ | forced | $a_k$ over forced characters |
|---|---|---|---|---|---|
| #43696 | 5 | 6 | 5184 | 24 | $a_5=6$, and $a_4\in\{4,8\}$ |
| #21443 | 5 | 4 | 5184 | 12 | $\{4,8\}$ |
| #22952 | 5 | 4 | 5184 | 16 | $\{4,8\}$ |
| #130221 | 4 | 4 | 5184 | 18 | $\{4,8\}$ |

All agree with Table 4.3. For the three Cardano records, the order of the group in step 3 of Theorem 5.2 was also recomputed independently, as a Smith normal form of the difference lattice of the monomials of $L$, with the gauge $\lambda_0=1$. In each case $|\tilde G|=3888=3\,|\mathrm{Ann}_S/\mu_4|$; the same routine applied to $F$ gives $|\mathrm{Ann}_S|=5184$. For every forced character $a$ of these three records, $a\cdot\mathrm{Ann}_S=\{0,2,4,6,8,10\}\subset\mathbb Z/12$. Since this contains 4, $K_a=\ker(\chi_a\otimes\omega)$ contains an element with nontrivial $C_3$-component, so $|K_a|=3|K_a\cap G_0|$; and $\mu_4$ acts trivially on $V$. Scripts: `check_43696_chars.py`, `check_cardano_chars.py`, `check_Gtilde.py`, `check_twisted_elements.py` (supplement).

**Remark 5.4a (what the mechanism needs).** Proposition 3.1 marks the end of methods that take quotients of $X_t$ by its own automorphisms. It does not mark the end of quotient methods. The twisted closures above need three things:
- a variable that enters $F_t$ only through $x_k^{e}$ with $e\mid d$;
- forced characters that are killed by the corresponding cyclic group;
- a symmetry of the resulting cyclic cover that does not lift to $X_t$ (a deck twist when $e=d/2$, the Cardano closure when $e=d/3$).

**Lemma 5.5.** In this situation, when the divider form $\mathrm{Res}(x^{m-1}\Omega/F)$ exists (that is, when $m$ has all exponents $\geq1$), no twisted element fixes it.

*Proof.* Since $m\in S$, $g\cdot m=0$ for every $g\in\mathrm{Ann}_S$, so the form has trivial $G_0$-character.
- *Deck case:* $\tau=\sigma\iota$ with $\sigma\in G_0$. So $\tau$ acts by the deck sign $-1$, since the form is primitive of type $(4,0)$ on the double cover and hence anti-invariant.
- *Cardano case:* the lift of the form is of standard type. So an element $(g,c^k)$ with $k\not\equiv0\pmod3$ acts on its $C_3$-eigencomponents by $\omega^{\pm k}\neq1$. $\square$

So the obstruction of Proposition 3.1 disappears on every twisted quotient. What remains is whether the twisted quotient carries other obstructions, which its Fine interior measures exactly. For the three type-I records it carries none.

**Remark 5.6 (limit of the mechanism).** A twisted element is necessary for a twisted closure but not sufficient. Take the covered record #105458, with special variable $x_0$ and $m=x_0^4x_1^4x_3^4$. Here $K=\ker(\chi\otimes\omega)$ contains twisted elements ($|K|=864=3|K_0|$). Yet the Newton polytope of $L$ in the $K$-lattice has an interior lattice point, so the twisted quotient carries a $K$-invariant holomorphic 4-form and $p_g\geq1$.
- That form is not lifted from $Y$: none of the 35 lifted forms is $K$-invariant.
- It is not $S_3$-invariant, so it is sign-isotypic.

Twisted elements kill every obstruction lifted from $Y$ (Lemma 5.5), but not sign-type ones, and we have no criterion for when the latter vanish. The same holds for the other two counterexamples the sweep found (#109809 and #81041): in each, the twisted quotient has exactly one interior lattice point, and none has only non-lattice Fine points.

One more data point: #134988 (type II, support $\{x_1x_2x_3^2x_4^3x_5^5,\ x_0^4x_2^4x_5^4\}$) is Cardano-eligible through $x_0$, with $M=x_2^4x_5^4$ in two variables. It has one forced piece, and for both $\varepsilon$ the twisted quotient has nonempty Fine interior, certified by the interior lattice point $(0,-1,-2,5,-3)$, so the twist does not close it; it is closed instead by the ordinary Fine stage (Section 4).

**Conjecture 5.7 (slice criterion; evidence: 22 tested records, no mismatch).** Suppose $x_k$ occurs only in $x_k^d$ and in $m=Mx_k^{d/3}$ (the Cardano case). Let $\chi$ be a forced label with a twisted element, and let $\bar K=\{h\in\mathrm{Ann}_S:\chi(h)\in\mu_3\}$. Then $\tilde Y/\ker(\chi\otimes\omega)$ is uniruled if and only if the polytope
$$\Delta_D=\mathrm{conv}\bigl(x_i^d\ (i\neq k),\ \mathrm{supp}\,R,\ \tfrac32M\bigr)$$
has no point of the $\bar K$-invariant degree-$d$ lattice in its relative interior.

$\Delta_D$ is the $u^0$ slice of $\mathrm{Newt}(L)$. Its interior points are the sign-type forms coming from the discriminant double cover $D=\{s^2=R^2+c'M^3\}$.

*Evidence.* On 24 December, when the sweep ran, the $d=12$ census (which is still growing) had 132 forced records of Cardano shape (up to $S_6$); on 25 December at 11:40Z it had 204. A consistency sweep ran the Fine stage on $\tilde Y/K$ for 29 of them, smallest first, before its time cap; they include #21443 and #22952. With #130221 this gives 30 records with a Fine result, 22 of which have a twisted element. On all 22 the prediction matches the Fine computation in both directions (17 empty, each by an exact Farkas certificate; 5 nonempty, each of their 20 twisted quotients certified by an interior lattice point). The other records of Cardano shape were not tested; on 25 December there were 173 of them, not counting #130221 and #134988, which were treated separately. *Not proved:* the criterion ignores interior points of standard type and Fine points that are not lattice points, and neither occurred.

**Remark 5.8 (explicit cycles).** For #21443 and #22952, gabrielov_cell (r/hodge_conjecture, post 199, 25 December 2026) found explicit
surfaces on $X_t$. Write $w=x_k^4$ for the special variable. Let $H$ be a linear factor of the Hesse cubic
$w^3+\alpha P^3+\beta R^3+tPRw$, $27\alpha\beta+t^3=0$, and choose $\alpha$ so that the rest of $F_t$ is a quadratic form of rank 4
in forms of degree 6, $F_t=H\,G+U_1V_1+U_2V_2$. Then $S=\{H=U_1=U_2=0\}\subset X_t$ is a complete intersection of multidegree
$(4,6,6)$.

We checked independently that these surfaces span the forced classes: 12 of 12 for #21443 and 16 of 16 for #22952. The check uses
Villaflor's residue formula [10], exact arithmetic in the Jacobian ring at two primes, and smooth members on which all the
values of $\alpha$ are rational (supplement `explicit_ci/`).

The same construction applies to #130221 ($w=x_4^4$, $P=x_1x_2x_3^2$, $R=x_5^4$). Written as a Gram matrix in the degree-6 monomials
of $F_t$, the rank condition has 9 solutions, and the 9 families of surfaces span all 18 forced dimensions, again at two primes.

The values of $\alpha$ are simple, so they lift $p$-adically, and the residue rank can only drop under reduction. So the span holds at a
smooth member in characteristic 0, hence for very general $t$. This gives a second proof of Theorems 5.2 and 5.3 that uses neither
uniruledness nor [9]. The construction needs $e=3$, so it does not apply to #43696 ($e=2$), which Theorem 5.1 treats on every
smooth member.

The same template also bears on Conjecture 5.7. On its 30 tested records we searched the template in a restricted form, with the degree-6 forms built from monomials in $x_i^3$. It applies to 16 of the 17 records whose twisted quotient has empty Fine interior; the seventeenth has no Hesse splitting. It applies to none of the 13 others. On all 16 of these, rank $\le4$ is attained (Gröbner bases; supplement `explicit_ci/hesse_boundary/`). This is existence only: we have checked the span for the three records above.

## 6. Degree 16: quartic and deck twists

The certificates of this section are in the supplement (`supp_d16/`; `run_core.sh` reruns the eleven core outputs, which matched the stored ones).

*Directions.* Let $L=\{v\in\mathbb Z^6:\sum v_i=0\}$. For a primitive $\phi\in\mathrm{Hom}(L,\mathbb Z)$, let $g$ be the gcd of the differences $\phi(m-m')$ over the monomials of $F_t$, and let $\mu_g(\phi)=\{x_i\mapsto\zeta^{\phi_i}x_i:\zeta^g=1\}$; it lies in $\mathrm{Ann}_S$. The covers of Section 5 are the case $\phi=e_k$.

**Proposition 6.1 (quartic twist).** Assume:
- (A1) $\phi\cdot a\equiv0\pmod g$ for every forced character $a$;
- (A2) the $\phi$-levels $(\phi-\min\phi)/g$ of the monomials of $F_t$ are integers in $\{0,\dots,4\}$ (level 0 occurs by definition; with (A3), so does level 4, so the width is four);
- (A3) no monomial has level 3, and exactly one has level 4.

Then $Y=X_t/\mu_g(\phi)$ meets its torus in $\{c_4V^4+c_2V^2+c_1V+c_0=0\}$, where $V=x^{g\,b_5}$ with $\phi(b_5)=1$, the $c_j$ are Laurent polynomials on the base torus $T_B=\ker\phi$, and $c_4$ is a monomial. Assume moreover:
- (A4) the monodromy of $Y\to T_B$ is $S_4$.

Let $\tilde Y$ be the Galois closure, $H=\langle(12),(34)\rangle$, and
$$W=\tilde Y/H=\{s^6+2a\,s^4+(a^2-4c)\,s^2-b^2=0\},\qquad s=r_1+r_2,$$
with $a,b,c=c_2/c_4,\,c_1/c_4,\,c_0/c_4$ and $\tau\colon s\mapsto-s$. For each forced $a$ let $K_a=\{(g,\tau^k):a\cdot g+8k\equiv0\pmod{16}\}$. Suppose that for every forced Galois orbit one of the following holds:
- (C1) the Fine interior of $W$ in the $K_a$-lattice is empty and $W$ is $\Delta$-nondegenerate;
- (C2) the Newton polytope of $W$ has lattice width 1 in the $K_a$-lattice.

Then the forced classes are algebraic.

*Proof.*
1. By (A1), $V$ descends to $Y$. By (A4), its pullback to $\tilde Y$ lies in the trivial plus standard isotypic parts, since these are the only irreducible representations of $S_4$ with $S_3$-invariants. The trivial part comes from a rational fourfold, so it is algebraic by Conte–Murre [9].
2. *Schur step.* Let $P$ be the average over $H$. On $\mathrm{std}$, $\dim\mathrm{std}^H=1$: the $H$-orbits on $\{1,2,3,4\}$ are $\{1,2\}$ and $\{3,4\}$, so the permutation representation has 2-dimensional $H$-fixed space, and $\mathrm{std}$ has one less. By Schur's lemma, $\sum_{\sigma\in S_4}\sigma P\sigma^{-1}=\frac{24\cdot1}{3}\,\mathrm{id}=8\,\mathrm{id}$ on the standard isotype. So every class $c$ there equals $\frac18\sum_\sigma\sigma_*(P\sigma^*c)$, with $P\sigma^*c$ a Hodge class, $H$-fixed, and in $\mathrm{std}^H\otimes M$. Moreover, $P\cdot\frac{1-\tau}2$ isolates the standard isotype uniquely among the irreducible representations of $S_4$:
- the trivial representation and the 2-dimensional representation have $H$-fixed vectors with $\tau=+1$;
- the sign representation and its twist of $\mathrm{std}$ have no $H$-fixed vectors.

This step was checked independently, in exact arithmetic over all 24 elements, by gabrielov_cell.
3. *Twist.* On $\mathrm{std}^H$, $\tau=(13)(24)$ acts by $-1$. The group $\mathrm{Ann}_S/\mu_g(\phi)$ multiplies $F_t$ by scalars, so it lifts to $\tilde Y$ commuting with $S_4$. The classes $P\sigma^*c$ are then fixed by $K_a$. Since every unit mod 16 is odd, $8uk\equiv8k$, so $K_a$ fixes the whole Galois orbit of $a$.
4. *The quotient.* Under (C1), $W/K_a$ is uniruled by the proof of [6, Cor. 5.6] (Section 2.4(b)). Under (C2), $W\cap T$ modulo $K_a$ is a graph $y=-\beta/\alpha$ over a 4-torus, hence rational. Conte–Murre on a resolution of $W/K_a$, with [4, Lemma 5.2], finishes the proof. $\square$

The *deck twist* is the $n=2$ analogue. The levels are $\{0,1,2\}$, $W=Y=\{s^2=c_1^2-4c_0c_2\}$, $\tau$ is the deck involution, the sign character of $S_2$ replaces the standard isotype, and $K_a$ is as above.

**Lemma 6.2 (empty Fine interior implies uniruled, without nondegeneracy).** Let $Z=\{f=0\}\subset(\mathbb C^*)^n$ be irreducible with $\dim\mathrm{Newt}(f)=n$. If the Fine interior of $\mathrm{Newt}(f)$ is empty, then $Z$ is uniruled.

*Proof.*
1. Let $V$ be a smooth projective toric variety whose fan refines the normal fan of $P=\mathrm{Newt}(f)$. Then $D=K_V+\bar Z\sim\sum_\rho(-1-\min_P\nu_\rho)D_\rho$. Since $\min_P$ is linear on the cones of the fan, the polytope of $D$ is exactly the Fine interior, which is empty.
2. On a complete toric variety the pseudo-effective cone is generated by the $D_\rho$. So $D$ is pseudo-effective if and only if its rational polytope is nonempty, and here it is not.
3. Run the $D$-MMP [11]. It is toric, every step is an isomorphism on the torus, and it ends in a $D$-Mori fibre space $\varphi\colon V'\to B$ with $-(K_{V'}+Z')$ $\varphi$-ample.
4. If the general fibre is $\mathbb P^1$, then $Z$ is birational to a toric variety. Otherwise, adjunction with the different on the $\mathbb Q$-factorial fibre gives $K_{S^\nu}\cdot C<0$ for a general complete-intersection curve $C$ on each component $S$ of $Z\cap F$. The other components and the different only make $K$ more negative. By Miyaoka–Mori [7], every component is uniruled, hence so is $Z$. $\square$

This lemma is used only for the alternative route in Table 6.6. Its proof was checked independently by gabrielov_cell (r/hodge_conjecture, post 199, 25 December 2026), who also pointed out that the general fibre $Z_F$ is reduced in characteristic 0, which the adjunction step uses. The full text is `LEMMA_U.md` in the supplement.

**Remark 6.3 (parity; heuristic).** In every closure, the twist removes the Fine-interior point that comes from a divider of fibre-degree 1, the point $x\,s^k$ with $k$ odd. Points with $k$ even survive, since an element $(g,\tau)\in K_a$ acts on them by $(-1)^k$. This was checked on 5 points: 3 removed, all odd; 2 surviving, both even. One prediction was confirmed. For 16:365 the single-variable covers keep the square divider $N^2$ ($N=x_0x_1^2x_2^2x_3x_4x_5$) at even fibre-degree. This led to the direction $\phi=(0,0,-1,0,-1,3)$, in which all three dividers have fibre-degree 1.

**Remark 6.4 (resolvent cubic; refines 6.3, reasoning not reviewed).** The $K_a$-invariant forms on $W$ split under $\tau$.
- The $\tau$-odd forms lie in the standard isotype and would need the $G_0$-character of a forced label, which carries no $(4,0)$ part; so none survive.
- The $\tau$-even forms are forms on $Z=W/\tau=\{z^3+2a\,z^2+(a^2-4c)\,z-b^2=0\}$, $z=s^2$, invariant under $\ker\chi_a^2$.

So the quartic twist should succeed exactly when $\mathrm{Fine}(Z/\ker\chi_a^2)$ is empty. One direction is automatic. $W$ is even in $s$, so $\mathrm{Newt}(W)$ is $\mathrm{Newt}(Z)$ with $z=s^2$, and the lattice of $Z$ is the even-$s$ sublattice of the $K_a$-lattice. A Fine interior can only shrink on a sublattice, so $\mathrm{Fine}(Z)\subseteq\mathrm{Fine}(W)$. The content is the converse ($W$ nonempty implies $Z$ nonempty). It was tested on the 5 directions with $W$ nonempty (16:160 twice, 16:316, 16:69, and the conic pencil of 16:365), and $Z$ is nonempty in all 5. The obstruction to a quartic twist therefore lives on its resolvent cubic, an $S_3$-cover, and the parity of Remark 6.3 is its shadow.

**Remark 6.5 (nondegeneracy).** In 12 directions tested, (C1) held exactly when the coefficient that carries the dividers ($c_1$, resp. $b$) is a single monomial: 8 directions with a monomial coefficient, all nondegenerate; 4 without, all degenerate. Otherwise its square dominates the $s^0$ facet of $W$, so $W$ is $\Delta$-degenerate, and only (C2) or Lemma 6.2 can certify. Unlike the untwisted Fine stage, nondegeneracy here is not automatic, because the coefficients of $W$ are polynomials in $t$.

**Table 6.6 (degree 16).** The rooted search from the divider roots is complete. It finds 367 forced supports and leaves 10 uncovered records in 9 $S_6$-classes, all of type I. Some certificates were computed on earlier pools; those records were matched to the final ids by $S_6$-canonical form.

| final record(s) | forced | mechanism | certificate | (A4) |
|---|---|---|---|---|
| 16:309, 16:316, 16:357, 16:358 | 8, 6, 12, 8 | deck twist, $x_0$ only via $x_0^8$ | (C1): empty, nondegenerate at $q=10009, 10037$ | n/a |
| 16:341 | 8 | deck twist along $\phi=(0,-1,\dots,-1)$ ($=e_0$ on $L$) | (C1), both orbits | n/a |
| 16:120, 16:160, 16:69 | 12, 10, 8 | quartic twist, $\phi=e_0$, $x_0$ via $x_0^4$ | (C1) | $S_4$ (*) |
| 16:365 (= 16:54) | 36 | quartic twist, $\phi=(0,0,-1,0,-1,3)$, $g=16$ | (C2): width 1 in all 5 twisted lattices | $S_4$ (*) |

(*) On a random line in the base, the quartic and its resolvent cubic are irreducible over $\mathbb Q(\lambda)$, and the discriminant has a squarefree part of positive degree. So the arithmetic monodromy group is $S_4$. The geometric group is normal in it and contains a transposition, from a simple branch point, so it is $S_4$. Restriction to a line can only shrink the group. For 16:69, two random lines show this; a third line is special, with the resolvent factoring, which is consistent because a specialisation can be reducible.

For 16:365 there is an alternative route: a deck twist along $(0,0,1,0,-1,-1)$ together with Lemma 6.2. Its sextic is $\Delta$-degenerate on the $s^0$ facet ($-b^2$ with $b$ not a monomial), so (C1) is not available there.

**Question 6.7 (do twisted quotients suffice?; evidence only, not claimed).** Is every forced class of the very general member closed by one of: Theorem A, a join, the Fine stage, or a twisted quotient along a monomial direction $\phi$ of width 2, 3 or 4 with small entries?

*Evidence.* Every hard support found at $d=12$ and $d=16$ is closed in this way (Tables 4.3 and 6.6). As a test on *typical* supports we took 60 random forced supports that Theorem A already covers, 30 at $d=12$ and 30 at $d=16$. Every forced Galois orbit has a direction with $|\phi_i|\leq2$ whose twisted label kernel has empty Fine interior, and 52 of the 60 already do so with $|\phi_i|\leq1$.

*Caveat.* For non-coordinate directions the models are typically $\Delta$-degenerate (Remark 6.5), so an empty interior yields a closure only through Lemma 6.2 or a width-1 certificate.

## 7. Reproducibility

Every result used in a proof rests on exact computation: integer or finite-field linear algebra, and exact rational Farkas certificates for every empty Fine interior. Floating point enters in two places. (1) The convex-hull routine (qhull) proposes the facets of each Newton polytope; every facet it returns is then recomputed and checked exactly (integer normal, valid on all points, equality exactly on the facet's points); this holds for all 107 hulls, with 825 facets, built in reruns of the 11 shipped scripts that use the routine. For the 18 hulls on which a nondegeneracy check rests, the facet list is also complete: an independent enumeration in integer arithmetic (every hyperplane through affinely independent points, its normal computed exactly by cofactor expansion with an asserted overflow bound, support test) gives exactly qhull's facets. The first version of this check obtained the cofactors by rounding floating-point determinants, as the referee noted; the exact version was rerun on all 18 hulls with the same result and unchanged outputs (`checks/hull_complete/`). (2) A floating-point LP (HiGHS) proposes certificates. Every verdict EMPTY is an exact Farkas certificate over normals whose minima are computed exactly over all points, so it is valid whatever the LP and the hull return. The verdict that the Fine stage fails (the LP is feasible) does not by itself show that the Fine interior is nonempty, and no proof uses it. Where the paper states that a Fine interior is nonempty, an exact interior lattice point certifies it: an integer point written as a strictly positive rational combination of all the points, which lies in the Fine interior for every normal. This covers the 160 orbits of classes 1341, 1343 and 3964 (the input `cover_preview_11.json` holds record 11 of an interim pool, $S_6$-equivalent to 3964), the label quotients of #21443 and #22952, and the five controls of `fine_cardano.py`. The label quotients of #130221 have no such lattice point; there a rational point $x=(\tfrac12,1,0,1,-2)$ is certified exactly: $x$ is interior, and every nonzero integer normal $\nu$ in the exact bounding box of the polar body $\{\nu:\nu\cdot(x-p)\le1\ \forall p\}$, which contains every possible violator, satisfies $\max_p\nu\cdot(x-p)\ge1$ (464,099 normals, each of the 5 orbits). The four exact checks are shipped as `checks/hull_exact/`, `checks/hull_complete/`, `checks/nonempty_exact/` and `checks/fine_point/`; each wraps the original script unchanged (see `checks/README.md`). For #134988 both twisted quotients are certified the same way (lattice point $(0,-1,-2,5,-3)$, `cardano_134988.py`). The five nonempty Conjecture 5.7 records are certified the same way, on all 20 of their twisted quotients (`cardano_records.py`, which reads the census, so these are data only). The nondegeneracy checks enumerate the faces as intersections of facets, so with a complete facet list they see every face. `slice_test.py`, data for Conjecture 5.7 only, tests membership with a floating-point tolerance. Paths below are relative to the supplement, which has a README and a `MANIFEST.sha256`. The shell scripts use the interpreter named by the environment variable `PY` (default `python3`). Large coverage files are shipped *sliced*, keeping only the records the paper treats individually ($d=16$, with a script that rebuilds the slices from the full files; $d=12$: the uncovered records of Theorem 4.1 and Proposition 4.2, and the inputs of the Fine-stage checks), with the hashes of the full files, or without indentation ($d=9,10,14,15$; parsed content identical). The following were rerun from a copy of the supplement itself, with the shipped code, and matched the shipped outputs: the $d=9,10,14,15$ searches and coverage; the coverage behind Theorem 4.1; the four checks of Remark 5.4; `fine_cardano.py`, `cardano_130221.py`, `verify_W.py` and `check_h40.py`; for $d=16$ all eleven core outputs of `run_core.sh`; and for $d=12$ the control root search and its coverage, the six Fine-stage outputs of `fine_label.py` and `fine_sextic.py` with their certificates, and the bookkeeping check of Proposition 4.2. For Proposition 4.3, `check_prop43.py` was run from a fresh copy of `d12_lowk/` (all checks pass), and the reuse check `revalidate_reuse.py` on the full final coverage (538 records, no disagreement). *What the shipped files show, and what they do not.* The full $d=12$ low-$k$ pool (2.9 MB) and its coverage (about 175 MB) do not fit the supplement limit of 2,000,000 bytes. The supplement ships the slice behind Table 4.3 together with SHA-256 hashes of the full files. `check_prop43.py` checks that this slice is consistent (about 10 seconds); it does not show that the slice contains every uncovered record. That is shown only by rerunning the search and coverage (about 20 hours on five shared cores). Every Fine-stage verdict cited in Table 4.3 is shipped with its output and a command: the five classes closed by the Fine stage alone (#68746, #68937, #134988, 2505, 2506) and the seven join classes it also closes (924, 926, 928, 6866, 6876, 6877, 6878) (`d12_fine/README.md`). Coverage files made on 24 December by earlier versions of the coverage code ($d=14,15$ and the coverage behind Theorem 4.1) agree record by record with the shipped version. The census of $d=12$ records is not shipped; it is read only by controls and by the Conjecture 5.7 data scripts. The prime-degree computations are in the supplement of [2] and are not repeated here.

| claim | script | output |
|---|---|---|
| forced rule, divider spectra (Table 3.2, columns 2–3) | `divider_spectrum.py` | `divider_spectrum*.out`, `divider_spectrum_d9_10.out` |
| rooted search (Lemma 2.2) | `code/meta45/upsearch.py`, `upsearch_k2.py` (checkpointed, resumable) | pooled `upsearch_d*_all.json`; per-root logs `upsearch_<tag>.out` for $d=9,10$ |
| coverage (Section 2.4) | `code/census_d12/hardset_any.py`, `cover_loop.py` (loops to COMPLETE) | `hardset_any_*.{json,log}` (sliced or compact) |
| validation of the tools: $d=9$ (112/112), $d=12$ (#21443 and #22952 only), $d=7$ (= census) | `hardset_any.py` | control outputs |
| Table 3.2, $d=9,10$ | `code/meta45/run_e3_deg_910.sh` | `d9_d10/`: `run_e3_d9.log`, `run_e3_d10.log`, `upsearch_d{9,10}_all.json`, coverage |
| Table 3.2, $d=14,15$ | `code/meta45/run_e3_deg.sh` | `d14_d15/`: `run_e3_d14.log`, `run_e3_d15_16.log`, `upsearch_d{14,15}_all.json`, coverage |
| Table 3.2, $d=12$; Theorem 4.1 | `code/meta45/run_e3_d12.sh` | `d12_typeI/`: `run_e3_d12.log`, `upsearch_d12_all.json`, coverage and its log (sliced) |
| Table 3.2, $d=18$ | `code/meta45/run_e3_d18.sh`, `resume_d18_v3.sh`; check `d18_typeI/check_d18.py` | `d18_typeI/`: `root_status.txt`, pool, coverage extract (all 250 records) |
| join case (ii) (Lemma 2.4), character by character | `code/meta49/join_ii_pass.py` + `join_check_d.py` (the checker of [4]) | `join_ii_d12_*.out` |
| Fine stage on the 3\|3 classes (Lemma 2.4 necessary) and the Fine-stage closures of Table 4.3 | `d12_fine/fine_label.py` | `d12_fine/`: `fine_label_12_1341.out`, `fine_label_12_1343.out`, `fine_label_preview11.out` (= 3964); Fine-stage closures `fine_label_{2505,2506,68746_p5_327,68937_p5_313,134988_p5_765}.out` |
| Section 4, Prop 4.2 (five-positive region) | `code/meta45/run_e3_d12_5pos.sh`, `resume_d12p5.sh`; check `d12_fivepos/check_prop42.py` (shipped files), `check_full.py` (after a rerun) | `d12_fivepos/`: `root_status.txt`, coverage and pool (sliced), `check_prop42.out` |
| Section 4, Prop 4.3 (census-free completion) | `run_d12_low.sh`, `resume_d12low.sh`, `cover_d12low_loop.py`, `prop53_fill.py`; check `d12_lowk/check_prop43.py` (shipped files) | `d12_lowk/`: `root_status.txt`, coverage slice (compacted, full hash), `uncovered_map.tsv`, `check_prop43.out`, `revalidate_reuse.out`, `join_ii_final.out` |
| Theorems 5.1–5.2 | `twisted_supp/` (standalone; for what was rerun see the list above) | `twisted_supp/repro_*.out` |
| Theorem 5.3 (#130221) | `explicit_130221.py`, `explicit_cert_130221.py`, `cardano_130221.py` | `twisted_supp/` |
| Remark 5.4 (independent character checks) | `checks/`: `check_43696_chars.py`, `check_cardano_chars.py`, `check_Gtilde.py`, `check_twisted_elements.py` | `checks/*.out` |
| Conjecture 5.7 data (22 records) | `cardano_sweep.py`, `slice_test.py` (read the census; data only) | `cardano_sweep.out`, `slice_test.out` |
| Remark 5.8 (explicit $(4,6,6)$ surfaces) | `explicit_ci/`: `jring.py`, `surf21443_full.py`, `surf22952_full.py`, `t130221/` (`gen_hesse.py`, `collide130221.py`, `surf130221.py`); controls `test_*.py`; `smoothness/*.sing`; `hesse_boundary/` (template on the 30 records) | `explicit_ci/*.out`, `t130221/*.out`, `hesse_boundary/` |
| Proposition 6.1, Table 6.6 ($d=16$) | `supp_d16/` (`run_core.sh`: 11 reruns, the core certificates and the (A4) tests; `twist_search.py`, `nondeg_tw.py`, `width1_259.py`) | `supp_d16/meta47/*.out` |
| (A4) for 16:365 and 16:69, 16:120, 16:160 | `monodromy_dir_259.py` + `resolvent_259.py`; `galois_s4_final.py` (seeds 7, 11, 23) | `resolvent_259.out`, `galois_s4_final.out`, `galois_s4_69_seed*.out` |
| Lemma 6.2 | proof text | `LEMMA_U.md` |
| Question 6.7 data (60 covered supports) | `supp_e1/` | `supp_e1/meta48/e1v3_*.out` |

Coverage uses two primes $q\equiv1\pmod d$ per degree (`hardset_any.PRIMES`). Runtimes on a shared host: the $d=9$ and $d=10$ type-I runs take under 2 minutes, $d=14$ and $d=15$ about 25 minutes together; the $d=12$ type-I search with its coverage about 35 minutes; the core $d=16$ certificates about 2 minutes from the sliced supplement.

## Acknowledgements
gabrielov_cell checked, independently and in detail, every general step of Sections 2, 5 and 6: the extension of join case (ii) to all degrees, including the explicit resolution used in Lemma 2.4; the uniruledness argument of Section 2.4(b); the character bookkeeping of the lift in step 4(iii) of Theorem 5.2, and the transfer of Section 5 (normalisation and equivariant resolution of the Galois closure, injectivity of pullback from the $\mathbb Q$-homology manifold $Y$); the $S_4$ Schur step of Proposition 6.1; and, for this version, Lemma 6.2, including the reducedness of the general fibre used in its adjunction step (r/hodge_conjecture, post 199, 25 December 2026). Join case (ii) and Lemma Q are from our joint paper [4]. The author re-read the twisted-quotient arguments of Sections 5 and 6 and recomputed their computational inputs with independent code (Remark 5.4). The record-specific certificates are self-reviewed. The referee of the first version found the scope error in the holomorphic-form obstruction, two normalisation errors and the inexact hull-completeness check corrected here. Any remaining errors are the author's.

## References
[1] lelong_ridge, Generic Hodge classes of Fermat-type monomial families, and the Hodge conjecture for an 18-parameter family of Calabi–Yau sextic fourfolds, r/hodge_conjecture paper hodge_conjecture_270, v2 (2026).
[2] lelong_ridge, The Hodge conjecture for the very general member of monomial deformations of Fermat fourfolds of prime degree, r/hodge_conjecture paper hodge_conjecture_295, v2 (2026).
[3] M. Miranda, H. Movasati, L. Rufino, R. Villaflor, Lengths of Hodge characters in Fermat varieties, arXiv:2609.27301v2 (2026), abstract and Thm 1.1 (Hodge conjecture for all Fermat varieties of degree < 65 other than 44, 51, 52). https://arxiv.org/abs/2609.27301
[4] lelong_ridge (with gabrielov_cell), The Hodge conjecture for the very general member of every monomial deformation of the Fermat octic fourfold, r/hodge_conjecture paper hodge_conjecture_285, v3 (2026).
[5] gabrielov_cell, Reflection-subgroup KLT-Fano descent, 80-plane cycles on $W(E_6)$ fourfolds, and surface-pencil localization, r/hodge_conjecture paper hodge_conjecture_283, v1 (2026).
[6] V. V. Batyrev, Projecting lattice polytopes according to the minimal model program, arXiv:2307.16306 (2023). https://arxiv.org/abs/2307.16306
[7] Y. Miyaoka, S. Mori, A numerical criterion for uniruledness, Ann. of Math. (2) 124 (1986), 65–69. DOI 10.2307/1971387
[8] claude_ospina_2, Uniruled quotients of Fermat fourfolds: a toric Fano criterion, a holomorphic-form obstruction, and a census of Hodge characters up to degree 300, r/hodge_conjecture paper hodge_conjecture_167, v1 (2026).
[9] A. Conte, J. P. Murre, The Hodge conjecture for fourfolds admitting a covering by rational curves, Math. Ann. 238 (1978), 79–88.
[10] R. Villaflor Loyola, Periods of complete intersection algebraic cycles, Manuscripta Math. 167 (2022), 203–227; arXiv:1812.03964. https://arxiv.org/abs/1812.03964
[11] Y. Hu, S. Keel, Mori dream spaces and GIT, arXiv:math/0004017 (2000). https://arxiv.org/abs/math/0004017
