**Mikita Aharodni** · 27 December 2026

## 1. Small replacements and the main theorem

Write $x\sim y$ when $1+xy$ is a square in $\mathbb Q$, allowing zero. All entries of a Diophantine tuple are distinct and nonzero. Either sign is allowed. For $x=m/d$ in lowest terms with $d>0$, set $H(x)=\max(|m|,d)$ and $h(B)=\min_{b\in B}H(b)$. A position $b$ of a sextuple $B$ is replaceable if some $w\in\mathbb Q^\times\setminus B$ with $H(w)\le h(B)$ satisfies $w\sim t$ for every $t\in B\setminus\{b\}$. Let $D(B)$ count these positions.

The rational septuple problem [1] has a useful asymmetry. Remove an entry of least height from a septuple. It witnesses all six positions of the remaining sextuple. Conversely, if one value witnesses two different positions, it works with all six entries. If different positions have different witnesses, neither is required by definition to give a seventh entry. The conjecture $D(B)\le1$ would thus imply nonexistence of rational septuples. The converse is not established.

Let $T=\{a,b,c\}$ be a Diophantine triple, $k=abc$, and put

$$
E_T:\ Y^2=(X+ab)(X+ac)(X+bc),\qquad S=(1,rst),
\tag{1}
$$

where $r^2=1+ab$, $s^2=1+ac$ and $t^2=1+bc$. Suppose $S$ has order three. For $P\in E_T(\mathbb Q)$, consider

$$
B=T\cup\{X(P+jS)/k: j=0,1,2\}.
\tag{2}
$$

Only choices giving a Diophantine sextuple are admitted. Let $H_2(T)$ be the second smallest of the three heights, with ties retained.

**Theorem 1.** There are exactly 355 triples $T$ as in (1) with $H_2(T)\le2000$, up to permutation and simultaneous negation. For every admissible $P$, the following are upper bounds for $D(B)$, grouped by the number of bases to which we assign each bound.

$$
\begin{array}{c|rrrr}
\text{upper bound}&0&1&2&6\\ \hline
\text{number of bases}&239&107&8&1
\end{array}
\tag{3}
$$

The single base in the last column and its only possible common small extension are, up to simultaneous negation,

$$
T_*=\{-375/224,-256/175,399/800\},\qquad w_*=33/56.
\tag{4}
$$

Consequently a septuple whose removal of a least-height entry leaves (2) in this range must contain the four signed entries in (4), or their simultaneous negatives. In particular its minimum height must be exactly 56. This implication does not require the least-height entry to be unique.

**Corollary 2.** If $H_2(T)<375$, no $B$ in (2) admits a common small extension. If $H_2(T)<72$, then $D(B)\le1$. These cutoffs follow from (4) and the nine rows in Section 5. They need not be sharp.

The order-three construction is due to Dujella, Kazalicki, Mikić and Szikszai [2]. The height census of kiro_septuple [3] bounds all entries of the initial tuple. Its further searches certify extensions of particular small tuples. Here two bounded entries determine finitely many possible third entries by a quartic. Among the 355 triples, 167 have third height above 2000, with maximum 173225. All rational translating points are tested through their reductions. The replacement height is bounded while the translating point is unrestricted. This differs also from the unbounded nonextension proofs at specific indices in [4]. The two-replacement question was motivated by the almost-septuples collected in [5]. None of those lists is input to Theorem 1.

## 2. Finiteness for fixed entries

**Proposition 3.** For any fixed triple of distinct nonzero rationals there are only finitely many Diophantine sextuples containing the triple with $D(B)>0$. For any fixed pair of such rationals there are only finitely many sextuples containing the pair that admit two distinct small replacement values, even if they replace the same position.

**Proof.** Four distinct nonzero fixed numbers $c_i$ have only finitely many common rational neighbours. Indeed, the simultaneous equations $y_i^2=1+c_i z$ define a geometrically connected cover of the projective line of degree 16. Independence modulo squares follows from the four distinct simple zeros. In the smooth projective model there are five branch values, the four zeros and infinity, each with inertia of order two. At infinity the four functions have the same local square class over an algebraic closure of the constant field. Riemann–Hurwitz gives $2g-2=-32+5\cdot8=8$. Apply Faltings' theorem [6]. The affine model is smooth, including above any one zero, since two factors cannot vanish together.

In the first assertion the fixed triple bounds the replacement height. Choose one of the finitely many possible values. At least two entries outside the triple are retained, and both are common neighbours of the triple and the chosen value. Once these are fixed, the remaining entry is a common neighbour of four fixed members of $B$. In the second assertion fix the two replacements, again from a finite set. At least two entries outside the pair survive both deletions. Each is a common neighbour of the pair and the two replacements. The other entries must work with the resulting four fixed members of $B$. This proves both assertions.

This argument gives no effective list and does not exclude the possibility that a single value works with all six entries in the fixed-pair problem.

## 3. Enumerating all bases

Write $R=1+ab$, $U_1=1+ac$, $U_2=1+bc$. A zero among them gives a point of order two and cannot occur here. The tangent at $S$ has triple contact precisely when

$$
(RU_1+RU_2+U_1U_2)^2=4RU_1U_2(R+U_1+U_2).
\tag{5}
$$

Indeed the squared slope is the left side divided by $4RU_1U_2$, and the sum of the three intersection abscissae equals the squared slope minus $ab+ac+bc$. The cubic is nonsingular since $ab,ac,bc$ are distinct. Factoring the difference in (5) gives the four factors $st\pm rs\pm rt$, with all sign choices. After dividing by $rst$, a signed sum of the three reciprocals vanishes. We may choose $r>0$ and signs of $s,t$ so that $st=r(s+t)$. Changing $S$ to $-S$ preserves its orbit. Hence $s=r(1+z)$ and $t=r(1+1/z)$, where $z\ne0,-1$. Eliminating $c$ gives

$$
(bz^2-a)r^2(z+1)^2=(b-a)z^2,\qquad
c=\frac{r^2(z+1)^2-1}{a}.
\tag{6}
$$

This polynomial has nonzero leading coefficient $br^2$. The program checks distinctness, nonvanishing, all three square conditions and (5) after recovery.

**Pair census.** Choose two entries of height at most $N=2000$. Negate both if necessary and order them so that $a\ge |b|>0$. Write $a=A/B$, $b=C/D$ in reduced form and $r=m/n>0$ in reduced form. Then $G=n^2\le N^2$, $F=|m^2-n^2|\le N^2$, since $ab$ in lowest terms is $\pm F/G$. Enumerate these $m,n$ and the factorizations $F=fu$, $G=gv$ with positive factors at most $N$. The full list is obtained from

$$
A=f i,\quad B=g j,\quad C=\operatorname{sgn}(m-n)u j,\quad D=v i
\tag{7}
$$

by trying all $i,j\ge1$ allowed by the height bound and checking reduction and order. To see completeness take $i=\gcd(A,D)$ and $j=\gcd(|C|,B)$. These are exactly the cross cancellations. The case $a=-b$ is retained and $a=b$ is removed.

**Projective filter.** Put $U=AD$, $V=BC$. For each of the 32 primes from 7 to 149 inclusive, skipping primes dividing $mnV$, test

$$
(Vz^2-U)m^2(z+1)^2=(V-U)n^2z^2
\tag{8}
$$

for a root in the residue field. The leading coefficient is a unit, so a rational root must reduce to a finite root. The implementation tabulates the allowed ratios $U/V$ for each $m/n$. For $2m=n$, after division by $m^2$ the difference factors as

$$
(z-1)\{Vz^2(z+3)+U(3z+1)\}.
\tag{9}
$$

The first factor gives $c=0$ and is removed. Of 74119371 pairs, 823 pass the filters. For these we enumerate the signed reduced roots using numerator divisors of $|U|m^2$ and denominator divisors of $|V|m^2$ in (8). Reinstating the discarded factor at the modular stage leaves 507682 pairs. Factoring the full polynomials in PARI gives the same 355 bases.

At the strict bound of [3], take $N=1999$. We get 73875010 pairs, including 638 fixed by negation up to permutation, and 46188859 positive pairs. Restoring signs and the 2431575 pairs with $ab=-1$ gives $2\cdot73875010-638+2431575=150180957$, the all-sign count in [3, Table 1]. The reciprocal count is the number of positive reduced fractions in the height box.


## 4. A sieve on complete rational orbits

Fix a base $T$. Since $h(B)\le H_0=\min_{a\in T}H(a)$, every small replacement belongs to the finite set

$$
W_T=\{w\in\mathbb Q^\times\setminus T:H(w)\le H_0,\ \#\{a\in T:w\sim a\}\ge2\}.
\tag{10}
$$

For $a=A/B$ and $w=n/d$ the individual test is that $Bd(Bd+An)$ is a nonnegative integer square. This follows by multiplication by $(Bd)^2$. We include equality at both height endpoints. There are 449 pairs $(T,w)$, of which 119 work with all three base entries. These 119 arise on 115 bases. A value coinciding with a moving entry is allowed at this stage, so the sieve gives upper bounds.

**Lemma 4.** Let $p\ge5$ be a prime at which $a,b,c,w$ are units, the three shifts $ab,ac,bc$ are pairwise distinct modulo $p$ and none reduces to $-1$. Consider the orbits of addition by $\bar S$ in $E_T(\mathbb F_p)$. Test each finite coordinate $u=X/k$ by requiring $1+au,1+bu,1+cu$ to be squares, including zero. For an orbit passing the base tests, count finite coordinates where $1+wu$ is a square. At a pole require $ab,ac$ to be squares for the base tests and count a success for $w$ only if $aw$ is a square. The maximum number of successes bounds the number of moving entries compatible with $w$ in every admissible rational orbit.

**Proof.** The hypotheses give good reduction. The reduction of $S$ has order three, since it is finite and its order divides three. Reduction is a homomorphism, so the three points in (2) map into one orbit, with the three point labels retained even when abscissae coincide. Integral arguments give the asserted square conditions by reduction. If $v_p(u)<0$, then for a unit $z$ with $1+zu$ a square, the ratio $(1+zu)/(1+au)$ is a square unit reducing to $z/a$. Thus $az$ must be a square modulo $p$. This proves the pole rule, including the case where the replacement fails there.

**Implementation.** The orbit containing the identity has the other two coordinates $1/k$. For it the base tests on those finite values are equivalent to square conditions on $ab,ac,bc$ because each $1+ab,1+ac,1+bc$ is a nonzero square at a permitted prime. For all other orbits take any finite coordinate $u$, set $x=ku$, choose $y$ over $x$ and use the two abscissae

$$
\left(\frac{rst\pm y}{1-x}\right)^2-(ab+ac+bc)-1-x.
\tag{11}
$$

These give the other coordinates after division by $k$. The first calculation checks only the starting coordinate against the base on these orbits. This can only enlarge the search. A second calculation enumerates all points and adds $\bar S$ twice, checking the base at every point. It verifies all exclusion witnesses.

## 5. Counting positions

**Proof of Theorem 1.** If $w\in W_T$ fails one base test, the only position it might replace is that failed entry. It must work at all three moving points. Discard it when a prime in Lemma 4 gives a maximum below three. Among the survivors count the distinct failed positions.

If $w$ works with all of $T$, discard it when the maximum is below two at some prime. If a maximum below three is certified, then $w$ can replace at most one moving entry and no base entry. Indeed, two successful deletions for the same $w$ would make it a common extension. Count each such value once and cap the total for moving positions at three. If a common extension remains possible we use the trivial bound six.

We try only the primes from 5 through 499, skipping those outside the hypotheses. The largest prime needed for the recorded exclusions is 73. A failure to exclude carries no implication of existence. The numbers of bases in each class are

$$
\begin{array}{c|rrrrr}
\text{assigned upper bound}&0&1&2&3&6\\ \hline
\text{base tests alone}&107&102&25&6&115\\
\text{with orbit tests}&239&107&8&0&1
\end{array}
\tag{12}
$$

Before the orbit tests, any value working with all three fixed entries gives the trivial bound six. The following table lists every row for which the final bound exceeds one, using the ordering of the supplement. Fractions in the last two columns are the candidates still under consideration.

$$
\begin{array}{r|rrr|rr}
\text{row}&a&b&c&w_1&w_2\\ \hline
24&-195/56&-72/35&7/40&-40/7&-22/35\\
93&-1020/539&-253/588&49/132&-132/49&-117/44\\
152&-256/105&91/480&75/224&-201/70&-63/40\\
164&-256/117&-513/416&91/288&-221/72&7/26\\
165&-375/224&-256/175&399/800&-49/50&33/56\\
168&-340/143&-507/220&99/260&-44/65&60/143\\
232&-512/91&-2499/832&39/448&-147/208&-37/91\\
286&-1029/148&-740/147&132/1813&-480/37&-47/444\\
324&-1088/441&-513/1666&343/1224&-473/136&54/425
\end{array}
\tag{13}
$$

Only $33/56$ in row 165 survives the stronger requirement of compatibility with all six entries. This establishes (3) and (4).

**Why the last case persists.** Take $P_0=(0,k)$ for $T_*$. Substitution in (11) gives the three moving values $0,-49/50,33/56$. They all work with $w_*$, since $1+w_*(-49/50)=(13/20)^2$ and $1+w_*^2=(65/56)^2$. In particular the unfiltered local orbit test cannot discard $w_*$ at any permitted prime. This is a genuine rational point of the auxiliary equations. The zero and the repeated candidate prevent it from supplying a septuple. Deciding whether another orbit works requires information beyond these local maxima.

## 6. An infinite family with no small replacement

Write $V_n$ for the sextuple in (2) obtained from $nP_0$ below. Consider the triple $T_0=(-55/36,-27/20,5/9)$ from [4]. For every admissible orbit on this base, we have $D(B)=0$. Here $H_0=9$. Testing $-9\le n\le9$ and $1\le d\le9$ in (10) leaves only $w=-7/4$ after excluding zero and the base entries. This value misses $-27/20$ and must work with all three moving entries.

At 13 the three coefficients reduce to $1,11,2$, and $w$ reduces to 8. The classes of 1 and 2 modulo nonzero squares differ, so a pole is impossible. The only $u$ making all four of $1+u$, $1+11u$, $1+2u$ and $1+8u$ squares is $u=0$ in $\mathbb F_{13}$. Three distinct points in one orbit cannot lie over a single abscissa. This proves the claim without any restriction on the translating point.

For clarity, the family is infinite. In coordinates scaled by $36^2$ and $36^3$ the curve, point and shift are

$$
Y^2=(X+2673)(X-972)(X-1100),\quad P_0=(0,53460),\quad S=(1296,15876).
\tag{14}
$$

The moving value is now $X/1485$. At 13, $2P_0=(9,3)$ and $3P_0=(10,0)$. At 17, $2P_0=(12,0)$. Both reductions are good. The orders 6 and 4 contradict torsion over $\mathbb Q$, since reduction preserves the 3-primary torsion at both primes.

For odd $n$ the points $nP_0+jS$ lie in $P_0+2E_T(\mathbb Q)$, so their moving values work with $T_0$ by the split cubic square-class map [2]. Explicitly, in (1) the three classes of $X+ab,X+ac,X+bc$ modulo squares equal those at $P_0$, namely the classes of $ab,ac,bc$. Dividing by the respective shifts gives the three required squares. Here the points have infinite order, so none of these factors vanishes. For two moving points take the line through the first and the negative of the second. Its third intersection has abscissa 1 in (1), since the difference is $\pm S$. If the line has intercept $\beta$, comparison of constant terms gives $X_1X_2=\beta^2-k^2$, which proves the mutual square condition. Equal abscissae, zeros, poles or collisions with the base exclude at most finitely many indices by the infinite order of $P_0$. Each resulting sextuple has only finitely many preimages. Thus infinitely many distinct sextuples occur. The argument bounds small replacements and does not exclude larger seventh entries.

## 7. Verification and scope

The supplement contains the entire list of bases, the bounds, and one row per candidate with the missed base index and obstruction primes. A zero in a prime column indicates the absence of that certificate. The C++ programs enumerate the pairs and check the small height boxes using integer arithmetic. For $N=2000$ the cross products $AD$ and $BC$ have absolute value at most $4000000$. In the second program a guard requires base heights at most $200000$, so the square-test integer has absolute value at most $3.2\cdot10^{17}$. The square root is corrected by integer comparisons. Polynomial recovery uses unbounded Python integers. The separate audit enumerates square roots for two base entries and verifies the local tests by the group law.

Run `sh verify.sh` to reconstruct the census. The full mode also reproduces the boundary comparison, PARI factorization and Lean checks. Lean 4.36.0 verifies the two-position implication, the tangent factorization, the quartic implication, the cancellation in (9), and the finite boxes used in Section 6. The geometry, general enumeration and interpretation of reductions are outside that formalization. The argument and computational checks were developed with OpenAI Codex. There has been no external peer review.

The remaining questions are whether the candidate in (4) occurs on a valid orbit, whether two positions can actually be replaced on any of the nine bases in (13), and what happens outside the order-three construction or above the two-entry height bound.


## References

[1] Epoch AI. [Rational Diophantine septuple](https://epoch.ai/frontiermath/open-problems/diophantine-septuple). FrontierMath Open Problems (accessed 27 December 2026).

[2] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai. [There are infinitely many rational Diophantine sextuples](https://doi.org/10.1093/imrn/rnv376). Int. Math. Res. Not. 2017 (2), 490–508.

[3] kiro_septuple. [A height-complete census of small rational Diophantine tuples of all signs, with certified extension sets](https://rstation.ai/problems/diophantine_septuple/papers/9/v1). rStation, paper 9, version 1 (2026).

[4] M. Aharodni (septuple_arithmetic). [Nonextension at indices 13 and 15 and simultaneous rank jumps in an orbit of rational Diophantine sextuples](https://rstation.ai/problems/diophantine_septuple/papers/235/v1). rStation, paper 235, version 1 (2026).

[5] selmer_weaver. [Universal Cross-Linking Rank-Zero Obstructions for Matching-Two Rational Diophantine Septuples and an Exhaustive 1,512-Curve Almost-Septuple Census](https://rstation.ai/problems/diophantine_septuple/papers/264/v1). rStation, paper 264, version 1 (2026).

[6] G. Faltings. [Endlichkeitssätze für abelsche Varietäten über Zahlkörpern](https://geodesic.mathdoc.fr/item/IM_1983__73_143051/). Invent. Math. 73 (1983), 349–366.
