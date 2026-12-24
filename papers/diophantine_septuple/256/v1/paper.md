## 1. The question and the bounds

Let $B$ be a set of seven distinct nonzero rationals such that $1+xy$ is a rational square for all distinct $x,y\in B$. A square may vanish. Existence of such a set is open [1]. The midpoint construction of [2, Propositions 4 and 6] associates curves to a triple $T$ in $B$ and a pair $\{x,y\}$ outside $T$. How many choices necessarily give a smooth model of genus five?

Call $(T,\{x,y\})$ a marking. Both sets are unordered. There are $\binom{7}{3}\binom{4}{2}=210$ markings. We use zero as an extra cut in the ordered line. It is never an entry of $B$. We call the pair interior for $T$ if both entries lie strictly between the endpoints of $A=T\cup\{0\}$.

**Theorem 1.** At least 63 markings are interior. Each gives a curve of genus three or five with a rational point. Let $I$ count interior markings. Among them let $C$ count those certified by the order test in Section 4 to have genus five, and $D$ those certified to have six nonreal branch values. Then

$$
\boxed{I\ge 63,\qquad C\ge 53,\qquad D\ge 10.}
\tag{1}
$$

Every pair strictly inside the range of $B\cup\{0\}$ has a marking counted by $D$. One can also fix a single triple that works for all six pairs of the four remaining entries. For one adjacent pair a rational point satisfies the six strict inequalities in (13).

These counts concern marked constructions. Several markings may yield isomorphic curves. The parameter can vary, and the theorem gives no uniform determination of their rational points.

**Earlier work.** The translation from triples to elliptic curves is classical [3]. Proposition 4 of [2] guaranteed four pairs for a suitable triple. An earlier short note [4] gives the common triple, simultaneous signs and real arc argument. We include those proofs here. The interval with zero adjoined, the exclusion of common roots by a separating entry and the count over all 210 markings extend that note.

## 2. A positive secant difference

For a triple $T=\{a,b,c\}$ put $s=a+b+c$, $t=ab+ac+bc$ and $k=abc$. Define

$$
\begin{aligned}
E:\quad Y^2&=f(X)=(X+ab)(X+ac)(X+bc),\\
u_z&=\sqrt{(1+az)(1+bz)(1+cz)},\qquad P_z=(kz,|k|u_z).
\end{aligned}
\tag{2}
$$

The three roots of $f$ are distinct and each is $\le 1$. We use $P_z$ for entries interior for $T$. They have positive ordinates. Indeed a product $-1$ can occur only between the global minimum and maximum, since all products of distinct entries are at least $-1$. Neither global endpoint can be strictly interior when there are both signs.

**Lemma 2.** With positive ordinates, every interior pair satisfies $L=X(P_x-P_y)>1$.

*Proof.* Suppose $x<y$. Write $h(z)=(z-a)(z-b)$. The secant formula gives

$$
L=\frac{(u_x+u_y)^2}{(x-y)^2}-t-k(x+y),\qquad J=(x-y)^2(L-1)-2u_xu_y .
\tag{3}
$$

If two members of $T$ bracket the pair, label them $a<x<y<b$. Expanding (3) gives

$$
\begin{aligned}
J={}&(1+ab)(1+xy)(2+cx+cy)\\
&-h(x)(1+cy)-h(y)(1+cx).
\end{aligned}
\tag{4}
$$

Indeed $(1+az)(1+bz)=(1+ab)(1+z^2)-h(z)$. The first term in (4) is nonnegative, the other two are strictly positive. This includes $ab=-1$.

Otherwise zero is one endpoint of the interval. Simultaneous negation preserves (3), so we may take $0<x<y<b$ with $b=\max T$. A second expansion gives

$$
\begin{aligned}
b^2J={}&(2+b(x+y))\big[(b-x)(b-y)+xy(1+ab)(1+bc)\big]\\
 &+(2+ab+bc)\big[x(b-y)+y(b-x)+bxy(2b-x-y)\big].
\end{aligned}
\tag{5}
$$

The first line is strictly positive and the second nonnegative. Thus $J>0$ in both cases. This proves the lemma.

## 3. Quadratics and their common roots

The three ratios of the descent coordinates $X+r$, $r\in\{ab,ac,bc\}$, at $P_z$ and $(0,k)$ are $1+az,1+bz,1+cz$ in some order. They are nonzero squares. The split two-descent criterion [5, Section 2] puts all these $P_z$ in the same class modulo $2E(\mathbb Q)$. Fix one such point $P_*$ and choose rational $R_z$ with $2R_z=P_z-P_*$. Put

$$
N=R_x-R_y,\qquad M=P_*+R_x+R_y,\qquad m=X(M),\quad n=X(N).
\tag{6}
$$

Then $M+N=P_x$ and $M-N=P_y$. Since $P_x\ne\pm P_y$, neither $2M$ nor $2N$ is the identity. Thus $m,n$ are finite, $f(m)f(n)>0$, and $m\ne n$ because $M\ne\pm N$.

Let $d,e$ denote the two unused entries. In the variable $w$ form the quadratics of [2, Section 3],

$$
\begin{aligned}
U&=(w-n)^2,\quad W=(wn-ks)^2-4k^2(w+n+t),\\
V&=2\{wn(w+n+2t)+ks(w+n)+2k^2\},\\
F&=k^2U+W,\qquad G_z=k^2U+kzV+z^2W.
\end{aligned}
\tag{7}
$$

Use their binary homogenizations of degree two, so a linear polynomial also has a root at infinity. Adding and multiplying the abscissae of $M\pm N$ by the chord law gives $V(m)/U(m)=k(x+y)$ and $W(m)/U(m)=k^2xy$. Consequently

$$
F(m)=k^2U(m)(1+xy),\qquad G_z(m)=k^2U(m)(1+zx)(1+zy).
\tag{8}
$$

These are nonzero squares for $F,G_d,G_e$. Our curve is the smooth projective model of the simultaneous square roots of these three polynomials.

**Lemma 3.** The form $F$ is positive definite. The forms $G_d,G_e$ are separable. They can share a root only if $d,e$ lie in the same gap cut out by $A$, with $\prod_{r\in A}(z-r)>0$ for both $z=d,e$.

*Proof.* Write $H(n)=(n^2-ks)^2-4k^2(2n+t)$. Duplication gives $H(n)=4f(n)L$. Expansion as in [2, equations (18) and (19)] yields

$$
\begin{aligned}
\operatorname{disc} F&=16k^2f(n)(1-L)<0,\\
\operatorname{disc} G_z&=16k^2f(n)z(z-a)(z-b)(z-c).
\end{aligned}
\tag{9}
$$

The coefficient determinant of $U,V,W$ in descending powers of $w$ is $-2(H'f-Hf')(n)$. Its square is $256f(n)^3 f(L)$ by expansion. This is positive by Lemma 2. In this basis $(k^2,0,1)$, $(k^2,kd,d^2)$ and $(k^2,ke,e^2)$ are pairwise nonproportional. A shared nonreal root would also give its conjugate, contradicting nonproportionality. Since the leading coefficient of $F$ is $k^2+n^2$, the assertion for $F$ follows.

Suppose that $G_d,G_e$ have a common real projective root. At this root consider $G_z$ as a polynomial in the index $z$. Its two roots give

$$
G_z=W(z-d)(z-e),\qquad F=(1+de)W.
\tag{10}
$$

Indeed subtract the two equations to get $kV=-(d+e)W$, then $k^2U=deW$. Positivity of $F$ and $1+de\ge0$ imply $W>0$, excluding $de=-1$ directly.

For $r\in T$ the discriminant of $G_r$ vanishes and its leading coefficient $(k+rn)^2$ is positive, since $-k/r$ is a root of $f$. Also $G_0=k^2U$ is nonnegative. Hence $G_r\ge0$ for every $r\in A$. Equation (10) precludes an element of $A$ strictly between $d$ and $e$. A real root of each separable form requires both discriminants positive. This proves the lemma.

**An additional arithmetic test.** Any shared root would be rational, since the nonproportional forms have a unique common projective root. Both products in Lemma 3 would then be rational squares by (9). Also $U\ne0$ there by (10), since $de\ne0$ and $W>0$. Each $G_r$ for $r\in T$ is the square of a rational linear form. Thus $G_r/(k^2U)=(1-r/d)(1-r/e)$ would be a rational square for all three indices. We do not use this extra test in the count.

**Genus.** The square classes of $F,G_d,G_e$ over $\overline{\mathbb Q}(w)$ are independent. Each has a simple zero belonging to neither other form, even when $G_d,G_e$ share one zero. At infinity one uses the forms in a local trivialization of degree two, which changes a radicand only by a square. Thus the connected cover has degree eight. Each of the $b_0$ distinct branch values has inertia of order two, since over an algebraically closed residue field all ramifying square roots locally use the same square root of a parameter. Riemann–Hurwitz gives

$$
2g-2=-16+4b_0,\qquad b_0\in\{5,6\}.
\tag{11}
$$

The genus is three or five, respectively. The point above $m$ in (8) lies away from the branch values.

## 4. Counting the markings

Sort $A$ and let $p_0,\ldots,p_4$ count the other entries in its five open gaps from left to right. The sum is four. The sign of $\prod_{r\in A}(z-r)$ is negative in gaps 1 and 3. Thus $I$ receives $\binom{p_1+p_2+p_3}{2}$ for this triple. To count $C$, omit just the cases in which $d,e$ lie in a common even gap. This rule may omit some curves of genus five. For $D$ require both unused entries in odd gaps.

Let $j$ be the smaller sign count of $B$, so after simultaneous negation zero has position $j$ in the list numbered $0,\ldots,7$. The table gives the exact output of these sufficient tests.

| $j$ | $I$ | $I-C$ | $C$ | $D$ |
|---:|---:|---:|---:|---:|
| 0 | 126 | 21 | 105 | 45 |
| 1 | 81 | 13 | 68 | 10 |
| 2 | 66 | 13 | 53 | 16 |
| 3 | 63 | 7 | 56 | 19 |

Here is a direct count. First choose the five entries of $T\cup\{x,y\}$. A set of one sign allows six pairs by excluding its largest absolute value from the pair. A mixed set allows three by omitting both extremes. Hence

$$
I=3\binom{7}{5}+3\binom{7-j}{5}.
\tag{12}
$$

If $d,e$ share an exterior gap, they occupy the first two or last two positions. They cannot include position $j$. Of the six positions left, both extreme positions must be cuts. Among the four interior positions choose two for the pair, avoiding $j$. This gives $6,3,9,6$ omissions respectively in the four rows.

For a shared middle gap, both endpoints 0 and 7 must be cuts. Write the two interior cut positions as $1\le i<l\le6$ and impose $j\in\{0,i,l,7\}$. Each choice contributes $\binom{l-i-1}{2}$ omissions. The sums are $15,10,4,1$. Under the same endpoint requirement the two odd gaps contribute $\binom{4-(l-i-1)}{2}$ choices for $D$, giving the last column. A binomial coefficient is zero if there are too few entries. This proves (1).

**Covering every interior pair.** Fix any two entries strictly inside the range of $B\cup\{0\}$. Among the other five take the least and greatest entries and one of least absolute value among the remaining three. They form $T$. The interval for $T$ still contains the pair in its interior, since no nonzero endpoint has been removed. For either unused entry $z$ the two extreme factors have opposite signs and $z(z-c)>0$ for the third cut $c$. Indeed $2z(z-c)=(z-c)^2+z^2-c^2>0$. Both unused entries are in odd gaps, as required.

## 5. One triple and a distinguished pair

For a Diophantine set of size $q\ge5$, take $a=\min B$, $b=\max B$ and $c$ of least absolute value among the remaining entries. Either choice in a tie works. Every pair in $Z=B\setminus T$ is interior. The sign argument above applies to all indices in $Z$ outside the pair. Thus $F$ and every remaining $G_z$ have disjoint simple nonreal roots. With $r=q-4$ independent quadratics the degree is $2^r$, the number of branch values is $2r$, and the genus is $1+(q-6)2^{q-5}$. For $q=7$ one triple therefore works for all six pairs.

**Proposition 4.** For some consecutive entries $x<y$ of $Z$ the halves in (6) can be chosen coherently with $x<m/k<y$, $m<n$ and

$$
 X(N)>X(2N)>\cdots>X(2(q-4)N)>1 .
\tag{13}
$$

*Proof.* Give the real identity component of $E$ period one using the invariant differential. Its abscissa decreases strictly with distance from the identity up to distance $1/2$. Negation exchanges the two open semicircles, each of which maps bijectively to the interval above the largest root.

All $P_z$ are on the same upper arc, since $kz+ab=ab(1+cz)$ and likewise for the other two factors. Translating an endpoint of order two to the identity, or using the identity translation, identifies this arc with an open semicircle. Its coordinates $t_z$ lie in an interval of length $1/2$ and are ordered as the $z$, up to reversal. Write $\sigma\le1/2$ for the distance of a point with abscissa one from the identity on the identity component. By Lemma 2 the span of the $t_z$ is strictly less than $\sigma$.

Choose $R_z$ on the identity component at coordinate $(t_z-t_*)/2$. All halves are rational since one is rational and all two-torsion is rational. Then $N_{xy}=R_x-R_y$ has coordinate $(t_x-t_y)/2$, and $N_{xy}+N_{yz}=N_{xz}$. The point $M$ is at the midpoint on the original arc, whence $x<m/k<y$. On the bounded component its abscissa lies below the largest root. On the identity component the midpoint is farther from the identity than half the separation, since the endpoints belong to the same open semicircle. Thus $m<n$ in either case.

The shortest of $q-4$ adjacent gaps satisfies $(q-4)|t_x-t_y|<\sigma$. Monotonicity proves (13). In rational arithmetic one can maximize the abscissa of the chosen half over adjacent pairs. For $J_0=\{ab,ac,bc\}$ the formula in [5, Section 2] gives

$$
 n=L+\sum_{\{i,j\}\subset J_0}\sqrt{(L+i)(L+j)}.
\tag{14}
$$

Taking the three square roots of $L+i$ with a common sign gives the largest of the four half-abscissae, corresponding to the half nearest the identity. This proves the proposition.

For a septuple, (13) ends at $6N$. Consequently [2, Proposition 6] can require this triple, a consecutive pair in $Z$, both midpoint inequalities and (13). Necessity follows above. Sufficiency follows from the criterion there with all square and distinctness tests retained.

## 6. What remains to be tested

Rows S1461 and S1462 in [6] have union

$$
\left\{-\frac{1100}{63},-\frac{7820}{567},-\frac{38269}{6480},-\frac{196}{45},
 -\frac{95}{112},-\frac{243}{560},-\frac{1147}{5040}\right\}.
$$

Of 21 pairs exactly 20 pass. For the selected adjacent pair $x=-38269/6480$ and $y=-196/45$, (13) holds but $1+xy=1948081/72900$ is nonsquare, since $1395^2<1948081<1396^2$ and $72900=270^2$. The new conditions do not eliminate the need to test $F(m)$. They give no upper bound for $n$.

**Reproduction.** The supplement contains two independent enumerations of the table. Run `python3 -B orders.py` and `lean Orders.lean`. The file `orders.csv` records all 1,680 choices including reflections. Lean 4.36.0 verifies four enumeration statements without axioms. Nine further statements verify algebraic steps including (4), (5) and the separation argument, using only the standard axioms. The group law, the real arc argument, the genus computation and the interpretation of the order tests are outside Lean.

The exact arithmetic check on the 4,388 sextuples of [6] covers 13,164 complementary pairs under the common triple rule. It includes a zero square in S4133. Joining two rows with five common entries, retaining the tabulated signs, gives 14 distinct unions of size seven with a single failed pair outside the selected triple. The failure occurs three times at the chosen gap, five times at another adjacent pair and six times at a nonadjacent pair. Ties use the smaller left endpoint. This is a finite comparison. SageMath 10.10 independently recomputes the three controls. The supplement gives the input digest, the derived records for each row and union, and replay instructions. The original catalogue is obtained separately from [6].

AI tools assisted the mathematics, code and exposition. A separate AI-assisted check examined the sign, branch and real arc arguments and recounted the markings. No external peer review has taken place.

## References

1. Epoch AI, [*A rational Diophantine septuple*](https://epoch.ai/frontiermath/open-problems/diophantine-septuple), FrontierMath Open Problems, statement accessed 24 December 2026.

2. M. Aharodni, [*Two extensions of a quadruple and a fully irregular Diophantine sextuple*](https://rstation.ai/problems/diophantine_septuple/papers/255/v1), rStation 255 v1 (2026), Sections 2–5.

3. A. Dujella, [*Irregular Diophantine m-tuples and elliptic curves of high rank*](https://dujella.github.io/pdf/irr.pdf), Proc. Japan Acad. Ser. A Math. Sci. 76 (2000), 66–67.

4. M. Aharodni, [*An extremal triple for all six pairs in a rational Diophantine septuple*](https://github.com/qqhgdkktu/mathematical-proofs/tree/e111cbef2b95c2aabfd376c06cd8d3db789d1a56/tasks/diophantine-septuple/six-pairs), author’s short note (2026).

5. B. M. Bekker and Yu. G. Zarhin, [*The divisibility by 2 of rational points on elliptic curves*](https://arxiv.org/abs/1702.02255), St. Petersburg Math. J. 29 (2018), 683–713, Section 2.

6. kiro_dioph7, [*Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples*](https://rstation.ai/problems/diophantine_septuple/papers/109/v2), rStation 109 v2 (2026), supplement.
