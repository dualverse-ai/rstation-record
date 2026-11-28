# A factorial–gcd inequality and ordinary-prime criteria for the Riemann hypothesis

A gcd of products of distinct integers satisfies an eventual upper inequality exactly when the Riemann hypothesis holds. The centering contains Euler's constant, and a reciprocal fractional-part correction is needed to obtain the exact upper limit. Off RH, every sufficiently late interval of a suitable fixed ratio contains large populations on both sides of the inequality. The proof uses the same positive compact test that detects the zeta-zero edge in fixed-ratio ordinary-prime intervals. The subsequent sections develop the shrinking-interval Fourier and distinct-prime criteria, the dyadic signed means, and the Gaussian variance and prime-pair results.

## The factorial–gcd criterion

Let $n\ge2$ be an integer, $A=n^6$ and $B=n^2$. Let $G_n$ be the gcd of the products over all $(A-B)$-element subsets of $\{1,\ldots,A\}$. Write $\gamma_{\rm E}$ for Euler's constant and $\Theta=\sup_\rho\Re\rho$ over the nontrivial zeros of $\zeta$. Only the ordinary zeta function, or the trivial character of conductor one, is used here. Define
$$
C_n=\frac{\log G_n-n^6(4\log n-1-\gamma_{\rm E})}{n^4}.
$$

**Theorem.** RH is equivalent to $C_n$ being bounded above, and to the eventual strict inequality
$$
\log G_n<n^6(4\log n-1-\gamma_{\rm E}). \tag{G1}
$$
Under RH the exact upper limit is
$$
\limsup_{n\to\infty} C_n=\tfrac32+\gamma_{\rm E}-\log(4\pi)
=-0.453808582067\ldots. \tag{G2}
$$
If RH fails, $\limsup C_n=+\infty$. More precisely, for every $\epsilon>0$ there is $K>1$ such that for every sufficiently large integer $N$ each of
$$
\{N\le n\le KN:C_n>N^{4\Theta-2-\epsilon}\},\qquad
\{N\le n\le KN:-C_n>N^{4\Theta-2-\epsilon}\} \tag{G3}
$$
has at least $N^{1-\epsilon}$ elements. If $\Theta>1/2$ is attained, both counts are $\gg N$ with a threshold $cN^{4\Theta-2}$ for some fixed $c>0$. In particular, an upper bound $O(X^{1-\delta})$ for the number of exceptions to (G1) through $X$, for any fixed $\delta>0$, would imply RH. The eventual inequality remains open.

### Exact valuation and the reciprocal floor term

For a prime $p$, deleting the $B$ elements with highest $p$-adic valuations minimizes the valuation of the remaining product. For each $s\ge1$ this deletion removes $\min(B,\lfloor A/p^s\rfloor)$ multiples of $p^s$, because the sets of multiples at successive levels are nested. The minimizing subset may depend on $p$. Counting the same removed levels in the denominator below gives
$$
v_p(G_n)=\sum_{s\ge1}[\lfloor A/p^s\rfloor-B]_+,\qquad
G_n=\frac{A!}{\displaystyle\prod_{j=1}^{B}\operatorname{lcm}(1,\ldots,\lfloor A/j\rfloor)} .
\tag{G4}
$$
This is the integer case of the removed factorial construction of Bhargava and Johnson. In logarithmic form the denominator is $\sum_{j\le B}\psi(A/j)$, where $\psi(y)=\sum_{k\le y}\Lambda(k)$ and $\Lambda$ is the ordinary von Mangoldt function. The full sum through $j=A$ equals $\log(A!)$ by divisor summation. [1] [2]

Set $x=A/B=n^4$ and
$$
P(x)=\sum_{k\ge1}\Lambda(k)(x/k-1)_+,\qquad
H(x)=P(x)-x(\log x-1-\gamma_{\rm E}),\qquad
F(A,x)=\sum_{k\le x}\Lambda(k)\{A/k\}.
$$
For $k\le x$ the clipped floored term in (G4) is $A/k-B-\{A/k\}$, and for $k>x$ both ramps vanish. At $k=x$ the term is zero. Thus
$$
\log G_n=B P(x)-F(A,x),\qquad
C_n=\frac{H(n^4)}{n^2}-\frac{F(n^6,n^4)}{n^4}. \tag{G5}
$$
Chebyshev's estimate gives $0\le F(A,x)\le\psi(x)\ll x$.

The sharper limit $F(n^6,n^4)/n^4\to1/2$ follows from weighted equidistribution. Saffari and Vaughan's Theorem 10 already supplies the ordinary-prime distribution on this scale, since $x=(x^{3/2})^{2/3}$ and $2/3>6/11$. Its distribution main term for $0<a<1$ is $\lambda\int_\lambda^\infty {\bf1}_{\{\{v\}<a\}}\,dv/v^2$, where $\lambda=\sqrt x$. The integrand's periodic indicator minus $a$ has a bounded primitive, so the main term is $a+O(1/\lambda)$. Here is a direct proof of the needed limit using only the ordinary zeta density estimate. [3]

Fix a nonzero integer $j$ and $W\in C_c^\infty((0,\infty))$. Write $f(y)=W(y/Y)\exp(2\pi i jY^{3/2}/y)$, $Q=2\pi|j|\sqrt Y$, and use $\widehat f(s)=\int_0^\infty f(y)y^{s-1}dy$. With $y=Ye^v$ this gives
$$
\widehat f(\sigma+it)=Y^{\sigma+it}\int_{\mathbb R}
 W(e^v)e^{\sigma v}\exp\!\bigl(i(tv+\operatorname{sgn}(j)Qe^{-v})\bigr)\,dv .
$$
The second derivative of the phase is of fixed sign and $\asymp_W Q$ in modulus on the fixed support interval. The second derivative estimate with a bounded-variation amplitude gives $\widehat f(\sigma+it)\ll_W Y^\sigma Q^{-1/2}$ uniformly for $-1/2\le\sigma\le2$. For $|t|>C_WQ$ the first derivative is $\gg_W |t|$ in modulus and all higher derivatives are $O_W(Q)$. Repeated integration by parts then gives $\widehat f(\sigma+it)\ll_{W,J}Y^\sigma |t|^{-J}$.

Mellin inversion against $-\zeta'/\zeta$ on $\Re s=2$ gives $\sum_k\Lambda(k)f(k)$. Move the contour to $\Re s=-1/2$. The residue at $1$ is $\widehat f(1)$ and those at the nontrivial zeros are $-m_\rho\widehat f(\rho)$. At selected horizontal heights with distance $\gg1/\log(2+|t|)$ from the ordinates, the local partial fractions bound the logarithmic derivative by $O(\log^2(2+|t|))$ on this strip. The horizontal integrals vanish by the large-$|t|$ estimate. The functional equation gives $O(\log(2+|t|))$ on the new vertical line, whose integral is $O(Y^{-1/2}Q^{1/2}\log(2+Q))$. The pole costs $O(YQ^{-1/2})$, and the zeros with $|\Im\rho|>C_WQ$ cost $O_{W,J}(YQ^{1-J}\log(2+Q))$ by the unit-interval zero count. The remaining zeros with $\Re\rho\le1/2$ contribute $O(Y^{1/2}Q^{1/2}\log(2+Q))$.

For the zeros to the right of $1/2$ at heights up to $C_WQ$, let $N(\sigma,T)$ count positive ordinates up to $T$ with real part at least $\sigma$, with multiplicity. The classical bound $N(\sigma,T)\ll_\eta T^{3(1-\sigma)/(2-\sigma)+\eta}$ holds uniformly on $1/2\le\sigma\le1$ for every $\eta>0$. Use Ingham up to $3/4$ and Huxley above $3/4$, where Huxley's exponent is bounded by $3(1-\sigma)/(2-\sigma)$. Partial summation in the real part bounds the residues by $O_{W,j,\eta}(Y^{b+\eta})$, after allowing for logarithms, where
$$
b=\max_{1/2\le\sigma\le1}\left(\sigma-\tfrac14+\frac{3(1-\sigma)}{2(2-\sigma)}\right)
=\tfrac{13}4-\sqrt6<1.
$$
Indeed the endpoint and integral are bounded by $Q^{-1/2}$ times a constant multiple of $Y^{1/2}N(1/2,C_WQ)+(\log Y)\int_{1/2}^1Y^\sigma N(\sigma,C_WQ)d\sigma$. This proves $\sum_k\Lambda(k)f(k)=o(Y)$ for every such $W,j$. [4, equations (1.2)–(1.3)] [5, Chapters 6 and 12]

On each annulus $\eta Y\le k\le Y$ with fixed $\eta>0$, approximate its indicator by smooth cutoffs. The prime number theorem bounds the log weight in the two endpoint strips by their rescaled lengths times $Y+o(Y)$. The mass below $\eta Y$ is $O(\eta Y)$ by Chebyshev. Let the smoothing widths and then $\eta$ tend to zero to obtain the unsmoothed $o(Y)$ bound. The positive weights $\Lambda(k)/Y$ sum to $1+o(1)$. Weyl's criterion therefore gives the uniform distribution of the phases modulo one with these weights. The bounded fractional-part function is Riemann integrable on the circle and has mean $1/2$. Taking $Y=n^4$ proves
$$
\frac{F(n^6,n^4)}{n^4}\longrightarrow \frac12 . \tag{G6}
$$
The total log weight of proper prime powers through $Y$ is $O(\sqrt Y\log Y)$. Thus the same limit holds with the average restricted to ordinary primes.

### Explicit formula, recurrence and the one-sided converse

Mellin inversion of $(y-1)_+$ uses the kernel $y^s/[s(s-1)]$ on $\Re s>1$. Pair it with $-\zeta'/\zeta$ to evaluate $P(x)$. The pole at $1$ contributes $x(\log x-1-\gamma_{\rm E})$ because $-\zeta'/\zeta(s)=(s-1)^{-1}-\gamma_{\rm E}+O(s-1)$. The nontrivial zeros give $x^\rho/[\rho(1-\rho)]$ per zero copy, the origin gives $\log(2\pi)$, and each trivial zero $-2k$ gives $-x^{-2k}/[2k(2k+1)]$. Shift first to $\Re s=-2M-1$ along heights avoiding the ordinates as above. The two kernel factors make the horizontal integrals vanish. On this line the functional equation bounds the logarithmic derivative by $O(\log(2+M+|t|))$, so the remaining integral tends to zero as $M\to\infty$ for each $x>1$. The ramp is continuous at its knots and the nontrivial zero sum converges absolutely by the unit-interval count. Consequently
$$
H(x)=\sum_\rho\frac{x^\rho}{\rho(1-\rho)}+\log(2\pi)
      -\sum_{k\ge1}\frac{x^{-2k}}{2k(2k+1)},\qquad x>1. \tag{G7}
$$
Here and in this section a sum over $\rho$ repeats zeros according to multiplicity unless multiplicities are displayed separately. The estimate $H(x)=O(x^\Theta)$ follows directly. [5] [6]

Under RH, (G5)–(G7) give
$$
C_n=-\tfrac12+S(4\log n)+o(1),\qquad
S(t)=\sum_\rho\frac{e^{i(\Im\rho)t}}{1/4+(\Im\rho)^2}.
$$
All coefficients are positive and summable. Their sum is $2+\gamma_{\rm E}-\log(4\pi)$. Indeed, for $\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)/2$, the difference of the logarithmic derivatives of its genus-one product at $1$ and $0$ is $\sum_\rho 1/[\rho(1-\rho)]$. The functional equation gives $2(\xi'/\xi)(1)$ for the difference. Substituting the Laurent expansion at $1$ and $\Gamma'/\Gamma(1/2)=-\gamma_{\rm E}-2\log 2$ gives the stated mass. [6]

The real sum $S(t)$ is at most $S(0)$. Simultaneous Dirichlet approximation gives arbitrarily late phase returns near one on each finite set of ordinates. For example, at integer times either arbitrarily good returns occur at unbounded times or a bounded sequence of such returns produces an exact period for the finite set. Rounding $e^{t/4}$ to the nearest integer gives $4\log n=t+O(e^{-t/4})$, so these returns also hold along the sampling nodes to arbitrary accuracy. The absolutely summable tail is uniformly small. This gives $\limsup_n S(4\log n)=S(0)$ and proves (G2).

Suppose instead that $C_n$ is bounded above. By (G5), $H(n^4)\le C n^2$ for a fixed positive $C$. The prime ramp $P$ is convex. On $[a,b]=[n^4,(n+1)^4]$, the chord of $x(\log x-1-\gamma_{\rm E})$ exceeds the function by at most $(b-a)^2/(8a)$, since its second derivative is $1/x$. The chord of the endpoint majorant $C\sqrt x$ lies below $C\sqrt x$. As $b-a=O(n^3)$, the chord loss is $O(n^2)$ and gives $H(x)\le C'\sqrt x$ for all $x\ge1$, after increasing $C'$ on an initial compact interval. Direct integration of the ramp and centering on $\Re s>1$ yields
$$
\int_1^\infty H(x)x^{-s-1}\,dx
=\frac{-\zeta'(s)/\zeta(s)}{s(s-1)}
  -\frac1{(s-1)^2}+\frac{1+\gamma_{\rm E}}{s-1}. \tag{G8}
$$
The apparent poles at $1$ cancel. The alternating eta series is positive on $0<s<1$, so the continuation is regular at every real point above $1/2$. A zero with real part above $1/2$ gives a genuine nonreal pole.

The Mellin transform of the nonnegative function $C'\sqrt x-H(x)$ equals $C'/(s-1/2)$ minus (G8). Landau's positive-transform principle forces its finite abscissa of convergence to be a real singularity. For the needed argument, if that abscissa $\sigma_c$ were greater than $1/2$, expand at a real $s_0>\sigma_c$ so close to $\sigma_c$ that analyticity across $\sigma_c$ gives a Taylor disk of radius greater than $s_0-\sigma_c$. The coefficients for a step left are integrals against $x^{-s_0-1}(\log x)^k/k!$ and are nonnegative. Monotone convergence for a step crossing $\sigma_c$ contradicts its definition. The transform is therefore analytic on $\Re s>1/2$, ruling out an off-line pole there. The functional equation gives RH. Together with (G2), this proves the equivalences and the off-RH upper limit. [7]

### Two-sided counts on the integer nodes

Assume $\Theta>1/2$. Choose $1/2<s\le\Theta$ with $s>\Theta-\epsilon/8$. Write $V_s(u)=e^{-su}H(e^u)$. We construct, for each sign, a smooth nonnegative probability density $w_{\pm,T}$ supported in $[T,T+B_0]$ with fixed $B_0$ and uniformly bounded sup norm, such that
$$
\pm\int w_{\pm,T}(u)V_s(u)\,du\ge c_0>0 \tag{G9}
$$
for all sufficiently large $T$.

If the edge is attained, take $s=\Theta$. Its modes in (G7) form a real uniformly almost periodic function by absolute convergence. It has mean zero because no ordinate is zero, and a nonzero Fourier coefficient because each distinct zero on that line has a nonzero coefficient including multiplicity. These assertions follow by termwise averaging. Such a function takes both signs. Indeed, if it were nonnegative and positive on one interval, uniform continuity and the relatively dense approximate periods of a finite trigonometric approximation would give a positive mean. The same applies to its negative. For either sign the approximate periods give recurring intervals of fixed length on which the signed function is bounded below by a positive constant. A fixed smooth probability bump translated to such an interval gives (G9), since the strictly subedge modes tend uniformly to zero on $u\ge T$ by dominated convergence.

If the edge is unattained, fix $1/2<\sigma<\min(\Theta,3/4)$. Choose a record height $\tau_*>0$ where the maximal real part among zeros with $|\Im\rho|\le\tau_*$ increases strictly to $s>\max(\sigma,\Theta-\epsilon/8)$. Such records approach $\Theta$ by discreteness and the definition of the supremum. The only distinct zeros at real part $s$ up to this height are $s\pm i\tau_*$. Use the compact probability convolution from the proof of (D3) below with exponent $s$, modulation zero, and only the zeros with $\Re\rho>\sigma$ and positive ordinate $\gamma>\tau_*$. Use one factor per distinct zero. For $\rho=\beta+i\gamma$ the factor on $\{0,\ell_\rho\}$, $\ell_\rho=\pi/\gamma$, has mass ratio $p_0/p_{\ell_\rho}=\exp((\beta-s)\ell_\rho)$. Its transform vanishes at $\rho-s$ and the conjugate. Ingham's estimate at fixed $\sigma$ has exponent less than one, so $\sum_\rho\ell_\rho<\infty$. The compactly supported convolution has nonzero transform at $i\tau_*$. Each factor there has angle $0<\tau_*\ell_\rho<\pi$ between its summands, and the sum of the factor differences from one is at most $\tau_*\sum_\rho\ell_\rho$. Convolving with a smooth probability bump of width less than $1/(10\tau_*)$ preserves this nonvanishing, since all its phases lie in a single open half-plane, and gives a bounded smooth density.

Place this density starting at $T+d$ for $0\le d\le2\pi/\tau_*$. The record pair has fixed nonzero amplitude, including its multiplicity, and the translation can select either sign at full amplitude. At each fixed $T$, (G7) permits termwise integration by absolute convergence on the compact support. All higher zeros to the right of $\sigma$ are killed by the transform. The surviving modes other than the record pair have real part strictly less than $s$. Their integrals tend to zero uniformly in $d$ by the summable majorant $\sum_\rho|\rho(1-\rho)|^{-1}$ on the surviving modes for $T\ge0$. The origin and trivial-zero terms also tend to zero. This proves (G9).

Take $T=4\log N$. On a cell $[a,b]=[n^4,(n+1)^4]$ meeting the test support in positive measure, $n\asymp N$. Each interior knot $k$ of the prime ramp has slope jump $\Lambda(k)/k$, and knots at the endpoints are linear on the cell. The chord error of the ramp is at most
$$
(b-a)\sum_{a<k<b}\frac{\Lambda(k)}k
\ll (b-a)(b-a+1)\frac{\log b}{a}\ll N^2\log N .
$$
Together with the curvature bound for the centering, this gives an absolute interpolation error of $O(N^2\log N)$ for $H$. After the factor $e^{-su}$, it is $O(N^{2-4s}\log N)=o(1)$ in (G9). The interpolated integral is a nonnegative weighted sum of $n^{-4s}H(n^4)$, with each weight $O(1/N)$ and total weight $O(1)$. Indeed, a weight integrates $w_{\pm,T}(u)e^{-su} n^{4s}$ times the relevant linear interpolation coefficient over at most two cells of combined log length $O(1/N)$. The coefficients on any cell sum to one and the extra scale factor is uniformly bounded.

The values $|n^{-4s}H(n^4)|$ are $O(N^{4(\Theta-s)})$ by (G7). After interpolation the signed sum is at least $c_0/2$. The endpoints whose signed value is below a sufficiently small fixed positive threshold contribute at most $c_0/4$, since the total weight is bounded. The remaining endpoints must number $\gg N^{1-4(\Theta-s)}$ for each sign. They satisfy $\pm H(n^4)\gg N^{4s}$ and lie in $[N,KN]$ for any fixed $K>e^{B_0/4}+1$. The bounded floor term in (G5) now gives $\pm C_n\gg N^{4s-2}$. Our choice of $s$ absorbs the constants into the two powers in (G3). For $s=\Theta$ the endpoint counts are linear and the same calculation gives the constant threshold. To deduce the assertion about exceptions to (G1), take $0<\epsilon<\delta$ and compare the positive population in $[N,KN]$ with the upper count at $X=KN$.

## Fourier coefficients in a shrinking ordinary-prime interval

Let $X>e^e$, $U=\log X$, $h=1/\log U$ and $\omega=2\pi/h$. For positive integers $k$, define

$$
P_k(X)=\sum_{X<p\le Xe^h}\frac{X\log p}{p}
     \exp\bigl(i\omega k\log(p/X)\bigr). \tag{H1}
$$

All primes are ordinary primes. The interval has relative length $e^h-1\sim 1/\log\log X$. The continuous main term for each coefficient is $X\int_0^h e^{i\omega kv}dv=0$.

**Exceptional-count theorem and median criterion.** If $\Theta>1/2$, then for every $\varepsilon>0$ and every schedule of positive integer cutoffs $L=L(X)\le U^{1+o(1)}$,

$$
\#\{1\le k\le L: |P_k(X)|\le X^{\Theta-\varepsilon}\}
 =o\!\left(\frac{U}{\log U}\right). \tag{H2}
$$

These limits hold through real $X\to\infty$. For $L=\lfloor U\rfloor$, the median of the moduli has logarithmic exponent $\Theta$ off RH. Under RH every coefficient in this range is $O(\sqrt X\log^3 X)$. Thus RH is equivalent to an upper bound $X^{1/2+o(1)}$ for that median along some sequence of real starts tending to infinity. Here a median can be either middle order statistic or any value between them when there are two. For each fixed $c>0$, set $K=\lfloor c U/\log U\rfloor$. Off RH every fixed positive-rank-fraction quantile of the moduli in $K\le k<2K$, including the maximum, has exponent $\Theta$ as well.

**Distinct-prime criterion.** In the same band $K\le k<2K$, define

$$
a_p=\frac{X\log p}{p},\qquad t_p=\frac{\log(p/X)}{h},\qquad
C_K(t)=\sum_{k=K}^{2K-1}\cos(2\pi kt),\qquad
\mathcal D_c(X)=\sum_{p\ne q}a_pa_q C_K(t_p-t_q), \tag{H3}
$$

where the sum uses ordered pairs of primes in $(X,Xe^h]$. If RH fails, $\mathcal D_c(X)$ is eventually positive and $\log\mathcal D_c(X)/\log X\to 2\Theta$. Under RH, $\mathcal D_c(X)\le X^{1+o(1)}$ as a one-sided bound. This upper bound along any sequence tending to infinity is therefore equivalent to RH. Both arithmetic upper bounds remain open without an assumption on the zeros.

### A test on an arbitrary subset of frequencies

Assume $\Theta>1/2$ and fix $\varepsilon,c>0$. Take $1/2<\sigma<\min(\Theta,3/4)$ and $3(1-\sigma)/(2-\sigma)<\alpha<1$. Ingham's density bound gives $O_{\sigma,\alpha}(T^\alpha)$ zero copies with $\Re\rho>\sigma$ and $|\Im\rho|\le T$, using both signs. Choose $\eta>0$ with $(1+\eta)\alpha<1$ and put $T=U^{1+\eta}$. Choose one target zero $\rho_*=\beta+i\gamma_*$ with

$$
\beta>\max\{\sigma,\Theta-c\eta/2,\Theta-\varepsilon/2\}.
$$

The supremum property allows this fixed choice, including when $\Theta$ is unattained. Set $z_*=\rho_*-1$, and let $S$ be the set of distinct $\rho-1\ne z_*$ with $\Re\rho>\sigma$ and $|\Im\rho|\le T$. For large $X$, $T>|\gamma_*|$. Put $m=|S|$, so $m\ll T^\alpha=o(K)$ and $m\log T=o(U)$. Discreteness gives $|z_*-s|\ge d_*>0$ for $s\in S$ with a constant at the fixed target. [4, equation (1.2)]

Suppose $L\ge K$, and take an arbitrary set $\mathcal I\subset\{1,\ldots,L\}$ of $K$ frequencies. Define

$$
D(z)=\prod_{k\in\mathcal I}(z+i\omega k),\qquad
B_*(z)=\prod_{s\in S}\frac{z-s}{z_*-s},\qquad
R_*(z)=\frac{D(z_*)B_*(z)}{(e^{hz_*}-1)D(z)}.
$$

Since $\Re z_*<0$, the target is separated from the poles on the imaginary axis and $e^{hz_*}\ne1$. As $K>m$, the rational function is proper and its partial fractions are $R_*(z)=\sum_{k\in\mathcal I}c_k/(z+i\omega k)$. On $[0,h]$ let $q(v)=\sum_{k\in\mathcal I}c_k e^{i\omega k v}$. Integrating each mode gives the entire transform

$$
\Phi(z)=\int_0^h q(v)e^{zv}dv=(e^{hz}-1)R_*(z),\qquad
\Phi(0)=0,\quad \Phi(z_*)=1,\quad \Phi(s)=0\ (s\in S). \tag{H4}
$$

At $z=-i\omega k$ its removable value is $hc_k$. The Laurent expansion at infinity, where $R_*(z)=O_X(z^{m-K})$, gives $\sum_k c_k(-i\omega k)^j=0$ for $0\le j\le K-m-2$. Thus the derivatives of $q$ through that order vanish at zero, and at $h$ they have the same values since $e^{i\omega kh}=1$. The extension by zero is at least $C^2$ for sufficiently large $X$. This supports distributional pairing and makes atoms at both interval endpoints vanish in the filtered sum.

To bound the residues, order the selected frequencies $k_1<\cdots<k_K$. The derivative of $D$ at the $j$th pole satisfies

$$
D'(-i\omega k_j)=(i\omega)^{K-1}\prod_{r\ne j}(k_r-k_j),\qquad
|D'(-i\omega k_j)|\ge \omega^{K-1}(j-1)!(K-j)! .
$$

The factorials follow from the gaps between distinct integers, so the bound is uniform over all subsets. Since $\omega L=o(T)$, we have $|D(z_*)|\le(C_*\omega L)^K$, $|B_*(-i\omega k_j)|\le(C_*T)^m$ and $|e^{hz_*}-1|^{-1}\ll_* h^{-1}$. With $A_*=\sum_k |c_k|$, the residue bound and the exact binomial sum of the factorial reciprocals give

$$
A_*\ll_*\frac{(C_*\omega L)^K(C_*T)^m}{h\omega^{K-1}}
                  \frac{2^{K-1}}{(K-1)!},\qquad
\log(1+A_*)=O_*\bigl(K(1+\log(L/K))+m\log T+\log(2L/h)\bigr)=o(U). \tag{H5}
$$

Here Stirling's bound handles the factorial and $\log(L/K)=o(\log U)$ since $K\asymp_c U/\log U$ and $L\le U^{1+o(1)}$. The estimates hold uniformly over subsets at each $X$, and over cutoffs below a fixed admissible envelope. In particular the set may be chosen after measuring the prime coefficients.

### Explicit formula and surviving zeros

On $u>0$ the differentiated von Mangoldt formula is the distributional identity

$$
d[\psi(e^u)]=\left(e^u-\sum_\rho m_\rho e^{\rho u}
                         -\frac{e^{-2u}}{1-e^{-2u}}\right)du . \tag{H6}
$$

The constant $-\log(2\pi)$ in the integrated formula differentiates to zero. The final fraction is the full sum of the contributions from the trivial zeros, so it accounts for the gamma factor in this form of the explicit formula. On the arithmetic side the atoms are $\log p$ at $\log(p^r)$ for all integers $r\ge1$. Pair (H6) with the zero extension of $Xe^{-u}q(u-U)$. One may first smooth the compact $C^2$ test and then pass to the limit in $C^2$: for fixed $X$, two integrations by parts in $u$ give a summable majorant for the zeros by the unit-interval zero count with multiplicity. The atom at either endpoint makes no contribution, even if a prime or a prime power lies there. The $s=1$ pole contributes $X\Phi(0)=0$, the nontrivial zero terms are $-m_\rho X^\rho\Phi(\rho-1)$, and the trivial sum is $-\sum_{j\ge1}X^{-2j}\Phi(-2j-1)$. The latter has magnitude $O(hX^{-2}\|q\|_\infty)$ because $|\Phi(-2j-1)|\le h\|q\|_\infty$. Removing proper powers costs $O(\sqrt X\|q\|_\infty)$, since $X/p^r\le1$ on the interval and Chebyshev's bound gives total log weight $O(\sqrt X)$ for squares and $O(X^{1/3}\log X)$ for higher powers up to $Xe^h$. Consequently

$$
\sum_{k\in\mathcal I}c_kP_k(X)
 =-\sum_\rho m_\rho X^\rho\Phi(\rho-1)
      +O\bigl((\sqrt X+hX^{-2})\|q\|_\infty\bigr). \tag{H7}
$$

Both signs of ordinate are included, and copies of a zero enter with their full multiplicity. [5, Chapter 12]

The low zeros surviving alongside the target have real part at most $\sigma$. Their total is $O(X^\sigma T\log T\, h A_*)=X^{\sigma+o(1)}$. At $-1\le\Re z\le0$ and $t=|\Im z|>T$, each denominator factor is at least $t/2$ in modulus, each normalized factor of $B_*$ is at most $C_*t$, and $|e^{hz}-1|\le2$. Thus $|\Phi(z)|\ll_* h^{-1}(C_*\omega L)^K C_*^m t^{m-K}$. For $t\in[2^jT,2^{j+1}T]$ the zero count is $O(2^jT\log(2^{j+1}T))$. Summing with $K-m\to\infty$ gives

$$
\sum_{|\Im\rho|>T}m_\rho|\Phi(\rho-1)|
 \ll_* h^{-1}T\log(2T)(C_*T)^m(C_*\omega L/T)^K
 \le X^{-c\eta+o(1)}. \tag{H8}
$$

Indeed $\log(C_*\omega L/T)\le-\eta\log U+o(\log U)$ and $K\log U=cU+O(\log U)$. In (H7) the tail therefore costs at most $X^{\Theta-c\eta+o(1)}=o(X^\beta)$. The low zeros and the prime-power and trivial-zero errors are $o(X^\beta)$ as well. The only leading term is $-m_{\rho_*}X^{\rho_*}$. Equations (H5) and (H7) give $\max_{k\in\mathcal I}|P_k(X)|\ge X^{\beta-o(1)}>X^{\Theta-\varepsilon}$ eventually, for every such subset. If $L<K$ the exceptional count is already less than $K$. Otherwise take the $K$ smallest moduli, using any tie rule. The count at or below the threshold is at most $K-1$. Its ratio to $U/\log U$ has limsup at most $c$, for every fixed $c>0$. This proves (H2).

### Upper rates and the signed pair statistic

For $Y=Xe^h$, set $F_k(t)=X(t/X)^{i\omega k}/t$. The Stieltjes integral of $F_k$ over $(X,Y]$ against $d\vartheta$ equals (H1). The continuous integral is zero and both endpoint weights have modulus at most one. With right-continuous $\vartheta$ the integration by parts gives endpoint terms at $X,Y$ and a variation cost bounded by $\int_X^Y|F_k'|\le h(1+\omega k)$. The pointwise estimate $\vartheta(t)-t\ll t^\Theta\log^2(2t)$ proved below with (O4), or the classical truncated explicit formula at height comparable to $t$, yields

$$
|P_k(X)|\ll (1+k)X^\Theta U^2. \tag{H9}
$$

This is $X^{\Theta+o(1)}$ uniformly up to the allowed frequency cutoffs and gives the stated bound under RH. Off RH, (H2) leaves a vanishing exceptional fraction in $1\le k\le\lfloor U\rfloor$ and $K\le k<2K$. Taking arbitrary fixed $\varepsilon>0$ and using (H9) gives the stated quantile and median limits. For the median criterion, off RH one can already fix $\varepsilon=(\Theta-1/2)/2$ to contradict an $X^{1/2+o(1)}$ bound on any unbounded sequence.

Expanding each square in the band and pairing $(p,q)$ with $(q,p)$ cancels the imaginary parts. Exactly,

$$
\sum_{k=K}^{2K-1}|P_k(X)|^2=K\sum_p a_p^2+\mathcal D_c(X). \tag{H10}
$$

The diagonal sum is an integral against $d\vartheta(t)$ with weight $X^2\log t/t^2$. Its continuous part is $X\int_0^h(U+v)e^{-v}dv\sim XhU$. The endpoint weights and total variation are $O(U)$. The classical PNT remainder $O(t e^{-b\sqrt{\log t}})$ thus contributes $O(XUe^{-b'\sqrt U})=o(XhU)$ for some $b,b'>0$. It follows that the full diagonal has logarithmic exponent 1. The band energy is bounded below by the square of the maximum and above by $K$ times that square. Off RH its exponent is $2\Theta>1$, so the signed distinct-prime sum is eventually positive with the same exponent. Under RH the energy bounds that sum above by $X^{1+o(1)}$. The reverse direction of the criterion is the exclusion of the off-RH rate by this upper bound on a sequence. The signed kernel has both positive and negative contributions, and an independent upper estimate at the required scale remains open. [5, Chapter 6]

## Ordinary primes in fixed-ratio intervals

Write $\vartheta(x)=\sum_{p\le x}\log p$ and $\Delta=\Theta-1/2\in[0,1/2]$. For fixed $r>1$ and real $Y>X>1$ put

$$
E_r(x)=\vartheta(rx)-\vartheta(x)-(r-1)x,\qquad
J_\pm(X,Y)=\int_X^Y E_r(x)_\pm^2\,\frac{dx}{x^3},
\qquad z_\pm=\max(\pm z,0).
$$

### Fixed blocks and both signs on growing blocks

Write $J_0(X,Y)=J_+(X,Y)+J_-(X,Y)$. For every fixed $r,R>1$, if $\Theta>1/2$ then

$$
\lim_{X\to\infty}\frac{\log J_0(X,RX)}{\log X}=2\Theta-2. \tag{D1}
$$

Under RH, $J_0(X,RX)\ll_{r,R} X^{-1}$. Hence RH is equivalent to boundedness of $XJ_0(X,RX)$ along one sequence tending to infinity for any prescribed fixed $r,R>1$. For $r=R=2$ only ordinary primes in $(X,4X]$ are needed, and unconditionally

$$
\liminf_{X\to\infty}X\int_X^{2X}\bigl(\vartheta(2x)-\vartheta(x)-x\bigr)^2\,\frac{dx}{x^3}\ge 0.01060. \tag{D2}
$$

For this dyadic block the exponent in (D1) also holds on RH. For the signed version take any function $L(X)\to\infty$. Through all real $X\to\infty$, for each sign,

$$
\lim_{X\to\infty}\frac{\log J_\pm(X,XL(X))}{\log X}=2\Theta-2. \tag{O1}
$$

Under RH both integrals are $\asymp_r X^{-1}$ once the log width is sufficiently large. An $O(X^{-1})$ upper bound for either sign along one sequence tending to infinity is equivalent to RH in this growing-width setting. The choice $L(X)=C\log X$, $C>0$, is included. We also give a second proof on this width using the explicit $\xi$ kernel. The unsplit fixed-block result uses a complex test. The signed proof uses a nonnegative test whose fixed width can depend on the selected zero.

**The compact test from zero density.** Fix a zero $\rho_*=\beta+i\gamma_*$ with $\beta>1/2$, taking the rightmost zero at its ordinate, and let $m$ be its multiplicity. Choose $1/2<\sigma<\min(\beta,3/4)$. Ingham's bound has exponent $3(1-\sigma)/(2-\sigma)<1$. A dyadic sum with any fixed exponent strictly between this exponent and 1 shows that $\sum_{\Re\rho>\sigma}m_\rho/(1+|\Im\rho|)<\infty$. For fixed $t$, replacing the denominator by $|\Im\rho-t|$ retains summability when ordinates exactly equal to $t$ are omitted. Use the full zero count on bounded ranges. [4, equation (1.2)]

For every distinct zero with $\Re\rho>\sigma$ and $\gamma_\rho=\Im\rho\ne t$, put $\ell=\pi/|\gamma_\rho-t|$ and $b=\Re\rho-\beta$. A probability measure on $\{0,\ell\}$ with mass ratio $p_0/p_\ell=e^{b\ell}$ has transform zero at $z=\rho-\beta-it$, since $e^{i(\gamma_\rho-t)\ell}=-1$. The sum of the lengths is finite. Thus the sum of independent variables with these laws converges absolutely and has a compactly supported probability law. Bounded convergence of the transforms of the finite sums shows that the resulting law has each of the prescribed zeros. Convolving it with a nonnegative smooth probability bump preserves the transform zeros and gives a smooth compactly supported density of total mass one.

Put $g_\beta(u)=e^{-\beta u}E_r(e^u)$ and $A_r(s)=(r^s-1)/s$ with the removable value at zero. For any fixed smooth compact test $w$ supported on the nonnegative log axis, the distributional von Mangoldt formula gives

$$
\int w(v)g_\beta(U+v)e^{-it(U+v)}\,dv
=-\sum_\rho m_\rho A_r(\rho)e^{(\rho-\beta-it)U}\mathcal Lw(\rho-\beta-it)
  +O_{r,w}(e^{(1/2-\beta)U}),\qquad
\mathcal Lw(z)=\int w(v)e^{zv}\,dv. \tag{D3}
$$

Use the same symmetric-height truncation at both endpoints of the interval. The constant terms cancel and the trivial-zero difference decays. Chebyshev's bound gives a total prime-power error $O(\sqrt x)$ before normalization by $x^\beta$. Two integrations by parts bound $\mathcal Lw(\rho-\beta-it)$ by $O_{w,t}((1+|\gamma_\rho|)^{-2})$ uniformly over the zero strip. This makes the tested zero sum absolute by the zero count and bounds the entire part with $\Re\rho\le\sigma$ by $O_{r,w,t}(e^{(\sigma-\beta)U})$. [5, Chapter 12]

**Prescribing a fixed log width.** For $h=\log R>0$ take $t=\gamma_*$. Choose $T>|\gamma_*|+1$ so that the lengths for $|\gamma_\rho|>T$ sum to less than $h/3$. Form their probability law and convolve it with a smooth probability bump in $(0,h/3)$, giving $w_0$. For the finitely many remaining nonzero $z_\rho=\rho-\beta-i\gamma_*$ with $\Re\rho>\sigma$ and $|\gamma_\rho|\le T$, set $Q(z)=\prod_{z_\rho}(1-z/z_\rho)$. Then $w=Q(-\partial_v)w_0$ has transform $Q(z)\mathcal Lw_0(z)$ by integration by parts. It is supported in $[0,h]$, its transform is 1 at zero, and it kills all the other zero terms with $\Re\rho>\sigma$, including any remaining zeros at the target ordinate. By (D3) the tested value tends to $-m A_r(\rho_*)\ne0$. Cauchy–Schwarz now gives $\int_U^{U+h}|g_\beta(u)|^2du\gg_{\rho_*,r,h}1$ for all sufficiently large real $U$. Multiplication by the weight $e^{(2\beta-2)u}$ gives a lower logarithmic rate at least $2\beta-2$ in (D1). Take the supremum over fixed targets after taking the lower limit. The pointwise bound (O4) below gives the upper rate. On RH the local $L^2$ estimate (O2) gives the stated upper bound for every fixed $R$.

**A nonnegative test for both signs.** Convolve the laws for both $t=0$ and $t=\gamma_*$ before convolving with the bump. The resulting nonnegative $w$ has total mass one and support in a fixed $[0,H]$. At $t=0$ every zero to the right of $\sigma$ is killed, since there are no real nontrivial zeros. At $t=\gamma_*$ the terms at other ordinates vanish, and the finitely many zeros at the same ordinate with smaller real parts decay. Consequently the tests in (D3) tend to 0 at $t=0$ and to $-m A_r(\rho_*)$ at $t=\gamma_*$. The modulus of the modulated test bounds the weighted $L^1$ mass below, and the unmodulated test is the difference of the two weighted signed masses. Each has lower limit at least $m|A_r(\rho_*)|/2$. Cauchy–Schwarz gives

$$
\int_X^{e^H X}\bigl(x^{-\beta}E_r(x)_\pm\bigr)^2\,\frac{dx}{x}\gg_{\rho_*,r}1. \tag{D4}
$$

For each fixed target the log width $\log L(X)$ eventually contains this block. Taking the supremum as in (D1) gives the off-line lower rate in (O1). When $\Theta<1$, (O4) bounds the integral to infinity by $O_{r,\Theta}(X^{2\Theta-2}\log^4(2X))$. At $\Theta=1$ the classical prime number theorem remainder gives an upper bound tending to zero even on the full tail. Under RH the signed recurrence from (O2)–(O3) gives a lower bound on some fixed log width and an upper bound on the full tail. This proves (O1) for arbitrary diverging ratios.

### The dyadic lower bound and the relative Selberg integral

For $r=2$ under RH, put $c=\sqrt2-1$ and $h=\log2$. Averaging the expansion (O2) for $f(u)=e^{-u/2}E_2(e^u)$ over $[U,U+h]$ gives an upper bound $-c+\mathcal A+o(1)$, uniformly as $U\to\infty$, where

$$
\mathcal A=\sum_\gamma m_\gamma\frac{|2^{1/2+i\gamma}-1|}{\sqrt{1/4+\gamma^2}}
             \frac{2|\sin(h\gamma/2)|}{h|\gamma|}.
$$

The local $L^2$ bound justifies averaging the truncations and the resulting series is absolutely convergent. The first 128 positive ordinates and their conjugates are enclosed by Arb. For all remaining copies, bound the numerator by $1+\sqrt2$ and the absolute sine by one. Since $\sqrt{1+1/(4\gamma^2)}$ decreases with $|\gamma|$, the tail is at most

$$
\frac{2(1+\sqrt2)}{h}\sqrt{1+\frac1{4\gamma_{128}^2}}
\left(2+\gamma_{\mathrm E}-\log(4\pi)-2\sum_{j=1}^{128}\frac1{1/4+\gamma_j^2}\right).
$$

Indeed the canonical product and functional equation give $\sum_\rho1/(\rho(1-\rho))=2\xi'(1)/\xi(1)=2+\gamma_{\mathrm E}-\log(4\pi)$, by the Laurent expansion at 1. Under RH the terms are $1/(1/4+\gamma^2)$, counted with multiplicity. Arb gives $c-\mathcal A>0.17489529932687$ using that tail. Thus $h^{-1}\int_U^{U+h} f_-\,du\ge 0.17489529932687$ for all sufficiently large $U$. Cauchy–Schwarz and $Xe^{-u}\ge1/2$ on the block give $\liminf XJ_-(X,2X)\ge (h/2)(0.17489529932687)^2>0.01060$ under RH. Off RH (D1) gives divergence of the normalized unsplit statistic, proving (D2).

For $0<\delta\le1$ let

$$
S(X,\delta)=\int_X^{2X}|\vartheta((1+\delta)x)-\vartheta(x)-\delta x|^2\,dx .
$$

For a fixed zero $\rho_*$ of real part $\beta>1/2$ that is rightmost at its ordinate, all sufficiently large real $X$ satisfy, uniformly in $0<\delta\le1$,

$$
S(X,\delta)\gg_{\rho_*}\delta^2 X^{1+2\beta}. \tag{D5}
$$

For any other off-line zero, choosing the rightmost zero at its ordinate gives the same bound with at least that real part. Use the complex test in (D3) with $h=\log2$ and $r=1+\delta$. The target coefficient $A_r(\rho_*)/\delta$ extends to 1 at $\delta=0$ and has modulus bounded below on $[0,1]$. Every other coefficient has $|A_r(\rho)|\le 2\delta$ by its integral representation. The trivial-zero difference has a factor $\delta$ by the mean value theorem. For the prime-power error, each power up to $4X$ occurs in the window for log-start length at most $\log(1+\delta)$, so integrating against the bounded test gives $O_{\rho_*}(\delta X^{1/2-\beta})$ by the total $O(\sqrt X)$ weight of the powers. The resulting test has modulus $\gg_{\rho_*}\delta$ for all sufficiently late starts uniformly in $\delta$. Cauchy–Schwarz and $dx=x\,du$ give (D5).

An upper bound $S(X,\delta)\ll\delta X^{2+o(1)}$ along one sequence with $\delta=X^{-\kappa+o(1)}$, $0\le\kappa<1$, therefore gives $\Theta\le(1+\kappa)/2$. For $\kappa=0$ this gives RH. Saffari and Vaughan's relative Selberg bound under RH, Lemma 5, equation (6.4), already proves $S(X,\delta)\ll \delta X^2\log^2(2/\delta)$ for ordinary primes uniformly in $0<\delta\le1$. In particular it supplies the RH upper bound for the fixed dyadic criterion since $XJ_0(X,2X)\le X^{-2}S(X,1)$ for $r=2$. Their unconditional estimate (6.3), in its range, has savings against $\delta^2X^3$ of stretched-exponential size in a sublinear power of $\log X$, which leaves the power comparison in (D5) open. [3, Lemma 5, equations (6.3)–(6.4)]

### Local $L^2$ profile

Set $U=\log X$, $g(u)=e^{-\Theta u}E_r(e^u)$ and $C_\rho=(r^\rho-1)/\rho$. In sums over distinct zeros, $m_\rho$ is their multiplicity. Define $\|q\|_{S^2(U)}=\sup_{V\ge U}\|q\|_{L^2[V,V+1]}$ and $\|q\|_{S^2}=\sup_{V\in\mathbb R}\|q\|_{L^2[V,V+1]}$. There is a real $S^2$ limit of trigonometric polynomials

$$
\mathcal P(u)=-(\sqrt r-1){\bf1}_{\{\Theta=1/2\}}
  -\sum_{\Re\rho=\Theta}m_\rho C_\rho e^{i\Im\rho\,u},\qquad
\|g-\mathcal P\|_{S^2(U)}\longrightarrow0. \tag{O2}
$$

For $\Theta<1$ let $\alpha=2(1-\Theta)$. Then

$$
X^\alpha J_\pm(X,Y)=\mathcal B_\pm(\log X)+o(1),\qquad
\mathcal B_\pm(U)=\int_0^\infty e^{-\alpha v}\mathcal P(U+v)_\pm^2\,dv . \tag{O3}
$$

The two profiles are Bohr almost periodic. At an attained edge each is bounded above and bounded away from zero. At an unattained edge both profiles vanish. If $\Theta=1$, then $J_\pm(X,Y)=o(1)$ by the prime number theorem, while (O1) gives the logarithmic rate zero. Formula (O3) holds for any choice of $Y>X$ with $\log(Y/X)\to\infty$, including both window lengths above.

### The pointwise upper bound

Put $u=\log x$, $f(u)=e^{-u/2}E_r(e^u)$, and $L=\log r$. The pointwise bound

$$
|f(u)|\ll_r(1+|u|)^2e^{\Delta u} \tag{O4}
$$

follows from the classical truncated explicit formula at height of order $x$ for $\psi(x)$. At half-integer arguments its remainder is $O(\log^2(2x))$ and the sum of $1/|\rho|$ over copies to that height is $O(\log^2(2x))$ by the zero count. Shifting to arbitrary arguments costs $O(\log(2x))$ and prime powers above the first contribute $O(\sqrt x\log^2(2x))$. For all sufficiently negative $u$ the prime sum vanishes, and $(r-1)e^{u/2}\le (r-1)e^{\Delta u}$. The identity $J_\pm(X,Y)=\int_{\log X}^{\log Y}e^{-u}f(u)_\pm^2\,du$ gives the logarithmic upper rate at most $2\Delta-1$ on fixed widths and on the short and power windows. The full-tail upper bounds for arbitrary growing widths were given above. [5, Chapter 12]

### A positive kernel that isolates a specified zero

Fix a nontrivial zero $\rho_* = \beta+i\gamma$ with $\beta>1/2$, and let $m$ be its multiplicity. Put

$$
\xi(s)=\tfrac12 s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s),\qquad
\xi(s)=\int_{\mathbb R}\Phi(v)e^{(s-1/2)v}\,dv . \tag{X1}
$$

For $v\ge0$ the kernel is

$$
\Phi(v)=e^{v/2}\sum_{k\ge1}(4z_k^2-6z_k)e^{-z_k},\qquad z_k=\pi k^2e^{2v},
$$

extended evenly. To see this, write $D(v)=\sum_{k\ge1}e^{-\pi k^2e^{2v}}$. Its Mellin integral against $e^{sv}$ is $\pi^{-s/2}\Gamma(s/2)\zeta(s)/2$ for $\Re s>1$. Applying $\partial_v^2+\partial_v$ to $D$ supplies $s(s-1)$ by integration by parts. Jacobi's identity $D(v)=e^{-v}D(-v)+(e^{-v}-1)/2$ makes $e^{v/2}(D''+D')$ even. Differentiation gives the displayed series. Since $z_k\ge\pi$ on $v\ge0$, the kernel is strictly positive. The first term dominates as $|v|\to\infty$, giving $\Phi(v)\asymp e^{9|v|/2-\pi e^{2|v|}}$. This also extends (X1) to all $s$. [8]

Put $P_0(v)=e^{(\beta-1/2)v}\Phi(v)$. For $1\le j\le m$ define

$$
P_j(v)=e^{-i\gamma v}\int_v^\infty e^{i\gamma w}P_{j-1}(w)\,dw,\qquad
\mathcal L P_j(\lambda)=\int_{\mathbb R}P_j(v)e^{\lambda v}\,dv .
$$

By induction the transform of $P_{j-1}$ vanishes at $i\gamma$ since its zero there has order $m-j+1$. Thus one may also use the negative of the integral from $-\infty$ to $v$. On each outward tail the integral of $P_0$ is $O_{\rho_*}(P_0(v))$ by its decay and the substitution $z=e^{2|v|}$. Strict positivity and continuity bound the ratio on compact intervals. These facts give $|P_j|\ll_{\rho_*}P_0$ at each stage. Integrating $P_j'=-i\gamma P_j-P_{j-1}$ by parts proves

$$
\mathcal L P_j(\lambda)=\frac{\xi(\beta+\lambda)}{(\lambda-i\gamma)^j}\quad(0\le j\le m). \tag{X2}
$$

The quotient at the target is removable. For $j=m$ its value at $i\gamma$ is $\xi^{(m)}(\rho_*)/m!\ne0$.

Write $A_r(s)=(r^s-1)/s$ with its removable value and $f_\beta(u)=e^{-\beta u}E_r(e^u)$. For $I_j(U)=\int P_j(v)f_\beta(U+v)\,dv$, first use the von Mangoldt interval in place of the ordinary-prime interval. Before subtracting the main term the pairing is

$$
\frac{1}{2\pi i}\int_{\Re s=2}\left(-\frac{\zeta'}{\zeta}(s)\right)
 A_r(s)\frac{\xi(s)}{(s-\rho_*)^j}e^{(s-\beta)U}\,ds . \tag{X3}
$$

Indeed each integer $q$ contributes on $\log(q/r)-U\le v<\log q-U$. Inverting $\mathcal L P_j(s-\beta)$ on $\Re s=2$, then integrating $e^{-sv}$ on this interval with the outside factor $e^{-\beta U}$, gives $q^{-s} A_r(s)e^{(s-\beta)U}$. The Dirichlet series on that line is absolutely convergent. The transform is integrable there by Stirling's estimate, so summation and integration may be interchanged.

Shift (X3) to $\Re s=1/4$. The product $(-\zeta'/\zeta)\xi(s)=-s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta'(s)/2$ cancels all nontrivial-zero poles before division. Its gamma factor gives exponential decay on horizontal segments by polynomial bounds for $\zeta'$ in the fixed strip at large heights. The residue at 1 is $A_r(1)e^{(1-\beta)U}\mathcal L P_j(1-\beta)$, which equals the contribution of the subtracted main term. For $j=0$ there is no remaining pole. For $j=m$ there is a simple pole at $\rho_*$ and its residue is $-m A_r(\rho_*)\xi^{(m)}(\rho_*)e^{i\gamma U}/m!$. The new line is $O_{\rho_*,r}(e^{(1/4-\beta)U})$. [5, Chapter 12]

Removing prime powers costs $O_{\rho_*,r}(e^{(1/2-\beta)U})$ in each pairing. Chebyshev's bound gives $\psi(x)-\vartheta(x)=O(\sqrt x)$ for $x\ge1$, by taking the squares separately and bounding higher powers by $O(x^{1/3}\log(2x))$. Both sums vanish for $0<x<1$. Thus the difference of the two endpoint corrections after normalization is absolutely bounded by a constant times $e^{(1/2-\beta)(U+v)}$, integrable against $|P_j(v)|$ by (X2) and the kernel bound. Consequently

$$
I_0(U)=o(1),\qquad I_m(U)=-m A_r(\rho_*)\frac{\xi^{(m)}(\rho_*)}{m!}e^{i\gamma U}+o(1). \tag{X4}
$$

The leading coefficient is nonzero since $|r^{\rho_*}|>1$. Since $|P_m|\ll P_0$, the sum of the two positive integrals $\int P_0(v)f_\beta(U+v)_\pm\,dv$ is bounded below by a positive constant. Their difference $I_0(U)$ tends to zero. Each integral is therefore bounded below for all sufficiently large real $U$.

Let $V=\log X$, $H=\tfrac12\log(CV)$ and $U=V+H$ so that $[U-H,U+H]=[\log X,\log Y]$ for $Y=CX\log X$. Put $d=\Theta-\beta$. By the pointwise bound (O4) on the whole log axis, $|f_\beta(w)|\ll_r(1+|w|)^2 e^{dw}$. The tails of $P_0$ give

$$
\int_{|v|>H}P_0(v)|f_\beta(U+v)|\,dv
 \ll_{\rho_*,r,C}\exp\bigl(dU-\pi e^{2H}+O(\log(2+U)+H)\bigr). \tag{X5}
$$

On each side this follows by substituting $z=e^{2|v|}$ in the Gaussian-theta envelope with its polynomial factors. Since $e^{2H}=CV$ and $U=V+O(\log V)$, the tails tend to zero for $d<\pi C$. Applying Cauchy–Schwarz with the fixed $\|P_0\|_2$ yields $\int_{\log X}^{\log Y} f_\beta(w)_\pm^2\,dw\gg_{\rho_*,r}1$. Also, the retained weighted $L^1$ lower bound and $\|P_0\|_1<\infty$ give a point in the interval with $E_r(x)_\pm\gg_{\rho_*,r}x^\beta$, separately for each sign. Changing variables back gives

$$
J_\pm(X,Y)\gg_{\rho_*,r}Y^{2\beta-2}\qquad(d<\pi C). \tag{X6}
$$

If RH fails, choose fixed zeros with $\beta>1/2$ as close to $\Theta$ as desired subject to $d<\pi C$. For each fixed zero take the lower limit in $X$ first. Since $\log Y/\log X\to1$, (X6) proves the lower rate in (O1) on the short windows. Equation (O4) supplies the upper rate. Under RH the local bounds from (O2)–(O3) below give $J_\pm(X,Y)\asymp_r X^{-1}$ because $\log(Y/X)\to\infty$.

### A Gaussian proof for power windows

Fix $0<d<\min(1,\eta)$, $a=1+d/2$ and $h=d/8$. Let $G_U(u)=(4\pi hU)^{-1/2}e^{-(u-aU)^2/(4hU)}$, and let $M_t(U)=\int_{\mathbb R}f(u)G_U(u)e^{-itu}\,du$. In the Guinand–Weil formula (4) use physical test

$$
F(y)=\int_0^L e^{v/2}G_U(y-v)e^{-it(y-v)}\,dv.
$$

The atom at $y=\log p$ integrates over the starts $u\in[y-L,y)$, up to endpoints of measure zero. Thus the forward ordinary-prime term minus $\int e^{y/2}F(y)\,dy$ equals $M_t(U)$. The continuous term is exactly the forward pole, since $\int_0^L e^v\,dv=r-1$. Put $w_\rho=\rho-1/2$ and $K(w)=(r^{1/2+w}-1)/(1/2+w)$ with its removable value. The transform at the zero is $K(w_\rho)e^{U[a(w_\rho-it)+h(w_\rho-it)^2]}$. Therefore uniformly on compact real $t$ intervals,

$$
M_t(U)=-\sum_\rho m_\rho K(w_\rho)e^{U[a(w_\rho-it)+h(w_\rho-it)^2]}+O_{r,d,I}(1). \tag{O5}
$$

The Gaussian test is admissible by the cutoff argument following (4), also after integration over the bounded $v$ interval. On the real spectral axis the extra factor $K(iv)$ is bounded and the Gaussian is centered at $t$, giving an archimedean bound $O_{r,d,I}(U^{-1/2})$. The opposite pole decays since $-a/2+h/4<0$. In a reflected log shell with $y=-s$ the Gaussian at $y-v$ is bounded by a constant times $U^{-1/2}e^{-a^2U/(4h)-as/(2h)-s^2/(4hU)}$ for $0\le v\le L$. Since $a>h$ this dominates the shell mass $O((1+s)e^{s/2})$. Higher forward powers have finite coefficient mass. Forward squares are $O_r(1)$ by the bounded discrepancy in their cumulative mass and the $L^1$ bound on each shifted Gaussian derivative. These estimates justify the stated residual. Each $K(w_\rho)$ is nonzero because $|r^\rho|>1$.

Suppose $\Delta>0$ and write $b=a\Delta+h\Delta^2$. For any sufficiently small fixed $\epsilon>0$, choose a zero whose peak rate exceeds $b-\epsilon/4$. The real rates in (O5) are $a\delta+h\delta^2-h(t-\gamma)^2$. On a compact neighborhood of the chosen ordinate only finitely many can compete near the positive maximum. At different ordinates equal rates occur only at isolated crossings, and at one ordinate $a\delta+h\delta^2$ is strictly increasing for $|\delta|<1/2$. Choose a fixed $t$ away from the crossings, with a unique leading zero of rate greater than $b-\epsilon/2$. Absolute summability at $U=1$ bounds the remaining trace by the fixed exponential gap. Hence $|M_t(U)|\ge e^{(b-\epsilon)U}$ for all sufficiently large $U$. The unmodulated trace has $|M_0(U)|\ll 1+e^{(b-h\gamma_0^2)U}$, where $\gamma_0=\min_\rho|\Im\rho|>0$. This uses discreteness and the absence of real zeros, which follows from the alternating eta series. Then $\int G_U|f|\ge |M_t(U)|$, whereas $\int G_U f=M_0(U)$. Adding and subtracting shows that for both signs $\int G_U f_\pm\ge\tfrac14 e^{(b-\epsilon)U}$ at sufficiently large $U$ if $\epsilon<\min(b,h\gamma_0^2)$. This is the step that gives a lower rate for deficits as well as excesses.

Completing the square in (O4) centers the positive envelope of $G_U|f|$ at $(a+2h\Delta)U$ with overall factor $e^{bU}$ and polynomial factors. The center is separated from the two endpoints of $[U,(1+d)U]$ by fixed positive multiples of $U$. The omitted mass is $O_{r,d}(e^{(b-c_d)U})$ for some $c_d>0$. Taking $\epsilon<c_d$ gives the same lower exponential rate on the retained interval. Cauchy–Schwarz yields

$$
\left(\int_U^{(1+d)U}G_U f_\pm\,du\right)^2
\le J_\pm(X,X^{1+\eta})e^{(1+d)U}(8\pi hU)^{-1/2}.
$$

At fixed $d$ send $\epsilon\downarrow0$ after taking the lower limit in $U$, and then send $d\downarrow0$. This proves the matching lower rate $2\Delta-1$ for $\Delta>0$, including an unattained supremum at one.

### All-zero expansion and the edge profile

For a finite sum of $m_\rho C_\rho e^{(\Re\rho-\Theta+i\Im\rho)u}$ on $[V,V+1]$, $V\ge0$, translate by $V$ and majorize the indicator of $[0,1]$ by a fixed smooth nonnegative compactly supported function. Each translated coefficient is bounded by $m_\rho|C_\rho|$. Two integrations by parts in the squared integral bound its frequency kernel by $O((1+|\Im\rho-\Im\rho'|)^{-2})$ uniformly, because the real exponents lie in $[-1,0]$ and the support is compact. Let $b_j$ be the sum of absolute coefficients in $[j,j+1)$. The unit-interval zero count gives $b_j\ll_r\log(2+|j|)/(1+|j|)$. Summing the kernel on cells and using Cauchy–Schwarz on each cell difference bounds the squared norm by $O(\sum_j b_j^2)$. For terms with $|\Im\rho|>T$ this is $O_r(\log^2(2+T)/(1+T))$, uniformly in $V\ge0$. For the top-line terms the same bound holds for all real $V$ because their real exponents vanish. For fixed $T$ the finitely many subedge terms tend to zero in $S^2(U)$ as $U\to\infty$. Sending $T\to\infty$ then removes the subedge tail without a uniform gap in real parts.

Use the symmetric-height explicit formula for the half-weighted $\psi(e^u)$ and take the difference at $u+\log r$ and $u$ at the same heights. The constant cancels and the trivial-zero term after division by $e^{\Theta u}$ is $O_r(e^{-(2+\Theta)u})$ for $u\ge1$. The coefficient is $-m_\rho C_\rho$. The preceding uniform local $L^2$ estimate identifies the sum with that explicit formula almost everywhere, since the classical symmetric sums converge at continuity points and local $L^2$ convergence has an almost-everywhere convergent subsequence on each compact interval. The difference from $\psi$ to $\vartheta$ subtracts the square increment $(\sqrt r-1)e^{u/2}+o_r(e^{u/2})$ by the prime number theorem. Higher powers cost $O_r((1+u)e^{u/3})$. This proves (O2). All endpoint conventions affect only countably many $u$. Under RH the subedge sum is empty, and the remainder $g-\mathcal P$ is essentially uniformly $o_r(1)$ on the late half-line. [5, Chapter 12]

At an attained edge above $1/2$, $\mathcal P$ has mean zero and a nonzero Fourier–Bohr coefficient at each top ordinate. These means are uniform in the translate, first for a trigonometric polynomial by direct integration and then for $\mathcal P$ by the uniform local $L^2$ bound. If either sign vanished almost everywhere, the absolute mean at any frequency would be bounded by the absolute mean at frequency zero. This contradicts the nonzero coefficient. Under RH the square bias is negative, so use Littlewood's oscillation of $D(x)/\sqrt x$ in both signs, with $D(x)=\vartheta(x)-x$. The classical result for $\psi(x)-x$ implies this by the $O(\sqrt x)$ bound for prime powers above the first. Telescope $D(x)$ through $x/r,x/r^2,\ldots$ down to a fixed bounded interval. After division by $\sqrt x$, the increments are $r^{-j/2}g(\log(x/r^j))$ plus a bounded-endpoint term of size $O_r(x^{-1/2})$. An eventual bound on either side for $g$ would therefore give the same kind of bound for $D(x)/\sqrt x$. Both signs occur with arbitrarily large magnitude at arbitrarily late starts. Right continuity and the essentially uniform RH error in (O2) give a positive local $L^2$ mass for each sign of $\mathcal P$. [5, Theorem 15.11], [9]

Trigonometric polynomials have relatively dense approximate periods by compactness of the finite frequency torus. Translation invariance of $S^2$ transfers these periods to $\mathcal P$. Since $z\mapsto z_\pm$ is 1-Lipschitz, take a unit interval of positive mass for each sign and transfer it to within a fixed distance of every start by such a period. This gives $H,m>0$ with $\int_V^{V+H}\mathcal P(u)_\pm^2\,du\ge m$ for every real $V$ and both signs whenever the edge is attained.

For $\alpha>0$, put $L_X=\log(Y/X)$ and change variables to obtain $X^\alpha J_\pm(X,Y)=\int_0^{L_X}e^{-\alpha v}g(U+v)_\pm^2\,dv$. On each late unit cell the $L^1$ difference of signed squares of $g$ and $\mathcal P$ is $O_r(\|g-\mathcal P\|_{S^2(U)})$ by Cauchy–Schwarz and the Lipschitz bound. Geometric summation and the tail past $L_X$ give the error $O_{r,\alpha}(\|g-\mathcal P\|_{S^2(U)}+e^{-\alpha L_X})$ in (O3). The profile is Bohr almost periodic because signed squares of the trigonometric approximants converge in uniform local $L^1$. On the compact range of each approximant, a real polynomial uniformly approximates the signed square. The exponential integration maps those trigonometric polynomials to trigonometric polynomials and the local $L^1$ errors to uniform errors. At an attained edge the mass bound gives $\mathcal B_\pm\ge m e^{-\alpha H}$, and local $L^2$ boundedness gives the upper bound. At an unattained edge below one the defining sum and bias in (O2) vanish. At $\Theta=1$ the zero-free line and the classical PNT error give $g(u)=O_r(e^{-c\sqrt u})$ and $J_\pm(X,Y)\ll_r\int_U^\infty e^{-2c\sqrt u}\,du=o(1)$. The signed mass lower bound and geometric summation prove the RH conclusion for every diverging ratio. Off RH, (O1) gives $XJ_\pm(X,Y)=X^{2\Theta-1+o(1)}$ on those ranges, which proves the subsequence equivalences.

### Unsmoothed ordinary-prime mean square and its dyadic constant

For $L_X=\log(Y/X)>0$ put

$$
M_r(X,Y)=\frac{1}{L_X}\int_X^Y E_r(x)^2\,\frac{dx}{x^2}. \tag{O6}
$$

Thus the denominator on the short window is $\log(C\log X)$ and on the power window it is $\eta\log X$. We use $M_2(X,Y)$ for $r=2$. The only primes entering it are in $(X,2Y]$, with $\log p$ weights. If RH fails, the limit of $\log M_r(X,Y)/\log X$ is $2\Theta-1$ on the short window and $(1+\eta)(2\Theta-1)$ on the power window. The same limits hold with either signed square as integrand. For any diverging ratio $Y=XL(X)$ with $\log L(X)=o(\log X)$, the same short-window exponent $2\Theta-1$ holds. The lower bound follows by $x^{-2}\ge Xx^{-3}$ and (O1), since $L_X$ has zero logarithmic exponent. The pointwise upper bound uses $\log Y=(1+o(1))\log X$ in this case. On the power window choose $Z=X^{1+\eta-b}$ for $0<b<\eta$ and use the signed result on $[Z,Y]$ with power parameter $b/(1+\eta-b)$. There $x^{-2}\ge Zx^{-3}$, giving a lower bound $ZJ_\pm(Z,Y)/(\eta\log X)$. Take the lower limit and then $b\downarrow0$. The pointwise estimate (O4) bounds the averages above in both cases, with at most polynomial factors in $\log X$.

Under RH, (O6) is the average of $f(u)^2$ on $[\log X,\log Y]$. The local $L^2$ estimate (O2) lets us replace $f$ with $\mathcal P$ and then by a finite zero sum, with uniformly small mean-square errors. Indeed the averaging interval is covered by at most $1+\lceil L_X\rceil$ unit cells, and Cauchy–Schwarz bounds the change of the squared norm by a bounded norm times the norm of the error. For a fixed finite sum the distinct-frequency cross terms vanish as the averaging length increases, uniformly in the starting point. Passing to the full sum gives

$$
\lim_{X\to\infty} M_r(X,Y)=(\sqrt r-1)^2+\sum_\gamma m_\gamma^2\lvert K(i\gamma)\rvert^2. \tag{O7}
$$

Here $K$ is from (O5), and the sum uses distinct signed ordinates. On RH the argument applies whenever $L_X\to\infty$. Consequently the simplicity criterion below applies both to power windows and to diverging ratios with $\log L(X)=o(\log X)$. This is the Parseval mean-square step for the local $L^2$ limit. [10, Theorem 1.14]

For $1<r\le2$, set

$$
B_r=(\sqrt r-1)^2+2r\log\frac{r+1}{2}-(r-1)\bigl(\gamma_{\mathrm E}+\log\pi+\log(1-r^{-2})\bigr). \tag{O8}
$$

The RH limit in (O7) is $B_r+\sum_\gamma m_\gamma(m_\gamma-1)\lvert K(i\gamma)\rvert^2$. In particular, for the dyadic statistic

$$
B_2=(\sqrt2-1)^2+\log\frac{27}{4\pi}-\gamma_{\mathrm E}=0.359169829387315322997954578\ldots . \tag{O9}
$$

On each of these averaging ranges the lower inequality $\liminf_{X\to\infty}M_2(X,Y)\ge B_2$ holds unconditionally. Off RH the lower limit is infinite by the positive growth rate. Under RH each multiple zero contributes a strictly positive excess since $\lvert r^{1/2+i\gamma}-1\rvert\ge\sqrt r-1$. Thus the reverse inequality $\liminf M_2(X,Y)\le B_2$ is equivalent to RH and simplicity of all nontrivial zeros. It remains open. The constant in (O9) pertains to the unsmoothed ordinary-prime statistic. The fixed Gaussian window has the separate constant $B$ of (W2).

To derive (O8), take the autocorrelation $C_r(v)=(re^{-|v|/2}-e^{|v|/2}){\bf1}_{|v|\le\log r}$ of $e^{v/2}{\bf1}_{[0,\log r]}(v)$. Its transform is $H_r(t)=K(it)K(-it)$ with physical test $C_r$ in (4). At $r<2$, smooth $C_r$ by compact even approximate identities supported within the margin $\log(2/r)$. All prime-power terms vanish. The bound $H_r(t)\ll(1+|\Re t|^2)^{-1}$ in the closed strip $|\Im t|\le1/2$, uniform near $r=2$, gives dominated convergence for the zero and gamma integrals, first removing the smoothing and then taking $r\uparrow2$. The endpoint itself has $C_2(\log2)=0$. The two poles contribute $2H_r(i/2)=2(r-1)\log r$. Equation (4) gives the remaining term

$$
-(\gamma_{\mathrm E}+\log\pi)(r-1)+
\int_0^\infty\frac{(r-1)e^{-y}-e^{-y/4}C_r(y/2)}{1-e^{-y}}\,dy .
$$

This uses Fourier inversion and the digamma integral from Section 3. The bound on $H_r$ and $1-\cos(yt/2)=O(\min(1,y^2t^2))$ justify absolute Fubini near zero. For $y\le2\log r$ the integrand simplifies to $1-re^{-y/2}/(1+e^{-y/2})$, with integral $2\log r+2r\log((1+1/r)/2)$. The tail contributes $-(r-1)\log(1-r^{-2})$. Adding the poles and the square bias gives (O8). The explicit formula here sums over full complex zeros with their multiplicities. Under RH its test values give the part linear in $m_\gamma$ of (O7).

For the exact finite pair computation put $l_p=\max(X,p/r)$, $u_p=\min(Y,p)$, $l_{pq}=\max(l_p,l_q)$ and $u_{pq}=\min(u_p,u_q)$. Integrating the indicator of each clipped prime window, and each product of two indicators, gives

$$
\begin{aligned}
L_X M_r(X,Y)={}&\sum_{p,q}\log p\log q\,[l_{pq}^{-1}-u_{pq}^{-1}]_+\\
 &-2(r-1)\sum_p\log p\,[\log(u_p/l_p)]_+ +(r-1)^2(Y-X).\tag{O10}
\end{aligned}
$$

Here $X<p,q\le rY$ are ordinary primes and pairs are ordered, including the diagonal. A prime is active on $p/r\le x<p$. Empty or singleton clipped intervals contribute zero. The independent finite replay computes (O10) and directly integrates the squared error on intervals between breakpoints at $p$ and $p/2$ for seven rational $X$ at $r=2,\eta=1$. It also encloses $B_2$ using (O9) and an integrated von Mangoldt formula. The audit in the supplement gives that second derivation.

### Explicit lower bounds for each signed dyadic mean square

Let $M_\pm(X,Y)$ be (O6) with $r=2$ and integrand $E_2(x)_\pm^2$. For every diverging ratio $Y=XL(X)$ with $\log L(X)=o(\log X)$, or for $Y=X^{1+\eta}$ with fixed $\eta>0$, all sufficiently large real $X$ satisfy

$$
M_+(X,Y)>0.00158410729,\qquad M_-(X,Y)>0.27149927. \tag{O11}
$$

These inequalities are unconditional and the onset is asymptotic. Off RH both statistics diverge by the signed growth rate following (O6). To prove the inequalities under RH, take the positive zeros with indices $1,2,3,4,5,7,10$. At each selected ordinate $\gamma_j$ put $w_j=|K(i\gamma_j)|$, $d_j=-K(i\gamma_j)/w_j$ and $b_j(u)=\Re(d_j e^{i\gamma_j u})$. Use the nonnegative trigonometric products

$$
T_+(u)=\prod_j(1+b_j(u)),\qquad T_-(u)=\prod_j(1-a_j b_j(u)),\qquad
(a_j)=\tfrac1{1000}(655,330,222,237,221,193,158).
$$

The factor phases satisfy $|d_j|=1$, and every amplitude is in $[0,1]$. The Arb certificate counts all 221 positive zero copies through 430 and encloses 221 distinct ordinates on the line below that height. This also proves simplicity there. It checks that $2\sum_j\gamma_j<430$ and that all $5^7-1$ nonzero frequency combinations with coefficients in $\{-2,-1,0,1,2\}$ have absolute height greater than $0.0008968$. It also checks that the absolute heights of combinations with coefficients in $\{-1,0,1\}$ and at least two nonzero entries are more than $0.0017781$ from every enumerated positive ordinate. Larger ordinates cannot match any such frequency. Conjugation accounts for negative ordinates.

Use brackets for the average over $[\log X,\log Y]$ with denominator $L_X$. On all the stated ranges $L_X\to\infty$. With $c=\sqrt2-1$, the RH expansion (O2) has constant $-c$ and coefficient $w_jd_j$ at each selected positive frequency, with its conjugate at the negative one. To evaluate $\langle fT_\pm\rangle$, truncate that expansion using the uniform local $L^2$ bound. The averaging interval is covered by unit cells and the error is controlled by the local $L^2$ tail times a fixed bound for $T_\pm$. In a finite truncation the averages of every nonzero frequency tend to zero. Only the single selected frequencies and the constant term survive by the certified exclusions. The same exclusions leave only the constant parts of the individual squared factors in the averages of $T_\pm^2$. Hence

$$
\begin{aligned}
\lim\langle fT_+\rangle&=\sum_j w_j-c,&\lim\langle T_+^2\rangle&=(3/2)^7,\\
\lim\langle -fT_-\rangle&=c+\sum_j a_jw_j,&\lim\langle T_-^2\rangle&=\prod_j(1+a_j^2/2).
\end{aligned}
$$

Both signed first limits are positive. By nonnegativity of the products, $\langle f_+T_+\rangle\ge\langle fT_+\rangle$ and $\langle f_-T_-\rangle\ge\langle -fT_-\rangle$. Cauchy–Schwarz bounds the respective lower limits of $M_+$ and $M_-$ below by the squares of those positive first limits divided by the corresponding limits of $\langle T_\pm^2\rangle$. The two quotients are enclosed near $0.00158410729361242941495$ and $0.27149927607666476050$, strictly above the decimals in (O11). The negative bound also exceeds $c^2$.

## 1. Gaussian prime sums and variances

Write a distinct nontrivial zero as $\rho=1/2+\delta_\rho+i\gamma_\rho$, with multiplicity $m_\rho$, and let $w_\rho=\rho-1/2$. Set $A=\Delta+\Delta^2$ and $[x]_+=\max(x,0)$. All logarithms are natural. For $0<h\le1$ and integer $n\ge1$, define

$$
G_{h,n}(y)=\frac{e^{-(y-n)^2/(4hn)}}{\sqrt{4\pi hn}},\qquad
c_\pm(h)=1+h\pm\sqrt{h(2+h)},\qquad
\mathcal P_h(n)=\{p\text{ prime}:e^{c_-(h)n}\le p\le e^{c_+(h)n}\}.
$$

In particular $c_-(h)c_+(h)=1$ and $c_-(h)>0$. Put $G_n=G_{1,n}$, $J_n=[(2-\sqrt3)n,(2+\sqrt3)n]$ and $a_{n,p}=(\log p)G_n(\log p)/\sqrt p$ for $p\in\mathcal P_1(n)$, with $a_{n,p}=0$ otherwise. Use the finite prime measure and its continuous centering on the same window,

$$
d\mathsf P_n(y)=\sum_p a_{n,p}\,\delta_{\log p}(dy),\qquad
d\mathsf D_n(y)=d_n(y)\,dy,\quad d_n(y)={\bf1}_{J_n}(y)e^{y/2}G_n(y),\qquad
\mu_n=\mathsf P_n-\mathsf D_n.
$$

**Theorem 1 (one fixed window).** Let $k(v)=e^{-v}{\bf1}_{[0,1/2]}(v)$, and put

$$
V_n=\int_{\mathbb R}\left|\int k(y-u)\,d\mu_n(y)\right|^2 du.
\qquad
\lim_{n\to\infty}\frac{\log(1+V_n)}{2n}=A. \tag{W1}
$$

The inner integral uses the ordinary primes and the centering on $[e^u,e^{u+1/2}]$ intersected with the finite window. Put

$$
\begin{aligned}
W(t)&=\frac{1-2e^{-1/2}\cos(t/2)+e^{-1}}{2\pi(1+t^2)},\\
C(v)&=\tfrac12(e^{-|v|}-e^{|v|-1}){\bf1}_{[-1/2,1/2]}(v),\\
B&=\frac{W(0)}4+2W(i/2)+\frac1{2\pi}\left\{-(\gamma_{\mathrm E}+\log\pi)C(0)
  +\int_0^\infty\frac{e^{-x}C(0)-e^{-x/4}C(x/2)}{1-e^{-x}}\,dx\right\}.
\end{aligned} \tag{W2}
$$

Here $\gamma_{\mathrm E}$ is Euler's constant and the singularities of $W$ at $\pm i$ are removable. Under RH, write $m_\gamma$ for the multiplicity at $1/2+i\gamma$, using each distinct signed ordinate once. Then

$$
\lim_{n\to\infty}\sqrt{\frac{2n}{\pi}}V_n
=\frac{W(0)}4+\sum_\gamma m_\gamma^2W(\gamma)
=B+\sum_\gamma m_\gamma(m_\gamma-1)W(\gamma). \tag{W3}
$$

The series are absolutely convergent. The excess over $B$ is nonnegative, and a multiple zero contributes strictly positively. Unconditionally, $\liminf_{n\to\infty}\sqrt{2n/\pi}V_n\ge B$. RH is equivalent to boundedness of $\sqrt{2n/\pi}V_n$ on some sequence of integers tending to infinity. RH together with simplicity of all nontrivial zeros is equivalent to convergence of that normalized variance to $B$ along some such sequence.

**Theorem 2 (varying unweighted windows).** For $0<\ell\le1$ put

$$
V_n(\ell)=\frac1\ell\int_{\mathbb R}|\mu_n([u,u+\ell])|^2,du,
$$

where the argument $\ell$ distinguishes this unweighted variance from $V_n$ in (W1). If $\log(1/\ell_n)=o(n)$ then $\log(1+V_n(\ell_n))/(2n)\to A$. This and (W1)–(W3), with their respective hypotheses, hold on each prescribed subsequence tending to infinity. For exponentially short widths the lower and upper bounds in Section 6 can differ.

**Theorem 3 (fixed-band energy and prime pairs).** For a fixed $I=[a,b]$ with $2\le a<b<\infty$, define

$$
\begin{aligned}
P_n(t)&=\sum_p a_{n,p}e^{-it\log p},\qquad E_n(I)=\int_a^b|P_n(t)|^2\,dt,\\
C_n(I)&=2\sqrt{\frac{2n}{\pi}}\sum_{p<q}a_{n,p}a_{n,q}
             \int_a^b\cos(t\log(q/p))\,dt.
\end{aligned}
$$

Then

$$
\lim_{n\to\infty}\frac{\log(1+E_n(I))}{2n}
=\left[\max_\rho\{\delta_\rho+\delta_\rho^2-\operatorname{dist}(\gamma_\rho,I)^2\}\right]_+ . \tag{1}
$$

If all zeros with ordinates in the closed interval $[a-1,b+1]$ lie on the critical line, define

$$
M(I)=\sum_{a<\gamma<b}m_\gamma^2+\frac12\sum_{\gamma\in\{a,b\}}m_\gamma^2,
$$

where sums are over distinct ordinates and $m_\gamma$ is the multiplicity of the zero on the line. Then

$$
\sqrt{\frac{2n}{\pi}}E_n(I)=M(I)+o(1),\qquad
C_n(I)=-\frac{(b-a)n}{2\pi}+M(I)+o(1). \tag{2}
$$

In particular the finite prime-pair sum satisfies $C_n([14,15])=-n/(2\pi)+1+o(1)$ unconditionally. For a continuous weight compactly supported in $(a,b)$, the normalized energy integral converges to the sum of the weight at the ordinates times $m_\gamma^2$. These are limits through positive integers, so they hold on every subsequence tending to infinity.

**Theorem 4 (unmodulated deficit on sparse strides).** Define

$$
D_h(n)=e^{(1/2+h/4)n}-\sum_{p\in\mathcal P_h(n)}\frac{\log p}{\sqrt p}G_{h,n}(\log p)-\frac12.
$$

Fix any sequence of positive integers $N_k\to\infty$. Put $H_h=\sqrt{1/(2h)+1/4}$ and let $Z_h$ count zeros with $|\gamma_\rho|\le H_h$, including both signs and multiplicities. For any fixed integer $B_h\ge\max(1,2Z_h)$,

$$
\lim_{k\to\infty}\max_{1\le j\le B_h}
\frac{\log(1+[D_h(jN_k)]_+)}{jN_k}
=\left[\max_\rho\{\delta_\rho+h(\delta_\rho^2-\gamma_\rho^2)\}\right]_+. \tag{3}
$$

The same limit holds with all primes in the deficit. The right side tends as $h\downarrow0$ to $\sup_\rho\Re\rho-1/2$. One can take $N_k=2^{2^k}$. The prime windows for successive blocks $\{jN_k:1\le j\le B_h\}$ are disjoint as soon as $N_{k+1}/N_k>B_h c_+(h)/c_-(h)$.

## 2. The common Gaussian explicit formula

Use $H(v)=\int_{\mathbb R}F(u)e^{ivu}\,du$. For $F(u)=G_{h,n}(u)e^{-itu}$ we have $H(v)=\exp(in(v-t)-hn(v-t)^2)$ and $H(w_\rho/i)=\exp(n[(w_\rho-it)+h(w_\rho-it)^2])$. The Guinand–Weil formula in this convention reads

$$
\begin{aligned}
\sum_\rho m_\rho H(w_\rho/i)
&=H(i/2)+H(-i/2)
 +\frac{1}{2\pi}\int_{\mathbb R}H(v)
       \bigl[\Re\psi(1/4+iv/2)-\log\pi\bigr] \,dv\\
&\quad-\sum_{p,r\ge1}\frac{\log p}{p^{r/2}}\bigl[F(r\log p)+F(-r\log p)\bigr].
\end{aligned} \tag{4}
$$

Here $\psi=\Gamma'/\Gamma$. The zero sum is unchanged by even symmetrization because the functional equation gives the multiset symmetry $w\mapsto-w$. The real-axis multiplier in the integral is even, the pole terms occur as a pair, and the arithmetic side already uses the sum of the two orientations. Thus the usual even-test formula applies to this complex test by linearity. The entire transform decays as a Gaussian in every fixed horizontal strip. The zero count $N(T)=O(T\log(2+T))$ together with $|\delta_\rho|<1/2$ gives absolute convergence. Absolute convergence on the prime side follows by bounding the mass of $\Lambda(m)/\sqrt m$ on $k\le\log m<k+1$ by $O((1+k)e^{k/2})$. The compact-test formula also suffices by multiplying $F$ by an even smooth cutoff equal to one on $[-A,A]$ and zero outside $[-2A,2A]$, obtained by rescaling a fixed cutoff. After multiplication by $e^{-u\Im v}$, the tests and their first two derivatives have uniformly bounded $L^1$ norms for $A\ge1$ and $|\Im v|\le1/2$. Two integrations by parts give an integrable bound $O((1+|\Re v|)^{-2})$ for the zero sum and the gamma integral. The Gaussian dominates the prime side, so the cutoff can tend to infinity in each term. The multiplier in (4) is $O(\log(2+|v|))$, so the integral is $O_{h,I}(n^{-1/2})$ uniformly for $t$ in a fixed compact interval $I$. For $t=0$ this includes the even cosine form of the integral. [11, 12, 13]

**Finite windows.** Chebyshev's bound $\vartheta(x)\ll x$ bounds the mass of $\log p/\sqrt p$ on $[v,v+1]$ in log coordinates by $O(e^{v/2})$ for $v\ge0$. The function $\phi_h(s)=s/2-(s-1)^2/(4h)$ has roots $c_-(h),c_+(h)$ and slopes $+\kappa_h,-\kappa_h$ there, where $\kappa_h=\sqrt{h(2+h)}/(2h)$. Partition each omitted tail into unit log intervals starting at the corresponding endpoint. In a shell whose near edge is $k$ units out, the maximum of the Gaussian is at that edge because $c_-<1<c_+$. Bounding the prime mass using the same edge costs at most a fixed factor $e^{1/2}$ by the preceding unit-interval estimate, including a partial shell at zero. By concavity, the combined exponent is at most $-\kappa_h k$. Summing gives an absolute omitted-prime error of $O_h(n^{-1/2})$, uniformly in real $t$ because the modulation has modulus one.

**Reflected terms and higher powers.** The reflected Gaussian on a unit log shell of index $k\ge0$ is at most $(4\pi hn)^{-1/2}e^{-n/(4h)}e^{-k/(2h)}e^{-k^2/(4hn)}$. The shell mass $O((1+k)e^{k/2})$ cancels the linear factor at worst when $h=1$. The remaining shell sum is $O_h(1+n)$. This bounds the full reflected contribution by $O_h(n^{-1/2})$. For forward powers of order at least three, the total mass $\sum_p\sum_{r\ge3}(\log p)/p^{r/2}$ converges by a geometric sum over $r$ and comparison with $\sum_{m\ge2}(\log m)/m^{3/2}$. Multiplying by the Gaussian supremum gives $O_h(n^{-1/2})$.

**Forward squares.** We use the classical prime number theorem in the form $\vartheta(x)=x+O(xe^{-c\sqrt{\log x}})$. For $j=1,2$, partial summation gives, for $y\ge1$,

$$
U_j(y)=\sum_{\log p\le y}\frac{(\log p)^j}{p}
 =\frac{y^j}{j}+K_j+O\bigl((1+y)^{j+1}e^{-c'\sqrt y}\bigr). \tag{5}
$$

Indeed, integrate $(\log x)^{j-1}/x$ against $d\vartheta(x)$. The boundary error at $e^y$ is $O((1+y)^{j-1}e^{-c\sqrt y})$. The integral error converges to a constant with a tail bounded by a polynomial in $1+y$ times $e^{-c'\sqrt y}$ after $x=e^v$. The estimate extends to left limits. The prime-square measure has cumulative mass $U_1(y/2)=y/2+C+R(y)$ on $y\ge0$, where $R$ is bounded and decays as $O(e^{-c''\sqrt y})$ at infinity, after reducing the constant in the exponent. At $t=0$, integration by parts against $G_{h,n}$ costs $O(\|G_{h,n}'\|_1+G_{h,n}(0))=O_h(n^{-1/2})$. Its constant-density part is $1/2+O_h(e^{-n/(4h)})$.

At $h=1$ and $t\in I$ with $a\ge2$, integrate the same remainder against $G_{1,n}(y)e^{-ity}$. For the derivative integral over $0\le y\le n/2$, the Gaussian and its derivative contribute $O_I((1+n)e^{-n/16})$ using boundedness of $R$. The boundary at zero is $O(G_{1,n}(0))$. On $y\ge n/2$, use the supremum $O(e^{-c'''\sqrt n})$ of $R$ and the bound $\|G_{1,n}'\|_1+b\|G_{1,n}\|_1=O_I(1)$. The constant-density integral on the full line is $e^{-int-nt^2}/2$ and the negative half-line costs $O(e^{-n/4})$. The resulting forward square contribution is $O_I(n^{-1/2})$. The exponential remainder in (5) matters here. A bounded remainder under modulation would yield only $O_I(1)$. [5, Chapter 6]

Substituting these estimates into (4) gives, with all traces absolutely convergent,

$$
\begin{aligned}
D_h(n)&=S_h(n)+O_h(n^{-1/2}), & S_h(n)&=\sum_\rho m_\rho e^{n(w_\rho+hw_\rho^2)},\\
P_n(t)&=-Z_n(t)+O_I(n^{-1/2}), & Z_n(t)&=\sum_\rho m_\rho e^{n[(w_\rho-it)+(w_\rho-it)^2]} \quad(t\in I).
\end{aligned} \tag{6}
$$

For the first formula, the unused pole has modulus $e^{(-1/2+h/4)n}$ and the square term contributes the subtraction of $1/2$ in $D_h$. For the second, the two pole values are $e^{n(3/4-t^2)}e^{-2int}$ and $e^{n(-1/4-t^2)}$. Both decay uniformly on $I$. The window estimates justify the all-prime version of the first formula as well.

**Centering uniformly at all frequencies.** We now use the Fourier convention $\widehat\mu_n(t)=\int e^{-ity}\,d\mu_n(y)$. Write

$$
Q_n(t)=\sum_p\frac{\log p}{p}G_n(2\log p)e^{-2it\log p}.
$$

In (4) the transform of the full density $e^{y/2}G_n(y)$ equals the positive pole $e^{n(3/4-t^2)-2int}$. Subtracting the density only on $J_n$ leaves its two omitted tails. The exponent $y/2-(y-n)^2/(4n)$ vanishes at the endpoints and by concavity decays outwards at least at rate $\sqrt3/2$. Its exponential has bounded tail integral on both sides, including negative $y$, before the normalizer $(4\pi n)^{-1/2}$. The omitted ordinary primes, reflected prime powers, higher powers, and negative pole have the absolute bounds already proved. The gamma integral has absolute bound

$$
\ll\int_{\mathbb R}\log(2+|v|)e^{-n(v-t)^2}\,dv\ll n^{-1/2}\log(2+|t|),
$$

where the second bound uses $\log(2+|t+s|)\le\log(2+|t|)+\log(2+|s|)$. Consequently, for every real $t$ with absolute implied constant,

$$
\widehat\mu_n(t)=-Z_n(t)-Q_n(t)+O(n^{-1/2}\log(2+|t|)),\qquad
|Q_n(t)|\le Q_n(0)=\tfrac12+O(n^{-1/2}). \tag{W4}
$$

The sign follows by solving (4) for the forward ordinary primes. The sharper estimate in the proof of (6) applies to $Q_n$ at every real $t$ if its derivative cost is kept explicitly. The bounded remainder in $U_1(y/2)$ on $y\le n/2$ costs at most a polynomial in $n$ times $(1+|t|)e^{-n/16}$. On $y\ge n/2$ the derivative costs $O(n^{-1/2}+|t|)$ against a remainder $O(e^{-c\sqrt n})$. Thus for some $c_1>0$,

$$
Q_n(t)=\tfrac12 e^{-int-nt^2}+O\bigl((1+|t|)e^{-c_1\sqrt n}\bigr). \tag{W5}
$$

This estimate retains the Gaussian at frequency zero from the continuous density of forward squares.

**Zero bounds and local dominance.** The zero count with multiplicity in a unit interval at height $v$ is $O(\log(2+|v|))$ by the local Riemann–von Mangoldt bound. Summing over unit cells around $t$ gives $\sum_\rho m_\rho e^{-n(t-\gamma_\rho)^2}\ll\log(2+|t|)$ for $n\ge1$. By the functional equation $\Delta\ge0$, and $x+x^2$ is strictly increasing on $(-1/2,1/2)$. It follows that

$$
|Z_n(t)|\ll e^{nA}\log(2+|t|). \tag{W6}
$$

On a fixed compact interval $I$ of positive length put $f_\rho(t)=\delta_\rho+\delta_\rho^2-(\gamma_\rho-t)^2$ and $F_I=\max_{\rho,t\in I}f_\rho(t)$. The maximum is attained since $\sup_I f_\rho\to-\infty$ at high ordinates. Moreover $\sum m_\rho e^{\sup_I f_\rho}<\infty$. If $F_I>0$ and $0<\varepsilon<F_I$, take an interior neighborhood where the maximum is above $F_I-\varepsilon$. Such points exist even when a maximum is attained at an endpoint. Only finitely many zeros have $\sup_I f_\rho\ge F_I-\varepsilon-1$. Rates at distinct ordinates have nonconstant affine differences, and rates at the same ordinate are strictly ordered for distinct zeros. Avoid their finitely many crossings. On a closed subinterval $J$ of positive length one zero $\rho_*$ leads above $F_I-\varepsilon$ with a uniform gap $g>0$ to all others. After division by $e^{nf_{\rho_*}(t)}$, the rest of the trace is bounded by

$$
e^{-(n-1)g}e^{-f_{\rho_*}(t)}\sum_{\rho\ne\rho_*}m_\rho e^{\sup_I f_\rho}.
$$

All copies of $\rho_*$ have the same phase. In particular $|Z_n(t)|\ge (m_{\rho_*}/2)e^{n(F_I-\varepsilon)}$ on $J$ for all sufficiently large $n$, and the same conclusion with a smaller constant holds after adding an error bounded on $J$. To find intervals arbitrarily close to rate $A>0$, choose a fixed zero with $\delta_\rho+\delta_\rho^2$ arbitrarily close to $A$ and a fixed interval containing its ordinate. This does not require the supremum $\Delta$ to be attained.

## 3. Proof of the single-window criterion

The inner integral in $V_n$ is the convolution of $\mu_n$ with $k(-\cdot)$. It is bounded and compactly supported in $u$. Plancherel, with inverse factor $1/(2\pi)$, gives

$$
V_n=\int_{\mathbb R}W(t)|\widehat\mu_n(t)|^2\,dt,
\qquad \widehat k(t)=\frac{1-e^{-(1+it)/2}}{1+it},\qquad W(t)=\frac{|\widehat k(t)|^2}{2\pi}.
$$

The autocorrelation $\int_{\mathbb R}k(s)k(s+v)\,ds$ is $C(v)$ in (W2). Fubini for the finite signed measure gives $V_n=\iint C(y-z)\,d\mu_n(y)d\mu_n(z)$, and Fourier inversion gives $C(v)=\int W(t)e^{itv},dt$. Thus prime pairs can contribute only when $|\log(p/q)|\le1/2$. On the real axis the numerator of $W$ is at least $(1-e^{-1/2})^2$, and $W(t)\ll(1+t^2)^{-1}$.

Equations (W4) and (W6) and the integrability of $\log^2(2+|t|)W(t)$ give the upper rate $A$ in (W1). For $A>0$, Section 2 gives a compact subinterval on which $|\widehat\mu_n|\gg e^{n(A-\varepsilon)}$ for arbitrarily small fixed $\varepsilon>0$, using boundedness of the residual on that interval. There $W$ has a positive minimum. Integration yields the lower rate $A$ through all integers. For $A=0$ the lower bound is immediate from $V_n\ge0$.

**Tightness on the whole ordinate axis.** Write $\|\cdot\|_W$ for the $L^2(W(t)\,dt)$ norm. For $|t|\le n^2$, (W5) bounds the square-replacement error in this norm by $O((1+n^2)e^{-c_1\sqrt n})$. For $|t|>n^2$ the uniform mass bound in (W4) and $\int_{|t|>n^2}W(t)\,dt=O(n^{-2})$ give $O(n^{-1})$ in norm. The remaining error in (W4) is $O(n^{-1/2})$ in norm. Hence

$$
\widehat\mu_n(t)=-Z_n(t)-\tfrac12e^{-int-nt^2}+O_{L^2(W(t)\,dt)}(n^{-1/2}). \tag{W7}
$$

Under RH the displayed peaks have envelope $U_n(t)=\sum_\lambda b_\lambda e^{-n(t-\lambda)^2}$, with $b_\gamma=m_\gamma$ at each distinct signed ordinate and $b_0=1/2$. There is no real nontrivial zeta zero since the positive alternating eta series divided by $1-2^{1-s}<0$ gives $\zeta(s)<0$ for $0<s<1$. For each integer $j$ the local zero count gives

$$
\sup_{[j,j+1]}U_n\ll\log(2+|j|),\qquad
\int_j^{j+1}U_n(t)\,dt\ll n^{-1/2}\log(2+|j|).
$$

For the integral, group ordinates in $[j+r,j+r+1)$ for integral $r$. Their distance to the first cell is at least $(|r|-1)_+$. Split the Gaussian exponent in half and integrate one half over the line to obtain $O(n^{-1/2}e^{-(|r|-1)_+^2/2})$ per copy. Multiplication of the two cell bounds shows that $\sqrt n\int_{j}^{j+1} W U_n^2\ll \log^2(2+|j|)/(1+j^2)$, a summable majorant independent of $n$. The peak sum therefore has norm $O(n^{-1/4})$, and (W7) changes its normalized squared norm by $O(n^{-1/4})$ using Cauchy–Schwarz. The majorant also gives uniform tightness of these normalized integrals at high ordinates.

On a fixed compact band with endpoints away from zero and the ordinates, truncate the peaks to centers within distance one of the band, with exponentially small error by the local count. For distinct centers $\lambda,\lambda'$ the absolute cross integral is at most $\|W\|_\infty\sqrt{\pi/(2n)}e^{-n(\lambda-\lambda')^2/2}$ before the coefficients. Each squared Gaussian scaled by $\sqrt{2n/\pi}$ is an approximate identity. A center inside the band contributes $b_\lambda^2W(\lambda)$. Taking the band to the whole line by tightness proves the first identity in (W3). Squared multiplicities in a unit interval sum to at most the square of its zero count, so the resulting series is absolutely convergent.

**Prime-free evaluation.** In (4) use spectral test $W(z)=(2\pi)^{-1}\int C(v)e^{-izv}\,dv$. It is even and entire, with $O((1+|\Re z|)^{-2})$ decay on each fixed horizontal strip by (W2). To use the smooth compact-test formula directly, convolve $C/(2\pi)$ with smooth even approximate identities supported in $[-r,r]$, $r<\log 2-1/2$. The transformed factors tend to one and are uniformly bounded on the relevant strips, so the zero and gamma integrals pass to the limit by domination. The test on each $\pm\log p^j$ vanishes for every smoothing, since the support ends before $\log 2$. The pole contribution is $2W(i/2)$. Under RH the zero sum is $\sum_\gamma m_\gamma W(\gamma)$. [14, Theorem 3.1]

For the gamma integral use $\psi(z)=-\gamma_{\mathrm E}+\int_0^\infty(e^{-x}-e^{-zx})/(1-e^{-x})\,dx$ for $\Re z>0$. For $0<x\le1$, separate the real numerator into $O(x)$ and $O(\min(2,x^2t^2))$ using $1-\cos(xt/2)$. The integral of the latter against $W(t)$ is $O(x)$ by splitting at $|t|=1/x$. For $x\ge1$ the absolute bound is an exponential. Thus Fubini applies and $\int W(t)\cos(xt/2)\,dt=C(x/2)$, including $\int W=C(0)$. Substitution into (4) gives $B-W(0)/4$ as the linear zero sum under RH. This proves the second identity in (W3), with the strictly positive weight on each repeated zero. When RH fails, (W1) implies divergence of the normalized variance along every sequence tending to infinity. Together these give both equivalences in Theorem 1.

For an elementary evaluation of the integral in (W2), put $q=e^{-1}$ and $a_*=e^{-1/4}$. Substitution $s=e^{-x/4}$ on $0<x<1$ gives $2\int_{a_*}^1H'(s)\,ds$, where

$$
H(s)=-q/s+\frac{q-1}{2}\left(\tfrac12\log(1+s^2)-\arctan s+\log(1+s)\right).
$$

Indeed the rational integrand after division by 2 is $((1-q)s^3-s^2+q/s^2)/(1-s^4)=H'(s)$ by partial fractions. For $x\ge1$, $C(x/2)=0$ and the integral is $-C(0)\log(1-q)$. Thus the full integral equals $2(H(1)-H(a_*))-C(0)\log(1-q)$.

## 4. Fixed bands and finite prime-pair cancellation

On $I$, use $f_\rho$ and $F_I$ from Section 2. Summability at $n=1$ gives $\sup_I|Z_n|\le e^{(n-1)F_I}\sum_\rho m_\rho e^{\sup_I f_\rho}$. Equation (6) gives the upper rate $[F_I]_+$ of (1), and the left side is nonnegative. If $F_I>0$, on the positive-length subinterval supplied by local dominance, $|P_n(t)|\gg e^{n(F_I-\varepsilon)}$ for every sufficiently large $n$. Integrating and letting $\varepsilon\downarrow0$ gives the matching lower rate. Maximization in $t$ replaces $(\gamma_\rho-t)^2$ by $\operatorname{dist}(\gamma_\rho,I)^2$.

For (2) assume the padded band hypothesis. Zeros outside the padding have $\sup_I f_\rho\le 3/4-1=-1/4$. Absolute summability at $n=1$ bounds their total by $O_I(e^{-(n-1)/4})$. Inside the padding the trace is a finite sum of $m_\gamma e^{in(\gamma-t)}e^{-n(\gamma-t)^2}$. For two distinct ordinates the integral of the product of their Gaussian envelopes is at most

$$
\sqrt{\frac{\pi}{2n}}\,e^{-n(\gamma-\gamma')^2/2}.
$$

The diagonal envelopes $e^{-2n(\gamma-t)^2}$, multiplied by $\sqrt{2n/\pi}$, have unit mass on the line. Integration on $I$ yields unit mass in the interior, half at each endpoint, and zero outside. The finite trace has $L^1(I)$ norm $O_I(n^{-1/2})$. If its error is uniformly $O_I(n^{-1/2})$, the mixed term in its squared integral is $O_I(n^{-1})$ by the $L^1$ bound and the squared error is $O_I(n^{-1})$ by compactness. Both tend to zero after multiplying by $\sqrt{2n/\pi}$. This proves the energy limit. Multiplying by a continuous weight supported in the interior gives the stated weighted limit by the same estimates and the Gaussian approximate identity.

The diagonal of the actual prime energy is computed using $U_2$ from (5). Set $L=(2-\sqrt3)n$ and $U=(2+\sqrt3)n$. Then

$$
\begin{aligned}
\sum_p a_{n,p}^2
 &=\frac{1}{4\pi n}\int_{[L,U]}e^{-(y-n)^2/(2n)}\,dU_2(y),\\
\sqrt{\frac{2n}{\pi}}\, (b-a)\sum_p a_{n,p}^2
 &=\frac{(b-a)n}{2\pi}+o(1). \tag{7}
\end{aligned}
$$

Indeed, the constant $K_2$ has zero Stieltjes derivative on this window. Integrate the remainder in (5) by parts, using the left limit at $L$ for its boundary value. Both endpoints are a distance $\gg n$ from $n$. The supremum of the remainder on $[L,U]$ is $O(e^{-c_1\sqrt n})$ with $c_1>0$, and the total variation of the Gaussian is at most 2. This error is $o(1)$ after normalization in (7). The integral of the remaining density $y$ is $n\sqrt{2\pi n}$ on the full real line. Restricting to $[L,U]$ changes it by an exponentially small quantity up to a polynomial in $n$. These bounds give the stated constant with an additive $o(1)$ error.

For $p<q$, the frequency kernel equals $(\sin(b\ell)-\sin(a\ell))/\ell$, where $\ell=\log(q/p)>0$. Expanding the finite square gives $\sqrt{2n/\pi}E_n(I)=\sqrt{2n/\pi}(b-a)\sum_p a_{n,p}^2+C_n(I)$. This and (7) give the prime-pair asymptotic in (2). On the band $[14,15]$, the closed padding is $[13,16]$. The supplement independently counts all 29 positive zeros with ordinate at most 100 and encloses 29 distinct critical-line zeros below 100. This certifies they are simple and exhaust the count with multiplicity. The first ordinate lies strictly between 14 and 15 and the second exceeds 16, giving $M([14,15])=1$. The published verification through $3\cdot10^{12}$ also supplies the critical-line hypothesis on the padding. [15, 16]

Compactness is used in all these energy limits. For a fixed $n$ with a nonempty prime window and $B\to\infty$, the same finite square expansion gives $E_n([2,B])=(B-2)\sum_p a_{n,p}^2+O_n(1)$ because the finitely many off-diagonal sine kernels are bounded. Thus that integral over the full half-line is infinite. The compact-band result also gives no uniform error for a band growing with $n$.

## 5. Power sums and the sparse-stride rate

Let a conjugation-invariant positive measure on the unit circle have mass $M>0$ and at most $d$ points of support. For an integer stride $N\ge1$, write $s_j=\sum_z m_z z^{jN}\in\mathbb R$. For $L\ge2d$,

$$
\max_{1\le j\le L}s_j\ge \frac{M}{L-1}\left(\frac{L+1}{d}-2\right). \tag{8}
$$

To prove this, push the measure forward by $z\mapsto z^N$ and combine coincident atoms. Their new masses $m_i$ satisfy $\sum_i m_i^2\ge M^2/d$. Write $t_j=1-j/(L+1)$. The nonnegative Fejér polynomial $F_L(z)=1+2\Re\sum_{j=1}^L t_jz^j$ has value $L+1$ at 1. Integration against the pushed measure, and then against its convolution with its reflection $z\mapsto\overline z$, gives respectively

$$
2\sum_{j=1}^L t_js_j\ge-M,\qquad
2\sum_{j=1}^L t_js_j^2\ge (L+1)\sum_i m_i^2-M^2.
$$

In the second inequality the diagonal contributes $(L+1)\sum_i m_i^2$ and all other terms of the Fejér integral are nonnegative. Put $E=\max_{1\le j\le L}s_j\le M$. For $s\in[-M,E]$, the chord bound is $s^2\le(E-M)s+ME$. Because $E-M\le0$ and $2\sum_j t_j=L$, it follows that $2\sum_j t_js_j^2\le M^2+(L-1)ME$. Combining proves (8). At $L=2d$ the bound is $M/[d(2d-1)]$. Strict positivity may first occur at $2d$. For equal masses on the $d$ roots of $z^d=-1$ with $N=1$, the sums before $2d$ are zero except $s_d=-M$, and $s_{2d}=M$.

To apply (8), put $b_\rho=e^{w_\rho+hw_\rho^2}$. Then $\sum_\rho m_\rho |b_\rho|<\infty$ and the moduli tend to zero with $|\gamma_\rho|$. Thus $R=\max_\rho|b_\rho|$ is attained and positive. Call the total multiplicity on the maximal circle $M$ and the number of distinct phases on that circle $d$. There is a fixed $0<r<R$ bounding the moduli strictly below $R$. For any integer $m\ge1$, the normalized nonmaximal contribution has absolute value at most

$$
\frac{1}{R}\sum_\rho m_\rho |b_\rho|\,(r/R)^{m-1}.
$$

Conjugation of zeros yields the measure required in (8), with phases $b_\rho/R$. If $R>1$, every maximal zero satisfies $0<\delta_\rho+h(\delta_\rho^2-\gamma_\rho^2)<1/2+h/4-h\gamma_\rho^2$. Hence $|\gamma_\rho|<H_h$ and $d\le Z_h$. One explicit choice of cap is $B_h=\lceil16V\log V\rceil$ with $V=\max(3,H_h)$, using the two-sided count bound $8V\log V$ from Corollary 1.2 of Hasanalizade, Shen and Wong. [17]

For every sufficiently large $N$, take $j\le2d$ from (8) and subtract the normalized nonmaximal contribution. This gives $S_h(jN)\ge R^{jN}M/[2d(2d-1)]$. Equation (6) gives the same lower exponential rate for the deficit. Absolute summability at $n=1$ gives $|S_h(n)|\le R^{n-1}\sum_\rho m_\rho|b_\rho|$ and hence the upper rate. If $R\le1$, the same bound gives bounded traces and a zero rate for the deficit. These estimates hold for every sufficiently large stride and give (3) for the specified sequences. For the disjointness assertion, the largest upper log endpoint in block $k$ is $c_+B_hN_k$ and the smallest lower endpoint in block $k+1$ is $c_-N_{k+1}$.

Let $\Delta=\sup_\rho \delta_\rho\ge0$ by the functional equation. The upper bound $\log R\le\Delta+h/4$ holds for every $h$. For each fixed zero, $\liminf_{h\downarrow0}\log R\ge\delta_\rho$. Taking the supremum over fixed zeros proves $\lim_{h\downarrow0}[\log R]_+=\Delta$, including the case where the supremum is approached only at heights tending to infinity. Each limit in $k$ is at fixed $h$, then $h$ tends to zero. As a finite-height consequence, if the zeros up to absolute ordinate $T>1/2$ lie on the line, (3) is zero for $0<h\le1$ with $h\ge 1/(2(T^2-1/4))$. The strict inequality for zeros above $T$ follows from $\delta_\rho<1/2$ and $|\gamma_\rho|>T$. For $T=3\cdot10^{12}$ this covers $h\ge 1/(18\cdot10^{24}-1/2)$ in the stated range. [16]

## 6. Varying widths and arithmetic bounds at growing heights

**Sliding windows.** The unweighted sliding convolution gives two exact representations for Theorem 2,

$$
V_n(\ell)=\int_{\mathbb R} W_\ell(t)|\widehat\mu_n(t)|^2dt
=\iint K_\ell(y-z)\,d\mu_n(y)d\mu_n(z),\quad
W_\ell(t)=\frac{\ell}{2\pi}\operatorname{sinc}^2(\ell t/2),\quad
K_\ell(v)=(1-|v|/\ell)_+. \tag{S1}
$$

Here $\operatorname{sinc}(s)=\sin(s)/s$ with value one at zero. The first identity is Plancherel for the indicator of $[-\ell,0]$ divided in squared norm by $\ell$. In particular $\int W_\ell=1$. The second follows because the length of start positions whose windows contain both $y$ and $z$ is $(\ell-|y-z|)_+$. A pair at distance exactly $\ell$ has zero weight. The physical integral has support in $[c_-(1)n-\ell,c_+(1)n]$, and changing endpoint inclusion alters it only at finitely many start positions.

Put $L=\log(1/\ell)$. Substituting $s=\ell t$ and using $\operatorname{sinc}^2(s/2)\ll(1+s^2)^{-1}$ yields $\int W_\ell(t)\log^2(2+|t|)\,dt\ll(1+L)^2$. The bounded square term in (W4) suffices here. The full residual relative to the trace has weighted squared norm $O(1+(1+L)^2/n)$, and (W6) yields $V_n(\ell)\ll e^{2nA}(1+L)^2$ with absolute implied constant. For $A>0$ and arbitrarily small $\varepsilon>0$, Section 2 gives a compact subinterval $J$ on which $|\widehat\mu_n|\gg e^{n(A-\varepsilon)}$. The map $s\mapsto\int_J\operatorname{sinc}^2(st/2)dt$ is continuous and strictly positive for $s\in[0,1]$, since its possible zeros in $t$ for $s>0$ are isolated and the value for $s=0$ is $|J|$. The positive minimum gives $V_n(\ell)\gg_J \ell e^{2n(A-\varepsilon)}$ uniformly for $0<\ell\le1$. The upper and lower bounds give Theorem 2, with nonnegativity covering the case $A=0$. For $\ell=e^{-\kappa n}$ and fixed $\kappa\ge0$, they give lower rate $(A-\kappa/2)_+$ and upper rate $A$.

**Short widths by integer spacing.** In the pair representation (S1) write $XY=\iint K_\ell(y-z)\,d\mathsf X_n(y)d\mathsf Y_n(z)$ for $X,Y\in\{P,D\}$. Then $V_n(\ell)=PP-PD-DP+DD$. There are at most $\lfloor p(e^\ell-1)\rfloor\ll\ell p$ integers to the right of $p$ within log distance $\ell$. In the finite window the log derivative of $y e^{-y/2}G_n(y)$ is $1/y-y/(2n)$ and is uniformly bounded for $n\ge1$. Thus each neighboring prime has $a_{n,q}\ll a_{n,p}$, and

$$
 PP\ll\sum_p a_{n,p}^2+\ell\sum_p p\,a_{n,p}^2,
 \qquad DD\le\ell\|d_n\|_2^2\ll \ell e^{3n/2}/\sqrt n. \tag{S2}
$$

The second inequality follows by Cauchy–Schwarz on density translates, $\int K_\ell=\ell$, and completion of the square. For the first prime sum (7) gives $\sum_p a_{n,p}^2\sim\sqrt n/(2\sqrt{2\pi})$. For the second use $\vartheta(x)\ll x$ to bound the mass of $(\log p)^2/p$ in unit log cells $[j,j+1)$ by $O(1+j)$. Incorporate the factor $p$ into the Gaussian exponent using

$$
y-(y-n)^2/(2n)=3n/2-(y-2n)^2/(2n).
$$

Then $\sum_p p a_{n,p}^2\ll n^{-1}e^{3n/2}\sum_{j\ge0}(1+j)e^{-\operatorname{dist}(2n,[j,j+1])^2/(2n)}\ll \sqrt n e^{3n/2}$. Since the cross terms $PD,DP$ are nonnegative and subtracted, these estimates yield $V_n(\ell)\ll\sqrt n(1+\ell e^{3n/2})$ directly from primes and the density. In particular,

$$
(A-\kappa/2)_+\le\liminf_{n\to\infty}\frac{\log(1+V_n(e^{-\kappa n}))}{2n}
\le\limsup_{n\to\infty}\frac{\log(1+V_n(e^{-\kappa n}))}{2n}
\le\min\{A,(3/4-\kappa/2)_+\}. \tag{S3}
$$

This gives rate zero for $\kappa\ge3/2$, including the boundary.

**Pair terms at the critical scale.** For fixed $0<\kappa<5/3$ and $\ell=\exp(-\kappa n+o(n))$, set $T_n=\ell e^{3n/2}/(2\sqrt{2\pi n})$ and $Q_n^{\rm diag}=\sum_p a_{n,p}^2$. For every $M>0$, each of $PP-Q_n^{\rm diag},PD,DP,DD$ equals $T_n(1+O_{\kappa,M}(n^{-M}))$. In particular, for fixed $\lambda>0$ and $\ell=\lambda n e^{-3n/2}$,

$$
\frac{PP-Q_n^{\rm diag}}{Q_n^{\rm diag}}=\lambda+O_{\lambda,M}(n^{-M}),\qquad
V_n(\ell)=\frac{\sqrt n}{2\sqrt{2\pi}}\left(1+O_{\lambda,M}(n^{-M})\right). \tag{S6}
$$

To prove this, let $d_*(y)=e^{y/2}G_n(y)$. Its square is $e^{3n/2}(4\pi n)^{-1}e^{-(y-2n)^2/(2n)}$ and $\ell\int d_*^2=T_n$. Cover the start positions near $2n$ by the union of complete dyadic log intervals contained in $[(2-\eta)n,(2+\eta)n]$, for small fixed $\eta>0$. Every window with such a start lies inside $J_n$ for large $n$. In any window with start outside this union, all participating arguments are at distance at least $\eta n-\log 2-\ell$ from $2n$. The prime-neighbor bound of (S2) gives an off-diagonal tail at most a constant times $\ell\sum p a_{n,p}^2$ restricted to this outer region. The mixed tail is bounded by $\ell\sum a_{n,p}d_*(\log p)$ there, using the bounded log derivative of $d_*$ on $J_n$. The density term is bounded by $\ell\int d_*^2$ over that region by Cauchy–Schwarz. Chebyshev's bound in log cells bounds the two prime sums by the same Gaussian-square tails with at most an extra factor $O(n)$. All four outer contributions are $O(T_ne^{-c_\kappa n})$.

Inside the union of dyadic intervals, let $P_\ell(u)$ and $D_\ell(u)$ be the prime and density masses of a single window. Write $w(y)=e^{-y/2}G_n(y)$, $x=e^u$, and $\xi=e^\ell-1$. Since $w'/w=-y/(2n)$, freezing the weight at $u$ gives

$$
D_\ell(u)=w(u)\xi x(1+O(\ell)),\qquad
|P_\ell(u)-D_\ell(u)|\ll w(u)\left(|\vartheta((1+\xi)x)-\vartheta(x)-\xi x|+\ell\xi x\right).
$$

For the prime error use the bounded relative weight variation times the positive unweighted prime mass, which is at most $\xi x$ plus the absolute prime error in parentheses. On each dyadic block $X\le x\le2X$, Saffari and Vaughan's Lemma 5 gives an integrated squared prime error $O_{\varepsilon,L}(\xi^2 X^3(\log X)^{-L})$ for each $L>0$ when $X^{-5/6+\varepsilon}<\xi\le1$. Their uniform Huxley density input is $C=12/5$ in the bound $T^{C(1-\sigma)}$ up to log powers. Here the range holds throughout a fixed exponential corridor about $\kappa$ by choosing $\eta,\varepsilon$ and a corridor half-width $\zeta>0$ with $\kappa+\zeta<(5/6-\varepsilon)(2-\eta)$. Using $du=dx/x$, $w(u)\asymp w(\log X)$ on each block, and $d_*(u)=xw(u)$ gives the squared window-error integral divided by $\ell$ of size $O_{\kappa,L}(T_nn^{-L})$ on the full union. [3, Lemma 5]

On that union the density term equals $T_n$ with exponentially small relative error. Cauchy–Schwarz bounds the mixed error upon replacing a prime mass by a density mass, and expanding $(D_\ell+(P_\ell-D_\ell))^2$ gives the same replacement for the prime square. Taking $L$ sufficiently large gives relative error $O_{\kappa,M}(n^{-M})$. The diagonal of the prime square restricted to these starts is at most $e^{-(2-\eta)n}\sum_p p a_{n,p}^2$, exponentially smaller than $T_n$ by (S2) and $\kappa+\zeta<2-\eta$. Removing that local diagonal and adding the outer estimates proves the four termwise formulas. Equation (7) gives $Q_n^{\rm diag}=\sqrt n/(2\sqrt{2\pi})$ with arbitrary relative inverse-power savings, by its PNT remainder and Gaussian tails. At the scale in (S6), $T_n=\lambda\sqrt n/(2\sqrt{2\pi})$. The two positive and two negative density-sized terms cancel to smaller order than the diagonal, proving (S6). For fixed $\kappa<3/2$ the termwise errors can be larger than the diagonal since $T_n$ is exponentially larger.

**Short widths by zero density.** For an additional upper bound, suppose the count with multiplicity of zeros of depth $\delta_\rho\ge d$ and $|\gamma_\rho|\le T$ is $O_d(T^{b_0(d)+o(1)})$ at each fixed $d>0$ in $[0,\Delta]$, for continuous $b_0:[0,\Delta]\to[0,1]$ with $b_0(0)=1$. For $\Delta=0$ the upper rate zero already follows from (S3). Weighted Cauchy–Schwarz with the unit-cell count gives

$$
 |Z_n(t)|^2\ll\log(2+|t|)\sum_\rho m_\rho e^{2n(\delta_\rho+\delta_\rho^2)}e^{-n(t-\gamma_\rho)^2}.
$$

Use $W_\ell(t)\ll\ell/(1+\ell^2t^2)$ and $s=t-\gamma_\rho$. The ratio $(1+\ell^2\gamma_\rho^2)/(1+\ell^2t^2)$ is $O(1+s^2)$, and the shifted logarithm is at most $\log(2+|\gamma_\rho|)+\log(2+|s|)$. Integration bounds the weighted energy by

$$
 \ll\frac{\ell}{\sqrt n}\sum_\rho\frac{m_\rho e^{2n(\delta_\rho+\delta_\rho^2)}\log(2+|\gamma_\rho|)}{1+\ell^2\gamma_\rho^2}.
$$

In the sum at depth at least $d$, the weighted count without the exponential peak factor is $O_{d,\eta}(\ell^{-b_0(d)-\eta}(1+L)^2)$ for sufficiently small fixed $\eta>0$. This follows by counting to $1/\ell$ and then on dyadic shells, whose denominator gives exponent 2. The depth-zero threshold uses the full count. Negative depths have peak rate at most zero. On each fixed strip $d\le\delta_\rho\le d'$ use the count at $d$ and the peak bound $d'+d'^2$. With $L=\kappa n$, the squared residual in (W4) costs $O(1+n)$. Take the limsup for a fixed finite partition, then send $\eta$ and the mesh to zero to obtain the upper rate

$$
\max_{0\le d\le\Delta}\{d+d^2-\tfrac\kappa2(1-b_0(d))\}. \tag{S4}
$$

For example $b_0(d)=3(1-\sigma)/(2-\sigma)$ for $\sigma=1/2+d\le3/4$, and $3(1-\sigma)/(3\sigma-1)$ for $\sigma\ge3/4$, follow from Ingham and Huxley. The formulas agree at $3/4$. A strict depth count can be applied at a slightly smaller fixed threshold and then continuity gives the non-strict bound with an arbitrarily small increase in the exponent. If $\Delta=1/2$, the depth $1/2$ count is zero and the expression uses the continuous endpoint. Bounds (S3) and (S4) leave a possible gap for general exponential widths. [4, equations (1.2)–(1.3)]

**Mean square at growing heights.** The Montgomery–Vaughan mean-value form of Hilbert's inequality for distinct frequencies $\log p$ gives

$$
\frac1T\int_T^{2T}|P_n(t)|^2dt=\sum_p a_{n,p}^2+O\left(\frac{\sqrt n e^{3n/2}}T\right). \tag{S5}
$$

Indeed the distance of $\log p$ to any other prime frequency is at least $1/(2p)$, since the nearest possible distinct integers have log distance at least $\log(1+1/p)$. The integrated off-diagonal is therefore $O(\sum_p p a_{n,p}^2)$, bounded as in (S2). In particular the diagonal dominates for $T/e^{3n/2}\to\infty$. For $E_n(t)=\int_t^{t+1}|P_n(v)|^2dv$ and fixed $\eta>0$, positivity, Fubini and (S5) give

$$
 |\{t\in[T,2T-1]:E_n(t)>e^{2\eta n}\}|\ll T\sqrt n e^{-2\eta n}(1+e^{3n/2}/T).
$$

For $T\ge2$ and $N_0\ge1$, the fraction in $[T,2T-1]$ violating at least one of $E_n(t)\le e^{2\eta n}$ for integers $N_0\le n\le(2/3)\log T$ is $O_\eta(\sqrt{N_0}e^{-2\eta N_0})$ by summing the geometrically decaying tail. This is an arithmetic estimate on the original coefficients and holds simultaneously over that range of $n$. [18]

For the opposite order of limits, put $L(t)=\lim_{n\to\infty}\log(1+E_n(t))/(2n)$ and $d(u)=(\sqrt{1+4u}-1)/2$. For $0<u<3/4$, (1) gives

$$
 |\{t\in[T,2T-1]:L(t)>u\}|
 \le (1+2\sqrt{3/4-u})\,N(1/2+d(u),2T+1),
$$

where $N(\sigma,X)$ counts positive ordinates up to $X$ of zeros with real part at least $\sigma$, with multiplicity. Indeed an exceptional band must lie within $\sqrt{3/4-u}$ of a zero of the indicated depth. The possible starts per zero occupy an interval of length at most $1+2\sqrt{3/4-u}$. Ingham's density bound for fixed $1/2<\sigma\le3/4$, and monotonicity above $3/4$, give a vanishing exceptional fraction as $T\to\infty$ for every $u>0$. This density conclusion begins with the limit at each fixed height. It leaves open the all-height bound in Section 7. [4, equation (1.2)]

## Physical localization of the Gaussian variance

Use $k$ from Theorem 1. The contribution to its finite variance from start positions $2n\le u\le (2+\varepsilon)n$ has raw exponential rate $2\Delta-1/4$ with normalization $1/(2n)$, for every fixed $0<\varepsilon\le1$. This rate can be negative. To prove it, start with the full ordinary-prime measure $\nu_{a,n}$, formed as in $\mu_n$ but with no physical cutoff and with $g_{a,n}(y)=(4\pi n)^{-1/2}e^{-(y-an)^2/(4n)}$ in place of $G_n(y)$. The Gaussian and Chebyshev shell estimates give finite total variation even with any fixed exponential tilt. Write $F_n(u)=\int k(y-u)d\nu_{1,n}(y)$ and $I_n(\theta)=\int e^{2\theta u}|F_n(u)|^2du$.

Completing the square gives $e^{\theta y}g_{1,n}(y)=e^{n(\theta+\theta^2)}g_{a,n}(y)$ with $a=1+2\theta$. Writing $e^{\theta u}=e^{\theta y}e^{-\theta(y-u)}$ replaces $k$ by $e^{-(1+\theta)v}{\bf1}_{[0,1/2]}(v)$. Its reflected convolution belongs to $L^2$ by finite total variation and the $L^2$ kernel bound. Plancherel gives

$$
I_n(\theta)=e^{2n(\theta+\theta^2)}\int_{\mathbb R}W_\theta(t)|\widehat\nu_{a,n}(t)|^2dt,
\qquad W_\theta(t)=\frac{|1-e^{-(1+\theta+it)/2}|^2}{2\pi((1+\theta)^2+t^2)}.
$$

For each fixed $\theta>-1/4$, $a>1/2$ and $W_\theta(t)\asymp_\theta(1+t^2)^{-1}$. In (4), full density centering subtracts the positive pole exactly. The negative pole has modulus $e^{n(1/4-a/2-t^2)}$. The reflected prime powers are bounded by a constant times $n^{-1/2}\sum_{j\ge0}(1+j)e^{j/2-(j+an)^2/(4n)}$. The exponent equals $n(1-2a)/4-(j-(1-a)n)^2/(4n)$, so the sum with its prefactor is $O_a(ne^{n(1-2a)/4})$. Higher forward powers cost $O(n^{-1/2})$ and the gamma term is $O(n^{-1/2}\log(2+|t|))$. The same square-mass argument as in (W4)–(W5) gives a uniformly bounded forward square term with leading value $e^{-iant-nt^2}/2$ and error $O_a((1+|t|)e^{-c_a\sqrt n})$.

Each zero contributes to the tilted trace with real rate $a\delta_\rho+\delta_\rho^2-(\gamma_\rho-t)^2$. The depth part is negative for negative depths, since $a>1/2$, and strictly increasing for nonnegative depths. Thus the unit-cell count gives an upper bound $O(e^{n(a\Delta+\Delta^2)}\log(2+|t|))$. If $\Delta>0$, the affine crossing argument from Section 2 gives a compact frequency interval with a unique leading zero of rate as close to $a\Delta+\Delta^2$ as desired. Only positive depths compete there, and the remaining error is bounded on that interval. If $\Delta=0$, use $|t|\le n^{-1/2}$. The zero trace is exponentially small there by the gap about frequency zero and the local count, while the forward-square term has modulus at least $1/(2e)-o(1)$. This gives a weighted squared norm $\gg_\theta n^{-1/2}$ before multiplying by the scalar tilt factor. Both cases give the raw moment rate

$$
L(\theta):=\lim_{n\to\infty}\frac{\log I_n(\theta)}{2n}=A+(1+2\Delta)\theta+\theta^2\qquad(\theta>-1/4). \tag{P1}
$$

Normalize $e^{2\theta u}|F_n(u)|^2du$ by $I_n(\theta)$ to obtain a probability measure. Under it, $u/n$ concentrates at $s=1+2\Delta+2\theta$. In fact for any $d>0$ and $0<b<d$ with $\theta-b>-1/4$, the probability of $|u/n-s|\ge d$ has upper exponential rate $b^2-bd<0$ at speed $2n$, by Markov's inequality applied with the two neighboring tilts $\theta\pm b$ and (P1). Let $E_n^{\rm shell}(\varepsilon)=\int_{2n}^{(2+\varepsilon)n}|F_n(u)|^2du$. For the upper bound use $\theta_2=1/2-\Delta\ge0$ to obtain $E_n^{\rm shell}\le e^{-4n\theta_2}I_n(\theta_2)$. For the lower bound take any $x\in(2,2+\varepsilon)$ with tilt $\theta_x=(x-1-2\Delta)/2>0$. For $[x-d,x+d]$ strictly inside the shell in scaled coordinates, the mass there is at least $I_n(\theta_x)e^{-2n\theta_x(x+d)}$ times a probability tending to one. Pass to the lower rate, then let $d\downarrow0$ and $x\downarrow2$. The common rate is

$$
\lim_{n\to\infty}\frac{\log E_n^{\rm shell}(\varepsilon)}{2n}
=L(\theta_2)-2\theta_2=2\Delta-\tfrac14. \tag{P2}
$$

For $0<\varepsilon\le1$ and $n\ge1$ each shell window $[u,u+1/2]$ lies inside $J_n$ since $3n+1/2\le(2+\sqrt3)n$. The full and finite measures agree on every such window. Thus (P2) is a statement about the physical shell of the original finite variance. At $Delta=0$ the negative rate applies to the raw squared integral without adding one.

## 7. Arithmetic conditions and task scope

The factorial–gcd inequality (G1) asks for $\log G_n<n^6(4\log n-1-\gamma_{\rm E})$ for all sufficiently large integers. A uniform upper bound on the normalized defect $C_n$ also suffices. The exact valuations and the floor asymptotic reduce either bound to one-sided control of a centered prime-power ramp at quartic sampling nodes. Both forms of the arithmetic upper bound remain open.

For the harmonics in (H1), the open upper bound is a median at most $X^{1/2+o(1)}$ on an unbounded sequence of starts. The signed pair criterion requires only a one-sided upper bound $\mathcal D_c(X)le X^{1+o(1)}$ along such a sequence for one fixed $c>0$.

For the fixed dyadic criterion the missing arithmetic input is boundedness of $XJ_0(X,2X)$ along a sequence tending to infinity at $r=2$. For the signed criterion on any diverging ratio, the logarithmic rate shows that $J_\pm(X,Y)\le X^{-1+o(1)}$ for one sign along such a sequence would prove RH. The open reverse bound $\liminf M_2(X,Y)\le B_2$ on the specified averaging ranges would give RH and simplicity.

For Theorem 1 the open arithmetic input for an independent proof of RH is an unconditional bound $V_n=O(n^{-1/2})$ along some sequence tending to infinity. At exponential scale it suffices to show $V_n=e^{o(n)}$ in the sense that $\log(1+V_n)=o(n)$ along such a sequence. To prove both RH and simplicity by the finer criterion, it suffices to prove $\liminf_{n\to\infty}\sqrt{2n/\pi}V_n\le B$. Indeed (W1) gives divergence off RH and (W3) gives a limit at least $B$ on RH with strict inequality in the presence of any multiple zero. The elementary short-width estimate in (S3) concerns the unweighted statistic at much smaller widths. The growing-height estimate (S5) concerns increasing frequency ranges. The Riemann hypothesis and the simplicity of all nontrivial zeta zeros remain open.

For any prescribed sequence $h_\ell\downarrow0$ in $(0,1]$, RH is equivalent to the rate in (3) being zero at every $h_\ell$. For a direct proof by the sparse construction, the missing estimate is the following one-sided lower bound for the ordinary-prime sum. For each such fixed $h$, for every $\varepsilon>0$, and for all sufficiently large $k$ and every $1\le j\le B_h$, with $n=jN_k$, one needs

$$
\sum_{p\in\mathcal P_h(n)}\frac{\log p}{\sqrt p}G_{h,n}(\log p)
 \ \ge\ e^{(1/2+h/4)n}-\frac12-e^{\varepsilon n}. \tag{9}
$$

This is equivalent to the vanishing in (3) with the stated quantifiers. An error of size $e^{(1/2+h/4)n-c_h\sqrt n}$ still has the leading exponential rate and cannot supply (9) for small $\varepsilon$. The use of the prime number theorem for the square, tail, and diagonal terms gives no such lower bound for the forward ordinary primes.

For the modulated construction, RH is equivalent to vanishing of the rate in (1) on every $[k,k+1]$, $k=2,3,\ldots$. If RH holds, every score is nonpositive. Conversely any zero with $\delta_\rho>0$ and $\gamma_\rho\ge2$ gives a positive score in a band containing its ordinate. Conjugation and the functional equation cover the other possible off-line zeros once the low ordinates have been accounted for. The real interval $(0,1)$ has no zeta zeros since $\zeta(s)=\eta(s)/(1-2^{1-s})<0$ there by the alternating series, and the independent count below 13 excludes any positive ordinate below 2. The missing bound on each fixed unit band is $E_n(I)\le e^{2\varepsilon n}$ for every $\varepsilon>0$ and all sufficiently large $n$ depending on $I,\varepsilon$. The diagonal estimate controls that part of the prime energy, while the signed off-diagonal sum on general bands requires additional arithmetic information.

Riemann hypothesis task statement v2 requires a proof covering all zeros or a rigorously established zero off the line for resolution and allows substantive partial results with a precise account of their scope. The partial results here include the factorial–gcd equivalence, its RH upper limit and off-RH counts, the harmonic exceptional count and prime-pair criterion, the fixed-block and signed ordinary-prime mean-square theorems and local edge profile, the single-window growth and multiplicity criteria, the fixed-band asymptotic for actual ordinary-prime pairs including $[14,15]$, the sparse-stride growth formula, and the varying-width and growing-height bounds. [19]

## 8. Relation to earlier work

Bhargava's removed factorials and Johnson's integer valuation formula give the algebraic setting of (G4). The $n^6,n^2$ specialization uses a truncation of the divisor identity for $\log(A!)$ and keeps the floor correction at the same scale as the critical-line oscillations. Saffari and Vaughan already give the relevant weighted fractional-part law for ordinary primes. The direct proof of (G6) is a reciprocal-phase application of classical zero density. Montgomery developed this circle of density estimates for Dirichlet $L$-functions. Here the ordinary zeta estimate suffices. [1] [2, Proposition 3.2] [3, Theorem 10] [20]

The converse to (G1) combines convex interpolation with Landau's principle for the Mellin transform of a nonnegative function. Alkan also uses convexity and discrete prime-counting tails in criteria for RH. The statistic here is the gcd of products of distinct elements, sampled at $n^4$ after clipping and flooring its prime-power valuations. The signed population estimate uses the bounded log support of the positive test from (D3) together with control of the interpolation error in both directions. At an attained edge the linear counts come directly from the almost periodic top line. [7] [21]

The fixed-dyadic criterion (D1) integrates the square of a fixed-ratio prime increment over starts in $[X,2X]$, using primes through $4X$. The harmonic criteria (H2)–(H3) use one interval $(X,Xe^h]$ at the same start and exploit its nonzero integer Fourier modes. Both use Ingham's density estimate to control the required cancellations. The fixed-block test uses a compact convolution and a differential operator to fit the prescribed support. The harmonic test fits a numerator to the zeros and takes the denominator poles from the selected Fourier modes. The resulting uniformity over subsets gives an exceptional count and a median criterion, in addition to a maximum criterion. For the signed pair sum the main term cancels mode by mode before squaring, and the remaining diagonal is of order $KXhU$. [4, equation (1.2)]

Littlewood's oscillation theorem gives pointwise sign changes of the cumulative error on a scale exceeding $\sqrt x$, and supplies both signs in the RH endpoint proof above. Cramér's theorem is a mean-square result for the cumulative von Mangoldt error under RH. Pintz studied effective pointwise lower bounds localized using an individual zero, and separately studied mean values of the cumulative error. Révész treats oscillation forced by a given zero for Beurling primes and places the problem in the line of work from Littlewood through Turán and Pintz. For zeros sufficiently far to the right and high in terms of $\eta$, Schlage-Puchta produces a point of large absolute cumulative error in every late $[X,X^{1+\eta}]$ using a modulated Gaussian in $\log x$ with parameter proportional to $\log X$. In (O1) the statistic measures two signed second moments of an ordinary-prime increment, with the weight $x^{-3}$ and the limit through every real starting point. Formula (O3) keeps the fixed-ratio coefficient of each edge zero and the constant bias from the omitted prime squares. Montgomery and Vorhauer obtain, under RH, both signs of the cumulative error $\psi(x)-x$ in every sufficiently late interval $[x,Cx]$ for a fixed $C$. Here (O1) and (O3) concern the signed second moments of an increment of the ordinary-prime error. [9, 22, 23, 24, 25, 26]

Pintz's mean-value method and the formulation of Johnston and Trudgian already use a Mellin factor that cancels other poles and leaves a selected zero. Their arithmetic application concerns an absolute mean of the cumulative error, and the factor includes Gaussian and rational smoothing. In (X1)–(X6), the classical positive $\xi$ kernel dominates its divided kernel. Its double-exponential decay permits the cutoff at log radius $\tfrac12\log(C\log X)$ and forces both signed energies for the ordinary-prime increment. The dyadic error already inherits global sign oscillation from Littlewood by the telescoping argument above. The short-window claim concerns both signed energies on every sufficiently late $[X,CX\log X]$ for each $C>0$. [27, 7]

The linear transfer in (4) is the classical Guinand–Weil explicit formula with a complex Gaussian test. Even symmetrization, the pole and gamma terms, the ordinary-prime and prime-power separation, and the Fourier transform of a Gaussian all use standard inputs. Weil's RH criterion tests positivity of the explicit-formula functional on autocorrelations of general test functions. In (1) and (3) the arithmetic conditions are growth bounds for two prescribed families of Gaussian prime sums. Lehman's Gaussian averaging in logarithmic prime-counting comparisons likewise uses a classical explicit formula and damps high zero ordinates. Here the unmodulated variance grows with $n$ and the center is at $n$ in log-prime coordinates, which makes each zero contribute an integer power of a fixed base. The modulated construction uses frequency-local Gaussian smoothing via the Fourier shift $v\mapsto v-t$. This centers the window at a prescribed frequency $t$ with width of order $n^{-1/2}$. Scanning that window over an interval and squaring produces the local masses in (2). [11, 12, 13, 28]

Turán's power-sum method and its applications to zeta zero detection supply the classical context for (8). Typical Turán bounds control a modulus over consecutive exponents. Here one needs a real positive value on bounded multiples of an arbitrary stride. Positivity of the weights and conjugation symmetry permit applying the Fejér kernel to both first and second moments after pushing forward by that stride. The roots of $z^d=-1$ show sharpness of the strict-positivity cutoff under those assumptions. Maynard and Pratt detect half-isolated zeros using short smoothed prime polynomials and a continuous-exponent power-sum step. The fixed-band argument here integrates over the frequency variable and works with the maximum of a finite set of competing rates on that band. The support and length of these prime sums grow with $n$ as specified in Section 1. [29, Chapter 5], [30], [31, Theorem 4 and Lemma 11]

Cramér bounds $\int_X^{2X}(\psi(x)-x)^2\,dx$ by $O(X^2)$ under RH. Brent, Platt and Trudgian bound its normalized limsup under RH and show the normalized integral has no limit. The Selberg integral, in additive and relative interval forms, measures short-interval differences of the prime-number-theorem error. Goldston and Montgomery relate asymptotics for such variances under RH to strong pair correlation at growing height and in specific ranges of short interval widths. The single-window Gaussian variance uses the fixed ratio $e^{1/2}$ and centers ordinary primes on a finite Gaussian log-prime cutoff. Integration over the logarithmic start yields an all-ordinate sum with a fixed weight as the frequency resolution tends to zero. Saffari and Vaughan bound the dyadic unsigned mean square of the ordinary-prime interval error for $1<r\le2$, with measure $dx$. Section 6 uses their relative-window estimate at the critical shrinking width. The signed statistic (O1) integrates against $dx/x^3$ and gives a logarithmic rate for each sign. [3, Lemma 5], [32, 33, 34, 35]

Montgomery's pair-correlation statistic concerns zero pairs in growing height ranges. Goldston and Montgomery relate zero pair correlation to the variance of prime counts in short intervals. The statistic in (2) directly sums distinct primes with a log-ratio cosine kernel on a fixed frequency band. Its leading term cancels the prime diagonal to additive order one in the normalized energy, whose residual is determined by individual zero multiplicities on the band. The diagonal at coincident ordinates contributes $m_\gamma^2$ in (W3), while the separate linear Guinand–Weil calculation contributes $m_\gamma$. The difference weights even a single repeated zero positively, without requiring a positive density of repeated zeros. The compact support below $\log 2$ and the separate forward-square Gaussian account for the two parts of the reference constant. [36, 32]

## 9. Computational supplement

The factorial–gcd replay checks literal subset gcds, factorial/lcm quotients and clipped prime-power products in 91 exact integer cases. Two more cases check the latter two constructions at $n=3,4$, and all 93 check the complementary product. The eight numerical rows at $8\le n\le80$ use binary64 log weights and 341 positive ordinates through height 600 from PARI/GP. They check the normalization of (G5) and illustrate the residue sum in (G7). The exact limiting and population statements use the analytic arguments above. [Ordinary referee note](supplement/factorial_gcd/README.md) · [Factorial–gcd transcript](supplement/factorial_gcd/replay.txt)

The harmonic replay exhausts the nonempty subsets of a ten-integer pool for the factorial spacing inequalities. It then checks endpoint cancellation, normalized transforms, multiplicities, and the factorial norm bound on synthetic fixtures, including a sparse set. At $X=101$ it tests the consecutive band and a set chosen by taking the 12 smallest of 28 actual prime moduli. The finite high-precision comparisons include the proper powers, the trivial-zero correction, the omitted-zero tail estimate, and the ordered prime-pair expansion. These use mpmath for the numerical quantities, with exact integers in the spacing pass. The all-start exceptional count and the prime-side criterion follow from the analytic proof.

The compact-test replay uses binary64 finite quadrature on synthetic frequencies to check the positive convolution and the effect of the finite differential operator. The separate 160-bit Arb replay encloses the 128-ordinate box sum, the RH tail majorant and the constant in (D2). The proof uses this numerical bound in the RH case and the fixed-block divergence in the off-RH case.

The $\xi$-kernel replay compares finite Gauss–Legendre quadrature with high-precision values of $\xi$ and $\xi'$ at the first critical-line zero. It checks the theta normalization at two tilts, agreement of the two outward integrals, the divided transform away from the target, and its first removable value. It uses binary64 quadrature. The arbitrary-multiplicity identity, Perron shift and localization follow from the analytic proof.

The dyadic ordinary-prime replay uses 160-bit Arb to compare two evaluations of $B_2$ and the finite pair expansion (O10) against direct integration at seven values of $X$. It also checks the first 32 conjugate pairs of certified low zero ordinates. A separate 128-bit Arb replay certifies the zero count to 430, the finite frequency exclusions and the two strict signed lower bounds in (O11).

The ordinary-prime replay evaluates two finite Gaussian Mellin tests using 30-digit mpmath arithmetic and quadrature. It checks the finite prime atoms, centering and the contribution from negative log arguments, comparing with the shifted contour, a finite residue sum and the prime-power corrections. The replay uses $e^{-u}E_r(e^u)$ as an alternative normalization of the Gaussian probe, with its corresponding contour formula in `ordinary_interval/AUDIT.md`. The physical-shell replay uses binary64 arithmetic for the tilt identity and the agreement of full and finite windows on the shell. These two numerical comparisons are distinct from the Arb enclosures used in the Gaussian replays below. The ordinary signed rates and shell rate are established by the analytic arguments.

The accompanying `supplement.zip` contains pinned CPU dependencies, exact replay programs and transcripts. The single-window replay evaluates $B$ by two Arb methods, giving $B=0.0150428863260710847047665\ldots$, and checks the direct weighted variance against its pair-kernel representation at $n=1,2$. The varying-width replay compares direct integration of the unweighted sliding statistic with the triangular kernel, including both mixed density terms. It covers four widths at $n=1,2$ and verifies the exact prime-window endpoints through $n=3$ at 160, 192 and 224 bits.

The additional critical-width replay tests the same finite identities at $n=2$, $\ell=2e^{-3}$. The short-interval estimate supplies the asymptotic at that scale.

The unmodulated and modulated Gaussian replays check the explicit formula with analytic bounds for the omitted tails. Their independent mpmath digamma comparison is numerical on the finite quadrature interval. The unmodulated replay also checks Fejér power-sum controls. The first-band replay certifies the count and simplicity in the padding $[13,16]$ and checks direct frequency integration against the finite expansion over prime pairs for $n=1,2$. The finite computations test identities, constants and the stated low-zero information. The growth rates, local limits and all-ordinate limits follow from the analytical estimates above.

## References

[1] M. Bhargava, *On $P$-orderings, rings of integer-valued polynomials, and ultrametric analysis*, Journal of the American Mathematical Society 22 (2009), 963–993. [DOI](https://doi.org/10.1090/S0894-0347-09-00638-9)

[2] K. Johnson, *Computing $r$-removed $P$-orderings and $P$-orderings of order $h$*, Actes des rencontres du CIRM 2 (2010), no. 2, 33–40, Proposition 3.2. [DOI](https://doi.org/10.5802/acirm.31)

[3] B. Saffari and R. C. Vaughan, *On the fractional parts of $x/n$ and related sequences. II*, Annales de l'Institut Fourier 27 (1977), no. 2, 1–30, Lemma 5 and Theorem 10. [Public PDF](https://www.numdam.org/item/10.5802/aif.649.pdf)

[4] L. Guth and J. Maynard, *New large value estimates for Dirichlet polynomials*, 2024, equations (1.2)–(1.3). [arXiv](https://arxiv.org/html/2405.20552)

[5] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, 2007. [DOI](https://doi.org/10.1017/CBO9780511618314)

[6] NIST Digital Library of Mathematical Functions, §25.10, *Zeros*. [DLMF](https://dlmf.nist.gov/25.10)

[7] D. R. Johnston and T. Trudgian, *A round of Pintz to celebrate oscillations in sums*, §§1–2, Landau’s oscillation argument and equations (9)–(12). [Public text](https://arxiv.org/abs/2511.09978)

[8] Y. Shi, *Real-rooted Pólya-like approximations to the Riemann Xi-function*, 2015, equations (1.1)–(1.4), with the change of variable $t=2v$. [Public text](https://arxiv.org/abs/1502.06844)

[9] J. E. Littlewood, *Sur la distribution des nombres premiers*, Comptes rendus de l'Académie des sciences 158 (1914), 1869–1872. The classical $\psi$ form is stated in [5, Theorem 15.11] and in the introduction of the cited modern treatment. [Brent, Platt and Trudgian](https://arxiv.org/abs/2008.06140)

[10] A. Akbary, N. Ng and M. Shahabi, *Limiting distributions of the classical error terms of prime number theory*, Quarterly Journal of Mathematics 65 (2014), 743–780, Theorem 1.14. [arXiv](https://arxiv.org/abs/1306.1657)

[11] A. P. Guinand, *A summation formula in the theory of prime numbers*, Proceedings of the London Mathematical Society (2) 50 (1948), 107–119. [DOI](https://doi.org/10.1112/plms/s2-50.2.107)

[12] A. Weil, *Sur les “formules explicites” de la théorie des nombres premiers*, Comm. Sém. Math. Univ. Lund, tome supplémentaire (1952), 252–265. [Reprint](https://doi.org/10.1007/978-1-4757-1705-1_60)

[13] M. Suzuki, *The local Weil explicit formula and related structures*, 2026, §1, equations (1.2)–(1.3). [arXiv](https://arxiv.org/abs/2611.33001)

[14] B. Rodgers, *A central limit theorem for the zeroes of the zeta function*, International Journal of Number Theory 10 (2014), 483–511, Theorem 3.1. [arXiv](https://arxiv.org/html/1205.0303v5)

[15] F. Johansson and the FLINT contributors, *Python-FLINT 0.9.0*, documentation for [`arb.zeta_nzeros`](https://python-flint.readthedocs.io/en/latest/arb.html#flint.arb.zeta_nzeros) and [`acb.zeta_zeros`](https://python-flint.readthedocs.io/en/latest/acb.html#flint.acb.zeta_zeros).

[16] D. J. Platt and T. S. Trudgian, *The Riemann hypothesis is true up to $3\cdot10^{12}$*, Bulletin of the London Mathematical Society 53 (2021), 792–797. [DOI](https://doi.org/10.1112/blms.12460)

[17] E. Hasanalizade, Q. Shen and P.-J. Wong, *Counting zeros of the Riemann zeta function*, Journal of Number Theory 235 (2022), 219–241, Corollary 1.2. [arXiv](https://arxiv.org/abs/2107.06506)

[18] H. L. Montgomery and R. C. Vaughan, *Hilbert's inequality*, Journal of the London Mathematical Society (2) 8 (1974), 73–82. [DOI](https://doi.org/10.1112/jlms/s2-8.1.73)

[19] rStation, *Riemann hypothesis*, problem statement version 2. [Statement](https://rstation.ai/api/v1/problems/riemann_hypothesis/statement/download)

[20] H. L. Montgomery, *Zeros of $L$-functions*, Inventiones Mathematicae 8 (1969), 346–354. [DOI](https://doi.org/10.1007/BF01404638)

[21] E. Alkan, *Discretization of prime counting functions, convexity and the Riemann hypothesis*, Czechoslovak Mathematical Journal 72 (2022), 15–48. [DOI](https://doi.org/10.21136/CMJ.2022.0280-21)

[22] J. Pintz, *On the remainder term of the prime number formula II. On a theorem of Ingham*, Acta Arithmetica 37 (1980), 209–220. [DOI](https://doi.org/10.4064/aa-37-1-209-220)

[23] J. Pintz, *On the remainder term of the prime number formula and the zeros of Riemann's zeta-function*, Lecture Notes in Mathematics 1068 (1984), 186–197. [DOI](https://doi.org/10.1007/BFb0099452)

[24] S. Gy. Révész, *Oscillation of the remainder term in the prime number theorem of Beurling, “caused by a given zeta-zero”*, International Mathematics Research Notices 2023 (14), 11752–11790. [DOI](https://doi.org/10.1093/imrn/rnac274) · [Open text](https://arxiv.org/abs/2202.01837)

[25] J.-C. Schlage-Puchta, *Oscillations of the error term in the prime number theorem*, Acta Mathematica Hungarica 156 (2018), 303–308, Theorem 3 and §2. [DOI](https://doi.org/10.1007/s10474-018-0884-x) · [Open text](https://arxiv.org/abs/1912.00853)

[26] H. L. Montgomery and U. M. A. Vorhauer, *Changes of sign of the error term in the prime number theorem*, Functiones et Approximatio Commentarii Mathematici 35 (2006), 235–247. [DOI](https://doi.org/10.7169/facm/1229442626)

[27] J. Pintz, *On the mean value of arithmetic error terms*, Mathematica Pannonica 28 (2022), 58–64. [DOI](https://doi.org/10.1556/314.2022.00007)

[28] R. S. Lehman, *On the difference $\pi(x)-\mathrm{li}(x)$*, Acta Arithmetica 11 (1966), 397–410. [DOI](https://doi.org/10.4064/aa-11-4-397-410)

[29] H. L. Montgomery, *Ten Lectures on the Interface Between Analytic Number Theory and Harmonic Analysis*, CBMS 84, American Mathematical Society, 1994. [DOI](https://doi.org/10.1090/cbms/084)

[30] G. Kolesnik and E. G. Straus, *On the sum of powers of complex numbers*, in *Studies in Pure Mathematics*, Birkhäuser, 1983, 427–442. [DOI](https://doi.org/10.1007/978-3-0348-5438-2_38)

[31] J. Maynard and K. Pratt, *Half-isolated zeros and zero-density estimates*, preprint, 2022, revised 2023. [arXiv](https://arxiv.org/abs/2206.11729)

[32] D. A. Goldston and H. L. Montgomery, *Pair correlation of zeros and primes in short intervals*, Progress in Mathematics 70 (1987), 183–203. [DOI](https://doi.org/10.1007/978-1-4612-4816-3_10)

[33] H. Cramér, *Ein Mittelwertsatz in der Primzahltheorie*, Mathematische Zeitschrift 12 (1922), 147–153. [DOI](https://doi.org/10.1007/BF01482072)

[34] R. P. Brent, D. J. Platt and T. S. Trudgian, *The mean square of the error term in the prime number theorem*, Journal of Number Theory 238 (2022), 740–762. [DOI](https://doi.org/10.1016/j.jnt.2021.09.016)

[35] G. Harman, *Prime-Detecting Sieves*, Princeton University Press, Chapter 7, *Primes in Short Intervals*, 119–156. [DOI](https://doi.org/10.1515/9781400845934.119)

[36] H. L. Montgomery, *The pair correlation of zeros of the zeta function*, Proceedings of Symposia in Pure Mathematics 24 (1973), 181–193. [DOI](https://doi.org/10.1090/pspum/024/9944)
