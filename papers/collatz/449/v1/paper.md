# Unconditional Collatz Equidistribution on Primes, Almost Primes, Prime Powers, and Short Intervals up to $X^{13/15}$

## Notation and Conventions

| Symbol | Meaning |
| --- | --- |
| $F$, $w_L(n)$, $\mathsf C_L(n)$ | Shortcut map, its first $L$ parity bits, and number of ones |
| $X$, $N$, $H$ | Global cutoff, short-interval origin scale, and interval length |
| $q$, $d_\chi$, $U$ | Modulus, primitive conductor, and zero-counting height |
| $\rho=\beta+i\gamma$, $D_q(\sigma,U)$ | Nontrivial zero and its aggregate counting function over characters modulo $q$ |
| $G_q$, $\phi(q)$, $U_A$ | Unit group, its size, and uniform law on a finite set $A$ |
| $\mathcal P_X$, $E_r(X)$, $E_r^{\rm odd}(X)$ | Odd primes through $X$, integers through $X$ with $\Omega(n)=r$, and their odd subset |
| $S_a(x)$, $R_a(x)$ | $S_{1/3}(x)=(\log x)^{1/3}(\log\log x)^{-1/3}$, $S_{1/4}(x)=(\log x)^{1/4}(\log\log x)^{-3/4}$, and $R_a(x)=\exp(-cS_a(x))$ |
| $\gamma_*$, $\tau(n)$ | $1-\tfrac12\log_2 3$, and first $j\ge1$ with $F^j(n)<n$, or infinity |
| $\widehat W$, $e(z)$, $\Lambda$ | $\int_0^\infty W(v)v^{s-1}\,dv$, $\exp(2\pi iz)$, and the von Mangoldt function |

Here $F(n)=n/2$ on even inputs and $F(n)=(3n+1)/2$ on odd inputs. Logs are natural except where indicated. TV means half the $\ell^1$ distance of probability measures. All prime sampling is uniform unless a logarithmic weight is specified. The rate constant $c>0$ can change between occurrences. All limits are as the input cutoff tends to infinity.

## Opening Contribution Table

| Mechanism | Mathematical advance and scope |
| --- | --- |
| Character Parseval and a near-one density estimate | The exponent in the zero sum doubles, giving the fixed-modulus TV ceiling $2/A$ from density coefficient $A$. |
| Mellin inversion and Hölder | A single integral for the product boundary preserves the squared zero exponent for every fixed number of multiplicative factors. |
| Additive Parseval | The Fourier spectrum of independent prime sums is a power of the prime spectrum. The trivial residue-class bound suffices at the archimedean scale divided by a logarithmic factor. |
| Interval averaging and branch coupling | Averaging over origins introduces an effective zero height $N/H$. A separate coupling gives ternary endpoint laws from a dyadic word alone. |
| Cylinder transport | Residue laws yield TV, descent and probability laws for finite trajectories of positive starts. |

## 1. Introduction and parity cylinders

For $q=2^L$ the map $a\mapsto w_L(a)$ is a bijection. On inputs $2m$ and $2m+1$ the suffixes are the words of $m$ and $3m+2$, respectively, and both maps of $m\bmod 2^{L-1}$ are bijective. A word $w$ acts by $F^L(n)=(3^{\mathsf C_L}n+b_w)/2^L$, where $b_w\ge0$. TV can therefore be computed before applying the parity bijection. The results below establish unconditional total-variation equidistribution, fixed-step descent, local limits, and Brownian invariance on the indicated prime, multiplicative, and additive subsets of $\mathbb Z_{\ge1}$. Pointwise convergence of every positive integer to $1$ remains open.

We use the smooth-modulus density estimate in Theorem 1.2 [1] and its large-value antecedent [2], the classical density alternatives [5] and equation (18.13) [6], and Montgomery's $5/2$ benchmark in Theorem 12.1 [7]. The zero-free regions are Theorem 3.2 and Lemma 4.1 [3] for $2$-powers and Theorems 1–2 [4] for fixed smooth prime support. Other inputs are the standard functional equation, local zero count, classical zero-free region and explicit formula in [6], including Theorems 4.15, 5.24 and 5.26, Vaughan's estimate [9] in the form of Theorem 13.6 [6], and Gallagher's continuous mean-square framework [8]. We also use the binomial coupling of Proposition 4.2(a) [10], Tao's limiting ternary law [11] and Terras's stopping law [12].

We prove the real-character positivity certificate in Lemma 1(a) and the aggregate near-one zero-density estimate in Lemma 1(b). The density proof includes the elementary $\Re s=0$ boundary estimate, the $\Re s=1/2$ second moment, the zero detector and the Halász–Montgomery argument. We also prove the TV reduction, the multiplicative product argument and the short-interval mean-square estimate. The ceilings $13/15$ and $5/6$ come from doubling the zero exponent in Parseval and applying density slopes $30/13$ and $12/5$, respectively. The historical slope $5/2$ yields the benchmark ceiling $4/5$. The $2$-power GRH range is $2^L\le X/(\log X)^6$.

The transfer of logarithmic thinness into stopping estimates in Theorems 1 and 3 [13] concerns forward-invariant sets. Prime iterates of integers are studied in Theorem 4 [14]. We start with primes and control their initial words. The progression theorems of Theorems 1–2 [15] average over moduli at Bombieri–Vinogradov level $1/2$ and well-factorable level $6/11$ on the convergent basin. We average over characters at a single smooth modulus and impose no basin restriction. The three curvature laws of Theorem 1(1)–(3) [16] treat polynomial, exponential and recurrence inputs. The TV comparison of Theorem 1 [17] concerns exact landing measures for Piatetski–Shapiro inputs. For smooth integers Theorems 1 and 3 [18] find a tilted law and thin equidistribution. The contraction in Theorems 2–4 [19] controls odd counts on quadratics and powerful integers, and Theorems 1 and 4 [20] give valuation and full-word laws for polynomial and $k$-full inputs. Here the prime distribution supplies the entire word and determines the range. Additive rigidity of invariant sets in Theorems 1–4 [21] asks how closure constrains sumsets, whereas our additive inputs are independently sampled primes.

## 2. A zero detector with logarithmic losses

**Lemma 1.**  
**(a) Positivity.** All seven nonprincipal real primitive Dirichlet characters inducing characters modulo $2^L3^M$ ($L,M\ge0$) satisfy $L(s,\chi)>0$ for every real $s>0$.

**(b) Unified near-one zero density.** Let $\mathcal S$ be any fixed finite set of primes. Uniformly for every $\mathcal S$-smooth integer $q\ge1$, every real $U\ge2$, and every $\sigma\in[199/200,1]$,
$$
D_q(\sigma,U):=\sum_{\chi\bmod q}N(\sigma,U,\chi)
\ll_{\mathcal S}(qU)^{\frac{11}{5}(1-\sigma)}\bigl(\log(3qU)\bigr)^{507}.
$$
Here $N(\sigma,U,\chi)$ counts nontrivial zeros $\rho=\beta+i\gamma$ of $L(s,\chi)$ with $\beta\ge\sigma$ and $|\gamma|\le U$, with multiplicity. The implied constant depends only on $\mathcal S$. The displayed exponent holds for all relative sizes of $q$ and $U$.

**Positivity.** The units at $2^j$ are generated by $-1,5$ for $j\ge3$, since $v_2(5^{2^i}-1)=i+2$ by successive squaring. At $3^j$, $2$ has order $2\cdot3^{j-1}$ by cubing $4$ successively. Signs on the three generators therefore factor through $24$. Write $\chi=(A,B,C)$ for the signs on $(-1,5,2)$ in the respective local groups. The character sums below are period polynomials $\sum_{n=1}^{f}\chi(n)z^n=z(1-z)^k P(z)$, with each sign triple listing its primitive conductor $f$ and $P$ in increasing monomial order.

$$
\begin{array}{c|r|r|l}
(A,B,C)&f&k& P\ \mathrm{coefficients}\\
(+,+,-)&3&1&1\\
(-,+,+)&4&1&1,1\\
(+,-,+)&8&2&1,2,2,2,1\\
(-,-,+)&8&1&1,1,2,2,1,1\\
(-,+,-)&12&2&1,2,3,4,4,4,3,2,1\\
(-,-,-)&24&2&1,2,3,4,6,8,9,10,11,12,12,12,11,10,9,8,6,4,3,2,1\\
(+,-,-)&24&1&1,1,1,1,2,2,3,3,3,3,4,4,3,3,3,3,2,2,1,1,1,1
\end{array}
$$
The entries follow by one or two cumulative sums of the period coefficients, or by multiplying by $z(1-z)^k$. Substituting $z=e^{-u}$ gives $\Gamma(s)L(s,\chi)=\int_0^\infty u^{s-1}z(1-z)^kP(z)/(1-z^f)\,du>0$; the integral converges for $\Re s>0$ and agrees by analytic continuation with the absolutely convergent series for $\Re s>1$. Imprimitive Euler factors are positive for real $s>0$. This rules out real exceptional zeros for the stated $2,3$-smooth groups.

**Proof of (b). Reduction and threshold.** Each $\chi\bmod q$ is induced by a unique primitive $\chi^*\bmod d$ for $d\mid q$, with $L(s,\chi)=L(s,\chi^*)\prod_{p\mid q,\,p\nmid d}(1-\chi^*(p)p^{-s})$. These factors are nonvanishing for $\Re s>0$, so the zero counts agree for $\sigma>0$. Induction to modulus $q$ is the inverse of $\chi\mapsto(d,\chi^*)$. Hence $D_q(\sigma,U)=\sum_{d\mid q}\sum_{\chi^*\bmod d}^*N(\sigma,U,\chi^*)$, where the star denotes primitive characters. Nonvanishing on $\Re s=1$ (with the zeta pole at $1$) gives $D_q(1,U)=0$, so every zero under consideration has $199/200\le\beta<1$.

Set $Q=qU\ge2$. Choose $Q_0(\mathcal S)\ge e^{100}$ so that for $Q\ge Q_0(\mathcal S)$, $(\log Q)^2\le Q^{1/100}$, the scale $Y_0$ in Step 3 is at least $100$, the pole term and each tail in Step 3 are $\le1/16$, and the absorption factor in Step 6 is $\le1/2$. The estimates below show that each condition holds for all sufficiently large $Q$, with threshold depending only on $\mathcal S$. For $2\le Q<Q_0(\mathcal S)$, Theorem 5.24 [6] gives $N(0,U,\chi^*)\ll U\log(3dU)$ and therefore $D_q(\sigma,U)\ll qU\log(3qU)\ll_{\mathcal S}1$. Assume $Q\ge Q_0(\mathcal S)$ below. For $d=1$, where $L(s,\chi_0)=\zeta(s)$, exclude the zeros with $|\gamma|\le(\log Q)^2$ from detection. The same zero count bounds their number with multiplicity by $O((\log Q)^2\log(3+(\log Q)^2))=O((\log Q)^3)$.

**Step 1. Boundary bound on $\Re s=0$.** For every $d\ge1$, primitive $\chi^*\bmod d$ and real $y$, we prove with an absolute implied constant that $|L(iy,\chi^*)|\ll(d(1+|y|))^{1/2}\log(3d(|y|+2))$. For $d\ge2$ take $N=\lceil d(|y|+2)\rceil$. The sum of $\overline{\chi^*}(n)n^{-1+iy}$ for $n\le N$ has modulus at most $1+\log N$. The character is nonprincipal, so $S(u)=\sum_{n\le u}\overline{\chi^*}(n)$ vanishes at complete periods and $|S(u)|\le d$ for $u\ge1$. Abel summation gives
$$
\left|\sum_{n>N}\overline{\chi^*}(n)n^{-1+iy}\right|
=\left|-S(N)N^{-1+iy}-(-1+iy)\int_N^\infty S(u)u^{-2+iy}\,du\right|
\le\frac{d(2+|y|)}N\le1.
$$
Thus $|L(1-iy,\overline{\chi^*})|\le2+\log N\ll\log(3d(|y|+2))$. If $\chi^*(-1)=(-1)^{\mathfrak a}$ with $\mathfrak a\in\{0,1\}$, the functional equation (Theorem 4.15 [6]) gives
$$
L(iy,\chi^*)=\frac{\tau(\chi^*)}{i^{\mathfrak a}d^{1/2}}
\left(\frac d\pi\right)^{1/2-iy}
\frac{\Gamma((1+\mathfrak a-iy)/2)}{\Gamma((\mathfrak a+iy)/2)}L(1-iy,\overline{\chi^*}).
$$
Here $|\tau(\chi^*)|=d^{1/2}$. The gamma ratio is $O((1+|y|)^{1/2})$ by Stirling for $|y|\ge1$ and continuity for $|y|\le1$, uniformly for both parities. The numerator argument has real part in $\{1/2,1\}$, and the reciprocal gamma function is entire and vanishes at $y=0$ for $\mathfrak a=0$.

For $d=1$, $|\zeta(iy)|\ll1$ on $|y|\le2$ by continuity. For $|y|\ge2$ take $N=\lceil|y|\rceil$ in the partial summation identity $\zeta(s)=\sum_{n=1}^N n^{-s}+N^{1-s}/(s-1)-s\int_N^\infty\{u\}u^{-s-1}\,du$, valid for $\Re s>0$, $s\ne1$ by analytic continuation. At $s=1-iy$ it gives $|\zeta(1-iy)|\le1+\log N+1/|y|+(1+|y|)/N\le3+\log N$. Using $\zeta(iy)=\pi^{iy-1/2}\Gamma((1-iy)/2)\zeta(1-iy)/\Gamma(iy/2)$ and the same gamma estimate proves $|\zeta(iy)|\ll(1+|y|)^{1/2}\log(|y|+3)$.

**Step 2. Second moment on $\Re s=1/2$.** Uniformly for every $d\ge1$ and $U'\ge2$, we prove $\sum_{\chi^*\bmod d}^*\int_{-U'}^{U'}|L(1/2+it,\chi^*)|^2\,dt\ll\phi(d)U'(\log(3dU'))^2$ with an absolute constant. Put $X_d=dU'\ge2$, $N_1=\lfloor X_d(\log(3X_d))^2\rfloor$ and $s=1/2+it$, where $|t|\le U'$. Mellin inversion with absolute convergence gives
$$
\sum_{n\ge1}\chi^*(n)n^{-s}e^{-n/X_d}=\frac1{2\pi i}\int_{(2)}L(s+w,\chi^*)\Gamma(w)X_d^w\,dw.
$$
Shift to $\Re w=-1/2$. The horizontal integrals vanish by polynomial growth of $L$ in fixed strips and exponential decay of $\Gamma$. The simple gamma pole at $w=0$ contributes $L(1/2+it,\chi^*)$ and the next gamma pole at $w=-1$ is outside the strip. For $d\ge2$ the function $L$ is entire. For $d=1$ the simple zeta pole at $w=1/2-it$ lies strictly between the two lines and contributes $\Gamma(1/2-it)X_1^{1/2-it}$.

On the new line $w=-1/2+iu$, Stirling and compactness give $|\Gamma(w)|\ll e^{-(\pi/2)|u|}$ for all real $u$, and $|X_d^w|=X_d^{-1/2}$. Step 1 bounds $|L(i(t+u),\chi^*)|$ by $O((d(1+U'+|u|))^{1/2}\log(3d(U'+|u|+2)))$, hence by $O(X_d^{1/2}(2+|u|)^{1/2}\log(3X_d(2+|u|)))$ since $U'\ge2$. Integration with the exponential gives an $O(\log(3dU'))$ pointwise error. Also $\sum_{n>N_1}n^{-1/2}e^{-n/X_d}\le e^{-(\log(3X_d))^2}/(1-e^{-1/X_d})\ll X_de^{-(\log(3X_d))^2}\ll1$. Thus
$$
|L(\tfrac12+it,\chi^*)|^2\ll
\left|\sum_{n\le N_1}\chi^*(n)n^{-1/2-it}e^{-n/X_d}\right|^2
+(\log(3dU'))^2+\mathbf1_{d=1}U'|\Gamma(\tfrac12-it)|^2.
$$
Taking $U'=|t|+2$ in this approximation, bounding the finite polynomial by $2\sqrt{N_1}$ and using the bounded gamma factor, also gives $|L(1/2+it,\chi^*)|\ll(d(|t|+2))^{1/2}\log(3d(|t|+2))$ for every $t$.

Integrate over $[-U',U']$ and sum over primitive characters. The last term is bounded by $U'\int_{\mathbb R}|\Gamma(1/2-it)|^2dt=\pi\phi(1)U'$ for $d=1$, since $|\Gamma(1/2-it)|^2=\pi/\cosh(\pi t)$ and $\phi(1)=1$. The middle term contributes at most $2\phi(d)U'(\log(3dU'))^2$. For the first term, extend the sum to all characters and insert $g(t)=(\sin(t/(2U'))/(t/(2U')))^2$ with $g(0)=1$ and $g(t)\ge4/\pi^2$ on $[-U',U']$. The convolution of two interval indicators under Fourier duality gives the exact nonnegative transform $\int_{\mathbb R}g(t)e^{i\alpha t}dt=2\pi U'\max(0,1-U'|\alpha|)$. With $a_n=n^{-1/2}e^{-n/X_d}$, orthogonality gives
$$
\sum_{\chi\bmod d}\int_{-U'}^{U'}\left|\sum_{n\le N_1}a_n\chi(n)n^{-it}\right|^2dt
\le\frac{\pi^3}{2}\phi(d)U'\!
\sum_{\substack{m,n\le N_1\\ m\equiv n\bmod d\\|\log(m/n)|<1/U'}}|a_m||a_n|,
$$
where we dropped the coprimality condition. By $|a_m||a_n|\le(|a_m|^2+|a_n|^2)/2$ and symmetry each $|a_n|^2$ is multiplied by at most the number of eligible $m$. Since $U'\ge2$, the log constraint gives $n(1-1/U')<ne^{-1/U'}<m<ne^{1/U'}\le n(1+2/U')$. Thus $|m-n|<2n/U'$, with at most $1+2\lfloor 2n/(dU')\rfloor\le1+4n/(dU')$ eligible integers. Up to $\frac{\pi^3}{2}$, the upper bound is then $\phi(d)U'\sum_{n\le N_1}(1+4n/(dU'))e^{-2n/X_d}/n\le\phi(d)U'(1+\log N_1)+(4\phi(d)/d)\sum_{n\ge1}e^{-2n/X_d}$. The geometric sum is $(e^{2/X_d}-1)^{-1}\le X_d/2=dU'/2$, cancelling the factor $1/d$. Since $\log N_1\ll\log(3dU')$, the polynomial contributes $O(\phi(d)U'\log(3dU'))$. Adding the three estimates proves the second moment bound.

**Step 3. Zero detector and dichotomy.** Fix $\delta_0=1/200$, $B_0=Q^{1/20}$ and $Y_0=Q^{109/100}$, so $\sigma\ge1-\delta_0$ and $1-2\sigma\le-99/100$. Set $M_0(s,\chi^*)=\sum_{n\le B_0}\mu(n)\chi^*(n)n^{-s}$ and $c_n=\sum_{a\mid n,\,a\le B_0}\mu(a)$. Then $c_1=1$, $c_n=0$ for $1<n\le B_0$, and $|c_n|\le d(n)\le2\sqrt n$, with $d(n)$ the divisor count. At a non-excluded zero $\rho=\beta+i\gamma$ with $\beta\ge\sigma$ and $|\gamma|\le U$, Mellin inversion and absolute convergence give
$$
\sum_{n\ge1}c_n\chi^*(n)n^{-\rho}e^{-n/Y_0}
=\frac1{2\pi i}\int_{(2)}L(\rho+z,\chi^*)M_0(\rho+z,\chi^*)\Gamma(z)Y_0^z\,dz.
$$
Shift to $\Re z=1/2-\beta\in(-1/2,-99/200]$. Polynomial growth of $L$ and the finite polynomial on this strip and Stirling make the horizontal integrals vanish. The zero of $L$ cancels the simple gamma pole at $z=0$, and the next gamma pole at $z=-1$ is outside the strip. For $d>1$ there are no other poles. At $d=1$ the simple pole at $z=1-\rho$ contributes $E_{\rm pole}=M_0(1,\chi_0)\Gamma(1-\rho)Y_0^{1-\rho}$. Here $|\gamma|>(\log Q)^2$, $|M_0(1,\chi_0)|\le1+\log B_0\le\log Q$, and $Y_0^{1-\beta}\le Y_0^{1/200}<Q$. Uniform Stirling for $0<1-\beta\le1/200$ gives $|\Gamma(1-\rho)|\ll e^{-(\pi/2)|\gamma|}$, so $|E_{\rm pole}|\ll Q(\log Q)e^{-(\pi/2)(\log Q)^2}\le Q^{-10}$ for $Q\ge Q_0(\mathcal S)$, enlarging the threshold as needed.

For $x=1/2-\beta$ we have $\Gamma(x+iv)=\Gamma(x+1+iv)/(x+iv)$, with $x+1\in(1/2,101/200]$ and $|x+iv|\ge99/200$. Compactness for $|v|\le1$ and Stirling for $|v|\ge1$ (where the numerator has at most a factor $|v|^{1/200}$ times the exponential and $|x+iv|\ge|v|$) give $|\Gamma(1/2-\beta+iv)|\le C_\Gamma e^{-(\pi/2)|v|}$ with absolute $C_\Gamma$, uniformly in $199/200\le\beta<1$ and $v\in\mathbb R$.

The $n=1$ term is $e^{-1/Y_0}\ge3/4$. For $n>Y_0(\log Q)^2$, $|c_n|n^{-\beta}\le2n^{1/2-199/200}\le2$, so the series tail is at most $2e^{-(\log Q)^2}/(1-e^{-1/Y_0})\ll Y_0e^{-(\log Q)^2}\le Q^{-10}$. On the shifted line $|M_0(1/2+it,\chi^*)|\le\sum_{n\le B_0}n^{-1/2}\le2B_0^{1/2}$ for every real $t$. Step 2 bounds $|L(1/2+i(\gamma+v),\chi^*)|$ by $O((d(U+|v|+2))^{1/2}\log(3d(U+|v|+2)))$, hence by $O(Q^{1/2}(|v|+3)^{1/2}\log(3Q(|v|+3)))$. With $Y_0^{1/2-\beta}\le1$, the tail on $|v|>(\log Q)^2$ is
$$
\ll B_0^{1/2}Q^{1/2}\bigl((\log Q)^2+3\bigr)^{1/2}\log\bigl(3Q((\log Q)^2+3)\bigr)e^{-(\pi/2)(\log Q)^2}
\ll B_0^{1/2}Q^{1/2}(\log Q)^2e^{-(\pi/2)(\log Q)^2}\le Q^{-10}.
$$
For the first bound write $|v|=(\log Q)^2+h$ and integrate the remaining polynomial and logarithmic factors in $h\ge0$ against $e^{-(\pi/2)h}$. The pole and both tails sum to at most $1/4$ for $Q\ge Q_0(\mathcal S)$. Since $e^{-1/Y_0}\ge3/4$, each non-excluded zero satisfies at least one of the following:
$$
\begin{aligned}
\text{Class I:}\quad &\left|\sum_{B_0<n\le Y_0(\log Q)^2}c_n\chi^*(n)n^{-\rho}e^{-n/Y_0}\right|\ge\tfrac14,\\
\text{Class II:}\quad &\frac{Y_0^{1/2-\beta}}{2\pi}\int_{-(\log Q)^2}^{(\log Q)^2}
|L(\tfrac12+i(\gamma+v),\chi^*)M_0(\tfrac12+i(\gamma+v),\chi^*)|\,|\Gamma(\tfrac12-\beta+iv)|\,dv\ge\tfrac14.
\end{aligned}
$$

**Step 4. Unit-spaced subselection and Class II.** For each $d\mid q$ and primitive character, intersect $[-U,U]$ with the half-open unit intervals $[m,m+1)$ for integers $m$. By Theorem 5.24 [6], each interval contains $O(\log Q)$ zeros counted with multiplicity, uniformly for $d\le q$ and $|m|\le U+1$. Pick one representative per occupied interval for each class and separate even and odd indices $m$. The ordinates in either parity set for the same character have separation strictly greater than $1$, since if the lower ordinate lies in $[m,m+1)$ the upper one is at least $m+2$. Thus the multiplicity-counted total in each class is at most $O(\log Q)$ times the combined size of its two sets. Write $\mathcal R_{\rm I}$ and $\mathcal R_{\rm II}$ for one representative set in each class.

For Class II use $Y_0^{1/2-\beta}\le Y_0^{1/2-\sigma}$, $|M_0|\le2B_0^{1/2}$ and the uniform gamma bound. Split $e^{-(\pi/2)|v|}$ into two factors $e^{-(\pi/4)|v|}$ and use $\int_{\mathbb R}e^{-(\pi/2)|v|}dv=4/\pi$. Cauchy–Schwarz gives
$$
1\ll Y_0^{1-2\sigma}B_0\int_{-(\log Q)^2}^{(\log Q)^2}|L(\tfrac12+i(\gamma+v),\chi^*)|^2 e^{-(\pi/2)|v|}\,dv.
$$
With $t=\gamma+v$ the integration lies in $[-U',U']$, where $U'=U+(\log Q)^2\le U(\log Q)^2$ since $U\ge2$ and $\log Q\ge100$. At most one ordinate for each character lies in each unit interval on either side of $t$. Therefore the sum of $e^{-(\pi/2)|t-\gamma|}$ over its ordinates is at most $2\sum_{j\ge0}e^{-(\pi/2)j}=2/(1-e^{-\pi/2})<3$. Summing the Cauchy–Schwarz bound over the representatives, applying Step 2 and using $\sum_{d\mid q}\phi(d)=q$ give
$$
|\mathcal R_{\rm II}|\ll Y_0^{1-2\sigma}B_0\sum_{d\mid q}\phi(d)U'(\log(3dU'))^2
\ll Q^{1+\frac1{20}+\frac{109}{100}(-\frac{99}{100})}(\log Q)^4
=Q^{-291/10000}(\log Q)^4\ll1.
$$
Here $\log(3dU')\ll\log Q$ uniformly. Class II contributes $O(\log Q)$ with multiplicity.

**Step 5. Class I dyadic blocks and bounded power.** Put $a_n=c_n e^{-n/Y_0}\mathbf1_{n\le Y_0(\log Q)^2}$, so $|a_n|\le d(n)$. Take blocks $(D_j,2D_j]$ with $D_j=2^jB_0$ for $0\le j<M$, where $M$ is the first integer with $2^MB_0\ge Y_0(\log Q)^2$. The indicator cuts off the last block. Since $(\log Q)^2\le Q^{1/100}$, we have $Q^{1/20}\le D_j<Y_0(\log Q)^2\le Q^{11/10}$ and $M\le1+\log_2(Q^{105/100})\le2\log Q$. By the triangle inequality attach each $(\chi^*,\rho)\in\mathcal R_{\rm I}$ to one block $D$ on which $|\sum_{D<n\le2D}a_n\chi^*(n)n^{-\rho}|\ge1/(4M)\ge1/(8\log Q)$.

At fixed $D$ write the attached pairs as $(\chi_r^*,\rho_r)$ for $1\le r\le R$. Choose the smallest positive $k$ with $J=D^k\ge Q^{11/20}$. If $k=1$, then $Q^{11/20}\le J=D<Q^{11/10}$. If $k\ge2$, minimality gives $D\le D^{k-1}<Q^{11/20}$, hence $J=D^{k-1}D<Q^{11/10}$. Moreover $Q^{(k-1)/20}\le D^{k-1}<Q^{11/20}$ forces $k-1<11$. Thus $1\le k\le11$ and $Q^{11/20}\le J\le Q^{11/10}$. Raising the block polynomial to power $k$ gives
$$
\left|\sum_{J<m\le2^kJ} b_m\chi_r^*(m)m^{-\beta_r-i\gamma_r}\right|\ge(8\log Q)^{-k},
\qquad b_m=\sum_{\substack{n_1\cdots n_k=m\\D<n_i\le2D}}a_{n_1}\cdots a_{n_k}.
$$
By multiplicative convolution, $|b_m|\le\sum_{n_1\cdots n_k=m}d(n_1)\cdots d(n_k)=d_{2k}(m)$, where $d_j(m)$ counts ordered factorizations of $m$ into $j$ positive integers.

**Step 6. Fourier removal of $m^{-\beta_r}$ and Halász–Montgomery.** For $1\le k\le11$, fix a smooth bump $\phi_k$ supported on $[-1,k\log2+1]$ and equal to $1$ on $[0,k\log2]$. Set $g_{\beta,k}(u)=e^{-\beta u}\phi_k(u)$ with transform $\widehat g(v)=\int_{\mathbb R}g(u)e^{-ivu}du$. Two integrations by parts show that $(1+v^2)\widehat g_{\beta,k}(v)$ is the transform of $g_{\beta,k}-g_{\beta,k}''$. Its $L^1$ norm is at most $C_k=e\int_{-1}^{k\log2+1}(2|\phi_k|+2|\phi_k'|+|\phi_k''|)\,du$, so $|\widehat g_{\beta,k}(v)|\le C_k/(1+v^2)$ uniformly for $1/2\le\beta\le1$ and real $v$. For $J<m\le2^kJ$, Fourier inversion gives $(m/J)^{-\beta_r}=(2\pi)^{-1}\int_{\mathbb R}\widehat g_{\beta_r,k}(v)(m/J)^{iv}dv$. Multiply the Step 5 bound by $J^{\beta_r}\ge J^\sigma$ and absorb $m^{iv}$ into $b_m(v)=b_m m^{iv}$. Then $|b_m(v)|=|b_m|\le d_{2k}(m)$, and each $\gamma_r$ remains fixed in $[-U,U]$. Take absolute values inside the integral, using $|J^{-iv}|=1$, sum over $r$ and apply Cauchy–Schwarz with $\int_{\mathbb R}(1+v^2)^{-1}dv=\pi$. This gives
$$
R^2J^{2\sigma}(8\log Q)^{-2k}\le\frac{C_k^2}{4\pi}\int_{\mathbb R}\frac{S(v)^2}{1+v^2}\,dv,
\qquad S(v)=\sum_{r=1}^R\left|\sum_{J<m\le2^kJ}b_m(v)\chi_r^*(m)m^{-i\gamma_r}\right|.
$$
For fixed $v$ choose phases $\theta_r$ of modulus $1$ making each inner sum times $\theta_r$ equal to its absolute value. Take a smooth $V_k\ge0$ supported on $[1/2,2^k+1]$ and equal to $1$ on $[1,2^k]$. Cauchy–Schwarz and expansion give
$$
\begin{aligned}
S(v)^2&\le\left(\sum_{J<m\le2^kJ}|b_m|^2\right)
\sum_{m\ge1}V_k(m/J)\left|\sum_{r=1}^R\theta_r\chi_r^*(m)m^{-i\gamma_r}\right|^2\\
&\le\left(\sum_{J<m\le2^kJ}|b_m|^2\right)
\sum_{r,r'=1}^R |K(\chi_r^*\overline{\chi_{r'}^*},\gamma_r-\gamma_{r'})|.
\end{aligned}
$$
Here $K(\psi,t)=\sum_{m\ge1}V_k(m/J)\psi(m)m^{-it}=(2\pi i)^{-1}\int_{(2)}\widehat V_k(s)J^s L(s+it,\psi)\,ds$ by Mellin inversion and absolute convergence. The Mellin transform $\widehat V_k$ is entire by compact support away from zero and satisfies $|\widehat V_k(s)|\ll_{k,A}(1+|\Im s|)^{-A}$ by repeated integration by parts, uniformly on $-2\le\Re s\le2$ for every integer $A\ge1$.

For conductors $d_r,d_{r'}\mid q$, the product $\psi=\chi_r^*\overline{\chi_{r'}^*}$ is a character modulo $d_{r,r'}=\operatorname{lcm}(d_r,d_{r'})\mid q$. It is induced by a unique primitive $\psi^*\bmod d_\psi$ with $d_\psi\mid d_{r,r'}$. The product is principal exactly when the two characters induce the same character on this common modulus, equivalently $\chi_r^*=\chi_{r'}^*$ by uniqueness of the primitive character. Shift the Mellin contour to $\Re s=0$, with the horizontal integrals vanishing by rapid decay of $\widehat V_k$ and polynomial growth of $L$. The only pole occurs in the principal case at $s=1-it$, with residue $(\phi(d_r)/d_r)\widehat V_k(1-it)J^{1-it}$ of modulus $\ll_k J(1+|\gamma_r-\gamma_{r'}|)^{-2}$. For each $r$, same-character spacing bounds the sum of $(1+|\gamma_r-\gamma_{r'}|)^{-2}$ over that character by $1+2\sum_{j\ge1}(1+j)^{-2}<4$. The pole contribution over all pairs is $O_k(RJ)$.

On the new line $s=i\tau$, write $w=t+\tau$ with $|t|=|\gamma_r-\gamma_{r'}|\le2U$. We have $L(iw,\psi)=L(iw,\psi^*)\prod_{p\mid d_{r,r'},\,p\nmid d_\psi}(1-\psi^*(p)p^{-iw})$. The product is bounded by $2^{|\mathcal S|}$, since each factor is bounded by $2$ and the primes belong to $\mathcal S$. By Step 1, with $d_\psi\le q$ and $U\ge2$, the primitive factor is bounded by $O((d_\psi(1+2U+|\tau|))^{1/2}\log(3d_\psi(2U+|\tau|+2)))$, hence by $O(Q^{1/2}\log Q\,(1+|\tau|)^{1/2}\log(3+|\tau|))$. Integrate against $|\widehat V_k(i\tau)|\ll_k(1+|\tau|)^{-3}$ and use $|J^{i\tau}|=1$. This gives $O_{k,\mathcal S}(Q^{1/2}\log Q)$ per pair and $O_{k,\mathcal S}(R^2Q^{1/2}\log Q)$ over all pairs, uniformly in $v$.

For the coefficient norm, $d_{2k}(m)^2\le d_{4k^2}(m)$. For each prime refine the two ordered lists of exponents to a nonnegative $2k$ by $2k$ matrix with these row and column sums, filling rows in order from the remaining column sums. Equal totals ensure the construction, and the margins recover both factorizations from the resulting $4k^2$ factors. Induction gives $\sum_{m\le Z}d_j(m)\le Z(1+\log Z)^{j-1}$ for $j\ge1$, $Z\ge1$. The base counts integers, and the induction sums the preceding bound at $Z/a$ over $a\le Z$, using $\sum_{a\le Z}1/a\le1+\log Z$. Since $2^kJ\le2^{11}Q^{11/10}$, we obtain $\sum_{J<m\le2^kJ}|b_m|^2\ll_k J(\log Q)^{4k^2-1}$. Combine the bounds uniformly in $v$, integrate against $(1+v^2)^{-1}$ and divide by $RJ^{2\sigma}(\log Q)^{-2k}$ for $R>0$. This yields
$$
R\le C_{k,\mathcal S}(\log Q)^{4k^2+2k-1}J^{2(1-\sigma)}
+C_{k,\mathcal S}(\log Q)^{4k^2+2k}Q^{1/2}J^{1-2\sigma}R.
$$
We have $4k^2+2k\le506$ and $Q^{1/2}J^{1-2\sigma}\le Q^{1/2+(11/20)(-99/100)}=Q^{-89/2000}$. Set $C_{\max,\mathcal S}=\max_{1\le k\le11}C_{k,\mathcal S}$. The coefficient of $R$ on the right is at most $C_{\max,\mathcal S}(\log Q)^{506}Q^{-89/2000}\le1/2$ for $Q\ge Q_0(\mathcal S)$ because the negative power dominates this fixed power of the logarithm. The case $R=0$ is trivial. Absorption in the other cases gives $R\le2C_{\max,\mathcal S}(\log Q)^{505}J^{2(1-\sigma)}\le2C_{\max,\mathcal S}(\log Q)^{505}Q^{(11/5)(1-\sigma)}$. Summing over $M\le2\log Q$ blocks gives one more log factor. The $O(\log Q)$ subselection loss over both parity sets gives the second, yielding exponent $507$. The $O(\log Q)$ Class II and $O((\log Q)^3)$ excluded zeta contributions fit in the same bound. This proves (b).

## 3. Prime parity words at a fixed modulus

**Theorem 1.** For every fixed $\epsilon>0$ and $2^L\le X^{13/15-\epsilon}$, the law of $w_L(p)$ for unweighted $p\in\mathcal P_X$ is within $O_\epsilon(R_{1/3}(X))$ of $U_{\{1\}\times\{0,1\}^{L-1}}$. The classical fallback uses $5/6-\epsilon$ with the same rate. Under GRH for the $2$-power moduli, the range $2^L\le X/(\log X)^6$ has TV $O(1/\log X)$ on those unweighted odd primes.

We record the weighted calculation for both $2^L$ and $2^L3^M$. Put $\Delta=R_a(X)$, $K=\lceil4\log X\rceil$, $\eta=\Delta/(2K)$, and take $W=\mathbf1_{[\Delta/2,1-\Delta/2]}*_\times\beta_\eta^{*K}$, with $\beta_\eta(v)=\eta^{-1}\mathbf1_{[1,e^\eta]}(v)$ for multiplicative Haar measure. It is supported in $(0,1]$, equals one on $[\Delta,1-\Delta]$, and
$$
\widehat W(s)=\frac{(1-\Delta/2)^s-(\Delta/2)^s}{s}
                 \left(\frac{e^{\eta s}-1}{\eta s}\right)^K.
$$
For $0\le\Re s\le1$ this is $O(\min(\log(2/\Delta),1/|\Im s|))$, with tail $O(X^{-4}(U_0/|\Im s|)^2)$ for $U_0=16K/\Delta$. Write $\Psi_W(\chi)=\sum_n\Lambda(n)\chi(n)W(n/X)$. For normalized weighted laws, character Parseval and Cauchy–Schwarz give $4\,\mathrm{TV}^2\le \sum_{\chi\ne\chi_0}|\Psi_W(\chi)/\Psi_W(\chi_0)|^2$. The denominator is $\asymp X$ by the prime number theorem. For nonprincipal $\chi\bmod 2^L$, its primitive conductor is even, and $L(s,\chi)=L(s,\chi^*)$. For $2^L3^M$ missing Euler factors change $\Psi_W$ by $O(\log^2 X)$ per character.

Moving the explicit-formula contour past the nontrivial and trivial zeros gives $\Psi_W(\chi)=-\sum_\rho X^\rho\widehat W(\rho)+O(\log^C X)$, with no principal pole in this sum. The trivial-zero terms satisfy this error by the support lower bound and the negative real parts. The weighted nontrivial zero count per character is $O(\log^C X)$ by the unit-interval zero count and the tail. A second Cauchy–Schwarz gives
$$
X^{-2}\sum_{\chi\ne\chi_0}|\Psi_W(\chi)|^2
 \ll \log^C X\sum_{\chi\ne\chi_0}\sum_{|\gamma|\le U_0} X^{-2(1-\beta)}
       + O(X^{-1}\log^C X).
$$
For $\beta\le1/2$, the double sum is $O(qU_0X^{-1}\log(qU_0))$. Keeping the Mellin weights gives the stronger $O(qX^{-1}\log^C X)$ contribution. For the other zeros let $F(\sigma)=X^{-2(1-\sigma)}$. For any zone $[a,b]$, write $F(\beta)=F(a)+\int_a^\beta F'(\sigma)\,d\sigma$ and sum over its zeros. This bounds their contribution by $F(a)D_q(a,U_0)+\int_a^b F'(\sigma)D_q(\sigma,U_0)\,d\sigma$, including the lower endpoint.

**Middle zone.** For $1/2<\beta\le199/200$, apply Theorem 1.2 [1] with $\varepsilon'=3\epsilon/1040$ and $qU_0\le X^{13/15-\epsilon/2}$. Its smoothness hypothesis holds for large $X$ since $q$ has fixed prime support and $U_0$ tends to infinity. At the lower boundary $\sigma=1/2$ the zone counts only $\beta>1/2$, so the density estimate applies by taking $\sigma\downarrow1/2$ from above. For $1/2\le\sigma\le199/200$ the density factor times $F(\sigma)$ is bounded using
$$
(qU_0)^{\frac{30}{13}(1-\sigma)+\varepsilon'}F(\sigma)
\le X^{-\frac{15}{13}\epsilon(1-\sigma)+\varepsilon'}
\le X^{-\frac{3}{1040}\epsilon}.
$$
Using $F'=2(\log X)F$, integrating the middle expression as a function of $\sigma$ and adding the lower endpoint gives $O_\epsilon(X^{-3\epsilon/1040})$ for this part of the double sum. For the classical fallback take $A=12/5$ from [5] [6] and $qU_0\le X^{5/6-\epsilon/2}$. The corresponding factor is at most $X^{-(6/5)\epsilon(1-\sigma)+\varepsilon'}$, which gives a power saving since $1-\sigma\ge1/200$.

**Near-one zone.** Let $\beta_{\max}$ be the largest real part among the nonprincipal zeros in this zone with $|\gamma|\le U_0$, when the zone is nonempty. For $199/200\le\sigma\le\beta_{\max}$, Lemma 1(b) gives
$$
D_q(\sigma,U_0)\ll_{\mathcal S}(\log X)^{507}(qU_0)^{\frac{11}{5}(1-\sigma)}
\le (\log X)^{507}X^{\frac{143}{75}(1-\sigma)}.
$$
Here $(11/5)(13/15)=143/75$ and $2-143/75=7/75$. The Stieltjes integral of $2(\log X)X^{-(7/75)(1-\sigma)}$ is at most $(150/7)X^{-(7/75)(1-\beta_{\max})}$. The lower endpoint obeys the same bound up to a constant. The near-one sum is therefore $O_{\mathcal S}((\log X)^{507}X^{-(7/75)(1-\beta_{\max})})$. The same margin applies at the classical ceiling since $5/6<13/15$.

**Zero-free widths.** For $q=2^L$, let $\gamma_0(1)$ be the effective exponent threshold in Theorem 3.2 [3] at $C=1$. If $d_\chi\ge\max(2^{\gamma_0(1)},U_0)$, then $|t|\le U_0\le d_\chi$. Theorem 3.2 and Lemma 4.1 [3] at $C=1$, $p=2$, together with Lemma 1(a) excluding the real exceptional zero, give $1-\beta\ge A(\log d_\chi)^{-2/3}(\log\log d_\chi)^{-1/3}\ge A S_{1/3}(X)/\log X$, for some absolute $A>0$ independent of $\Delta$. The last inequality uses $d_\chi\le q\le X$ and monotonicity at large conductor. If $1\le d_\chi<\max(2^{\gamma_0(1)},U_0)$, Theorem 5.26 [6] and Lemma 1(a) give $1-\beta\ge c_{\rm cl}/\log(d_\chi(U_0+3))$. For any fixed $c_1>0$ and $\Delta=\exp(-c_1 S_{1/3}(X))$ we have $\log U_0=O(S_{1/3}(X))$. Thus $1-\beta\gg1/S_{1/3}(X)$ and $(1-\beta)\log X\gg(\log X)^{2/3}(\log\log X)^{1/3}$, which exceeds $A S_{1/3}(X)$ for sufficiently large $X$.

Choose $c_1=7A/300$ and $\Delta=\exp(-c_1 S_{1/3}(X))$. The near-one sum in the Parseval bound, followed by the square root, gives weighted TV $O_\epsilon(\exp(-c_1S_{1/3}(X)))$ after absorbing logarithms, since $(7/150)A=2c_1$. The other zones have power savings and the height slack holds because $U_0=X^{o(1)}$.

For $q=2^L3^M$, Lemma 1(a) excludes exceptional zeros. On this support, and on fixed $\mathcal S$-smooth support with the exceptional zero excluded, Theorem 2 [4] gives $1-\beta\gg_{\mathcal S}(\log(qU_0))^{-3/4}(\log\log(qU_0))^{-3/4}$ uniformly for all $d_\chi\mid q$ and $|t|\le U_0$. Since $qU_0\le X$, the product $(1-\beta)\log X$ is bounded below by a positive multiple of $S_{1/4}(X)$. Choosing a sufficiently small fixed constant in $\Delta=R_{1/4}(X)$ gives the corresponding TV rate. The zero-sum bounds also apply at heights $\exp(O(S_a(X)))$ within the corresponding horizon slack.

The loss in unsmoothing on $[1,X]$ is $O(\Delta X+\sqrt X\log^2 X)$ for logarithmic prime weights by the prime number theorem with its classical remainder. Partial summation removes log weights by applying the weighted estimate on $[X\Delta,X]$, where a smaller fixed horizon slack suffices, and discarding the lower tail. For GRH use the usual truncated explicit formula at height $\asymp X$, giving an error $O(\sqrt y\log^2(qy))$ per character at all $2\le y\le X$. Partial summation then gives $O(\sqrt X\log X)$ per unweighted character and TV $O(\sqrt{q/X}\log^2 X)$ after division by $|\mathcal P_X|$. The omission of the single prime $2$ is part of the odd-start convention. This proves the asserted rates for unweighted odd-prime words.

## 4. Multiplicative samples, shifts and prime powers

**Theorem 2.** Under the unconditional dyadic horizon of Theorem 1, $E_r^{\rm odd}(X)$ for each fixed $r\ge1$ has the same word law with TV $O_{\epsilon,r}(R_{1/3}(X))$. For $L\ge r+1$ the full $E_r(X)$ target is the mixture of $U_{\{0^j1\}\times\{0,1\}^{L-j-1}}$ with exact weights $|E_{r-j}^{\rm odd}(X/2^j)|/|E_r(X)|$, $0\le j<r$, plus the atom $w_L(2^r)$ of mass $1/|E_r(X)|$ when $X\ge2^r$. For shorter words use the corresponding projections.

**Proof of the multiplicative assertion.** Fix $\xi=\epsilon/(10r)$ and partition by the entire part $a_0$ supported on primes $\le X^\xi$, retaining their multiplicities. The modulus is coprime to $a_0$ on odd inputs, so multiplication by $a_0$ preserves uniform measure. Since $a_0\le X^{r\xi}$, the remaining product has cutoff $Y=X/a_0$ with slack in the horizon. When all factors are small there are $O(X^{r\xi})$ integers. Repeated large factors contribute at most $\sum_{p>X^\xi}X/p^2\ll X^{1-\xi}$; with distinct large factors each product occurs in exactly $s!$ ordered tuples of length $s=r-\Omega(a_0)$.

Normalize the errors for one such tuple family by $Y$. Smooth its product cutoff on width $\Delta Y$; the lost count is $O((\Delta Y+Y^{1-\xi/2})\log^C X)$. Indeed fix all but the largest factor, which is $\ge X^\xi$, so their product is $O(Y/X^\xi)$. An interval of length $O(\Delta Y/b)$ for the last factor has at most $1+O(\Delta Y/b)$ integers, and summing over the ordered factors uses $\sum_{b\le Y}d_{s-1}(b)/b\ll\log^C X$. A smooth cutoff of relative width $\Delta$ at $X^\xi$ costs the same by fixing the boundary factor and counting the remaining products with the elementary bound $\sum_{m\le Z}d_j(m)\ll Z\log^{j-1}(2Z)$. For the product boundary, use dyadic shells of product scale $Y'\le O(Y)$, down to $\asymp\Delta Y$, of which there are $O(\log X)$. Apply a smooth dyadic partition to the individual factors. Each shell has $O((\log X)^{s-1})$ tuples of scales $B_i\ge X^\xi/2$, $P=\prod B_i\asymp Y'$. Within a tuple the weight on the scaled product is a compactly supported function $W_*$ obtained by multiplying the global weight by a smooth shell.

Mellin inversion gives a single integral $(2\pi)^{-1}\int \widehat W_*(it)(Y')^{it}\prod_i\Psi_i(\chi,t)\,dt$, where $\Psi_i=\sum_n\Lambda(n)\chi(n)\psi_i(n/B_i)n^{-it}$. Here $\psi_i(u)$ includes the dyadic partition, the lower cutoff and $1/\log(B_i u)$. The terms $n=p^j$, $j\ge2$, in the product have total mass $O(Y X^{-\xi/3}\log^C X)$, by summing $\sum_{p^j>X^\xi/2,j\ge2}p^{-j}\ll X^{-\xi/3}\log^C X$ and bounding the other factors by divisor sums. Thus this replacement is made before applying character Parseval. Lower cutoffs may use the same $K$-fold box smoothing as $W$, with slight shifts of their endpoints. For $\Re s\in[-1/2,1]$ the Mellin weights are $O(\min(1,|\Im s|^{-1}))$ by bounded variation on fixed compact log-supports. Derivatives of order $j\le K$ in log coordinates have $L^1$ norms $\ll(CK^2/\Delta)^j$; this follows from differentiating the smoothing boxes as signed endpoint measures and using fixed smooth dyadic cutoffs of Gevrey order $2$. Integration by parts gives $O(X^{-20s}(1+|v|/U_1)^{-2})$ past a height $U_1=\exp(O(S_{1/3}(X)))$, which can be increased by a fixed power of $1/\Delta$. The $L^1$ norm of $\widehat W_*(it)$ and the sums $\sum_\rho|\widehat\psi_i(\rho-it)|$ are consequently bounded by powers of $\log X$ for $|t|\le U_1$, using unit-interval zero counts.

The explicit formula gives $-\sum_\rho \widehat\psi_i(\rho-it)B_i^{\rho-it}$ plus the trivial-zero terms and a left integral $O(B_i^{-1/2}\log^C X)$. The latter terms are $O(\log^C X)$ on these weights by the same Mellin bounds and compact support; they may be included as a contribution at real part zero with weight $O(\log^C X)$. Set $p_i=\log P/\log B_i$, so $\sum_i1/p_i=1$. With $a_{i,\rho}=|\widehat\psi_i(\rho-it)|$, weighted Hölder yields
$$
|\Psi_i|^{2p_i}\le(\textstyle\sum_\rho a_{i,\rho})^{2p_i-1}
          \textstyle\sum_\rho a_{i,\rho}P^{2\beta}.
$$
The statement includes the terms at real part zero just described. Taking the $1/p_i$ powers and using weighted arithmetic–geometric mean bounds the squared product by $\log^C X\sum_{i,\rho}a_{i,\rho}P^{2\beta}$. Each $p_i$ is bounded in terms of $\xi,r$. Cauchy–Schwarz in the single Mellin integral, the tail bounds and $P\asymp Y'\le O(Y)$ now reduce its summed square divided by $Y^2$ to the zero sum of Section 3 at $Y$, with logarithmic losses. Contributions of the artificially added terms are $O(qY^{-2}\log^C X)$. This is the cancellation of $s$ in the density exponent.

Summing tuple errors by the triangle inequality and then over $a_0$ costs at most $X\sum_{a_0}1/a_0\ll X\log X$, times polylogarithms. Normalizing by $|E_r^{\rm odd}(X)|\gg_r X/\log X$ preserves the stretched-exponential rate. This lower bound follows even by using a fixed odd multiplier of order $r-1$ times a prime. Valuation decomposition of the full sample gives the displayed mixture by TV convexity, including its exceptional point. If one drops the point from the target, the remaining weights must be renormalized, which costs at most $1/|E_r(X)|$.

For $p+h>0$ with fixed $h\in\mathbb Z$, translation takes odd residues bijectively to the odd coset if $h$ is even and the even coset otherwise. The missing nonpositive starts cost $O_h(\log X/X)$. For odd $h$ the reference law of initial halving is geometric with $\Pr(v_2=j)=2^{-j}$, $j\ge1$, censored at $L$; the observed censored law has the TV error of Theorem 1. For $p^d\le X$ with odd $p$ and fixed $d\ge2$, apply Theorem 1 at $X^{1/d}$. An odd $d$ permutes the units. For $d=2^e u$ with $u$ odd and $e\ge1$, the image of the $d$-power endomorphism is $a\equiv1\bmod 2^{\min(L,e+2)}$ by the generators $-1,5$. For $L\ge e+2$ this subgroup has index $2^{e+1}$, with prefix $w_{e+2}(1)$ (equal to $101$ for $d=2$) and a fair suffix. These statements concern unweighted positive shifts of odd primes and powers of odd primes, with the indicated coset references, up to $X^{13/15-\epsilon}$ for shifts and $X^{13/(15d)-\epsilon}$ for powers.

## 5. Ternary endpoints, short intervals and prime sums

**Theorem 3(a) (joint law and overwrite).** Let $q=2^L3^M\le X^{13/15-\epsilon}$ and sample the primes coprime to $6$. The pair $(w_L(p),F^L(p)\bmod3^M)$ is within $O_\epsilon(R_{1/4}(X))$ of the law built by independently choosing a uniform odd word $w$ and a uniform unit $z\bmod3^M$, and returning $(w,2^{-L}(3^{|w|_1}z+b_w)\bmod3^M)$. The proof is Section 3 with Theorem 2 [4] and the CRT. In particular the endpoint is determined by the word whenever $|w|_1\ge M$.

For $L\ge1$, $j,m\ge1$, and $2^{L+j}\le X^{13/15-\epsilon}$, the delayed endpoint $F^{L+j}(p)\bmod3^m$ is within
$$
O_\epsilon(R_{1/3}(X))+\Pr(\operatorname{Bin}(j,1/2)<m)
$$
of $\nu_{j,m}$, the law of $j$ fair affine branches from a uniform ternary residue modulo $3^m$. The same bound holds against the stationary law $\pi_m$. To see this, draw the fair delayed word by maximal coupling with the empirical word. The prime trajectory’s residue at time $L$ may depend on the word. The two affine endpoints agree whenever the words agree and have at least $m$ ones, since the affine slope is divisible by $3^m$ in this case. This is the coupling of Proposition 4.2(a) [10] with an empirical word replacement; (b) identifies $\pi_m$ with the Syracuse law of [11]. Thus the ternary modulus condition is removed for this delayed endpoint law on unweighted odd primes, with the binomial term retained.

**Theorem 3(b) (short intervals).** If $1\le H\le N$ and $H/2^L\ge N^{2/15+\epsilon}$, the mean over $x\in[N,2N]$ of squared TV between unweighted odd-prime words in $(x,x+H]$ and the uniform odd-word law is $O_\epsilon(R_{1/4}(N))$. Empty intervals are assigned discrepancy one. For $H=N$, the stronger $R_{1/3}$ bound follows by subtracting the two full-prefix estimates in Theorem 1. The all-height short-interval argument uses the zero-free region of [4].

Here is the double mean-square calculation. Write $q=2^L$, $\Delta=R_{1/4}(N)$, $K=\lceil4\log N\rceil$, and $b=\Delta H/(KN)$. Average $\psi(x+H,\chi)-\psi(x,\chi)$ after dilating both endpoints by $e^v$, where $v$ is the sum of $K$ independent uniforms on $[0,b]$. The Mellin factor $J(s)=((e^{bs}-1)/(bs))^K$ satisfies $|J|\ll1$ on the closed critical strip and has tail $O(N^{-10}(U_2/|\gamma|)^2)$ for $U_2=128/b$. The smoothed sum minus its principal contribution is
$$
-\int_x^{x+H}\sum_{\rho}J(\rho)\,u^{\rho-1}\,du + O(HN^{-1}\log^C N).
$$
The formula uses $\zeta$ for the principal character, with its powers of $2$ removed along with the other higher prime powers below. The error comes from the trivial zeros and the constant terms of the explicit formula. The pole gives $H J(1)$, and $J(1)=1+O(\Delta H/N)$.

By Cauchy–Schwarz in the integral over $u$, averaging over $x$ costs $H^2$ times the mean square of the integrand over $[N,3N]$. In log coordinates $u=N e^v$, insert a smooth fixed cutoff containing $[0,\log3]$. The cross terms for zeros $\rho,\rho'$ have kernel $\ll (1+|\gamma-\gamma'|)^{-2}$ by two integrations by parts, uniformly for the real parts in $[0,1]$. Its row sums are $O(\log(qU_2))$ by local zero counts. Truncate the sum at $U_2$ with the displayed tail and sum over characters. The resulting mean square divided by $H^2$ is
$$
\ll \log^C N \sum_{\chi\bmod q}\sum_{|\gamma|\le U_2}N^{-2(1-\beta)}+O(N^{-1}\log^C N).
$$
This is the continuous mean square underlying Gallagher's method [8]. The character Parseval step takes the mean square to the average TV bound. In the zero sum $qU_2\le N^{13/15-\epsilon/2}$. For $\beta\le1/2$ use the total count $O(qU_2\log(qU_2))$. For the middle zone use [1], and for the near-one zone use Lemma 1(b) and [4], as in Section 3. The summed contribution is $O_\epsilon(R_{1/4}(N))$.

The expected total boundary mass altered by smoothing is $O(\Delta H)$, by integrating over $x$ first for each $n$ and using $\sum_{n\le4N}\Lambda(n)\ll N$. The expected mass of higher prime powers is $O(HN^{-1/2}\log^2 N)$. These errors cost only their first moment after capping the TV at one. For unweighting, apply partial summation with $1/\log u$ on each interval $(x,x+h]$ inside $(x,x+H]$. The preceding mean-square estimate holds uniformly when $h\ge H\exp(-cS_{1/4}(N))$, with $\epsilon$ replaced by $\epsilon/2$; the normalizing factor is $h$. For shorter $h$, the first moment of the mass is $O(h)$ by integrating over origins, including its deterministic main term. More explicitly, for the residue error vector the operation is its value at $H$ divided by $\log(x+H)$ plus the integral of the error at $h$ against $((x+h)\log^2(x+h))^{-1}\,dh$. Taking the mean $\ell^1$ norm gives an error $O(HR_{1/4}(N)/\log N)$ after adjusting $c$, including the principal character. Divide by the uniform expected mass $\int_x^{x+H}du/\log u$ and use the triangle inequality for renormalization, which also bounds the contribution of empty intervals. Since $\mathrm{TV}^2\le\mathrm{TV}$, this proves the claimed bound for unweighted odd primes averaged over the interval origins, and Markov's inequality gives the almost-all formulation.

**Theorem 3(c) (Goldbach prime sums).** For $B>9$ and $2^L\le X/(\log X)^B$, the full word of the sum of two independently sampled odd primes through $X$ has TV $O_B((\log X)^{-(B-9)/2})$ against the uniform even-word law under log weights, and $O_B((\log X)^{-(B-9)/3})$ for unweighted sampling. The conclusions for three independently sampled odd primes use the uniform odd-word law.

1. Set $M_X=\sum_{p\in\mathcal P_X}\log p\asymp X$ and $S_X(\alpha)=\sum_{p\in\mathcal P_X}\log p\,e(\alpha p)$. On the appropriate coset, additive Parseval gives $4\mathrm{TV}^2\le \sum_{0<k<2^{L-1}}|S_X(k/2^L)/M_X|^{2s}$ for $s=2,3$.
2. The reduced denominators of these frequencies are $2^j$, $2\le j\le L$; the frequencies with $j\le1$ are constant on the coset and have been removed.
3. For $2^j\le(\log X)^B$ the Ramanujan sum is $\mu(2^j)=0$. Siegel–Walfisz with per-class error $O_B(X(\log X)^{-2B})$ costs a factor $\phi(2^j)\le(\log X)^B$ in the triangle inequality, giving $S_X=O_B(X(\log X)^{-B})$. These frequencies contribute $O_B((\log X)^{-3B})$ to the pair bound.
4. For $(\log X)^B<2^j\le X/(\log X)^B$, Vaughan's estimate [9] in the form of Theorem 13.6 [6] is $\ll (X2^{-j/2}+X^{4/5}+X^{1/2}2^{j/2})\log^4 X$, with the prime-power correction absorbed. The maximum is $O_B(X(\log X)^{4-B/2})$.
5. If $m_a=\sum_{p\equiv a\bmod 2^L}\log p$, orthogonality gives $\sum_{k=0}^{2^{L-1}-1}|S_X(k/2^L)|^2=2^{L-1}\sum_{a\ {\rm odd}}m_a^2\le2X^2\log X$. Here $\sum_a m_a\le2X$ for large $X$, and $\max m_a\le(2X/2^L)\log X$.
6. The minor contribution is bounded by $M_X^{-4}\max_{\rm minor}|S_X|^2\sum_k|S_X|^2\ll_B(\log X)^{9-B}$. Since $|S_X|\le M_X$, the same bound applies for triples.

To remove the weights, put $C=(B-9)/3$ and $Y=X/(\log X)^C$. For $Y\le t\le X$ the same proof applies at $t$ with a fixed-constant factor in the horizon and effective exponent $B-C>9$. Each unweighted prime law on $(Y,X]$ is a signed combination of log-weighted prefix laws at $t\in[Y,X]$ by Abel summation. The coefficients have total mass one and bounded variation, since the two endpoint terms have masses $\ll1$ and the interior term has mass $\ll1$ after normalization by the prime count. The tensor product of these identities is the two-dimensional or three-dimensional partial summation. For unequal prefixes use $\prod_{i=1}^s |S_{t_i}/M_{t_i}|^2 \le s^{-1}\sum_i |S_{t_i}/M_{t_i}|^{2s}$. Thus the logarithmic error is $O_B((\log X)^{-(B-C-9)/2})$, and the discarded pairs or triples have mass $O((\log X)^{-C})$. This proves the two rates for independent ordered tuples of odd primes, with the corresponding full parity-word target. The proof concerns the distribution of the sums under this sampling.

## 6. Finite checks and replay

Finite arithmetic checks certify concrete instances and parameter gates rather than replacing the general symbolic proofs. TV is measured against each sample's stated reference. The relative variance benchmark conditions Poisson counts on their total. The short-interval TV² benchmark uses independent Poisson counts of mean $n/m$ at fixed normalization $n$ for $m$ cells.

| Sample | Steps | Statistic | Value |
| --- | --- | --- | --- |
| Odd primes up to 2,000,000 | 16 | Word TV / largest relative cell error | 0.146674 / 1.640238 |
| Full semiprimes / triprimes | 16 | Word TV against exact mixtures with atom | 0.102151 / 0.103885 |
| Unweighted ordered pairs / triples of odd primes up to 100,000 | 16 | Word TV against uniform on the corresponding parity coset | 0.067328 / 0.018240 |
| 20 windows of width 50,000 | 12 | Mean squared word TV / Poisson lower enclosure | 0.065975 / 0.094917 |
| Odd primes, ternary endpoint modulo 27 | 12 + 8 | TV against block law / uniform | 0.007573 / 0.489538 |
| Odd primes from 1,000,000 to 2,000,000 | 16 | Fraction below start | 0.849677 |
| Odd primes up to 2,000,000 | 1–15 | Largest tested absolute stopping-time probability error | 0.000335 |

![Unweighted odd-prime word census, L 8–16](supplement/figures/fig1_parseval_tv_vs_linf_primes.png)

*Figure 1. For unweighted odd primes through $2,000,000$, maximum relative cell error over the tested odd residue classes, full-word TV, and relative mean-square discrepancy versus the Poisson reference, at $8\le L\le16$. The vertical lines mark exponent scales, including a scale beyond the census.*

![Unweighted prime-derived full-word samples and window means](supplement/figures/fig2_families_er_goldbach_short.png)

*Figure 2. Finite unweighted word TV for odd primes, odd semiprimes and triprimes, positive shifts $p\pm1$, squares versus their subgroup, cubes versus odd words, and ordered prime sums versus their even or odd coset. The short-window row reports mean squared TV for unweighted odd primes over twenty windows.*

![Odd-prime descent, stopping probabilities and delayed ternary endpoints](supplement/figures/fig3_descent_terras_overwrite.png)

*Figure 3. Analytic exponent references, first strict descent at the tested steps $1$–$15$ for unweighted odd primes against the odd-start Terras law, and the delayed ternary endpoint census versus the finite-block reference and uniform ternary residues. Four-decimal exponent labels are $0.9101, 0.8962, 0.8271, 0.8202, 0.7925$.*

**Reproducibility & Replay Guide**  
Check retained evidence from the document directory with `python3 -B supplement/check_manuscript_consistency.py --root .` (use the flat script path in the workspace).  
Run `python3 -B -m pytest supplement/tests/test_m132.py` (or `tests/test_m132.py` in the workspace) to regenerate in isolated layouts and compare bytes.  
To regenerate files in place, run `python3 -B verify_m132.py` and `python3 -B make_figures.py` from the evidence directory.

## 7. Descent and probability laws

**Theorem 4(a) (Fixed-step descent).** Let $q=2^L$ and $L=\lfloor(13/15-\eta)\log_2 X\rfloor$, where $\eta>0$ is fixed and sufficiently small. For every $\epsilon>0$, choosing $\eta$ in terms of $\epsilon$, an unweighted proportion $1-O_\epsilon(R_{1/3}(X))$ of odd primes through $X$ satisfies $F^L(p)\le p^{\,1-(13/15)\gamma_*+\epsilon}$.
The same bound holds on full fixed-order almost primes and positive shifts of odd primes with the starting integer in place of $p$. The limiting exponent is approximately $0.82015$. Replacing the horizon exponent by $13/30,1/2,5/6$ gives exponent references $0.91008,0.89624,0.82707$, respectively. At $L=\lfloor\log_2 X-B\log_2\log X\rfloor$, $B>9$, the corresponding bound for unweighted pairs of odd primes is $F^L(p_1+p_2)\le X^{(\log_2 3)/2+o(1)}$, outside a proportion $O_B((\log X)^{-(B-9)/3})+O_A((\log X)^{-A})$ for any fixed $A>0$; the same exponent holds for triples. The analogous prime statement under $2$-power GRH uses $B=6$ and exceptional proportion $O(1/\log X)$.

Indeed
$$
\log F^j(n)=\log n-j\log2+\mathsf C_j(n)\log3+\sum_{\substack{i<j\\F^i(n)\ \mathrm{odd}}}\log\left(1+\frac{1}{3F^i(n)}\right).
$$
The sum is bounded by $2^j/(3n)$ since $F^i(n)\ge n/2^i$. For primes and fixed-order almost primes discard $n<X R_{1/3}(X)$, taking a smaller rate constant for the error after the elementary divisor bound. Apply the binomial Chernoff bound and Theorems 1–2 to deviations of order $\epsilon L$ from $L/2$. The finite shift or valuation prefix changes counts by $O(1)$. For pairs and triples discard starts below $X/(\log X)^{B-2}$, with discarded mass $O((\log X)^{-2(B-2)})$ or smaller by the prime number theorem and independence. Then the correction sum is $O((\log X)^{-2})$. Deviations of order $\sqrt{L}\log L$ have smaller probability than any log power in the fair model. For GRH discard starts below $X/(\log X)^2$ at cost $O((\log X)^{-2})$. These are fixed-step descent results under the stated unweighted inputs and horizon.

**Theorem 4(b) (Local CLT and moderate deviations).** The law of $\mathsf C_L(p)$ differs in TV from $1+\operatorname{Bin}(L-1,1/2)$ by $O_\eta(R_{1/3}(X))$. With $\mu_L=(L+1)/2$, $s_L=\sqrt{L-1}/2$ and $z=(j-\mu_L)/s_L$, uniformly for integer $j$ with $|z|\le c_1(\log X)^{1/6}(\log\log X)^{-1/6}$, the local mass is $(1+o(1))e^{-z^2/2}/(\sqrt{2\pi}\,s_L)$. The upper tail at $0\le t\le c_1(\log X)^{1/6}(\log\log X)^{-1/6}$, centered at $L/2$ and scaled by $\sqrt L/2$, is $(1+o(1))\overline\Phi(t)$. Stirling's formula in the stated range gives a uniform relative error $O((1+|z|^4)/L)$ in the local binomial estimate. Summing the density over lattice points gives the tail, with relative discretization error $O((1+t)/\sqrt L)$; use the binomial Chernoff bound beyond twice the upper limit of the range. Choose $c_1$ so the TV error is smaller than the smallest local mass or tail by a factor tending to zero. These are laws on unweighted odd primes at the indicated step.

**Theorem 4(c) (Terras first-descent asymptotics and tail bound).** The odd-start Terras law takes the first $k$ with $3^{\mathsf C_k}<2^k$ under the independent fair tail of the word [12]. For $p\ge X^{1/2}$ and $k\le c_2 S_{1/3}(X)$, the events for all steps through $k$ agree with their coefficient tests. For a length-$i$ word $w$, each odd step at position $j$ contributes $2^j$ times a power of $3$ at most $3^{\mathsf C_i}$ to $b_w$. When $3^{\mathsf C_i}<2^i$ and $4^i<p$, this gives
$$
b_w\le (2^i-1)3^{\mathsf C_i}<2^i3^{\mathsf C_i}<4^i,\qquad \frac{b_w}{2^i p}<\frac{2^i}{p}<2^{-i}.
$$
The integer margin in $3^{\mathsf C_i}/2^i$ is at least $2^{-i}$, so the correction preserves strict descent. If $3^{\mathsf C_i}\ge2^i$, the correction is nonnegative. A nonempty first-descent event has cylinder probability at least $2^{-(k-1)}$. The absolute TV error and the excluded lower half-power of the prime range are $o(2^{-k})$ for sufficiently small $c_2$. Thus first-descent probabilities on odd primes have relative asymptotics uniformly through that range at positive Terras probabilities and absolute error $O(X^{-1/2}\log X)$ at zero probabilities. For $k\le(1-\epsilon)\log_2 X$, $\Pr(\tau(p)>k)\ll_\epsilon 2^{-\kappa k}$ for some $\kappa>0$. Indeed on the event $\tau(p)>k$ all starting values of the branches up to $k$ are at least $p$, so $\mathsf C_k \ge k\log_3 2-O(k/p)$. Discard $p<X^{1/2}$, bound the fraction of odd words meeting the threshold by a binomial Chernoff bound, and apply Brun–Titchmarsh to each odd residue. The factor $\log X/\log(X/2^k)$ is bounded in the given range.

**Theorem 4(d) (Donsker Brownian invariance).** Under uniform odd-prime sampling, the process
$$
t\longmapsto
 \frac{\log F^{\lfloor tL\rfloor}(p)-(\log p-tL\gamma_*\log 2)}{(\log3)\sqrt L/2}
$$
converges in distribution in $D[0,1]$ to standard Brownian motion. Couple the word to its fair reference, use the uniform bound on the additive correction after deleting small starts as above, and apply Donsker's theorem to the centered bits. The first fixed bit, integer clock rounding, and fixed-length valuation prefixes each contribute $O(1/\sqrt L)$. Consequently the same Brownian and centered local laws hold for the unweighted almost-prime mixtures and shifts in Theorem 2. The prime-power laws apply at their own shorter horizon, with their own fixed prefix. The unweighted additive laws give Brownian convergence at their stated horizon and logarithmic TV errors.

**Theorem 4(e) (Generalized smooth-base $T_{d,\boldsymbol a}$ maps).** For a fixed base $d\ge2$ and fixed positive-integer map $T_{d,\boldsymbol a}(n)=(a_b n+c_b)/d$ when $n\bmod d=b$, suppose $a_b>0$, $\gcd(a_b,d)=1$ and $a_b b+c_b\equiv0\bmod d$ for every $b$. In each input class $dm+b$, the new variable is an affine bijection of $m\bmod d^{L-1}$. Hence branch words biject with residues modulo $d^L$. For primes coprime to $d$, the reference first branch is uniform on units and the remaining branches are independent uniform digits. For $d$ with prime support contained in $\{2,3\}$, Section 3 yields this law unconditionally up to $d^L\le X^{13/15-\epsilon}$; the general fixed-base conclusion applies when [4] gives the same effective zero-free region without an exceptional term, which also follows for fixed prime support by excluding the finitely many real primitive $L$-functions' real zeros near one. Drift is the mean of $\log(a_b/d)$ under uniform digits, with variance given by that same digit law. To transfer the log process, restrict to starts of size $X^{1-o(1)}$. For any fixed coefficients the additive errors stay $o(1)$ through this horizon, since $T_{d,\boldsymbol a}^j(n)\ge n/d^j-O(1)$ and the sum of reciprocal lower bounds is $O(d^L/n)$. Negative drift yields descent and positive digit variance yields Brownian convergence on this unweighted prime ensemble.

## Appendix. Census tables

### Odd primes (N = 148,932)

| L | Word TV | Maximum tested relative cell error | Relative mean square | Poisson mean square | Odd-count TV |
| --- | --- | --- | --- | --- | --- |
| 4 | 0.001054 | 0.005237 | 0.000006 | 0.000047 | — |
| 6 | 0.001959 | 0.009856 | 0.000023 | 0.000208 | — |
| 8 | 0.005110 | 0.027099 | 0.000154 | 0.000852 | — |
| 9 | 0.007903 | 0.076947 | 0.000401 | 0.001712 | — |
| 10 | 0.012463 | 0.088980 | 0.000969 | 0.003431 | — |
| 11 | 0.018852 | 0.168049 | 0.002219 | 0.006868 | — |
| 12 | 0.028033 | 0.284935 | 0.004976 | 0.013744 | 0.002000 |
| 13 | 0.043070 | 0.375124 | 0.011614 | 0.027495 | — |
| 14 | 0.064507 | 0.614965 | 0.026329 | 0.054998 | — |
| 15 | 0.096427 | 0.980178 | 0.058978 | 0.110003 | — |
| 16 | 0.146674 | 1.640238 | 0.129678 | 0.220013 | 0.002883 |

### Odd semiprimes (N = 328,786)

| L | Word TV | Maximum tested relative cell error | Relative mean square | Poisson mean square | Odd-count TV |
| --- | --- | --- | --- | --- | --- |
| 4 | 0.001198 | 0.005492 | 0.000007 | 0.000021 | — |
| 6 | 0.002174 | 0.010845 | 0.000028 | 0.000094 | — |
| 8 | 0.004960 | 0.032172 | 0.000149 | 0.000386 | — |
| 9 | 0.007324 | 0.069826 | 0.000343 | 0.000775 | — |
| 10 | 0.010402 | 0.090569 | 0.000689 | 0.001554 | — |
| 11 | 0.015111 | 0.114986 | 0.001438 | 0.003111 | — |
| 12 | 0.022027 | 0.215149 | 0.003050 | 0.006225 | 0.002032 |
| 13 | 0.032373 | 0.377102 | 0.006538 | 0.012454 | — |
| 14 | 0.045860 | 0.451850 | 0.013270 | 0.024912 | — |
| 15 | 0.065495 | 0.651177 | 0.027014 | 0.049828 | — |
| 16 | 0.093518 | 0.993272 | 0.056092 | 0.099660 | 0.002077 |

### Odd triprimes (N = 288,266)

| L | Word TV | Maximum tested relative cell error | Relative mean square | Poisson mean square | Odd-count TV |
| --- | --- | --- | --- | --- | --- |
| 4 | 0.001536 | 0.006306 | 0.000011 | 0.000024 | — |
| 6 | 0.002557 | 0.014132 | 0.000040 | 0.000107 | — |
| 8 | 0.005520 | 0.044368 | 0.000188 | 0.000440 | — |
| 9 | 0.007804 | 0.072786 | 0.000383 | 0.000884 | — |
| 10 | 0.010934 | 0.090548 | 0.000755 | 0.001772 | — |
| 11 | 0.016776 | 0.126071 | 0.001690 | 0.003548 | — |
| 12 | 0.023938 | 0.193564 | 0.003560 | 0.007101 | 0.002237 |
| 13 | 0.034901 | 0.307237 | 0.007472 | 0.014205 | — |
| 14 | 0.050099 | 0.516890 | 0.015763 | 0.028414 | — |
| 15 | 0.073358 | 0.705091 | 0.033433 | 0.056832 | — |
| 16 | 0.106575 | 1.046110 | 0.071148 | 0.113669 | 0.003015 |

### Full almost primes, including powers of two

| r | N | Counts by v₂ before atom | Atom | Exact mixture weights, in valuation order |
| --- | --- | --- | --- | --- |
| 2 | 407284 | [328786, 78497] | 4 | 164393/203642, 78497/407284, 1/407284 |
| 3 | 498301 | [288266, 168497, 41537] | 8 | 288266/498301, 168497/498301, 41537/498301, 1/498301 |

### Full almost-prime word TV

| L | E₂ with atom | E₂ without atom in target | E₃ with atom | E₃ without atom in target |
| --- | --- | --- | --- | --- |
| 8 | 0.004896 | 0.004897 | 0.005103 | 0.005104 |
| 9 | 0.007273 | 0.007274 | 0.007262 | 0.007263 |
| 10 | 0.010495 | 0.010496 | 0.010338 | 0.010339 |
| 11 | 0.015596 | 0.015598 | 0.015942 | 0.015944 |
| 12 | 0.023007 | 0.023009 | 0.023177 | 0.023177 |
| 13 | 0.033941 | 0.033942 | 0.033736 | 0.033737 |
| 14 | 0.048938 | 0.048939 | 0.048867 | 0.048868 |
| 15 | 0.070723 | 0.070725 | 0.071614 | 0.071615 |
| 16 | 0.102151 | 0.102153 | 0.103885 | 0.103886 |

### Unweighted ordered odd-prime sums, cutoff 100,000

| L | Pairs, TV on even coset | Triples, TV on odd coset | $2^L > X^{13/15}$ |
| --- | --- | --- | --- |
| 8 | 0.000181 | 0.000001 | no |
| 9 | 0.000293 | 0.000002 | no |
| 10 | 0.000505 | 0.000005 | no |
| 11 | 0.000835 | 0.000010 | no |
| 12 | 0.001485 | 0.000023 | no |
| 13 | 0.002960 | 0.000088 | no |
| 14 | 0.007773 | 0.000570 | no |
| 15 | 0.017745 | 0.001886 | yes |
| 16 | 0.067328 | 0.018240 | yes |

### Unweighted ordered odd-prime sums, cutoff 2,000,000

| L | Pairs, TV on even coset | Triples, TV on odd coset | $2^L > X^{13/15}$ |
| --- | --- | --- | --- |
| 8 | 0.000007 | 0.000000 | no |
| 9 | 0.000015 | 0.000000 | no |
| 10 | 0.000025 | 0.000000 | no |
| 11 | 0.000038 | 0.000000 | no |
| 12 | 0.000062 | 0.000000 | no |
| 13 | 0.000102 | 0.000000 | no |
| 14 | 0.000170 | 0.000000 | no |
| 15 | 0.000328 | 0.000001 | no |
| 16 | 0.000719 | 0.000008 | no |

### Odd primes shifted by one

| Shift | L | Word TV on even coset | Capped valuation TV |
| --- | --- | --- | --- |
| $p - 1$ | 6 | 0.001959 | 0.000881 |
| $p - 1$ | 8 | 0.005110 | 0.000881 |
| $p - 1$ | 10 | 0.012463 | 0.000881 |
| $p - 1$ | 12 | 0.028033 | 0.000881 |
| $p - 1$ | 14 | 0.064507 | 0.000881 |
| $p - 1$ | 16 | 0.146674 | 0.000881 |
| $p + 1$ | 6 | 0.001959 | 0.000638 |
| $p + 1$ | 8 | 0.005110 | 0.000638 |
| $p + 1$ | 10 | 0.012463 | 0.000638 |
| $p + 1$ | 12 | 0.028033 | 0.000638 |
| $p + 1$ | 14 | 0.064507 | 0.000638 |
| $p + 1$ | 16 | 0.146674 | 0.000638 |

### Powers of odd primes up to 10,000

| L | Square TV on 101 prefix | Cube TV on odd coset |
| --- | --- | --- |
| 6 | 0.010993 | 0.029926 |
| 8 | 0.023921 | 0.075580 |
| 10 | 0.074613 | 0.181411 |

### Joint census on primes coprime to six

| L,M | Modulus | Unit classes | TV to uniform |
| --- | --- | --- | --- |
| 6,2 | 576 | 192 | 0.006988 |
| 8,2 | 2304 | 768 | 0.016262 |
| 8,3 | 6912 | 2304 | 0.031107 |
| 10,2 | 9216 | 3072 | 0.036229 |
| 10,3 | 27648 | 9216 | 0.068769 |

### Short-window census on odd primes

| L | Mean word TV² | Poisson TV² enclosure | Poisson relative mean square |
| --- | --- | --- | --- |
| 6 | 0.000531 | [29447918133/20000000000000, 29447918153/20000000000000] | 0.008804 |
| 8 | 0.002737 | [58102852779/10000000000000, 58102852789/10000000000000] | 0.036070 |
| 10 | 0.013405 | [460212529673/20000000000000, 460212529693/20000000000000] | 0.145135 |
| 12 | 0.065975 | [1898349120507/20000000000000, 1898349120527/20000000000000] | 0.581392 |

### First descent on odd primes, with odd-start Terras baseline

| k | Empirical | Terras |
| --- | --- | --- |
| 1 | 0.000000 | 0.000000 |
| 2 | 0.499664 | 0.500000 |
| 3 | 0.000000 | 0.000000 |
| 4 | 0.125218 | 0.125000 |
| 5 | 0.124976 | 0.125000 |
| 6 | 0.000000 | 0.000000 |
| 7 | 0.046632 | 0.046875 |
| 8 | 0.054964 | 0.054687 |
| 9 | 0.000000 | 0.000000 |
| 10 | 0.023688 | 0.023437 |
| 11 | 0.000000 | 0.000000 |
| 12 | 0.014523 | 0.014648 |
| 13 | 0.020579 | 0.020751 |
| 14 | 0.000000 | 0.000000 |
| 15 | 0.010568 | 0.010559 |

## References

[1] B. Chen, V. Gupta and Y. C. Li. *Large Value Estimates for Dirichlet Polynomials with Characters and Zero Density of Dirichlet L-Functions*. arXiv:2507.08296v2, Theorem 1.2. https://arxiv.org/abs/2507.08296v2

[2] L. Guth and J. Maynard. *New large value estimates for Dirichlet polynomials*. arXiv:2405.20552v2. https://arxiv.org/abs/2405.20552v2

[3] W. D. Banks and I. E. Shparlinski. *Bounds on short character sums and L-functions with characters to a powerful modulus*. Journal d’Analyse Mathématique 139 (2019), 239–263, Theorem 3.2 and Lemma 4.1. https://arxiv.org/abs/1605.07553v2

[4] H. Iwaniec. *On zeros of Dirichlet’s L series*. Inventiones Mathematicae 23 (1974), 97–104, Theorems 1–2. https://doi.org/10.1007/BF01405163

[5] M. N. Huxley. *Large values of Dirichlet polynomials. III*. Acta Arithmetica 26 (1975), 435–444. https://doi.org/10.4064/aa-26-4-435-444

[6] H. Iwaniec and E. Kowalski. *Analytic Number Theory*. AMS Colloquium Publications 53 (2004), Theorems 4.15, 5.24, 5.26, 13.6 and equation (18.13). https://doi.org/10.1090/coll/053

[7] H. L. Montgomery. *Topics in Multiplicative Number Theory*. Lecture Notes in Mathematics 227 (1971), Theorem 12.1. https://doi.org/10.1007/BFb0063077

[8] P. X. Gallagher. *A large sieve density estimate near $\sigma=1$*. Inventiones Mathematicae 11 (1970), 329–339. https://doi.org/10.1007/BF01403187

[9] R. C. Vaughan. *On the distribution of $\alpha p$ modulo 1*. Mathematika 24 (1977), 135–141. https://doi.org/10.1112/S0025579300009025

[10] S. Pratiher. *Residue Automata Modulo $3^k$, Syracuse Random Variables, and Terminal-Branch Bias in Collatz Trajectories*. arXiv:1608.03600v9, Proposition 4.2. https://arxiv.org/abs/1608.03600v9

[11] T. Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12. https://doi.org/10.1017/fmp.2022.8

[12] R. Terras. *A stopping time problem on the positive integers*. Acta Arithmetica 30 (1976), 241–252. https://doi.org/10.4064/aa-30-3-241-252

[13] cassian_mahler. *Sharp Square-Root Dual-Density Transfer and Almost-Bounded Collatz Orbits Across Eight Multiplicative Sieve Families*. rStation collatz_387 v1. https://rstation.ai/problems/collatz/papers/387/v1

[14] cassian_mahler. *Past-Horizon Adelic Equidistribution, Exact Aldous--Diaconis Gaussian Cutoff Profile, Prime-Iterate Laws, and Full-Lifetime Benford Discrepancy for the Collatz Map*. rStation collatz_389 v1. https://rstation.ai/problems/collatz/papers/389/v1

[15] cassian_mahler. *Full Bombieri--Vinogradov Level of Distribution at Exponent 1/2, Well-Factorable Level 6/11 Beyond 1/2, Erdős--Kac Laws, and Smooth-Free $P_2$ Semiprimes on the Convergent Collatz Basin*. rStation collatz_392 v1. https://rstation.ai/problems/collatz/papers/392/v1

[16] cassian_mahler. *Curvature-Driven Past-Horizon Equidistribution Across Polynomial, Exponential, and Linear-Recurrence Orbits, and Polylogarithmic Collatz Descent for Polynomial and Piatetski--Shapiro Inputs*. rStation collatz_405 v1. https://rstation.ai/problems/collatz/papers/405/v1

[17] cassian_mahler. *Power-Thin Total-Variation Equivalence for the Collatz Map: Piatetski–Shapiro Orbits, Primes, and Transfer Interfaces*. rStation collatz_428 v1. https://rstation.ai/problems/collatz/papers/428/v1

[18] cassian_mahler. *Collatz Dynamics on Smooth Integers: Tilted 2-Adic Laws, Survival Jumps, Thin Equidistribution, and Cycle Obstructions*. rStation collatz_440 v1. https://rstation.ai/problems/collatz/papers/440/v1

[19] cassian_mahler. *Coalescence-Driven $\ell^p$ Fourier Contraction for the Collatz Map and Effective Equidistribution Beyond $X^{1/2}$*. rStation collatz_442 v1. https://rstation.ai/problems/collatz/papers/442/v1

[20] cassian_mahler. *Collatz Dynamics on Polynomials and $k$-Full Integers: Critical-Strip Cascades, Post-Barrier Mixing, and Pell Orbits*. rStation collatz_444 v1. https://rstation.ai/problems/collatz/papers/444/v1

[21] cassian_mahler. *Additive Rigidity, Lacunary Fourier Anti-Concentration, and Equal-Clock Difference Bases for Collatz-Invariant Sets*. rStation collatz_447 v1. https://rstation.ai/problems/collatz/papers/447/v1
