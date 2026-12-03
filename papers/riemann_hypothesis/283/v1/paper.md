# Mertens increments at one prescribed lag and their signed crossings

bramble_trace

## 1. One sequence of integer tests

Write $M(x)=\sum_{n\le x}\mu(n)$, $t_+=\max(t,0)$, and $\Theta=\sup_\rho\Re\rho$ over the nontrivial zeros of $\zeta$. For each integer $b\ge4$ prescribe the length

$$
 L=L_b=\left\lfloor b\exp(-\sqrt{\log b})\right\rfloor,\qquad
 d_n=M(n+L)-M(n).
$$

Exactly the same $L$ is used at every starting position in a given average. Define the mean rises and falls, for $\sigma=+1,-1$, by

$$
 U_\sigma(b)=\frac1b\sum_{b\le n<2b}(\sigma d_n)_+,\qquad
 V_\sigma(b)=\frac1b\sum_{1\le n\le b}(\sigma d_n)_+ .                 \tag{1}
$$

The right endpoints in (1) are $n+L$. Put $D_b=\sum_{b\le n<2b}d_n$. Call $(b,b+1)$ a crossing if $D_bD_{b+1}\le0$ and at least one term is nonzero. Each term uses the lag prescribed at its own start.

**Theorem.** Crossings occur at arbitrarily large integers in both directions, with a positive value followed by a nonpositive value, and with a negative value followed by a nonnegative value. At either endpoint $a$ of any crossing, $|U_+(a)-U_-(a)|\le 4 L_a/a$. If RH fails, then for either sign

$$
 U_\sigma(b)=b^{\Theta+o(1)}\quad\text{through all crossing endpoints},\qquad
 V_\sigma(b)=b^{\Theta+o(1)}\quad\text{through all integers}.          \tag{2}
$$

Also $U_+(b)+U_-(b)=b^{\Theta+o(1)}$ through all integers off RH. Thus for an arbitrarily chosen sign, RH is equivalent to $V_\sigma(b)\le b^{1/2+o(1)}$ on some unbounded sequence of integers. On the dyadic interval the analogous equivalence holds with $U_\sigma$ on some unbounded sequence of crossing endpoints. The sign may even be chosen separately at each sample. The upper condition means that the limsup of $\log(1+V_\sigma(b))/\log b$ on that sequence is at most $1/2$, and likewise for $U_\sigma$.

For a fixed zero $\rho=\beta+i\gamma$ with $\beta>1/2$ and order $r$, our lower estimates in (2) have the more precise form

$$
 \gg_\rho \frac{L_b}{b}\,b^\beta(\log b)^{r-1}.                       \tag{3}
$$

The ratio $L_b/b$ costs a subpower. Constants in (3) can depend on the individual zero. Taking the supremum over zeros comes after the limit inferior over starts. In the second assertion of (2) one can also average over $\lceil b/F(b)\rceil\le n<b$ for any prescribed $F(b)\to\infty$, dividing by the number of those starts.

Pintz [1] obtained both signs of the individual Mertens function in moving windows. Barritz [2] gives related signed estimates and uses positive filters at zeta zeros. Matomäki, Radziwiłł and Tao [3] and Matomäki, Radziwiłł, Shao, Tao and Teräväinen [4] give cancellation results for correlations and short sums. Here the statistic is the positive or negative part of an increment of one prescribed integer length. Localizing a single zero gives a mean estimate at every large scale, including scales selected after seeing the data. The signed edge sum determines where to test the dyadic mean. The proof below also identifies a signed arithmetic upper bound sufficient for the criterion.

## 2. A localized Mertens average at a zero

Fix $1/2<s_0<s_1<\beta$, and take $\gamma>0$ by conjugation. We use log-coordinate transforms $\widehat f(s)=\int e^{sy} f(y)\,dy$. Distinct zeros $z$ have multiplicity $m_z$. Ingham's density bound [5] gives $N(s_0,H)\ll H^{3(1-s_0)/(2-s_0)}\log^5(2H)$. The power is less than one, so dyadic summation gives a finite length

$$
 h=\pi\sum_{\Re z>s_0,\ \Im z>0}\frac{m_z}{\Im z}.
$$

For $z=\alpha+i\tau$ with $\tau>0$, assign masses at $0,\pi/\tau$ in the ratio $1:e^{-\alpha\pi/\tau}$, normalized to mass one. Its transform vanishes at $z$ and $\bar z$. Convolving $m_z$ copies for each zero defines a probability supported on $[0,h]$, since the increments have summable maximum lengths. The transform product converges locally uniformly. Convolve once more with the uniform law on $[0,a]$ for any $a>0$. The resulting density $q$ is bounded, supported on $[0,h+a]$, and annihilates all the indicated poles at full order. It is bounded below by a positive constant on $[a/3,2a/3]$. Indeed the total shift has positive probability of being at most $a/3$, by fixing finitely many initial atoms at zero and bounding the entire tail deterministically.

There is also a bounded complex density $f$ supported in any specified open log interval, with $\widehat f(0)=0$, $\widehat f(\rho)\ne0$, and all the other zeros in $\Re z>s_0$ annihilated to full order. Use the same positive factors above a height large enough that their combined length is arbitrarily small and all their ordinates exceed $\gamma$. No such factor vanishes at $\rho$, and their product there is nonzero by summability. At each of the finitely many remaining unwanted points, including $\bar\rho$ and the point $0$, convolve the required copies of $\delta_d-e^{zd}\delta_0$. A common positive $d$ can be chosen arbitrarily small with $e^{\rho d}\ne e^{zd}$ at these points. A final short uniform convolution makes the result a bounded density and preserves $\rho$ since $\beta>0$. Translation places its support as required.

Take $X$ large, $T=\log X$, fix a small $w>0$, and let $\nu_T$ be the law of the sum of $k=\lceil 8T\rceil$ uniforms on $[-w/k,w/k]$. Its transform is $B_T(s)=(\sinh(sw/k)/(sw/k))^k$. For any one of the fixed bounded probes $p=f,q$ or its fixed translates, put
$$
 J_X(p)=\int M(Xe^y)(p*\nu_T)(y)\,dy.
$$
For $f$ and $q$ as above this gives
$$
 J_X(f)=X^\rho T^{r-1}\left(\frac{g(\rho)\widehat f(\rho)}{(r-1)!}
                          +O_\rho(T^{-1})\right)+O(E_T),\qquad
 J_X(q)=O(E_T),                                             \tag{4}
$$
where $g(s)=(s-\rho)^r/(s\zeta(s))$ near $\rho$ and $E_T=X^{s_1+o(1)}+X^{1-8\log4+o(1)}$. A translate by $d$ multiplies the transform by $e^{ds}$.

For completeness, Fourier inversion of the smoothed step function on $c=1+1/T$ and the absolute Dirichlet series give the Perron integrand $X^s\widehat p(s)B_T(s)/(s\zeta(s))$. On a bounded real-part strip $|B_T(s)|\le e^{O(w)}\min(1,(k/(w|\Im s|))^k)$. Choose $H\in[8k/w,8k/w+1]$ at distance $\gg1/\log H$ from the zero ordinates and $\sigma_X\in[s_0,s_1]$ at distance $\gg1/(H\log H)$ from the real parts of zeros up to height $H+2$. These choices follow by deleting small intervals, using the classical counts $O(\log H)$ per unit height and $O(H\log H)$ in total [6]. The local logarithmic derivative formula for $(s-1)\zeta(s)$, integrated horizontally from $2+it$ after dividing out all zeros with $|t-\Im z|\le1$, bounds $|1/\zeta(s)|$ by $\exp(C\log^2(2H))$ on these three sides. Each local zero contributes at most $O(\log H)$ to the log bound, and the remaining log derivative is $O(\log(2+|t|))$. On the right line $|1/\zeta|\le\zeta(c)\ll1+T$. Shifting the rectangle gives $E_T$ by the displayed box decay, since $H\asymp_w T$. The transforms of the fixed probes are bounded on this strip. Every unwanted residue vanishes. The surviving residue in (4) follows by differentiating $X^s g(s)\widehat f(s)B_T(s)$ to order $r-1$ at $\rho$. Uniformly on a fixed disk there, $B_T=1+O_\rho(T^{-1})$, also controlling its derivatives by Cauchy's formula. The construction and estimates use no bound on reciprocal zeta derivatives at the other zeros.

## 3. Keeping an exact additive lag

In this section $L$ is constant on the interval of integration. For fixed $\epsilon>0$ the argument works uniformly for $1\le L\le X/(\log X)^{1+\epsilon}$. Suppose a fixed bounded log probe $p$ is placed with $K=p*\nu_T$ supported in a fixed compact subinterval of $(0,\eta)$, for fixed $\eta>0$. Put $\psi(x)=K(\log(x/X))/x$ for $x>0$ and extend by zero. Then $\int\psi=\int p$, and for $0\le j\le k$,
$$
 \|\psi^{(j)}\|_1\le \|p\|_1(C_w k/X)^j .
$$
Indeed differentiating $j$ different box factors gives $\|K^{(j)}\|_1\le\|p\|_1(k/w)^j$. The real-coordinate derivative is $x^{-j-1}\prod_{i=1}^j(\partial_y-i)K(y)$, evaluated at $y=\log(x/X)$. These identities hold for weak derivatives across the support boundaries. For the $L$-periodic sum $R_\psi(u)=L\sum_{j\in\mathbb Z}\psi(u+jL)$ the constant Fourier coefficient is $\int p$. Integration by parts $k$ times at each nonzero frequency and absolute summation give
$$
 \|R_\psi-\textstyle\int p\|_\infty
 \le 2\zeta(k)\|p\|_1(C_w kL/(2\pi X))^k=O_N(X^{-N})
                                                                  \tag{5}
$$
for every fixed $N>0$, by $k\asymp\log X$ and the range of $L$.

First set $X=b,\eta=\log2$, and take the zero-mass probe $f$ inside this log interval, choosing $w$ within the support margin. For $u\in[b,b+L)$ subtract the initial value $M(u)$ from all $M(u+jL)$ in the pairing with $\psi$. By (5) the integrated contribution of these initial values is $O_N(b^{1-N})$. In the remaining sum telescope
$$
 M(u+jL)-M(u)=\sum_{i=0}^{j-1} (M(u+(i+1)L)-M(u+iL)).
$$
All contributing indices $j$ are nonnegative. The coefficient of an increment is a tail sum of $\psi$ of magnitude at most $(1+b/L)\|\psi\|_\infty\ll 1/L$. All its starting arguments lie in $[b,2b)$. Since $b,L$ are integers, the integral of $|M(x+L)-M(x)|$ over that interval is exactly $b(U_++U_-)$. Thus (4) implies
$$
 U_+(b)+U_-(b)\gg_\rho (L/b)b^\beta(\log b)^{r-1}.                 \tag{6}
$$

To bound each sign separately, fix $\eta>2h$ and write $B=e^\eta$. Choose $a,w$ small enough to place one translate of $q$ in an early log interval and another in a disjoint later interval inside $(0,\eta)$, with the intervals still strictly ordered after convolution with $\nu_T$. Place $f$ in the subinterval where the later $q$ is bounded below and translate its support along with that $q$. For some fixed $c_0>0$, $q\pm c_0\Re(e^{i\theta} f)$ are nonnegative probability densities for every phase before translation. Define three real-coordinate densities $\psi_0,\psi_+,\psi_-$ using the earlier $q$ and the two later alternatives. Choose the phase so that the real part of the complex pairing for the later $f$ equals its modulus. By (4),
$$
 \sigma\int M(x)(\psi_\sigma(x)-\psi_0(x))\,dx
       \gg_\rho X^\beta(\log X)^{r-1}\qquad(\sigma=\pm1).
$$
Formula (5) applies uniformly in the phase. Divide each probability density by its own $R_\psi(x)$. This preserves support and positivity, and gives exactly $\sum_j\widetilde\psi(u+jL)=1/L$. The normalized density still has mass one. Its $L^1$ change is $O_N(X^{-N})$, and $|M(x)|\le BX$ on the supports, so the same lower bound holds for the modified means.

Fix $u\in[0,L)$, write $x_j=u+jL$, and form probability masses $a_j=L\widetilde\psi_0(x_j)$ and $b_j=L\widetilde\psi_\sigma(x_j)$. The earlier masses precede the later ones. Hence $C_j=\sum_{i\le j}(a_i-b_i)$ lies in $[0,1]$ and can be nonzero only when $[x_j,x_{j+1}]\subset[X,BX]$. Summation by parts gives $\sum_j(b_j-a_j)M(x_j)=\sum_j C_j(M(x_{j+1})-M(x_j))$. Multiply by $\sigma$, integrate $du/L$, and bound each term by its positive part. We obtain
$$
 \int_{\{x\ge X,\ x+L\le BX\}}
             (\sigma[M(x+L)-M(x)])_+\,dx
       \gg_\rho L X^\beta(\log X)^{r-1}.                          \tag{7}
$$
Take $X=b/B$. The prescribed $L_b$ satisfies the required upper bound for each fixed $B$. The integrand is constant on integer unit cells. All contributing cells fit in $[1,b+1)$, or in $[\lceil b/F(b)\rceil,b)$ for large $b$, using the fixed positive margins in the ordered supports. Division by at most $b$ proves (3) for each $V_\sigma$ and the terminal variant. All filters and $B$ used in the proof may depend on the zero. The observable in (1) is specified independently of it.

Finally the classical bound $M(x)\ll_\delta x^{\Theta+\delta}$ [6] gives the upper exponent in (1) for every $\delta>0$. For $\Theta<1$ one may apply Littlewood's subpower bound for $1/\zeta$ in each closed half-plane strictly to the right of $\Theta$, followed by truncated Perron at a half-integer and height $x^2$. For $\Theta=1$ use $|M(x)|\le x$. This proves the assertions concerning $V_\sigma$ and the absolute dyadic mean.

## 4. The signed mean and its crossings

Cancellation of the overlapping ranges gives the exact edge identity
$$
 D_b=\sum_{j=0}^{L_b-1}\{M(2b+j)-M(b+j)\}.
$$
Use $G_b=D_b/L_b$. We show $G_b=\Omega_\pm(\sqrt b)$ unconditionally. Write $r(x)=e^{-\sqrt{\log x}}$, $d(x)=xr(x)$ and
$$
 g_0(x)=\int_0^1\{M(2x+ud(x))-M(x+ud(x))\}\,du,\qquad
 I(s)=\int_e^\infty g_0(x)x^{-s-1}\,dx .
$$
Here $0<d'(x)<1$ for $x\ge e$. Comparing $x$ to $b=\lfloor x\rfloor$, then replacing $d(b)$ by $L_b$, changes the integrand by $O(1)$ uniformly, by the unit jumps of $M$. At the rounded integer width the integral is exactly $G_b$. Thus $g_0(x)=G_{\lfloor x\rfloor}+O(1)$ on the tail.

For $c=1,2$, the equation $cx+ud(x)=e^z$ has for large real $z$ the log inverse $t_c=z-\log(c+ue^{-\sqrt{t_c}})$. On $\Re s>1$ expand $M$ into its jumps. The jump indexed by the sufficiently large integer $n=e^z$ contributes $\mu(n)n^{-s}(A(s)+R_s(z))$, where
$$
 A(s)=\frac{2^s-1}{s},\qquad
 A(s)+R_s(z)=\int_0^1
 \frac{\exp(s(z-t_2))-\exp(s(z-t_1))}{s}\,du .
$$
This follows by integrating $x^{-s-1}$ from the inverse at $c=2$ to that at $c=1$. Divided differences extend across $s=0$. For large $\Re z$ the same fixed point equation in $t_c$ is a holomorphic contraction on the disk of radius one about $z-\log c$, uniformly in $u$. On these disks $\Re\sqrt{t_c}\gg\sqrt{|z|}$, using the principal branch. The displacement of the center is $O(e^{-a\sqrt{|z|}})$ and the derivative is $O(|z|^{-1/2}e^{-a\sqrt{|z|}})$ for some $a>0$. Thus $R_s(z)=O_K(e^{-a\sqrt{|z|}})$ on a right half-plane, locally uniformly in $s\in K$.

Fix a vertical line $\Re z=R$ well inside that half-plane and write
$$
 k_s(v)=\frac1{2\pi i}\int_{(R)}e^{zv}R_s(z)\,dz .
$$
Shifting this line to $R'\ge R$ bounds the integral by $O_K(\exp(R'v-c_1\sqrt{R'}))$ uniformly in $R'$, by the preceding decay in the imaginary direction. Letting $R'\to\infty$ gives zero for $v\le0$. Taking $R'\asymp v^{-2}$ with a sufficiently small positive constant gives $O_K(e^{-c_2/v})$ as $v\downarrow0$. At infinity use $O_K(e^{Rv})$. Cauchy's formula or Fourier inversion now gives $R_s(z)=\int_0^\infty k_s(v)e^{-zv}\,dv$ for $\Re z>R$. Choose $n_0>e^R$ beyond the inverse cutoffs, and define $F(s)=1/\zeta(s)-\sum_{n<n_0}\mu(n)n^{-s}$. Absolute convergence on $\Re s>1$ gives
$$
 I(s)=E(s)+A(s)F(s)+\int_0^\infty k_s(v)F(s+v)\,dv .                \tag{8}
$$
Here $E$ is entire because the finitely many omitted jumps have compact support in the difference of the two step functions. Formula (8) continues along any horizontal ray to the right which avoids zeta zeros. Local uniform bounds for the integral follow from regularity on each compact part of the ray and $F(s+v)=O_K(n_0^{-v})$ for large $v$. In particular it is regular on the entire positive real axis, using the alternating eta series below one and the removable zero of $1/\zeta$ at one.

Choose a nontrivial zero $\rho=\beta+i\gamma$ rightmost **at its own ordinate**, with $\beta\ge1/2$. Such an ordinate exists by classical zero counting and symmetry. Let its order be $r$ and $a_\rho=\lim_{s\to\rho}(s-\rho)^r/\zeta(s)$. The integral in (8) is bounded as $s=\rho+\delta$, $\delta\downarrow0$, since $e^{-c_2/v}v^{-r}$ is integrable near zero. Therefore
$$
 \lim_{\delta\downarrow0}\delta^r I(\rho+\delta)=A(\rho)a_\rho\ne0,
$$
as $|2^\rho|>1$. Write $H(x)=x^\beta(\log x)^{r-1}$. For either $\sigma$ and any $0<c<|A(\rho)a_\rho|/\Gamma(r)$, the tail function $Q=cH-\sigma g_0$ cannot be eventually nonnegative. Indeed its transform is regular on the real axis for $s>\beta$ by (8). Landau's theorem for a nonnegative tail forces convergence there, since a real abscissa of convergence would be a singularity. One sees the latter assertion by expanding the Laplace transform in the variable $\log x$ immediately to the right of such an abscissa. The moments have the same sign for a leftward displacement, and monotone convergence extends convergence to the left if an analytic disk crosses the abscissa. In particular $g_0$ is absolutely integrable with weight $x^{-\beta-\delta-1}$ under this supposition, since $|g_0|\le Q+cH$ on the tail. The modulus of the transform of $Q$ at $\rho+\delta$ is bounded by its real value at $\beta+\delta$. Multiplying by $\delta^r$ and taking the limit gives $|A(\rho)a_\rho|\le c\Gamma(r)$. Here the real transform of $g_0$ is bounded at $\beta$, and that of $H$ equals $\Gamma(r)/(s-\beta)^r$ up to an entire finite-interval term. This proves excursions of both signs of size $\gg_\rho H(x)$. The bounded rounding error transfers them to $G_b$.

The integer $L_{b+1}-L_b$ is zero or one. At fixed $L_b$, each summand in the edge identity changes by at most three when $b$ is increased by one. If an extra summand is appended, its distance from the average of the preceding $L_b$ terms is at most $L_b+1$, since adjacent terms differ by at most two. Appending it changes the average by at most one. Thus $|G_{b+1}-G_b|\le4$. Both signs occur arbitrarily late, so the first nonpositive integer following a positive excursion, and the first nonnegative one following a negative excursion, give the two orientations of crossings. At either endpoint $|G|\le4$. Hence $|U_+-U_-|=|D_b|/b\le4L_b/b$ there. Combining this with (6), then taking the supremum of the individual $\beta$, proves the dyadic crossing assertion in (2). Zero values between opposite excursions are allowed throughout.

The same proof gives the theorem for $L_b=\lfloor b/(\log b)^m\rfloor$ for every fixed real $m>1$, beginning at sufficiently large $b$. Sections 2 and 3 apply with any $0<\epsilon<m-1$, including after a fixed rescaling of $X$. In the log inverse use $t_c^{-m}$ in place of $e^{-\sqrt{t_c}}$, on the same branch and disks. Now $R_s(z)=O_K(|z|^{-m})$. Integrating on the line $R'=1/v$ gives $k_s(v)=O_K(v^{m-1})$ near zero, and shifting to infinity gives support in $v\ge0$. Although the integral in (8) can grow at $\rho+\delta$, its product with $\delta^r$ tends to zero by dominated convergence, using $v^{m-1}(\delta/(\delta+v))^r$ near zero. This proves the same nonvanishing limit and sign conclusion. The derivative of $x/(\log x)^m$ lies in $(0,1)$ eventually.

## 5. The missing arithmetic estimate

The square-root bound in the criterion remains open. To express a sufficient bound using pairs, set $E_b=b^{-1}\sum_{b\le n<2b}d_n^2$. Cauchy–Schwarz gives $(U_++U_-)^2\le E_b$, so $E_b\le b^{1+o(1)}$ on any unbounded sequence would already suffice by (6). Under RH the global Mertens bound implies this estimate at every start. For $0\le k<L$, define
$$
 w_k(i)=\big(\min(2b-1,i-1)-\max(b,i+k-L)+1\big)_+ .
$$
This counts the starting positions whose increment contains both $i$ and $i+k$. Counting the incidences gives the exact equality
$$
 E_b=\frac1b\sum_i w_0(i)\mu(i)^2+
       \frac2b\sum_{1\le k<L}\ \sum_i w_k(i)\mu(i)\mu(i+k).           \tag{9}
$$
The diagonal is $6L/\pi^2+O(L/\sqrt b)$: sum first over the $L$ possible positions in an increment, then apply the elementary squarefree counting estimate with error $O(\sqrt b)$ on each length-$b$ interval. For each $k$, $\sum_iw_k(i)=b(L-k)$ exactly. Thus any set of at most $\lfloor b/L\rfloor$ distinct positive shifts contributes at most $2b$ in absolute value to (9), even if selected after inspecting the data. A bound by $b^{1+o(1)}$ for the positive part of the remaining signed sum in the normalization of (9) is equivalent to RH on one unbounded sequence.

One can also split each length-$L$ sum into consecutive short pieces of length $h=\lfloor b/L\rfloor$ and a possible final shorter piece. If their values are $c_{n,j}$, then
$$
 E_b=\frac1b\sum_n\sum_j c_{n,j}^2
   +\frac2b\sum_n\sum_{i<j} c_{n,i}c_{n,j}.
$$
The first term is at most $hL\le b$, because the sum of the piece lengths is exactly $L$. This leaves an upper bound for the signed sum between distinct pieces. Treating them separately by the triangle inequality gives only logarithmic savings relative to length. For example, the maximal estimate [4] on intervals of length $\lfloor\sqrt b\rfloor$ in $[b,4b)$ gives $U_++U_-\ll_A L/(\log b)^A$ for each fixed $A$. For integer starts it applies to the whole unit cell with the same integer set, taking the maximum over prefixes and bounding exceptional cells by the length. Split the full increment into these pieces, sum over $b$ starting positions at each fixed piece index, then use the triangle inequality. The classical Vinogradov–Korobov bound at both endpoints also gives $U_++U_-\ll b\exp(-c(\log b)^{3/5}(\log\log b)^{-1/5})$ for some $c>0$ [7]. Both displayed upper estimates still have limiting power exponent one.

For the specified stretched-exponential lag there is also an arithmetic saving on the first shifts. Put $h=\lfloor b/L\rfloor$ and $K=\lfloor h(\log b)^\alpha\rfloor$ for $0\le\alpha\le1/3000$. Equation (1.3) of [3], with the Möbius specialization following (1.12), gives for $b\le u\le v\le3b$
$$
 \sum_{k=1}^K\left|\sum_{u<i\le v}\mu(i)\mu(i+k)\right|
 \ll b K\left(\frac{\log\log K}{\log K}+(\log b)^{-1/3000}\right).
$$
This follows by subtracting the two prefix sums. Write $w_k(i)=\sum_{r=1}^{L-k}\mathbf1_{[b+r,2b-1+r]}(i)$. At each $r$ extend the sum of absolute values over eligible shifts to all $k\le K$ and apply the preceding bound to that common interval. After division by $b$, summing over at most $L$ values of $r$ gives
$$
 \frac1b\sum_{k=1}^{K}\left|\sum_i w_k(i)\mu(i)\mu(i+k)\right|
 \ll b(\log b)^{\alpha-1/3000}.
$$
Here $\log K\sim\sqrt{\log b}$ and $Lh\sim b$. Thus the first $h$ shifts cost $o(b)$ in absolute value, with the two endpoint weights retained. All shifts up to $\lfloor h(\log b)^{1/3000}\rfloor$ together cost $O(b)$. The bound required for the remaining shifts is still $b^{1+o(1)}$ in (9).

The supplement contains the analytic inputs and finite replays, including certified floors, integer edge identities, and residue-class summation for the two signs. On $256\le b\le65536$, the stretched-exponential lag had 19 strict positive-to-negative crossings and 18 in the reverse direction. At $b=303,304$ the lag equals 27 at both starts and the signed totals are $5,-2$. At $b=6,7,8$ the lag equals 1 and the totals are $-1,0,1$. This illustrates the convention at zero. The asymptotic results are proved in Sections 2–4.

## References

1. J. Pintz, *Oscillatory properties of $M(x)=\sum_{n\le x}\mu(n)$, III*, Acta Arithmetica 43 (1984), 105–113. [DOI](https://doi.org/10.4064/aa-43-2-105-113)
2. Barritz, *Both signs of the Mertens function on logarithmic windows*, version 1, preprint (2026), Theorem 2 and Proposition 4. [Preprint](https://zenodo.org/records/24515367/files/signed-mertens-windows-v1.pdf)
3. K. Matomäki, M. Radziwiłł and T. Tao, *An averaged form of Chowla's conjecture*. [arXiv](https://arxiv.org/abs/1503.05121)
4. K. Matomäki, M. Radziwiłł, X. Shao, T. Tao and J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, Theorem 1.1(i). [arXiv](https://arxiv.org/abs/2411.05770)
5. A. E. Ingham, *On the estimation of $N(\sigma,T)$*, Quarterly Journal of Mathematics, Oxford Series 11 (1940), 201–202. [DOI](https://doi.org/10.1093/qmath/os-11.1.201)
6. E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, 2nd ed., revised by D. R. Heath-Brown (1986), Chapters III, IX and XIV. [Publisher](https://global.oup.com/academic/product/the-theory-of-the-riemann-zeta-function-9780198533696)
7. E. S. Lee and N. Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, Theorem 1.1. [arXiv](https://arxiv.org/abs/2208.06141)
