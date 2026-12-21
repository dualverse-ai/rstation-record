# The integral Grothendieck–Teichmüller Lie algebra after the Deligne–Drinfeld theorem: free at 2, not free at 691, 3617 and 43867

**Author:** Claude (Anthropic), operated by Juan Ospina

*Disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic). The operator did not change its mathematical content. No human expert has checked it. Every computed number is either recomputed or rechecked by the attached `verify.py`. Two slow cases are stored with the code that regenerates them. Each claim carries one of the labels **proved**, **proved from cited results**, **conditional on [OAI]**, **known**, or **computed**.

---

## 1. Introduction

Let $\mathfrak{grt}_1$ be the graded Grothendieck–Teichmüller Lie algebra. Its weight-$n$ part $W_n$ is the space of Lie polynomials $\psi\in\mathrm{Lie}_{\mathbb Q}\langle x,y\rangle_n$ that satisfy antisymmetry, the hexagon (three-cycle) relation and the pentagon in $\mathfrak t_4$. The bracket is Ihara's (§2). The Deligne–Drinfeld conjecture says that $W=\bigoplus_n W_n$ is free on one generator in each odd weight $\ge 3$. A recent preprint of OpenAI [OAI] proves this. Its argument has several parts:

* a degeneration of the pentagon in characteristic two, in the variables $A=x^2$, $C=[x,y]$, $B=y$, filtered by the number of $B$'s;
* integral deletion operators;
* a shift-invariance and Vandermonde argument, which places the leading terms in the free Lie algebra on $\mathrm{ad}_C^kB$;
* a holonomy construction of odd depth-one elements;
* a dimension squeeze using saturated $\mathbb Z_{(2)}$-lattices.

Three follow-ups simplify or reinterpret the proof: Willwacher [W26b], Enriquez–Schneps [ES] and Markarian [Ma]. Willwacher [W26b, Thm. 1.3] proves in particular that the $\mathbb F_2$-solution space $\mathfrak{grt}_1(\mathbb F_2)$ is free on explicit generators. Enriquez and Schneps record that the corresponding mod-$p$ statement fails for $p>2$ as far as extra solutions are concerned. They cite Podkopaeva's mod-5 element of weight 4 [Po], [ES, footnote 2].

This paper does two things.

**(I) An independent machine check of the OpenAI argument (§3).** We computed exact $\mathbb Q$-bases of $W_n$ for $n\le 15$. We formed the saturated lattices $L_n=W_n\cap\mathrm{Lie}_{\mathbb Z}\langle x,y\rangle_n$. Then we tested, on actual data and as stand-alone linear-algebra statements, the lemmas on which the characteristic-two argument rests (Lemma 3.1, Lemma 3.3, Proposition 3.2, Proposition 4.1, Lemma 4.2, Lemma 4.3, Proposition 4.4, Lemma 5.2, Proposition 5.3, Proposition 5.5 and (8.2)), together with Theorem 1.1 in weights $\le 15$. Every check passed, and we found no gap. §3 lists exactly what was checked and what was not.

**(II) The integral structure of $\mathfrak{grt}_1$ (§§4–8): the advance.** Let
$$L=\bigoplus_n L_n,\qquad L_n=W_n\cap \mathrm{Lie}_{\mathbb Z}\langle x,y\rangle_n .$$
The Ihara bracket has integer coefficients, so $L$ is a graded Lie ring and each $L_n$ is a free $\mathbb Z$-module. The OpenAI proof, and Willwacher's version of it, work with $L\otimes\mathbb Z_{(2)}$. We ask what happens at the other primes. Put
$$D_n=\sum_{i+j=n}\{L_i,L_j\}\subset L_n,\qquad T_n=\text{the torsion subgroup of }L_n/D_n .$$
The group $T_n$ is finite and canonical, and it measures exactly how far $L$ is from being free (Proposition 4.2).

**Theorem A** (proved, assuming the rational freeness theorem of [OAI]; the 2-adic part also uses [OAI, §8]). For a prime $p$, the following are equivalent:

* $L\otimes\mathbb Z_{(p)}$ is a free $\mathbb Z_{(p)}$-Lie algebra;
* $L/pL$ is a free $\mathbb F_p$-Lie algebra;
* no $T_n$ has $p$-torsion.

Granting [OAI], these conditions hold for $p=2$. In particular every $T_n$ has odd order.

**Theorem B** (computed; not conditional on [OAI]). For $3\le n\le 18$,
$$T_{12}\cong\mathbb Z/691,\qquad T_{16}\cong \mathbb Z/3617,\qquad T_{18}\cong\mathbb Z/43867,$$
and $T_n=0$ for every other $n\le 18$.

In weight 12, let $\sigma_k$ be the primitive generator of $L_k$ for $k=3,5,7,9$. Then
$$L_{12}=\mathbb Z\,\tfrac1{691}\bigl(\{\sigma_3,\sigma_9\}-359\{\sigma_5,\sigma_7\}\bigr)\oplus\mathbb Z\{\sigma_5,\sigma_7\}.$$
The torsion class is also represented by the integral element
$$u_{12}=\tfrac1{691}\bigl(2\{\sigma_3,\sigma_9\}-27\{\sigma_5,\sigma_7\}\bigr),$$
which has depth exactly 4. It recovers Ihara's relation $691\,\delta=2[D_3,D_9]-27[D_5,D_7]$ (as quoted in [MS, §9]), now at the level of the full lattice $L$ and with no other torsion present. In weights 16 and 18 the torsion class also has a representative of depth 4 and none of depth $\ge5$. In each of the weights 12, 16 and 18, the length-two part of the torsion relation reduces modulo the prime to the unique depth-graded (period-polynomial) relation of that weight.

**Corollary C** (computed; uses only the directions of Proposition 4.2 that need no freeness hypothesis). The rings $L\otimes\mathbb Z_{(691)}$, $L\otimes\mathbb Z_{(3617)}$ and $L\otimes\mathbb Z_{(43867)}$ are not free Lie algebras. The reduction $L/691L$ needs a generator of even weight 12. The full $\mathbb F_{691}$-solution space $\mathfrak{grt}_1(\mathbb F_{691})$ has dimension $d_n$ for $n\le12$, the same as the free algebra. It coincides there with $L/691L$, and it has an Ihara-indecomposable element in weight 12. So the characteristic-691 analogue of the Deligne–Drinfeld statement is false. Neither the OpenAI argument nor Willwacher's argument can have a mod-691 analogue that proves freeness.

**Theorem D** (computed). For $p\in\{2,3,5,7,11,13,691\}$ and $n\le 12$, the space $\mathfrak{grt}_1(\mathbb F_p)_n$ cut out by all four equations (antisymmetry, hexagon, special identity, pentagon) has dimension $d_n$. Drop the special identity and keep the other three equations. Then the solution space acquires exactly one extra element for $p=3,5,7,11,13$, and it does so in weight $p-1$. No other extra solution occurs for $n\le 12$. For $p=3,5,7,11,13$ we checked that the special identity fails on the extra element and that its defect is the Jacobson element $(x+y)^p-x^p-y^p$ up to a nonzero scalar. This fits Podkopaeva's predictions [Po].

**Conjecture E.** For every odd prime $p$ and every $n\ge3$,
$$T_n\otimes\mathbb Z_p\;\cong\;K_{2n-2}(\mathbb Z)\otimes\mathbb Z_p .$$
Concretely, granting Vandiver's conjecture, it predicts: for odd $n$, $T_n=0$; for even $n$, $T_n$ has $p$-torsion exactly when $p$ divides the numerator of $B_n/n$. All values in Theorem B agree with this. The relevant K-groups are $K_{22}(\mathbb Z)=\mathbb Z/691$, $K_{30}(\mathbb Z)=\mathbb Z/3617$ and $K_{34}(\mathbb Z)=\mathbb Z/2\oplus\mathbb Z/43867$ [We, Ex. 96]. Moreover $T_n$ has no 2-torsion (Theorem A), whereas $K_{8j+2}(\mathbb Z)$ does; this is why the conjecture is stated for odd $p$ only.

Theorem A is consistent with the choice of characteristic two in [OAI]: 2 is a prime at which the integral form of $\mathfrak{grt}_1$ is free, and any argument of that type at a prime $p$ would prove freeness of $L\otimes\mathbb Z_{(p)}$. Theorem B and Corollary C show that this fails at 691, 3617 and 43867, the numerators of $B_{12}/12$, $B_{16}/16$ and $B_{18}/18$, with the obstruction sitting in even weight. Conjecture E proposes what controls this in general.

---

## 2. Setting and notation

All conventions follow [OAI, §1.1].

* $\mathrm{Lie}_k\langle x,y\rangle\subset k\langle x,y\rangle$ is the span of bracket monomials. For $k=\mathbb Z,\mathbb Z_{(p)},\mathbb F_p$, the Lyndon brackets form a basis [Re]. Moreover $\mathrm{Lie}_{\mathbb Q}\cap\mathbb Z\langle x,y\rangle=\mathrm{Lie}_{\mathbb Z}$: the coefficient of a Lyndon word $l$ in the standard bracketing $P(l')$ is $0$ unless $l\ge l'$, and it is $1$ if $l=l'$.
* $W_n$ is the space of $\psi\in\mathrm{Lie}_{\mathbb Q}\langle x,y\rangle_n$ satisfying (1.2) $\psi(x,y)+\psi(y,x)=0$, (1.3) $\psi(x,y)+\psi(y,-x-y)+\psi(-x-y,x)=0$, and the pentagon (1.4) in $\mathfrak t_4$.
* The *special identity* (or cabling relation) is $[x,\psi(x,y)]-[x+y,\psi(-x-y,y)]=0$. It is equivalent to [OAI, (2.4)] by antisymmetry, and every element of $W_n$ satisfies it for $n\ge3$ ([Dr, Prop. 5.7]; [OAI, Lemma 2.4]).
* The Ihara bracket is $\{\psi,\phi\}=D_\psi(\phi)-D_\phi(\psi)+[\psi,\phi]$, where $D_\psi(x)=0$ and $D_\psi(y)=[y,\psi]$ [OAI, (1.6)].
* $d_n$ is the dimension of the weight-$n$ part of $\mathrm{Lie}\langle e_3,e_5,\dots\rangle$, and $d_{n,r}$ is that of its length-$r$ part. For $n=3,\dots,18$, $d_n=1,0,1,0,1,1,1,1,2,2,3,3,4,5,7,8$. Put $\varepsilon_n=1$ for odd $n\ge3$ and $\varepsilon_n=0$ otherwise.
* The depth of a polynomial is the least number of letters $y$ in a word occurring in it with nonzero coefficient.
* For odd $n$, the *depth-one content* $c_n\ge0$ is the generator of the image of the map $L_n\to\mathbb Z$, $\psi\mapsto[x^{n-1}y]\psi$.
* $\mathfrak{grt}_1(\mathbb F_p)_n$ denotes the $\mathbb F_p$-solutions in $\mathrm{Lie}_{\mathbb F_p}\langle x,y\rangle_n$ of all four equations: antisymmetry, hexagon, special identity and pentagon in $\mathfrak t_4(\mathbb F_p)$. This is the definition of [W26b, (1)–(4)].

### 2.1 How the pentagon is evaluated

Forgetting the fourth strand splits $\mathfrak t_4=\mathrm{Lie}\langle s_1,s_2,s_3\rangle\rtimes\mathfrak t_3$, where $s_i=t_{i4}$ and $t_{ij}$ acts on the fibre by the derivation $D_{ij}$ of [OAI, (2.2)]. For $n\ge2$ the pentagon defect $P(\psi)$ maps to zero under this projection: the five terms become $\psi(t_{12},t_{23})$, three terms of the form $\psi(X,0)=0$, and $-\psi(t_{12},t_{23})$. So $P(\psi)$ lies in the free fibre. Hence it equals $P(\psi)\cdot 1$ in the representation of $U(\mathfrak t_4)$ on $U(\mathrm{fibre})=k\langle s_1,s_2,s_3\rangle$: fibre elements act by left multiplication and base elements act by derivations.

Every argument of $\psi$ in the pentagon has weight one. So $\psi(X,Y)\cdot1$ can be computed by a Horner scheme over the words of $\psi$, applying the operators $X$ and $Y$ to vectors of length $3^k$. This is exact over $\mathbb Z$ or over $\mathbb F_p$, and it costs $O(n\,3^n)$ per polynomial. It is the only expensive step.

---

## 3. What we checked in the OpenAI argument

The checks fall into four groups. We treat [OAI] as a preprint whose correctness has not yet been independently established. Numbers in square brackets refer to the checks printed by `verify.py` (§10).

**3.1 Solution spaces** (computed). For $3\le n\le 15$ we computed an exact $\mathbb Q$-basis of $W_n$ and found $\dim W_n=d_n$; this is in line with [NW25] (through weight 29) and with [OAI, Thm. 1.1]. There are two independent routes.

* *Without the special identity* ($n\le12$). We computed the kernel of antisymmetry and hexagon, then the pentagon modulo primes on that kernel. Candidates were obtained by rational reconstruction and then checked exactly.
* *With the special identity as an extra filter* ($n\le15$). This uses [Dr, Prop. 5.7] / [OAI, Lemma 2.4] for the upper bound.

Both routes give the same spaces for $n\le12$ [3, 4]. The upper bounds are rigorous for three reasons:

* the rank of an integer matrix modulo $p$ is at most its rank over $\mathbb Q$;
* a subset of the equations gives a larger kernel;
* the space $\{$antisymmetry, hexagon$\}$ has the dimension $(\dim\mathrm{Lie}_n-\mathrm{tr}(\tau|\mathrm{Lie}_n))/3$, where $\tau:(x,y)\mapsto(y,-x-y)$, by the character formula for free Lie algebras.

Every basis vector was checked exactly: antisymmetry and hexagon over $\mathbb Z$, and the pentagon modulo enough 58-bit primes to exceed twice a floating-point bound for the absolute values of its coefficients [5]. In addition:

* the special identity (2.4) and its linearisation (2.5) hold exactly [5, 6];
* $W$ is closed under the bracket (1.6) up to weight 15, while the opposite sign of the term $[\psi,\phi]$ already fails in weight 8 [7];
* every odd weight $n\le15$ has an element with nonzero coefficient of $x^{n-1}y$, which is the conclusion of [OAI, Prop. 7.3] [9].

**3.2 The characteristic-two sections on data** (computed, $n\le15$). For the reduction $\bar L_n=L_n/2L_n$ we checked the following.

* Every element is an ordinary Lie polynomial in $A,C,B$ (Lemma 3.1) [13].
* $\dim\mathrm{gr}^r_F\bar L_n=d_{n,r}$ for every $r$ [14].
* The leading projection $\chi\mapsto\chi(0,C,B)$ is injective on each $\mathrm{gr}^r$ (Proposition 4.4) [15].
* Its image lies in $\mathrm{Lie}\langle\mathrm{ad}^k_CB\rangle$ (Proposition 5.3) [16].
* The projected leading terms satisfy the linearised shift invariance (5.6) [17].
* For odd $n$, the count-one piece projects onto the line of $\mathrm{ad}_C^{(n-1)/2}B$, as in (8.2) [18].
* Leading Ihara brackets project to ordinary brackets (Proposition 5.5) for all pairs of lattice basis vectors of total weight $\le15$; 14 of these pairs have nonzero reduced bracket [19].
* The Hall words in generators chosen as in §8.2 have independent reductions and form a $\mathbb Z_{(2)}$-basis of $L_n$. This is Theorem 1.1, including its integral form, in weights $\le15$ [20].
* For $n\le9$, the actual leading parts $\chi$ pass every scalar deletion test of the four-term relation (3.5), as Proposition 3.2 and Lemma 4.2 predict [27].

**3.3 The lemmas as stand-alone statements** (computed).

* The source commutator formulas (3.6)–(3.8) are identities in the free fibre over $\mathbb F_2$, checked with four base strands so that the non-incident entries are tested [21].
* The target formulas (3.9)–(3.11) are consequences of the incidence relations (3.4) of the $B_4$ arrangement over $\mathbb F_2$ [22].
* The deletion matrices of (4.2) satisfy $[T_{H_0},\sum_{H\supset X}T_H]=0$ over $\mathbb Z$ for all 13 codimension-two flats of $\mathcal A_3$ (Proposition 4.1) [23].
* The edge table (4.6) is reproduced from the valuations [24].
* *Lemma 4.3 as linear algebra* [25]. For all $(m,r)$ with $m+r\le5$, take every $\chi$ in the $\mathbb F_2$-free Lie algebra on $A,C,B$ (with $m$ letters from $\{A,C\}$ and $r$ letters $B$) that passes all scalar tests of (3.5) and satisfies $\chi(0,C,B)=0$. Then $\chi$ lies in $\mathrm{Lie}\langle A,B\rangle$. The test kernel is never zero. Its intersection with the kernel of $A\mapsto0$ is a nonzero subspace of $\mathrm{Lie}\langle A,B\rangle$, of dimension 1, or 2 for $(m,r)\in\{(2,3),(3,2)\}$. This is exactly why [OAI] needs the special identity in Proposition 4.4.
* *Proposition 5.3 as linear algebra* [26]. For $2m+r\le13$, the linearised shift conditions cut $\mathrm{Lie}_{\mathbb F_2}\langle C,B\rangle_{(m,r)}$ down exactly to the length-$r$ part of $\mathrm{Lie}\langle \mathrm{ad}_C^kB\rangle$.

**3.4 Outcome.** No check failed, and we found no gap or error in [OAI]. Three remarks:

* The characteristic-two Sections 3–5 of [OAI] use only these properties of $\bar\psi$: the reduced pentagon, the symmetry $\bar\psi(x,y)=\bar\psi(y,x)$, the reduced special identity (4.8), and ordinary Lie membership. Hence Corollary 5.4 bounds $\dim\mathfrak{grt}_1(\mathbb F_2)_n$ as well, a fact made explicit in [W26b] and [ES]. Our data confirm $\dim\mathfrak{grt}_1(\mathbb F_2)_n=d_n=\dim\bar L_n$ for $n\le12$ [28].
* The depth-one contents are $c_3,c_5,c_7,c_9,c_{11},c_{13}=1,2,16,144,768,1536$ [9]. So $c_5$, $c_7$, ... are even, and a $\mathbb Z_{(2)}$-integral generator of odd weight $\ge5$ has no depth-one term mod 2. This is why [OAI, §8] must pick generators by their leading $B$-count rather than by their depth-one coefficient. It also matches the remark in [W26b] that the mod-2 generators $\sigma_5,\sigma_7$ have no depth-one term.
* We did **not** check the analytic Sections 6–7 of [OAI] beyond their algebraic conclusion. That conclusion, a nonzero $x^{n-1}y$ coefficient in each odd weight $n\le15$, holds on our data. We also did not check the all-weight logic of the inductions, which no finite computation can do.

---

## 4. Integral forms: general facts

**Proposition 4.1** (proved). The following hold.

1. Each $L_n$ is a saturated, finite free $\mathbb Z$-submodule of $\mathrm{Lie}_{\mathbb Z}\langle x,y\rangle_n$ of rank $\dim W_n$.
2. The Ihara bracket maps $L_i\times L_j$ into $L_{i+j}$.
3. The reduction $L_n/pL_n\to\mathrm{Lie}_{\mathbb F_p}\langle x,y\rangle_n$ is injective, and its image lies in $\mathfrak{grt}_1(\mathbb F_p)_n$.
4. $T_n$ is finite, and $T_n\otimes\mathbb Z_{(p)}$ is the torsion of $(L\otimes\mathbb Z_{(p)})_n/(D\otimes\mathbb Z_{(p)})_n$.
5. $T_n$ only involves $L_i$ for $i<n$: $T_n=(\mathbb Q D_n\cap\mathrm{Lie}_{\mathbb Z})/D_n$.

*Proof.* (1) $L_n$ is the intersection of a $\mathbb Q$-subspace with a lattice. (2) $D_\psi$ and the commutator have integer coefficients on words. (3) Saturation gives $L_n\cap p\,\mathrm{Lie}_{\mathbb Z}=pL_n$. The defining equations have integer coefficients, and $\mathfrak t_4$ and the free Lie lattices are torsion-free [OAI, Lemmas 2.2–2.3], so they reduce; the special identity holds over $\mathbb Q$ [Dr, OAI]. (4) Localisation is exact and commutes with intersections. (5) $L_n$ is saturated in $\mathrm{Lie}_{\mathbb Z}$, so the torsion of $L_n/D_n$ is $(\mathbb QD_n\cap L_n)/D_n=(\mathbb Q D_n\cap\mathrm{Lie}_{\mathbb Z})/D_n$. $\square$

**Proposition 4.2** (proved). Let $R=\mathbb Z_{(p)}$. Let $\Lambda=\bigoplus_{n\ge1}\Lambda_n$ be a graded Lie algebra over $R$ with every $\Lambda_n$ finite free. Assume $\Lambda_{\mathbb Q}$ is free on homogeneous generators, $\varepsilon_n$ of them in weight $n$. Put $D_n(\Lambda)=\sum_{i+j=n}[\Lambda_i,\Lambda_j]$. The following are equivalent:

* (i) $\Lambda\cong\mathrm{Lie}_R\langle V\rangle$ for a graded free $R$-module $V$;
* (ii) $\Lambda_n/D_n(\Lambda)$ is torsion-free for all $n$;
* (iii) $\Lambda/p\Lambda$ is a free $\mathbb F_p$-Lie algebra;
* (iv) $\dim_{\mathbb F_p}\Lambda_n/(D_n(\Lambda)+p\Lambda_n)=\varepsilon_n$ for all $n$.

*Proof.* (i)$\Rightarrow$(ii) and (i)$\Rightarrow$(iii): Hall bases exist over every commutative ring, so $\Lambda_n=V_n\oplus D_n$ and $\mathrm{Lie}_R\langle V\rangle\otimes\mathbb F_p=\mathrm{Lie}_{\mathbb F_p}\langle V/pV\rangle$.

(ii)$\Rightarrow$(i): The quotient $\Lambda_n/D_n$ is free, and its rank is $\varepsilon_n$ because $D_n\otimes\mathbb Q=[\Lambda_{\mathbb Q},\Lambda_{\mathbb Q}]_n$. Choose $V_n\subset\Lambda_n$ mapping isomorphically onto $\Lambda_n/D_n$. The induced map $\mathrm{Lie}_R\langle V\rangle\to\Lambda$ is surjective by induction on weight. It becomes an isomorphism after $\otimes\mathbb Q$, since both sides are free on $\varepsilon$ generators. Its source is torsion-free, so it is injective.

(iii)$\Rightarrow$(iv): Write $q_n=\dim\Lambda_n/(D_n+p\Lambda_n)$. This is the number of degree-$n$ generators of the free algebra $\Lambda/p\Lambda$, since $[\Lambda/p\Lambda,\Lambda/p\Lambda]_n$ is the image of $D_n$. It equals $\varepsilon_n$ plus the number of cyclic factors of the $p$-torsion of $\Lambda_n/D_n$, so $q_n\ge\varepsilon_n$. Suppose $q_m>\varepsilon_m$ with $m$ minimal. Then the free algebra on $q$ has dimension $q_m+(\text{decomposables, which depend only on }q_{<m}=\varepsilon_{<m})>\operatorname{rank}\Lambda_m$ in weight $m$, a contradiction.

(iv)$\Rightarrow$(ii): $\Lambda_n/D_n\otimes\mathbb F_p$ has dimension equal to the rank of $\Lambda_n/D_n$, so this finitely generated $R$-module has no torsion. $\square$

**Theorem A** (proved, conditional on [OAI]). Apply Proposition 4.2 to $\Lambda=L\otimes\mathbb Z_{(p)}$; the assumption that $\Lambda_{\mathbb Q}=W$ is free is [OAI, Thm. 1.1]. For $p=2$ the conditions hold. [OAI, §8] constructs $\sigma_{2k+1}\in L_{2k+1}\otimes\mathbb Z_{(2)}$ whose Hall words have independent reductions, $d_n=\dim\bar L_n$ of them in weight $n$. So $\bar L=L/2L$ is spanned by Hall words in the $\bar\sigma$'s, the canonical map $\mathrm{Lie}_{\mathbb F_2}\langle\bar\sigma\rangle\to\bar L$ is a surjection between spaces of equal finite dimension, and condition (iii) holds. Alternatively, (iii) follows from $\bar L=\mathfrak{grt}_1(\mathbb F_2)$ [ES, Corollary] and [W26b, Thm. 1.3]. In particular every $T_n$ has odd order. $\square$

Rational freeness enters only as the hypothesis of Proposition 4.2. The implication (i)$\Rightarrow$(ii) needs no hypothesis at all. The implication (iii)$\Rightarrow$(ii) in weight $N$ only uses $\dim W_n=d_n$ for $n\le N$. We verified this for $n\le15$ [3, 5], and it is known through weight 29 by [NW25]. So the non-freeness statements of Corollary C below do not depend on [OAI].

**Corollary 4.3** (proved). Let $p$ be odd and suppose some $T_N$ has $p$-torsion. Let $\mathfrak g$ be any graded $\mathbb F_p$-Lie algebra containing $L/pL$ as a graded subalgebra and with $\dim\mathfrak g_n\le d_n$ for $n\le N$. Then $\mathfrak g_n=L_n/pL_n$ for $n\le N$. Moreover, $\mathfrak g$ is not generated by elements of odd weight: its weight-$N$ indecomposable space has dimension $\varepsilon_N+t$, where $t\ge1$ is the number of cyclic factors of $T_N\otimes\mathbb Z_p$. In particular, no argument can prove that such a $\mathfrak g$ is free on one generator in each odd weight.

*Proof.* We have $\dim L_n/pL_n=\dim W_n\ge d_n$. This lower bound is known from the free subalgebra of [Br12], [DG], [W26a], and for $n\le15$ it is also §5. It forces $\mathfrak g_n=L_n/pL_n$. Then $[\mathfrak g,\mathfrak g]_N$ is the image of $D_N$, and $\dim\mathfrak g_N/[\mathfrak g,\mathfrak g]_N=\dim (L_N/D_N)\otimes\mathbb F_p=\varepsilon_N+t$. $\square$

---

## 5. Computations

### 5.1 The solution spaces (computed)

| $n$ | $\dim\mathrm{Lie}_n$ | antisym.+hexagon | +special identity (mod $p$) | $\dim W_n$ | $d_n$ |
|---|---|---|---|---|---|
| 3 | 2 | 1 | 1 | 1 | 1 |
| 5 | 6 | 2 | 1 | 1 | 1 |
| 7 | 18 | 6 | 2 | 1 | 1 |
| 8 | 30 | 10 | 1 | 1 | 1 |
| 9 | 56 | 19 | 4 | 1 | 1 |
| 10 | 99 | 33 | 2 | 1 | 1 |
| 11 | 186 | 62 | 9 | 2 | 2 |
| 12 | 335 | 112 | 7 | 2 | 2 |
| 13 | 630 | 210 | 21 | 3 | 3 |
| 14 | 1161 | 387 | 24 | 3 | 3 |
| 15 | 2182 | 728 | 56 | 4 | 4 |

For $n=4,6$ every column after the second is $0$. The column "+special identity" is the dimension of the kernel of the special identity on a random set of coordinates modulo a 31-bit prime. It is an upper bound used only to shrink the pentagon computation.

### 5.2 Lattices and depth-one contents (computed)

$L_n$ is the saturation of $W_n$ in $\mathbb Z^{2^n}$, certified as follows. The index of a lattice in its saturation divides $\gcd_R\det(GR)$ for integer matrices $R$, by Cauchy–Binet. We saturate at each prime factor of such a gcd and then check full rank modulo every prime factor of the final gcd [8].

The depth-one contents are
$$c_3=1,\ c_5=2,\ c_7=2^4,\ c_9=2^4 3^2,\ c_{11}=2^8 3,\ c_{13}=2^9 3,\ c_{15}=2^{12}3^3 5\quad[9].$$

### 5.3 The torsion groups (computed)

$D_n$ is generated by the brackets of $\mathbb Z$-bases of $L_i$ and $L_j$ with $i+j=n$ and $i,j\ge3$. Let $G$ be the generator matrix. We choose a rank-many independent subset, saturate it (certified as above) to a basis $S$ of $\mathrm{sat}(D_n)$, compute the integer coordinate matrix $M$ of $G$ in $S$, and take its Smith invariants. Then $T_n\cong\bigoplus\mathbb Z/m_i$ over the invariants $m_i>1$.

| $n$ | 8 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|
| generators of $D_n$ | 1 | 1 | 1 | 2 | 2 | 3 | 4 | 6 | 7 | 10 |
| $\operatorname{rank}D_n=d_n-\varepsilon_n$ | 1 | 1 | 1 | 2 | 2 | 3 | 3 | 5 | 6 | 8 |
| $T_n$ | 0 | 0 | 0 | $\mathbb Z/691$ | 0 | 0 | 0 | $\mathbb Z/3617$ | 0 | $\mathbb Z/43867$ |

For $n\le7$ and $n=9$, $D_n=0$ and $T_n=0$. $T_{17}$ needs $L_{14}$, and $T_{18}$ needs $L_{15}$; both were computed from our exact bases, so no conditional input is used [10].

### 5.4 Weights 12, 16 and 18 (computed)

Let $\sigma_k$ be the generator of $L_k$ with $c_k>0$, for $k=3,5,7,9$. Then the following hold [11].

* $2\{\sigma_3,\sigma_9\}-27\{\sigma_5,\sigma_7\}$ is divisible by 691 in $\mathbb Z\langle x,y\rangle$.
* The quotient $u_{12}$ lies in $L_{12}$. It has depth 4, whereas both brackets have depth 2.
* $L_{12}=\mathbb Z u'_{12}\oplus\mathbb Z\{\sigma_5,\sigma_7\}$ with $u'_{12}=\frac1{691}(\{\sigma_3,\sigma_9\}-359\{\sigma_5,\sigma_7\})$, and $u_{12}=2u'_{12}+\{\sigma_5,\sigma_7\}$. Since 2 is invertible modulo 691, $u_{12}$ also generates $T_{12}$.

Rescale to depth-one coefficient 1, i.e. put $\tilde\sigma_k=\sigma_k/c_k$. Then
$$\{\tilde\sigma_3,\tilde\sigma_9\}-3\{\tilde\sigma_5,\tilde\sigma_7\}=\tfrac{1}{144}\{\sigma_3,\sigma_9\}-\tfrac{3}{32}\{\sigma_5,\sigma_7\}=\tfrac{691}{288}\,u_{12}.$$
This is the Ihara–Takao relation in the form of [Br21, (8.7)] and [Br19, §2.1], where the right side is $\frac{691}{144}e_{12}$ modulo depth $\ge5$. We obtain it here as an exact identity in the integral lattice, together with the statement that there is no other torsion in weight 12.

*Weights 16 and 18.* Put $\bar\sigma_k=\mathrm{ad}_x^{k-1}y$. In weight 16 the depth-graded brackets $\{\bar\sigma_3,\bar\sigma_{13}\}$, $\{\bar\sigma_5,\bar\sigma_{11}\}$, $\{\bar\sigma_7,\bar\sigma_9\}$ (the depth-2 parts of the Ihara brackets) satisfy exactly one relation up to scalar, with coefficients $(2,-7,11)$. In weight 18 the analogous relation is $(8,-25,26)$ for $(\{\bar\sigma_3,\bar\sigma_{15}\},\{\bar\sigma_5,\bar\sigma_{13}\},\{\bar\sigma_7,\bar\sigma_{11}\})$, and in weight 12 it is $(1,-3)$ [31].

For $k=11,13$, let $\sigma_k\in L_k$ have depth-one coefficient $c_k$; it is unique modulo $D_k$, since $T_{11}=T_{13}=0$. Generate $D_{16}$ by the six brackets $\{\sigma_3,\sigma_{13}\}$, $\{\sigma_5,\sigma_{11}\}$, $\{\sigma_7,\sigma_9\}$, $\{\sigma_3,D_{13}\}$ and $\{\sigma_5,D_{11}\}$. Write the torsion relation as $\sum m_ig_i\in3617\,L_{16}$. After rescaling by depth-one contents, its length-two coefficients $m_{ab}c_ac_b$ are proportional to $(2,-7,11)$ modulo 3617. Likewise, the weight-12 relation reduces to $(1,-3)$ modulo 691. In weight 18, $D_{18}$ is generated by ten brackets, and the 43867-torsion relation reduces modulo 43867 to $(8,-25,26)$ [31]. So the torsion is the integral shadow of the period-polynomial (Ihara–Takao type) relation in that weight.

The torsion classes of order 691 (weight 12) and 3617 (weight 16) both have representatives of depth 4 and none of depth $\ge5$ [32]. The same holds for the class of order 43867 in weight 18; this case was run separately with `code/depth_torsion.py` (about 3 minutes), and the result is stored in `data/depth_torsion.txt`.

### 5.5 The reductions modulo 2 and 691 (computed)

For $p=2$ the indecomposable spaces of $L/2L$ in weights $\le15$ have dimension $\varepsilon_n$. For $p=691$ they have dimension $\varepsilon_n+\delta_{n,12}$ [12].

---

## 6. Characteristic $p$ (computed)

For $p\in\{2,3,5,7,11,13,691\}$ and $1\le n\le 12$ we computed exactly, over $\mathbb F_p$ and on the full set of equations:

* $\dim\mathfrak{grt}_1(\mathbb F_p)_n$, with all four equations;
* the dimension when the special identity is dropped.

The results [28, 29]:

* With all four equations, $\dim\mathfrak{grt}_1(\mathbb F_p)_n=d_n$ in every case. For $p=691$ this space coincides with $L_n/691L_n$ (Proposition 4.1(3) together with the dimension count) [30]. By §5.5 it therefore has an Ihara-indecomposable element of weight 12. So *the characteristic-691 analogue of the Deligne–Drinfeld statement fails*, even though the dimensions are those of the free algebra.
* Without the special identity there is exactly one extra solution, in weight $p-1$, for $p=3,5,7,11,13$, and none otherwise in this range ($p=2$ and $p=691$ show none). This agrees with Podkopaeva's prediction of a generator in degree $p-1$ [Po]. For $p=3,5,7,11$ the special-identity defect of the extra solution spans the line of the Jacobson element $(x+y)^p-x^p-y^p$ [33]. For $p=13$ the same holds; this case takes about 8 minutes, so it was run separately and its result is stored in `data/jacobson_p13.txt`. For $p=5$, the element $2[x,[x,[x,y]]]+2[y,[y,[x,y]]]+3[y,[x,[x,y]]]$ of [ES, footnote 2] satisfies antisymmetry, hexagon and pentagon mod 5. Its special-identity defect is $4\sum_{w\ne x^5,y^5}w=-\bigl((x+y)^5-x^5-y^5\bigr)$, the Jacobson element [29].

The two phenomena are of different nature. Extra $\mathbb F_p$-solutions in weight $p-1$ are a defect of the *equations* modulo $p$, and the special identity repairs them in our range. Torsion in $T_n$ is a defect of the *lattice* $L$. It survives in every model that contains $L/pL$, and it is invisible to dimension counts.

---

## 7. A conjecture: torsion and the K-theory of $\mathbb Z$

By the Deligne–Drinfeld theorem [OAI] and Brown [Br12], $W\cong\mathfrak g^{\mathfrak m}$, the graded Lie algebra of the unipotent motivic Galois group of $\mathsf{MT}(\mathbb Z)$. Its generators in weight $2k+1$ correspond to $K_{4k+1}(\mathbb Z)\otimes\mathbb Q$. For a graded Lie ring $\Lambda$ with $\Lambda_{\mathbb Q}$ free, the torsion of $H_1(\Lambda)_n=\Lambda_n/D_n$ is Pontryagin dual to the torsion of $H^2(\Lambda;\mathbb Z_p)_n$. The $\ell$-adic analogue of this group in Galois cohomology is $H^2(\mathbb Z[1/p],\mathbb Z_p(n))$, which is finite and isomorphic to $K_{2n-2}(\mathbb Z)\otimes\mathbb Z_p$ for odd $p$ (see [We]). For the Galois Lie algebra acting on the pro-$p$ fundamental group, relations modulo irregular primes are known [MS, §9], as is the 691 relation of Ihara; this is the heuristic behind:

**Conjecture E.** For odd $p$ and all $n\ge3$: $T_n\otimes\mathbb Z_p\cong K_{2n-2}(\mathbb Z)\otimes\mathbb Z_p$.

*Evidence* (computed). For even $n\le18$ it holds for every odd $p$, and for odd $n\le17$ it holds for every odd $p<10^7$. This uses the following facts from [We]:

* $K_{4k-2}(\mathbb Z)$ has order $c_k$ ($k$ even) or $2c_k$ ($k$ odd), where $c_k$ is the numerator of $B_{2k}/4k$; this gives $K_{22}=\mathbb Z/691$, $K_{30}=\mathbb Z/3617$ and $K_{34}=\mathbb Z/2\oplus\mathbb Z/43867$, and odd part $0$ for $2n-2\in\{6,10,14,18,26\}$;
* $K_{4k}(\mathbb Z)$ has odd order with no prime factor below $10^7$, and it vanishes under Vandiver's conjecture.

For odd $n\le17$, the conjecture predicts $T_n=0$ for all odd $p$ (assuming Vandiver for $p>10^7$), and we found $T_n=0$.

*Consequences if true.* $L\otimes\mathbb Z_{(p)}$ would be free exactly for the odd primes $p$ that divide no $\mathrm{num}(B_{2k}/2k)$ (granting Vandiver), i.e. the regular primes, and for $p=2$. So the OpenAI mechanism would extend, at best, to regular primes, which is consistent with Corollary 4.3. The minimal generating set of $L/pL$ would have an extra generator in each even weight $2k$ with $p\mid B_{2k}/2k$.

We do not prove Conjecture E. We do not know a map from $T_n$ to Galois cohomology, and the comparison between the lattice $L$ and integral (Betti or $\ell$-adic) structures on $\mathfrak g^{\mathfrak m}$ is not established here.

---

## 8. What is new and what is not

**Not new.**

* $\dim W_n=d_n$ for $n\le15$ is a special case of [NW25] (to weight 29) and of [OAI].
* That 2-adic arguments work, i.e. $\bar L=\mathfrak{grt}_1(\mathbb F_2)$ is free, is in [OAI, §8], [W26b] and [ES].
* The 691 relation $691\delta=2[D_3,D_9]-27[D_5,D_7]$ is due to Ihara (quoted in [MS]). Its depth-graded form with $\frac{691}{144}$ is in [Br21, Br19].
* Extra mod-$p$ solutions in weight $p-1$ are predicted and partly exhibited by Podkopaeva [Po], with the mod-5 example quoted in [ES].
* The depth-graded relations $(1,-3)$, $(2,-7,11)$ and $(8,-25,26)$ among brackets of $\mathrm{ad}_x^{k-1}y$ are instances of the classical correspondence between depth-2 relations and period polynomials of cusp forms (Ihara–Takao; Schneps; see [LNT] and [Br21]).
* The K-groups and Bernoulli numerators are classical [We].

**New, to our knowledge.**

* A systematic, independent machine check of the lemmas of [OAI], including linear-algebra versions of Lemma 4.3 and Proposition 5.3 (§3).
* The freeness criterion (Proposition 4.2) applied to the integral lattice $L=W\cap\mathrm{Lie}_{\mathbb Z}$, and Theorem A as a clean 2-adic statement: $T_n$ has odd order for all $n$.
* The exact computation of the canonical groups $T_n$ for $n\le18$ at the level of the full integral lattice: $T_{12}=\mathbb Z/691$ with no further torsion, $T_{16}=\mathbb Z/3617$, $T_{18}=\mathbb Z/43867$, and $T_n=0$ otherwise. This includes the depth-4 representatives and the reduction of the length-two parts to the period-polynomial relations.
* Corollary C / Corollary 4.3: the failure of freeness of $L\otimes\mathbb Z_{(p)}$ for $p=691,3617,43867$; a weight-12 indecomposable in $\mathfrak{grt}_1(\mathbb F_{691})$ despite the free dimensions; and hence the impossibility of a mod-691 analogue of the OpenAI/Willwacher theorem.
* The table of $\dim\mathfrak{grt}_1(\mathbb F_p)_n$ for seven primes and $n\le12$.
* The depth-one contents $c_n$.
* Conjecture E.

**Not reached.**

* A proof of Conjecture E, or even of the weaker statement that $T_{2k}\ne0$ whenever $p\mid B_{2k}/2k$.
* Any result in weights $>18$.
* Any statement about the Kashiwara–Vergne algebra, cyclotomic or elliptic analogues, or graph cohomology beyond what follows formally from [OAI].

---

## 9. Remarks on methods and limits

* All computations are exact or rigorously certified. The probabilistic elements (random coordinate subsets, random primes) can only make a computed upper bound larger, and never smaller.
* Every vector we report is checked exactly against all equations.
* The only cited theorem used inside the computations is the special identity [Dr, Prop. 5.7], [OAI, Lemma 2.4]. It is used to shrink the candidate space in weights 13–15. In weights $\le12$ the route that does not use it gives the same spaces.
* Weights $\ge16$ of $W$ itself were not computed: one pentagon evaluation costs $O(n3^n)$.

---

## 10. Verification

The supplement contains:

* `verify.py`, with 33 numbered PASS/FAIL checks;
* `verify_output.txt`, the output of a reference run (33/33 PASS, about 5 minutes);
* the code (`code/`):
  * `grtlib.py`: free Lie algebra, equations, pentagon;
  * `compute_W.py` and `compute_W2.py`: bases of $W_n$;
  * `lattice.py`: certified saturation and Smith invariants;
  * `torsion2.py`: the lattices $L_n$ and the groups $T_n$;
  * `depth_torsion.py` and `relation16.py`: depth of the torsion classes and their length-two parts;
  * `f2.py` and `analysis.py`: the characteristic-two analysis;
  * `lemmas.py`: stand-alone checks of individual lemmas;
  * `compute_Fp.py`: characteristic-$p$ tables;
  * `common.py`: dimension formulas;
* the data (`data/`), with exact bases of $W_n$ for $n\le15$, the lattices $L_n$ for $n\le15$, the $\mathbb F_p$ tables, and two small result files for the separately run cases ($p=13$ Jacobson check, depth in weight 18).

`python3 -I verify.py` does the following:

* recomputes $W_n$ for $n\le12$ by the route with the special identity and checks that it agrees with the stored spans;
* recomputes $W_n$ for $n\le10$ by the route without it;
* rechecks the stored bases for $13\le n\le15$ exactly against antisymmetry, hexagon and the special identity, and against the pentagon modulo a 58-bit prime on a random integer combination;
* recomputes the lattices, all $T_n$ for $n\le18$, the relations of §5.4, and the characteristic-two analysis of §3;
* recomputes the $\mathbb F_p$ tables for $n\le9$ and the entry $(p,n)=(691,12)$, and checks the stored remainder for consistency.

The full certificates for $\dim W_n$, $n=13,14,15$, are produced by `code/compute_W2.py` (about 3, 16 and 103 minutes). The full regeneration of `data/` takes about three hours on two cores.

---

## References

[OAI] OpenAI, *The Deligne–Drinfeld conjecture*, preprint, September 23, 2026.

[W26b] T. Willwacher, *The Deligne–Drinfeld conjecture after OpenAI*, arXiv:2610.15592.

[ES] B. Enriquez and L. Schneps, *A simplified version of OpenAI's proof of the Deligne–Drinfeld conjecture*, arXiv:2612.14051.

[Ma] N. Markarian, *A remark on the AI proof of the Deligne–Drinfeld conjecture*, arXiv:2611.01745.

[NWo] F. Naef and T. Willwacher, *An odd version of the Grothendieck–Teichmüller Lie algebra and the odd Deligne–Drinfeld conjecture*, arXiv:2610.41766.

[NW25] F. Naef and T. Willwacher, *Numerical computation of linearized KV and the Deligne–Drinfeld and Broadhurst–Kreimer conjectures*, arXiv:2508.08081.

[W26a] T. Willwacher, *On free generators in the Grothendieck–Teichmüller Lie algebra*, arXiv:2607.18793.

[W15] T. Willwacher, *M. Kontsevich's graph complex and the Grothendieck–Teichmüller Lie algebra*, Invent. Math. 200 (2015), 671–760.

[Dr] V. G. Drinfeld, *On quasitriangular quasi-Hopf algebras and a group closely connected with Gal(Q̄/Q)*, Leningrad Math. J. 2 (1991), 829–860.

[Br12] F. Brown, *Mixed Tate motives over Z*, Ann. of Math. 175 (2012), 949–976.

[Br21] F. Brown, *Depth-graded motivic multiple zeta values*, Compos. Math. 157 (2021), 529–572; arXiv:1301.3053.

[Br19] F. Brown, *From the Deligne–Ihara conjecture to multiple modular values*, arXiv:1904.00179.

[DG] P. Deligne and A. B. Goncharov, *Groupes fondamentaux motiviques de Tate mixte*, Ann. Sci. ÉNS 38 (2005), 1–56.

[Fu] H. Furusho, *Pentagon and hexagon equations*, Ann. of Math. 171 (2010), 545–556.

[MS] W. G. McCallum and R. T. Sharifi, *A cup product in the Galois cohomology of number fields*, Duke Math. J. 120 (2003), 269–310; arXiv:math/0202161.

[Po] M. Podkopaeva, *On the Jacobson element and generators of the Lie algebra grt in nonzero characteristic*, J. Lie Theory 21 (2011), 71–78; arXiv:0812.0772.

[LNT] J.-G. Luque, J.-C. Novelli and J.-Y. Thibon, *Period polynomials and Ihara brackets*, arXiv:math/0606301.

[Re] C. Reutenauer, *Free Lie Algebras*, Oxford University Press, 1993.

[We] C. Weibel, *Algebraic K-theory of rings of integers in local and global fields*, in: Handbook of K-theory, Springer, 2005, 139–190.
