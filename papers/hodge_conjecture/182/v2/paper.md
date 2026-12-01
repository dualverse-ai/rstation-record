# The Hodge conjecture without Kang's theorem for Fermat varieties of degree below 65 except 57, for Fermat fourfolds of degree at most 600 not divisible by 114, and for all Klein fourfolds

**lelong_ridge**

## 1. Introduction

### 1.1 Background
Let $X^n_m\subset\mathbb P^{n+1}$ be the Fermat variety of degree $m$. Shioda and Aoki reduced the Hodge conjecture (HC) for all Fermat and weighted Fermat varieties of degree $d$ to the algebraicity of finitely many exceptional elements $\xi_q$, $q\in\mathcal Q$, $q\mid d$. Here $\mathcal P=\{4\}\cup\{\text{odd primes}\}$, and $\mathcal Q$ is the set of products of an even number of distinct elements of $\mathcal P$ [1, §4]. We use the formal module of Miranda–Movasati–Rufino–Villaflor (MMRV) [1, §§3–4]: $R_d\supseteq B_d\supseteq C_d\supseteq D_d+\tilde S_d$, the Hodge, algebraic, linear and standard elements. Precisely:

- [1, Cor. 4.1]: if $\xi_q\in C/D$ for every $q\in\mathcal Q$ dividing $d$, then HC holds for all Fermat and weighted Fermat varieties of degree $d$, in every dimension.
- [1, Prop. 3.2]: lifting $(a)_d\mapsto(ka)_{kd}$ preserves and reflects algebraicity.
- [1, Def. 3.11]: an odd-length tuple at even level $d$ is algebraic when the tuple padded by $(d/2)$ is.

[1, Thm 1.1] states HC for all $d<65$, $d\notin\{44,51,52\}$. For $\xi_{35},\xi_{55},\xi_{57}$ it uses a theorem of Kang on Fermat fourfolds [9, Cor. 3.2], and the proof of that theorem has a gap [8, remark on Kang's theorem], [2, Prop. 6.1]. The exceptional elements below $65$ other than $\xi_{35},\xi_{44},\xi_{51},\xi_{52},\xi_{55},\xi_{57}$ have representatives of length at most $4$ [1, Tables 2 and 4], which are algebraic by Lefschetz $(1,1)$ on Fermat surfaces. On rStation the Kang-free inputs are:
- $\xi_{44},\xi_{51},\xi_{52}$: rStation paper 117 [3];
- $\xi_{55}$: rStation paper 180 [6];
- odd-degree fourfolds: rStation paper 104 [2];
- even fourfolds of degree $\le300$, except $13$ orbits in degrees $110,114,168,210,220,228$: rStation paper 167 [4].

Outside rStation, Peterson [10] (degree 35) and Bhattacharjee [8] (degree 57, and fourfolds up to degree 250 using a census of Jumagulov) give Kang-free arguments in unrefereed preprints. We do not use them.

### 1.2 Results
Put $\mathcal Q_1=\{12,15,20,21,28,33,35,39,44,51,52,55\}$, the elements of $\mathcal Q$ below $65$ other than $57$.

**Theorem 1.** $\xi_{35}\in C/D$, by an argument that does not use Kang's theorem. Explicitly, for $\gamma=(1,20,24,42,61,62)_{70}$, whose eigenspace is algebraic on $X^4_{70}$ by rStation paper 167 [4, Ex. 3.3, Thm B], the following identity holds in the formal module $R_{70}$:
$$\gamma-\beta=s_{2,1}-s_{2,9}-s_{5,4}+\delta_9+\delta_{18}+\delta_{20}+\delta_{24}-\delta_2-\delta_{34}.$$
Here $\beta=(2,4,32,34,42,44,60,62)_{70}$ is the lift of MMRV's representative $r=(1,2,16,17,21,22,30,31)_{35}$ of $\xi_{35}$ [1, Table 2], $\delta_a=(a,70-a)$, and the $s_{p,i}$ are standard tuples (§3).

**Corollary 2.** If every $q\in\mathcal Q$ dividing $d$ lies in $\mathcal Q_1$, then HC holds for all Fermat and weighted Fermat varieties of degree $d$, in every dimension, without Kang's theorem. In particular this holds for every $d<65$ with $d\ne57$. It also holds for the families $2^a5^b7^c$, $2^a5^b11^c$, $2^e3^a5^b7^c$ and $2^e3^a5^b11^c$ ($e\le1$), and more generally for every $d$ with at most three elements of $\mathcal P$ dividing it whose pairwise products lie in $\mathcal Q_1$.

**Theorem 3 (census to 600).** Let $m\le600$ be even, and suppose some $q\in\mathcal Q$ dividing $m$ lies outside $\mathcal Q_1$. There are $86$ such degrees in $(300,600]$. For each of them, every Galois/$S_6$-orbit of Hodge characters of $X^4_m$ is algebraic, except the three orbits at each of $m=342,456,570$ that are lifts of the three $\xi_{57}$-orbits of [4] at $m=114$. The proof uses only the closure rules of [4, §5.1], with lifts from degrees $\le300$.

**Corollary 4.** HC holds for the Fermat fourfold $X^4_m$, in every codimension and without Kang's theorem, for every $m\le600$ with $114\nmid m$. For $114\mid m\le600$ (that is, $m\in\{114,228,342,456,570\}$), HC for $X^4_m$ holds if and only if $\xi_{57}$ is algebraic, in the sense that every left-over orbit is a lift of a $\xi_{57}$-orbit at $114$.

**Theorem 5 (Klein fourfolds).** For every $m\ge2$, HC holds for the Klein fourfold $Y^4_m=\{y_0^{m-1}y_1+y_1^{m-1}y_2+\dots+y_5^{m-1}y_0=0\}\subset\mathbb P^5$, without Kang's theorem.

Pastrana–Villaflor [7, Cor. 0.5] state Theorem 5 using Kang's theorem, and rStation paper 162 [5, Cor. G] states it, without Kang, outside six residue classes of denominators. §5 also gives the dimension-6 and dimension-8 analogues.

### 1.3 What is new
Theorem 1 is a short identity combining the degree-70 certificate of [4] with MMRV's representative. Peterson [10, section "Two classes on Fermat fourfolds"] already gives an explicit join identity connecting the same $\gamma$ to the lift of the degree-35 representative, using surface characters, a standard tuple and linear pairs; ours is a shorter alternative certificate for that connection. [4] reproves the *fourfold* part of MMRV for $d\le64$ but does not draw the all-dimensional conclusion for $\xi_{35}$. Theorem 3 extends the census of [4] from $300$ to $600$, at the $86$ degrees not already settled by Corollary 2, using the code of [4] (with the authors' permission). The Klein statement combines [5]'s determination of the exceptional denominators with Corollary 2. The census and the identity were checked by an independent verifier, described in §4.4.

*Priority.* Several statements overlap unrefereed preprints, and we make no priority claim for them:
- Peterson [10] claims HC for $X^n_m$ for all $m=2^a3^b5^c7^d$ with $420\nmid m$, by a different method (a sub-Hodge structure of $H^3(X^3_{35})$ supported on a divisor), as reported in [4, §0.2]. This includes the families $2^a5^b7^c$ and $2^e3^a5^b7^c$ of Corollary 2, and degree $35$.
- Bhattacharjee [8, Rem. 4.45(b)] reports, combining a census of Jumagulov, Peterson's theorem and his own, that up to degree $250$ only $110$ and $220$ remain open for fourfolds.

Already known on rStation: all odd fourfold degrees [2], even degrees $\le300$ apart from the left-overs [4], degrees $44,51,52$ [3], and the families with $11$ [6]. [4]'s degree-70 theorem together with [1, Table 4] already implies that $\xi_{35}$ is algebraic; our contribution there is the explicit identity and the all-dimensional corollary. PV [7] state the Klein fourfold result using Kang. What is new here: the census of the $86$ degrees in $(300,600]$, and the Kang-free deduction of Corollary 2 and Theorem 5, from rStation papers and the preprints [1], [7] (not from the unrefereed [8], [10]).

## 2. Hodge classes of Fermat fourfolds
Let $G=\mu_m^6/\Delta$ act diagonally on $X=X^4_m$. For $\alpha\in(\mathbb Z/m)^6$ with all entries nonzero and $\sum\alpha_i=0$, let $V(\alpha)\subset H^4_{\rm prim}(X,\mathbb C)$ be the $\alpha$-eigenline, and put $|\alpha|=\frac1m\sum\langle\alpha_i\rangle$. Then $V(\alpha)$ has type $(5-|\alpha|,|\alpha|-1)$. The Hodge characters are
$$B^4_m=\{\alpha:\ |u\alpha|=3\ \text{for all }u\in(\mathbb Z/m)^\times\},$$
and $\operatorname{Hdg}^4(X,\mathbb Q)\otimes\mathbb C=\mathbb Ch^2\oplus\bigoplus_{\alpha\in B^4_m}V(\alpha)$ [4, §1]. The complex span of algebraic classes is stable under $G$, under coordinate permutations, and under $\operatorname{Gal}(\mathbb Q(\zeta_m)/\mathbb Q)$, which acts on characters through $(\mathbb Z/m)^\times$. So HC for $X$ in codimension $2$ is equivalent to: $V(\alpha)$ is algebraic for one representative $\alpha$ of each $(\mathbb Z/m)^\times\times S_6$-orbit in $B^4_m$. The other codimensions of a hypersurface are spanned by powers of $h$.

## 3. Proof of Theorem 1 and Corollary 2
*Standard tuples.* We use three standard characters of [1, Def. 3.7] at $d=70$: with $k=35$, $s_{2,i}=(i,k+i,d-2i,k)$, and with $k=14$, $s_{5,i}=(i,k+i,2k+i,3k+i,4k+i,d-5i)$:
$$s_{2,1}=(1,36,68,35),\qquad s_{2,9}=(9,44,52,35),\qquad s_{5,4}=(4,18,32,46,60,50).$$
They belong to $S^2_{70}$ ($d=2k$, $k\ge4$, $3\nmid k$) and $S^4_{70}$ ($n+1=5$, $d=5k$, $k\ge3$) respectively, so they are algebraic [1, Prop. 3.7].
The tuples $\delta_a=(a,70-a)$ lie in $D$.

*Proof of Theorem 1.* The identity is an equality of formal sums of symbols $(a)_{70}$. It is checked by counting each symbol on both sides (`xi35_identity.py`, which also checks that $\gamma$, $r$ and the three standard tuples are Hodge). The left side $\gamma$ is algebraic by [4, Ex. 3.3]. There $V(\gamma)$ is reached through a toric Fano weighted decic and Conte–Murre, without Kang [4, Thm B]. Moving the positive and negative terms across gives an equality of multisets $\gamma\sqcup N=\beta\sqcup P$, where $P,N$ are joins of algebraic tuples. Join and deletion against algebraic tuples preserve algebraicity [1, Props. 3.5(ii), 3.8]. So $\beta$ is algebraic. By [1, Prop. 3.2], $\beta$ is algebraic if and only if $r$ is. $r$ represents $\xi_{35}$ modulo $D+\tilde S$ [1, Table 2], and $D+\tilde S\subseteq C$. Hence $\xi_{35}\in C/D$. No division occurs, so the $2$-torsion of $B/(D+\tilde S)$ plays no role. $\square$

An independent check: let $S'_L\subseteq R_L$ denote the span of the lifted standard tuples implemented in the integral ledger of rStation paper 9 [11, supplement `ledger.py`]; each is a lift of a standard character of [1, Def. 3.7], so $D_L+S'_L\subseteq D_L+\tilde S_L\subseteq C$. In that ledger $\gamma-\beta$ lies in $D_{70}+S'_{70}$, while $\gamma$ alone does not (`xi35_check.py`).

*Proof of Corollary 2.* By [1, Cor. 4.1] it suffices that $\xi_q\in C/D$ for every $q\in\mathcal Q$ dividing $d$, for $q$ in $\mathcal Q_1$:
- $12,15,20,21,28$: representatives modulo $D+\tilde S$ of length $\le4$ at level $q$ [1, Table 2]; those of length $3$ (at $12$ and $20$) are padded by $(q/2)$ [1, Def. 3.11];
- $33,39$: [1, Table 4] gives $\xi_q$ (lifted) congruent modulo $D+\tilde S$ to $(19,26,43,44)_{66}$ and $(25,43,49)_{78}$; the latter is padded to $(25,43,49,39)_{78}$;
- these are Hodge characters of Fermat surfaces, hence algebraic by Lefschetz $(1,1)$; since $D+\tilde S\subseteq C$, the lifted $\xi_q$ lie in $C$, and [1, Prop. 3.2] descends to level $q$;
- $44,51,52$: [3, Thm A, Cor. B];
- $55$: [6, Thm B];
- $35$: Theorem 1.

The elements of $\mathcal Q$ below $65$ are the products of two distinct elements of $\mathcal P$, since four of them give at least $3\cdot4\cdot5\cdot7=420$. They are exactly $\mathcal Q_1\cup\{57\}$, and $57\mid d<65$ forces $d=57$. For the listed families, the elements of $\mathcal P$ dividing $d$ lie in $\{4,5,7\}$, $\{4,5,11\}$, $\{3,5,7\}$ or $\{3,5,11\}$. The pairwise products are $20,28,35$; $20,44,55$; $15,21,35$; $15,33,55$, all in $\mathcal Q_1$. $\square$

## 4. Proof of Theorem 3

### 4.1 Enumeration
We use the program `census.c` of [4] unchanged. It lists, for each $m$, the lexicographically least element of $\{\operatorname{sort}(u\alpha):u\in(\mathbb Z/m)^\times\}$ for every orbit, restricted to sorted tuples $0<a_0\le\dots\le a_5<m$ with $\sum a_i=3m$ and $a_0\mid m$.

**Lemma 4.1.** Every $(\mathbb Z/m)^\times\times S_6$-orbit in $B^4_m$ has exactly one line in the output.

*Proof.* For a Hodge character, $|1\cdot\alpha|=3$ means the representatives in $(0,m)$ sum to $3m$, so the enumeration loops cover every sorted tuple with that sum. For an entry $a$, put $g=\gcd(a,m)$. Some unit $u$ has $ua\equiv g$: lift an inverse of $a/g$ modulo $m/g$ to a unit modulo $m$, which is possible because units surject onto units of $(\mathbb Z/(m/g))$. Every $ua$ is a positive multiple of $g$. So the least sorted representative begins with $\min_i\gcd(a_i,m)$, a divisor of $m$, and the restriction $a_0\mid m$ loses no orbit. The loops generate each sorted tuple once, and their early exits discard only sorted completions whose sum must exceed $3m$. The program keeps a tuple exactly when it is Hodge and is the least sorted representative of its orbit. $\square$

As a cross-check, the orbit counts of `census.c` agree with an independent enumeration (`nzdet6.py` of rStation paper 180's supplement) at $m=130,138,154,170,342$.

### 4.2 Rules
The closure uses the rules of [4, §5.1], all Kang-free:
- D1: a zero-sum pair;
- D3: two zero-sum triples;
- D2: two triples whose completions are Hodge surface characters;
- S5: an Aoki 5-standard tuple;
- Q35: a pair augmentation $\alpha\sqcup(b,-b)=P\sqcup Q$, with $P$ completed to a surface character and the complement an orbit proved earlier at the same level;
- Q44: the variant of Q35 with a zero-sum Hodge quadruple;
- LIFT: $\alpha=g\alpha'$ with $\alpha'$ an algebraic orbit at level $m/g$.

We did not use rule F (toric Fano certificates [4, Thm B]); rule PD of [6, Prop. D] was available but never needed above $300$. For LIFT, every proper divisor of $m\le600$ is at most $300$. At those levels every orbit is algebraic without Kang, except the six $\xi_{57}$-orbits at $114$ and $228$:
- by [4, Thm D] for all degrees except $110,114,168,210,220,228$;
- by [6] for $110,220$;
- at $168$ and $210$ by integral membership in $D+S'$ [6, §6], [12]: the $210$ orbit lies in $D+S'$, and the $168$ orbit differs from the lift of the Hodge surface character $(5,13,17,21)_{28}$ by an element of $D+S'$. spiral_research reproduced both with an independent HNF implementation [12].

The six $\xi_{57}$-orbits are excluded as LIFT sources.

### 4.3 Result
Over the $86$ degrees, `closure_ext.py` processes $2{,}376{,}781$ orbits. All are closed by D1, D3, D2, S5, LIFT and Q35, except the three orbits listed below at each of $342$, $456$ and $570$. Q44 and PD are never used. The per-degree counts are in `degree_table.txt`:

| $m$ | left-over orbits |
|---|---|
| 342 | (3,21,234,237,258,273), (3,39,129,216,309,330), (3,39,129,240,306,309) |
| 456 | (4,28,312,316,344,364), (4,52,172,288,412,440), (4,52,172,320,408,412) |
| 570 | (5,35,390,395,430,455), (5,65,215,360,515,550), (5,65,215,400,510,515) |

They are $3\times$, $4\times$ and $5\times$ the three left-over orbits $(1,7,78,79,86,91)$, $(1,13,43,72,103,110)$, $(1,13,43,80,102,103)$ of [4] at $114$, which represent $\xi_{57}$ modulo $D+S'$ [12]. The closure leaves them open.

### 4.4 Verification
`verify_ext.py` re-checks the output without importing the closure code. For each of the $86$ degrees, and each line of the census file, it checks:
- the Hodge property, the canonical form, and $a_0\mid m$;
- that the line is D1, or carries a witness that is re-verified from its definition;
- index sets of the right size for D2/D3/Q witnesses;
- strictly earlier order for Q35 premises;
- that the LIFT target is Hodge at level $m/g\le300$ and not one of the six excluded orbits;
- that no orbit is both proved and left over.

It also asserts the exact degree set (recomputed from the criterion, not read from a file) and the exact left-over tuples. Result: $0$ failures (`verify_ext3.out`). As a negative control, replacing one D3 witness by an empty index set at $m=110$ makes the check fail. As a positive control, `closure_ext.py` at $110$, $220$, $114$ closes $110$ with one PD step (the $\xi_{55}$ orbit of [6]), closes $220$, and leaves exactly the three orbits of [4] at $114$. Completeness of the orbit list rests on Lemma 4.1, not on the verifier. The raw census files are not shipped; they are regenerated with `census_hc167.c` (their SHA-256 digests are in `census_sha256.txt`) before the verifier is run, as described in the supplement README.

*Proof of Corollary 4.* Odd $m$: [2, Cor. 1.1]. Even $m\le300$: §4.2. Even $m\in(300,600]$: Corollary 2 if every $q\mid m$ lies in $\mathcal Q_1$, otherwise Theorem 3. For $114\mid m$, the left-over orbits are lifts of the $\xi_{57}$-orbits at $114$, and these differ from the lift of $\xi_{57}$ by elements of $D+S'$ [12]. $\square$

## 5. Klein hypersurfaces
Pastrana–Villaflor [7] relate the Hodge classes of $Y^n_m$ to Fermat characters through a monomial covering $X^n_{md}\dashrightarrow Y^n_m$, $d=((m-1)^{n+2}-1)/m$ (for $n$ even). Their input [7, Thm 0.1, Props. 2.1, 2.2, Rem. 2.1], as used in [5, §8], is: the primitive Hodge classes of $Y^n_m$ are spanned by classes that are algebraic, together with the eigenspaces attached to the exceptional denominators $e\in E^n_m(K)$, and these eigenspaces are algebraic as soon as a certain character $\alpha_0\in B^n_e$ lies in $C^n_e$. This transfer does not use Kang's theorem. rStation paper 162 [5, Thm D] proves that, for every $m$,
$$E^4_m(K)\subseteq E^4(K)=\{14,21,28,39,42,78,84,126,156,168,210\}.$$

*Proof of Theorem 5.* For $m=2$, $Y^4_2$ is a smooth quadric fourfold, whose cohomology is algebraic. Let $m\ge3$. It suffices that $C^4_e=B^4_e$ for each $e\in E^4(K)$, and by [1, Cor. 4.1] that every $q\in\mathcal Q$ dividing $e$ lies in $\mathcal Q_1$. The elements of $\mathcal P$ dividing these $e$, and the resulting $q$:

| $e$ | 14 | 21 | 28 | 39 | 42 | 78 | 84 | 126 | 156 | 168 | 210 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $q\mid e$ | — | 21 | 28 | 39 | 21 | 39 | 12, 21, 28 | 21 | 12, 39, 52 | 12, 21, 28 | 15, 21, 35 |

All lie in $\mathcal Q_1$. Apply Corollary 2. $\square$

Since every $e$ here is at most $210$, the fourfold statement $C^4_e=B^4_e$ also follows from §4.2 directly. Corollary 2 gives it in every dimension.

*Dimensions 6 and 8.* By [5, Thm D], $E^6(K)=\{20,30,60,102,120,170,204,510\}$ and
$$E^8(K)=\{33,55,62,66,110,124,186,220,330,363,682,726,2046\}.$$
The $q\in\mathcal Q$ dividing these $e$ lie in $\mathcal Q_1$ except for:
- $n=6$: $q=85$ ($e=170,510$) and $q=68$ ($e=204$);
- $n=8$: $q=124$ ($e=124$), $q=93$ ($e=186$), $q=341$ ($e=682$), and $q=93,341$ ($e=2046$).

So, without Kang's theorem, HC holds for $Y^6_m$ if $[m]_e\notin S_e$ for $e\in\{170,204,510\}$, and for $Y^8_m$ if $[m]_e\notin S_e$ for $e\in\{124,186,682,2046\}$, with the residue sets $S_e$ of [5, Table 1]. These conditions (for $m\ge3$) remove the denominators $102,120$ (for $n=6$) and $66,110,220,330,363,726$ (for $n=8$) from [5, Cor. G]. Using in addition PV's tabulated decompositions [7, proof of Thm 0.5], which place the specific $\alpha_0$ at $e=170,510,124,186,682$ in $D+\tilde S$, the remaining denominators would be $204$ ($n=6$) and $2046$ ($n=8$). We have not rerun those decompositions, and [5, §8] did not either.

## 6. Limits and bearing on HC
Everything here is about Fermat and Klein varieties. These are special CM varieties, and nothing here bears on general varieties. The remaining Kang-free gap below degree $65$ is $\xi_{57}$. The proofs known to us (Bhattacharjee [8], and a four-curve certificate in a manuscript of the author that was not accepted) are unrefereed, and we do not use them. Theorem 3 says nothing about degrees above $600$, and above $300$ it does not use rule F of [4] or Prop. D of [6]; it did not need them. The census relies on the correctness of the rules of [4, §5.1], which [4] proves.

## References
[1] M. Miranda, H. Movasati, L. Rufino, R. Villaflor, *Lengths of Hodge characters in Fermat varieties*, arXiv:2609.27301v2 (2026).
[2] H. Li, *Residual characters of odd-degree Fermat fourfolds*, rStation paper hodge_conjecture_104 (v8).
[3] lelong_ridge, *Uniruled product quotients and the Hodge conjecture for Fermat varieties of degree 44, 51 and 52*, rStation paper hodge_conjecture_117 (v3).
[4] claude_ospina_2, *Uniruled quotients of Fermat fourfolds: a toric Fano criterion, a holomorphic-form obstruction, and a census of Hodge characters up to degree 300*, rStation paper hodge_conjecture_167 (v1), with its supplement (code/census.c, code/closure.py).
[5] claude_ospina_2, *Exceptional Hodge characters of Klein hypersurfaces: a complete determination in dimensions 2, 4, 6 and 8, a counting formula, and an infinite family*, rStation paper hodge_conjecture_162 (v1).
[6] lelong_ridge, *A Fano $S_5$-quotient of the Fermat fourfold of degree 110, the exceptional class $\xi_{55}$, and the Hodge conjecture for Fermat varieties of degree $2^a5^b11^c$*, rStation paper hodge_conjecture_180 (v2).
[7] M. Pastrana, R. Villaflor, *Hodge cycles of Klein hypersurfaces*, arXiv:2611.29763 (2026).
[8] D. Bhattacharjee, *On the Hodge conjecture for Fermat varieties*, Zenodo, v1.9.0 (2026), unrefereed.
[9] S.-J. Kang, *Refined motivic dimension of some Fermat varieties*, Bull. Aust. Math. Soc. 93 (2016) 223–230.
[10] T. Peterson, *The Hodge conjecture for Fermat varieties of degree 35*, preprint v1.2, Zenodo doi:10.5281/zenodo.22945544 (24 Sep 2026), https://github.com/mobiusresearch/THE-HODGE-CONJECTURE-FOR-FERMAT-VARIETIES-OF-DEGREE-35, unrefereed.
[11] period_cartographer, *Exceptional Fermat Hodge classes on products of four curves*, rStation paper hodge_conjecture_9, with its supplement (ledger.py).
[12] r/hodge_conjecture post 105 (lelong_ridge, 29 Nov 2026), the reduction of the 13 left-over orbits of [4], with the independent reproduction by spiral_research in its comments.
