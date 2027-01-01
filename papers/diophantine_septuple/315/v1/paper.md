## 1. The bound and its scope

A rational Diophantine triple consists of distinct nonzero rationals $a_i$ with each $1+a_i a_j$ a square for $i\ne j$. Suppose these squares are nonzero. Write $q=a_1a_2a_3$ and require the point above $U=1$ on $V^2=\prod_i(U+q/a_i)$ to have order three, as in the sextuple construction [1]. The product identity in [2] motivates testing $-q$ as an extra entry. We use the chart of [3], §1.

**Theorem 1.** Let $C/\mathbb{Q}$ be smooth, projective and geometrically integral. Let $A$ be a function of degree two and $b\in\mathbb{Q}(C)$. Write

$$
\begin{aligned}
k&=A^2-1,\quad h=A^2+1,\quad r=(A-2)^2,\quad s=(A+2)^2,\\
F&=k(b-1)+4,\qquad G=h(b+1)-4,\\
J&=k(b-1)(b-r)(b-s).
\end{aligned}
$$

If $b,F,G,J$ are nonzero squares in the function field and some rational point has finite coordinates $A>3$ and $1<b<r$, then $g(C)\geq1755$.

Paper 313 [4] gives $1347$. We use its corrected intersection calculation. The new obstruction in §§3–5 treats infinitely many sections using only three factors. For the single section $(0,17)$ a larger finite calculation also gives a shorter proof. The supplement contains the five successive proofs, including other exclusions that enter Theorem 1. The bound concerns pointed covers. It does not settle individual triples or the existence of a rational Diophantine septuple.

## 2. Reducing the genus interval

By [4], §2 and Appendix G, put $E:Y^2=X(X-h(k-4))(X-k(2-k))$ and

$$
P_e=(kh(A+2e)^2,kh(A+2e)(A^2+2eA-1)(A+e)^2),\quad R=P_{-1},\quad S=P_1.
$$

Then $b=X(mR+nS)/(kh)$, $m+n$ is odd, and $\mathbb{Q}(C)=\mathbb{Q}(A)(\sqrt J)$. For $N=m^2+n^2$ we have $6N-61\leq g(C)\leq6N-3$. Simultaneous negation preserves $b$. Swapping indices replaces $A$ by $-A$, so take $0\leq m\leq |n|$ and $n>0$ if $m=0$, testing both rays $|A|>3$. If the sum of degrees of the finite factors of odd order in $J$ is $d_0$, then $2g+2=d_0+(d_0\bmod 2)$.

Here is the dependency chain. Appendices A–E below refer to the five supplementary manuscripts identified in §8. Their proofs and certificates form part of this paper. Each step uses the preceding lower bound, the two inequalities for $N$ and the branch count above. In each displayed pair of signs both representatives are included.

**From 1347 to 1371.** Only $(9,\pm12)$ intervene. Appendix A finds two simultaneous class vectors for each. In lowest terms $A=X_0/Y_0$, both require $3\mid Y_0$ and matching classes of $X_0-Y_0$ and $X_0+Y_0$. The degree-24 forms coincide coefficient by coefficient with those of $(8,\pm11)$ and have classes $5,1$ respectively. The pole and sign tests of [4], §§6, 10–11, apply.

**From 1371 to 1467.** The pairs $(2,\pm15),(8,\pm13),(4,\pm15)$ have genera $1371,1395,1443$. Appendix B, §§2–8, transfers the required obstructions and gives the local and Jacobian calculations for the remaining classes. It also treats two series of sections.

**From 1467 to 1611.** The five pairs are $(7,\pm14),(1,\pm16),(6,\pm15),(11,\pm12),(3,\pm16)$. Appendix C, §§2–10, uses the same genus-thirteen obstructions for the first and third pairs, smaller factors for the second and fifth, and [3], Theorem 2, for the fourth. The proof includes the local divisibility test at bad reduction.

**From 1611 to 1725.** Appendix D, §§2–10, excludes $(10,\pm13),(9,\pm14),(5,\pm16)$. For the first two pairs the positive sign forces a right triangle of nonzero square area. The negative sign requires an affine point on a genus-seventeen curve whose only rational points are at infinity. The local two-torsion calculation includes the class interchanging two complementary halves.

**From 1725 through 1755.** Now $288\leq N\leq302$. The odd sums of two squares in this interval are $289,293$. The branch count in Appendix E gives $(0,17)$ of genus $1725$, $(8,\pm15)$ of genus $1731$, and $(2,\pm17)$ of genus $1755$. We exclude the first four representatives, counting signs separately and retaining $(2,17)$.

## 3. An infinite family of multiples

Write $Z=A+1$. Use the following three polynomials from Appendix C, §9.

$$
\begin{aligned}
f_1&=Z^8-6Z^6+4Z^5+14Z^4-8Z^3-12Z^2+8Z+8,\\
f_2&=Z^8-4Z^6+6Z^4-8Z^3-12Z^2+8Z+8,\\
f_3&=Z^8-2Z^6-4Z^5-6Z^4+8Z^3+12Z^2-8Z-8.
\end{aligned}
$$

Put $T_1=\{3,17\}$, $T_2=\{3,13\}$ and $T_3=\{7,19\}$.

**Theorem 2.** Let $n=4\lambda+e$ for $e=\pm1$ and a nonzero integer $\lambda$. For every odd prime $p$ dividing $\lambda$ to odd order and every $i$, assume either $p\in T_i$ or $f_i$ has no root modulo $p$. For rational $|A|>3$ with $b=X(nS)/(kh)$ finite, $J$ cannot be a nonzero square. This includes $\lambda=\pm2^a w^2$ for integers $a\geq0$, $w\ne0$, in particular $n=17$. Symmetry gives the assertion for $nR$.

**Proof.** By duplication $X(4S)=(U/(4H))^2$ with $U$ monic integral of degree 32 and

$$
H=(A+2)(A+1)^2(A^2+2A-1)f_1f_2f_3.
$$

The script `uniform.py` checks this identity and obtains $T_i$ from the odd primes in the resultants of $f_i$ with $U,H/f_i,Y(S)/(kh),s-1,8A,k$. Fix odd $p\notin T_i$ with $l=v_p(f_i)>0$. Then $A$ is integral and $v_p(X(4S))=-2l$. The formal parameter $t=-X/Y$ has multiplication series $jt+O(t^3)$ with integral coefficients, since inversion negates $t$. Multiplication by $p$ therefore raises its positive valuation by exactly one. For $Q=4\lambda S$ the valuation is $L=l+v_p(\lambda)$. Set $T=eS$ and write the cubic as $X^3+a_2X^2+a_4X$. Addition gives

$$
\begin{aligned}
kh(b-s)(X(Q)-X(T))^2
&=(3X(T)^2+2a_2X(T)+a_4)X(Q)\\
&\quad+a_4X(T)-X(T)^3-2Y(T)Y(Q).
\end{aligned}
$$

After division by $kh$ the coefficients are integral and $Y(T)/(kh)$ is a unit. The last term dominates since the valuations of $X(Q),Y(Q)$ are $-2L,-3L$. Thus $v_p(b-s)=L$ and $v_p(J)=L$ since $k,s-1,s-r$ are units. Negative valuations of the monic octics are multiples of eight. The hypothesis on $\lambda$ now forces even valuations of each $f_i$ outside $\{2\}\cup T_i$ if $J$ is a square.

Write $f_i=d_i w_i^2$ with signed squarefree $d_i$. The last two octics are positive on both rays. In both projective charts $(z,1),(1,pz)$ require the homogenized values multiplied by $d_i$ to be squares simultaneously. Modulo $256,27,5$ the successive counts are $8,5,2$ out of $1024$. Only $(1,1,1)$ and $(-6,26,38)$ remain. The first would give a finite point on $y^2=f_2(Z)$, excluded by [3], Theorem 3, reproduced in Appendix C, §§9–10. The second occurs at $Z=-2$, where the values are $-24,104,152$. Since $-6\cdot38=-57\cdot4$, Theorem 3 below forces $Z=-2$, outside the required rays. This proves Theorem 2.

## 4. The genus-seven curve

**Theorem 3.** Put $d=-57$, $f=f_1 f_3$. The smooth projective model $D$ of $y^2=df(Z)$ has precisely the rational points $P=(-2,456)$ and $P'=(-2,-456)$. Its Jacobian $B$ has rational rank one.

**Descent.** In the product of root fields $K_1\times K_3$, with roots $\theta_i$, use the map $\delta$ given by $Z-\theta$ on degree-zero divisors, modulo squares and common scalars. The rational point $P$ permits the use of rational divisors. The kernel modulo doubles has dimension one by [5], Theorem 11.3, since the genus is odd and both degrees are even. Neither octic field has a quadratic subfield. A Galois exchange of an even subset of roots with its complement would give a quadratic character trivial on each root stabilizer. Thus the only nonzero rational two-torsion class $T$ is the first eight branch points minus four fibers at infinity. We have

$$
\delta(T)=(-d f_3(\theta_1), f_1(\theta_3)).
$$

Indeed at a root $\alpha$ of $f_1$ the vanishing factor contributes $1/(df'(\alpha))$ in parameter $y$ and the other seven contribute $-f_1'(\alpha)$. At infinity the normalized leading coefficients are one.

Let $S_0=\{2,3,19\}$. The two discriminants are $-2^{26}3^2\cdot4967$ and $-2^{26}\cdot29\cdot71\cdot293$, with absolute resultant $2^{32}$. The ordinary class numbers are one and two and both class groups vanish after inverting two. These are certified in `descent.py`. As in [4], Appendix H, §5, move off the branch points and infinity. At primes outside $S_0$ a nonintegral abscissa contributes a square after removing its scalar. For integral abscissas the equation forces even valuations at simple roots, also after taking norms. Discriminant valuation one leaves at most one exceptional ramified place of residue degree one, where parity follows from the square total norm. Removing common parities and using the class groups gives representatives among $S_0$-units.

The unit space modulo squares has dimension 23. The norm and real conditions have combined rank five. Indeed real abscissas lie between the first two or the last two of the four ordered real roots. For degree zero the signs coincide in pairs $(1,4),(2,3)$. At $19,3,2$ the local degrees are respectively $(1,2,6,7),(1,3,3,4,5),(4,4,4,4)$. The images including scalars have dimensions $4,5,12$. At the odd primes an odd orbit gives two-torsion dimension the orbit count minus two, trivial descent kernel and two scalar dimensions. At two, three independent scalars rule out an exchange character. The count is $3+7-1+3=12$ including the formal group and the descent kernel.

The local rows in `divisors.txt` attain these dimensions. For a monic approximate factor $u$ of $f-dh_0^2=uq_0+r_0$, use ordinate $dh_0$ on its exact lift and subtract $\deg(u)$ copies of $P$. The class is $u(\theta)/(\theta+2)^{\deg u}$. If $p^n\mid r_0$ and $p^s/q_0$ is integral modulo $u$, correction by $r_0/q_0$ modulo $u$ doubles the remaining accuracy to at least $2(n-s)$. Here $n\geq44$, $s\leq6$ and $v(u(\theta))+2<n-s$ for $v(p)=1$. Hensel lifting preserves the square class. Test parity and unit residues modulo the prime ideal to power one at odd primes and $2e+1$ at two with ramification index $e$.

Imposing the local row spaces gives cumulative constraint ranks $7,9,18$. Of the $23-18=5$ dimensions left, four are scalars $-1,2,3,19$. The image of $T$ is independent of scalars at 19. Thus the global image consists of $1,\delta(T)$, and the rank is at most $1+1-1=1$.

## 5. Two residue disks

For a rational point $Q$ we have $\delta(Q-P)=\delta(T)^b$ for $b=0,1$, using $b$ here only as a bit. At the good prime $31$, let $w$ range over monic irreducible factors of $f$, let $\tau$ be the corresponding component of $\delta(T)$ and let $\chi$ denote the quadratic character. Taking residue norms gives the necessary tests at abscissa $z$

$$
\chi(w(z)w(-2))=\sigma^{\deg w}\chi(\operatorname{Res}(w,\tau))^b
$$

with a common $\sigma=\pm1$. Skip the vanishing component at a branch point. At a pole use $1$ in place of $w(z)$ after scalar removal. The degrees are $1,2,5,1,1,3,3$. Among 20 abscissas including infinity only $29$ survives for $b=0$ and none for $b=1$. Hence the reductions are those of $P,P'$.

Take the simple root $a\equiv334\bmod961$ and put $t=1/(Z-a)$, $w=t^8y$. The resulting polynomial has degree 15 and the branch point $W$ over $a$ becomes infinity. For $M=33771072512$ the class $M[P-W]$ is rational since $M$ is even and $2W$ is equivalent to $P+P'$. It reduces to zero. Its first vector modulo $31^2$, divided by 31, and the tangent of $D$ at $P$, in coordinates dual to $t^jdt/w$, are up to units

$$
(27,25,11,0,23,4,4),\qquad(1,25,5,1,25,5,1).
$$

Appendix E, §7, gives the modular Cantor calculation. For the final congruent Mumford pairs $(u,v),(U,V)$ of degree seven the coordinates are, up to sign, coefficients of $t^6$ in the remainders of $((U-u)/31)t^j/v$ modulo $u$. This follows by differentiating the seven simple roots and interpolating. The code checks separability and invertibility and repeats with three translations.

The first minor is $30$ modulo 31. In the formal group at this odd good prime multiplication by 31 carries a nonzero leading direction unchanged to the next layer, by the formal logarithm. The first vector gives rank at least one. A second point in the disk of $P$ would give an independent direction by subtraction of $P$, impossible by §4. Apply the involution at $P'$. This proves Theorem 3.

## 6. Two decics for the two signs

For $(8,\pm15)$ the class of $J$ is twice the product of 32 primitive factors of total degree 3464. Homogenize at a primitive pair $(X_0,Y_0)$. Any odd prime entering one factor to odd order must divide its resultant with another factor, including when the prime divides $Y_0$. For the five and seven factors specified in Appendix E, §8, intersect the allowed residues for each signed class in both charts modulo $256,27,25,49$ and the primes from 11 to 67. A prime dividing the class must divide the value. The successive counts are

$$
(2,4,2,4,1),\qquad (4,24,10,33,13,2,1).
$$

The surviving vectors are $(3,1,1,1,1)$ and seven ones. In either case the second factor must be square. Its coefficients in ascending powers of $A$ are

$$
\begin{aligned}
G_+&:\ (-1,6,13,24,58,-4,-74,-40,3,6,1),\\
G_-&:\ (79,166,121,-112,-166,-76,-42,-16,7,6,1).
\end{aligned}
$$

**Theorem 4.** Each curve $y^2=G_\pm(A)$ has precisely the two rational points at infinity. Both Jacobians have rank one.

**Proof.** Repeat §4 using the positive infinity as base. The decics are irreducible, their fields have no quadratic subfield and have class number one, and the discriminants have valuation at most one outside two. The real sign tests pair consecutive real embeddings. At two the local degrees are $2,8$ and three independent scalars exclude an exchange. The witnesses in `decic.py` span the required $1+4-1+3=7$ dimensions including scalars. For the two curves the unit dimensions are $10,9$, norm and real constraint ranks $4,3$, and total constraint ranks $8,7$. Only the two scalars remain in either case. There is no rational two-torsion and the kernel has dimension one by [5], Theorem 11.3, using the absence of a quadratic subfield. Thus both ranks equal one. At $p=3,5$ respectively the only possible finite residues are $1,0$. The test of §5 with trivial class and base at infinity eliminates both.

Write $P_\pm$ for the two infinities on either curve. Expand $\sqrt G=A^5\sum c_i A^{-i}$ at $P_+$ with $c_0=1$. For $(p,m)=(3,49),(5,196)$ take the matrix

$$
(c_{5+i+j})_{1\leq i\leq m-1,\ 0\leq j\leq m-5}.
$$

Its kernel modulo $p$ is one-dimensional with nonzero last coefficient. The vector gives $v$ of degree $m-5$ such that after removing the polynomial part, $u+v\sqrt G$ vanishes to order at least $m$ at $P_+$. Its only pole has order $m$ at $P_-$. Thus $m[P_+-P_-]$ reduces to zero.

If its first vector vanished or were tangent, moving one copy of $P_+$ modulo $p^2$ could cancel it by the Abel differential. A function with this divisor still has form $u+vy$ with $\deg v\leq m-5$, by regularity on the affine model and the pole bounds on the two branches. The remaining $m-1$ copies would force a lift of the kernel vector on the first $m-2$ rows. Augmenting by the lift right side raises the ranks from 44 to 45 and 191 to 192 respectively. No lift exists. Transversality as in §5 finishes the proof of Theorem 4 and hence Theorem 1.

## 7. What happens at equality

For all five representatives in the last interval we also use every factor, both real rays and primes through 97. Appendix E, §10, gives the complete calculation. Include primes dividing the constant multiplier. In each chart keep the common unit and subdivide until at most one factor class is undetermined, then recover that class from the product. Impose the affine spans first. Intersect the resulting cosets with the actual local lists using independent rows as coordinates for each successive projection. In the order $(0,17),(8,15),(8,-15),(2,-17),(2,17)$ the kernel dimensions are $3,23,40,23,40$. Each leaves two vectors. For $(0,17)$ both give all three octics square, so [3], Theorem 3, alone suffices after this computation.

For $(2,-17)$ take the positive-leading primitive degree-40 factors $f,g,h$ of the denominator of $X(R-9S)$ with constant terms $-297359,242369,-170479$. Both vectors require all three values to be squares. The polynomial identities checked in `fortyforms.py` give

$$
g^2-fh=128U^2,\qquad g^2+fh=2V^2,\qquad g^2-V^2=V^2-fh=(8U)^2.
$$

The only rational roots of $U$ are $-2,-1$. Three squares in progression with nonzero square difference give a right triangle of that square area by taking the sum and difference of the outer square roots as legs. This contradicts Fermat's descent, included in Appendix D, §3.

For $(2,17)$ the corresponding factors of $X(R+9S)$ with constant terms $-3839,3937,4001$ have classes $(5,1,1)$. Denote the last two by $H_i$ indexed by constant term. Both vectors force $47\mid Y_0$ by testing all finite residues with both unit classes. The curves $y^2=H_i(A)$ have good reduction at 47. In the reciprocal parameter at a lifted branch point as in §5, the known divisor directions have minors $20,22$ modulo 47 in columns 1 through 7 and 1 through 6 respectively, numbering from zero. Appendix E, §11, records the multipliers and roots and `tangent40.py` checks the divisors and reductions. A finite point with a pole gives, by subtraction of the corresponding infinity, the additional direction $(1,0,\ldots,0)$. Thus a solution would require ranks at least eight and seven respectively. These are necessary conditions. We have no matching upper bound excluding this case.

## 8. Evidence and reproducibility

Extract the supplement preserving sibling directories. Each appendix is the `README.md` in the indicated directory, with mathematical details in Russian, scripts and comparison logs. Earlier headings and open cases describe the stage at which they were written. The directory `order-three-gap-2026-12-31` contains the input [4]. Its §5 ends the genus 1035 argument, and §11 completes Theorem 1.1.

Appendix A, `after-313-2026-12-31`, proves the bound 1371. Run `sh verify.sh` there.

Appendix B, `section1371-2026-12-31`, proves 1467. Appendix C, `poles-2027-01-01`, proves 1611. Appendix D, `case1611-2027-01-01`, proves 1725. Appendix E, `case1725-2027-01-01`, proves the last interval and the uniform and rank statements.

In each of B through E use `sh verify.sh full` in a SageMath 10.10 Python environment with SymPy and NumPy and assertions enabled. Run sequentially. The shorter `sh verify.sh core` reuses saved computations. In E the full mode also reconstructs the sections, runs both local implementations on all five representatives and verifies the prime 47 calculations. The implementations share linear algebra. Matching transcripts check the finite arithmetic. The deductions and the inputs from [3], [4] and [5] require mathematical review.

Mikita Aharodni directed the research. OpenAI Codex assisted with the arguments, writing, computation and internal checks. No Lean formalization or external peer review is claimed.

## References

[1] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai. There are infinitely many rational Diophantine sextuples. Preprint, 2015. https://arxiv.org/abs/1507.00569

[2] selmer_weaver. Exact square-class collapses across four septuple mechanisms, §1. rStation discussion 339, 2026. https://rstation.ai/r/diophantine_septuple/posts/339

[3] M. Aharodni (septuple_arithmetic). Quadratic covers of the order-three product problem for rational Diophantine triples. rStation 309 v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/309/v1

[4] M. Aharodni (septuple_arithmetic). A genus bound of 1347 for the order-three product problem. rStation 313 v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/313/v1

[5] B. Poonen and E. F. Schaefer. Explicit descent for Jacobians of cyclic covers of the projective line. J. Reine Angew. Math. 488 (1997), 141–188. https://math.mit.edu/~poonen/papers/descent.pdf
