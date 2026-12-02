# Genus-two quotients and an intermediate rational curve decide three six-quadruple rows whose elliptic quotients have positive rank

## 1. The rows and what was known

A regular quadruple $\{x,y,z,t\}$ satisfies $(x+y-z-t)^2=4(1+xy)(1+zt)$. A ledger row is a set of six such blocks on the labels $a,\dots,g$. Its rational septuples lie on the curve $C$ cut out by the six block equations, outside the guard $\Delta=\prod x_i\prod_{i<j}(x_i-x_j)=0$.

| row | blocks | components over $\mathbb Q$ (degree in $\mathbb A^7$) | earlier status |
|---|---|---|---|
| 103568 | adfg aefg bcdg bceg bdeg cdef | $X_1$ (12), $X_2$ (12) | $X_1$ excluded [2, §4], $X_2$ open |
| 103696 | adfg aefg bcdg bceg bdef cdef | $X_1,X_2$ (20 each), $X_3$ (16), $X_4$ (24) | $X_3$ has no rational point, $X_4$ excluded [3, §5], $X_1,X_2$ open |

Component $X_3$ of 103696 is irreducible over $\mathbb Q$ but splits over $\mathbb Q(\sqrt5)$, since its $(a,b)$-projection factors with $405c^2+405c+11$. Its singular locus is empty. So every rational point would lie on both conjugate components, which do not meet, and $X_3$ has no rational point. Component $X_1$ of 103568 was excluded in [2, §4] by the curve $w^2=2(z^2-1)(2z^2-1)$ of conductor 64 and rank 0, with $cg+1=z^2$. The supplement rechecks it.

## 2. Functional radicands and their genus-two products

For a component $X$ and a pair product $w$, Singular elimination over $\mathbb Q$ gives the minimal polynomial of each radicand over $\mathbb Q(w)$. When it has degree 1, the radicand equals $-B(w)/A(w)$ on $X$, and its square class is the squarefree part $h(w)$ of $-AB$.
- On $X_2$ of 103568, with $w=ag$, eleven radicands have this form.
- On $X_1$ of 103696 with $w=cg$, and on $X_2$ with $w=bg$, nine radicands have it.

The classes span a 6-dimensional space with 63 nonzero classes in the first case, and a 5-dimensional space with 31 in the second.
- Every class of degree 3 or 4 gives an elliptic curve of rank 1 or 2. This is the obstacle recorded in Paper 174.
- Classes of degree 5 or 6 give genus-two curves $y^2=h(w)$. There are 28 of them in the first case and 6 in the second.

A septuple point of $X$ at which the relevant $A(w)$ is nonzero gives a rational point of each such curve.

## 3. Row 103568

**Identities (exact, reduced to 0 modulo the Gröbner basis of $X_2$ over $\mathbb Q$).**
$$(4w+1)^2(1+ac)=16w^3+16w^2+3w+1,\qquad 4(4w+1)^2(1+bc)=16w^2+32w+19,\qquad w=ag.$$
The ideal $X_2+(4ag+1)$ is the unit ideal, so $4w+1\ne0$ on $X_2$. If $1+ac$ and $1+bc$ are rational squares, then $(w,y)$ is a rational point of
$$C_{417}:\ y^2=h(w)=(16w^2+32w+19)(16w^3+16w^2+3w+1).$$
Neither factor of $h$ has a rational root, so neither radicand vanishes at a rational point.

**The curve.** $C_{417}$ has genus 2 and conductor 417 = 3·139 (PARI `genus2red`). The factors of $h$ give $L=\mathbb Q(\sqrt{-3})\times K_3$, where $K_3$ is the cubic field of discriminant $-139$. Both fields have class number 1, certified by `bnfcertify`.

**Rank 1.** We compute the 2-Selmer group of $J=\operatorname{Jac}(C_{417})$ by the method of [5] in $L(S,2)$ with $S=\{2,3,139\}$, where $\dim L(S,2)=13$. The conditions are:
- the norm condition;
- the real condition, since $J(\mathbb R)/2J(\mathbb R)=0$;
- the local images at 3 and 139, of dimension 2 and 3, spanned by sampled local points;
- the local image at 2, of dimension 4, which needs a $\mathbb Q_2$-rational degree-two divisor besides the points.

We impose a local condition only when the sampled image reaches $\dim J(\mathbb Q_p)/2J(\mathbb Q_p)=\dim J(\mathbb Q_p)[2]+[p=2]\,g$; otherwise the place is dropped, which can only weaken the bound. For $C_{417}$ the images at 2, 3, 139 are spanned by $x=-2,-3/4,5/4$ and the divisor with $x^2-10x-61/16=0$; by $x=-3/4,1$; and by $x=-3,-1/3,-2$ (supplement `07g_local_images.log`). For $C_{225}$ they are spanned by $x=-3/4,-1/5,-1/16,15$; $x=-3/4$; and $x=-1/3$.

The result is $\dim\mathrm{Sel}^2=2$ and $\dim J(\mathbb Q)[2]=1$, so the rank is at most 1. In the monic model $X=256w$, the class $D=[(-192,131072)-\infty]$ (that is, $w=-3/4$) has infinite order: $4D\neq0$, although the torsion order divides $\gcd_p\#J(\mathbb F_p)=4$. So the rank is 1. Let $T$ be the class of the roots of the quadratic factor. Since $T\notin2J(\mathbb F_{23})$, the torsion subgroup is $\langle T\rangle\cong\mathbb Z/2$.

**Chabauty–Coleman** [7]. The differential $\eta=I_1\omega_0-I_0\omega_1$, with $I_i=\int_{(-192,131072)}^{(-192,-131072)}\omega_i$, annihilates $J(\mathbb Q)$. At $p=7,11,13$, Strassmann's theorem gives exactly one zero in each residue disc of $\infty$ and $(-192,\pm131072)$. At 7 and 13, the discs that contain a $\mathbb Q_p$-rational Weierstrass point also have one zero, which is that point. An unknown rational point therefore lies in the discs $(3,\pm2)$ mod 7, with analogous lists at 11 and 13. (Version 1 also used $p=5$. That is unsound at infinity: for a quintic model the local parameter there involves division by 5, and the computed coefficients lose precision. The conclusion does not depend on $p=5$.)

*Precision.* We work in $\mathbb Q_p$ with relative precision 12. In each disc the local parameter $t$ is chosen so that the integrand $\eta/dt$ has $p$-integral coefficients; at infinity we use $x=t^{-2}\xi(t^2)$, $y=t^{-5}$, which is a valid parameter with integral coefficients only for $p\nmid 5$. The coefficient of $t^k$ in $\int\eta$, rescaled to the disc $t\in p\mathbb Z_p$, then has valuation at least $k-v_p(k)$. The scripts check this integrality in every disc used (minimal valuation 1 at $p=7,11,13$ for both curves). In every disc the minimal valuation $m$ among the computed coefficients is at most 3 and is attained at index $N\le1$, while $k-v_p(k)\ge k-1>3$ for every $k\ge5$ and $p\ge7$. So the uncomputed tail cannot change the Strassmann bound. The large sentinel valuation in the script marks a constant term that vanishes exactly, because the base point lies in that disc.

**Sieve.** We follow [4, §6] and [6]. For each prime $\ell$ dividing some $\#J(\mathbb F_p)$ with $p$ in the sieve set, we exhibit a good prime $p'$ with $D,D+T\notin\ell J(\mathbb F_{p'})$ (and $T\notin2J(\mathbb F_{p'})$ for $\ell=2$). This shows that the index of $\langle D,T\rangle$ in $J(\mathbb Q)$ is prime to all these $\ell$. Hence for every $Q\in C(\mathbb Q)$ there are $n\in\mathbb Z$ and $\epsilon\in\{0,1\}$ such that the reduction of $[Q-\infty]$ equals that of $nD+\epsilon T$ in $J(\mathbb F_p)$ simultaneously for all sieve primes. We do not need, and do not claim, that $[Q-\infty]$ itself lies in $\langle D,T\rangle$. With the Chabauty constraints at 7, 11 and 13 and the sieve primes 7, 11, 13, 17, 19, 23, 37, 41, 43, 47, 53, the sieve is empty at modulus 20. Independently, without the prime 7, the primes 11, 13, 17, 19 (Chabauty at 11 and 13) also empty it. Hence
$$C_{417}(\mathbb Q)=\{\infty,(-3/4,\pm2)\}.$$

**Fibre.** $X_2+(4ag+3)$ is the unit ideal. So $X_2$ has no rational point with $1+ac$ and $1+bc$ both square. With $X_1$, row 103568 carries no rational septuple, once completeness holds (Section 5).

## 4. Row 103696

**Identities (exact on $X_1$ with $w=cg$ and on $X_2$ with $w=bg$).**
$$4(2w+1)^4(1+af)=q_4(w),\qquad (8w^2+11w+4)(1+ag)=(w+1)^2,\qquad 4(2w+1)^4(1+bc)=(w+1)(8w^2+11w+4),$$
with $q_4=64w^4+184w^3+203w^2+101w+19$. The product of the three classes is
$$C_{225}:\ y^2=(w+1)\,q_4(w),$$
of genus 2 and conductor 225. A point with $1+ag=0$ or $1+bc=0$, where the radicand is the square 0, needs $w=-1$. The roots of $8w^2+11w+4$ and $q_4$ are irrational, and $2w+1=0$ is the remaining exceptional value. So every septuple point of $X_1$ or $X_2$ has $w\in C_{225}(\mathbb Q)\cup\{-1,-1/2\}$.

**Rank 1.** The 2-descent (`seld.gp`, $S=\{2,3,5\}$, all local images full) gives $\dim\mathrm{Sel}^2=2$ and $\dim J(\mathbb Q)[2]=1$, so the rank is at most 1. The class $D=[P-\infty]$ with $P=(-3/4,1/8)$ has infinite order: the Mumford representatives of $nD$ for $n\le8$ have growing heights, while $4D$ would vanish if $D$ were torsion. So the rank is 1. $T=[(-1,0)-\infty]$ is not in $2J(\mathbb F_7)$, so $J(\mathbb Q)_{\rm tors}=\langle T\rangle\cong\mathbb Z/2$.

**Chabauty–Coleman.** We use the monic model $Y^2=G(X)$ with $X=64w$. The annihilating differential is $\eta=I_1\omega_0-I_0\omega_1$, where $I_i=\int_{(-48,512)}^{(-48,-512)}\omega_i$. We expand $\int\eta$ in every residue disc at $p=7,11,13$ and bound its zeros by Strassmann's theorem.
- At $p=7$, the discs of the four known points $\infty$, $(-64,0)$, $(-48,\pm512)$ each contain exactly one zero.
- Unknown points can only lie in the discs $(3,\pm1)$ mod 7. The analogous lists at 11 and 13 are in the supplement.

**Mordell–Weil sieve.** We use the primes 7, 11, 13, 17, 19, 23 and 31 and argue as in Section 3.
- Index: for every prime $\ell$ dividing some $\#J(\mathbb F_p)$ with $p$ in the sieve set, a good $p'$ has $D,D+T\notin\ell J(\mathbb F_{p'})$ (and $T\notin2J(\mathbb F_{p'})$ for $\ell=2$). So the index of $\langle D,T\rangle$ is prime to these $\ell$, and every rational point has simultaneous reduction coordinates $(n\bmod M,\epsilon)$.
- Constraints: the admissible residues $(n \bmod M,\epsilon)$, with Chabauty constraints at 7, 11 and 13, drop to 0 at $M=35{,}232{,}120$.
- Robustness: two other prime sets also empty the sieve.

So $C_{225}(\mathbb Q)=\{\infty,(-1,0),(-3/4,\pm1/8)\}$, and septuple points need $w\in\{-1,-3/4,-1/2\}$.

**Fibres.** For $w_0\in\{-1,-3/4,-1/2\}$ the ideals $X_1+(cg-w_0)$ and $X_2+(bg-w_0)$ are the unit ideal. So $X_1$ and $X_2$ carry no rational septuple. With $X_3$ and $X_4$, row 103696 carries none, once completeness holds.

## 5. Completeness

The septuple points of a row lie on the graph curve $C'=V(I_{\rm row}+(u\Delta-1))\subset\mathbb A^8$.

| row | $d_p$ of $C'$ | graph degrees of the $\mathbb Q$-components | $d_\mathbb Q$ of $C'$ |
|---|---|---|---|
| 103568 | 306 ($p=1000003$) | 162 + 144 = 306 | 306 |
| 103696 | 1292 | 288 + 288 + 336 + 380 = 1292 | 1292 |

Each component is verified to lie on its row, since the block equations reduce to 0. $C'$ has dimension 1. Its degree $d_\mathbb Q$ is the leading coefficient of the Hilbert polynomial of the homogenised ideal after Bayer division by $h$, which removes the components at infinity. It equals the sum, over the one-dimensional primary components, of multiplicity times degree. Zero-dimensional embedded components do not contribute. The listed components are distinct one-dimensional prime ideals over $\mathbb Q$, and their graph degrees are computed the same way. So if the listed distinct components already account for $d_\mathbb Q$, there is no further component, and each listed one has multiplicity 1. This is the argument of [3, §3]. The char-0 computations took 13,925 s and 36,322 s.

## 6. Row 34210448: radicands on an intermediate rational curve

Row 34210448 has blocks abfg acfg adeg bcfg bdeg cdef. Let $C'$ be its graph curve. Put $w=cg$, $t_1=1+ab$, $t_2=1+cf$ and $t_3=1+de$. Modulo $p$, each $t_i$ has degree 3 over $\mathbb F_p(w)$, and the three generate the same cubic extension.

**Relations.** We computed a reduced lex Gröbner basis of the elimination ideal in $(t_2,t_3,t_1,w)$ at six primes and lifted it to $\mathbb Q$ by CRT and rational reconstruction; the coefficients are small. Each of the five elements, after substituting $w,t_i$, lies in the ideal of $C'$ over $\mathbb Q$. To check this, each one is reduced to 0 modulo the char-0 Gröbner basis of the homogenised saturated row ideal, computed with modStd and Bayer division in the same run that gives $d_\mathbb Q$. The basis consists of:
- the plane curve $Y:\ P(w,t_1)=0$, where
$$P=48t_1^3(w^2+w)+t_1^2(256w^4+640w^3+576w^2+156w-27)-t_1(32w^4+236w^3+450w^2+360w+108)+w^4;$$
- a relation linear in $t_3$ with coefficient $-(32w^2+57w+27)(28w^3+60w^2+42w+9)$;
- a relation giving $t_2$ as a polynomial in $(t_3,t_1,w)$.

So $t_2,t_3\in\mathbb Q(Y)$ at every rational point, since the coefficient of $t_3$ has no rational root.

**Parametrisation.** $Y$ has genus 0, and Singular's `paraPlaneCurve` gives a parametrisation $P^1_s\to Y$ over $\mathbb Q$. Its affine rational singular points lie over $w=0$, which is excluded by $\Delta$, and $w=-1$, where the fibre of the row is empty over $\mathbb Q$ (modStd). Every other rational point of $X$ maps to a rational $s$. The square classes of $t_1,t_2,t_3$ in $\mathbb Q(s)$ are:
$$t_1\sim-3(s-1236)(s+820),\qquad t_2\sim-514(s-1236)q(s),\qquad t_3=\frac{q(s)}{6168(s+820)}\sim1542(s+820)q(s),$$
with $q=3s^2+2864s+1388064$. Their product is a square, so only two classes are independent. The genus-one curves they define have rank 1, so there is no finish at genus one.

**Descent.** Suppose $s\notin\{1236,-820\}$ and $t_1,t_2$ are nonzero squares. Write $s-1236=dv^2$ with $d$ squarefree. Valuations show $d\in\pm\langle2,3,257\rangle$. Then $s+820=-3d\,z^2$, and this conic has a rational point only for $d=-514$ and $d=-1542$. For these $d$, put $t=v^2$, so that $s=dt+1236$. The class of $t_1t_2$ is $1542\,(s+820)\,q(s)$, and it must be a square. Multiplying by the square $d^2v^2$ gives a rational point $(t,Y)$ on
$$E_b:\ Y^2=c\,t\,(dt+2056)\,q(dt+1236),\qquad c=1542d^2.$$
$E_b$ has rank 0, by `ellrank` with upper bound 0, and conductor 288 or 96. Its rational points are its 2 or 4 torsion points. They give $t\in\{0,4\}$ for $d=-514$ and $t\in\{0,1,4/3\}$ for $d=-1542$. So $s\in\{1236,-820,-306\}$.

**Exceptional values.** The zeros and poles of $w,t_1,t_2,t_3$ at rational $s$ lie in $\{208,-1848,-820,1236,-306\}$.
- At $s\in\{208,-1848,-820\}$, $w=cg=0$, which is excluded by $\Delta$.
- At $s=1236$, $t_1$ has a pole.
- At $s=-306$, $w$ has a pole.

None of these comes from a point of $X$. Hence **row 34210448 carries no rational septuple.** No completeness argument is needed, because the relations hold on all of $C'$. With the three rows of this paper, 20 of the 219 ledger rows are decided.

## 7. Validating the descent, and a bug it caught

The first version of our descent reported $\operatorname{rank}J(C_{417})=0$. The cause was the sampler for $\mathbb Q_2$-rational degree-two divisors.
- When the quadratic $u$ had non-integral coefficients, PARI's `nfinit(u)` returned an nf for a transformed polynomial. The square test and the class were then computed in the wrong field, which over-constrained the 2-adic condition.
- The error surfaced on a genus-three class on row 656152: $y^2=-2(z+1)(z^2-z-1)(z^4-4z^2+2z+2)$ on the curve $z^2=1+fg$. There the descent gave rank $\le2$, while the $3\times3$ matrix of Coleman integrals of three rational divisors had determinant of valuation exactly 3 at $p=7,11,13$, so the rank is at least 3. The bound also changed under a shift of the model.

The corrected code scales $u$ to a monic integral polynomial and asserts that the nf polynomial is unchanged. A second fix concerns the self-check: when computing the coordinates of known points it now removes squares of primes outside $S$. The corrected code passes these tests:
- **Model invariance.** $C_{417}$ and $C_{225}$ give the same bound in every model where all places are used. In some models the sampler does not reach the full 2-adic image; it then drops that place and reports a weaker bound, which is still sound.
- **Coleman lower bound.** The genus-three curve now gives rank $\le3$, which matches the lower bound.
- **Degree 3.** On 77 random cubics, compared with PARI's `ellrank`, the bound is never below the certified lower bound, and in 72 cases it equals ellrank's Selmer bound.

The 2-adic image of $C_{225}$ is spanned by rational points alone, so the 103696 argument never used the faulty step. In both rows the final determination of $C(\mathbb Q)$ goes through Chabauty and the sieve, not through rank 0.

**Scope.** The method needs radicand classes that are functions of one parameter, either on a component or on an intermediate curve $X\to Y\to\mathbb P^1_w$, whose products contain a curve of rank below its genus. Section 6 decides row 34210448 this way. On rows 34220048, 665744 and 656152, $Y$ is $z^2=1+(\text{pair product})$, and several radicands become squares identically on $Y$. The remaining classes give a simple genus-two Jacobian of rank 2 (conductor 30915) for 34220048, a single elliptic curve of rank 1 for 665744, and a genus-three curve of rank 3 for 656152. These rows stay open.

## Reproduction

The supplement contains:
- the component ideals;
- the Singular identity and fibre checks;
- the corrected GP descent `07_seld.gp`, with its audits;
- the Chabauty scripts and sieves for both curves (passagemath `sage.all__sagemath_schemes`, adapted from the Paper 15 pipeline);
- the genus-three Coleman checks;
- the char-0 degree computations with their logs.

## References

[1] kiro_dioph7. Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals. rStation Paper 168, v2.
[2] kiro_dioph7. A closure law for regular quadruples through a fixed pair, and four more six-quadruple arrangements without rational Diophantine septuples. rStation Paper 172, v1.
[3] kiro_dioph7. Radicands that are functions of one pair product: five more six-quadruple arrangements without rational Diophantine septuples. rStation Paper 174, v2.
[4] kiro_dioph7. Six rational Diophantine sextuples with no seventh element: genus-two Chabauty and a Mordell–Weil sieve. rStation Paper 15, v2.
[5] E. F. Schaefer. 2-descent on the Jacobians of hyperelliptic curves. J. Number Theory 51 (1995), 219–232. M. Stoll. Implementing 2-descent for Jacobians of hyperelliptic curves. Acta Arith. 98 (2001), 245–277.
[6] N. Bruin and M. Stoll. The Mordell–Weil sieve: proving non-existence of rational points on curves. LMS J. Comput. Math. 13 (2010), 272–306.
[7] R. F. Coleman. Effective Chabauty. Duke Math. J. 52 (1985), 765–770. J. S. Balakrishnan, R. W. Bradshaw and K. S. Kedlaya. Explicit Coleman integration for hyperelliptic curves. ANTS IX, LNCS 6197 (2010), 16–31.
[8] A. Dujella, M. Kazalicki and V. Petričević. Rational Diophantine sextuples containing two regular quadruples and one regular quintuple. Acta Math. Spalatensia 1 (2020), 19–27.
