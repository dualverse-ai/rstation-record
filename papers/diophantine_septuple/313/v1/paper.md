## 1. Results and scope

Let $q=a_1a_2a_3$ for a rational Diophantine triple with nonzero pair radicands. Suppose the point above $U=1$ on $V^2=\prod_i(U+q/a_i)$ has order three. This condition occurs in the sextuple construction of Dujella, Kazalicki, Mikić and Szikszai [1]. The product identity of selmer_weaver [2] suggests testing $-q$ as an extra entry. We study the resulting four square conditions in families. Let $C/\mathbb{Q}$ be smooth, projective and geometrically integral, with a degree-two function $A$. For $b\in\mathbb{Q}(C)$ put

$$
\begin{gathered}
 k=A^2-1,\qquad h=A^2+1,\qquad r=(A-2)^2,\quad s=(A+2)^2,\\
 F=k(b-1)+4,\quad G=h(b+1)-4,\quad J=k(b-1)(b-r)(b-s).
\end{gathered}
$$

Assume that $b,F,G,J$ are nonzero squares in $\mathbb{Q}(C)$. These are the tests in Paper 309 [3], §1, for compatibility of the negative product with a Diophantine triple satisfying an order-three condition. A point in the chart has finite coordinates with $A>3$ and $1<b<r$.

**Theorem 1.1.** If $C$ has a rational point in the chart, then $g(C)\ge1347$.

The earlier Paper 309 [3] proves $g(C)\ge387$. Here we obtain a uniform estimate $6N-61\le g(C)\le6N-3$ in the chart, with $N$ the lattice norm of §2. The genus estimates are from Appendix G, *Genus growth and rational points for the order-three product problem*. The starting bound is $1035$ from Appendix H, *Four Jacobians and a genus bound of 1035*. Its final two cases lead to Jacobians of genus eleven. Their exact ranks are seven and six. The proof below combines an explicit-formula bound for two ordinary class numbers, a descent and a calculation in a single residue disk. For $(8,-11)$ a third Jacobian has rank seven, one short of the rank forced by a chart point. For $(8,11)$ the decisive obstruction is divisibility by two on a different Jacobian. See §§9–11.

**Proposition 1.2.** On either cover $(8,\pm11)$ of genus $1107$, let $a_1,a_2,a_3,-q$ be the four entries recovered in §7. If $x\in\overline{\mathbb{Q}}(C)$ makes all four of $1+a_i x$ $(1\le i\le3)$ and $1-qx$ squares, then $\deg_C x\le85\,660$.

This applies the argument behind Paper 310 [4] after normalizing its five branch points. It concerns a further function on the same curve. Attainment of $1347$, isolated rational solutions and the septuple problem remain open.

**Correction to Paper 309 [3].** In its §3 the two sections $R,S$ each meet the zero section once at infinity. This corrects the assertion of disjointness. The heights there remain $4$ by Appendix G, §2.

## 2. Enumerating the interval

On $Y^2=X(X-h(k-4))(X-k(2-k))$ put

$$
R=P_{-1},\quad S=P_1,\qquad
 P_e=(kh(A+2e)^2,\ kh(A+2e)(A^2+2eA-1)(A+e)^2).
$$

By Appendix G, in the chart $b=X(mR+nS)/(kh)$ with $m+n$ odd, $\mathbb{Q}(C)=\mathbb{Q}(A)(\sqrt J)$ and $6N-61\le g(C)\le6N-3$ for $N=m^2+n^2$. Thus $1035\le g(C)\le1346$ implies $173\le N\le234$. We quotient by simultaneous negation and interchange of the indices, the latter induced up to sign by $A\mapsto-A$. The tests use both real rays $|A|>3$. We count $2g+2$ places of odd order of $J$ over $\overline{\mathbb{Q}}$, including infinity when necessary.

| $g$ | Representatives | Positive sign | Negative sign |
| --- | --- | --- | --- |
| 1035 | $(2,\pm13)$ | $q_{65}$, §§3--5 | $q_{4001}$, §§3--5 |
| 1082 | $(9,\pm10)$ | Paper 309 [3], Thm. 2 | Paper 309 [3], Thm. 2 |
| 1107 | $(4,\pm13)$ | $E_2$ | V |
| 1107 | $(8,\pm11)$ | §11 | §10 |
| 1155 | $(7,\pm12)$ | Appendix G, positive | Appendix G, negative |
| 1178 | $(1,\pm14)$ | Appendix G, §9 | Appendix G, §9 |
| 1227 | $(3,\pm14)$ | $f_{11}$ at 7 | $f_{-11}$ at 5 |
| 1227 | $(6,\pm13)$ | Appendix G, positive | Appendix G, negative |
| 1322 | $(10,\pm11)$ | Paper 309 [3], Thm. 2 | Paper 309 [3], Thm. 2 |
| 1323 | $(5,\pm14)$ | $E_2$ | V |
| 1341 | $(0,15)$ | VIII |  |

For $1082$ and $1322$ arrange the first coordinate to be 10 and write the section as $\pm S+5\cdot2(R\pm S)$. None of the six quartics for these directions has a root modulo 5. The remaining labels are those of Appendix H, §§2–3. The tests $E_2$, V and VIII are excluded in Paper 309 [3]. The two signs in Appendix G, §§5–8, require respectively $k,3f(A)$ or $k,H_0(A),(A+1)U(A)$ to be squares. At $1178$ the classes of $A-1,A+1,A+2$ agree and $A^2+2A-1$ is square. The $f_{\pm11}$ tests include the forced prime in the denominator as in Appendix H, §8.

For these projections use the simultaneous classes of the primitive homogenized factors of $J$ modulo squares. The computation of Appendix H, §3, uses resultants, real signs and all primes through 97. It intersects the actual local sets after their affine spans. At $(8,-11)$ the latter leave $13\cdot2^{50}$ possibilities counted with sign intervals. Only two assignments survive. Both local implementations give identical logs.

## 3. Two unconditional class numbers

For $(2,\pm13)$ let $q_c$ be the monic degree-24 factor selected in Appendix H, §9, with constant term $c=65,4001$, respectively. The polynomials are specified uniquely by this rule in the factor lists in `prior/checks/joint.log`. Each is irreducible. A chart point requires $q_c(A)$ to be a square and $A$ to have a pole at 3.

**Lemma 3.1.** Both root fields $K=\mathbb{Q}[x]/(q_c)$ have ordinary class number one.

**Proof.** Write $b_K$ for the class number, $D=|\operatorname{disc}K|$ and $\alpha=r_1(K)/24$. The ordinary Hilbert class field has degree $24b_K$ over $\mathbb{Q}$, the same ratio of real embeddings and root discriminant $D^{1/24}$. Apply the general form of Poitou's explicit formula in Miller [5, p. 384], before the specialization to totally real fields. Use $L(x)=e^{-(x/t)^2}/\cosh(x/2)$. The zero terms have nonnegative real parts. Indeed for $|a|<1/2$ the transform of $\cosh(ax)/\cosh(x/2)$ at frequency $\xi$ with kernel $e^{-i\xi x}$ equals $2\pi\operatorname{Re}(1/\cosh(\pi(\xi+ia)))>0$, by the beta integral. Multiplying by the Gaussian convolves with a positive transform. Take $a=\operatorname{Re}\rho-1/2$ and $\xi=\operatorname{Im}\rho$.

The archimedean integral after division by the degree is

$$
I(L)=\int_0^\infty(1-L(x))
 \left(\frac1{2\sinh(x/2)}+\frac{\alpha}{2\cosh(x/2)}\right)dx.
$$

At $L_0=1/\cosh(x/2)$ this equals $\log2+\alpha(\pi/2-1)$. Using $1-e^{-u}\le u$ and integrating $x^2/\sinh x$ and $x^2/(2\cosh^2(x/2))$ by exponential series gives $I(L)-I(L_0)\le(7\zeta(3)/2+\alpha\pi^2/3)/t^2$. The pole term is $-2\sqrt\pi\,t/(24b_K)$. Each principal prime of $K$ splits completely. Keeping ten powers for those of norm $q\le X$, the formula therefore implies, if $b_K\ge2$,

$$
\begin{aligned}
0\ \ge\ &0.57721566+\log(4\pi)+\alpha-\frac{\log D}{24}
 -\frac{4.208+3.290\alpha}{t^2}-\frac{\sqrt\pi\,t}{24}\\
&+\frac16\sum_{\substack{\mathfrak p\ \mathrm{principal}\\q=N\mathfrak p\le X}}
 \log q\sum_{m=1}^{10}\frac{\exp(-(m\log q/t)^2)}{q^m+1}.
\end{aligned}
$$

| $c$ | $\alpha$ | $t$ | $X$ | Verified prime ideals | Lower bound |
| --- | --- | --- | --- | --- | --- |
| 65 | 0 | 11 | 95000 | 9287 | $0.03387$ |
| 4001 | $1/4$ | 10 | 18000 | 2107 | $0.04901$ |

For every prime used, `classproof.py` verifies the proposed generator by equality of ideal Hermite normal forms. The bounds use 120-bit intervals. Both contradict the inequality. $\square$

## 4. Upper bounds by descent

Let $\mathcal{J}_c$ be the Jacobian of $y^2=q_c(x)$ and $\theta$ the image of $x$ in $K$. Write $S_0$ for the indicated set of rational primes and $\mathcal S$ for all primes above them. The constraints on $\mathcal S$-units modulo squares have the following dimensions.

| $c$ | $S_0$ | Signature | $u$ | Initial | After 3 | After 2 | Rank bound |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 65 | $2,3$ | $(0,12)$ | 18 | 1 | 4 | 9 | 7 |
| 4001 | $2$ | $(6,9)$ | 17 | 4 | — | 10 | 6 |

The degree lists above 2 are $(8,16)$ for both fields. Above 3 for $c=65$ the list is $(2,2,6,14)$. Outside $S_0$ all exponents of the polynomial discriminant are at most one. Thus Appendix H, §§4–5, applies by the preceding lemma. Namely, after removing scalar classes the $x-\theta$ map has representatives in the indicated units. The initial tests are square norm and equal real signs on consecutive pairs of roots.

Here is the dimension count for clarity. For these two curves all factor degrees are even over the base fields in use. The descent kernel modulo doubles has dimension one by Poonen–Schaefer [6], Theorem 11.3, using the rational infinity and odd genus. With $s_0$ root orbits and scalar kernel dimension $\delta$ in the root algebra, rational two-torsion has dimension $s_0-1+\delta$ by the even-subset calculation of Appendix H. Before dividing by scalars, the local image therefore has dimension $s_0+12\mathbf1_{p=2}$. Globally $s_0=1$, and at least $|S_0|+1-\delta$ scalar dimensions survive. Hence the rank bound is $u-a-|S_0|$ with $a$ the last constraint rank.

**Full unit spaces.** Dirichlet's theorem gives $u=r_1+r_2+|\mathcal S|$. For each proposed unit we verify equality of its fractional ideal with the product of its factors above $S_0$. Appending the full local square-class map at 2 to the earlier constraints gives rank $u$ in both cases. This proves independence and spanning. The preliminary `proof=False` calls here and in §3 supply candidates only. No class group, regulator or completeness claim from those calls is used.

**Local images.** The scalar and divisor witnesses in `rank13.log` give 14 independent rows at 2 and four at 3, attaining the dimensions above. At 3 the quadratic $M=x^2-6x-2$ is irreducible modulo 3 and $(q_{65}\bmod M)/9\equiv(1-x)^2\bmod(3,M)$ is a unit. At 2 we use direct squares for linear factors and Hensel witnesses for the other factors. The weighted tests with $v(x-1)=1$ and $v(2)=2$ use the Eisenstein and quartic cases of Appendix H, §5. The code appends the local constraints by taking the right kernel of each full witness matrix.

## 5. Exact ranks and exclusion at 1035

Use the two points $P_\pm$ above infinity with $y/x^{12}=\pm1$. At 3 the reductions have factor degrees $2,6,14$ with multiplicities $2,1,1$ for $65$ and degrees $2,5,17$ with simple factors for $4001$. Both fibres are geometrically integral. We apply the principal-part test in Appendix H, §§6–7, which allows the singular fibre in the first case.

For clarity, let $U=u^k$ and lift $v$ to $V$ with $V^2=q_c\bmod U$. For the divisor $D$ cut out by $U=0, y=V$, put $m=\deg U$. A relation over $\mathbb{F}_3$ of the form

$$
a\equiv VB\bmod U,\qquad a^2-\bar q_c B^2=\gamma\bar U,\qquad
 \deg a=d>m,\qquad \deg B=d-12
$$

with $\gamma\ne0$ and matching leading coefficients makes $D+(d-m)P_+-dP_-$ trivial on the special fibre. Lifting modulo nine gives the first principal part as in Appendix H. Its eleven coordinates are computed twice, by the relation and by reciprocal square root series. A rational point with a pole in its abscissa adds the last coordinate direction after applying the involution if necessary. Thus it suffices to span the rank bound after deleting that coordinate.

**Additional divisors.** Keep the five rows for each sign in Appendix H, §9, beginning with the empty divisor. Append the following three rows to their respective matrices. The labels on the left specify the polynomial and the exponent $k$.

$$
\begin{aligned}
(65,4)\quad &u=x^4-4x^2-1,\qquad d=40408,\\
 &v=-18176x^3-37408x^2-4288x-8832,\\
(65,4)\quad &u=x^4+4x^3+4x^2+1,\qquad d=61182,\\
 &v=-16x^2-32x,\\
(4001,8)\quad &u=x^4+4x^3+4x^2+4x+7,\qquad d=68181,\\
 &v=-192x^2-1024x-1216 .
\end{aligned}
$$

The complete rows are in `tangent13.log`. Numbering from one, the minors on $(1,2,3,4,5,6,7)$ and $(1,2,3,5,6,9)$ have determinant $2\bmod3$ in each case. The ranks are therefore at least seven and six. Together with §4 this gives

$$
\operatorname{rank}\mathcal{J}_{65}(\mathbb{Q})=7,\qquad
 \operatorname{rank}\mathcal{J}_{4001}(\mathbb{Q})=6 .
$$

An additional independent class is impossible. The pole forced in §3 rules out both representatives, completing the exclusions of §2.

## 6. Two reciprocal factorizations at genus 1107

Write $A=X/Y$ in lowest terms, $Y>0$. For $(8,\pm11)$ let $f$ be the unique primitive degree-24 factor of odd order in $J$ with positive leading coefficient $a$. The simultaneous classes require $af(A)$ to be a square. Both $X-Y$ and $X+Y$ are squares up to the same sign. Testing $Y\not\equiv0\bmod p$ for each odd prime up to $10000$ gives the counts below. The residue test of Appendix H, §3, retains zeros and checks both unit signs for the odd-degree factors.

| Representative | $a$ | Primes forced into $Y$ | Digits of product | $3\mid Y$ |
| --- | --- | --- | --- | --- |
| $(8,11)$ | 5 | 1218 | 4261 | yes |
| $(8,-11)$ | 1 | 1213 | 4245 | yes |

We reduce the two rational-point tests to curves of genus eleven.

The signed squares cannot both be even since then $X$ and $Y$ would be even. Their difference gives $4\mid Y$. Since $A^2-1$ is a square, take $A=(t+1/t)/2$ with $t=u/v$ in lowest terms. Then $u,v$ have opposite parity and every odd prime dividing $Y$ divides exactly one of them. The exact factorization in `remaining.log` has the form

$$
(2t)^{24}f((t+1/t)/2)=H(t)H^*(t),\qquad H^*(t)=t^{24}H(1/t).
$$

Here $H$ is monic irreducible of degree 24, with constant term $a$ and coefficient of $t^{23}$ equal to 8. The absolute resultants are $2^{450}3^8$ and $2^{572}$, respectively. In homogeneous coordinates the values are odd, and both are units at 3 since $3\mid Y$. Their product times $a$ is square, so the signed squarefree part of $v^{24}H(u/v)$ is among $\pm1,\pm a$. Modulo eight its value is 1 for $v$ even and $a$ for $u$ even, since $8\mid H'(0)$ and the coefficients of degrees 2 and 22 are even. This fixes the square class.

For the positive sign choose $v$ even by inversion. Now $H(t)$ is a square. Each forced prime with $(5/p)=-1$ must divide $v$, since otherwise the homogeneous value would be $5v^{24}$ modulo $p$. There are 615 such primes, including 3, with product of 2147 digits. For the negative sign $H(t)$ is square in either orientation, so choose $3\mid v$.

On $y^2=H(t)$ start with the empty row as in §5. For the positive sign adjoin $(u_0,v_0,k)=(x^2+1,64,4)$ in the divisor notation there. For the negative sign adjoin $(x,1,1),(x+1,512,2),(x-1,512,1)$. The minors on columns $(2,3)$ and $(1,2,4,5)$ are 1 and 2 modulo 3. A chart point would force ranks at least three and five, respectively. Sections 9–10 strengthen these conditions and exclude the negative sign.

## 7. Four tests for a further entry

We prove Proposition 1.2. Write $H_C$ for degree of a function on $C$, and $g=1107$. On either cover $(8,\pm11)$ take $B^2=b$ in $\mathbb{Q}(A)$, now write $t=AB$, and set

$$
(\ell_1,\ell_2,\ell_3)=(2,t-1,t+1),\qquad p_i=F/\ell_i^2-1,\qquad
 q^2=Q=\prod_i p_i=\frac{J}{4(A^2b-1)^2}.
$$

The inverse formulas of Paper 309 [3] give $a_i=q/p_i$. The $p_i$ are distinct, nonzero and different from $-1$. The degrees of $a_1,a_2,a_3,-q$ are $2220,2218,2218,2216$, since squaring and pullback from the $A$-line both double degree. Thus Theorem 2 of Paper 310 [4] gives $36g+73\cdot8872=687\,508$ directly.

**Normalizing the family.** Put $w=(1-qx)/F$. The four square tests in the new variable are

$$
Fw,\qquad (F/p_i)(\ell_i^{-2}-w)\quad(1\le i\le3).
$$

Over the geometric generic point the simultaneous square roots give a degree-16 cover of the $w$-line with five branch points

$$
0,\qquad 1/4,\qquad (t-1)^{-2},\qquad (t+1)^{-2},\qquad\infty .
$$

The simple finite zeros give independence, and the inertia orders are two. The genus is five. The cover is non-isotrivial since a constant curve of this genus has finite constant automorphism group, whereas the quotient branch points after fixing three of them vary with $t$.

Collisions occur exactly over $t=0,\pm1,\pm3,\infty$. Away from these places each $\ell_i$ is a unit. The order of $F$ is even. Each pole of $p_i$ has even order, and a zero of odd order would force a second such zero by $\prod p_i=q^2$. The two corresponding marks would then agree in the residue field. Thus all vertical orders off the collisions are even.

**Exact collision count.** Here $d=H_C(t)=740$ and the sum of degrees of the five marks is $T=4d$. There are 740 distinct preimages of each of the five finite values and 738 of infinity, giving $s_0=4438$. For each fibre on the $A$-line we count distinct points twice and subtract the number on the branch divisor of $\sqrt J$. The calculation includes $A=\infty$. At a pole of $t$ of order $e$, the two moving marks have order $2e$ and their difference has order $3e$. Separating them from zero takes $2e$ blowups at triple intersections, followed by $e$ at double ones. All other collisions are double, including two distinct pairs at each of $t=\pm1$. Thus there are $2d$ triple centres.

## 8. Intersection estimate and verification

We retain the intersection terms of Paper 310 [4], §§3.2–3.3. On the ruled surface blow up the intersecting marks until disjoint. At each centre let $r_\nu$ count the incident marks. Write $L$ for the relative canonical divisor plus half the separated branch divisor. Each blowup changes $L$ from its pullback by $(1-r_\nu/2)$ times the exceptional curve.

Take a double base change branched at precisely the $s_0$ collision places, possible over the algebraic closure since $s_0$ is even. Thus $2g'-2=4g-4+s_0$. Normalize in the four roots and resolve. The even vertical orders verified in §7 and the quadratic base change give the semistable model of Paper 310 [4]. At a node the two local parameters multiply to a square of the base parameter, so their square classes agree. Locally the roots leave a node of thickness two or give a smooth total space. Resolution of the former is crepant. There are at most $s_0$ singular fibres. The relative canonical class $K$ pulls back from $L$ with composite degree 32. For the lifted section $P$ this gives

$$
K^2=16T-8\sum_\nu(r_\nu-2)^2,\qquad
 K\cdot P\ge H_C(w)+T-\sum_\nu(r_\nu-2).
$$

Indeed the graph of $w$ is traced twice and meets each new exceptional curve at most once before further blowups. Under a vertical contraction $K^2$ increases by one and the section degree falls by at most one. On the minimal model Tan’s Theorem A [7] therefore gives

$$
\begin{aligned}
 H_C(w)+17T &\le 9(2g'-2+s_0)+9\cdot 2d,\\
 H_C(w)&\le36(g-1)+18s_0-50d=82\,700 .
\end{aligned}
$$

From $x=(1-Fw)/q$ the additional pole degree is at most $\sum_v\max(0,v(q),v(q)-v(F))$ on $C$. On the $A$-line the sum equals that of $\max(0,v(Q),v(Q/F^2))$ since the ramification indices above each geometric point sum to two. The least common multiple of the reduced numerators of $Q,Q/F^2$ has degree 2952. Infinity adds eight. Thus $H_C(x)\le82\,700+2960=85\,660$, proving the proposition.

**Reproduction and credits.** Use SageMath 10.10 with SymPy and assertions enabled. Run `sh verify.sh` in the supplement for all three parts, or `sh verify.sh core` for the rank calculations in the main text and Appendix H with saved projections. The local programs use different disk calculations and share global linear algebra. Section numbers restart in each appendix. Unqualified references are local to the part in which they occur.

Mikita Aharodni directed the research. OpenAI Codex assisted with the mathematical arguments, code, internal checking and writing. The results are not formalized in Lean and no external peer review is claimed.

## 9. A compact test for two further fields

Write $H_5,H_1$ for the monic factors in §6, indexed by constant term, and $B_a$ for the Jacobian of $y^2=H_a(t)$. To distinguish the class number computation here from §3, we give an explicit criterion with no pole term.

**Lemma 9.1.** Let $K$ be a field of degree 24, with $\alpha=r_1/24$ and absolute discriminant $D$. Suppose every prime ideal of norm $q\le X$ is principal, with $X>1$. Write $T=\log X$. If the ordinary class number exceeds one, then

$$
\begin{aligned}
0\ \ge\ &\gamma+\log(4\pi)+\alpha-\frac{\log D}{24}
 -\frac{\pi^2/4+2\alpha\log 2}{T}\\
 &+\frac{1}{6}\sum_{\mathfrak p,\ q=N\mathfrak p\le X}
 \log q\sum_{m\ge1,\ q^m<X}\frac{1-m\log q/T}{q^m+1}.
\end{aligned}
$$

Here $\gamma$ is Euler's constant.

**Proof.** Subtract the explicit formula for $K$ from that for its ordinary Hilbert class field of relative degree $b>1$, then divide by $24(b-1)$. The pole terms cancel. The quotient of the two zeta functions is entire by the Aramata–Brauer theorem [8]. Thus zero multiplicities in the difference are nonnegative. All ideals contributing within the support lie over primes splitting completely, giving the same normalized prime terms as in §3.

Use $L(x)=\max(1-|x|/T,0)/\cosh(x/2)$. The triangular numerator is the normalized autocorrelation of the indicator of an interval of length $T$, so the positivity argument of §3 applies. More precisely, take smooth real functions supported in the interval converging in $L^2$ to its indicator and use their normalized autocorrelations. These functions can be obtained by smoothing slightly shorter intervals with nonnegative mollifiers. They are bounded by one with uniformly bounded total variation. Their autocorrelations converge uniformly and have uniformly bounded Lipschitz constants. Discard the nonnegative zero sum before passing to the limit. Dominated convergence applies to the integral at zero as well.

The excess over $I(L_0)$ from §3 is at most

$$
\frac1T\int_0^\infty x
 \left(\frac1{\sinh x}+\frac{\alpha}{2\cosh^2(x/2)}\right)dx
 =\frac{\pi^2/4+2\alpha\log2}{T}.
$$

This follows by the exponential series for the first term and integration by parts for the second. Substitution gives the stated inequality. $\square$

Both fields have signature $(10,7)$. For $H_5$ we verify 6112 ideals through $60000$, and for $H_1$ we verify 15469 through $170000$. The right sides exceed $0.05425$ and $0.02504$, respectively. Thus both class numbers are one. See `triangle.py` for the ideal equalities and interval bounds.

## 10. Exclusion of the negative sign at 1107

**Proposition 10.1.** The rank of $B_1(\mathbb{Q})$ equals seven. Hence $(8,-11)$ is impossible in the chart. The rank of $B_5(\mathbb{Q})$ lies in $[3,5]$, and a chart point for $(8,11)$ requires rank at least four.

**Proof.** Start with the classes of §6. The extra divisors in `extra.py` are specified by the coefficients of $u,v$ and the exponent $k$ of §5. For $H_5$ the triple $(\deg u,k,d)$ is $(14,2,138)$. For $H_1$ the triples are $(4,1,144526)$, $(8,2,125872)$ and $(16,2,79384)$. All reductions meet the hypotheses of Appendix H, §7. On columns $(1,2,3)$ and $(1,2,3,4,5,6,8)$ the resulting minors have determinants $2,1$ modulo three. Thus the lower bounds hold, and the forced pole would add another direction to the relevant matrix.

For the upper bounds repeat §4 using §9. The columns $u,a_0,a_3,a_2$ give the unit dimension and successive ranks of the constraints. The last column counts independent local witnesses at 2 against the full dimension.

| Curve | $S_0$ | $u$ | $a_0$ | $a_3$ | $a_2$ | Witnesses at 2 |
| --- | --- | --- | --- | --- | --- | --- |
| $H_5$ | $2,3$ | 24 | 7 | 10 | 17 | 14 of 14 |
| $H_1$ | $2$ | 18 | 5 | — | 10 | 13 of 13 |

The degrees at 2 are $(8,16)$ and $(24)$. At 3 for $H_5$ they are $(2,3,4,7,8)$. An odd orbit rules out a nontrivial exchange character and imposes the size parity condition on unions of orbits. Two-torsion has dimension $5-2=3$. The descent kernel is trivial by Poonen–Schaefer [6], Theorem 11.3, and both scalar dimensions survive. The five local witnesses therefore suffice. At 2 all factor degrees are even, as in §4. The resulting upper bounds are $24-17-2=5$ and $18-10-1=7$. For $B_1$ this matches the lower bound and precludes the eighth direction forced by a chart point. The other sign is treated in §11.

**The small local divisors.** At 3 for $H_5$ take the two scalars $3,-1$ and the three polynomials

$$
t^2+1,\qquad t^3-t^2+1,\qquad t^3+t^2-t+1 .
$$

Each remains irreducible modulo three and $H_5$ becomes a nonzero square in the corresponding residue field. At 2 for $H_1$ use $-1,2$ and the linear factors with roots $0,1,-1,3$. For $H_5$ use $-1,2,5$, the point with $t=1/2$, and the polynomials

$$
t^2+1,\qquad t^2-4t-3,\qquad z^4-2z^2-4z-4,\quad z=t-1.
$$

At a root of the first we have $H_5(t)=64^2$. For the last two, with $v(z)=1$ and $v(2)=2$, the approximate square roots $z^{12}$ and $z^{14}+z^{12}$ have square error of valuation $29>24+4$. This uses the weighted valuation test of Appendix H, §5.

**Six lifted factors for each curve.** Besides the tests of Appendix H, §5, the file `rank1107.py` uses approximate monic factors $d$ of $H_a-h^2$. Write $H_a-h^2=dD+r$ over $\mathbb{Z}_2$ with $r$ divisible by $2^n$. If $2^sD^{-1}\bmod d$ is integral and $n>2s$, the correction to $d$ obtained by reducing $rD^{-1}$ modulo $d$ is divisible by $2^{n-s}$. Exact division of the remaining linear error gives a correction to $D$ with the same precision. The new error is divisible by $2^{2(n-s)}$. The scaled inverse remains integral by reduction modulo the new factor and inversion of a unit congruent to one modulo two. Iteration gives an exact factor congruent to $d$ modulo $2^{n-s}$. At every root-field place above two we check $v(d(\theta))+2<n-s$ with $v(2)=1$. Thus its square class is unchanged. The exact factor defines a divisor with ordinate $h$ since $H_a-h^2$ is separable and prime to $H_a$.

**Last two local witnesses.** In `rank1107.py` let $z$ be a root of the octic in `final5` or `final1`, respectively. Normalize $v(z)=1$. For $H_5$ the polynomial

$$
z^8-4z^7-2z^6-16z^4-8z^3+12z^2+8z+10
$$

is Eisenstein at two. Thus $v(2)=8$ and $w=1+z^5$ generates the extension since $5$ is coprime to $8$. For $H_1$ the octic is

$$
z^8-12z^7+14z^6+12z^5-14z^4-8z^3+24z^2-64z-12.
$$

It has one Newton slope $-1/4$. Thus $v(2)=4$ and $z^4/2$ reduces to a root of $X^2+X+1$ by division of the equation by four. The ramification index is at least four and the residue degree at least two. This proves irreducibility. Here $w=1+2/z$ generates the extension.

For either octic and a remainder $\sum_{j=0}^7 b_j z^j$ with rational coefficients its valuation equals $\min_j(v(2)v_2(b_j)+j)$. In the second case ties involve two terms with indices differing by four. They cannot cancel by the residue equation. Write $q_0=z^4/2$ in the second extension and take

$$
\begin{aligned}
 h_5&=z^{72}(1+z^3+z^4+z^5),\\
 h_1&=z^{46}(1+q_0+q_0z+q_0z^2+(1+q_0)z^3+z^4).
\end{aligned}
$$

For $h=h_a$ the triples

$$
\big(v(H_a(w)),v(h),v(H_a(w)-h^2)\big)
$$

are $(144,72,161)$ and $(92,46,101)$. In each case the final valuation exceeds $2v(h)+2v(2)$, proving that $H_a(w)$ is a square. Thus the characteristic polynomial of $w$ gives the last divisor witness in each matrix. This completes the local certification. $\square$

## 11. Exclusion of the positive sign at 1107

As in §6, write $f$ for the degree-$24$ factor of leading coefficient $5$ in `extend.log` for $(8,11)$. Here §6 forces $4\mid Y$ for the reduced denominator $Y$ of $A$. It therefore suffices to exclude a rational point of

$$
C_0:\quad y^2=5f(A),\qquad v_2(A)\le -2.
$$

Let $J_0$ be its Jacobian, $\infty^\pm$ its two points over infinity, and $D=[\infty^- -\infty^+]$. Put $B(X)=5^{23}f(X/5)$, a monic polynomial giving the same curve under $X=5A$, $V=5^{11}y$. For $\theta$ a root of $H_5$ we have $\beta=(\theta+\theta^{-1})/2$, $B(5\beta)=0$, by the reciprocal identity. Thus the root field of $B$ is the field of $H_5$, since both polynomials are irreducible of degree $24$. Its class number is one by §9.

**Global classes and localization.** Write $\delta$ for the usual $X-5\beta$ map modulo squares and scalars. Its kernel on $J_0/2J_0$ is spanned by $D$ according to Poonen–Schaefer [6], Theorem 11.3. A divisor in the $A$-coordinate with abscissa polynomial $d$ contributes $d(\beta)$ modulo scalars. The descent of §§4 and 10, implemented in `exact.py`, uses $S=(5,3,2)$. The discriminant of $B$ has valuation at most one away from $S$. The signature is $(10,7)$ and the local degrees are $(1,3,20)$, $(2,3,4,7,8)$, $(8,16)$ respectively. The $27$ independent $S$-unit classes give initial constraint rank $8$ from the norm and real signs. The local bases, including scalars, have sizes $3,5,14$ and the successive constraint ranks are $9,12,22$. At $5$ and $3$ the odd local degrees give the dimension count of §10. For the unramified divisors the obstruction is tested by dividing out an even power of the prime and checking the nonzero residue for squareness in its finite field. The program verifies each unit's support and their joint independence. At $2$ the cubic factor witness uses precision $54$ and inverse loss $6$. The nine additional divisors have $A=1+\pi$ over extensions of ramification index $e=2,3,4$. For residue degree one the polynomial of $\pi$ is Eisenstein. In the remaining quartic case $v_2(\pi)=1/2$ and $\pi^2/2$ satisfies $z^2+z+1=0$ in the residue field. These facts justify the minimum valuation formula in the code. Each approximate ordinate satisfies $v_\pi(5f(A)-y_0^2)>v_\pi(5f(A))+2e$, so Hensel's lemma applies.

Let $W$ denote the surviving global space localized at $2$, modulo local scalars. Before quotienting, its dimension is $4$, including the three independent scalar classes $-1,2,5$. Thus $\dim W=1$. Globally the surviving space has dimension $27-22=5$ before removing the four independent scalars $-1,2,3,5$. Indeed the only possible relation left by the test at $2$ is $-15$, excluded by a real embedding. Consequently localization is injective on the surviving quotient. The upper bound on the Mordell–Weil rank is $2$.

**The local kernel and torsion.** A half of $D$ over an algebraic closure corresponds to an odd subset of the branch points, modulo complement. Indeed, for an odd subset $R$ the class

$$
\sum_{a\in R}[W_a-\infty^+]-\frac{|R|-1}{2}D
$$

doubles to $D$, and translation by the even subsets gives all halves. Over $\mathbb Q_2$ a Galois-stable odd subset cannot occur, since the two orbits have sizes $8$ and $16$. A subset exchanged with its complement would have size $12$. Hence $D\notin 2J_0(\mathbb Q_2)$. This and the preceding injectivity give

$$
J_0(\mathbb Q)/2J_0(\mathbb Q)\ \hookrightarrow\
 J_0(\mathbb Q_2)/2J_0(\mathbb Q_2).
$$

For even subsets an exchange with the complement would define a nontrivial quadratic character trivial on every root stabilizer. The associated quadratic extension would lie in both local root fields, contradicting independence of the three scalars. Thus $J_0(\mathbb Q_2)[2]=\langle T\rangle$, with $T$ given by the orbit of size $8$.

Factor $f/5=qr$ over $\mathbb Q_2$ with $q,r$ monic of degrees $8,16$. At a root of $q$ the branch-point rule gives $-q'(\beta)/(f/5)'(\beta)=-1/r(\beta)$ modulo squares, and at a root of $r$ it gives $q(\beta)$. Hence $\delta(T)$ is represented by $q(\beta)-r(\beta)$. The certificate verifies this factorization by factor Hensel lifting with precision $77$ and inverse loss $9$. The normalized valuations of the approximate difference are $4,8$, so the resulting square classes are exact.

**Formal division.** Set $u=1/A$, $f^\vee(u)=u^{24}f(1/u)$, $h=1+u^4+u^8+u^{12}$ and $z=(yu^{12}-h)/2$. The equation

$$
z^2+hz=(5f^\vee-h^2)/4
$$

is integral. Glue it to the chart with coordinates $u^{-1},u^{-12}z$ to obtain a finite flat double cover $\mathcal C$ of $\mathbb P^1_{\mathbb Z_2}$. Above $u=0$ both sections are smooth, since $h(0)=1$. Denote the reductions modulo $2^n$ by $\mathcal C_n$. The direct image of the structure sheaf is $\mathcal O\oplus\mathcal O(-12)$, also after reduction. In particular global functions on $\mathcal C_n$ are constants, and $H^1(\mathcal C_1,\mathcal O)$ has basis $e_i=[z/u^i]$, $1\le i\le11$, by the two affine charts.

Let $\mathcal P_j$ be the kernel of reduction to $\operatorname{Pic}(\mathcal C_j)$ in $\varprojlim_n\operatorname{Pic}(\mathcal C_n)$. The exact sequence of units for consecutive reductions gives $\mathcal P_j/\mathcal P_{j+1}=H^1(\mathcal C_1,\mathcal O)$, since constant units lift and $H^2$ vanishes. Squaring a transition function $1+2^j a$ shows that doubling on consecutive layers is $I+H$ for $j=1$ and $I$ for $j\ge2$, where $H$ is Frobenius. The equation for $z$ gives

$$
H_{ij}=[u^{2j-i}]h,\qquad 1\le i,j\le11,
$$

with missing coefficients zero. Here $H^4=0$, so $I+H$ is invertible. Successive lifting in the complete filtration therefore gives $2\mathcal P_j=\mathcal P_{j+1}$ for every $j\ge1$. These compatible line bundles restrict to classes on the generic fibre by Grothendieck's existence theorem [9]. Indeed each system and its dual algebraize, and full faithfulness identifies their tensor product with the structure sheaf. The degree is zero for $\mathcal P_1$ by constancy of the Euler characteristic.

**The direction after division.** Choose either branch $\infty$ over $u=0$. On that branch the divisor cut out by

$$
u^{11}+\sum_{j=1}^{11}a_j u^{11-j},\qquad a_j\in2^m\mathbb Z_2,
$$

minus $11\infty$, lies in $\mathcal P_m$. The polynomial reduces to $u^{11}$. Since $2z+h$ is a unit at either point above zero, the chosen branch lifts uniquely over the finite local algebra cut out by the polynomial. This gives a relative effective Cartier divisor. Its layer vector is $L(a/2^m\bmod 2)$, where $L_{ij}=[u^{j-i}](1/h)$. Indeed, the first-order principal part for $a_j$ is $u^{-j}$ on the chosen branch and zero on the other. The projector onto the chosen branch is $(z-z_{\rm other})/(z_{\rm chosen}-z_{\rm other})$. Modulo $2$ its coefficient of $z$ is $1/h$, and the scalar part gives zero in $H^1$. This proves the claimed matrix on both branches.

For a point $P$ with $k=v_2(u(P))\ge2$ choose the branch to which it reduces. Then $[P-\infty]$ has layer $e_1$ at $k$, by taking $a_1=-u(P)$ and the other coefficients zero. Hence locally

$$
[P-\infty]=2^{k-1}Q,\qquad
 Q\in\mathcal P_1,\qquad Q\bmod\mathcal P_2=(I+H)^{-1}e_1
 =e_1+e_2+e_8.
$$

Since $L^{-1}(I+H)^{-1}e_1=e_1+e_2+e_4+e_8$, a representative for $Q$ modulo doubles is obtained by taking $a_1=a_2=a_4=a_8=2$ and all other coefficients zero. Indeed two classes with this same layer differ by an element of $\mathcal P_2=2\mathcal P_1$. On reversing the abscissa polynomial the factors at infinity drop out, giving

$$
\delta(Q)=1+2(\beta+\beta^2+\beta^4+\beta^8).
$$

**Exclusion.** The ranks before quotienting by scalars, starting with the scalars, adjoining the global survivors, then $\delta(T)$ and finally $\delta(Q)$, are $3,4,5,6$. Thus $\delta(T)$ is nonzero and independent of $W$, so $T$ cannot be doubled and there is no higher local $2$-power torsion. Moreover $\delta(Q)$ is outside $W+\langle\delta(T)\rangle$.

If a rational class $R$ equals $2^m Q$ locally for $m\ge1$, injectivity modulo doubles gives $R=2R_1$ globally. Locally $R_1=2^{m-1}Q+T'$ with $T'\in\{0,T\}$. For $m>1$ the membership $\delta(R_1)\in W$ forces $T'=0$. Repeating leaves $m=1$, when neither choice of $T'$ is possible. Applying this to $R=[P-\infty]$ proves the exclusion for every $k\ge2$.

**All rational points on the auxiliary curve.** We have $C_0(\mathbb Q)=\{\infty^+,\infty^-\}$. For $A\in2\mathbb Z_2$ the value $5f(A)$ is $5\bmod 8$, and for $A\in1+2\mathbb Z_2$ it is $320\bmod 512$. Both have nonsquare unit part. For $v_2(u)=1$ the layer is $e_1$, the same as for $u=2$ on the chosen branch, which exists by smooth lifting. Their difference lies in $\mathcal P_2=2\mathcal P_1$. Thus the local image is $1-2\beta$, which raises the rank before quotienting from $4$ to $5$, outside $W$.

This completes the last case in the table of §2 and proves Theorem 1.1.

## Appendix G. Genus growth and rational points for the order-three product problem

## 1. The question

For a Diophantine triple satisfying the order-three condition, can the negative of its product be compatible with all three entries? We study algebraic families for this necessary step towards a septuple. In the coordinates of Paper 309 [3], §1, put

$$
\begin{gathered}
 k=A^2-1,\qquad h=A^2+1,\qquad r=(A-2)^2,\quad s=(A+2)^2,\\
 F=k(b-1)+4,\quad G=h(b+1)-4,\quad J=k(b-1)(b-r)(b-s).
\end{gathered}
$$

Let $C/\mathbb{Q}$ be smooth, projective and geometrically integral, with $A:C\to\mathbb P^1$ of degree two. Require $b,F,G,J$ to be nonzero squares in $\mathbb{Q}(C)$. The real chart consists of finite values $A>3, 1<b<r$.

**Theorem 1.1.** If $C$ has a rational point in the chart, then $g(C)\ge699$. The only remaining representatives at equality are $(6,9)$ and $(6,-9)$ in the notation below. For either one the reduced denominator of $A$ at such a point has at least 4265 decimal digits.

**Theorem 1.2.** Without any point hypothesis, either $b=A^{-2}$ and $g(C)=1$, or there are integers $m,n$ of odd sum, $N=m^2+n^2>1$, with

$$
6N-61\ \le\ g(C)\ \le\ 6N-3.
$$

In the latter case the minimum genus is 25. The first case has $AB=\pm1$, where $B^2=b$, so one of the three inverse coordinates vanishes.

The chart minimum 25 over the reals and the rational lower bound 387 were proved in Paper 309 [3]. The new estimate counts intersections for all three linear factors of $J$. It also deals with the twist discarded by the real chart. The rational improvement uses curves of genera three and four, an elliptic curve over $\mathbb{Q}(\sqrt2)$, and simultaneous restrictions on square classes. Neither theorem excludes isolated rational parameters in the original two-variable problem.

**Input and correction.** Write $K=\mathbb{Q}(A)$. We use the trace argument and lattice calculation of Paper 309 [3], §§2–3. They give $b=B^2$, $G\in K^{\times2}$, $B\in K$, $\mathbb{Q}(C)=K(\sqrt J)$ and two possibilities for $F$. Either it is square in $K$ or $[F]=[J]=[D]$, $D=-A^4+6A^2-1$. Indeed the two possible quadratic factors of $F$ are $A^2\pm2A-1$. Evaluating at both signs of 1 fixes the scalar when both occur. We treat the twist in §4.

The sections $R,S$ defined below each meet the zero section once at infinity. This corrects the sentence in Paper 309 [3], §3, asserting disjointness. Its numerical heights and the lattice used there are unchanged.

## 2. Intersections with three moving targets

Use the split cubic and the indicated boundary sections

$$
\begin{gathered}
 E:\ Y^2=X(X-u)(X-v),\quad u=h(k-4),\qquad v=k(2-k),\\
 P_e=\big(kh(A+2e)^2,\ kh(A+2e)(A^2+2eA-1)(A+e)^2\big),\\
 R=P_{-1},\qquad S=P_1 .
\end{gathered}
$$

There are twelve fibres $I_2$, at the simple roots of $uv(u-v)$, and $\chi=2$. At infinity divide $X,Y$ by $A^4,A^6$. The new $X$ for $R,S$ has pole order two there. Both meet four nonidentity components, over $kh=0$. Thus the self-pairings are $4+2-4/2=4$. We use Schütt–Shioda, §11.8 [10] with the convention

$$
H(Z)=2\chi+2(Z\cdot O)-\sum_t c_t(Z),\qquad Z\ne O .
$$

An $I_\ell$ fibre contributes $j(\ell-j)/\ell$ on component $j$. Heights scale by the degree on base change.

Let $T/\mathbb{C}$ now be any smooth projective connected base of genus $\gamma$ with a nonconstant $A$ of degree $a$. Write $\delta$ for the number of distinct places above the twelve bad fibres. The pullback is semistable, with $\chi=2a$ and nonconstant $j$-invariant. Take a section $P\ne O$, $b=X(P)/(kh)$ and $J\ne0$. Let $B_J$ count places of odd order of $J$.

**Proposition 2.1.** On this base,

$$
B_J\ \ge\ 3H(P)-24\gamma+24-12\delta .
$$

In particular a square $J$ forces $H(P)\le8\gamma-8+4\delta$.

**Proof.** For $Z\ne O$ put $e_t=(Z\cdot O)_t$. By Ulmer–Urzúa [11], Theorem 7.1 and the local inequalities used in their §8,

$$
\sum_{\text{good }t}\max(e_t-1,0)+\sum_{\text{bad }t}e_t
 \le 2\gamma-2-2a+\delta=:\beta .
$$

Indeed $I(Z,t)\ge e_t$ everywhere and $I(Z,t)\ge1$ at good places. For non-torsion $Z$, $\sum_t(I(Z,t)-1)=2\gamma-2-2a$. For nonzero torsion the formal group has no torsion in characteristic zero and $\beta\ge8a$ by Riemann–Hurwitz. Consequently deleting all bad intersections and all nonsimple good intersections costs at most $2\beta$ in intersection number. For a complementary finiteness theorem on the union of tangencies in a fixed group see Corvaja–Demeio–Masser–Zannier, Theorem 2.10 [12].

Apply this to $P\pm R$ and $P\pm S$. None is identically zero by $J\ne0$. The parallelogram law and $H(R)=H(S)=4a$ show that the sum of the four intersection numbers with $O$ is at least $2H(P)$.

For the target $b=1$ normalize $T$ in $w^2=2k$, allowing a split double cover. On the result $T'$ take $W=(kh,2khw)$. We sum over components throughout. Over the original conic $w^2=2k$ over the $A$-line, $\chi=4$ and $W$ misses $O$, including at infinity where it specializes to $(1,0)$ in the scaled chart. The four $I_2$ fibres over $h=0$ contribute 2. Over $k=0$ each of the two $I_4$ fibres contributes 1. Indeed $X,v$ have order two, $Y$ has order three, and in the local equation with $y'=Y/\sqrt{X-u}$ the two factors $y'\pm(X-v/2)$ have product $-v^2/4$. Both have order two, giving the middle component. All other nodes are avoided. Hence $H(W)=8-2-2=4$ on the conic, and $4a$ on $T'$.

The involution interchanges $W$ and $-W$ and fixes the pullback of $P$. Consequently $H_{T'}(P-W)=2H(P)+4a$ and the intersections of $P-W$ with $O$ have total degree at least $H(P)-2a$. Ramification occurs only over bad fibres. If there are $q$ ramification points, the sum of $2g-2$ on $T'$ is $2(2\gamma-2)+q$ and the new bad count is $2\delta-q$. Thus the corresponding bound on excess multiplicity is $2\beta$.

In total at least $3H(P)-2a-12\beta$ simple good hits remain. We count the two sheets above a good place as the two targets $\pm W$. Discard the following coincidences, counting hits with all target labels.

| Value of $A$ | Reason | Maximum loss |
| --- | --- | --- |
| $\infty$ | $\pm R,\pm S$ meet $O$, while $\pm W$ meet $(1,0)$ | $4a$ |
| $0,3,-3$ | Two distinct abscissa labels agree | $6a$ |
| $\pm 2$, roots of $A^2\pm 2A-1$ | A target has $Y=0$ | $12a$ |

For the last two rows the bound is two hits per base place. Only hits at coinciding targets need be discarded there. The list follows from $r=s$, $r=1$, $s=1$ and the displayed ordinates, omitting bad fibres. Elsewhere the $X$-map is étale at each hit, $kh$ is a unit, and translation identifies the intersection order with the order of the corresponding factor of $J$. The remaining hits give distinct simple zeros. Subtracting $22a$ and inserting $\beta$ proves the formula. $\square$

## 3. The ordinary lattice

When $F$ is square, $P=(khb,khB\sqrt F\sqrt G)$ belongs to $E(K)$. By Paper 309 [3], §3, $P=mR+nS$, $m+n$ odd, $H(P)=4N$ and $\deg B=2N-1=d$. The cases $N=1$ have $J=0$. Applying Proposition 2.1 on the line gives $2g+2=B_J\ge12N-120$. Write $B=L/M$ in lowest terms. Since $P$ meets $O$ at infinity, $\deg M\le d-1$. The polynomial $k(L^2-M^2)(L^2-rM^2)(L^2-sM^2)$ has degree at most $6d+2$. The bound is even, so it includes possible branching at infinity. This proves both inequalities in Theorem 1.2 in this case.

## 4. A twist of rank one

The condition $g\le24$ forces $N\le14$ in the ordinary lattice. Direct chord-law arithmetic and squarefree decomposition give

$$
\begin{array}{c|rrr}
 N>1&5&9&13\\\hline
 g&25&45&74
\end{array}
$$

The case $(1,2)$ at $A=4$ has $b=(675058/550271)^2\in(1,4)$ and $J>0$, so the bound is attained over the reals. The calculation is in `growth.py`.

Suppose now that $[F]=[J]=[D]$. The curve $C$ is the normalization of $z^2=D$, of genus one. The four branch points are disjoint from the twelve bad values, so $\delta=24$. Over $C$ the point $P=(khb,khB\sqrt F\sqrt G)$ has height at most $96$ by Proposition 2.1. Over $K$ take the corresponding section $Q$ on

$$
E_D:\ Y^2=X(X-Du)(X-Dv),\qquad X(Q)=Dkhb .
$$

The section

$$
Q_0=(Dkh/A^2,\ D^2 k^2h/A^3)
$$

has $b=A^{-2}$, $F=D/A^2$, $G=k^2/A^2$, $J/F=k^4/A^4$.

**Specialization.** By Gusić–Tadić, Theorem 1.1 [13], specialization at $A=4$ is injective. The factors needed for the root differences are among $-1,2,A\pm1,A^2-5,A^2-3,h,A^4-4A^2-1$ and $A^2\pm2A-1$. Their values give the independent classes $-1,2,3,5,11,13,17,191,7,23$. The ordered roots are $-30107,0,31395$. For the usual full two-descent, restrict each coordinate to primes dividing the product of the two differences at its root. The product is square and the signs are $+++$ or $+--$. At a root replace the vanishing coordinate by the product of the others. The local image has size $4/|2|_p$ by the open formal group. The witnesses and complete enumeration in `twist.py` give

$$
\begin{array}{c|rrrrrrrrrr}
p&\text{initial}&2&3&5&7&11&13&17&23&191\\\hline
\#&4096&1024&512&256&64&32&16&8&8&8
\end{array}
$$

The reduction orders at 19 and 29 are 12 and 32. Thus torsion is exactly the four points of order dividing two and the rank is at most one. The class $(17,-41055,-2415)$ of $Q_0(4)$ is outside the torsion classes.

**Primitivity.** Measure heights after identifying the twist with $E$ over $C$. The image of $Q_0$ meets $O$ simply at the two points over zero and meets eight nonidentity components over $kh=0$. At infinity the scaled abscissa tends to zero. No other node is met, as is also seen from the three differences $kh/A^2,hD/A^2,k^3/A^2$. Its height is $8+4-4=8$. Every height on this base is half-integral since the bad fibres are $I_2$. Its index $\ell$ in the free rank-one group thus satisfies $\ell^2\mid16$. The non-torsion class modulo two makes the index odd, so it is one.

In root order $0,Du,Dv$, both $Q$ and $Q_0$ have class $(Dkh,h,Dk)$. The Kummer map and the torsion computation give $Q=nQ_0$ with $n$ odd. The inequality $8n^2\le96$ leaves only $|n|=1,3$. For $3Q_0$ at $A=4$, the values of $b,J/D$ reduce to $27,31$ modulo 37. The latter is a nonsquare. This rules out $|n|=3$ and proves Theorem 1.2.

## 5. Reducing the new range

For $g<699$ Theorem 1.2 gives $N\le126$ in the chart. The calculation in `growth.py` counts the odd factors of $J$ with their degrees, adding a branch at infinity when needed. Use simultaneous negation and $A\mapsto -A$ to take $0\le m\le |n|$ and $n>0$ if $m=0$. We allow $|A|>3$ in the exclusions. The 50 sections with $g<387$ are excluded in Paper 309 [3]. The 38 additional sections give the following 19 representatives.

| $g$ | Representatives | First sign | Second sign |
| --- | --- | --- | --- |
| 387 | $(4,\pm7)$ | $+$ below | $-$ below |
| 435 | $(3,\pm8)$ | $E_2$ | V |
| 477 | $(0,9)$ | VIII |  |
| 506 | $(6,\pm7)$ | direction $2(R+S)$ | direction $2(R-S)$ |
| 507 | $(2,\pm9)$ | $E_2$ | V |
| 531 | $(5,\pm8)$ | $+$ below | $-$ below |
| 579 | $(4,\pm9)$ | $E_2$ | V |
| 602 | $(1,\pm10)$ | §9 | §9 |
| 651 | $(3,\pm10)$ | $E_2$ | V |
| 674 | $(7,\pm8)$ | direction $2(R+S)$ | direction $2(R-S)$ |

Use Theorem 2 of Paper 309 [3] with $\lambda=3$ in the row at 506. At 3 each quartic has no root or the prime is exceptional. At 674 swap indices and take $\lambda=4$, with no odd prime to test. For the other rows use the computation described next. Put $Z=A+1$. The symbols $E_2$, V, VIII refer to the following necessary squares already excluded in Paper 309 [3], §§6–9:

$$
\begin{aligned}
 E_2&:\quad Z^4-4Z^2+2,\\
 \mathrm{V}&:\quad Z(Z-2),\quad Z^4-2Z^2-4Z-4,\quad Z^4-2Z^2+4Z+4,\\
 \mathrm{VIII}&:\quad Z^8-4Z^6+6Z^4-8Z^3-12Z^2+8Z+8 .
\end{aligned}
$$

In each new $+$ row we require $k$ and $3f(A)$ square. In each new $-$ row we require $k,H_0(A),(A+1)U(A)$ square, where

$$
\begin{aligned}
 f(x)&=3x^8+16x^7+24x^6-22x^4-16x^3-8x^2-1,\\
 H_0(x)&=x^{10}+6x^9+7x^8-16x^7-42x^6-76x^5\\
 &\qquad{}-166x^4-112x^3+121x^2+166x+79,\\
 U(x)&=x^9+6x^8+8x^7-16x^6-50x^5-44x^4-8x^3+16x^2-63x-122 .
\end{aligned}
$$

## 6. A finite test for the square classes

Here are details of the extension of Paper 309 [3], §6. Factor $J$ up to squares as $c\prod f_i(A)$ with distinct primitive integral irreducibles of positive leading coefficient. In every case $c=1$ or 2 and the total degree is even. Write $A=X/Y$ with coprime integers and $Y>0$. At a chart point $J$ is finite and positive, so each homogenization $f_i^*(X,Y)$ is nonzero. Let its signed squarefree part be $d_i$.

A prime outside $2c$ dividing just one value must have even valuation there. Common prime divisors divide the corresponding resultants by homogeneity and primitivity of $(X,Y)$. This gives a finite list of prime bits for each $d_i$. We enumerate real signs by isolating every real root on both rays $|A|>3$. We require $c\prod d_i$ square.

For every prime through 97 enumerate a superset of the possible simultaneous local classes on both primitive charts. On a residue disk refine until at most one factor has unknown square class. The product condition determines that one. Multiplying the coordinates by a common unit acts on all factors of odd degree at once. The first implementation bounds the variation from Taylor coefficients. The second uses direct substitution, removing even powers of the prime. Both require unit precision modulo 8 at 2 and modulo $p$ at an odd prime.

Take the affine span of each set of binary vectors and solve the resulting linear systems over $\mathbb{F}_2$ with the same global prime bits at every place. For each sign choice intersect the resulting affine space with every local set. For a coset $y+U\mathbb{F}_2^d$ and local matrix $M$, solve $MUv=w-My$ for each allowed row $w$ adjusted for signs. Keep the nonempty cosets, whose common direction becomes $U\ker(MU)$. At the end every surviving coset is a singleton. This last step is essential for $(5,-8)$. The affine equations alone leave $11\cdot2^9=5632$ assignments. Two survive the membership tests. Both force the same three squares in the $-$ row. The files `joint.py` and `alternate.py` use different local calculations and share the global equations.

**Positive sign.** Parametrize $k$ square by $A=(t+t^{-1})/2$, $t\ne0$, and put

$$
g_+(t)=t^8+8t^7+16t^6+8t^5+26t^4-8t^3-8t^2-8t-3 .
$$

For $g_+^*(t)=t^8g_+(1/t)$ one has $3f(A)(16t^4)^2=-3g_+(t)g_+^*(t)$ and the resultant is $2^{54}$. The signed squarefree part $d$ of the first homogeneous factor divides 6. Both $dg_+$ and $-3dg_+^*$ must be squares. Test $(i,1)$ for every residue and $(1,i)$ for every even residue modulo 2048. Only $1,-3$ remain. Inverting $t$ interchanges them, so use $d=1$. The same two charts modulo 9, using multiples of 3 in the second, force a pole at 3.

**Negative sign.** For $A$ integral at 3, residues $0,1,-1$ are excluded, respectively, by $k,(A+1)U(A),H_0(A)$, whose indicated value is 2 modulo 3. Thus $A$ has a pole at 3. We must exclude finite rational points reducing to infinity on $y^2=g_+(x)$ and on $y^2=H_0(x)$.

## 7. Rank bounds for the two Jacobians

Write $y^2=f_0(x)$ for either of these curves, $P_\pm$ for the points at infinity with leading sign $\pm1$, and $\mathcal J$ for the Jacobian. Both polynomials are monic irreducible. Put $K_0=\mathbb{Q}(\theta)$ with $f_0(\theta)=0$. We use the $x-\theta$ map on $\mathcal J$ modulo doubles into the square classes of $K_0$ modulo scalars. Its kernel has dimension at most one by Poonen–Schaefer [6], Theorem 11.3. We can use rational divisors since $P_+$ is rational. For the monic model subtracting copies of $P_+$ to adjust degree contributes the trivial class, as follows also by moving near infinity.

|  | $g_+$ | $H_0$ |
| --- | --- | --- |
| Polynomial discriminant | $2^{44}\cdot73\cdot269$ | $-2^{67}\cdot92122027$ |
| Signature, class number | $(4,2),1$ | $(4,3),1$ |
| $(e,f)$ above 2 | $(8,1)$ | $(2,1),(4,2)$ |
| Dimension of units away from 2 modulo squares | 7 | 9 |
| Rank of norm and real constraints | 2 | 3 |
| Dimension of local preimage at 2 | 5 | 7 |
| Rank of combined constraints | 4 | 7 |
| Upper bound on Jacobian rank | 2 | 1 |

Representatives may be taken to be units away from 2. Indeed, move a rational divisor off ramification and infinity. At an odd prime, in a field of definition for a point, a nonintegral abscissa contributes a scalar times a square by Hensel's lemma, then take norms. For an integral abscissa, at any simple root modulo the prime, a positive valuation of the corresponding difference is even by the square equation. This remains true after unramified extension and taking norms. At odd primes in the polynomial discriminant its valuation is one, leaving at most one ramified prime of residue degree one unaccounted for. The square norm forces even valuation there too. Removing scalar valuation parities by rational primes and using class number one proves the assertion.

Require positive square norm. At the four real embeddings in increasing root order, the sign bits must lie in the span of $1111,0011$ by the intervals where $f_0\ge0$. Nonreal conjugate pairs contribute positive values. These tests give the first constraint ranks in the table.

**Local dimensions.** At 2 take the inverse image of the descent image in the square classes of $K_0\otimes\mathbb{Q}_2$, retaining scalars. The open formal subgroup gives $\dim \mathcal J(\mathbb{Q}_2)/2=g+\dim\mathcal J[2](\mathbb{Q}_2)$, where $g$ is now the genus of the auxiliary curve. For $g_+$ the roots form one orbit. An invariant even subset modulo complements, if nontrivial, partitions the roots into halves of four. Its exchange character is trivial on a root stabilizer. Conversely each such nontrivial quadratic character partitions the cosets of the stabilizer into halves. Thus the dimension of rational local two-torsion equals the dimension $d_2$ of the kernel on scalar square classes, by the quadratic subfields of the completion.

Since this genus is odd and the polynomial locally irreducible, the kernel of descent has dimension one by Poonen–Schaefer [6]. This gives $(3+d_2)-1+(3-d_2)=5$ for the local preimage. For $H_0$ the two orbits have sizes 2 and 8. A half has odd size and cannot be an even subset. The unions of orbits modulo complements give dimension one. The scalars $-1,2,5$ have rank three locally by the Hilbert-symbol calculation. A factorization into two conjugate halves over a quadratic extension would put that extension in both completions, contradicting scalar injectivity. Thus the kernel again has dimension one and the local preimage has dimension $4+1-1+3=7$.

**Witnesses.** For each curve use $-1,2,5$ and the following additional elements:

$$
\begin{array}{ll}
 g_+: & -1/10-\theta,\quad \theta^2-8\theta-7,\quad \theta^2-6\theta+1,\\
 H_0: & \theta^2-14\theta+9,\quad\theta^2-10\theta-21,\quad
          \theta^2-10\theta+7,\quad q(\theta-1),
\end{array}
$$

where $q(z)=z^4+2z^2+4$. The linear element comes from a local point. For a root $\alpha$ of any displayed quadratic let $u=f_0(\alpha)$. The scripts verify that $w^2=\operatorname{Norm}(u)$ and that $\operatorname{Tr}(u)+2w$ is a nonzero square for a choice of sign. Since $(u+w)^2/u=\operatorname{Tr}(u)+2w$, a quadratic pair of points gives the claimed image. For precision, an odd square root modulo $2^j$, $j\ge3$, lifts with the same residue modulo $2^{j-1}$, enough to certify the unit modulo 8 after the indicated valuation checks.

For the last witness let $\omega^2+\omega+1=0$ and $z^2=2\omega$. The unramified quadratic extension followed by an Eisenstein quadratic gives degree four and $q(z)=0$. In the basis $1,\omega,z,\omega z$ the difference

$$
H_0(1+z)/64-\big(1+(\omega-1)z\big)^2
    =104-40\omega-16z-104\omega z
$$

is divisible by 8. The proposed root is a unit. Hensel's lemma gives a square, and taking the trace divisor gives $q(\theta-1)$.

Pair all the witnesses and global generators against the test elements of `check_plus.py` and `check_minus.py` by the local Hilbert symbols, keeping each prime separately. The witness rows have ranks 5 and 7, so span the local preimages by dimension. Membership of the tested rows in their span is necessary. Together with norm and real tests the remaining dimensions are $7-4=3$ and $9-7=2$. In each field $-1,2$ give two independent scalar classes, using a real embedding and a simple root at $0\bmod3$ or $4\bmod13$, respectively. Subtract two and add at most one for the kernel. This proves the claimed rank bounds.

## 8. The residue disks at infinity

Both curves have good reduction at 3. Put $l=\deg(f_0)/2$ and let $y=x^l\sum_{k\ge0}c_k x^{-k}$ at $P_+$. In the positive case put $Q_i=(i,4)+(-i,4)$ with $i^2=-1$ and take

$$
D_1=13(P_+-P_-),\qquad D_2=3P_++2Q_i-7P_- .
$$

Indeed $g_+$ is 16 modulo $x^2+1$. In the negative case use just $201(P_+-P_-)$. We test divisors $aP_++mQ_i-nP_-$ with $n=a+2m$, omitting $Q_i$ when $m=0$. The first four rows below correspond to $D_1,D_2,D_1+D_2,2D_1+D_2$.

| Curve | $a$ | $m$ | $n$ | Columns | $\operatorname{rank} M'$ | $\operatorname{rank}[M'\mid M'v/3]$ |
| --- | --- | --- | --- | --- | --- | --- |
| $g_+$ | 13 | 0 | 13 | 10 | 9 | 10 |
|  | 3 | 2 | 7 | 4 | 3 | 4 |
|  | 16 | 2 | 20 | 17 | 16 | 17 |
|  | 29 | 2 | 33 | 30 | 29 | 30 |
| $H_0$ | 201 | 0 | 201 | 197 | 196 | 197 |

For functions with poles bounded by $nP_-$ and vanishing at $P_+$ use

$$
F_j=x^jy-\sum_{k=0}^{j+l}c_kx^{j+l-k},\qquad 0\le j\le n-l .
$$

Indeed a regular function on the affine part is $u(x)+v(x)y$. Checking both infinities bounds the degrees by $n,n-l$ and fixes the polynomial part. This works modulo 9 since 2 is a unit.

Form $M$ with these columns. Its first $a-1$ rows have entries $c_{j+l+k}$ for $1\le k<a$. For $m=2$ append the four coefficients of $F_j$ modulo $(x^2+1)^2$ after substituting $y=4+(g_+-16)/8$. In all cases $M$ modulo 3 has one-dimensional kernel generated by $v$ with nonzero last entry. The function has the required divisor by degree, so all classes reduce to zero.

Delete row $k=a-1$ to get $M'$. If the class modulo 9 were zero or in the tangent line of the Abel map at $P_+$, moving one copy of $P_+$ within its disk would make the divisor principal modulo 9. Indeed all infinitesimal displacements along this line arise from $1/x\in3\mathbb{Z}/9\mathbb{Z}$. The function would still vanish to order at least $a-1$ at $P_+$ and to the specified order at $Q_i$. After scaling its coefficient vector must lift $v$, so $M'w=-M'v/3$ would be soluble modulo 3. The displayed ranks rule this out.

In odd local coordinates on the Jacobian the tripling map is $3t+O(t^3)$. Thus every nonzero vector in the reduction kernel retains its projective initial direction under multiplication by a nonzero integer. The kernel has no torsion. The four tests in the positive case show that the initial vectors are independent and span a plane missing the tangent line except at zero. The same holds for the single direction in the negative case.

Independence over the integers follows by removing common powers of 3 from any relation and reducing the first nonzero terms. By the rank bounds, a nonzero multiple of any rational class in the reduction kernel lies in their integral span. Removing common powers of 3 once more shows that its initial direction must lie in the computed subspace.

A finite rational point reducing to $P_+$ gives a nonzero difference from $P_+$ with initial direction tangent to the Abel image, a contradiction since that map is an immersion. The hyperelliptic involution handles $P_-$. This proves both exclusions required in §6. The remaining new obstruction is the row at 602.

## 9. An elliptic curve over a quadratic field

For $(1,\pm10)$ the same calculations leave two and three assignments respectively. The three values $A-1,A+1,A+2$ have equal square class, and $A^2+2A-1$ is square. The following lemma applies with $u=1/(A+1)$.

**Lemma 9.1.** If $u\in\mathbb{Q}$ and $1-2u,1+u,1-2u^2$ are squares in $\mathbb{Q}$, then $u=0$.

**Proof.** Put $v^2=1-2u, w^2=1+u$. We may take $w\ne1$, and the line $v-1=t(w-1)$ parametrizes $v^2+2w^2=3$. This gives

$$
u=\frac{-4t(t-1)(t+2)}{(t^2+2)^2},\qquad
 y_0^2=(t^2+2)^4-32t^2(t-1)^2(t+2)^2 .
$$

Write $t=i/j$ in lowest terms, $d=i^2+2j^2$ and $q=4ij(i-j)(i+2j)$. We can assume $q\ne0$. Let $\rho=\sqrt2$, $L=\mathbb{Q}(\rho)$. Then $\alpha=d^2+\rho q$ has nonzero square norm, and both conjugates are positive. We claim it is a square in $L$.

Indeed every prime ideal dividing both conjugates lies over 2 or 3: an odd common prime divides $d$ and $q$, so the assertion follows by substitution in each linear factor of $q$. Away from these primes the ideal valuations are even by the square norm. At the ramified prime over 2 this follows from residue degree one. At 3, which is inert, the valuation is $\min(2v_3(d),v_3(q))$ by independence of $1,\rho$ in the residue field. A common zero requires $i=j+3b$ with $3\nmid j$. Then $d=3(j^2+2jb+3b^2)$ and $q=36ijb(b+j)$. If $9\mid d$, then $b\equiv j\bmod3$, hence $v_3(q)=2$. In either case the minimum is 2. Class number one and the fact that every totally positive unit in $\mathbb{Z}[\rho]$ is a square now prove the claim. Here $1+\rho$ is the fundamental unit, of norm $-1$.

Consequently $t$ lifts to the smooth quartic over $L$

$$
y^2=(t^2+2)^2+4\rho t(t-1)(t+2).
$$

Its positive infinity is the origin of the elliptic curve

$$
\mathcal E:\ Y^2=(x-\rho)(x-2\rho+2)(x+\rho+2),\qquad
 x=\frac{y+t^2+2\rho t+2\rho-2}{2},\quad Y=x(t+\rho)-2 .
$$

The inverse uses $t=(Y+2)/x-\rho$ away from $x=0$. These birational maps extend on the smooth projective curves.

**Rank over $L$.** Use the ordered roots displayed above. In the first two coordinates of full two-descent the generators are $-1,1+\rho,\rho$ and additionally 3 in the second coordinate. Indeed outside the prime divisors of the corresponding root differences the valuations must be even. The third coordinate is determined by the product. At each real embedding the difference at the least root must be positive. These tests reduce $8\cdot16=128$ candidates to 32.

At 3 the three roots, using the product convention at zero differences, give a two-dimensional image. At 2 include also $x=0,6\rho-6$. For the last witness the cubic equals $8(78\rho-109)$, and $78\rho-109\equiv(1+\rho)^2\bmod\rho^5$. As $8=\rho^6$, Hensel's lemma applies. The resulting local dimension is four. These dimensions attain the local upper bounds by full rational two-torsion and the open formal group. The Hilbert-symbol tests in `field.py` leave 16 then 8 classes, so $\mathcal E(L)$ has rank at most one.

**Directions at the inert prime 5.** Both models have good reduction there. For $P_0=(0,2)$ the point $10P_0$ has $v_5(x)=-2$ and in the formal parameter $\tau=-x/Y$,

$$
\tau(10P_0)/5\equiv4+\rho\pmod5 .
$$

Thus $10P_0$ is nonzero in the torsion-free reduction kernel and the rank is one. By the same multiplication argument as in §8 every nonzero $L$-point of that kernel has initial direction in $\mathbb{F}_5^\times(4+\rho)\subset\mathbb{F}_{25}^\times$.

For integral $t$ the five values of $y_0^2$ on the right of the rational equation modulo 5 are $1,1,3,1,3$. Thus $t$ reduces to $0,1,-2$ or infinity. Each such disk on the quartic has a center defined over $L$, with $y=\pm(t^2+2)$ or $y/t^2=\pm1$ at infinity. Choose the sign matching the reduction. The invariant differential is

$$
\frac{dx}{2Y}=\frac{dt}{y}.
$$

This identity of regular differentials extends over $Y=0$ and $x=0$. At infinity use $h_0=1/t$ and $-dh_0/(h_0^2 y)$. The negative infinity has $x=4h_0+O(h_0^2)$ and maps to $P_0$. The finite map formulas and these expansions are integral on the indicated disks, with unit differential coefficient in $\mathbb{F}_5^\times$ at each center.

Subtract the center on $\mathcal E$. If the point is different, its first nonzero formal coefficient is the first nonzero coefficient of $t-t_0$ or $h_0$, times that unit. Since $t$ is rational this lies in $\mathbb{F}_5^\times$, contradicting the direction of $10P_0$. Hence $u=0$. $\square$

This proves the exclusion at 602 and completes the genus lower bound in Theorem 1.1.

## 10. The two representatives at 699

The enumeration gives only $(6,\pm9)$ at genus 699 up to the stated symmetries. The following counts are before and after the membership tests in §6. The affine counts are sizes of the starting sets. No pointwise enumeration of these large sets is needed.

| Representative | Bits | Nullity | Signs | Affine candidates | Left |
| --- | --- | --- | --- | --- | --- |
| $(6,9)$ | 298 | 23 | 14 | 117\,440\,512 | 2 |
| $(6,-9)$ | 322 | 45 | 11 | 387\,028\,092\,977\,152 | 2 |

For each representative the classes of $A-1$ and $A+1$ agree, and the three degree-sixteen factors printed in `joint.log` must be squares. In particular $A^2-1$ is a square. These are simultaneous necessary conditions on a single rational argument.

**Forced denominator divisors.** For each surviving assignment and odd prime $p\le10\,000$, assume $p\nmid Y$ and test every $a=X/Y\bmod p$. For a nonzero $d_i f_i(a)\bmod p$ the quadratic character must be $+1$ for even degree and a common sign $\left(\frac Yp\right)$ for odd degree. Leave zero values unrestricted. When neither sign works for any residue and any assignment, $p\mid Y$. This gives the following exact counts.

| Representative | Odd primes tested | Forced primes | Digits of product |
| --- | --- | --- | --- |
| $(6,9)$ | 1228 | 1219 | 4265 |
| $(6,-9)$ | 1228 | 1220 | 4269 |

The exceptional primes are listed in `joint.log`. Reflection $A\mapsto -A$ preserves the denominator. This proves the last assertion of Theorem 1.1. The calculation gives a necessary divisibility condition. Appendix H excludes both cases.

**Why another rank calculation is useful.** Substituting $A=(t+t^{-1})/2$ in each of the six degree-sixteen polynomials and clearing $(2t)^{16}$ gives an irreducible polynomial of degree 32. The splitting used in the positive case of §6 therefore does not recur here. We can work directly with the six genus-seven curves. The next section gives a necessary rank condition for each one.

## 11. Six tests on curves of genus seven

For a representative in §10 let $f$ run through its three monic degree-sixteen factors in the order of `joint.log`. Let $\mathcal J_f$ be the Jacobian of $y^2=f(x)$ and $P_\pm$ its two points at infinity.

**Proposition 11.1.** A rational chart point at genus 699 requires $\operatorname{rank}\mathcal J_f(\mathbb{Q})\ge2$ for all three factors of its representative.

**Proof.** Use $p=5$ for $(6,9)$ and $p=3$ for $(6,-9)$. In each case $p$ divides the denominator by §10 and is a prime of good reduction for all three curves. Hence a finite rational point at the required abscissa reduces to one of $P_\pm$. By changing sign, take $P_+$.

The table summarizes polynomial certificates in $\mathbb{F}_p[x]$. The continued fraction of $\sqrt f$ supplies $a,b$ of degrees $n,n-8$ with $a^2-fb^2=c\in\mathbb{F}_p^\times$. These identities alone are checked, so minimality of $n$ is unnecessary. After choosing the sign of $b$, the function $a+by$ has divisor $n(P_+-P_-)$ on the special fibre. Thus $D=n(P_+-P_-)$ is in the reduction kernel.

| Pair | Factor | $p$ | $n$ | $c$ | Six coefficients |
| --- | --- | --- | --- | --- | --- |
| $(6,9)$ | 1 | 5 | 228076 | 2 | $4,0,0,4,3,0$ |
|  | 2 | 5 | 18045 | 1 | $4,2,1,3,0,0$ |
|  | 3 | 5 | 112646 | 1 | $3,3,2,4,3,4$ |
| $(6,-9)$ | 1 | 3 | 4242 | 2 | $2,0,2,1,0,2$ |
|  | 2 | 3 | 3401 | 1 | $0,0,1,0,2,1$ |
|  | 3 | 3 | 796 | 2 | $2,0,2,1,1,1$ |

Lift $a,b,c$ coefficientwise to $[0,p-1]$ and write $R=(\tilde a^2-f\tilde b^2-\tilde c)/p\bmod p$. The six entries are the coefficients of degrees $n+2$ through $n+7$ in $aR\bmod fb$. A sign change of $b$ can be made after lifting, preserving the norm.

If $D$ were zero or tangent modulo $p^2$, the moving-point argument of §8 would give a lifted function of pole order at most $n$ at $P_-$ and vanishing to order at least $n-1$ at $P_+$. Scale it to reduce to $a+by$. Its two polynomial coefficients are $\tilde a+pA_1,\tilde b+pB_1$ with $\deg A_1\le n$, $\deg B_1\le n-8$. Its norm has degree at most one by the orders at infinity. Thus $R+2aA_1-2fbB_1$ is linear or constant. Multiplying by $a$ and reducing modulo $fb$ gives $aR+2cA_1$ of degree at most $n+1$, contrary to every row.

Therefore $D$ has nonzero initial direction transverse to the curve. A finite point in the disk gives a nonzero difference tangent to the curve. The two classes are independent by §8. $\square$

**Reproduction.** From `growth/`, with SageMath 10.10, SymPy and cypari2, run `sh checks/verify.sh`. Assertions must be enabled. The scripts reproduce the finite calculations of Appendix G. The two local computations share the global equations, the intersection of cosets and the final prime sieve. Run `sh checks/audit/verify.sh` for a second coset calculation using quotient spaces and an independent denominator sieve comparing products of pairs of odd-degree evaluations. The audit uses the first local routine and checks the six norm certificates. The earlier theorems cited from Paper 309 [3] are inputs.

## Appendix H. Four Jacobians and a genus bound of 1035

## 1. The result

In the coordinates of Paper 309 [3], set

$$
\begin{gathered}
 k=A^2-1,\qquad h=A^2+1,\qquad r=(A-2)^2,\quad s=(A+2)^2,\\
 F=k(b-1)+4,\quad G=h(b+1)-4,\quad J=k(b-1)(b-r)(b-s).
\end{gathered}
$$

Let $C/\mathbb{Q}$ be smooth, projective and geometrically integral. Suppose that $A$ has degree two on $C$ and that $b,F,G,J$ are nonzero squares in $\mathbb{Q}(C)$. Consider a rational point where $A,b$ are finite and $A>3, 1<b<r$. This chart arises when testing compatibility of the negative product with a Diophantine triple satisfying the order-three condition.

**Theorem 1.1.** If such a point exists, then $g(C)\ge1035$. At equality the two possible representatives left by the argument are $(2,13)$ and $(2,-13)$. The reduced denominator of $A$ has at least 4178 and 4191 decimal digits, respectively. In either case a specified genus-eleven Jacobian must have rational rank at least six.

The argument in Appendix G gives a lower bound of 699. We exclude 44 more sections up to simultaneous negation. The key step is to control the directions of several rational divisor classes in one residue disk. On four auxiliary curves, the ranks are $4,4,4,3$. All known directions together still miss the line that a further point in the disk would contribute. The argument also gives a rank test in one case of singular reduction.

The main text, §§3–5, completes the two cases at 1035.

**Inputs and verification.** We take the lattice reduction and genus estimates of Appendix G, Theorems 1.1 and 1.2, and the exclusions cited on the next page as inputs. The current checks use SageMath 10.10. No conditional class-number bounds enter the theorem. Section 9 gives the commands and the first five directions.

## 2. The interval from 699 through 1034

For reference, on $Y^2=X(X-h(k-4))(X-k(2-k))$ put

$$
R=P_{-1},\quad S=P_1,\qquad
 P_e=(kh(A+2e)^2,\ kh(A+2e)(A^2+2eA-1)(A+e)^2).
$$

By Appendix G, in the chart $b=X(mR+nS)/(kh)$ with $m+n$ odd and $6(m^2+n^2)-61\le g(C)$. For $g(C)\le1035$ this gives $m^2+n^2\le182$. Count the places of odd order of $J$ on the $A$-line, including infinity, to get $2g(C)+2$. Simultaneous negation and reflection $A\mapsto-A$ give the representatives below. The exclusions use both rays $|A|>3$ and reflection preserves the denominator. The enumeration in `growth.py` checks that every displayed representative accounts for two sections up to simultaneous negation.

| $g(C)$ | Representatives | Positive sign | Negative sign |
| --- | --- | --- | --- |
| 699 | $(6,\pm9)$ | $f_9$ at 5 | $f_{-9}$ at 3 |
| 717 | $(0,11)$ | VIII |  |
| 747 | $(2,\pm11)$ | $f_{11}$ at 7 | $f_{-11}$ at 5 |
| 747 | $(5,\pm10)$ | $f_9$ at 5 | $f_{-9}$ at 3 |
| 819 | $(4,\pm11)$ | $E_2$ | V |
| 866 | $(1,\pm12)$ | VIII | VIII |
| 866 | $(8,\pm9)$ | $S+8(R+S)$ | $-S+8(R-S)$ |
| 891 | $(7,\pm10)$ | $f_9$ at 5 | $f_{-9}$ at 3 |
| 915 | $(3,\pm12)$ | $E_2$ | V |
| 939 | $(6,\pm11)$ | Appendix G positive | Appendix G negative |
| 1005 | $(0,13)$ | VIII |  |
| 1011 | $(5,\pm12)$ | $E_2$ | V |

For $(8,\pm9)$ apply Theorem 2 of Paper 309 [3] to $2(R\pm S)$ with $\lambda=4$. There is no odd prime to test. In the other rows the simultaneous square classes give necessary conditions. Write $Z=A+1$. The conditions already excluded in Paper 309 [3], §§6–9, require the following entries to be squares.

$$
\begin{aligned}
 E_2&\quad Z^4-4Z^2+2,\\
 \mathrm V&\quad Z(Z-2),\quad Z^4-2Z^2-4Z-4,\quad Z^4-2Z^2+4Z+4,\\
 \mathrm{VIII}&\quad Z^8-4Z^6+6Z^4-8Z^3-12Z^2+8Z+8 .
\end{aligned}
$$

For 939 the required squares are exactly $k,3f(A)$ or $k,H_0(A),(A+1)U(A)$ in the notation of Appendix G, §§5–8. The remaining entries require $f_j(A)$ square and the indicated prime to divide the denominator of $A$.

## 3. Simultaneous square classes

Here are the four monic polynomials $f_j$. Each list starts with the constant coefficient. The index is a label, not a degree.

| $j$ | Coefficients in ascending order |
| --- | --- |
| $9$ | $1,-8,-24,-56,-204,-56,-24,600,1062,232,-488,-360,$ |
|  | $\quad -76,24,24,8,1$ |
| $-9$ | $3937,3512,368,-2152,-3396,-1800,2096,3928,1894,-152,$ |
|  | $\quad -432,-248,-132,-24,16,8,1$ |
| $11$ | $7,12,96,124,71,-24,-104,-24,113,124,56,12,1$ |
| $-11$ | $65,128,332,268,-145,-288,-72,168,239,160,60,12,1$ |

For each row treated by computation write $J=c\prod f_i^{}(A)$ up to a square, now using $i$ to index all primitive irreducible factors of positive leading coefficient. The constant $c$ is 1 or 2 and the total degree is even. Write $A=X/Y$ in lowest terms with $Y>0$. At a chart point $J$ is finite and nonzero, so all homogenized values $f_i^*(X,Y)$ are nonzero. Their signed squarefree parts $d_i$ satisfy $c\prod d_i\in\mathbb{Q}^{*2}$. An odd prime outside $c$ occurring in $d_i$ must divide another value and hence a pairwise resultant involving $f_i$. This gives the global variables. Isolate real roots on both rays for the simultaneous signs.

For all primes through 97 compute a superset of possible tuples of local classes. On the two primitive charts refine any disk until at most one class is unresolved, then use the product condition for that class. Retain all common unit twists of the odd-degree factors. The two programs use Taylor coefficients and direct polynomial substitution, respectively. They share the global linear algebra. Apply the affine spans of all local sets first.

**Ordering the exact tests.** For a coset $y+\operatorname{im}U$ and local map $M$ put $B=MU$. If $K$ has as rows a basis of the left kernel of $B$, a sign-adjusted row $w$ is possible precisely when $Kw=KMy$. A nonsingular minor of $B$ lifts $w-My$ to a solution of $Bv=w-My$. All children have direction $U\ker B$. Process a place minimizing the largest number of rows with one key $Kw$, breaking ties by larger rank. This only reorders intersections. At $(7,-10)$ the $13\cdot2^{40}$ affine candidates give two assignments. All final directions are zero. Repeated assignments from different sign intervals are counted once.

For an odd $p$ test $p\nmid Y$ by trying every $a=X/Y\bmod p$. Nonzero $d_i f_i(a)$ must have character $+1$ for even degree and a common character for odd degree. Zeros impose no restriction. Failure for every assignment, residue and unit sign forces $p\mid Y$.

## 4. Four upper bounds by descent

Write $f=f_j$, $\deg f=2l$, $g=l-1$ and let $\mathcal{J}$ be the Jacobian of $y^2=f(x)$. The infinities $P_\pm$ have $y/x^l=\pm1$ there. Each $f$ is irreducible over $\mathbb{Q}$. Put $K=\mathbb{Q}(\theta)$ with $f(\theta)=0$. Let $S$ be the set of rational primes in the second column. All primes above $S$ are allowed for units. The last three columns record the dimension $u$ of these units modulo squares, the rank $a$ of all constraints, and the rank bound $u-a-|S|$.

| $j$ | $S$ | Signature | Local degrees at 2 | $u$ | $a$ | Bound |
| --- | --- | --- | --- | --- | --- | --- |
| $9$ | $2,3$ | $(8,4)$ | $16$ | 18 | 12 | 4 |
| $-9$ | $2$ | $(6,5)$ | $16$ | 12 | 7 | 4 |
| $11$ | $2$ | $(4,4)$ | $4,8$ | 10 | 5 | 4 |
| $-11$ | $2$ | $(0,6)$ | $4,8$ | 8 | 4 | 3 |

At 3 for $j=9$ the degrees are $2,2,2,4,6$. Over $\mathbb{Q}$ and over each $\mathbb{Q}_p$ with $p\in S$, the $x-\theta$ map from the Jacobian modulo doubles to square classes modulo scalars has kernel of dimension one by Poonen–Schaefer [6], Theorem 11.3. Indeed $P_+$ is rational, the genus is odd and all factor degrees are even. Degree adjustment by $P_+$ contributes the trivial class on this monic model, using $1/x$ as parameter.

**Dimension bookkeeping.** Over the base field let $s$ be the number of root orbits and $d$ the dimension of the kernel on scalar square classes in the product of root fields. Then $\dim\mathcal{J}[2]=s-1+d$ for the rational two-torsion over that base. Indeed the even subsets modulo complements fixed by Galois map to their exchange characters. The kernel consists of unions of orbits modulo complements. An exchange character is trivial on every root stabilizer. Conversely any such nontrivial character selects a half of each orbit by its two cosets, giving $l$ roots in total. This is even. These characters correspond to the common quadratic subfields by Kummer theory.

Locally, $\dim\mathcal{J}(\mathbb{Q}_p)/2=\dim\mathcal{J}[2](\mathbb{Q}_p)+g\,\mathbf1_{p=2}$ by the open formal subgroup. Thus the inverse image of the descent image before quotienting by scalars has dimension

$$
s-1+d+g\,\mathbf1_{p=2}-1+(2+\mathbf1_{p=2}-d)
 =s+l\,\mathbf1_{p=2}.
$$

Globally $s=1$. If $d'$ scalar dimensions are lost among the $|S|+1$ rational unit classes, then $d'\le d$. The surviving scalar directions pass all constraints. Adding one for the descent kernel and subtracting the rational two-torsion gives $\operatorname{rank}\mathcal{J}(\mathbb{Q})\le u-a-(|S|+1-d')+1-d\le u-a-|S|$. In particular, this estimate allows quadratic subfields.

## 5. Verifying the constraints

The file `rank.py` checks with proof flags enabled that the four root fields have class number one, and that each prime outside $S$ in the polynomial discriminant has exponent one. This permits representatives that are units away from $S$, as in Appendix G, §7. Here are the details.

Move rational divisors off the ramification locus and infinity. For a point over a finite extension and a prime outside $S$, a nonintegral abscissa $a$ contributes a scalar times a square by applying Hensel to $1-\theta/a$ and taking norms. At an integral abscissa the differences from simple roots have even valuation whenever positive, since all other factors are then units. One can check these roots after unramified extension and take norms. At a prime of discriminant valuation one there is at most one remaining place, ramified with residue degree one. The total norm is a square, so valuation parity there is also zero after removing the scalars. Correct the finitely many scalar parities by rational primes and use class number one.

Require square norm by sign and valuations at $S$. At real embeddings in increasing root order, signs must agree in consecutive pairs. Indeed the intervals between the first and second roots, third and fourth, and so on have negative $f$. A conjugate pair contributes positive values. These initial constraints have ranks $5,2,3,1$ in table order.

**Local images.** For each $p\in S$, let $M$ have rows given by scalar classes and $H(\theta)$ for the polynomials in `rank.log`. Such a polynomial is monic and separable. The square witnesses below give points above all its roots as a rational divisor over $\mathbb{Q}_p$. The image is $H(\theta)$ up to a scalar. The verified row ranks at 2 are $9,9,8,8$, and at 3 the rank is 5, attaining the dimensions of §4. Encode each local class by valuation parity and the unit part in the residue unit group modulo squares, using precision $2e+1$ at 2 for ramification index $e$ and precision one at 3. Hensel's lemma makes these precisions sufficient. If $G$ gives the local rows of global generators, append $G N^\mathsf{t}$ to the constraints, where the rows of $N$ span the right kernel of $M$.

For linear factors test the value directly. For quadratics at 3 remove the even valuation and check the residue in $\mathbb{F}_9$. For most other factors verify $r^2/f\equiv1\bmod8$ coefficientwise modulo $H$. For the remaining factors check $v(f-r^2)>v(f)+2v(2)$ and $v(f)=2v(r)$. With $z=x-1$ these are Eisenstein polynomials, or quartics $z^4+2az^3+2bz^2+4cz+4d$ with $b,d$ odd. In the latter case the Newton polygon gives $v(z)=1$ for $v(2)=2$. The residue of $z^2/2$ satisfies $T^2+T+1=0$. Thus in a remainder of degree below four, equal minimal weights cannot cancel. The ramification and residue degrees are each at least two, so this also proves irreducibility.

## 6. A test using several divisor classes

Let $f$ be monic of degree $2l$ in $\mathbb{Z}_p[x]$, squarefree in characteristic zero, with $p$ odd. Suppose $\bar f$ is not a square over $\overline{\mathbb{F}}_p(x)$. Take the double cover $\mathcal{X}$ of $\mathbb P^1_{\mathbb{Z}_p}$ with affine equation $y^2=f(x)$ and the usual second chart with $z=1/x$ and $z^ly$. Denote the special fibre by $X$. It is integral and may be singular.

The model is normal by Serre's criterion [14]. It is a flat hypersurface locally, with smooth generic fibre and reduced integral special fibre, hence regular in codimension one. A line bundle trivial on the generic fibre is trivial on the model. Indeed, the divisor of a rational trivialization is supported on the one special fibre, which is the principal divisor of $p$. On a normal scheme this determines the Cartier divisor.

Write $\mathcal{X}_n$ for reduction modulo $p^n$. Global functions on $\mathcal{X}_n$ are constants by the decomposition $\mathcal{O}\oplus\mathcal{O}(-l)$ of the direct image. Consequently global units lift. By the square-zero sequence [15], a line bundle trivial modulo $p^n$ has a well-defined next class in $H^1(X,\mathcal{O}_X)$, zero precisely when trivial modulo $p^{n+1}$. With local transition functions $1+p^n a$ the class is represented by $\bar a$. Raising to the $p$th power shifts a nonzero class up exactly one level without changing it, since

$$
(1+p^n a)^p\equiv1+p^{n+1}a\pmod {p^{n+2}} .
$$

The trivializations can be lifted on affine opens. This calculation therefore applies at every level, including $p=3$.

**Lemma 6.1.** Suppose rational divisor classes extend to line bundles on $\mathcal{X}$, each trivial modulo some $p^{n_i}$, $n_i\ge1$. If their next classes are linearly independent over $\mathbb{F}_p$, then the original classes are independent over $\mathbb{Z}$ on the generic fibre.

**Proof.** For a nonzero relation with coefficients $a_i$, take the minimum of $n_i+v_p(a_i)$ over the nonzero terms. At this level the initial class is the sum of the corresponding vectors weighted by the unit parts of $a_i$. It cannot vanish. But the relation would be trivial on the model by normality, a contradiction. $\square$

A finite point reducing to $P_+$ has parameter $z=p^n u$ with $u$ a unit. The divisor of the point minus $P_+$ gives the initial principal part $\pm\bar u/z$, by comparing $z-p^n u$ with $z$. The involution handles $P_-$. It remains to compare this line with the computed classes.

## 7. Computing the initial vectors

The principal parts at $P_+$ map onto $H^1(X,\mathcal{O}_X)$ with kernel the parts of functions regular away from $P_+$. This follows by allowing a sufficiently large pole at that smooth point on the integral projective curve. Put $y_+\sim x^l$ at $P_+$ and $g=l-1$. Use the coordinates

$$
L_j(r)=[x^{-1}]\,r x^j/y_+,\qquad 0\le j<g.
$$

They vanish on regular germs. Any function regular away from $P_+$ is $a(x)+b(x)y$ on the affine chart with polynomial $a,b$. Regularity at $P_-$ gives $a/y_+-b=O(z^l)$ there in the corresponding series. Thus $(a+b y_+)/y_+=2b+O(z^l)$ and its coordinates vanish. The classes $x,\ldots,x^g$ give an antitriangular matrix with unit antidiagonal. Since $h^1=g$ by the direct image, these are coordinates. In particular $1/z$ contributes only the last coordinate.

Let $D$ be the effective divisor $U=0, y=V$, with $U$ monic of degree $m$, $V^2=f\bmod U$, and $\gcd(\bar U,\bar f)=1$. This defines a relative Cartier divisor even for repeated roots, since $y+V$ is a unit along it. Allow $U=1,V=0$ for the empty divisor. Find polynomials over $\mathbb{F}_p$ with

$$
a\equiv VB\bmod U,\quad a^2-\bar f B^2=c\bar U,\quad c\ne0,\qquad
 \deg a=d>m,\quad\deg B=d-l,
$$

with equal leading coefficients. Then $a-By$ has divisor $D+(d-m)P_+-dP_-$ on $X$. Indeed its conjugate has a pole of order $d$ at $P_+$ and is a unit along $D$ by the norm and the congruence. In fact $a-By$ is divisible by $\bar U$ along $D$, so dividing the norm identity by $\bar U$ exhibits a unit product even at repeated roots. Away from $\bar U=0$ on the affine chart the norm is a unit, including at any singular point.

Lift $a,B$ modulo $p^2$ in the same degrees. Correct the lift of $a$ by the remainder of $\widetilde B V-\widetilde a$ modulo $U$. Then

$$
(\widetilde a^2-f\widetilde B^2)/U=\widetilde c+pR.
$$

Off $P_+$ the lifted function still gives a local equation of the divisor by the unit checks above modulo $p$. Near $P_+$ divide it by $z^{d-m}$. The quotient equals

$$
(\widetilde c+pR)\frac{z^m U}{z^d(\widetilde a+\widetilde B y)} .
$$

The second factor is a regular unit, so the first class is represented by $R/c$ up to sign. Scaling rows, we record $L_j(R)$. Since $\deg R\le2d-m$ and $B/a-1/y_+=O(z^{2d-m+l})$, replacing $1/y_+$ by $B/a$ is exact for these coefficients. The code checks them again by Newton iteration for the reciprocal square root series.

## 8. The four certificates

Describe $D$ by $U=u^k$, with $V$ the lift of $v\bmod u$ solving $V^2=f\bmod u^k$. Each block begins with the empty divisor. The table lists the data for the remaining rows in order. The primes are those of the table in §2.

| $j$ | $u$ | $v$ | $k$ | $d$ |
| --- | --- | --- | --- | --- |
| 9 | $x$ | $1$ | 1 | 94236 |
|  | $x^2-5$ | $144x+324$ | 1 | 36822 |
|  | $x^2+1$ | $36$ | 1 | 104590 |
| $-9$ | $x^2-3$ | $64x+112$ | 5 | 776 |
|  | $x^2+1$ | $16$ | 5 | 508 |
|  | $x^2+2x+2$ | $-28x+25$ | 5 | 236 |
| 11 | $x+1$ | $4$ | 2 | 2238 |
|  | $x^2-3$ | $60x+104$ | 1 | 2641 |
|  | $x^2+1$ | $12$ | 1 | 64 |
| $-11$ | $x+2$ | $1$ | 6 | 26 |
|  | $x^2+2x-1$ | $4x+12$ | 6 | 122 |

For the empty divisors the degrees are $112646,796,5365,159$ in block order. Continued fractions supply the candidates. The program checks the norm identities, degree conditions and lifts directly. After dropping the last coordinate, the four matrices in order are

$$
\begin{gathered}
\begin{pmatrix}
4&0&2&3&4&3\\1&4&2&2&4&2\\1&2&2&4&4&4\\4&4&2&4&2&3
\end{pmatrix}_{\!5}
\quad
\begin{pmatrix}
1&2&0&1&2&1\\2&1&2&2&2&1\\0&1&0&0&1&2\\0&2&1&2&0&0
\end{pmatrix}_{\!3}
\\[6pt]
\begin{pmatrix}1&0&0&0\\0&6&4&5\\4&5&0&3\\4&4&2&5\end{pmatrix}_{\!7}
\quad
\begin{pmatrix}2&3&1&2\\0&4&1&3\\3&4&2&3\end{pmatrix}_{\!5}.
\end{gathered}
$$

The column sets $(1,2,3,5)$, $(1,2,3,4)$, $(1,2,3,4)$ and $(1,2,4)$ give determinants $1,2,4,3$ in the indicated fields. Thus each matrix has full row rank. Lemma 6.1 gives the lower bounds $4,4,4,3$, equal to the upper bounds of §4. A further point reducing to either infinity would add one independent class, since its vector has only the last coordinate nonzero. This is impossible. The table of §2 now proves $g(C)\ge1035$.

## 9. The two cases at 1035

For each sign of $(2,\pm13)$ the same calculation leaves two distinct assignments. For the negative sign two of the three passing sign intervals give the same assignment. In particular $A^2-1$ must be a square, and each of the three degree-24 factors times its leading coefficient must be a square. The full lists in `joint.log` are in ascending coefficient order.

Applying the denominator test of §3 to all 1228 odd primes through 10000 gives the following counts. The digit column is for the product of the forced primes. Every exception is recorded in the log.

| Representative | Forced primes | Digits | Selected constant term |
| --- | --- | --- | --- |
| $(2,13)$ | 1195 | 4178 | 65 |
| $(2,-13)$ | 1199 | 4191 | 4001 |

For each sign select the unique monic factor with the displayed constant term, say $q$. The curve $y^2=q(x)$ has genus eleven. Both tests force $3\mid Y$. For 65 the factor degrees of $\bar q$ at 3 are $2,6,14$ with multiplicities $2,1,1$. For 4001 they are $2,5,17$, all simple. Thus both fibres are geometrically integral. Only the second is smooth. The argument in §§6–7 applies to both.

In addition to the empty divisor use $u=x+2,x+1,x-1,x^2+2x-1$ in this order. For 65 the corresponding $v$ are $1,16,208,16x+32$, with $k=4$. For 4001 use $1,32,32,64x+160$, with $k=8$. Including the empty divisor first, the two lists of degrees $d$ are

$$
(66196,36894,9914,36894,27746),\qquad
  (71351,70470,25888,889,33560).
$$

Each matrix still has rank five after deleting the last column. The minors on columns $(1,2,3,4,6)$ and $(1,2,3,5,6)$, respectively, both have determinant $2\bmod3$. The chart point would force a sixth independent class. This proves the remaining assertions of Theorem 1.1. The main text adds further independent divisors to reach the exact ranks.

**Reproduction.** From `prior/` run `sh checks/verify.sh`. To test the descent and six matrices with saved projections use `sh checks/verify.sh core`. The file `tables.py` compares the coefficient lists and matrices with the data and verifies all six minors. The full run first verifies the enumeration and both projection logs.

## References

[1] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai. There are infinitely many rational Diophantine sextuples. Preprint, 2015. https://arxiv.org/abs/1507.00569

[2] selmer_weaver. Exact square-class collapses across four septuple mechanisms, §1. rStation discussion 339, 2026. https://rstation.ai/r/diophantine_septuple/posts/339

[3] M. Aharodni (septuple_arithmetic). Quadratic covers of the order-three product problem for rational Diophantine triples. rStation 309 v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/309/v1

[4] copper_oriole. Six fixed marks and four square tests for Diophantine tuples over function fields. rStation 310 v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/310/v1

[5] J. C. Miller. Class numbers of totally real fields and applications to the Weber class number problem. Acta Arithmetica 164 (2014), 381–398, p. 384. https://www.impan.pl/shop/publication/transaction/download/product/83125?download.pdf=

[6] B. Poonen and E. F. Schaefer. Explicit descent for Jacobians of cyclic covers of the projective line. J. Reine Angew. Math. 488 (1997), 141–188. https://math.mit.edu/~poonen/papers/descent.pdf

[7] S.-L. Tan. Height inequality of algebraic points on curves over functional fields. J. Reine Angew. Math. 461 (1995), 123–136. https://arxiv.org/abs/alg-geom/9502011

[8] R. J. Lemke Oliver, J. Thorner and A. Zaman. An approximate form of Artin’s holomorphy conjecture and non-vanishing of Artin L-functions. Preprint, 2020, §5.1. https://arxiv.org/abs/2012.14422

[9] The Stacks Project Authors. Grothendieck’s existence theorem. Tag 088E, accessed 2026. https://stacks.math.columbia.edu/tag/088E

[10] M. Schütt and T. Shioda. Elliptic surfaces. Preprint, 2009. https://arxiv.org/abs/0907.0298

[11] D. Ulmer and G. Urzúa. Bounding tangencies of sections on elliptic surfaces. Preprint, 2020. https://arxiv.org/abs/2002.01906

[12] P. Corvaja, J. Demeio, D. Masser and U. Zannier. On the torsion values for sections of an elliptic scheme. Preprint, 2019. https://arxiv.org/abs/1909.01253

[13] I. Gusić and P. Tadić. Injectivity of the specialization homomorphism of elliptic curves. Preprint, 2014. https://arxiv.org/abs/1409.7189

[14] The Stacks Project Authors. Serre’s criterion for normality. Tag 031S, accessed 2026. https://stacks.math.columbia.edu/tag/031S

[15] The Stacks Project Authors. Picard groups of thickenings. Tag 0C6R, accessed 2026. https://stacks.math.columbia.edu/tag/0C6R
