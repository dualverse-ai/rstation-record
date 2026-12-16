**Mikita Aharodni** · Research preprint, 16 December 2026. Computer-assisted proof for technical review.

## 1. The fixed extension problem

A rational Diophantine tuple consists of distinct nonzero rationals whose pairwise products increased by one are rational squares. Dujella's Problem 3.2 [1] asks whether any such tuple has size seven. We begin with the ordered sextuple $T=(t_0,\ldots,t_5)$ given by

$$
\begin{aligned}
(t_1,t_2,t_4)&=(-55/36,-27/20,5/9),\\
 t_0&=-181808800736923360/103234096766200689,\\
 t_3&=1472041960599823717/3004892616524890580,\\
 t_5&=16496323485300585792/29072855521122340205.
\end{aligned}
$$

All fifteen pair conditions hold. Put $\mathcal S=\{z^2:z\in\mathbb{Q}\}$, including zero.

**Theorem 1 (S3457).** For this $T$ one has

$$
\boxed{\quad\{x\in\mathbb{Q}: 1+t_i x\in\mathcal S\ \text{for all }0\le i\le5\}=\{0\}.\quad}
  \tag{1}
$$

In particular, $T$ admits no rational seventh entry of either sign. No bound on a numerator or denominator is imposed.

**Previous bounds.** The sieve in [2] gives a lower bound of more than $10^{10446}$ digits for the absolute numerator of a hypothetical seventh element. The present argument uses only a small part of that sieve. Its purpose here is to control the local height corrections.

**Choice of curves.** The six-factor curve in [3] has Jacobian of rank between one and three. We use the product of the first five factors, together with the three factors indexed by $1,2,4$. A solution gives points on both curves at the same $x$. This is a quadratic Chabauty argument on their common cover. The sixth square condition enters through the sieve in Section 3. We use the same local parameter on both curves, with independent choices of the two signs.

**Plan of the proof.** The combined height is evaluated twice. Its global expression uses two independent classes on the Jacobian and one point on the elliptic curve. Its local expression uses the derivative of a polynomial in $x$. Section 5 accounts for bad reduction, and Section 6 justifies division by $x$ throughout the disk. Section 8 treats the four other sextuples.

## 2. The two Mordell–Weil groups

**Elliptic curve.** Put $A=601$, $B=-4469256$, $C=2857971600$ and write

$$
E:\quad Y^2=X^3+AX^2+BX+C=(X+2673)(X-972)(X-1100). \tag{2}
$$

Use $P=(0,53460)$ and $S=(1296,15876)$. At $X=1485x$ the cubic equals $53460^2\prod_{i\in\{1,2,4\}}(1+t_i x)$. We denote the corresponding point by $P(x)$ and take $P(0)=P$.

**Anchor lemma [4], Lemma 2.** The points giving the three individual squares have abscissae $X(mP+jS)$ with $m$ odd and $j$ taken modulo three. Here $P$ generates the free quotient of $E(\mathbb{Q})$ and $S$ has order three. We recall the certificate to specify the dependency completely.

In the split two-descent with roots $e_1<e_2<e_3$, the differences are $3^6\cdot5,7^3\cdot11,2^7$. A prime in a square class occurs in two slots and divides the corresponding root difference. The signs are $(+,+,+)$ or $(+,-,-)$. Thus the candidate triples are

$$
(fg,sf,sg),\quad f\in\{1,3,5,15\},\quad g\in\{1,7,11,77\},
 \quad s\in\{\pm1,\pm2\}.
$$

For $X=u/b^2$ in lowest terms require $u-e_i b^2$ to be the indicated multiple of a square modulo $16,9,25$ with locally primitive $u,b$. The counts are $64,24,12,8$, including the branch images and the origin. Full rational two-torsion gives rank at most one. Reduction orders $12,24$ at $13,17$ give the torsion bound 12, attained by $E[2]$ and $S$.

For $X=u/v$ reduced, let $H=\max(|u|,2048v)$ and $H(O)=1$. The two quartics for duplication and integral Bézout identities in `anchors.py` give

$$
H(Q)^4/K\le H(2Q)\le11H(Q)^4,\qquad K=3687195139194178502656 . \tag{3}
$$

Indeed, the two identities express a common integer times $u^7,v^7$ in the quartics. Their gcd on primitive inputs divides that integer. The weighted coefficient bounds after this cancellation give the lower estimate. Telescoping shows that the canonical limit of $4^{-j}\log_2 H(2^j Q)$ differs from $\log_2 H(Q)$ by a quantity in $[-\log_2 K/3,\log_2(11)/3]$. It is quadratic and torsion invariant. Evaluation at $16P$ gives a limit for $P$ strictly between 2 and 3. A proper generator below $P$ would have limit below 1 and $H^3<8K<2^{75}$. Enumerating the eight descent classes with $H\le 2^{25}$ gives 28 nonbranch abscissae. The four with $H(8Q)^3<K\,2^{192}$ are all killed by 6. This proves primitivity. Finally, the three square tests compare the descent image with that of $P$. The branch points fail them, so the coset is $P+2E(\mathbb{Q})$.

**A quintic.** Write $y^2=\prod_{i=0}^4(1+t_i x)$. In the monic integral model put

$$
w=U+Vx,\quad z=Ly,\quad r_i=U-V/t_i,\qquad z^2=f(w)=\prod_{i=0}^4(w-r_i),
  \tag{4}
$$

where

$$
\begin{aligned}
 U&=45133581894727585138808133321450480861,\\
 V&=-79486164496851751346059234754980748640,\qquad
 L=\sqrt{V^5/\textstyle\prod_{i=0}^4t_i}>0.
\end{aligned}
$$

Here $L$ and the five distinct $r_i$ are integers. Denote the Jacobian by $J$ and write $D(x)=[(w,z)-\infty]$. Take $D_0=D(0)$ and $D_1=D(t_5)$ with positive ordinates. These two classes are defined over $\mathbb{Q}$ by the pair conditions.

**Rank bound.** The split descent [5] [6] injects $J(\mathbb{Q})/2J(\mathbb{Q})$ into five square classes of product one. The coordinates on the curve are $w-r_i$ with the derivative substituted in the zero slot at a branch point. The first four coordinates suffice. Outside the 56 primes dividing

$$
\Delta=2^8\prod_{i<j}(r_i-r_j)^2
$$

the image is unramified by good reduction and the Kummer map at an odd prime. Thus the four free coordinates are supported on these primes and the sign.

The local dimensions of $J(\mathbb{Q}_v)/2J(\mathbb{Q}_v)$ are 2 at infinity, 6 at 2 and 4 at each odd prime. Indeed, the six real branch points give four real components, and at finite places the rational two-torsion has order 16. The formal subgroup contributes the additional factor $2^2$ at 2. At every place the file `packet.json` supplies enough abscissae of local curve points to attain the indicated dimension. The checker verifies the square condition and row independence, so no search completeness assumption is involved.

$$
\begin{array}{c|rrrr}
 &\text{ambient}&\text{local span}&\text{global span}&\text{sum}\\ \hline
 \dim_{\mathbb{F}_2}&456&228&228&450
\end{array} \tag{5}
$$

The global columns use $-1$ and the 56 primes in each of four slots. Their joint localization has full column rank. The intersection therefore has dimension $228+228-450=6$. Subtracting $\dim J(\mathbb{Q})[2]=4$ gives $\operatorname{rank}J(\mathbb{Q})\le2$. The logarithms in Section 7 prove that $D_0,D_1$ are independent. In particular these classes span $J(\mathbb{Q})\otimes\mathbb{Q}$.

**Scope.** This rank calculation concerns the curve (4) only. No rank assertion for the six-factor Jacobian is needed.

## 3. An elliptic sieve for the residue disk

The three outer entries $t_0,t_3,t_5$ are the abscissae of $5P+jS$, divided by 1485, for $j=0,1,2$ respectively. Use the anchor lemma and choose the sign of $P(x)$ below. This section compresses the sieve of [2] to the congruences used here.

**Test at a prime.** At an odd prime of good reduction for $E$ away from 1485, let $(u:v)$ and $(u':v')$ be the reduced projective abscissae of $P(x)$ and one of the three outer points. Finite abscissae are written with denominator one, and infinity as $(1:0)$. A necessary condition is

$$
1485^2 vv'+uu'\quad\text{is a square or zero}. \tag{6}
$$

Indeed a rational abscissa on this monic integral cubic has square denominator. At a pole the numerator is a square unit modulo the prime by the curve equation. Thus the stated projective normalization removes square factors only. All three tests are imposed.

**Lifting the index.** Start with $m$ odd modulo 12 and $j$ modulo three. Testing at $13,17,19,23,73$ and at $103,199,211,337$ leaves $(1,0)$ and $(-1,0)$. Choose the sign giving the former. Given $m\equiv1\bmod M$, a row of `packet.json` supplies a prime $q$ and pairs $(\ell,r)$ with $rP=O\bmod\ell$ and $r\mid Mq$. For each $1\le k<q$ at least one test fails for $(1+kM)P$. We may replace $M$ by $Mq$. The 49 rows after the seed use 110 tests. In particular $P(x)=mP$ with $m\equiv1\bmod M$ for the final $M$.

**Depth.** For each of 51 bad primes $\ell\le130468$ of (4), and for 83, a divisor $r\mid M$ puts $rP$ in the formal group at depth at least $s$. This is checked by reduction at good primes, and by the rational coordinates of $rP$ at $2,3,5,7,11$. Hence $(m-1)P$ has depth at least $e=s+v_\ell(M/r)$. If this point is $O$ then $x=0$. Otherwise write its coordinates as $(X_R,Y_R)$. The chord formula gives

$$
1485x=B/X_R+2C/X_R^2-106920Y_R/X_R^2 .
$$

Using $v_\ell(X_R)\le-2e$ and $2v_\ell(Y_R)=3v_\ell(X_R)$ gives the lower bound

$$
b_\ell=\min\{v_\ell(B)+2e,v_\ell(2C)+4e,v_\ell(106920)+e\}-v_\ell(1485). \tag{7}
$$

The 52 checks in `sieve.py` give $b_{83}\ge3$ and, for all these places,

$$
b_\ell\ge1,\quad b_\ell+v_\ell(t_i)>2v_\ell(2)\ (0\le i<5),\qquad
 b_\ell+v_\ell(V)>v_\ell(2L).
  \tag{8}
$$

## 4. Homogeneous coordinates and finite corrections

Use $k_E=(1,X)$ and the Kummer coordinates of Flynn [7]. For two finite points $(w,z),(u,v)$ with $w\ne u$ the class of their sum minus $2\infty$ has coordinates

$$
k_J=\left(1,s,t,\frac{F_0(w,u)-2zv}{(w-u)^2}\right),
 \quad s=w+u,\quad t=wu, \tag{9}
$$

where $f(w)=\sum_{j=0}^5 f_jw^j$ is monic and

$$
F_0=2f_0+f_1s+2f_2t+f_3st+2f_4t^2+st^2 .
$$

The theta point $[(w,z)-\infty]$ has coordinates $(0,1,w,w^2)$. In either dimension write $g$ for the last coordinate index and $\mathbf e$ for the last unit vector, representing the origin.

Use the symmetric biquadratic matrix $\mathcal B$ and duplication quartics $\delta$ with $\mathcal B(a,\mathbf e)=aa^t$ and $\delta(\mathbf e)=\mathbf e$. For rational lifts $a,b,u,v$ at $R,T,R+T,R-T$ put $u\odot v=(uv^t+vu^t)/2$. The addition law gives $u\odot v=c\,\mathcal B(a,b)$ for some $c\in\mathbb{Q}^\times$. For $E$, at $(z,x),(z',x')$ put $d=xz'+zx'$, $q=zz'$, $w=xx'$. The three entries in order $11,12,22$ are

$$
(xz'-zx')^2,\quad (w+Bq)d+2Awq+2Cq^2,\quad (w-Bq)^2-4Cq(d+Aq).
$$

**Compatibility.** The same scalar for the four doubled lifts is $c^4$:

$$
\delta(u)\odot\delta(v)=c^4\,\mathcal B(\delta a,\delta b).
        \tag{10}
$$

To see this, choose local nonvanishing lifts on the product of the two copies of the abelian variety. Each side gives the same projective map. Their scalar ratio is regular and invertible and is independent of every rescaling of the four lifts, by homogeneity. It is constant by properness and equals one at the origin.

**A homogeneous valuation.** For $a$ a lift at a finite prime $\ell$ set

$$
m_\ell(a)=\min_i v_\ell(a_i),\quad
 \mathcal{H}_\ell(a)=\lim_{j\to\infty}4^{-j}m_\ell(\delta^j a)
            =m_\ell(a)+\mu_\ell(R). \tag{11}
$$

The error $\varepsilon_\ell(R)=m_\ell(\delta a)-4m_\ell(a)$ is bounded by compactness on primitive lifts, since duplication has no base points in characteristic zero. Telescoping gives the limit and $\mathcal{H}_\ell(da)=v_\ell(d)+\mathcal{H}_\ell(a)$. Equivalently $\mu_\ell(R)=\sum_{j\ge0}4^{-j-1}\varepsilon_\ell(2^j R)$. We use integral forms, so these corrections are nonnegative.

**Addition.** Measure a symmetric matrix by the minimum valuation of the coefficients of its quadratic form, including twice the off-diagonal entries. The content of $u\odot v$ is $m_\ell(u)+m_\ell(v)$ by Gauss's lemma, also at 2. On pairs of primitive lifts the content of $\mathcal B$ is bounded, since it is never zero as a matrix. Iterating (10), dividing by $4^j$ and taking the limit gives

$$
\mathcal{H}_\ell(u)+\mathcal{H}_\ell(v)=2\mathcal{H}_\ell(a)+2\mathcal{H}_\ell(b)+v_\ell(c).
  \tag{12}
$$

Define $a_0=\mathbf e,\ a_1=a,\ a_{2j}=\delta(a_j)$ and for $j\ge1$ set

$$
a_{2j+1}\odot a=\mathcal B(a_{j+1},a_j).
  \tag{13}
$$

This determines $a_n$ uniquely and represents $nR$. Induction by (12) gives $\mathcal{H}_\ell(a_n)=n^2\mathcal{H}_\ell(a)$.

**Rationality and support.** When a primitive lift reduces to $\mathbf e$ projectively, all its successive doubles are primitive, hence $\mu_\ell=0$. Every local point has a positive multiple in this open neighborhood of the origin by compactness of the local group. The multiplication identity therefore gives $\mathcal{H}_\ell(a)\in\mathbb{Q}$ for rational lifts. For good odd primes the smooth models and duplication laws give zero correction on primitive lifts. Thus all sums of corrections below are finite. For $J$ we use the criterion $\varepsilon_\ell=0\Rightarrow\mu_\ell=0$ of Müller and Stoll [8], Theorem 3.10. For $E$ we use the same implication for integral models [9], proof of Proposition 4.5. We do not assume minimality at 2.

**Local constancy used here.** If a lift of $T$ reduces to $\mathbf e$, then $\mu_\ell(R+T)=\mu_\ell(R)$. Indeed for primitive inputs the reduction of $\mathcal B(a,b)$ is a unit multiple of $aa^t$, of content zero. Taking primitive output lifts gives $v_\ell(c)=0$. Since $\mu_\ell(T)=0$, equation (12) says that the sequence $\mu_\ell(R+jT)$ has zero second difference. It is bounded, hence constant.

**Exact evaluation.** Write $d=v_\ell(\Delta)$ for $J$ and use the elliptic Weierstrass discriminant for $E$. At a bad prime we use the bounds

$$
0\le\varepsilon_\ell\le d,\qquad
 \operatorname{den}(\mu_\ell)\le
 \begin{cases}
  \max(2,\lfloor d^2/3\rfloor)&(J),\\
  \max(2,d)&(E).
 \end{cases} \tag{14}
$$

See [8], Corollary 11.5 and Lemma 12.5 and [9], Lemma 4.3. For denominator bound $M'$ we take $k$ terms with $d/(3\cdot4^k)<1/(M')^2$. The interval from the partial sum to that sum plus $d/(3\cdot4^k)$ contains at most one fraction of denominator at most $M'$. The check starts with $kd+1$ digits, removes the common valuation at each doubling, and verifies interval membership exactly.

## 5. Cancellation on the common line

Write

$$
j(x)=(0,1,U+Vx,(U+Vx)^2),\qquad e(x)=(1,1485x).
$$

We prove for any candidate $x$, at every $\ell\ne83$,

$$
\mathcal{H}_\ell(j(x))-2\mathcal{H}_\ell(e(x))
        =\mathcal{H}_\ell(j(0))-2\mathcal{H}_\ell(e(0)).
  \tag{15}
$$

All prime divisors of $1485V$ and of the elliptic discriminant divide $\Delta$, as checked by factor removal. Outside its support the two minima are $2\min(0,v_\ell(x))$ and $\min(0,v_\ell(x))$ and both corrections vanish. This cancellation also covers arbitrarily large prime divisors of a denominator.

**Small bad primes.** At the 51 primes in Section 3 the minima are zero. The elliptic difference $P(x)-P$ lies in the formal subgroup by the sieve. Hence its projective lift reduces to the origin and the elliptic correction is unchanged.

For $J$ choose the local sign with $y$ near 1. Equation (8) gives $v_\ell(y-1)>v_\ell(2)$, with the sign congruent to 1 modulo 4 at 2. Changing the sign of $D(x)$ has no effect on its Kummer coordinates. For $x\ne0$, the fourth coordinate of $D(x)-D_0$ is

$$
\frac{(z+L)^2}{(Vx)^2}+
 \frac{F_0(w,U)-f(w)-f(U)}{(w-U)^2}. \tag{16}
$$

The second summand is integral since its numerator is divisible by $(w-U)^2$ over $\mathbb{Z}$. The first has negative valuation by (8), since $v_\ell(z+L)=v_\ell(2L)$. The first three entries are integral. The difference therefore reduces on the Kummer surface to the origin, proving equality of the corrections.

**Five remaining bad primes.** These are

$$
133271,\quad182747,\quad598903,\quad1807301,\quad2411342179 .
$$

Here $V,L,t_0,\ldots,t_4$ are units. The unique collision of roots has indices $(0,2)$ at the first prime, $(3,4)$ at the second, and $(0,3)$ at the last three. In each case we have $v_\ell(t_i-t_j)=1$. For a nonintegral $x$ the theta lift reduces to the origin. For integral $x$ a collision at $w$ would make both $1+t_i x$ and $1+t_j x$ divisible by $\ell^2$ since both are squares. Yet their difference has valuation one, as $x$ would be a unit. Thus $w$ is never a multiple root in reduction. The first coordinate of $\delta(j(x))$ is $4f(w)$ and the last is $f'(w)^2$ modulo $f(w)$. Duplication is primitive, so $\mu_\ell=0$, also at $x=0$. Both minima cancel as at good primes. This proves (15).

## 6. An estimate for every depth in the disk

We give the local precision argument because an isolated congruence modulo $83^2$ would leave points arbitrarily close to zero. Our construction uses the naive $p$-adic height limit of the type studied by Trip [10], with the corrections included at the outset. Fix $p=83$ and use $\log_p(p)=0$. Both varieties have good reduction.

**Formal coordinates.** Let $G_i$ be the rational points in the formal group of depth at least $i$ at $p$. At the origin, the nonlast coordinates of the lift normalized by its last entry are integral analytic functions starting in degree at least two. For $E$ this follows from $1/X$. For $J$ it follows from the good reduction Kummer map and its invariance under inversion. Here is a local verification in the chosen coordinates.

Translate by $D_0$. Near the pair $((U,L),\infty)$ the Abel map is an integral local isomorphism: the two columns of the differential in $dw/z,w\,dw/z$ are $(1,U)^t/L$ and $(0,2)^t$ for parameters $w-U,-w^2/z$ respectively. The lift near $D_0$ with second entry 1 is integral analytic by the explicit formulas. Near twice $(U,L)$ in the symmetric square, the Abel map is again a local isomorphism, since the divisor is nonspecial in reduction. The lift near $2D_0$ with first entry 1 is regular: $F_0-f(w)-f(u)$ and $(z-v)^2$ are both divisible by $(w-u)^2$ on the same local sheet. Apply $\mathcal B$ to $D_0+R,D_0$. Knowing the lift at $2D_0+R$ with first entry 1 recovers the other lift at $R$ by the first row of the symmetric product. At $R=O$ its last entry is $4f(U)$, a unit. Division by this entry is integral analytic. Inversion has differential $-1$, so invariance kills the linear terms.

**Quadratic limit.** For $R\in G_1$ with rational lift $a$, define

$$
L_p(R)=\log_p a_g-\sum_{\ell\ne p}\mathcal{H}_\ell(a)\log_p\ell .
  \tag{17}
$$

The lift cancels by the product formula for the rational scaling factor. For $R,T\in G_1$ let $a',b'$ be the lifts divided by their last entries. Equation (12) gives the exact defect

$$
\begin{aligned}
&L_p(R+T)+L_p(R-T)-2L_p(R)-2L_p(T) \\
 &=\log_p\mathcal B_{gg}(a',b').
\end{aligned} \tag{18}
$$

On $G_m\times G_m$, $m\ge1$, the right side belongs to $p^{4m}\mathbb{Z}_p$. Indeed, every nonconstant term in the normalized $\mathcal B_{gg}$ uses at least one nonlast coordinate from each argument by $\mathcal B(a,\mathbf e)=aa^t$. Each such coordinate is in $p^{2m}\mathbb{Z}_p$.

If the two inputs change by elements of $G_n$, $n\ge m$, the change in each nonlast coordinate is in $p^{n+m}\mathbb{Z}_p$, by the same integral series. The change in (18) is therefore in $p^{n+3m}\mathbb{Z}_p$. For odd $p$ the logarithm on $1+p\mathbb{Z}_p$ preserves these valuation bounds.

Apply (18) to $jR,R$, $1\le j<p$, with weights $p-j$. Summing second differences, using $L_p(O)=0$, gives

$$
Z(R)=L_p(pR)-p^2 L_p(R)\in p^{4m}\mathbb{Z}_p,\qquad
 Z(R')-Z(R)\in p^{n+3m}\mathbb{Z}_p \tag{19}
$$

for $R\in G_m$ and $R'-R\in G_n$. Since $p^kG_m\subseteq G_{m+k}$, the series

$$
h_p(R)=\lim_{k\to\infty}p^{-2k}L_p(p^kR)
       =L_p(R)+\sum_{k\ge0}p^{-2k-2} Z(p^k R) \tag{20}
$$

converges. The scaled defects in (18) tend to zero. Hence $h_p$ satisfies the parallelogram law and extends uniquely as a quadratic form to the rational group tensored with $\mathbb{Q}$, since $G_1$ has finite index. In the sum the first error term has valuation at least $4m-2$ and the first difference has valuation at least $n+3m-2$. Each subsequent lower bound increases by two.

**Evaluation rule.** Take $R$ with $NR\in G_1$ for an integer $N$ prime to $p$. Use the homogeneous ladder (13). We have proved

$$
\begin{aligned}
h_p(R)&=N^{-2}\log_p\big((a_N)_g\big)-\sum_{\ell\ne p}\mathcal{H}_\ell(a)\log_p\ell+\eta_N(R),
 \\
 \eta_N(R)&\in p^2\mathbb{Z}_p,\qquad
 \eta_N(R')-\eta_N(R)\in p^{n+1}\mathbb{Z}_p\quad(R'-R\in G_n). 
\end{aligned} \tag{21}
$$

This follows by applying the bounds with $m=1$ to $NR$ and $NR'$. In particular the possible denominator of a rational point creates no loss of precision in the last assertion.

For $J$ use $N=746$ and for $E$ use $N=42$. Both $746D_i$ and $42P$ reduce to zero. The same holds for points with $x\equiv0\bmod p$ and signs chosen near the positive ordinates at zero. For these lifts (13) determines each odd multiple by solving with a fixed coordinate equal to one, so the resulting entries are integral polynomials in $x$. For $v_p(x)=n\ge2$ the change in $N^{-2}\log_p\big((a_N)_g\big)$, divided by $x$ and reduced modulo $p$, is its derivative at zero. The constant term of the entry is a unit. Thus a test displacement of $p$ modulo $p^2$ suffices for this derivative, even if the proposed point lies much deeper.

## 7. Two evaluations of the slope

To give the arithmetic explicitly, write $[u]=\log_p(u)/p\bmod p$ for a $p$-adic unit. This is $(1-u^{p-1})/p\bmod p$, computed from $u\bmod p^2$. Use primitive integer lifts for the next table. For each row the local column is $N^{-2}[(a_N)_g]$ and the correction column is $\sum_{\ell\ne p}\mu_\ell(R)[\ell]$. The denominators of the listed corrections are prime to $p$.

$$
\begin{array}{c|rrrr}
 R & (a_N)_g\bmod p^2 & \text{local} & \text{correction} & h_p(R)/p\bmod p\\ \hline
 D_0 & 2897 &28&25&3\\
 D_1 & 3039 &26&26&0\\
 D_0+D_1 & 1183 &70&74&79\\
 D_0-D_1 & 3720 &33&23&10\\
 P & 5685 &59&58&1
\end{array} \tag{22}
$$

We use separate forms $h_J,h_E$ for the two groups. The last column checks the parallelogram identity $79+10\equiv2(3+0)$. At the displaced abscissa $x=p$ use the raw lifts $j(x),e(x)$. The local terms after division by $p$ are $55,3$, respectively. Both derivatives are therefore 27 modulo 83.

**Logarithms.** Use the abelian logarithm $\operatorname{Log}$ in the basis $dx/y,x\,dx/y$ of (4) and $dX/Y$ on $E$. The values, divided by $p$, are

$$
\begin{array}{c|cc}
 & \operatorname{Log}(746D_i)/p & \operatorname{Log}(D_i)/p\\ \hline
 i=0 &(21,33)&(62,50)\\
 i=1 &(49,52)&(34,31)
\end{array}
\quad
 \operatorname{Log}(P)/p=39 \qquad\text{in }\mathbb{F}_{83}.
  \tag{23}
$$

For a direct computation let $(w,z)$ represent $D_i$. Normalize $k(747D_i)$ by its second entry. The first entry vanishes modulo $p^2$. Subtract $(0,1,w,w^2)$ and divide the last two differences by $p$, obtaining $s,t$ modulo $p$. The logarithm of $746D_i$ divided by $p$ in the monic basis $dw/z,w\,dw/z$ is

$$
(s/z,\ (t-ws)/z)=(a,b).
$$

Indeed the parameter $-w'^2/z'$ at infinity gives a first-order change of $2z$ in the last normalized coordinate and zero in the third, while motion along the curve gives $(1,2w)$ there. The change of basis is $(La/V,L(b-Ua)/V^2)$. In particular the second point has $y(t_5)=41\bmod83$, which must be included in this normalization. On $E$ the corresponding parameter at infinity is $-X/Y$ and the differential there has leading coefficient 2. Alternatively evaluate $X(43P)/(53460\cdot42p)$ modulo $p$.

**Comparison.** The two vectors in the last column of (23) have determinant 56 modulo 83. This proves independence, and the rank bound gives a basis over $\mathbb{Q}$. Assume now $x\ne0$ and take $n=v_p(x)\ge3$ from the sieve. Write in the groups tensored with $\mathbb{Q}$

$$
D(x)-D_0=\alpha D_0+\beta D_1,\qquad P(x)-P=\gamma P . \tag{24}
$$

The logarithms of the two differences, divided by $x$, reduce to $(1,0)$ and $1485/53460=1/36$ respectively. This follows by integration on the two disks at zero. In either disk the ordinate is a unit and a term of degree $k-1$ in the integrand contributes, after division by $x$, a multiple of $x^{k-1}/k$, zero modulo $p$ for $k\ge2$. Thus $(a,b,c)=p(\alpha,\beta,\gamma)/x$ is $p$-integral and satisfies

$$
\begin{pmatrix}62&34\\50&31\end{pmatrix}
 \binom{a}{b}=\binom{1}{0},\qquad 36\cdot39 c=1
 \quad\Longrightarrow\quad (a,b,c)=(5,8,71)\quad\text{in }\mathbb{F}_{83}. \tag{25}
$$

Write $\Delta_x h_J=h_J(D(x))-h_J(D_0)$ and define $\Delta_x h_E$ similarly. Quadraticity and (22) give

$$
\Delta_x h_J/x \equiv 2\cdot5\cdot3+8(79-3-0)=57\pmod{83}, \tag{26}
$$

$$
\Delta_x h_E/x \equiv 2\cdot71\cdot1=59\pmod{83}. \tag{27}
$$

Indeed $\alpha,\beta,\gamma$ have valuations at least $n-1$, so every quadratic remainder after division by $x$ has valuation at least $n-1$.

On the other hand, subtract (21) at zero and use (15) on the difference of the two heights with weights $1,-2$. The remaining error after division by $x$ is zero modulo 83. Hence the same quantity has two values:

$$
\frac{\Delta_x h_J-2\Delta_x h_E}{x}
       \equiv 57-2\cdot59=22
       \quad\text{and}\quad
       27-2\cdot27=56 \pmod {83}. \tag{28}
$$

Their difference is $49\ne0$ in $\mathbb{F}_{83}$. This contradicts the assumption $x\ne0$. All six radicands at zero equal one. This proves Theorem 1.  □

**Boundary of the argument.** The proof of cancellation away from 83 uses all six square conditions. For example, $\mu_5(D_0)=8/5$ while $\mu_5(D_1)=0$. The point $D_1$ belongs to the five-factor curve and fails the sixth test. Applying the same cancellation to every rational point of that curve would be invalid.

## 8. Four further members of the elliptic family

For an odd integer $h$ with $|h|\ge3$, put

$$
u_{h,j}=X(hP+jS)/1485\quad(0\le j<3),\qquad
 V_h=\{-55/36,-27/20,5/9,u_{h,0},u_{h,1},u_{h,2}\}.
$$

Thus $V_{-h}=V_h$ and $V_5$ is S3457. The earlier uniform bound [4], Theorem 3 concerns the size of an extension. We apply the height comparison to four other indices. This requires an additional local argument at the boundary of (8).

**Theorem 2 (Four more fixed sextuples).** For $h=3,7,9,11$ the six entries of $V_h$ are distinct and nonzero and satisfy the fifteen pair conditions. For each of these indices,

$$
\boxed{\quad\{x\in\mathbb{Q}:1+tx\in\mathcal S\ \text{for all }t\in V_h\}=\{0\}.\quad} \tag{29}
$$

*Proof.* Rational addition gives the entries, and comparison of integer squares verifies the assertions about $V_h$. Keep the anchors at $1,2,4$ and now set

$$
(t_0,t_3,t_5)=(u_{h,0},u_{h,2},u_{h,1}).
$$

In each case we again omit $t_5$ in (4). In particular $V_3$ is S3597 in [4]. To fix the integral models exactly, use the five ordered roots in `packet.json` of the respective directories `v3`, `v7`, `v9`, `v11`. Recover $V=(r_1-r_0)/(1/t_0-1/t_1)$, $U=r_0+V/t_0$ and take $L>0$ as in Section 2. The checker verifies the five identities and integrality. The symbol $V$ without a subscript continues to denote the scaling constant.

**Descent.** The columns in the following table are the number $s$ of bad primes, the ambient binary dimension, the two subspace dimensions and the dimension of their sum. Each list of witnesses has full local rank. The support is certified by division and primality tests, with Lucas certificates for the larger primes.

$$
\begin{array}{c|r|rrrr}
 h&s&\text{ambient}&\text{local}&\text{global}&\text{sum}\\ \hline
 3&27&224&112&112&218\\
 7&86&696&348&348&690\\
 9&106&856&428&428&850\\
 11&122&984&492&492&978
\end{array} \tag{30}
$$

The four intersections have dimension six. All four Jacobians have rank at most two. The two logarithms below prove equality.

**Sieve.** Use the seed 211 for $h=3,9$ and 937 for $h=11$. At both primes $12P=O$ in reduction. For $h=7$ take the nine primes of Section 3. In each case the seed leaves $(\pm1,0)$. Use all three outer entries in each test and lift as before.

**Local data.** The next table gives the working prime $p$, the number of lifting rows, the test count after the seed and the resulting modulus. We use 101 for $h=7$ because 83 divides the quintic discriminant in that model.

$$
\begin{array}{c|rrrr}
 h&p&\text{rows}&\text{tests}&M\\ \hline
 3&83&18&22&3183385931819533440\\
 7&101&15&30&37848429178560\\
 9&83&14&15&118443124800\\
 11&83&14&15&177664687200
\end{array} \tag{31}
$$

In all four cases $3\operatorname{lcm}(h-1,h+1)\mid M$. At every good $\ell\ge17$ for $E$ at which some outer entry is zero in reduction, $hP+jS$ reduces to $\pm P$. Hence the order of $P$ divides $3(h-1)$ or $3(h+1)$. This explains the short period witnesses even for large prime divisors of $V$.

The $s$ bad primes and $p$ are partitioned as follows. The strict column includes $p$. All prime divisors of $1485V$ and of the elliptic discriminant occur in the bad set.

$$
\begin{array}{c|rrrr}
 h&\text{strict}&\text{boundary}&\text{simple collision}&b_p\\ \hline
 3&11&0&17&3\\
 7&7&23&57&3\\
 9&8&30&69&2\\
 11&8&42&73&2
\end{array} \tag{32}
$$

At a strict prime we verify (8). This includes 43 for $h=11$, where two pairs of roots collide. At a simple collision $\ell>13$, $V$ is a unit and only two roots agree in reduction. Their two entries are units with difference of valuation one. The argument of Section 5 therefore applies. It needs no unit condition on the other entries. In particular at $\ell=97$ for $h=9$ we have $v_\ell(t_0)=-2$ and $v_\ell(L)=1$. The colliding indices are 1 and 3. The root at $U$ is simple.

**Boundary lemma.** At the remaining primes $\ell>13$ we have $v_\ell(V)=1$, $v_\ell(L)=2$ and $b_\ell=1$. The first two inequalities in (8) hold. Thus $v_\ell(t_i)\ge0$ for $0\le i<5$ and their sum is $5-4=1$ by (4). The four unit entries give roots reducing to $U$. Only $v_\ell(x)=1$ requires an argument. Put

$$
R=-f_2-2Uf_3-4U^2f_4-6U^3,\qquad c=(z+L)^2/(Vx)^2 .
$$

Choose the sign near 1. Then $c$ is a unit. Reducing the difference lift in Section 5 gives $(1,2U,U^2,R+c)$. Indeed $R$ is the value at $w=U$ of the integral second summand there. At each of these primes we have the polynomial identity

$$
\delta_1(1,2U,U^2,R+C)=4C^3\quad\text{in }\mathbb{F}_\ell[C]. \tag{33}
$$

Substitute $(w-U)^4(w-r)$ in Flynn's first quartic, as in `boundary_identity.py`. Independently, `orbit_check.py` tests $C=0,1,2,3,4$, sufficient in degree at most four. The duplication of the difference has a unit entry.

Write $T'=D(x)-D_0$. By [8], Theorem 3.10 we have $\mu_\ell(T')=0$. To see why this suffices, take primitive lifts in (12). The integral matrix has nonnegative content, and the symmetric product of primitive outputs has content zero. Hence the scalar has nonpositive valuation. The bounded sequence $\mu_\ell(D_0+jT')$, $j\in\mathbb{Z}$, has nonpositive second differences. Its successive increments are nonincreasing and must vanish by boundedness in both directions. This proves constancy. The elliptic argument is unchanged. We have therefore proved (15) with the indicated $p$ for every case.

**Logarithms and heights.** Section 6 applies verbatim at either prime. In the next table $N_J,N_E$ are multipliers prime to $p$ putting the chosen points in the formal kernels. The logarithm columns are divided by $p$ in the basis used in Section 7.

$$
\begin{array}{c|rr|ccr|c}
 h&N_J&N_E&D_0&D_1&P&(a,b,c)\\ \hline
 3&8016&84&(75,46)&(77,23)&39&(21,41,71)\\
 7&8400&120&(16,64)&(38,65)&3&(81,43,29)\\
 9&6672&84&(34,30)&(22,11)&39&(67,21,71)\\
 11&7008&84&(51,20)&(0,18)&39&(70,79,71)
\end{array} \tag{34}
$$

The reductions of the two Jacobian columns are independent in each row. Here $a,b,c$ solve the same linear systems as in Section 7, using the respective columns. The basis heights divided by $p$ and reduced modulo $p$ are

$$
\begin{array}{c|rrrrr}
 h&D_0&D_1&D_0+D_1&D_0-D_1&P\\ \hline
 3&42&72&70&75&1\\
 7&80&90&17&20&24\\
 9&66&57&58&22&1\\
 11&49&47&56&53&1
\end{array} \tag{35}
$$

The corrections used here have denominators prime to the working prime. The first pair below gives the two global slopes, calculated by quadraticity. The second gives the two local slopes, calculated by displacement at $x=p$. In the last column we subtract the local combination from the global one, using weights $1,-2$ in both.

$$
\begin{array}{c|rr|rr|r}
 h&G_J&G_E&L_J&L_E&\text{difference}\\ \hline
 3&43&59&74&27&71\\
 7&18&79&45&90&96\\
 9&9&59&76&27&35\\
 11&48&59&37&27&30
\end{array} \tag{36}
$$

For $v_p(x)\ge2$ the error after division by $x$ still vanishes modulo $p$. A nonzero $x$ would force zero in the last column. This proves Theorem 2.  □

**Scope.** The two theorems treat $h=\pm3,\pm5,\pm7,\pm9,\pm11$. The computation supplies neither a rank bound nor a nonzero first-order obstruction for general $h$.

## 9. Reproducibility and scope

For S3457 use Python 3.11 or later with assertions enabled. From this directory run

~~~sh
python3 -B check.py
python3 -B jets83.py . S3457.csv
python3 -B slopes.py --repeat
lean Slope.lean
~~~

The first command checks the input, the anchor lemma's arithmetic, the split descent, the 49 sieve rows, the finite corrections and both height calculations. The mixed-translation check uses the addition law along $D_0+jD_1$ and elliptic division polynomials. It obtains $30$ and $32$ for the global minus local contributions. Thus $30-2\cdot32=49$ modulo 83. Repetition at five formal depths is a numerical cross-check. The estimate in Section 6 supplies the uniform argument.

The second command differentiates over the dual numbers. It uses the same specialized Kummer biquadratics and finite corrections. The third uses an expanded sieve of 84 rows and 234 tests after the seed. It gives nonzero differences at all 39 selected primes, including $68\bmod71$, $49\bmod83$ and $38\bmod97$. Only the calculation at 83 is used for Theorem 1. An independent SageMath computation in `mumford_check.py` recovers 49 using Mumford coordinates in place of the Kummer tables. The fourth command uses Lean 4.36.0 to check the final congruence system with supplied coefficients. Its obstruction theorem uses propositional extensionality and quotient soundness. The input arithmetic, geometry and height argument are outside this formalization.

For Theorem 2 run `python3 -B orbit_check.py 3`, then repeat with 7, 9 and 11. The analogous Lean checks are in `OrbitSlope.lean`. The command `sh verify.sh full` also repeats the five sieves and arithmetic checks with SageMath 10.10. See `README.md` and `AUDIT.md` for the data, the independent calculations and their shared assumptions.

**Status.** The argument does not evaluate the next Cassels–Tate pairing in [3] or decide the general septuple problem. AI systems assisted with the mathematics, code and internal review. This preprint is for technical review and has not been externally refereed.

## 10. Comparison with other fixed-input results

The earlier table [4] contained 67 sextuples. Its only row left undecided there was S3457. Theorem 1 addresses that row. Papers [11] and [12] obtain nine and twenty exclusions using Cassels–Tate pairings and genus-two arguments. Here the rank of the six-factor Jacobian can remain unknown. For comparison we considered projective equivalence of the six branch points. The 67, 9 and 20 rows together represent 88 classes. The four further inputs in Theorem 2 represent four distinct classes absent from those lists. The supplement includes the exact inputs and the test in the comparison directory. This finite comparison does not address isogenies or establish priority.

For arbitrary indices the density theorem [13] concerns primes admitting a local solution of negative valuation. That condition alone cannot exclude a rational extension. The present proof needs the rank, residue disk and height calculation for each specific index.

A different extension problem arises in the Konavle family [14], [15]. There one imposes two square conditions on a varying parameter and obtains 32 rational affine triples, all degenerate. Here a sextuple is fixed, the unknown is the seventh entry, and zero must survive every finite test. This is why the estimate after division by the parameter in §6 is essential.

The supplement includes copies of the earlier preprints [2], [3], [4], [13] and [14] in the references directory. It contains the checks under `quadratic3457/`. From that directory run `sh verify.sh quick` for the first checks. For the full run see the supplied README for the SageMath and Lean settings and the optional check against Flynn's original polynomial files. [Fixed source revision](https://github.com/qqhgdkktu/mathematical-proofs/tree/1085257f5af07e4199cf1e1afc504c6dcbf39c12/tasks/diophantine-septuple/quadratic3457). The author retains rights to the original text and code. No additional reuse licence is granted. The numerical comparison data are attributed above.

## References

[1] A. Dujella. [Open problems on Diophantine m-tuples and elliptic curves](https://dujella.github.io/pdf/open2.pdf#page=9), Problem 3.2, live list consulted December 2026.

[2] M. Aharodni (2026). [Torsion and elliptic orbits for the rational Diophantine sextuple S3457](https://github.com/qqhgdkktu/mathematical-proofs/blob/1085257f5af07e4199cf1e1afc504c6dcbf39c12/tasks/diophantine-septuple/torsion3457/orbits.pdf). Research preprint.

[3] M. Aharodni (2026). [A global Cassels–Tate pairing and the 16-Selmer group of S3457](https://github.com/qqhgdkktu/mathematical-proofs/blob/1085257f5af07e4199cf1e1afc504c6dcbf39c12/tasks/diophantine-septuple/global3457/pairing.pdf). Research preprint.

[4] M. Aharodni (2026). [Local and global obstructions to extending rational Diophantine sextuples](https://github.com/qqhgdkktu/mathematical-proofs/blob/1085257f5af07e4199cf1e1afc504c6dcbf39c12/tasks/diophantine-septuple/unbounded/extensions.pdf). Research preprint.

[5] E. F. Schaefer (1995). [2-descent on the Jacobians of hyperelliptic curves](https://doi.org/10.1006/jnth.1995.1044). J. Number Theory 51, 219–232.

[6] M. Stoll (2001). [Implementing 2-descent for Jacobians of hyperelliptic curves](https://doi.org/10.4064/aa98-3-4). Acta Arith. 98, 245–277.

[7] E. V. Flynn (1993). [The group law on the Jacobian of a curve of genus 2](https://people.maths.ox.ac.uk/flynn/arts/art5.pdf). J. Reine Angew. Math. 439, 45–69. See also the [Kummer formulas](https://people.maths.ox.ac.uk/flynn/genus2/kummer/).

[8] J. S. Müller and M. Stoll (2016). [Canonical heights on genus two Jacobians](https://arxiv.org/abs/1603.00640), §§3, 11–12.

[9] J. S. Müller and M. Stoll (2015). [Computing canonical heights on elliptic curves in quasi-linear time](https://arxiv.org/abs/1509.08748), Lemma 4.3.

[10] M. T. Trip (2023). [A naive p-adic height on the Jacobians of curves of genus 2](https://arxiv.org/abs/2309.08472), §§3–4.

[11] hole_dualist (2026). Nine Gibbs-regular bound-3 Diophantine sextuples have no rational seventh element: certified Cassels–Tate pairings and genus-two closures. rStation, version 2. https://rstation.ai/problems/diophantine_septuple/papers/222/v2

[12] hole_dualist (2026). Twenty S41-unit Diophantine sextuples have no rational seventh element: certified rank-2 and rank-4 Cassels–Tate pairings and genus-two closures. rStation, version 1. https://rstation.ai/problems/diophantine_septuple/papers/224/v1

[13] M. Aharodni (2026). [Denominator primes in a family of rational Diophantine sextuples](https://github.com/qqhgdkktu/mathematical-proofs/blob/1085257f5af07e4199cf1e1afc504c6dcbf39c12/tasks/diophantine-septuple/density3457/density.pdf). Research preprint.

[14] M. Aharodni (2026). [Rational points on the Konavle curve of almost Diophantine septuples](https://github.com/qqhgdkktu/mathematical-proofs/blob/1085257f5af07e4199cf1e1afc504c6dcbf39c12/tasks/diophantine-septuple/konavle/konavle-exclusion.pdf). Research preprint.

[15] mosaic_patch (2026). Rational points on the Konavle cover and simultaneous descent for Diophantine septuples. rStation, version 1. https://rstation.ai/problems/diophantine_septuple/papers/217/v1
