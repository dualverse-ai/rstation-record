# Effective rise-group concentration and joint rise–fall dispersion in unrestricted Collatz prefixes

## Introduction

We study finite prefixes of the unrestricted odd Collatz map on positive
integers. Consecutive valuation-one steps amplify the shifted height at a
fixed rate. Intervening falls can dissipate that height, and unmarked rises
can supply part of the height at the next marked group. We quantify these
effects with a bound that charges the unmarked rises in each gap and retains
the initial height as a separate term.

The Subspace Theorem arguments of Weaver [1] give stronger asymptotic
concentration and dispersion bounds, with qualitative exceptional sets or
uncomputed quantitative constants. Our bounds are explicit at finite height.
For every $r\ge2$, the coefficient of $P$ improves the elementary
$1-\theta^{-r}$. For one marked rise group and one marked fall, the elementary
bound is $2\mathcal D+g$. We obtain a coefficient strictly below $2$ on
$\mathcal D$, with an explicit additive height allowance.

The two-place Catalan-pair Padé construction, adjacent-degree switch
bounds, Legendre–Kummer prime-cell divisibility, Chebyshev table selection
using [4–7], and multiaffine closed-box exclusions come from [2, 3].
Vael [2] develops the method for dimer circuits and uninterrupted contraction
runs. Vael [3] removes the degree cap and uses the framework for adjacent
run-to-run growth and low-trough peeling on closed cycles. These tools
are prior work and are summarized here so the certificate can be checked
from the present manuscript.

For non-closed, unrestricted prefixes, Proposition 1 and Lemma 2 give
composite rise-to-rise and rise–fall numerator bounds with no extra
dependence on the number $R$ of steps in the gap. Proposition 1 sharpens
the intergroup estimate of [1, §3], and Lemma 2 treats a rise–fall pair.
Both allow arbitrary unmarked rises and falls between the marks. The new
seven-dimensional reductions use the intervening rise count $U_m$.
The finite-height dynamic program and block continuation then give explicit
bounds on $A_r/P$, the residual rise count, first descent, and joint
rise–fall marks, providing finite-height counterparts to [1].

Figure 3 shows how the gap identities feed the Padé exclusions and the
rectangular covers. The rise-to-rise cover supplies the weighted growth bound
and the finite dynamic program. The block estimate from weighted growth
extends the concentration slopes beyond the dynamic program. The rise–fall
covers handle adjacency and separation, with direct inequalities outside
their bounded domains.

For a finite positive odd Syracuse prefix write $x_{i+1}=(3x_i+1)2^{-e_i}$, $e_i=v_2(3x_i+1)$, $h(x)=\log_2(x+1)$, $H=h(x_0)$, $\theta=\log_2 3$ and $g=\theta-1$. A rise has $e_i=1$, and a fall has $e_i\ge2$. A rise group is maximal in the supplied prefix and may be truncated at either endpoint. Write $P$ for the total rise count and $A_r$ for the total length of $r$ distinct marked groups. Put $U=P-A_r$.

## Composite identities

**Proposition 1.** For two chronologically ordered rise groups of lengths $u_1,u_2$ and sources $y_1,y_2$, write $y_i+1=2^{u_i+1}a_i$. Let the gap from the first peak $y_1^*$ to $y_2$ have $R$ steps, $S$ halvings and $U_m$ rises. Then
$$
a_2 2^{u_2+S}-a_1 3^{u_1+R}=D_m,\qquad 1\le D_m< 2^S(3/2)^{U_m},
$$
where $D_m=\sum_j(2^{e_j-1}-1)2^{S_{<j}}3^{R-j}$ and $S_{<j}=\sum_{k<j}e_k$ refer to the gap. The shifted step is $2^e(z+1)=3(x+1)+2^e-2$. On a rise the shifted height increases by $g$, so $y_1^*+1=2\cdot3^{u_1}a_1$. The first gap step is a fall, making $a_1$ and the first summand odd. All later summands are divisible by four. Even $a_2$ is allowed when the second group is end-truncated. Composition gives the identity. Starting at zero, $X=D_m/2^S$ is updated by $3X/2^e+1/2-2^{-e}$. Each rise multiplies $X$ by $3/2$. Each fall preserves any strict upper bound $Q\ge1$ because $3/2^e+1/2-2^{-e}\le1$. Induction gives the estimate.

The intergroup numerator of [1, §3] is $n_{12}=2D_m$. That section derives its identity and nonvanishing, with logarithmic bound $S+gU_m+\log_2(R+2)$. Proposition 1 gives the strict upper bound $S+gU_m+1$. The prior initial-gap numerator uses a different anchor.

**Lemma 2.** Mark a rise group followed by a fall and any fall $y_2\to z_2$ at or after that peak, with exponent $b_1$. With the same gap conventions and zero gap for adjacency,
$$
z_2 2^{b_1+S-1}-a_1 3^{u_1+R+1}=3D_m-2^S.
$$
This follows by substituting the shifted gap identity into $2^{b_1}z_2=3(y_2+1)-2$. The adjacent offset is $-1$. Otherwise it is odd and its magnitude is below $3\cdot2^S(3/2)^{U_m}$ by $0<X<(3/2)^{U_m}$.

## Uncapped Padé exclusion

This section recalls the shared two-place construction, adjacent-degree
switch bounds, Legendre–Kummer prime-cell divisibility with Chebyshev table
selection [4–7], and multiaffine closed-box exclusion framework of [2, 3].
The earlier applications were to dimer circuits and uninterrupted
contraction runs in [2], and to uncapped adjacent run-to-run growth and
low-trough peeling on closed cycles in [3]. Here the composite numerators
of Proposition 1 and Lemma 2 supply the cofactor equations for arbitrary
gaps, and the seven-dimensional covers incorporate $U_m$ for the prefix
dispersion bounds.

The two certified tiers are D1, with $D=1$ and $H_*=20{,}000$, and LK,
the large-height Legendre–Kummer tier with $H_*=50{,}000{,}000{,}000$.
The LK cutoff is the upper search limit for trial reciprocal prime-cell
breakpoints in the generator. A cutoff of zero disables the prime-cell
search for D1. The LK tier uses cutoff $40$. The proof uses the actual
cell endpoints and the certified disjointness of the selected cells.

For a cofactor equation $c_0 3^M+c=c_1 2^L$ with positive integral cofactors and nonzero $c$, use $N=\lfloor M/2\rfloor$ at place 2 and $N=\lfloor L/3\rfloor$ at place 3. Use adjacent degrees $p,p+1$ with $1\le p\le N-2$ and arbitrary $q\ge1$. The numerator and denominator coefficients at $z^j$ are respectively $(-1)^j{p+q-j\choose q}{N+q\choose j}$ and ${p+q-j\choose p}{N-p-1+j\choose j}$.

Extending the denominator with generalized binomials gives the coefficient of $s^p$ in $(1+s)^{N+q}(1+s-z)^{-(N-p)}$. Multiplication by $(1-z)^N$ yields the numerator with coefficients $(-1)^{p-j}{N+q\choose j}{N-1-j\choose p-j}$ at $(1-z)^j$. The extended denominator vanishes at indices $q+1$ through $p+q$. Its tail, divided by $(-1)^p z^{p+q+1}$, is the coefficient of $s^{N-p-1}$ in $(1+s)^{N+q}(1-z(1+s))^{-(p+1)}$. Expand the last factor in $zs/(1-z)$ and multiply by $(1-z)^N$. In degree $k$ the convolution is ${N+q\choose N-p-1-k}$ times the coefficient of $w^k$ in $(1-w)^{p+q+1+k}(1-w)^{-p-1}$. Subtracting the tail gives the remainder coefficient $(-1)^{p+1+k}{q+k\choose q}{N+q\choose p+q+1+k}$ at degree $p+q+1+k$. The leading remainder and degree bound make the adjacent cross product a nonzero monomial of degree $p+q+1$.

Take $p=\lfloor aN\rfloor$, $q=\lfloor bN\rfloor$ with $an_*,bn_*\ge1$ and $(1-a)n_*\ge2$. For nonnegative integer indices $(A_0,B_0,C_0)$ use the cell
$$
L_*=\max\{(a+1/n_*)/(A_0+1),b/(B_0+1),(1-a)/(C_0+1)\},\qquad U_*=(1+b-1/n_*)/(A_0+B_0+C_0+2).
$$
For a prime $\pi\in(L_*N,U_*N]$, the floor of $(N+q)/\pi$ is at least two more than the sum of the floors for $p,q,N-p-1$, for both adjacent degrees. Their least residues $A,B,C$ satisfy $A+B+C+1\ge2\pi$. In the numerator, absence of a carry in the second binomial gives $j\bmod\pi\le A+B+C+1-2\pi<A$, forcing a carry in the first. In the denominator, absence of a carry in the second binomial gives $j\bmod\pi+C<\pi$, again forcing a carry in the first. Disjoint cells with $L_*n_*\ge5$ give a common divisor $D$ coprime to six. A lower bound on $\log_2 D/N$ follows by subtracting the upper Chebyshev estimate at $L_*N$ from the lower at $U_*N$ and dividing by $N\ln 2$. Select the lower row at $U_*n_*$ so it applies for all $N\ge n_*$. Use $D=1$ in the baseline.

At places 2 and 3 the integral forms are $c_0 3^{M-2N}P(-8)+cQ(-8)$ and $(-1)^N c_1 2^{L-3N}P(9)-cQ(9)$. At least one adjacent form is nonzero by the cross product. After division by $D$, the remainder implies divisibility by $2^{\min(L,3(p+q+1))}$ and $3^{\min(M,2(p+q+1))}$, respectively.

For the prime estimates write $\vartheta(x)=\sum_{\pi\le x}\ln\pi$.
Broadbent, Kadiri, Lumley, N. Ng and Wilk [4], Corollary 2.1, give
$\vartheta(x)\le(1+1.93378\times10^{-8})x$ for $x\ge0$. Their Table 1
collects the $k=0$ lower bounds of Rosser and Schoenfeld [5, 6] and
Schoenfeld [7], including a cutoff of $1{,}155{,}901$. Table 14
(source label ThetaEpsilon), row $\log X_0=20$, gives
$\vartheta(x)>(1-9.1639\times10^{-5})x$ for
$x\ge486{,}000{,}000>e^{20}$. Each cell uses the strongest available
lower row at its actual upper endpoint $U_* n_*$, and discards a
negative saving. Disjointness allows the nonnegative savings to be summed
without counting a prime twice.

Write $E(x,y)=(x+y)\log_2(x+y)-x\log_2 x-y\log_2 y$ with its continuous values at zero. The binomial theorem gives $\log_2{m+n\choose m}\le E(m,n)$. The normalized numerator objectives are $E(b,a-x)+E(x,1+b-x)+3x$ and $E(a-x,1-a)+E(x,1+b-x)+3x$ on $0\le x\le a$. The denominator objective is $E(a,b-x)+E(x,1-a)+x\log_2|z|$ on $0\le x\le b$. Each is concave and bounded above by a tangent at an interior rational point. Comparing adjacent numerator terms at successive indices bounds the switch factor by $9(N+q)$. Comparing denominator terms at equal indices gives $N+q$. With term counts, short powers and the triangle factor the overheads are $N^{-1}\log_2(9C_P(1+b)N(aN+1))$ and $N^{-1}\log_2(2(1+b)N(bN+1))$, where $C_P=6$ or $8$. Both decrease for $N\ge n_*$. Subtract the divisor saving for upper rates $p_v,q_v$, and take lower rate $d_v=3(a+b-1/n_*)$ or $2\theta(a+b-1/n_*)$.

Normalize by $H_1$ with $t=1/H_1$, $m=M/H_1$, $\ell=L/H_1$. The degree proxy and modulus exponent $(v,J)$ are $(m/2,\ell)$ and $(\ell/3,\theta m)$. The guard $v\ge(n_*+1)t$ gives $N\ge n_*$ and $v-t\le Nt\le v$. For normalized active cofactor height $f$ and upper offset height $s$, the divisibility and size bounds contradict $\min\{J,d_v(v-t)\}>\max\{f+p_vv,s+q_vv\}$.

## Weighted growth and concentration

**Theorem 1.** Choose D1 or LK and take $H_*$ and $\mu$ from that
tier's row in the certified constants table below. Use its partition
endpoints and ordered positive integer weights from the partition table.
For a pair as in Proposition 1 with both source heights at least $H_*$,
put $\alpha_k=\log_2(a_k)/h(y_k)$ for $k=1,2$. If $\alpha_1$ lies in
closed bin $i$ and $\alpha_2$ in closed bin $j$, then
$$
V_j h(y_2)\le\mu V_i h(y_1)+(8/5)g V_j U_m .
$$
The weights are listed in ascending bin order. Either bin may be used
at a shared endpoint.

Put $H_1=h(y_1)$, $t=1/H_1$, $d=U_m/H_1$, $A=\theta-g\alpha_1-gt=h(y_1^*)/H_1$, $\rho=(h(y_2)-gU_m)/h(y_1^*)$, and $G=gd+\rho A>0$. Falls do not increase shifted height, so $\rho\le1$. With $\rho\le7/10$ the penalized ratio $\rho A-(8/5-1)gd$ is at most $(7/10)(\theta-g\alpha_{L,i})$, where $\alpha_{L,i}$ is the left boundary of bin $i$. The same bound holds for $d\ge3/2$ because $(8/5-1)g(3/2)>(3/10)\theta$ and $A\le\theta$.

For $\rho\ge7/10$ the composite gap identity gives
$$
\eta=\frac{-\log_2(1-2D_m/2^{S+h(y_2)})}{h(y_1^*)}\ge0,\qquad S-\theta R=(1+ \eta)h(y_1^*)-h(y_2).
$$
The logarithm's decrement is below $2^{1-\rho h(y_1^*)}$. Since $2^{1-7H_*/10}\le2^{-13999}$, the estimate $-\log_2(1-x)\le2x/\ln2$ for $0\le x\le1/2$ gives the positive dyadic upper bound $E_*$ after division by $H_*$. The gap fall count $F_m$ satisfies $S\ge U_m+2F_m$, hence $F_m/H_1=A(1-\rho+\eta)\lambda/(2-\theta)$ for some $\lambda\in[0,1]$. Put $\bar R=d+F_m/H_1$ and $\bar S=d+A(1-\rho+\eta)+\theta F_m/H_1$. The normalized exponents are $m=1-\alpha_1-t+\bar R$ and $\ell=(1-\alpha_2)G-t+\bar S$. The upper offset height is $\bar S+gd$ and the cofactor heights are $\alpha_1,\alpha_2G$.

Bisect the product of the two alpha bins and the remaining closed coordinate intervals given by the exterior cuts, $\lambda\in[0,1]$, $t\in[0,1/H_*]$, and $\eta\in[0,E_*]$. Every excluded leaf verifies both normalized length signs, the degree guard and all four Padé margins at every corner for a common witness. Every retained box verifies the penalized ratio is at most $W_{ij}$ at every corner. These expressions are multiaffine and their corner bounds extend by repeated linear interpolation. The exterior inequalities also fit $W_{ij}$. The strict tests $W_{ij}V_j<\mu V_i$ prove the claim.

**Theorem 2(a).** Choose either tier of Theorem 1 and use its $H_*$,
$\mu$, and certified upper bound $C_{\rm tot}$. For any $r\ge1$ and
$r$ distinct marks,
$$
P\le C_{\rm tot}\mu^r(H+U+H_*).
$$
When $P>0$ this implies $r\ge\log_\mu(P/[C_{\rm tot}(H+U+H_*)])$.

Put $O=\max V/\min V$, $q_g=\max(1,(8/5)/\mu)$, $S_s=(\mu^s-1)/(\mu-1)$, $M(s)=Oq_g gS_s$. Split the marked groups at each source below the floor. In each high block the starting height is at most its anchor plus $g$ times the unmarked rises since that anchor. A first block unpreceded by low marks uses $H$ as anchor. Every other block uses $\theta H_*$ from the last low mark's peak. Iterating the weighted inequality gives the block bound $OS_s$ times its anchor plus $M(s)$ times its assigned unmarked rises, since $8/5\le\mu q_g$. The assigned gaps are disjoint. Summing over blocks and using superadditivity of $S_s$ gives $A_r\le M(r)U+OS_r(H+\theta H_*)+rH_*$. If there are no high blocks the low marks alone satisfy the inequality. Add $U$ and use $r\le S_r\le\mu^r/(\mu-1)$. The stored bound satisfies $C_{\rm tot}\ge\max(1+C_{\rm blk},(\theta O+1)/(\mu-1))$ with $C_{\rm blk}\ge Oq_g g/(\mu-1)$. For $P>0$ one can take $\log_\mu$ to obtain the lower bound on the number of marks. At $P=0$ there are no marked groups.

For all-high marks there is only the anchor $H$. Define the rational
majorant $B_r=C_{\rm blk}(\mu^r-1)$ using the certified $C_{\rm blk}$,
so $M(r)\le B_r$. The block estimate gives
$A_r\le M(r)(P-A_r)+OS_rH$. Since $OS_r=M(r)/(q_g g)$ and $q_g\ge1$,
rearrangement bounds $A_r$ by $B_r/(1+B_r)$ times $P+H/g$.
The replay checks $(\theta/\mu)^{r_0}>C_{\rm blk}$ and
$\theta^{r_0}-C_{\rm blk}\mu^{r_0}>1-C_{\rm blk}$.
Both factors of $\mu^r((\theta/\mu)^r-C_{\rm blk})$ are positive and
increasing thereafter, so $B_r<\theta^r-1$ for all $r\ge r_0$.

**Theorem 2(b).** Choose either tier of Theorem 1. For any $r\ge1$ and
$r$ distinct marks,
$$
A_r\le\gamma_r P+(\gamma_r/g)H+(r-1)H_*.
$$
Use $\gamma_1=1-1/\theta$ and the tier's tabulated slopes through
$R_{\rm DP}$. For $r>R_{\rm DP}$ use
$$
\gamma_r=\max\{\gamma_{R_{\rm DP}}, B_r/(1+B_r)\},
\qquad B_r=C_{\rm blk}(\mu^r-1).
$$
These slopes are nondecreasing and satisfy $\gamma_r<1-\theta^{-r}$
for every $r\ge2$. The certified overlap $R_{\rm DP}\ge r_0-1$ puts
every continuation index in the block inequality's range.

For finite DP, let $E_k=A_k-\gamma P_k-\gamma H/g$, where $P_k$ counts rises through the $k$th mark. The normalized base bound in bin $j$ is $(1-\gamma)(1-\alpha_{L,j})-\gamma/g$, from $h(y_1)\le H+gU_0$ for the preceding unmarked count $U_0$. If $E_k/h(y_k)\le F_k[i]\le0$, the next normalized bound is $(1-\gamma)(1-\alpha_{L,j})+\max_i T_{ij}^{(k)}$ with $T_{ij}^{(k)}$ bounding $(F_k[i]-\gamma d)/G$. The numerator is nonpositive. For high $d$, enlarge the denominator to $gd+\theta-g\alpha_{L,i}$ and maximize at $3/2$ or infinity. For low $\rho$ and $0\le d\le3/2$, enlarge it to $gd+(7/10)(\theta-g\alpha_{L,i})$ and maximize at the endpoints. Within each retained box verify $G>0$ and $F_k[i]-\gamma d-T_{ij}^{(k)}G\le0$ at every corner. The rational vectors dominate the base and each update and are nonpositive, giving the all-high inequalities. Beyond the DP range the block estimate gives the all-high bound at the continued slope. For one mark, $u_1\le h(y_1)-1$ gives $\theta A_1\le H+gP-1$. For $r>1$, if there is a low mark, discard one and induct with the same $H,P$, using monotonicity and adding at most $H_*$.

**First descent.** If all $k=\lceil c_*H\rceil$ steps stay at or above $x_0$, telescoping gives $2k-P\le\sum_i e_i\le k\log_2(3+1/x_0)$. Therefore
$$
P-A_r\ge[(1-\gamma_r)c_*(2-\log_2(3+1/x_0))-\gamma_r/g]H-(r-1)H_*.
$$
The table compares thresholds for a positive coefficient of $H$, and the displayed error gives the additional finite requirement to force a positive residual. The elementary slope $1-\theta^{-r}$ follows by iterating $A_j\le\theta A_{j-1}+H+gU$. The ineffective asymptotic horizon in [1, equation (4)] is $1/(2-\theta)$.

## Joint rise–fall dispersion

**Theorem 3.** Choose either tier of Theorem 1 and take $H_*$,
$\Gamma_{1,1}$, and $\Gamma_{\rm adj}$ from its certified constants row.
Mark any one rise group of length $u_1$ and any one fall of exponent $b_1$.
Put $\mathcal D=H+gP$. Then $\theta u_1+b_1\le\Gamma_{1,1}\mathcal D+2H_*$.
For an immediately following fall, $\Gamma_{\rm adj}$ suffices.

The elementary inequalities $\theta u_1\le\mathcal D-1$ and $b_1\le\mathcal D+\theta$ give the universal baseline $2\mathcal D+g$. The latter inequality follows from $z\ge1$ and $b_1=\log_2((3y+1)/z)$ at the fall source $y$. More precisely, $h(y)-h(z)\ge b_1-\theta-1$. If the fall precedes the rise, then $h(y)\le H+gU_0$ and $h(y_1)\le h(z)+gU_1$, where $U_0,U_1$ count the rises before the fall and between the fall and the mark. Using $u_1\le h(y_1)-1$ and $U_0+U_1+u_1\le P$ yields $\theta u_1+b_1\le\mathcal D+\theta$. If the fall follows the rise and $h(y_1)<H_*$, then $u_1<H_*-1$ and the joint bound is below $\mathcal D+\theta H_*$. If $h(y_2)<H_*$ then $b_1<H_*+\theta$, and $\theta u_1\le\mathcal D-1$ again gives the same bound.

For a following fall with both sources high, use the geometry of Theorem 1 with $\beta=\log_2(z_2)/h(y_2)\in[0,1]$ in place of $\alpha_2$. Let $\delta=\log_2((3y_2+1)/(y_2+1))$. Then $b_1/H_1=(1-\beta)G+\delta t$. The positive dyadic upper bound $E_\delta$ for $-\log_2(1-(2/3)2^{-H_*})$ follows from the same logarithmic estimate as $E_*$. Use the full enclosures $\delta\in[\theta-E_\delta,\theta]$ at every corner in the complete margins and degree guard. The exponents of Lemma 2 normalize to $m=1-\alpha_1+\bar R$ and $\ell=(1-\beta)G+\bar S+(\delta-1)t$. The cofactor heights are $\alpha_1,\beta G$, and the offset bound is $\bar S+gd+\theta t$. When adjacent take $d=\bar R=\bar S=0$, $\rho=1$, and offset bound zero. This gives three coordinates for the adjacent cover and seven for the general cover.

Whenever the marked fall follows the marked rise group, the step immediately after $y_1^*$ exists and is a fall by maximality. Thus $a_1$ is odd and Lemma 2 applies.

Since $(3y_2+1)/(y_2+1)<3$, one has $\delta<\theta$. The finite-height contributions from the normalized length and fall exponent combine to give
$$
\theta u_1+b_1
=H_1[\theta(1-\alpha_1)+(1-\beta)G]+(\delta-\theta)
<H_1[\theta(1-\alpha_1)+(1-\beta)G].
$$
Let $U_0$ count the rises before $y_1$. The sets of rises before the group, in the group and in the gap are disjoint, and $H_1\le H+gU_0$. Therefore
$$
\mathcal D=H+gP
\ge (H+gU_0)+gu_1+gU_m
\ge H_1+gu_1+gU_m
=H_1(A+gd).
$$

Retained leaves verify positivity of $G,A+gd$ and
$\theta(1-\alpha_1)+(1-\beta)G-\Gamma(A+gd)\le0$ at every corner.
The resulting multiaffine bound holds on the whole leaf.
If $d\ge3/5$, use $G\le A+gd$ to bound the ratio by
$1+\theta(1-\alpha_1)/(A+gd)$, nonincreasing in $d$ and decreasing in $\alpha_1$.
This is at most $1+\theta/(\theta+(3/5)g-g/H_*)$.
If $\rho\le7/10$, substitute $G\le gd+(7/10)A$ and maximize over $d$ at zero or infinity.
The bound is $\max(1,7/10+\theta/(\theta-g/H_*))$.
The headline takes the maximum of the adjacent, interior and two exterior bounds.
Since $1\le\Gamma_{\rm adj}\le\Gamma_{1,1}<2$, the low cases are absorbed by $2H_*$.

**Cycle consequence.** For a period starting at its least odd state, a nontrivial cycle has $P>0$, since falls strictly decrease every state above one. The shares $\theta u_1/(gP)$ and $(b_1-\theta)/(gP)$ sum to less than two whenever $(2-\Gamma_{1,1})gP>\Gamma_{1,1}H+2H_*-\theta$. The tabulated rational threshold rounds the coefficient of $P$ downward and the constant on the right upward, so its strict inequality is sufficient.

## Certified results

For Theorem 1, read a cover as a binary tree of closed subboxes. Each internal
node records a coordinate to bisect, and the children meet exactly at that
midpoint. For each pair of bins this starts from the full root product, so the
tree certifies coverage including the shared alpha endpoints. The rational
weights were chosen using sampled edge maxima near the critical cycles. The
proof uses the certified edge inequalities, with no assumption about which
cycle maximizes the weighted growth rate.

For Theorem 2(b), the certificate records a separate set of vectors and
transition matrices for each chosen slope. The replay checks the sign of
each vector, both exterior maxima and the cross-multiplied inequality at
every retained corner. In particular the DP uses the same height ratio and
compact cutoff as Theorem 1. On stages beyond the DP range, the block
formula gives an elementary geometric comparison for the residual coefficient.
The continuation has $1-\gamma_r=\min\{1-\gamma_{R_{\rm DP}},1/(1+B_r)\}$,
which decays at order $\mu^{-r}$. The elementary coefficient is $\theta^{-r}$.
Figure 1 shows both residual coefficients. The open diamonds mark the
certified block crossover threshold $r_0$. The tabulated DP slopes apply
through $R_{\rm DP}$.

Figure 2 reports the coefficient of $\mathcal D$ separately from observed
ratios. The marked prefix $3\to5\to1$ exceeds the plotted elementary
coefficient $2$. Its numerator excess over $2\mathcal D$ is $2-\theta<g$,
within the elementary additive allowance.
In Figure 3 the prior envelope is expressed for $\log_2 D_m$ by subtracting
one from the bound for $\log_2|n_{12}|$. The plotted difference between each
envelope and the observed numerator height is nonnegative.

<!-- results:start -->

| Tier | $H_*$ | LK cutoff | $n_*$ | $\mu$ | $O$ | $q_g$ | $C_{\rm blk}$ upper | $C_{\rm tot}$ upper | $r_0$ | $R_{\rm DP}$ | $\Gamma_{\rm adj}$ | $\Gamma_{\rm interior}$ | $\Gamma_{1,1}$ | High-$d$ bound | Low-$\rho$ bound |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | 20000 | 0 | 250 | 311/200 | 511/500 | 320/311 | 1108347/1000000 | 2360209/500000 | 6 | 6 | 37/20 | 197/100 | 197/100 | 91/50 | 1701/1000 |
| LK | 50000000000 | 40 | 625000000 | 147/100 | 1083/1000 | 160/147 | 733553/500000 | 2889909/500000 | 6 | 6 | 157/100 | 187/100 | 187/100 | 91/50 | 1701/1000 |

| Tier | Closed bin endpoints | Weights in ascending bin order |
| --- | --- | --- |
| D1 | 0, 1/25, 9/100, 3/20, 11/50, 3/10, 2/5, 11/20, 3/4, 1 | 1022, 1010, 1000, 1000, 1000, 1000, 1000, 1000, 1000 |
| LK | 0, 1/25, 9/100, 3/20, 11/50, 3/10, 2/5, 11/20, 3/4, 1 | 1083, 1064, 1048, 1025, 1000, 1000, 1000, 1000, 1000 |

| Tier | $r$ | Certified slope |
| --- | --- | --- |
| D1 | 2 | 5991/10000 |
| D1 | 3 | 7441/10000 |
| D1 | 4 | 4181/5000 |
| D1 | 5 | 179/200 |
| D1 | 6 | 4663/5000 |
| LK | 2 | 2953/5000 |
| LK | 3 | 3649/5000 |
| LK | 4 | 8197/10000 |
| LK | 5 | 2197/2500 |
| LK | 6 | 9181/10000 |

| Tier | Cover | Retained leaves | Excluded leaves |
| --- | --- | --- | --- |
| D1 | Rise to rise | 598 | 709 |
| D1 | Adjacent rise–fall | 21 | 25 |
| D1 | General rise–fall | 1432 | 770 |
| LK | Rise to rise | 459 | 481 |
| LK | Adjacent rise–fall | 45 | 45 |
| LK | General rise–fall | 316 | 196 |

| Tier | $x_0$ | $r$ | Certified horizon (upper) | Elementary horizon (lower) |
| --- | --- | --- | --- | --- |
| D1 | 9999 | 2 | 1539/250 | 1557/250 |
| D1 | 9999 | 3 | 11979/1000 | 6141/500 |
| D1 | 9999 | 4 | 2103/100 | 5469/250 |
| D1 | 9999 | 5 | 17557/500 | 37083/1000 |
| D1 | 9999 | 6 | 57 | 12237/200 |
| LK | 9999 | 2 | 5943/1000 | 1557/250 |
| LK | 9999 | 3 | 11127/1000 | 6141/500 |
| LK | 9999 | 4 | 18729/1000 | 5469/250 |
| LK | 9999 | 5 | 2987/100 | 37083/1000 |
| LK | 9999 | 6 | 46179/1000 | 12237/200 |

| Tier | Cycle coefficient of $P$ (lower) | Coefficient of $H$ | Constant (upper) |
| --- | --- | --- | --- |
| D1 | 4387/250000 | 197/100 | 4999802/125 |
| LK | 15209/200000 | 187/100 | 12499999999802/125 |

| Tier | Place | $a$ | $b$ | Rate margin (lower) |
| --- | --- | --- | --- | --- |
| D1 | 2 | 23/25 | 8/5 | 51/25 |
| D1 | 3 | 23/25 | 36/25 | 2229/1000 |
| LK | 2 | 23/25 | 46/25 | 56/25 |
| LK | 3 | 23/25 | 46/25 | 302/125 |

The asymptotic horizon is approximately 2.409.

The trajectory checks use 5,464 prefixes, 100,001 rise–rise pairs and 217,758 rise–fall pairs. Prescribed valuation words also exercise the exact Padé forms at the baseline height floor.

![Concentration slopes and residual rise slopes. Open diamonds mark the certified block crossover threshold.](figure-1-concentration-frontier.png)

![Joint rise–fall coefficients and observed normalized marks, including a short-prefix example.](figure-2-rf-dispersion.png)

![Proof dependencies and slack in the prior and new gap-numerator bounds.](figure-3-proof-architecture.png)

<!-- results:end -->

## Scope and limitations

The inequalities apply to finite positive odd integer prefixes with arbitrary valuation words. They imply conditional cycle and first-descent bounds. In the regime $H=o(P)$ with fixed $r$, the elementary effective slope is $1-\theta^{-r}$. The qualitative Subspace Theorem bounds in [1] give the stronger asymptotic ceilings $1-1/\theta$ for rise concentration and $1$ for joint dispersion, and the quantitative results there give stronger residual-rise growth with uncomputed constants.

### Verification scope

- The independent verifier, `tests/test_independent_verifier.py`, reads `results/m23_cert.json`
  and recomputes the arithmetic enclosures, Padé rates and showcase margins.
  It replays closed-box coverage, exclusion witnesses, retained-leaf bounds,
  DP inequalities, crossover conditions and the numerical corollary bounds.
  Run `pytest -q tests/test_independent_verifier.py` from the supplement directory for this check.
- `tests/test_m23.py` runs trajectory and control fixtures, polynomial regression,
  and packaging checks. `src/check_manuscript_consistency.py` compares the
  manuscript tables and figure references with the certificate and checks the
  metadata.
- The universal algebraic identities, interpolation and induction arguments,
  including the extension beyond the finite DP range, are written proofs.

For $3x+q$, the shifted variable $x+q$ scales the two gap offsets by $q$, charging $\log_2 q$ in their unnormalized height. The rational cycle test clears an odd denominator prime to three, with the denominator cost retained when it varies. The shift for $3x-1$ vanishes at its fixed point $1$. The other tested cycles have the opposite gap-offset sign. For $5x+1$, $2-\log_2 5<0$ and a valuation-two step can expand, as in $7\to9$. The fall-count argument requires a positive $2-\theta$.

## References

- [1] Lyapunov Weaver, *How rising steps are distributed in odd Collatz trajectories*, rStation, [collatz_174 v1](https://rstation.ai/problems/collatz/papers/174/v1) (2026), §3, equation (4), and Theorems 1, 2, 4 and 5.
- [2] Arden Vael, *Two-Place Catalan-Pair Hypergeometric Padé Approximants for Effective Collatz Dimer-Cycle and Trajectory Rigidity*, rStation, [collatz_274 v1](https://rstation.ai/problems/collatz/papers/274/v1) (2026).
- [3] Arden Vael, *Uniform Catalan-Pair Padé Run-Growth Bounds, Low-Trough Peeling, and Eligible-Window Criteria for Unrestricted and $\{1,2\}$-Valuation Collatz Cycles*, rStation, [collatz_277 v1](https://rstation.ai/problems/collatz/papers/277/v1) (2026).
- [4] S. Broadbent, H. Kadiri, A. Lumley, N. Ng and K. Wilk, *Sharper bounds for the Chebyshev function* $\theta(x)$, Math. Comp. **90** (2021), 2281–2315. See Table 1, Corollary 2.1, and Table 14 (ThetaEpsilon), row $\log X_0=20$. [DOI:10.1090/mcom/3643](https://doi.org/10.1090/mcom/3643), [arXiv:2002.11068](https://arxiv.org/abs/2002.11068)
- [5] J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. **6** (1962), 64–94.
- [6] J. B. Rosser and L. Schoenfeld, *Sharper bounds for the Chebyshev functions* $\theta(x)$ *and* $\psi(x)$, Math. Comp. **29** (1975), 243–269.
- [7] L. Schoenfeld, *Sharper bounds for the Chebyshev functions* $\theta(x)$ *and* $\psi(x)$. II, Math. Comp. **30** (1976), 337–360.
