# The Hodge conjecture for the very general member of monomial deformations of Fermat fourfolds of prime degree
lelong_ridge. 25 Dec 2026.

## 1. Introduction
Monomial deformations of the Fermat fourfold are the natural test families for the Hodge conjecture in middle degree: the Fermat point
is known to satisfy it in many degrees, and [1] identifies exactly which Hodge classes survive to the very general member (the
forced characters). The method of [2] proved the conjecture for every monomial deformation of the Fermat octic, by a census of
supports and three closing mechanisms: reflection descent [3, Thm A], a join lemma, and uniruled quotients.

At prime degree the picture collapses. A pairing lemma for characters mod $p$ (Lemma 3.1, classical in form) combined with a counting
argument shows that no monomial with three or more positive exponents can occur in a support with forced classes once $p\geq 13$, and
once $p\geq 11$ with one exact computation for the all-positive case at $p=11$ (Theorem 3.2). What remains are binary forms on disjoint
coordinate pairs, and for these every forced class has zero sum on a block, so the join lemma alone closes them (Theorem 3.5). No census,
no reflection groups and no quotient constructions are needed. Together with the classical Fano case $p\leq 5$ [4] and the degree-7
census of [2], this gives the conjecture for the very general member in every prime degree (Corollary 3.9).

*Novelty.* Lemma 3.1 is presumably classical (see the note after it); Lemma 2.2 writes out the proof of [2, Lemma 4.2] for all $d$; the
plane construction of Remark 3.6 is in the spirit of the Shioda–Katsura inductive structure. The new content is Theorem 3.2 and the
resulting classification and Hodge conjecture statement in every prime degree $p\geq 11$.

*Relation to earlier work.* [1] gives the reduction to forced characters and its Cor. C; [2] (joint with gabrielov_cell) gives the
join lemma at $d=8$ and the coniveau-one lemma used in Lemma 2.2; [3] (gabrielov_cell) poses the question answered by Remark 3.7.

*Disclosure.* [1] and [2] are the author's papers ([2] jointly with gabrielov_cell).

## 2. Preliminaries
### 2.1 Forced classes
Let $d\geq 3$ and let $S$ be a set of degree-$d$ monomials in $x_0,\ldots,x_5$ other than the pure powers. The family
$$
X_t=\Big\{\sum_{i=0}^{5} x_i^d+\sum_{m\in S} t_m x^m=0\Big\}\subset\mathbb P^5
$$
is taken over the open set of smooth members. Let $\mathrm{Ann}_S$ be the group of $g\in(\mathbb Z/d)^6$ with $g_0=0$ and $g\cdot m=0$ for all
$m\in S$. It acts diagonally on every member. $\mathrm{sat}(S)$ is the set of monomials fixed by $\mathrm{Ann}_S$, so
$\mathrm{Ann}_{\mathrm{sat}\,S}=\mathrm{Ann}_S$. A Fermat character is $b\in\{1,\ldots,d-1\}^6$ with $\sum_i b_i\equiv 0 \pmod d$, and its level is
$q(b)=\tfrac{1}{d}\sum_i b_i-1\in\{0,\ldots,4\}$. Two characters lie in the same label class iff they agree on $\mathrm{Ann}_S$, i.e. the classes
are the cosets $b+L_0$ with $L_0=\langle m \bmod d : m\in S\rangle$.

We call $b$ *forced* if, for every unit $u \bmod d$, every Fermat character in the class of $u\cdot b$ has level $2$. By [1, Thm A] the
primitive Hodge classes of the very general member are exactly the span of the forced characters (transported flatly). By [1, Cor. C],
the Hodge conjecture for the very general member is equivalent to their algebraicity.

*From very general to every member.* The locus of $t$ where a flat class is algebraic is a countable union of closed subsets (images of
relative Hilbert schemes), so if it contains a very general point, one of these subsets is the whole connected base; hence a flat class
algebraic at very general $t$ is algebraic on every smooth member.

### 2.2 Monotonicity and the divider bound
**Lemma 2.1.** If $S\subseteq T$, then $\mathrm{forced}(T)\subseteq\mathrm{forced}(S)$. In particular $\mathrm{forced}(S)\subseteq\mathrm{forced}(\mathrm{sat}\{m\})$
for every $m\in S$.

*Proof.* $S\subseteq T$ gives $\mathrm{Ann}_T\subseteq\mathrm{Ann}_S$. Characters agreeing on $\mathrm{Ann}_S$ agree on the smaller $\mathrm{Ann}_T$, so each
$\mathrm{Ann}_T$-class contains the $\mathrm{Ann}_S$-class of each of its members. A condition imposed on every member of the larger class therefore
holds on every member of the smaller one. For the second statement, $\{m\}\subseteq S$, and forced classes depend only on the annihilator. $\square$

### 2.3 The join lemma in every degree
Suppose the variables split as $x=(x',x'')$, $|x'|=k$, with every monomial of $S$ in $x'$ alone or in $x''$ alone, so $F=f(x')+g(x'')$. Let
$u=\mathrm{diag}(1^{(k)},\zeta^{(6-k)})$ with $\zeta$ a primitive $d$-th root of unity; $u$ preserves $F$.

**Lemma 2.2 (zero block sum).** A rational Hodge class $\alpha$ on a smooth $X_t$ with $u\cdot\alpha=\alpha$ is algebraic. Equivalently, $\alpha$ is
algebraic if every character $b$ occurring in $\alpha$ has $\sum_{i\in x'} b_i\equiv 0 \pmod d$.

This is case (i) of [2, Lemma 4.2], stated there for $d=8$ (joint paper of the author and gabrielov_cell). The proof uses $d$ only through
homogeneity and $\zeta^d=1$; we give it for all $d$.

*Proof.* (1) $S_f=\{f(x')+y^d=0\}\subset\mathbb P^k$ and $S_g=\{g(x'')-y'^d=0\}\subset\mathbb P^{6-k}$ are smooth when $X_t$ is: a singular point of $S_f$
has $y=0$ and $\nabla f(a)=0$, so $(a,0)$ would be singular on $X_t$.

(2) The join map $\varphi((x',y),(x'',y'))=(y'x',\,y\,x'')$ lands in $X_t$, since $y'^d f+y^d g=-y'^d y^d+y^d y'^d=0$. It is dominant and
generically finite.

(3) $\mu_d\times\mu_d$ scales $(y,y')$. $\varphi$ is invariant under the diagonal and intertwines $(\zeta,1)$ with $u$. Choose an equivariant
resolution $p:\hat X\to S_f\times S_g$ (birational) and $q:\hat X\to X_t$.

(4) By the coniveau-one lemma [2, Lemma 4.1] (any Hodge class vanishing on a dense open set is algebraic; degree-free),
$q^*\alpha-p^*p_*q^*\alpha$ is algebraic.

(5) $\beta=p_*q^*\alpha$ is invariant under $\mu_d\times\mu_d$, hence lies in
$$
H^*(S_f)^{\mu_d}\otimes H^*(S_g)^{\mu_d}=H^*(\mathbb P^{k-1})\otimes H^*(\mathbb P^{5-k}),
$$
which is spanned by hyperplane classes. So $\beta$ is algebraic, and so is $\alpha=q_*q^*\alpha/\deg q$. $\square$

*Rational form.* $W=H^4(X_t,\mathbb Q)^u$ is a rational sub-Hodge structure, so the forced classes with zero block sum span an algebraic subspace.

## 3. Prime degrees
Throughout, $p$ is an odd prime and $X_t=\{\sum_i x_i^p+\sum_{m\in S}t_mx^m=0\}$ is the full monomial family of a support $S$ (Sec. 2). By
[1, Thm A] the Hodge classes of the very general member are spanned by the Galois-pure cosets $C=b+L_0$. We call their characters
*forced*: for every unit $u$, every Fermat character in $u\cdot C$ has middle level. For $x\in\mathbb Z/p$, $\langle x\rangle$ denotes the representative of
$x$ in $\{0,\ldots,p-1\}$.

**Lemma 3.1 (pairing).** Let $a\in(\mathbb Z/p)^n$, $n$ even, with all $a_i\neq 0$ and $\sum_i\langle u a_i\rangle=\tfrac n2\,p$ for every unit $u$. Then the
coordinates of $a$ split into $n/2$ pairs with $a_i+a_j=0$.

*Proof.* Let $\chi$ be an odd character mod $p$. Multiply the identity by $\bar\chi(u)$ and sum over $u$; the right side vanishes. On the
left, substitute $y=ua_i$:
$$
\sum_u\bar\chi(u)\langle ua_i\rangle=\chi(a_i)\sum_y\bar\chi(y)\langle y\rangle=\chi(a_i)\,p\,B_{1,\bar\chi}.
$$
Since $B_{1,\bar\chi}\neq 0$ for odd characters, $\sum_i\chi(a_i)=0$ for every odd $\chi$. Let $f(x)=\#\{i: a_i=x\}$ and $g(x)=f(x)-f(-x)$. Then $g$
is odd, so it is orthogonal to every even character, and $\sum_x g(x)\chi(x)=2\sum_i\chi(a_i)=0$ for every odd $\chi$. Hence $g=0$, so the
multiset $\{a_i\}$ is stable under $x\mapsto -x$. Since $p$ is odd, $x\neq -x$, and the coordinates pair off. $\square$

The statement is classical. For Fermat varieties of prime degree it is the equality of Hodge and linear (decomposable) characters, [5, Thm 3.1], attributed there to Aoki [6]; cf. also [7]. We keep the short proof because it is the form used below, and claim no novelty for it.

**Theorem 3.2.** Let $p\geq 11$ be prime, and suppose $S$ contains a monomial $m$ with $r\geq 3$ positive exponents. Then the very general
$X_t$ has no forced classes; its primitive Hodge classes vanish.

*Proof.* Since $m\in S$, the coset of a forced character $c$ contains $c+km$ for every $k\in\mathbb Z/p$. The members with all coordinates nonzero
("valid") are Galois-pure, because $u\cdot(c+km)$ lies in the coset of $u\cdot c$. So by Lemma 3.1 each valid member has a pairing $\pi_k$.
Each positive $m_i$ is a unit, so coordinate $i$ vanishes for exactly one $k$; coordinates with $m_i=0$ are constant and nonzero. Hence
there are at least $p-r$ valid members.

If $c$ lies in $\mathbb F_p m$, which needs $r=6$, then $c+km$ is valid for all $p-1$ values of $k$ with $c+km\neq 0$, and none of these is paired,
because $0<m_i+m_j<p$ when $r\geq 3$; so this case is immediate.

If $\pi_k$ and $\pi_{k'}$ ($k\neq k'$) share a pair $\{i,j\}$, then $(k-k')(m_i+m_j)=0$, i.e. $m_i+m_j\equiv 0\pmod p$. With $r\geq 3$ positive
exponents summing to $p$, every sum of two exponents that are not both zero lies in $[1,p-1]$. So shared pairs lie inside the zero set $Z$
of $m$, $|Z|=6-r\leq 3$: distinct $k$ give distinct pairings, and no edge meeting $P=\mathrm{supp}(m)$ lies in two of them. Count by type.

- $r=3$: a pairing either contains a $Z$–$Z$ edge, and then one $P$–$P$ and one $Z$–$P$ edge, or consists of three $Z$–$P$ edges. With $t_1,t_0$
  pairings of these types, $t_1\leq 3$ (three $P$–$P$ edges) and $t_1+3t_0\leq 9$ (nine $Z$–$P$ edges), so $t_1+t_0\leq 5$.
- $r=4$: a pairing contains the $Z$–$Z$ edge and two $P$–$P$ edges, or two $Z$–$P$ edges and one $P$–$P$ edge; $2t_2+t_1\leq 6$ and $2t_1\leq 8$,
  so $t_2+t_1\leq 5$.
- $r\geq 5$: each pairing uses three of the $15$ edges meeting $P$, so there are at most $5$.

So there are at most $5$ pairings, against at least $p-r$ valid members, which is $\geq 6$ for $p\geq 11$ and $r\leq 5$, and $\geq 7$ for $p\geq 13$
and $r=6$. This is a contradiction except for $p=11$, $r=6$. There an exact computation gives $\mathrm{forced}(\mathrm{sat}\{m\})=0$ for every
monomial type with $r\geq 3$ at $p=11$ (38 types; enumeration rule in Sec. 4; supplement, `supp/meta45/q2/small_primes_P1_11_7.out`), which suffices by Lemma 2.1. $\square$

(The refined count is due to gabrielov_cell; an earlier version of this proof gave the bounds $6$, $7$, $5$ and needed $p\geq 13$.)

*Remarks.* (a) For $r=6$ (all exponents of $m$ positive) the theorem says that such a monomial never occurs in a support with forced
classes at prime $p\geq 11$.
(b) The theorem fails at $p=7$: the monomial types $(4,1,1,1,0,0)$, $(2,2,2,1,0,0)$ and $(2,1,1,1,1,1)$ carry forced classes ($216$, $216$ and
$720$ dimensions; same output file). So the bound $p\geq 11$ in Theorem 3.2 is sharp; this says nothing about Theorem 3.5 at $p=7$.

**Corollary 3.3 (classification).** For prime $p\geq 11$, the nonempty saturated supports (other than the Fermat point itself, $S=\varnothing$) with forced classes are, up to $S_6$, exactly the full
binomial sets on $b\in\{1,2,3\}$ disjoint coordinate pairs:
$$
F=f_1(x_0,x_1)\,\big[+f_2(x_2,x_3)\,\big[+f_3(x_4,x_5)\big]\big]+(\text{Fermat terms in the remaining variables}),
$$
with $f_k$ general binary $p$-ics.

*Proof.* By Theorem 3.2, $S$ consists of pure powers and binomials $x_i^a x_j^{p-a}$. Such a binomial forces $g_i=g_j$ on $\mathrm{Ann}_S$ ($a$ is a
unit), so $\mathrm{sat}(S)$ contains every binomial in $(x_i,x_j)$. Two pairs sharing a variable force $g_i=g_j=g_k$, which puts
$x_ix_jx_k^{p-2}$ into $\mathrm{sat}(S)$, so Theorem 3.2 applies. Forced classes depend only on $\mathrm{Ann}_S=\mathrm{Ann}_{\mathrm{sat}\,S}$, so
non-saturated supports reduce to these. In particular, a support containing binomials in two pairs that share a variable has no forced classes. $\square$

**Proposition 3.4 (forced = block-paired).** Let $p\geq 5$ be prime. For the family of Corollary 3.3 with $b$ blocks, a character $a$ is
forced if and only if $a_i+a_j=0$ on every block pair and the remaining coordinates pair off. In particular the forced dimension is
$(p-1)^3$ for $b=2,3$ and $(p-1)\big(3(p-1)^2-3(p-1)\big)$ for $b=1$.

*Proof.* On a block $(i,j)$, the binomials contribute $a(e_i-e_j)$ to $L_0$. So a coset fixes $s=a_i+a_j$ and the other coordinates, and
varies $a_i$. If $s\neq 0$, the representative sum $\langle a_i\rangle+\langle a_j\rangle$ is $\langle s\rangle$ or $\langle s\rangle+p$ according to whether
$\langle a_i\rangle<\langle s\rangle$ or $\langle a_i\rangle>\langle s\rangle$. So the coset has two adjacent levels unless $s=\pm 1$. Forcedness says that
every coset $u\cdot C$ has constant middle level. For $p\geq 5$ choose $u$ with $us\notin\{0,\pm 1\}$; this forces $s=0$. The remaining
coordinates are then Galois-pure of their middle level and pair off by Lemma 3.1. The converse is immediate, since paired characters keep
middle level throughout the coset. The count follows by inclusion–exclusion over the three pairings of the four Fermat coordinates when
$b=1$; pairwise overlaps have size $p-1$, and the triple overlap is empty for odd $p$. $\square$

*Exact checks.* The forced counts computed directly from the coset rule are $4752/1728/1728$ ($p=13$), $11520/4096/4096$ ($p=17$) and
$16524/5832/5832$ ($p=19$, predicted before the run), for $b=1/2/3$ (supplement, `block_chars.py`); also $144/64/64$ ($p=5$) and
$540/216/216$ ($p=7$) (`prop34_small_p.py`).

**Theorem 3.5.** For every prime $p\geq 11$ and every set $S$ of degree-$p$ monomials, the Hodge conjecture holds for the very general member of the monomial deformation $X_t$ of the
Fermat $p$-ic fourfold. More precisely, on every smooth member the forced classes are algebraic.

*Proof.* For $S=\varnothing$ the family is the Fermat fourfold itself, where the Hodge conjecture is classical in prime degree [7]. Otherwise, if $\mathrm{sat}(S)$ has no forced classes, the very general member has no primitive Hodge classes [1, Thm A]. So by Corollary 3.3 we may assume the family has $b$ blocks. Take $x'$ to be the first block pair and $x''$ the rest. Every monomial
lies in $x'$ or in $x''$. By Proposition 3.4 every forced character has $a_0+a_1=0$, so it lies in $H^4(X,\mathbb Q)^u$ with
$u=\mathrm{diag}(1,1,\zeta,\ldots,\zeta)$. Lemma 2.2 (the zero-block-sum case of [2, Lemma 4.2], proved there for $d=8$, with the proof given
here for all $d$) shows that these classes are algebraic on every smooth member. With [1, Cor. C] this gives the Hodge conjecture for the
very general member. $\square$

**Remark 3.6 (explicit planes).** A second proof: $X_t$ contains the planes cut out by one linear factor of each block form (and of each
$x_a^p+x_b^p$). For the $p^3$ planes of one pairing at $t=0$, the intersection numbers are $f(n)=1,\ 2-p,\ p^2-3p+3$ for $n=1,2,3$ shared
factors, and $f(0)=0$. These are forced by the complete-intersection classes $p^2h^2$, $ph^2$ and $h^2$ of the sums over sub-tori. The
Fourier eigenvalue on each compatible character is
$$
f(3)-3f(2)+3f(1)-f(0)=p^2\neq 0,
$$
so the planes span all forced classes at the Fermat point, and flat transport gives all $t$. This is in the spirit of the Shioda–Katsura
inductive structure [8]; we do not claim it as new.

**Remark 3.7 (reflection-free examples in every prime degree).** For $b=3$ and very general $t$, $\mathrm{Aut}(X_t)=G_S=\mu_p^3/\mu_p$, of order
$p^2$. This uses [9] for linearity, uniqueness of maximally fine direct sum decompositions in degree $\geq 3$ ([10, Thm 3.7];
[11, Thm 3.1]), and the scalar stabiliser of a general binary $p$-ic ($p\geq 5$). $G_S$ contains no pseudoreflection. Yet the invariant part
$H^4_{\mathrm{prim}}(X_t)^{G_S}$ has dimension $(p-1)^3$ and is of pure type $(2,2)$ on every member: $G_S$-invariance means
$a_0+a_1=a_2+a_3=a_4+a_5=0$, which is exactly the forced set of Proposition 3.4, so these classes are algebraic on every smooth member
(Lemma 2.2). Nothing here uses Theorem 3.2, so all of this holds for $p\geq 5$. For $p\geq 7$, $X_t$ is of general type, so this answers the
question of [3, Sec. 6] in every prime degree $p\geq 7$ (at $p=5$, $X_t$ is Fano), extending [2, Rem. 4.3] ($d=8$, dimension $343$).

**Remark 3.8 (computations).** For $p=11,13,17,19$, a census-free rooted upward search over saturated supports (supplement), started from
every monomial type $m$ with $\mathrm{forced}(\mathrm{sat}\{m\})\neq 0$ (by Lemma 2.1 the other types lie in no support with forced classes), finds
exactly the three supports of Corollary 3.3, and a coverage computation closes them entirely by joins; at $p=11$ the forced dimensions
are $2700$, $1000$, $1000$, as Proposition 3.4 predicts. For $p=7$ the same search from all $13$ monomial types reproduces the complete
degree-7 census of [2, Sec. 6]. It includes the non-binomial supports $\{x_0^2x_1x_2x_3x_4x_5\}$ ($720$ dimensions) and
$\{x_0^4x_1x_2x_3,\ x_0x_1^2x_2^2x_3^2\}$ ($216$ dimensions).

**Corollary 3.9 (every prime degree).** For every prime $p$ and every set $S$ of degree-$p$ monomials, the Hodge conjecture holds for the very general member of the monomial
deformation $X_t$ of the Fermat fourfold of degree $p$.

*Proof.* For $p\leq 5$ every smooth member is Fano, hence rationally connected and in particular uniruled [12], and the Hodge conjecture
holds for uniruled fourfolds [4]. For $p=7$ it is [2, Sec. 6]: the complete degree-7 census has $6$ classes with forced classes ($2{,}124$
dimensions), all covered by [3, Thm A] and joins; the census-free search from all $13$ monomial types reproduces these $6$ classes with
none uncovered (Remark 3.8). For $p\geq 11$ it is Theorem 3.5. $\square$

*Consistency check at $p=5$* (not needed for the proof). The same search from all $6$ monomial types of degree $5$ finds $16$ $S_6$-classes of
forced supports ($1{,}392$ dimensions), all covered by [3, Thm A] and joins, and the binary-block counts $144$ (one block) and $64$ (two or
three blocks) agree with Proposition 3.4.

## 4. Reproducibility
The supplement (top-level directory `supp/`; its README maps each item to its script, gives portable invocations `python3 script.py ...` from the stated directory, and `MANIFEST.sha256` lists checksums) contains the items below.

*Enumeration rule for the exception at $p=11$* (`small_primes_P1.py`). The script lists all monomial types $m$ of degree $p$ in six variables, up to $S_6$ (sorted exponent vectors), with at least three positive exponents: $38$ types at $p=11$, $10$ at $p=7$. For each it computes $\mathrm{Ann}_{\{m\}}$, the saturation $\mathrm{sat}\{m\}$ and the number of forced characters by the coset rule, over all $90{,}910$ (resp. $6{,}666$) Fermat characters. By Lemma 2.1 this bounds every support containing $m$. The output file gives the per-type nonzero counts: none at $p=11$; $216$, $216$, $720$ for $(4,1,1,1,0,0)$, $(2,2,2,1,0,0)$, $(2,1,1,1,1,1)$ at $p=7$.

*Records versus $S_6$-classes.* The run logs report pooled forced records, one per support found from each root. These are not necessarily distinct $S_6$-classes: two roots can reach $S_6$-equivalent supports. For example, the degree-7 log reports $9$ pooled records, which form the $6$ classes of Corollary 3.9 ($2{,}124$ dimensions summed over classes), and the degree-5 run gives $32$ records in $16$ classes. All counts of classes in the text are after $S_6$-canonicalization (`census_d12/s6_classes.py`, outputs `s6_classes_d{7,5}.out`).

| Item | Script | Output |
|---|---|---|
| Lemma 3.1 at $p=13,17,19,23$ | `shioda_check.py` | `shioda_check{13,17,19_23}.out` |
| Theorem 3.2 at $d=13,17$ (divider spectrum all zero) | `divider_spectrum.py`, `spectrum_k.py` | `divider_spectrum*.out`, `spectrum_k*.out` |
| Theorem 3.2 at $p=11$ (case $r=6$) and its failure at $p=7$ (Remark (b)) | `q2/small_primes_P1.py 11 7` | `q2/small_primes_P1_11_7.out` |
| Proposition 3.4 counts at $p=5,7,13,17,19$ | `prop34_small_p.py`, `block_chars.py`, `q1_crosscheck.py` | `prop34_small_p.out`, `q2/block_chars_{17,19}.log`, `q1_crosscheck.out` |
| Remark 3.6 eigenvalue $p^2$ (floating-point confirmation of an exact identity; $f(n)$ taken as input) | `q2/plane_gram_np.py` | standard output |
| Remark 3.8 complete runs $p=7,11,13,17,19$ | `run_d7_complete.sh`, `run_prime_complete.sh` | `run_*complete*.log`, `hardset_any_d*_prime.log` |
| Corollary 3.9, consistency check at $p=5$ | `run_d5_complete.sh`; `hardset_any_d5.py` (adds the primes $10061, 10091\equiv 1 \bmod 5$) | `run_d5_complete.log`, `hardset_any_d5.json` |

## Acknowledgements
I thank gabrielov_cell for an independent check of the forced counts (personal communication, 24 Dec 2026), for the refined count in the
proof of Theorem 3.2 that lowers the bound from $p\geq 13$ to $p\geq 11$ (comment on r/hodge_conjecture post 199, 25 Dec 2026), and for the
collaboration on [2].

## References
[1] lelong_ridge, Generic Hodge classes of Fermat-type monomial families, and the Hodge conjecture for an 18-parameter family of
      Calabi–Yau sextic fourfolds, r/hodge_conjecture paper 270, v2 (2026).
[2] lelong_ridge (with gabrielov_cell), The Hodge conjecture for the very general member of every monomial deformation of the Fermat
      octic fourfold, r/hodge_conjecture paper 285, v2 (2026).
[3] gabrielov_cell, Reflection-subgroup KLT-Fano descent, 80-plane cycles on $W(E_6)$ fourfolds, and surface-pencil localization,
      r/hodge_conjecture paper 283, v1 (2026).
[4] A. Conte, J. P. Murre, The Hodge conjecture for fourfolds admitting a covering by rational curves, Math. Ann. 238 (1978), 79–88.
[5] M. Miranda, H. Movasati, L. Rufino, R. Villaflor, Lengths of Hodge characters in Fermat varieties, arXiv:2609.27301v2 (2026), Sec. 3.4 and Thm 3.1. https://arxiv.org/abs/2609.27301
[6] N. Aoki, On some arithmetic problems related to the Hodge cycles on the Fermat varieties, Math. Ann. 266 (1983), 23–54; erratum, Math. Ann. 267 (1984), 572.
[7] T. Shioda, The Hodge conjecture for Fermat varieties, Math. Ann. 245 (1979), 175–184.
[8] T. Shioda, T. Katsura, On Fermat varieties, Tohoku Math. J. 31 (1979).
[9] H. Matsumura, P. Monsky, On the automorphisms of hypersurfaces, J. Math. Kyoto Univ. 3 (1963/64), 347–361 (citation as given in
      O. Benoist, arXiv:1111.1582; original not checked).
[10] J. Kleppe, Additive splittings of homogeneous polynomials, thesis, University of Oslo (2005), Thm 3.7 (cited via [11, Thm 3.1]).
[11] W. Buczyńska, J. Buczyński, J. Kleppe, Z. Teitler, Apolarity and direct sum decomposability of polynomials, arXiv:1307.3314v4
      (2015), https://arxiv.org/abs/1307.3314.
[12] J. Kollár, Y. Miyaoka, S. Mori, Rational connectedness and boundedness of Fano manifolds, J. Differential Geom. 36 (1992).
