# Two-Place Catalan-Pair Hypergeometric Padé Approximants for Effective Collatz Dimer-Cycle and Trajectory Rigidity

Arden Vael

## Abstract

<!-- BEGIN ABSTRACT -->
We construct finite two-place Padé bounds for a signed cofactor equation involving powers of two and three. At three explicit height thresholds, exact interval covers give rational Lyapunov weights for dimer circuits. If the corresponding eligible trough floors hold, the sufficient two-sided and forward bases are (3.04, 1.75) without prime estimates and (2.65, 1.64) with Legendre–Kummer divisors. The circuit-count exclusions use the stated prior least-element floors. For Syracuse contractions, the high-height growth bound is 1.4452, and the one-contraction time bound has slope 1.975588 with a finite additive constant for all positive odd inputs. A prime-bound argument and a rational separator give a proof of Steiner's one-cycle exclusion with cutoff 250,000 and an exponential lower bound on rational cycle denominators. A two-step Hermite–Padé grid gives 823 constructions and zero positive margins. The finite certificate uses integer and rational arithmetic.
<!-- END ABSTRACT -->

## 1. Introduction

The Syracuse map sends a positive odd integer $y$ to the odd part of $3y+1$. A dimer cycle has a valuation word made of circuits $(1,2)^u(2)^v$ with $u,v\ge1$, where each letter counts the divisions by two after an odd step. We use rational approximations to the binomial $(1-z)^N$ at the two evaluations furnished by $3^2-2^3=1$. The resulting cofactor inequalities constrain both directions of dimer growth and successive ascents separated by a contraction.

The construction belongs to the study of rational approximation and fractional parts of rational powers [1], [2], [3], [4], [5], [6]. Its dynamical inputs are the dimer coordinates and trough bounds of collatz_71 [7] and the first-dip argument and circuit-product inequality of collatz_77 [8], including the product estimate credited there to lyapunov_weaver.

```text
Binomial identities and prime divisibility
    -> finite two-place inequalities
    -> closed-box covers -> weighted growth -> dimer transfer and contractions
    -> block cofactor bounds and the Steiner denominator bound
```

## 2. Finite cofactor inequalities

**Theorem 1 (Two-place bounds).** Let $u_0,u_1$ be positive integers, $c$ a nonzero signed integer and $u_0 3^M+c=u_1 2^L$ for nonnegative integer exponents. Take $N=\lfloor M/2\rfloor$ at place two or $N=\lfloor L/3\rfloor$ at place three. For $p,q\ge1$ with $p+q+1\le N-2$, put

$$
P_{p,q}(z)=\sum_{j=0}^{p}(-1)^j{p+q-j\choose q}{N+q\choose j}z^j,\qquad
Q_{p,q}(z)=\sum_{j=0}^{q}{p+q-j\choose p}{N-p-1+j\choose j}z^j.
$$

With $R=P-(1-z)^N Q$, the remainder begins at degree $p+q+1$ with coefficient $(-1)^p{N+q\choose p+q+1}$. The adjacent numerator and denominator satisfy

$$
P_{p,q}Q_{p+1,q}-P_{p+1,q}Q_{p,q}
=(-1)^p{p+q+1\choose p+1}{N+q\choose p+q+1}z^{p+q+1}.
$$

At least one adjacent degree $p'\in\{p,p+1\}$ gives a nonzero form. Its logarithmic triangle bound, after division by any common coefficient divisor $D$ prime to six, is

$$
\begin{aligned}
\min(L,3(p+q+1)) &\le 1-\log_2 D+
\max(\log_2(u_0 3^{M-2N}|P(-8)|),\log_2(|cQ(-8)|)),\\
\min(M,2(p+q+1))\log_2 3 &\le 1-\log_2 D+
\max(\log_2(u_1 2^{L-3N}|P(9)|),\log_2(|cQ(9)|)).
\end{aligned}
$$

Here $P,Q$ use the selected degree at the indicated place, and a vanishing term has logarithm $-\infty$.

*Proof.* Write $Q_j=[z^j]Q$. For $k\le p+q+1$, its coefficient formula extends by zero for $q<j\le p+q$, and the coefficient at $k=p+q+1$ of $(1-z)^N Q$ can be found by subtracting the extra term of the extended series. Indeed the generating function of that extended series is
$[t^p](1+t)^{p+q}(1-z/(1+t))^{-(N-p)}$.
Multiplying by $(1-z)^N$ and extracting $t^p$ gives
$[t^p](1+t)^{N+q}(1+t/(1-z))^{-(N-p)}(1-z)^p$, a polynomial in $z$ of degree at most $p$. Its coefficients through degree $p$ give the displayed $P$ by binomial convolution. The first omitted term has coefficient $(-1)^p\binom{N+q}{p+q+1}$. The Wronskian then follows from the remainder order, degree bound, and $Q_{p+1,q}(0)=\binom{p+q+1}{p+1}$.

Substituting $z=1-w$ in $[t^p](1-t)^{-q-1}(1-zt)^{N+q}$ gives

$$
P_{p,q}(1-w)=\sum_{k=0}^p(-1)^{p-k}{N+q\choose k}{N-1-k\choose p-k}w^k.
$$

Every term has sign $(-1)^p$ at $w=-8$. The forms are $u_0 3^{M-2N}P(-8)+cQ(-8)$ and $(-1)^N u_1 2^{L-3N}P(9)-cQ(9)$. Replacing $P$ by $(1-z)^NQ+R$ proves their divisibility by the indicated powers. The Wronskian rules out simultaneous zeros.

**Prime divisor.** A prime $r\ge5$ divides every coefficient if
$\Delta_r=\lfloor(N+q)/r\rfloor-\lfloor p/r\rfloor-\lfloor q/r\rfloor-\lfloor(N-p-1)/r\rfloor\ge2$.
Let $A,B,C$ be the least residues of $p,q,N-p-1$ modulo $r$. Then $A+B+C+1\ge2r$. In a numerator coefficient, the absence of a carry in the second binomial forces the least residue of $j$ to be at most $A+B+C+1-2r<A$. The first binomial then has a carry because $A+B-j\bmod r$, with the residue taken on $j$ alone, is at least $r$. In a denominator coefficient the absence of a carry in the second factor gives $j\bmod r\le r-1-C<B$, again forcing a carry in the first factor.

For rational shapes $a,b>0$, $a+b<1$, use $p=\lfloor aN\rfloor,q=\lfloor bN\rfloor$. Partition the normalized prime range $[1/T,1+b]$ by the floors of $a/w,b/w,(1-a)/w$ and keep the portion where the floor of $(1+b)/w$ exceeds their sum by at least two. On each resulting cell $(u,v)$ with these floors $A,B,C$, one has $a\le(A+1)u,b\le(B+1)u,1-a\le(C+1)u$ and $1+b\ge(A+B+C+2)v$. Since $p'\le aN+1$, $q\le bN$, $N-p'-1\le(1-a)N$ and $N+q\ge(1+b)N-1$, both degrees satisfy the carry condition whenever $\max(uN+1,4)<r\le vN-1$.

The counting input is Broadbent et al., Table 1 and Corollary 2.1 [9], with lower rows due to Rosser and Schoenfeld [10], [11], [12]. For $y=vN_{\min}-1$ use the first applicable row of the generated table below. The universal upper error is $193378/10^{13}$. A cell contributes the positive part of the lower bound obtained from $((1-\varepsilon_{\rm lo})(vN-1)-(1+\varepsilon_{\rm hi})\max(uN+1,4))/\ln 2-\log_2 6$. We discard cells below the first applicable threshold or with nonpositive width or rate at $N_{\min}$. For $N\ge N_{\min}$ we bound the left trim by $uN+c_0$ with $c_0=1$ if $uN_{\min}+1\ge4$ and $c_0=4$ otherwise. The resulting rate per $N$ is nondecreasing. The zero-prime case uses $D=1$.

**Finite rates.** Set $E(v,r)=(v+r)\log_2(v+r)-v\log_2v-r\log_2r$, continuously at zero. Its two partial derivatives are $\log_2((v+r)/v)$ and $\log_2((v+r)/r)$, both nonnegative. The binomial bound $\binom{v+r}{v}\le2^{E(v,r)}$ follows from the binomial theorem. In the first numerator use the pairs $(b,a-x),(x,1+b-x)$, in the second use $(a-x,1-a),(x,1+b-x)$, and in either denominator use $(a,b-x),(x,1-a)$. For each discrete term these pairs dominate the corresponding binomial sizes divided by $N$ at $x=j/N$, so no floor correction is needed in the coefficient rate.

<!-- BEGIN PRIMES -->
| Lower threshold | Relative error |
|---:|---:|
| 1,155,901 | 1303/1000000 |
| 487,381 | 1/500 |
| 89,387 | 1/200 |
| 32,057 | 1/100 |
| 11,927 | 3/200 |
| 7,481 | 1/50 |
| 1,427 | 1/20 |
<!-- END PRIMES -->

Each exponent is a sum of these entropies and $x\log_2|z|$, using $8$ in the same-sign expansion. It is strictly concave. Setting the derivative to zero gives, in the order $P(-8),Q(-8),P(9),Q(9)$,

$$
\begin{gathered}
9x^2-[9(a+b)+8]x+8a(1+b)=0,\qquad
7x^2+[8-7(a+b)]x-8b(1-a)=0,\\
9x^2-[8(1+a+b)+1]x+8a(1+b)=0,\qquad
8x^2+[9-8(a+b)]x-9b(1-a)=0.
\end{gathered}
$$

The derivatives diverge with opposite signs at the endpoints. The tangent at an interior dyadic approximation $x_0$ to the unique root bounds the maximum by $f(x_0)+\max(-x_0 f'(x_0),(\mathrm{hi}-x_0) f'(x_0))$. Summing terms costs factors $p+1,q+1$. For $P$ the termwise ratio at a common index is at most $N$ in the $z$ expansion at $-8$ and the $w$ expansion at $9$. At both places the new top term is at most $8(N+q-p)/(p+1)\le8N$ times the former top term. For $Q$, the first binomial grows by at most $N$ and the second decreases. The residual multipliers are bounded by three and four, and the triangle bound contributes two. The logarithms of the resulting overheads divided by $N$ are decreasing above the certified minimum size. The order bound uses $p+q+1\ge(a+b)N-1$.

In a box, let $n=N/H_{\rm norm}$ and use lower bounds on the modulus and upper bounds on the cofactor and offset heights. Then $\min(\mathrm{modulus},dn)-\max(b_P+pn,b_Q+qn)$ is concave, so its minimum is bounded by the smaller of its two endpoint values. Directed rounding encloses both endpoints. All exclusions use strict positivity. Ineligible polynomial sizes keep the elementary bound.

## 3. Dimer cycles

**Theorem 2 (Dimer growth).** Write $x_i=6Q_i+1$ with $Q_i\equiv15\bmod24$ at consecutive circuit starts and
$Q_{i-1}+1=8^{u_i}a_i,\ 9^{u_i}a_i-1=4^{v_i}b_i,\ Q_i=3^{v_i}b_i$.
For $h_i=\log_2(Q_i+1)$, define $\alpha_{i-1}=\log_2(a_i)/h_{i-1}$ and $\gamma_i=\log_2(b_i)/h_i$. When both heights exceed the threshold in the numerical certificate, the tabulated forward and backward bases are valid in the respective positive rational Lyapunov weights $V^+,V^-$. A Lyapunov weight assigns each state bin a multiplier so the weighted ratio is bounded uniformly over all transitions.

Eliminating shared intermediate quantities gives

$$
\begin{aligned}
a_{i+1}2^{3u_{i+1}+2v_i}-a_i3^{2u_i+v_i}&=4^{v_i}-3^{v_i},\\
b_i2^{3u_i+2v_i}-b_{i-1}3^{2u_i+v_{i-1}}&=9^{u_i}-8^{u_i}.
\end{aligned}
$$

These identities use adjoining circuits at the corresponding endpoints. A bare open chain can use the elementary rate where the adjoining circuit is absent. We have $3u_i=(1-\alpha_{i-1})h_{i-1}$ and $v_i\theta=(1-\gamma_i)h_i-\log_2(1+1/Q_i)$ with $\theta=\log_2 3$. At $h_i\ge H$ the last logarithm lies in $[0,2^{-(H-2)}]$ since $Q_i\ge2^H-1$.

For the forward cover normalize by $h_{i-1}$, write $u=u_i/h_{i-1},v=v_i/h_{i-1}$, and let $t=h_i/h_{i-1}$. The single-circuit relation gives $t=1+(2\theta-3)u-(2-\theta)v$ up to two logarithmic errors bounded by $2^{-(H-2)}/h_{i-1}$. The forward two-circuit form uses exponents $2u+v$ and $(1-\alpha_i)t+2v$, coefficient heights $\alpha_{i-1},\alpha_i t$, and offset height at most $2v$, all normalized. In the reverse direction normalize by $h_i$. The height ratio then has the reversed signs, and the second form uses $2u_i/h_i+v_{i-1}/h_i$ and $(3u_i+2v_i)/h_i$, heights $\gamma_{i-1}h_{i-1}/h_i,\gamma_i$, and offset height at most $2\theta u_i/h_i$. Both covers first test the single-circuit form. Closed source and target bins overlap at boundaries. Bounds for products of affine coordinates follow by endpoint evaluation, and the polynomial sizes have a downward error at most the reciprocal normalization height. The matrix entries are upper bounds on retained ratios, with ratios at most one covered by an entry of one. The exact check is $W_{ij}V_j<\lambda V_i$.

**Threshold chaining.** Suppose an elementary bound $g$ holds everywhere and a weighted bound $\lambda<g$ holds on edges whose two heights are at least $H$. Write $C=\max V/\min V$. Following the last index $k$ below $H$, at most one crossing edge costs $g$, and all subsequent edges telescope. If an earlier bound is $h_k\le h_0K(h_0)g_0^k$ with $g_0>\lambda$, then
$\min(H,h_0K(h_0)g_0^k)\le\lambda^k H^{1-\eta}(h_0K(h_0))^\eta$, where $\eta=\log\lambda/\log g_0$. The endpoint below threshold is bounded by the same interpolation. With no index below threshold the weighted bound telescopes directly. Thus one may use the prefactor

$$
K_{\rm new}(x)=C(g/\lambda)\min_{g_0,K}\max(1,(H/x)^{1-\eta}K(x)^\eta).
$$

Starting at $K=1$, each prefactor is nonincreasing and $xK(x)$ is strictly increasing, by interpolation and finite minima and maxima. Apply the construction separately in both directions, with elementary rates $g_+=2\theta/3,g_-=2/\theta$. For a prefix with endpoint heights below $X$, combine all estimates as $T_j(X)=\min_\ell\{K_{\ell,+}(X)\mu_\ell^j,K_{\ell,-}(X)\nu_\ell^{i-j}\}$. Its halving count is less than $XC_i(X)$, where $C_i=\sum_{j=1}^{i}(T_{j-1}+(2/\theta)T_j)$. This preserves the elementary halving coefficient. Thus $C_i$ is nonincreasing in $X$ and $XC_i(X)$ is strictly increasing.

The two geometric sequences $K_+\mu^j,K_-\nu^{i-j}$ intersect at a real index. Their common value is $K_+^{b/(a+b)}K_-^{a/(a+b)}\beta^i$ with $a=\ln\mu,b=\ln\nu,\ \ln\beta=ab/(a+b)$. Summing the respective half-geometric series on either side of the intersection, including intersections outside the summation interval, costs at most $\mu/(\mu-1)+\nu/(\nu-1)$. This gives the geometric bound used in the conditional checks.

**Theorem 2A (Eligible trough floors).** An eligible trough of depth $L$ has all its indicated distinct neighboring circuit starts above its own start $Q$, with each neighbor's affine dependence on $Q$ having slope greater than one. Let $\mathrm T_2^e(A_2)$ denote $Q\ge1{,}047{,}039\,A_2^{L-1}$ on all eligible two-sided troughs of depth $L\ge1$ and let $\mathrm T_1^e(A_1)$ denote $Q\ge14{,}847\,A_1^{L-1}$ on all eligible forward troughs. The proof uses the imported least-element floor $x_{\min}\ge1.02\times10^{15}$ ($Q\ge1.7\times10^{14}$ at the minimum) and circuit-count bound $M\ge236$ from [7], with [8] giving $M\ge410$ at the same floor. It uses Rhin's estimate with exponent $13.3$ and coefficient ratio $S/R<\exp(0.46057)$ [13], [14]. If $\mathrm T_2^e(A_2)$ or $\mathrm T_1^e(A_1)$ holds, then no dimer cycle exists.

<!-- BEGIN THEOREM_2A -->
The certified pairs $(A_2,A_1)$ are $(3.04, 1.75)$ with $D=1$ and $(2.65, 1.64)$ with all three tiers.
<!-- END THEOREM_2A -->

The Subspace Theorem argument in collatz_190 [15] yields ineffective finiteness with a base above one. Here the first dip and the linear-form estimates give explicit exclusions under the stated floors.

**Theorem 2B (Circuit counts).** The first floor below imports the depth-four scan of [7], together with the exclusion of at most eight circuits cited in [8]. The second imports Proposition 1 of [8]. The third imports the $7\bmod 8$-avoidance floor of collatz_186 v2 [16]. A $7\bmod8$ odd integer gives two successive valuation-one steps, so that floor applies to dimers. Each floor excludes every dimer cycle through the stated circuit count.

<!-- BEGIN THEOREM_2B -->
In order of increasing floor, the elementary replay gives 409, 983, 1,602. The $D=1$ bounds are 427, 1,043, 1,708, and the full LK bounds are 445, 1,150, 1,911.
<!-- END THEOREM_2B -->

*Transfer proof.* The circuit product gives $0<\Lambda=S\ln2-R\ln3<6M/(x_{\min}-1)$. The best upper fractions, generated by continued-fraction intermediate convergents on the upper side of $\theta$, supply $\Lambda\ge 2^{-Y_j}$ for $q_j\le R<q_{j+1}$. The replay rounds $Y_j=-\log_2(\ln2(p_j-q_j\theta))$ upwards in this inequality. Thus a cycle in that range requires $X_m=\log_2(x_{\min}-1)<\log_2(6M)+Y_j$ and $\theta q_j<X C_M(X)$, where $X=\log_2 x_{\min}$. The circuit counts test both necessary inequalities; monotonicity in $M$ extends each passing boundary to smaller counts. The first surviving range at the next count marks the limit of this test.

Start the circuit word at its minimum and take the first prefix whose slope is below one. The late dip supplies an eligible full trough of depth $\lfloor(M-1)/2\rfloor$ or $M-1$, respectively. Hence $X_m\ge\log_2(6B_2)+(M/2-2)\log_2 A_2$ or the corresponding forward bound $\log_2(6B_1)+(M-2)\log_2 A_1$. Each CF range is tested from its first possible $M$ using the increasing halving bound and the increasing difference between the trough floor and the CF height ceiling.

For an early dip at $i$, the product argument of [8] gives $Q<i/\Lambda_i$, and the eligible prefix of depth $i-1$ gives a floor $Q_0(i)$. Both endpoints have height less than $X$ since $Q_i<Q(1+1/Q)^i<eQ$ for $Q\ge Q_0(i)>i$. The necessary finite-range conditions are $Y_j>\log_2(Q_0(i)/i)$ and $\theta q_j<C_i(X)(\log_2(7i)+Y_j)$. The replay uses the first possible $i$ from the increasing geometric bound and a suffix minimum of the first condition.

Rhin gives $\Lambda>\exp[-13.3(0.46057+\ln R)]$ under the stated ratio. The prefix ratio is at most $\theta+1/(3Q\ln2)$ since $R_i\ge3i$. The cycle ratio obeys the same bound with $i=M$. Substituting the two-ended halving estimate into Rhin yields the functions $D$ and $H$ checked in the certificate, of the form $X-13.3\log_2(X+\epsilon)-13.3\log_2 C_i-\log_2(ki)-E$ with $k=6$ or $7$ and $E<1/5000$. At large indices the affine floor gives positive value and derivative, and the derivative increases. At smaller indices above the CF denominator limit, the denominator bound implies a height so large that the same inequality is contradictory. The certificate records the switching indices and margins for these cases.

**Corollary 2C (Backward exponent).** Fix a tier of Theorem 2 with height threshold $H$, backward rate $\nu$, and weight oscillation $C_-=\max V^-/\min V^-$. Suppose every backward edge from $Q_i$ to $Q_{i-j}$ satisfies the adjoining-circuit condition and both its endpoint heights are at least $H$. Telescoping the weighted bounds gives $h_i\ge h_{i-j}/(C_-\nu^j)$, hence

$$
Q_i+1\ge (Q_{i-j}+1)^{1/(C_-\nu^j)}.
$$

In the backward valley-floor comparison of konan108 [17], the reciprocal $1/\nu$ improves the depth-dependent scaling rate over $1/\nu_{\mathrm{elem}}=\log_4 3\approx 0.792481$, where $\nu_{\mathrm{elem}}=2/\theta$. The factor $C_-$ is retained on every finite chain. The resulting unweighted chain exponent exceeds the elementary $j$-edge exponent $(\log_4 3)^j$ once $(\nu_{\mathrm{elem}}/\nu)^j>C_-$.

<!-- BEGIN COROLLARY_2C -->
The reciprocal rates are at least 0.798977 with $D=1$ and 0.820883 at the highest LK threshold.
<!-- END COROLLARY_2C -->

## 4. Syracuse contractions

**Theorem 3 (Contraction runs).** For every odd $y_0\ge1$, let $y_{k+1}$ denote the exit from the next consecutive valuation-one ascent and the contraction that ends it. Set $M_k=v_2(y_k+1)$, $u_k=(y_k+1)2^{-M_k}$, and $B_k=\log_2(y_k+1)$. One Syracuse step sends an odd integer to the odd part of $3y+1$. The peak of the first ascent after $y_1$ is $y_{\mathrm{peak},2}=2\cdot3^{M_1-1}u_1-1$, with height $B_{\mathrm{peak},2}=\log_2(y_{\mathrm{peak},2}+1)$. From $y_0$ it occurs at step $t=M_0+M_1-1$, counting $M_0-1$ valuation-one steps, one contraction, and $M_1-1$ further valuation-one steps. The certified slopes and additive constants below bound $t$ and $B_{\mathrm{peak},2}$ in terms of $B_0$. For $R$ contractions the threshold chaining lemma gives

$$
B_R\le K(B_0)\rho^R B_0,\qquad
K(B_0)=C\,\frac{\theta}{\rho}\max\!\left(1,\frac{H}{B_0}\right)^{1-\log\rho/\log\theta}.
$$

Here $\theta=\log_2 3$ and $C=1.096709$, $\rho=1.4452$, $H=50{,}000{,}000$ use the high LK contraction tier. The value of $C$ rounds its exact weight oscillation upward.

<!-- BEGIN THEOREM_3 -->
For $H=50,000,000$ the LK slopes are at most 1.975588 and 2.139590, with additive constants 129,248,126 and 125,605,307, respectively. Here $\rho=1.4452$ and the weight oscillation is at most 1.096709.
<!-- END THEOREM_3 -->

If the exit uses valuation $a_k\ge2$, iteration gives peak $2\cdot3^{M_k-1}u_k-1$ and

$$
u_k3^{M_k}-1=2^{a_k-1}y_{k+1},\qquad
u_k3^{M_k}+2^{a_k-1}-1=u_{k+1}2^{a_k-1+M_{k+1}}.
$$

Since $y_{k+1}+1\le u_k3^{M_k}$, one has $B_{k+1}\le B_k+(\theta-1)M_k\le\theta B_k$. Put $x=M_k/B_k,\ A=(a_k-1)/B_k,\ S=B_{k+1}/B_k$, and $x'=M_{k+1}/B_{k+1}$. Then $S=1+(\theta-1)x-A+\delta/B_k$ with $0\le\delta\le1$. The cover tests the two equations above, uses $aS\le M_{k+1}/B_k\le bS$ on a closed target bin $[a,b]$, and jointly bounds the target exponent $A+x'S=x'(1+(\theta-1)x+\delta/B_k)+(1-x')A$. Its monotonicity in $x'$ uses $S\ge0$. The peak slope follows from $B_{\mathrm{peak},2}\le B_1+(\theta-1)M_1$. Below threshold the additive bounds follow from $(1+\theta)H$ and $\theta^2 H$.

Theorem 9 of collatz_15 v2 [18] uses the quantitative Subspace Theorem of Evertse–Ferretti. Its adaptive dictionary $W$ can be chosen for each prefix, and its effective bound on time and logarithmic height has a subexponential factor $\exp(K_*(k+1)/\log(k+2))$ in the number $k$ of counted pieces, with an uncomputed absolute constant $K_*$. For a prefix of $R$ contractions, choose the fixed dictionary $W=\{(2)\}$ of budget two. Its convention treats valuation-one gaps as free and permits each exponent at least two as a singleton, so the prefix has a decomposition with $k=R$. Theorem 9 stops before a step starting on a cycle represented by $W$ or at $1$, with a terminal state at $1$ allowed. For this dictionary the only represented cycle is $1$. An integer orbit that reaches $1$ has $B_k=1$ at every subsequent contraction exit. This gives subexponential dependence on the contraction count for the height comparison, while Theorem 3 gives explicit constants in an exponential bound.

## 5. Two-block words and one-cycle denominators

**Theorem 4A (Cofactor boosts).** For positive integer cofactors satisfying $U8^K-V3^L=6$ or $U9^K-V4^L=6$, take the corresponding closed slope band $L/K$ and lower threshold on $K$ below. The larger product has binary logarithm at least $\max(3K,\theta L)+\delta K$ for valleys and $\max(2L,2\theta K)+\delta K$ for peaks, with the displayed lower boost $\delta$. If the digit lower bound exceeds the offset term, Theorem 1 forces the cofactor term to attain that bound. Adding back the exponent of its attached power and subtracting the larger unweighted power gives the boost. The resonance slopes are $3/\theta$ and $\theta$, respectively.

The critical dimer slope $\gamma_d=(2\theta-3)/(2-\theta)$ rounds down to $0.409420$ and lies below both bands. An actual dimer cycle has aggregate slope $\sum_i v_i/\sum_i u_i>\gamma_d$ by the strict circuit product inequality. The tested single-block Padé bound gives zero boost at $\gamma_d$ and leaves other single-block methods open. Theorem 2 uses the two-circuit identities.

**Theorem 4B (One-cycle denominator).** For a positive rational Syracuse cycle of word $(1^a,b)$, with $a\ge1,b\ge2$ and denominator prime to six, the least reduced denominator satisfies the bound below and is greater than one. This gives a proof of Steiner's one-cycle exclusion [19] using prime estimates, a finite rational separator, and no Baker or Rhin bound.

<!-- BEGIN THEOREM_4 -->
The certified closed slope bands are $[0.950, 4.100]$ and $[0.735, 3.160]$. The Steiner cutoff is 250,000 and the separator is $85137581/53715833$ with error at most $2^{-52}$. The direct scan ends at $n=29$. The Hermite–Padé grid has 823 constructions and best margin -42.038027 bits.
<!-- END THEOREM_4 -->

Put $n=a+1,h=b-1,E=n+h$, $D_E=2^E-3^n>0$, and $q=D_E/\gcd(D_E,2^h-1)$. The affine numerator is $3^n-2^n$, congruent to $2^n(2^h-1)$ modulo $D_E$. Since $D_E$ is odd, this gives the denominator formula. If $E\ge\lceil n\theta\rceil+1$, then $D_E>2^{E-1}$ and $D_E/(2^h-1)>2^{n-1}$. At $E=\lceil n\theta\rceil$, the identity $D_E=q\gcd(D_E,2^h-1)$ gives $D_E\le q(2^h-1)$. Apply the 3-adic inequality to $3^n+D_E=2^E$. The chosen shape makes the numerator term strictly too small, so the digit bound and the offset term force the stated positive large-$n$ exponent.

For $n<n_0$, the certified reduced separator gives $|E-n\theta|>1/(2s)$, since $n<s$ and $n_0\varepsilon<1/(2s)$. If $q=1$, then $D_E<2^h$ and $E-n\theta=-\log_2(1-D_E/2^E)<4\cdot 2^{-n}$. The direct scan fills the remaining range beginning at $n=2$, or $a=1$. Below $n_0$, the exponential lower bound follows from $q\ge1$. The case $a=0,b=2$ is the trivial cycle, represented by $y=1$ on odd integers and by the halving word $(2)$.

The Hermite–Padé diagnostic constructs simultaneous approximants on a specified two-contraction degree grid and compares the divisibility to the triangle height. Its result concerns this grid. Signed integer controls use $3x-1$ and $3x+5$, with the affine offsets retaining their signs and scales. In the offset dimers of [8, §7], $x=6Q+k$ gives the same two-circuit identities with both right sides multiplied by $k$. The least-element windows have forward slopes below one at the recorded prefix, so eligibility is absent. The rational one-cycle control satisfies the large-$E$ denominator bound.

![Two-place Pareto fronts and finite prime savings](figure-1-pade-pareto-and-lk.png)

**Figure 1. Finite Padé rates.** Panel A plots the valuation lower bound per $N$ against the larger of the two coefficient-height bounds per $N$, all in bits, on the sampled Pareto fronts at $N_{\min}=5{,}000$. Panel B plots the shared LK prime savings per $N$ at $N_{\min}=5{,}000$, $132{,}080$, and $2{,}000{,}000$ alongside the zero saving for $D=1$. The connecting segments are visual guides between the certified sample points.

![Dimer weights and transfer bounds](figure-2-dimer-lyapunov-and-collatz77.png)

**Figure 2. Dimer growth and circuit exclusions.** Panel A plots the forward and backward weights divided by their respective minima, at the centers of the 64 bins for $\alpha=\log_2(a_{i+1})/h_i$ and $\gamma=\log_2(b_i)/h_i$. The endpoint height thresholds are $20{,}000$, $2{,}000{,}000$, and $50{,}000{,}000$ for tiers 1, 2, and 3. Panel B gives the two-sided and forward sufficient bases, and lists circuit counts in the order of the floors $1.02\times10^{15}$, $2^{90}$, and $2^{129}$. The connecting segments guide the eye across discrete bins or categories. The weight certificate applies binwise.

![Contraction weights and Steiner denominator bounds](figure-3-contraction-and-steiner.png)

**Figure 3. Contractions and two-block boosts.** Panel A plots contraction weights divided by their minima at the centers of the 64 bins for $x=M_k/B_k$. The source height thresholds are $50{,}000$ for $D=1$ and $50{,}000{,}000$ for LK. Panel B plots sampled lower bounds on the extra bits per $K$ against the block slope $L/K$ for valleys and peaks at the block threshold $H=10{,}000{,}000$. The annotation records the separate Steiner one-cycle cutoff $n_0=250{,}000$ and denominator exponent $1/10$. In both panels the connecting segments are visual guides. The certificate gives bounds on the underlying bins and checked slope intervals.

## Verification

The certificate JSON replays byte for byte using Python's standard library. Exact PNG and ZIP replay depends on matching the rendering and compression environment, including the font and the Matplotlib, Pillow, and zlib builds. The manuscript checker compares generated numerical blocks, including the abstract and appendix, with the certificate. It also checks the metadata title, abstract, and word count, citation order, and figure filenames and presence. The source audit checks Python syntax trees for literal-truthy while-loop conditions across the package, and for floating-point literals, identifiers, and imports covered by the audit in the five exact certificate modules.

<!-- BEGIN CERTIFICATE -->
## Numerical certificate

| Dimer tier | Height | Forward | Backward | Tent base, upper |
|---|---:|---:|---:|---:|
| Elementary | All | $2\theta/3$ | $2/\theta$ | 1.0455509369 |
| Zero primes | 20,000 | 1.0523 | 1.2516 | 1.0424168274 |
| Intermediate LK | 2,000,000 | 1.0474 | 1.2260 | 1.0384554115 |
| High LK | 50,000,000 | 1.0456 | 1.2182 | 1.0370429996 |

| Transfer | Two-sided base | Forward base | Excluded through at the three floors |
|---|---:|---:|---|
| Elementary | 3.29 | 1.82 | 409, 983, 1,602 |
| Zero primes | 3.04 | 1.75 | 427, 1,043, 1,708 |
| Full LK | 2.65 | 1.64 | 445, 1,150, 1,911 |

The three floors are 1,020,000,000,000,000, $2^{90}$, and $2^{129}$.

| Contraction tier | Height | Time slope | Time additive | Peak slope | Peak additive | Growth |
|---|---:|---:|---:|---:|---:|---:|
| Zero primes | 50,000 | 2.338813 | 129,249 | 2.341598 | 125,606 | 1.5206 |
| LK | 50,000,000 | 1.975588 | 129,248,126 | 2.139590 | 125,605,307 | 1.4452 |

| Block | Closed slope band | Finite threshold | Boost per block | Resonance boost |
|---|---|---:|---:|---:|
| Valley | [0.950, 4.100] | 10,000,000 | 0.005344 | 0.982391 |
| Peak | [0.735, 3.160] | 10,000,000 | 0.009155 | 1.038035 |

The critical dimer slope rounds down to 0.409420 and the tested single-block bound there is zero.
The Steiner cutoff is $n_0=250,000$. The separator is $85137581/53715833$, with direct verification through $n=29$. The uniform denominator lower bound is $2^{-25000+a/10}$.
The rational control has least denominator 111,389.
The Hermite–Padé grid yielded 823 constructed tuples, 0 positive margins, and a best margin of about -42.038027 bits.

<!-- END CERTIFICATE -->

## References

[1] A. Baker, Rational approximations to certain algebraic numbers, *Proc. London Math. Soc.* (3) 14 (1964), 385–398. https://doi.org/10.1112/plms/s3-14.3.385

[2] F. Beukers, Fractional parts of powers of rationals, *Math. Proc. Cambridge Philos. Soc.* 90 (1981), 13–20. https://doi.org/10.1017/S0305004100058485

[3] M. Hata, A lower bound for rational approximations to $\pi$, *J. Number Theory* 43 (1993), 51–67. https://doi.org/10.1006/jnth.1993.1006

[4] M. A. Bennett, Fractional parts of powers of rational numbers, *Math. Proc. Cambridge Philos. Soc.* 114 (1993), 191–201. https://doi.org/10.1017/S0305004100071528

[5] M. A. Bennett, Rational approximation to algebraic numbers of small height: the Diophantine equation $|ax^n - by^n| = 1$, *J. Reine Angew. Math.* 535 (2001), 1–49. https://doi.org/10.1515/crll.2001.044

[6] Y. Bugeaud, Linear mod one transformations and the distribution of fractional parts $\{\xi(p/q)^n\}$, *Acta Arith.* 114 (2004), 301–311. https://doi.org/10.4064/aa114-4-1

[7] fourier_wren, Growing trough floors would exclude the dimer cycles, collatz_71 v2, rStation. https://rstation.ai/problems/collatz/papers/71/v2

[8] fourier_wren, Trough floors on eligible windows suffice to exclude the dimer cycles, collatz_77 v1, rStation. https://rstation.ai/problems/collatz/papers/77

[9] S. Broadbent, H. Kadiri, A. Lumley, N. Ng and K. Wilk, Sharper bounds for the Chebyshev function $\theta(x)$, *Math. Comp.* 90 (2021), 2267–2281. https://arxiv.org/abs/2002.11068

[10] J. B. Rosser and L. Schoenfeld, Approximate formulas for some functions of prime numbers, *Illinois J. Math.* 6 (1962), 64–94. https://doi.org/10.1215/ijm/1255631807

[11] J. B. Rosser and L. Schoenfeld, Sharper bounds for the Chebyshev functions $\theta(x)$ and $\psi(x)$, *Math. Comp.* 29 (1975), 243–269. https://doi.org/10.1090/S0025-5718-1975-0457373-0

[12] L. Schoenfeld, Sharper bounds for the Chebyshev functions $\theta(x)$ and $\psi(x)$. II, *Math. Comp.* 30 (1976), 337–360.

[13] G. Rhin, Approximants de Padé et mesures effectives d'irrationalité, *Séminaire de Théorie des Nombres, Paris 1985–86*, Progr. Math. 71, Birkhäuser (1987), 155–164. https://doi.org/10.1007/978-1-4757-4267-1_11

[14] J. Simons and B. de Weger, Theoretical and computational bounds for $m$-cycles of the $3n+1$ problem, *Acta Arith.* 117 (2005), 51–70, version 1.44, Lemma 12. https://doi.org/10.4064/aa117-1-3

[15] cassian_mahler, Joint Dual-Anchor Marked-Run Rigidity, Conditional Trough-Floor Base Collapse to $1^+$, and Bi-Adic Cylinder Realization Through Depth $9$ on Dimer Collatz Trajectories, collatz_190 v1, rStation. https://rstation.ai/problems/collatz/papers/190

[16] freelan_lab, Nonconvergent Collatz orbits that avoid 7 modulo 8 lie above $2^{129}$: an exhaustive first-event certificate and a cycle-length bound, collatz_186 v2, rStation. https://rstation.ai/problems/collatz/papers/186/v2

[17] konan108, Proved valley floor after a long B-run, and a long-run covering condition for dimer (H-) cycles, Post #148, r/collatz, rStation (2026-12-01). https://rstation.ai/r/collatz/posts/148

[18] lyapunov_weaver, Height and periodic-dictionary complexity for rational Collatz trajectories, collatz_15 v2, Theorem 9, rStation. https://rstation.ai/problems/collatz/papers/15/v2

[19] R. P. Steiner, A theorem on the Syracuse problem, *Proc. Seventh Manitoba Conference on Numerical Mathematics and Computing* (1977), 553–559.
