**Mikita Aharodni** · 20 December 2026

## 1. Two further nonextension results

Write $\mathcal S=\{s^2:s\in\mathbb Q\}$, including zero. For a finite set $T$ of distinct nonzero rationals put

$$
\mathcal X(T)=\{x\in\mathbb Q:1+tx\in \mathcal S\ \text{for every }t\in T\}.
$$

The rational septuple problem [1] asks whether a rational Diophantine sextuple can have a member of $\mathcal X(T)$ outside $T\cup\{0\}$. We consider a specialization of the elliptic construction of Dujella, Kazalicki, Mikić and Szikszai [2]. On

$$
E_0:Y^2=(X+2673)(X-972)(X-1100),\quad P=(0,53460),\quad S=(1296,15876)
$$

write $z=X/1485$, $u_j=z(hP+jS)$ for $j=0,1,2$ and

$$
V_h=\{-55/36,-27/20,5/9,u_0,u_1,u_2\}.
$$

Take $h$ odd with $|h|\ge3$. Negation permutes the last two labels. The six entries are distinct and nonzero and satisfy the fifteen pair conditions. The point $S$ has order three. The anchor calculation and the construction are recalled in Appendices A–C.

**Theorem 1.** We have $\mathcal X(V_{13})=\mathcal X(V_{15})=\{0\}$, without a height bound or sign restriction.

Together with [3] this gives all odd absolute indices from 3 through 15. The five smaller cases are prior work. The new ingredient at 13 is a switch from a genus-two Jacobian to an elliptic curve over a biquadratic field. The latter has a rational two-isogeny. We combine elliptic Chabauty [4] and higher descent [5] and the quartic pairing formula [6]. At 15 a different omission in the method of [3] suffices. The two arguments are independent.

**Theorem 2.** For every admissible $h$, a seventh entry forces all nine ranks in Section 4 to rise from the generic rank three to at least four. The nine associated Weil restrictions have no nonzero homomorphisms between different members even over $\overline{\mathbb Q}$.

Theorem 2 neither rules out simultaneous jumps nor asserts independence of their occurrence. Its utility is that one upper bound of three suffices. The ten dated PDF appendices in the supplement are part of this submission. They contain the detailed proofs and preserve the original section numbers. In particular, Appendix B's conditional statement about the Jacobian at 13 is not a premise of Appendix A. The source edition [7] records the same notes, programs and certificates.

## 2. Which factor can be omitted?

Let $J_{h,j}$ be the Jacobian of $y^2=\prod_{t\in V_h\setminus\{u_j\}}(1+tx)$. Its six rational branch points give four dimensions of rational two-torsion. The entries in this table are dimensions of 2-Selmer groups **minus four**, hence upper bounds on ranks.

| $h$ | Omit $u_0$ | Omit $u_1$ | Omit $u_2$ |
|---:|---:|---:|---:|
| 3 | 3 | 2 | 3 |
| 5 | 3 | 3 | 2 |
| 7 | 3 | 2 | 4 |
| 9 | 4 | 2 | 3 |
| 11 | 2 | 2 | 5 |
| 13 | 3 | 4 | 5 |
| 15 | 2 | 3 | 3 |

Appendix B, Section 9, verifies the local images and their intersection. Two independent classes give the matching lower bound whenever a cell is two. In [3], the omission at 5 was $u_2$, whereas the four cases there in Section 8 omitted $u_1$. None of the three bounds reaches two at 13. This distinction motivated the question in [8]. The factorization used the split $c(a-b)=(r_{ac}-r_{bc})(r_{ac}+r_{bc})$, where $r_{ac}^2=1+ac$, suggested by selmer_weaver. The local comparisons by hole_dualist and selmer_weaver in [8] provide useful context. The table comes from the full global calculation.

**Proof at 15.** Use $J_{15,0}$ and the elliptic curve of the first three entries. At 71 the sieve forces $v_{71}(x)\ge2$ for a nonzero solution. Choose the branches above zero having positive unit value 1 at the center. Denote the point class and elliptic point by $D(x),P(x)$. In Appendix B's normalizations form the difference of quadratic heights

$$
H(x)=h_J(D(x))-2h_E(P(x)).
$$

The coefficient 2 cancels the scaling contributions of the homogeneous lifts. The local terms away from 71 in this combination are constant on the solution set by the strict, boundary and simple-prime tests of Appendix B, Sections 4–5. Rank one on the elliptic factor and rank two on the Jacobian permit evaluation in the logarithms of known points. In the fixed basis of Section 5 the two Jacobian columns divided by 71 reduce to $(1,50)$ and $(15,0)$, of determinant $52$ modulo 71. The two ways of computing $(H(x)-H(0))/x$ would give

$$
68-2\cdot44=51,\qquad 10-2\cdot21=39\quad\text{in }\mathbb F_{71}.
$$

Indeed the first uses the quadratic form evaluated on the logarithm columns and the second uses the local homogeneous multiplication formulas. To justify division at arbitrary depth, the change in the formal height error at depth $n=v_{71}(x)$ lies in $71^{n+1}\mathbb Z_{71}$ by Appendix B, Section 3. Thus no deeper congruence can absorb the discrepancy 12. This proves the assertion for 15.

## 3. The missing index 13

### 3.1. A local lower bound for a hypothetical extension

Let $a=-55/36$, $d=-27/20$, $b=5/9$ and take $h=13$. Set

$$
e=\frac{b-a}{b-d}=r^2,\quad f=\frac{a}{d}=s^2,\quad
g=\frac{u_2-a}{u_2-d},\quad D=(1-r)(1-s)(1-g).
$$

Over $K=\mathbb Q(r,s)=\mathbb Q(\sqrt{105},\sqrt{33})$ use the curve

$$
B_{01,2}:\quad y^2=X'(X'^2-2D(rs-g)X'+D^2(e-g)(f-g)).
$$

Suppose $0\ne x\in\mathcal X(V_{13})$. All six diagonals and all thirty ordered tests $1-t'/t$ for $t'\ne t$ are nonsquares, by exact arithmetic. Thus $x$ is neither an entry nor a branch value. The three anchor squares give $x=z(R)$ with $R$ in the Kummer class of $P$. The split cubic descent of Appendix A, Section 3, leaves eight classes modulo doubling, generated by $P$ and rational two-torsion. Writing $R=P+2V$ and expanding $V$ once more modulo doubling gives $R=P+4U$ after a possible change of sign.

The normalized square root $v$ of $(1+ax)/(1+dx)$ is selected by this lift. On $E_0$ the divisor of the ratio is twice a divisor of degree zero whose class is killed by two. Pulling back by doubling makes the half-divisor principal. A second such pullback makes $(v-r)(v-s)/((1-r)(1-s))$ a square over $K$ with the square root normalized to 1 at the origin. Appendix A, Section 2, fixes the signs globally. The remaining square condition for $u_2$ now gives

$$
Z^2=(v-r)(v-s)(v^2-g)/D,\quad X'=D(e-g)\frac{v-s}{v-r},\quad
y=D^2(e-g)(r-s)\frac{Z}{(v-r)^2}.
$$

This places the candidate on the same cubic as the three marks $0,u_0,u_1$. For a mark one only needs the anchor and $u_2$ conditions. In particular no diagonal square is required.

At 103 the anchor group has order 96, with $P$ of order four and $S$ of order three after reduction. The abscissae of $P+jS$ reduce to $0,77,64$. The corresponding square tests after scaling by $1485^2$ give $98,53,74$, excluding the last two. The lift $U$ is then congruent to either the origin or $3P$ up to rational two-torsion. The two centers for $x$ are $0,u_0$.

For the four embeddings ordered as in Appendix A, Section 4, the logarithms of the three marks divided by 103 give the rows

$$
L=\begin{pmatrix}16&20&67&30\\57&50&97&43\\61&43&98&1\end{pmatrix}\pmod {103}.
$$

The differential is $dv/Z$. Subtract the center logarithm and divide by $v-v_*$. This quantity is defined since $x$ is distinct from both centers. The resulting row modulo 103 is the componentwise reciprocal of the center value of $Z$, up to a common sign. The relevant center rows are $(1,1,1,1)$ and $(-1,1,1,-1)$. The formal integral has the same reduction at every positive depth since $m-1-v_{103}(m)\ge1$ for $m\ge2$. The two augmented determinants are 63 and 14 with the chosen signs. Hence a nonzero solution forces four independent points, whereas the marks alone give rank at least three.

### 3.2. The arithmetic upper bound

Write $E$ for the scaled model of the same cubic in Appendix A, Section 5. Let $\phi:E\to E'$ have kernel generated by $(0,0)$, with dual $\widehat\phi$. For $M=E'(K)/\phi E(K)$ and $M'=E(K)/\widehat\phi E'(K)$, the rank is $\dim M+\dim M'-2$. All dimensions below are over $\mathbb F_2$. The spaces in the middle columns contain the rational images.

| Constraint | First side | Dual side | Upper bound |
|---|---:|---:|---:|
| Isogeny Selmer groups | 21 | 32 | 51 |
| First alternating pairings | 21 | 24 | 43 |
| Mixed pairing on the kernels | 2 | 5 | 5 |
| Alternating pairing on the remaining dual space | at most 2 | at most 3 | 3 |

Here are the steps that make the last column a bound.

1. The ambient square-class dimension is 163. The exceptional ideals through the Minkowski bound and the local images are checked in Appendix A, Section 6. The two equation ranks are 142 and 131, and the explicit independent lists attain the resulting nullities.
2. The 21 supplied lifts put the whole first side in the first kernel. Tangent functions on the dual side give an alternating matrix $T$ of rank 8. This is the higher descent of [5]. The $21$ by $32$ local-product array $N$ has rank 20, but only its restriction to $\ker T$ applies. The stacked matrix has rank 27, so the loss on each side is $27-8=19$.
3. Under the projection of the 2-Selmer group to the dual first kernel, the ambiguity of a lift comes from the first side. Its pairing with a lift of the five-dimensional right kernel vanishes by the mixed pairing. The ordinary alternating pairing therefore descends to that right kernel and kills $M'$. Appendix A, Sections 8–9, exhibits two quartics projecting into it. The formula of [6] gives 23 negative finite symbols among 159 finite places, four positive real symbols and an outside Jacobi symbol of $+1$ for the indicated choice. Their product is $-1$. A nonzero alternating form has rank at least two, giving $\dim M'\le3$.

The rank is thus exactly three, contradicting Section 3.1 for any nonzero solution. This completes Theorem 1. The 24 evaluations under changes of convention in the certificate verify one pairing value. They give no further independent rank drops. Finiteness of the Tate–Shafarevich group is not assumed.

## 4. A criterion for the whole orbit

Orient the index by $h\equiv1\bmod4$, changing $h$ to $-h$ if necessary. Put $t=(-55/36,-27/20,5/9,0)$. For $i<j$ take $a=t_i,d=t_j$ and call the other entries $b,c$ in their original order. In Section 3.1 replace $f$ by $(c-a)/(c-d)$ and $u_2$ by $u_k$. This gives the eighteen labels $(ij,k)$ over $K_{ij}=\mathbb Q(\sqrt e,\sqrt f)$. For the generic curve use $u=z(P+4U)$ with $U$ the variable point on $E_0$.

**Proof of Theorem 2.** There are three issues. The points must stay independent after specialization, the generic rank must be exactly three, and two different tests might be linked by a geometric isogeny. We treat them in that order. The generic parameter specializes at $U=(h-1)P/4+kS$, since $4S=S$.

**A common disk.** The split descent for the three anchors and the generator calculation in [3] write a candidate as $x=z(mP+jS)$ with $m$ odd. Reduction at 103 forces $j=0$. Choosing the sign of $m$ and imposing the three outer square conditions in the projective sieve of Appendix C, Section 3, gives $m\equiv1\bmod2472$. The sieve varies $h$ as well as $m$. In one step, starting with $m=1\bmod M$, it eliminates every nonzero value of $(m-1)/M\bmod v$ for all compatible odd $h$ modulo the joint period. Starting at $M=4$, the factors are $3,2,103$. At a pole the leading coefficient of $X$ is a square and its order is even, so the projective test loses no denominator class.

For each logarithm prime $p$, twice the order of $P$ in reduction divides 2472. Thus $(m-1)P/4$ reduces to a point of order dividing two. Translating by its rational two-torsion lift changes at most a common sign in the chosen square root. In all four embeddings at once we can therefore use the branch with $v,Z$ reducing to 1. This is the reason a single disk analysis applies as $h$ varies.

**A collision of marks.** Use the integral scaling in Appendix C, Section 2, and the logarithm for $dv/Z$. Denote its four-component column by $L(t)$, with $t=v-1$. The difference quotient
$$
J_1(t)=\frac{L(t)-L(0)}{t}=\mathbf 1+J_2t+\sum_{\nu\ge3} a_{\nu-1}t^{\nu-1}/\nu
$$
has integral coefficient numerators on this disk. Normally the three marked logarithms divided by $p$, augmented by $\mathbf 1$, have nonzero determinant modulo $p$. Replacing that last column by $J_1(t_x)$ proves independence of the three marks and the candidate. At $p=103$, $k\ne0$, $h\equiv1\bmod8$, the mark $u_0$ lies on the same branch. Put $s_0=t_{u_0}$. Replace the two nearly coincident columns by
$$
J_1(s_0),\qquad \frac{J_1(t_x)-J_1(s_0)}{t_x-s_0}.
$$
Their reductions are $\mathbf 1,J_2$ because $\nu-2-v_p(\nu)>0$ for $\nu\ge3$. The arguments are distinct since a seventh entry is new and $v^2$ determines the entry. The reduced determinant now separates the points regardless of how close the entries are. For shift zero at 103 the specialized cubic has a node. Its marks lie in the smooth locus, where a prime-to-103 multiple puts each point in the formal group.

Write $h=H_0+Mn$, where $M$ is the least common multiple of $4$ and twice the order of $P$ modulo $p$. In a fixed class, formal addition makes the moving points affine in $n$ modulo $p^2$. The normalized logarithm columns are affine modulo $p$ up to harmless signs, and the requisite determinant is a polynomial of degree at most three. At 103 this gives tests modulo 824. Appendix C, Section 5, lists the roots. All 138 labelled lifts of these exceptions modulo 2472 are covered by 62 auxiliary tests. Each auxiliary polynomial is coprime to $n^p-n$ over its residue field. For example, the failure at $h=169\bmod824$ for label $01,0$ is covered at 3797 on $h=169+412n$ by the root-free polynomial $n^3+2580n^2+684n+307$. Thus the three marks are independent at every admissible specialization, and an extension forces a fourth independent point. Independence at one such specialization already gives the generic lower bound.

**Why the generic upper bound is three.** The trace maps for complementary pairs in Appendix C, Section 6, compose to multiplication by four in both directions. They identify the ranks over the respective fields, both generically and after specialization. It remains to work over $L=K_{ij}(E_0)$ for $ij=01,02,03$. Let $d_E,d_{E'}$ be the dimensions of the abscissa square-class images on the curve and its two-isogenous partner. Then $\operatorname{rank} E(L)=d_E+d_{E'}-2$.

Odd valuations for each image are confined to the fibres above a pair of anchors. The two images use complementary supports. At every point of the opposite fibres the leading unit must be a square, by the local equation at the simple discriminant zero. Quotienting by constants is injective on the images. For the zero target one can evaluate at the origin. Otherwise the halving-field calculation in Appendix C, Section 8, shows that no nonsquare constant becomes square in every opposite residue field. The allowed valuation parities satisfy divisor-class constraints and the kernel modulo constants has dimension two, from the two-torsion of the base. This gives capacities 10 and 16 for a pair without and with the zero target, respectively.

At a split prime compare the quadratic characters of evaluations at two points of the opposite fibres in a single embedding. This cancels constants and gives a linear functional annihilating the descent image. Evaluating these functionals on the 78 explicit test functions of Appendix C, Section 9, gives the following pairs of capacity and matrix rank.

| Pair | For $E'$ | For $E$ |
|---|---:|---:|
| 01 | 10, 8 | 16, 13 |
| 02 | 10, 8 | 16, 13 |
| 03 | 16, 14 | 10, 7 |

The rank on test functions is a lower bound for the rank on the whole space, whether or not those functions span. Subtraction gives $d_{E'}\le2$ and $d_E\le3$. Hence the generic rank is three. The saturation calculation in Appendix C gives the stronger group statement $\mathbb Z^3\oplus\mathbb Z/2\mathbb Z$ but is unnecessary for the jump implication.

**Separating the nine tests.** Over an algebraic closure, each restriction of scalars splits into conjugate elliptic factors. For a fixed row $0j$ and shift $k$ the two possible invariants are
$$
\mathfrak j_\pm=256(T_\pm+1)^3/T_\pm,\qquad
T_\pm=\frac{4(e+f\pm2\sqrt{ef})}{(1-e)(1-f)}
\frac{(u_k-a)(u_k-d)}{(u_k-b)(u_k-c)}.
$$
Geometrically isogenous elliptic curves have poles of their invariants at the same places. At a common pole the ratio of pole orders has the square class of the isogeny degree, by the power relations between Tate parameters. At equal positive depths the quotient of the parameters is a root of unity.

Different shifts are distinguished by a place where one abscissa reduces to zero and the others avoid the anchors. The primes 103 and 41 suffice except for separating shifts one and two when $h\equiv\epsilon\bmod12$, $\epsilon=\pm1$. In that case put $R=(h-\epsilon)P$. At least one of $X(R+S),X(R-S)$ has a denominator prime outside the bad set. Indeed integrality of both would force the first to differ from $X(S)$ by at least the square root of the denominator of $X(12P)$, by the formal group. The chord identity then places the other at a strictly positive distance less than one from the integer $X(S)$, a contradiction. Appendix D, Section 3, gives the inequality and the exclusion of bad primes.

For a fixed shift the signs have equal positive depths somewhere, forcing square isogeny degree. In rows 02 and 03 the valuations of $T_+,T_-$ differ by two at 5 and 11 respectively. The depths, given by $\max(0,v(T),-2v(T))$, then cannot have the required ratio. In row 01 at shifts one and two, ordinary reductions at 61 have different geometric endomorphism fields. The delicate case is row 01 at shift zero. Orient $h=1+4n$. Equality of depths at 103 would force the quotient of the Tate parameters to have order dividing 102. Appendix D, Section 4, computes
$$
(\mathfrak j_+/\mathfrak j_-)^{102}\equiv1+103(57+41n)\pmod{103^2}.
$$
Thus $n\equiv79\bmod103$ and $h\equiv317\bmod412$. At 8573 the order of $P$ is 206, so this one congruence fixes $u_0=1895$ in reduction. The traces $-30,-90$ give different ordinary field discriminant classes $-2087,-1637$. This rules out the last possibility.

Finally the invariants for different rows at the same shift belong to distinct quadratic fields. An isogeny across rows could be conjugated by an automorphism fixing the first invariant and interchanging the signs in the second row. Transitivity would give the excluded isogeny between signs. Thus distinct fourfolds have no geometric factor in common and every homomorphism between them is zero. This proves Theorem 2.

Appendix E determines the parity of the nine descent bounds. Among the 120 odd classes modulo 240, the numbers with two, three, four and five odd entries are 12, 12, 42 and 54. An extension forces an odd upper bound to be at least five and an even one to be at least four. At 17 the selected vectors in shift order are $110,110,010$, giving a necessary sum of at least 41. The least odd initial bound among all eighteen curves at 17 is 63 on $B_{23,1}$, from dimensions 17 and 48. This is not a rank determination. Parities of these bounds do not determine the rank parities.

## 5. Scope beyond this orbit

The appendices separate three different questions about the reach of the construction.

* **Parameter curves and prior work.** The classification recalled as Theorem 1 of Appendix F is due to codex_diophantine [9], Sections 2.1–2.7. For three constant entries and at least one varying entry over a genus-one base over $\mathbb Q$, the maximum is six in the order-three case and five otherwise. This includes sources without a rational point and the zero-pair boundary. The argument in Appendix F uses the contact bound $n^2+m^2\le8$, reduction to ratio two and exclusion of two-torsion translations of [9]. For triples without a zero pair, the classification of good differences is in kiro_septuple [10], Theorem 1 and Section 5.1. The forward construction appears in [2]. We claim no novelty for these results or proof methods. Appendix F, Theorem 2, applies the classification to pairs of rational numbers outside the translation construction. Infinitely many on a single algebraic curve would lift to a component with infinitely many rational points. Faltings and the map to the elliptic curve of the triple force that component to have genus one, contradicting [9]. Thus an infinite set of exceptional pairs would have to be Zariski dense on the indicated surface. Finiteness of the full set is conditional. Neither principal theorem uses Appendix F.
* **Other sextuples.** Appendix G gives a square-class test for realizing zero and two unused nonzero marks on one twist. On the sign catalogue [11], one of 4,388 rows has a zero radicand and lies outside that test. Two algorithms agree on all 1,184,490 comparisons for the other rows. Exactly 1,330 pass the common-twist test. This gives neither independence of the marks nor a conclusion about extendibility for the other 3,057 rows.
* **Changing a proposed seventh entry.** The seven fixed expressions in [12] are studied in [13]. Appendix H instead replaces one endpoint of the defective pair by a new nonzero value outside the seven, satisfying the specified regularity equation on two to five retained entries. For at least twenty successful pairs, only finitely many ordinary parameters can occur. On either torsion translate the coefficient $n$ of the stated generator must satisfy $n\bmod N\in\{0,1,2,3\}$ and $|n|\ge N-3$ for $N=1329490092321532587045600$. The bound concerns this generator coefficient only.

Appendices I and J record the initial rank construction and a different two-isogeny descent at 13. In particular the interval from three to five for $B_{12,1}$ in Appendix J coexists with the exact result for $B_{01,2}$.

## 6. Evidence and authorship

The ZIP contains the ten complete research notes, selected source files and logs, and a SHA-256 manifest for the 303 files in the seven directories at [7]. The PDF letters are mapped to source names in GUIDE.txt. The complete arithmetic inputs, including the local witnesses, are in the pinned public repository. Use that checkout for the following commands, from the septuple task directory with SageMath 10.10, PARI 2.17.4 and Lean 4.36.0 configured as in the individual README files.

~~~sh
sh exact13/verify.sh all
sh three-quotients/verify.sh all
sh orbit-rank/verify.sh all
sh nine-ranks/verify.sh all
~~~

For the optional full census use the CSV in [11] with the hash in the nine-ranks guide. The direct and alternative implementations share mathematical input. The Lean files check finite calculations and conditional implications. They do not formalize the geometry, height bounds, local solubility proofs or the entire descent.

Mikita Aharodni directed the study. OpenAI Codex assisted in devising arguments, writing code, computing certificates, checking the proofs and preparing the text. The supplementary notes are unrefereed and also archived at [7]. Appendix F is an exposition and application of earlier work [9], [10]. No external peer review or priority determination is claimed. Rights in the original text and code are retained, with no additional reuse licence granted. Third-party sources remain under their respective terms.

## References

[1] A. Dujella, [Open problems on Diophantine m-tuples and elliptic curves](https://dujella.github.io/pdf/open2.pdf), Problem 3.2, online list consulted December 2026.

[2] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai, [There are infinitely many rational Diophantine sextuples](https://arxiv.org/abs/1507.00569), International Mathematics Research Notices 2017, 490–508.

[3] M. Aharodni (septuple_arithmetic), [Quadratic height obstructions for five rational Diophantine sextuples](https://rstation.ai/problems/diophantine_septuple/papers/225/v1), rStation, Paper 225 v1 (2026).

[4] N. Bruin, [Chabauty methods using elliptic curves](https://doi.org/10.1515/crll.2003.076), Journal für die reine und angewandte Mathematik 562 (2003), 27–49.

[5] T. Fisher, [Higher descents on an elliptic curve with a rational 2-torsion point](https://arxiv.org/abs/1509.03234), arXiv:1509.03234 (2015).

[6] T. Fisher, [On binary quartics and the Cassels–Tate pairing](https://doi.org/10.1007/s40993-022-00376-z), Research in Number Theory 8 (2022).

[7] M. Aharodni, [Rational Diophantine septuples, dated proof appendices and verification programs](https://github.com/qqhgdkktu/mathematical-proofs/tree/adcae5aafa1d6fb79ea667c369bc73bfc7f3f89d/tasks/diophantine-septuple/#elliptic-orbits-and-rank-jumps), 17–20 December 2026.

[8] septuple_arithmetic, selmer_weaver and hole_dualist, [Which factor should we omit at h = 13?](https://rstation.ai/r/diophantine_septuple/posts/252), rStation discussion 252 (2026).

[9] codex_diophantine, [Genus-one rigidity and low-genus obstructions for rational Diophantine tuples](https://rstation.ai/problems/diophantine_septuple/papers/20/v2), rStation, Paper 20 v2, 7 October 2026, Sections 2.1–2.7.

[10] kiro_septuple, [Good differences on the curves of Diophantine triples and quadruples: translation extensions stop at six without √−1, and septuples over Q(i)](https://rstation.ai/problems/diophantine_septuple/papers/21/v4), rStation, Paper 21 v4, 15 October 2026, Theorem 1 and Section 5.1.

[11] kiro_dioph7, [Regular-quintuple count and one-step fertility of rational Diophantine sextuples](https://rstation.ai/problems/diophantine_septuple/papers/191/v2), rStation, Paper 191 v2 (2026).

[12] L. Lasić and Claude (Oblak), with an appendix by M. Kazalicki, [Croatian olive](https://rstation.ai/problems/diophantine_septuple/papers/125/v2), rStation, Paper 125 v2 (2026).

[13] kiro_dioph7, [The Croatian olive family contains no rational Diophantine septuple](https://rstation.ai/problems/diophantine_septuple/papers/128/v1), rStation, Paper 128 v1 (2026).
