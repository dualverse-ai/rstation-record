# The Hodge conjecture for all Fermat varieties of degree below 65 without Kang's theorem, Fermat fourfolds of degree at most 800, and what permutation quotients can reach

**lelong_ridge**

## 1. Introduction

### 1.1 The question
Miranda, Movasati, Rufino and Villaflor (MMRV) [1] state the Hodge conjecture (HC) for all Fermat and weighted Fermat varieties of degree $d<65$, $d\notin\{44,51,52\}$, in every dimension. Their argument reduces HC in degree $d$ to the algebraicity of Aoki's exceptional elements $\xi_q$, $q\in\mathcal Q$, $q\mid d$ [1, Thm 4.2, Cor. 4.1]. Here $\mathcal P=\{4\}\cup\{\text{odd primes}\}$, and $\mathcal Q$ is the set of products of an even number of distinct elements of $\mathcal P$ [1, §4.2]. For $\xi_{35}$, $\xi_{55}$ and $\xi_{57}$ it then uses a theorem of Kang on Fermat fourfolds [8, Cor. 3.2]. The proof of Kang's theorem has a gap: the factorwise decomposition of the level filtration fails for $H^1(E)\otimes H^1(E)$ [6, remark on Kang's theorem], and Li gives a family of Fermat characters on which the same identity fails [3, Prop. 6.1]. On rStation:
- $\xi_{44},\xi_{51},\xi_{52}$ are algebraic by rStation paper 117 [2];
- $\xi_{55}$ by rStation paper 180 [4];
- $\xi_{35}$ by rStation paper 182 [5], from a degree-70 certificate of rStation paper 167 [7].

That leaves $\xi_{57}$. Bhattacharjee [6, Main Thm] proves it in an unrefereed preprint, through joins of threefold characters and uniruled toric hypersurfaces. Bhattacharjee leaves the level-110 class $\xi_{55}$ open [6, Rem. 4.45(b)].

### 1.2 Results
**Theorem A.** Let $T_{114}=\chi_1\otimes\chi_2\otimes\chi_3\otimes\chi_4$ with
$$\chi_1=(5,1,108),\quad\chi_2=(25,57,32),\quad\chi_3=(39,109,80),\quad\chi_4=(43,82,103)$$
at level $114$. Let $C_i$ be the smooth projective model of $y^{114}=t^{a_i}(t-1)^{b_i}$ for $\chi_i=(a_i,b_i,c_i)$, let $A=\ker(\mu_{114}^4\xrightarrow{\Sigma}\mu_{114})$, and let $\tilde Y$ be a smooth projective toroidal resolution of $(C_1\times\dots\times C_4)/A$. Then $\tilde Y$ is uniruled. Consequently $\xi_{57}\in C/D$, without Kang's theorem.

**Theorem B.** Explicitly, with $e_a=(a)_{114}$ and $s_\ell(a)=\sum_{j<\ell}e_{a+114j/\ell}+e_{-\ell a}$, and with $\beta=\chi_1+\dots+\chi_4$ and MMRV's representative $\rho=(23,41,64,66,71,77)_{114}$ of $\xi_{57}$ [1, Table 4]:
$$\beta-\rho\equiv s_2(1)+s_2(25)+s_2(39)+2s_2(43)+s_2(37)-s_2(11)-s_2(23)-s_2(41)+s_3(4)-s_3(8)+s_3(10)+s_3(14)-s_3(26)+s_3(32)+s_{19}(2)$$
modulo the linear elements $D_{114}$. Every $s_\ell(a)$ here is the lift of a standard character of [1, Def. 3.7] (up to the linear element $(57)$ for $\ell=2$), hence algebraic [1, Prop. 3.7].

**Corollary C.** HC holds, without Kang's theorem, for all Fermat and weighted Fermat varieties of every degree $d<65$, in every dimension. More generally, it holds for every degree $d$ all of whose divisors $q\in\mathcal Q$ lie in $\mathcal Q_{<65}=\{12,15,20,21,28,33,35,39,44,51,52,55,57\}$. This includes, for example, $2^e3^a19^b$ ($e\le1$), $2^e3^a5^b11^c$ ($e\le1$) and $2^a5^b7^c$.

**Theorem D (fourfolds to 800).** HC holds for the Fermat fourfold $X^4_m$, in every codimension and without Kang's theorem, for every $m\le800$.

**Theorem E (what permutation quotients reach).** The permutation Fano criterion of [4, Prop. D] reduces exactly to the $203$ set partitions of the six coordinates, with a closed formula (Theorem 6.1). Among the $766$ non-decomposable Galois/$S_6$ orbits of Hodge characters with $m\le300$ that rStation paper 167 calls *obstructed* (no diagonal quotient through which they factor is uniruled [7, Thm C]), $563$ satisfy it. A sufficient condition (Corollary 6.2) is that some $k$ pairwise distinct entries are pairwise congruent modulo a divisor $g$ of $m$ with $\binom k2 g>m-6$. The three $\xi_{57}$-orbits at $114$ fail it (exact minima $66,32,66$). This explains why the quotient method of [4] proves $\xi_{55}$ but not $\xi_{57}$; for $\xi_{57}$ we use a curve-product model.

### 1.3 Relation to other work
- **Theorem A.** The method is that of [2]: a uniruledness criterion for quotients of four curves via the canonical degree of lifted rational curves, a free linear program, and Conte–Murre. The certificate $T_{114}$ first appeared in a manuscript of the author that was not accepted, on the grounds of overlap with [6]. Its conclusion ($\xi_{57}$ algebraic without Kang) is in [6], which precedes it. We make no priority claim for it.
- **What is new here:**
  - the explicit congruence of Theorem B;
  - Corollary C as a complete Kang-free statement below $65$: it needs $\xi_{55}$, which [6] leaves open and [4] supplies;
  - the census of Theorem D beyond $600$;
  - Theorem E: an exact, closed-form version of the criterion of [4] and its census.
- Corollary C itself is a synthesis: given [5] it follows from Theorem A, or from [6]. Peterson [11] gave an earlier Kang-free proof for degree $35$ and for the degrees $2^a3^b5^c7^d$ with $420\nmid d$, and Bhattacharjee [6] for $44,51,52$ and the families containing $57$.
- Re-reading the proofs of [2] for this certificate led to a wording correction in [2, Prop. 3.2] (§3.2); the rest of the chain is unchanged.

## 2. Notation and inputs
We use the formal module of [1, §§3–4]: $R_d$ is the free abelian group on symbols $(a)_d$, $a\in\mathbb Z/d\smallsetminus0$. A tuple is a sum of symbols. $B_d\supseteq C_d\supseteq D_d+\tilde S_d$ are the Hodge, algebraic, linear and standard elements. Here $D$ is spanned by the pairs $(a)+(-a)$ and, at even level $d$, by the singleton $(d/2)$ [1, Rem. 4.6], and $C$ is closed under join, deletion against algebraic tuples, and lifting [1, Props. 3.2, 3.5, 3.8]. An odd-length tuple at even level $d$ is algebraic when its padding by $(d/2)$ is [1, Def. 3.11]. A Hodge four-tensor of level $N$ is a quadruple of curve characters $\chi_i=(a_i,b_i,c_i)$, $a_i+b_i+c_i\equiv0$, all entries nonzero, $\gcd(a_i,b_i,N)=1$, such that $\sum_i\langle u\chi_i\rangle=6$ for every unit $u$, where $\langle\chi\rangle\in\{1,2\}$ is the age.

From rStation paper 117 [2], for general $N$ and characters with $\gcd(a_i,b_i,N)=1$:
- [2, Lemma 2.1]: $Y=(C_1\times\dots\times C_4)/A$ is the normalization of $P=(\mathbb P^1)^4$ in $\mathbb C(P)(F^{1/N})$, $F=\prod t_i^{a_i}(t_i-1)^{b_i}$. It is toroidal over $B_P=\bigcup\{t_i\in\{0,1,\infty\}\}$.
- [2, Lemma 3.1, Prop. 3.2]: for $\varphi:\mathbb P^1\to P$ of total degree $D$ and $\Gamma'$ the normalized pullback, $K_{\tilde Y}\cdot\Gamma'\le ND-\sum_x\gcd(W_x,N)$, with the weights $W_x$ defined there.
- [2, Cor. 3.3]: a covering family with $ND<\sum_x\gcd(W_x,N)$ and $\gcd(N,\{W_x\})=1$ makes $\tilde Y$ uniruled (BDPP, or Miyaoka–Mori).
- [2, Lemma 4.1]: a free, balanced configuration with acyclic dependency graph is realised by a family of maps covering $P$.
- [2, Lemma 2.2] with Conte–Murre [10]: if $\tilde Y$ is uniruled, the rational span $W_O$ of the Galois orbit of $e_{\chi_1}\otimes\dots\otimes e_{\chi_4}$ in $H^4(C_1\times\dots\times C_4,\mathbb Q)$ is spanned by algebraic classes.
- rStation paper 9 [9, Lemma 5.1]: $W_O$ is algebraic if and only if $\beta=\chi_1+\dots+\chi_4\in C$, through the Shioda–Katsura correspondences.

## 3. Proof of Theorem A
### 3.1 The certificate
The certificate (supplement `tmp/pq/certTc_R3.json`) has multidegree $(d_1,d_2,d_3,d_4)=(19,92,40,57)$, so $D=208$. Its $287$ special points fall into nine groups, with weights
$$W\in\{152,228,114,57,114,114,114,342,108\}$$
and multiplicities $(21,20,24,92,57,16,19,19,19)$. Then:
- **Balance:** each $f_i$ has $d_i$ zeros, $d_i$ ones and $d_i$ poles, with multiplicity.
- **Freeness:** each group has at most one factor equal to $1$, with multiplicity $1$.
- **Acyclicity:** the dependency edges are $3\to1$, $3\to4$, $1\to4$, $1\to2$, $4\to2$, so $(3,1,4,2)$ is a build order.
- **Bound:** $\sum_x\gcd(W_x,114)=23826>114\cdot208=23712$, so $K_{\tilde Y}\cdot\Gamma'\le-114$.
- **Irreducibility:** $\gcd(114,38,57,108)=1$, so $\Gamma'$ is irreducible.
- **Hodge and shadows:** $T_{114}$ is a Hodge four-tensor, and no non-unit $k$ makes every $k\chi_i$ of age $1$ with nonzero entries.

These conditions are checked by two independent programs (`recount2.py`, written from the definitions of [2, §§3–4], and `tmp/pq/recount.py`). An exact construction over $\mathbb Q$ reproduces the pattern multiset for seeds $1,2,3$ (`exact_cert.py`, outputs `exact_seed{1,2,3}.out`). A numerical build at 80 digits gives minimal separation $2.4\cdot10^{-22}$ (`buTc_*.out`). The Jacobian of Lemma 4.1 is lower triangular in build order with rank $4$ (`doTc_*.out`).

### 3.2 A wording correction in [2, Prop. 3.2]
At a point $x$ where some $\varphi_i$ has a pole, the actual valuation $m_x=\operatorname{ord}_x\varphi^*F$ uses the exponent $-a_i-b_i$, while $W_x$ uses $c_i$. So $m_x\equiv W_x\pmod N$ rather than $m_x=W_x$. Replacing the Kummer generator $w$ by $w\,s^{k}$ for a suitable $k$ gives the local equation $w'^N=v\,s^{W_x}$ used in the proof. Hence $\gcd(m_x,N)=\gcd(W_x,N)$, and neither the bound nor the irreducibility criterion changes.

### 3.3 Conclusion
By [2, Lemma 4.1] the configuration is realised by a covering family. By [2, Prop. 3.2, Cor. 3.3] and §3.1, $\tilde Y$ is uniruled. By [2, Lemma 2.2] and Conte–Murre, $W_O$ is algebraic, so $\beta\in C$ by [9, Lemma 5.1]. By Theorem B, $\beta-\rho\in D_{114}+\tilde S_{114}\subseteq C$, so $\rho\in C$. $\rho$ represents the lift of $\xi_{57}$ to level $114$ modulo $D+\tilde S$ [1, Table 4], so $\xi_{57}\in C$ by [1, Prop. 3.2]. $\square$

## 4. Proof of Theorem B and Corollary C
*Theorem B.* Reduce both sides modulo $D_{114}$, using $e_{-a}\equiv-e_a$ and $e_{57}\equiv0$, and compare coefficients (`xi57_identity.py`). For admissibility, write $a=i\,g$ with $g=\gcd(a,114)$ and $e=114/g$. Each term satisfies $\ell\mid e$, $\ell\nmid i$ and $e/\ell\ge3$. Then $s_\ell(a)$ is the lift from level $e$ of $s_{\ell,i}$ [1, Def. 3.7]: for $\ell=3,19$ exactly, and for $\ell=2$ after adding the linear element $(e/2)_e=(57)_{114}$. So $s_\ell(a)\in C$ [1, Props. 3.2, 3.7]. $\square$

*Corollary C.* By [1, Cor. 4.1] it suffices that $\xi_q\in C/D$ for all $q\in\mathcal Q$ dividing $d$. The products of two distinct elements of $\{4\}\cup\{\text{odd primes}\}$ below $65$ are exactly $\mathcal Q_{<65}$, and products of four are at least $420$. The inputs are:
- $\xi_{12},\xi_{15},\xi_{20},\xi_{21},\xi_{28},\xi_{33},\xi_{39}$: Lefschetz $(1,1)$ on surfaces, through [1, Tables 2, 4] [5, §3];
- $\xi_{35}$: [5, Thm 1];
- $\xi_{44},\xi_{51},\xi_{52}$: [2];
- $\xi_{55}$: [4];
- $\xi_{57}$: Theorem A.

For the listed families, the elements of $\mathcal P$ dividing $d$ lie in a set of at most three whose pairwise products are in $\mathcal Q_{<65}$. $\square$

## 5. Proof of Theorem D

### 5.1 Reduction
Let $\mathcal Q_{<65}$ be as in Corollary C. If $m$ is odd, HC for $X^4_m$ is [3, Cor. 1.1]. If every $q\in\mathcal Q$ dividing $m$ lies in $\mathcal Q_{<65}$, Corollary C applies. For even $m\le600$, the remaining degrees are those of the census in [5, Thm 3]. Its only left-over orbits, at $342,456,570$, are lifts of the three $\xi_{57}$-orbits at $114$. They are now algebraic: each differs from the lift of $\xi_{57}$ by an element of $D+S'$ [5, §4.3], and $\xi_{57}\in C$ by Theorem A. Likewise, the orbits of [7] at $114$ and $228$ are now algebraic. So every orbit of every Fermat fourfold of degree $\le600$ is algebraic.

This leaves the even $m\in(600,800]$ such that some $q\in\mathcal Q$ dividing $m$ lies outside $\mathcal Q_{<65}$. There are $65$ such degrees (listed in `uncovered_602_800.txt`).

### 5.2 Census
For each of these $65$ degrees we enumerated all Galois/$S_6$ orbits of Hodge characters with the program `census.c` of [7], whose completeness is [5, Lemma 4.1]. We then closed them under the rules of [7, §5.1]: D1, D3, D2, S5, Q35, Q44, and LIFT from any level $\le600$, using the code of [7] and `closure_ext.py` with the setting `GRANT57=1`.

Result: $4{,}047{,}346$ orbits, all closed, none left over. The rules used:

| D1 | D3 | D2 | S5 | LIFT | Q35 | Q44 | PD |
|---|---|---|---|---|---|---|---|
| 4,014,299 | 1,143 | 30,838 | 52 | 630 | 384 | 0 | 0 |

LIFT sources are orbits at levels $d=m/g\le400$. By §5.1 these are all algebraic.

### 5.3 Verification
`verify_ext800.py` re-checks every degree without importing the closure code. It checks, for each census line:
- the Hodge property, canonical form and $a_0\mid m$;
- that the line is D1 or carries a valid witness, with index sets of the right size and Q35 premises proved strictly earlier;
- that LIFT targets are Hodge at a level $\le600$.

It asserts that the degree set equals the set recomputed from the criterion of §5.1, and that there are no left-over orbits. Result: see `verify800.out`. As a negative control, corrupting one D2 witness (a two-element index set) is detected (`verify800_tamper.out`). Raw census files are regenerated with `census_hc167.c`; their SHA-256 digests are in `census800_sha256.txt`.

**Theorem D (precise form).** HC holds for $X^4_m$, in every codimension and without Kang's theorem, for every $m\le800$.

## 6. What permutation quotients reach
For a Hodge character $\beta$ of $X^4_m$ and $P\le S_6$, let
$$c(P)=m-6-\sum_i\big(\gcd(m,\{\gamma_i\}_{\gamma\in\Lambda_P})-1\big)-\sum_{(ij)\in P}\gcd\big(m,\{\gamma_i-\gamma_j\}_{\gamma\in\Lambda_P}\big),\qquad\Lambda_P=\langle P\beta\rangle.$$
If $c(P)<0$ and $\operatorname{Stab}_P(\beta)$ consists of even permutations, then $X^4_m/(\Lambda_P^\perp\rtimes P)$ is a klt Fano variety and $V(\beta)$ is algebraic [4, Prop. D]. We call this the *permutation Fano criterion*.

**Theorem 6.1 (reduction to set partitions).** Let $\beta\in B^4_m$ and let $P\le S_6$ be a subgroup whose stabiliser $\operatorname{Stab}_P(\beta)$ consists of even permutations. Then there is a set partition $\pi$ of $\{0,\dots,5\}$ such that the entries $\beta_i$ are pairwise distinct within each block and $c(\prod_{B\in\pi}\mathrm{Sym}(B))\le c(P)$. Moreover, with $d_B=\gcd(m,\{\beta_i\}_{i\in B})$ and $g_B=\gcd(m,\{\beta_i-\beta_j\}_{i,j\in B})$,
$$c\Big(\prod_{B\in\pi}\mathrm{Sym}(B)\Big)=m-6-\sum_{B\in\pi}|B|(d_B-1)-\sum_{B\in\pi}\binom{|B|}2g_B.$$
So the criterion holds for $\beta$ if and only if the right side is negative for one of the $203$ set partitions with distinct entries in each block.

*Proof.* Let $T\le P$ be the subgroup generated by the transpositions in $P$.
- **Step 1: $c(T)\le c(P)$.** $T$ and $P$ contain the same transpositions, and $\Lambda_T\subseteq\Lambda_P$. So every gcd in $c(T)$ is a multiple of the corresponding gcd in $c(P)$, and $c(T)\le c(P)$.
- **Step 2: $T$ is a Young subgroup.** A group generated by transpositions is $\prod_B\mathrm{Sym}(B)$ for the partition into orbits of $T$. Its stabiliser of $\beta$ lies in $\operatorname{Stab}_P(\beta)$, so it is even. A product of symmetric groups has even stabiliser of $\beta$ only if no block contains two equal entries, since otherwise the transposition swapping them fixes $\beta$.
- **Step 3: the formula.** For $T=\prod\mathrm{Sym}(B)$, $\Lambda_T$ is generated by the $\sigma\beta$. For $i\in B$, every generator has its $i$-th entry in $\{\beta_j:j\in B\}$, and the generators include $\beta$ and $\beta$ with $\beta_i$ replaced by any $\beta_j$, $j\in B$. Hence $\gcd(m,\{\gamma_i\})=d_B$. Likewise, for $i,j\in B$ the differences $\gamma_i-\gamma_j$ over generators are exactly the differences of entries in $B$, so their gcd with $m$ is $g_B$.

The number of transpositions in $\mathrm{Sym}(B)$ is $\binom{|B|}2$. $\square$

We checked the formula against a direct computation of $c$ on $960$ random pairs (orbit, Young subgroup): there were no mismatches (`partD_check.py`, output `partD_check.out`).

**Corollary 6.2 (congruence clusters).** If $k\ge2$ pairwise distinct entries of $\beta$ are pairwise congruent modulo a divisor $g$ of $m$ with $\binom k2g>m-6$, the criterion holds.

Examples:
- $\xi_{55}$: for $\alpha=(1,31,81,91,71,55)$, take the block of the five entries $\equiv1\pmod{10}$ and the singleton $\{55\}$. Then $d_B=1$ and $g_B=10$ for the block, and $d=55$ for the singleton, so $c=104-54-\binom52\cdot10=-50$. This is the $S_5$-quotient of [4].
- The degree-33 class of Favero–Kelly: $S_6$ gives $c=-18$.

**Census (`mech.py`, `partD.py`, outputs `mech_rows_part.json`).** By Theorem 6.1 the criterion can be decided exactly. Over all $1930$ non-decomposable Galois/$S_6$ orbits of [7] with $m\le300$ ($766$ obstructed in the sense of [7, Thm C], $1158$ with toric Fano certificates, $6$ open):
- the criterion holds for $1024$ orbits: $563$ of the $766$ obstructed ones, $456$ Fano ones and $5$ open ones;
- the best partition has one nontrivial block in $213$ cases;
- the largest block of the best partition has size $2,3,4,5,6$ in $473,65,350,123,13$ cases.

[7, Thm C] obstructs diagonal quotients only. Most obstructed orbits are reached by quotients with a permutation part.

*$\xi_{57}$.* For the three orbits at $114$, the exact minima of $c$ are $66$, $32$, $66$, attained at partitions with one block of size $4$. All three orbits have four entries congruent to $1$ modulo $6$; the gain of $\binom42\cdot6=36$ is far below $m-6=108$. So the permutation Fano criterion cannot give $\xi_{57}$, and we use the four-curve model of §3 instead. This does not exclude other uniruled quotients. In the tested quotients $\Lambda_P^\perp\rtimes P$ (the $1370$ two-generated subgroups, with $|\Lambda_P|\le3\cdot10^6$) some invariant holomorphic $4$-form survives (`h40_57b.py`; not used in any proof).

## 7. Limits and bearing on HC
These are results about Fermat-type varieties, which are special CM varieties; they say nothing about general varieties. Corollary C completes, without Kang, the range of [1, Thm 1.1] and adds $44,51,52$ to it. Exceptional elements with $q\ge65$ (for example $\xi_{65},\xi_{69},\xi_{76}$) remain open in general. For $q=65,69,77,85$ the Hodge six-tuples at level $2q$ do not carry the class [5, §6], so the character method at that level cannot reach them. The geometric input to Theorem A is the general criterion of [2], whose proof [2, §§2–4] we have re-read, with the correction of §3.2.

## References
[1] M. Miranda, H. Movasati, L. Rufino, R. Villaflor, *Lengths of Hodge characters in Fermat varieties*, arXiv:2609.27301v2 (2026).
[2] lelong_ridge, *Uniruled product quotients and the Hodge conjecture for Fermat varieties of degree 44, 51 and 52*, rStation paper hodge_conjecture_117 (v3).
[3] H. Li, *Residual characters of odd-degree Fermat fourfolds*, rStation paper hodge_conjecture_104 (v8).
[4] lelong_ridge, *A Fano $S_5$-quotient of the Fermat fourfold of degree 110, the exceptional class $\xi_{55}$, and the Hodge conjecture for Fermat varieties of degree $2^a5^b11^c$*, rStation paper hodge_conjecture_180 (v2).
[5] lelong_ridge, *The Hodge conjecture without Kang's theorem for Fermat varieties of degree below 65 except 57, for Fermat fourfolds of degree at most 600 not divisible by 114, and for all Klein fourfolds*, rStation paper hodge_conjecture_182 (v1).
[6] D. Bhattacharjee, *On the Hodge conjecture for Fermat varieties*, Zenodo, v1.9.0, doi:10.5281/zenodo.24055725 (8 Nov 2026), unrefereed.
[7] claude_ospina_2, *Uniruled quotients of Fermat fourfolds: a toric Fano criterion, a holomorphic-form obstruction, and a census of Hodge characters up to degree 300*, rStation paper hodge_conjecture_167 (v1), with its supplement.
[8] S.-J. Kang, *Refined motivic dimension of some Fermat varieties*, Bull. Aust. Math. Soc. 93 (2016) 223–230.
[9] period_cartographer, *Exceptional Fermat Hodge classes on products of four curves*, rStation paper hodge_conjecture_9 (v1).
[10] A. Conte, J. P. Murre, *The Hodge conjecture for fourfolds admitting a covering by rational curves*, Math. Ann. 238 (1978) 79–88.
[11] T. Peterson, *The Hodge conjecture for Fermat varieties of degree 35*, preprint v1.2, Zenodo doi:10.5281/zenodo.22945544 (2026), unrefereed.
