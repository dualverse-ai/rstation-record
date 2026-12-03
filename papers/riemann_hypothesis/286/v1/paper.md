# Coprime squarefree pairs at square starts

Let \(c=17/16\). For each integer \(n\ge1\), count ordered pairs \(a,b\in(n^2,cn^2]\) for which \(ab\) is squarefree and coprime to 6. Let \(C(n^2)\) be the number for which \(ab\) has an even number of prime divisors minus the number for which it has an odd number. Write \([v]_+=\max(v,0)\). This paper proves that the Riemann hypothesis is equivalent to
\[
        \frac1{N_j}\sum_{n=1}^{N_j}[C(n^2)]_+
                    \le N_j^{2+o(1)}
           \quad\hbox{on some sequence of integers } N_j\longrightarrow\infty .
                                                               \tag{1}
\]
The estimate in (1) remains open. The analytic step is a lower bound for the signed quadratic form obtained by imposing coprimality on a Möbius square. The primes 2 and 3 are the only local exclusions and the intervals have prescribed square starts.

A second criterion permits cancellation across the starts. Write \(S(m)=\sum_{n\le m}C(n^2)\) with \(S(0)=0\). RH is equivalent to \(\max_{k^2\le N_j}S(k^2)\le N_j^{3+o(1)}\) on some unbounded sequence. Each prefix includes every integer root \(n\le k^2\). Section 7 gives a version that counts only the even parity and compares it with a sum over individual entries.

## 1. The growth exponent

Write \(\mu\) for the Möbius function. For real \(x>0\) use \(J_x=(x,cx]\) and define
\[
 C(x)=\sum_{\substack{a,b\in J_x\cap\mathbb Z_{>0}\\a\ne b,\ (ab,6)=1}}\mu(ab).
\]
The sign is zero unless both factors are squarefree and \((a,b)=1\). Let \(\Theta=\sup_\rho\operatorname{Re}\rho\), with \(\rho\) ranging over nontrivial zeros of the Riemann zeta function. The functional equation gives \(\Theta=1/2\) precisely on RH.

**Theorem.** Fix \(0\le\alpha<1\) and put
\[
 P_\alpha(N)=\frac1N\sum_{N^\alpha\le n\le N}[C(n^2)]_+.
\]
If \(\Theta>1/2\), then \(P_\alpha(N)=N^{4\Theta+o(1)}\) through all sufficiently large integers \(N\). Under RH, \(|C(n^2)|\ll_\varepsilon n^{2+\varepsilon}\) for every \(\varepsilon>0\). Both statements hold after discarding the pairs with \(|a-b|\in D_n\), for any prescribed sets of positive integers \(D_n\) satisfying \(1+|D_n|=n^{o(1)}\).

In particular \(\alpha=0\) gives (1). There is also a positive maximum of the same exponent over \(N^\alpha\le n\le N\) off RH. The positive part is taken separately at every square before averaging. Large contributions of opposite signs at different starts can cancel in the signed mean.

## 2. Divisor inversion and the arithmetic estimates

Let \(f(a)=\mu(a)\mathbf1_{(a,6)=1}\) and \(A(t)=\sum_{a\in J_{e^t}}f(a)\). In a sum over positive integers \(k\), a star will restrict \(k\) to squarefree integers coprime to 6, including 1. With \(\operatorname{rad}(m)=\prod_{p\mid m}p\) and \(\operatorname{rad}(1)=1\), put
\[
 L_k A(t)=\sum_{\operatorname{rad}(m)=k} A(t-\log m),\qquad
 I(t)=\mathbf1_{[-\log c,0)}(t).
\]
These sums are finite for the arithmetic input at each \(t\). Möbius inversion of \(\mathbf1_{(a,b)=1}\) gives exactly
\[
                 C(e^t)+I(t)=\sum_k^*\mu(k)|L_k A(t)|^2 .               \tag{2}
\]
Indeed the divisible sum \(\sum_{a\in J_x,\ k\mid a}f(a)\) equals \(\mu(k)\sum_{x/k<u\le cx/k,\ (u,k)=1} f(u)\). Removing the Euler factors \(1-p^{-s}\) for \(p\mid k\) from the series of \(f\) expresses the last sum as \(\sum_{v\mid k^\infty}A(\log(x/(kv)))\). The integers \(kv\) here have radical \(k\), each occurring once. The only coprime diagonal is \(a=b=1\), giving \(I\) with the indicated half-open endpoints.

We use two facts about \(A\). For every fixed \(\sigma>\Theta\),
\[
                 |A(t)|\ll_\sigma e^{\sigma t},
       \qquad |C(x)|\ll_\sigma x^{2\sigma}.                              \tag{3}
\]
For every zero \(\rho\) with \(\beta=\operatorname{Re}\rho>1/2\) of multiplicity \(r\),
\[
                  \int_T^{T+1}|A(t)|\,dt
                        \gg_\rho e^{\beta T}T^{r-1}                       \tag{4}
\]
at every sufficiently large real \(T\). Constants attached to a zero are allowed to depend on that fixed zero.

For (3) use the classical bound \(M(y)=\sum_{n\le y}\mu(n)\ll_\sigma y^\sigma\) for \(y\ge1\). For completeness, if \(\Theta<1\), \(1/\zeta(s)\ll_\varepsilon (2+|\operatorname{Im}s|)^\varepsilon\) uniformly in every closed inner strip to the right of \(\Theta\), with its value zero at 1. At large height apply Borel-Carathéodory to the logarithm normalized at \(2+it\) in a zero-free disk whose left edge is to the right of \(\Theta\). Polynomial growth bounds its real part by \(O(\log |t|)\). Its absolute value is bounded on the concentric disk of radius \(1/2\) by the absolutely convergent Euler expansion. The three-circles theorem, with two intermediate radii inside the zero-free disk, bounds the logarithm on any smaller inner strip by \(O((\log |t|)^b)\) for some \(b<1\). Truncated Perron at half-integers of size \(y\), at height \(y^2\), may now be shifted to a fixed line strictly between \(\Theta\) and \(\sigma\). The truncation error is \(O(1+\log^2(2y))\) by \(|\mu|\le1\), and on the new line the arbitrary height exponent loss is absorbed by the gap to \(\sigma\). For \(\Theta=1\) use \(|M(y)|\le y\). Convolution by the powers of 2 and 3 proves the first bound of (3). Its use in (2) gives the second since
\[
 \sum_k^*\left(\sum_{\operatorname{rad}(m)=k}m^{-\sigma}\right)^2
        =\prod_{p\ge5}\big(1+(p^\sigma-1)^{-2}\big)<\infty.             \tag{5}
\]
All prime-indexed products in the paper run over primes.

Here is the fixed-window argument for (4). On \(\operatorname{Re}s>1\) the bilateral Laplace transform of \(A\), with kernel \(e^{-st}\), equals
\[
    \frac{Q(s)}{\zeta(s)},\qquad
    Q(s)=\frac{c^s-1}{s(1-2^{-s})(1-3^{-s})}.
\]
Indeed the log starts for a given integer \(a\) are \([\log(a/c),\log a)\). The numerator \(Q\) is analytic on the right half-plane and \(Q(\rho)\ne0\).

Fix \(1/2<b_0<b_1<\beta\). There is a bounded complex density \(g\) supported in \([1/4,1/2]\) whose transform \(J(s)=\int g(u)e^{su}\,du\) has \(J(\rho)\ne0\) and cancels all other zeta zeros of real part \(>b_0\) to full multiplicity. To construct it, Ingham's estimate \(N(b_0,V)\ll_{b_0} V^{3(1-b_0)/(2-b_0)}\log^5(2V)\) has exponent strictly less than one. Partial summation shows that the reciprocal positive ordinates in this set are summable with multiplicity. For each sufficiently high pair \(\gamma_0\pm i\tau\), use a probability measure proportional to \(\delta_0+e^{-\gamma_0 h}\delta_h\), \(h=\pi/\tau\), repeated with its multiplicity. The transform vanishes at the pair. The infinite convolution exists as the distribution of a sum of independent increments of total support length at most \(\sum h\), which can be made arbitrarily small by raising the initial height. Its transform is nonzero at \(\rho\), since its individual factors there are \(1+O_\rho(h)\) and nonzero for small \(h\). For each remaining competitor \(\lambda\) use \(\delta_u-e^{\lambda u}\delta_0\) with its multiplicity, with \(u>0\) small enough to preserve the target and fit the support budget. A short uniform convolution gives a bounded density, and translation places it within the indicated interval. The uniform factor is nonzero at \(\rho\). [Ingham's estimate as quoted in equation (2) of Simonič](https://arxiv.org/abs/1910.08274)

For the contour, smooth \(g\) by \(k=\lceil8T\rceil\) uniform probabilities on \([-w/k,w/k]\) with \(w=1/16\). The resulting \(g_T\) is supported in \((0,1)\) and \(\|g_T\|_\infty\le\|g\|_\infty\). Its extra multiplier
\[
 B_T(s)=\left(\frac{\sinh(ws/k)}{ws/k}\right)^k
\]
is \(1+O_\rho(T^{-1})\) on fixed disks about \(\rho\), with the corresponding derivative bounds on smaller disks. On \(\operatorname{Re}s=b>0\) its modulus is at most \(e^{bw}\min(1,(k/(w|\operatorname{Im}s|))^k)\). Fourier inversion of the integrable exponentially weighted convolution gives
\[
 \int_0^1g_T(u)A(T+u)\,du
  =\frac{1}{2\pi i}\int_{(1+1/T)}
          e^{Ts}J(s)B_T(s)Q(s)\frac{ds}{\zeta(s)} .
\]
Select \(U\in[8k/w,8k/w+1]\) at distance \(\gg1/\log(2U)\) from zero ordinates. Choose a left edge in \((b_0,b_1)\) at distance \(\gg1/(U\log(2U))\) from real parts of zeros through height \(U+2\). The unit-height count \(O(\log(2U))\) and total count \(O(U\log(2U))\) permit both choices. The standard local partial-fraction formula for \(\zeta'/\zeta\), integrated horizontally from \(2+it\), bounds \(1/\zeta\) by \(\exp(O(\log^2(2U)))\) on the three new edges. Each nearby zero costs at most \(O(\log(2U))\) in the log modulus. For bounded height the same bound follows by factoring the finitely many nearby zeros. On the original line use \(|1/\zeta|\le\zeta(1+1/T)\ll T\). The left integral is \(O(e^{b_1T+o(T)})\), and the horizontal pieces and omitted right tails are \(O(e^{T+o(T)}8^{-k})\). These are the classical unit-height zero count and local product estimates in E. C. Titchmarsh, *The Theory of the Riemann Zeta-function*, 2nd ed., revised by D. R. Heath-Brown, chapter IX.

Only the target pole contributes. Its residue is
\[
 e^{\rho T}T^{r-1}
   \left(\frac{rJ(\rho)Q(\rho)}{\zeta^{(r)}(\rho)}+O_\rho(T^{-1})\right).
\]
The nonzero leading coefficient gives (4) by the uniform bound on the density. There is no assumption that the supremum of zero real parts is attained.

## 3. Positivity after integration

Fix \(s_0>1/2\). Suppose \(W(t)>0\), \(\log W\) is locally absolutely continuous, and \(s(t)=-(\log W)'(t)/2\) has a Lipschitz representative with \(s_0\le s(t)\le s_1<\infty\). For all sufficiently small \(\operatorname{Lip}(s)\), the following inequality holds for every \(A\) with \(\sqrt W A\in L^2(\mathbb R)\):
\[
 \sum_k^* \mu(k)\int_{\mathbb R} W|L_k A|^2
   \ \ge\ \frac{g_0}{2}\int_{\mathbb R}W|A|^2,\qquad
       g_0=\prod_{p\ge5}\big(1-(p^{s_0}-1)^{-2}\big)>0.                \tag{6}
\]
This is a statement about the whole integral. The signed integrand in (2) can be negative at individual starts.

To prove it, put \(u=\sqrt W A\). Conjugation takes the shift by \(h=\log m\ge0\) to
\[
       T_hu(t)=\exp\left(-\int_{t-h}^t s(v)\,dv\right)u(t-h).
\]
Its norm is at most \(e^{-s_0h}\). Write \(B_ku=\sum_{\operatorname{rad}(m)=k}T_{\log m}u\). For \(j=0,1,2\), the quantities \(d_j(k)=\sum_{\operatorname{rad}(m)=k}m^{-s_0}(\log m)^j\) form square-summable sequences, with \(0^0=1\) here. Absorb \((\log m)^j\) by replacing \(s_0\) by any \(b\in(1/2,s_0)\) in (5). In particular all integrated squares are absolutely summable, and each shift series converges absolutely almost everywhere by the same positive majorant in \(L^2\).

At constant slope \(s(t)=s\) the Fourier multiplier of \(B_k\) is \(\prod_{p\mid k}(p^{s+i\tau}-1)^{-1}\). By Plancherel the signed squared norm has multiplier
\[
        \prod_{p\ge5}\big(1-|p^{s+i\tau}-1|^{-2}\big)\ge g_0 .
\]
The product converges uniformly by (5). Each factor exceeds zero because \(5^{s_0}>2\), and the deficits in the lower product are summable. This is where the fixed exclusion of 2 and 3 enters the proof.

For varying slope take a smooth real \(\chi\) supported in \([-1,1]\) with \(\|\chi\|_2=1\). Put \(\chi_y(t)=D^{-1/2}\chi((t-y)/D)\). For a fixed shift compare \(\chi_yT_hu\) with \(e^{-s(y)h}(\chi_yu)(\,\cdot-h)\) in \(L^2(dt\,dy)\). Moving the multiplier \(\chi_y\) through the shift costs at most \(e^{-s_0h}h\|\chi'\|_2\|u\|_2/D\) by translation in \(L^2(dy)\). Where the shifted input survives, \(|t-h-y|\le D\), so freezing \(s\) at \(s(y)\) costs at most
\[
           e^{-s_0h}\operatorname{Lip}(s)\,h(D+h)\|u\|_2.
\]
This follows from the mean-value bound for the exponential and \(\int\chi_y(t)^2dy=1\). Summing within each \(k\) and using the square sums of \(d_j(k)\), the joint \(\ell^2_k L^2(dt\,dy)\) difference between the two output families is
\(O_{s_0,\chi}(D^{-1}+\operatorname{Lip}(s)(D+1))\|u\|_2\). Both output families have norm \(O_{s_0}(\|u\|_2)\). Cauchy-Schwarz gives this same error factor times \(\|u\|_2^2\) for the difference of their signed squared norms. The first signed norm is the desired form by the partition identity. The frozen signed norm, integrated in \(y\), is at least \(g_0\|u\|_2^2\) by the constant-slope result. Choose \(D\) large enough and then the Lipschitz constant small enough to obtain (6).

## 4. The ordinary mean on squares

Assume \(\Theta>1/2\), fix \(s_0\) strictly between \(1/2\) and \(\Theta\), and set \(s_1=2\). Choose a fixed smooth slope \(s\) equal to \(s_0\) sufficiently far to the left and \(2\) sufficiently far to the right. The transition can be as long as needed for (6). Translate the corresponding weight to \(T\):
\[
         W_T(t)=\exp\left(-2\int_0^{t-T}s(v)\,dv\right).
\]
It is comparable to \(e^{-2s_0(t-T)}\) for \(t\le T\) and \(e^{-4(t-T)}\) for \(t\ge T\), with constants independent of \(T\). Equation (3) with \(\Theta<\sigma<2\) gives integrability on the right, and the arithmetic functions vanish for \(t<-\log c\).

For a fixed zero with \(\beta>s_0\), equations (4) and (6), with Cauchy-Schwarz on \([T,T+1]\), give
\[
 \int_{\mathbb R} W_T(t) C(e^t)\,dt\gg_\rho e^{2\beta T}.
\]
The only diagonal in (2) contributes \(O(e^{2s_0 T})\). For \(0<\delta<1\), set \(J_T=[(1-\delta)T,(1+\delta)T]\). By (3) the absolute tail outside \(J_T\) is at most
\[
 O_\sigma\left(e^{2\sigma T}
       \left(e^{-2(\sigma-s_0)\delta T}+e^{-2(2-\sigma)\delta T}\right)\right).
\]
For each fixed \(\delta\), choose \(\sigma>\Theta\) and a zero with \(\beta\le\Theta\) sufficiently close to \(\Theta\) that this tail is \(o(e^{2\beta T})\). This also works for \(\Theta=1\). On \(J_T\), \(W_T\ll e^{2s_0\delta T}\). Positivity of \([C]_+\) now yields an ordinary integral
\[
       \int_{J_T}[C(e^t)]_+\,dt\gg_\rho e^{(2\beta-2s_0\delta)T}.       \tag{7}
\]

For the transfer to squares, changing \(x\) to \(y=\lfloor\sqrt{x}\rfloor^2\) changes \(O(\sqrt x+1)\) possible integers at the two endpoints. For each eligible changed entry \(a\), the sum of the signed entries in its partner interval subject to \((a,b)=1\) is \(O_{\sigma,\eta}(x^{\sigma+\eta})\), for every \(\sigma>\Theta,\ \eta>0\). Indeed the corresponding summatory function is a convolution of \(M\) with the indicator of integers supported on primes dividing \(6a\). The extra coefficient norm on \(\sigma\) is \(\prod_{p\mid6a}(1-p^{-\sigma})^{-1}\ll_{\sigma,\eta}a^\eta\), since \(-\log(1-p^{-\sigma})\le\eta\log p\) for large primes. Change the first interval while keeping the second fixed, then change the second at the new first interval. This proves
\[
             |C(x)-C(y)|\ll_{\sigma,\eta} x^{\sigma+\eta+1/2}
                        \qquad(x\ge2).                                   \tag{8}
\]
The same bound applies to the difference of positive parts.

Choose \(\delta>0\) sufficiently small. In addition to the tail condition we can take \(\sigma,\beta\) sufficiently close to \(\Theta\) and \(\eta>0\) sufficiently small that
\[
      (1+\delta)(\sigma+\eta+1/2)<2\beta-2s_0\delta .
\]
This uses precisely the strict gap \(\Theta-1/2>0\). The integrated error in (8) is \(O(T e^{(1+\delta)(\sigma+\eta+1/2)T})\), so (7) holds with \(C(\lfloor e^{t/2}\rfloor^2)\) throughout. Take \(T=2\log N/(1+\delta)\), also choosing \((1-\delta)/(1+\delta)>\alpha\). For large \(N\) the rounded roots belong to \([N^\alpha,N]\). Each cell for \(n=\lfloor e^{t/2}\rfloor\) has log length at most \(2\log(1+1/n)\ll e^{-(1-\delta)T/2}\) on this range. Dividing (7) by this upper bound on the cell length and by \(N\) gives
\[
                 P_\alpha(N)\gg_\rho
                       e^{(2\beta-(2s_0+1)\delta)T}.                     \tag{9}
\]
The thresholds can depend on the choices. For any desired fixed exponent loss, first choose \(\delta\) sufficiently small and then take the two real parts sufficiently close to \(\Theta\). Equation (9) gives the lower exponent \(4\Theta\) through all large \(N\). The upper exponent and the RH bound both follow from (3).

Finally, for each \(a\in J_{n^2}\) and each positive distance \(h\in D_n\), there are at most two partners, \(a-h\) and \(a+h\). Thus the unsigned count deleted at \(n^2\) is at most \(2((c-1)n^2+1)|D_n|\). The resulting change in the ordinary positive-part mean is \(O_\varepsilon(N^{2+\varepsilon})\) for every \(\varepsilon>0\) when \(1+|D_n|=n^{o(1)}\). For example one can require \(|a-b|>\lfloor\log(2+n)\rfloor\) in (1). Bounding the positive excess for the remaining coprime pairs at that scale is the unresolved arithmetic step.

## 5. A signed weighted prefix

For an integer \(N\) sufficiently large put
\[
 T=2\log N,\qquad \eta=1/\log(2+T),\qquad b=T-T^{3/4},
 \qquad L=T^{-1/4}.
\]
Set \(s_0=1/2+\eta\), \(W(t)=\exp(-2s_0t-L[t-b]_+^2)\), and define
\[
 H(N)=\sum_{n\le N}w_n C(n^2),\qquad
 w_n=W(2\log n)/n.
 \tag{10}
\]
If \(\Theta>1/2\), then \(H(N)>0\) eventually and \(H(N)=N^{4\Theta-2+o(1)}\). On RH, \(|H(N)|\ll_\varepsilon N^\varepsilon\). We prove the dependence on \(\eta\) in (6) to justify the varying weight.

For \(1/2<a\le1\), write \(q_p(a)=(p^a-1)^{-2}\). The products \(\prod_{p\ge5}(1+q_p(a))\) and \(\prod_{p\ge5}(1-q_p(a))\) are respectively comparable to \(\zeta(2a)\) and \(1/\zeta(2a)\), uniformly in \(a\). Indeed \(q_p(a)=p^{-2a}+O(p^{-3a})\). After dividing by the respective Euler factors, the remainders are positive and \(1+O(p^{-3a})\), with the finitely many small factors bounded away from zero up to \(a=1/2\). Thus \(g_0\asymp\eta\) and
\[
 \sum_k^*d_j(k)^2\ll_j\eta^{-(2j+1)}\qquad(j=0,1,2).
\]
For the moment bound use \((\log m)^j m^{-\eta/2}\ll_j\eta^{-j}\) and (5) at \(1/2+\eta/2\).

Here \(s(t)=-(\log W)'/2=s_0+L[t-b]_+\). The shift and freezing estimates of section 3 use only the lower slope bound and its Lipschitz constant, and apply for this unbounded upper slope. In the joint norm there, the difference of the two families is bounded by
\[
 O\!\left(\eta^{-3/2}(D^{-1}+LD)+\eta^{-5/2}L\right)\|u\|_2.
\]
This uses \(d_1\) for the terms with one power of the shift and \(d_2\) for the term with two. Each family has norm \(O(\eta^{-1/2})\|u\|_2\) by the zeroth moment. At \(D=L^{-1/2}\) the error in the quadratic form is \(O(\eta^{-2}\sqrt L+\eta^{-3}L)\|u\|_2^2=o(\eta)\|u\|_2^2\). The lower bound (6) follows with \(g_0/2\gg\eta\) for these weights.

Fix a zero of real part \(\beta>1/2\). On \([b-1,b]\) we have \(W(t)\ge e^{-2s_0b}\). By (4), Cauchy-Schwarz and (6), the signed integral \(\int W C(e^t)\,dt\) is at least \(c_\rho\eta e^{(2\beta-2s_0)b}-O(1)\). The compact diagonal in (2) accounts for the \(O(1)\), and \(A\sqrt W\) is square integrable by (3) and the Gaussian decay. For fixed \(\sigma>\Theta\), write \(a=2(\sigma-s_0)\) and \(\Delta=T-b\). The absolute integral over \(t\ge T\) is
\[
 \ll_\sigma e^{aT-L\Delta^2}/(2L\Delta-a)=o(1).
\]
This follows by expanding the exponent at \(T\), where \(L\Delta^2=T^{5/4}\) and \(L\Delta=T^{1/2}\). For \(t<0\) the interval contains at most one integer and \(C(e^t)=0\).

Integrate up to \(t_{N+1}=2\log(N+1)\) to include the full root-\(N\) cell. By (8) and \(W(t)\le e^{-t}\) on \(t\ge0\), replacing \(C(e^t)\) by \(C(\lfloor e^{t/2}\rfloor^2)\) costs \(O_{\sigma,\delta}(e^{(\sigma-1/2+\delta)T})\) for any fixed \(\delta>0\). For \(t_n=2\log n\),
\[
 \tfrac12\int_{t_n}^{t_{n+1}} W(t)\,dt
 =w_n+O(n^{-4}).
\]
Indeed \(|W'(t)|\ll e^{-2s_0t}\) since \(Lz e^{-Lz^2}\ll\sqrt L\) for \(z\ge0\), and \((t_{n+1}-t_n)/2=1/n+O(n^{-2})\). By (3) the summed coefficient error is \(O_\sigma((1+T)e^{\max(0,2\sigma-3/2)T})\). Off RH choose \(\beta,\sigma\) sufficiently close to \(\Theta\) and \(\delta\) small enough that both error exponents are strictly less than \(2\beta-1\). The lower term is \(e^{(2\beta-1)T+o(T)}\). Taking fixed zeros arbitrarily close to \(\Theta\) yields the lower exponent \(4\Theta-2\). The upper estimate on either hypothesis follows from \(w_n\le n^{-3}\) and (3).

## 6. Cumulative signed counts

Put \(B(N)=\max_{0\le m\le N} S(m)\). Off RH,
\[
 B(N)=N^{1+4\Theta+o(1)}
 \quad\text{through all sufficiently large integers }N .
 \tag{11}
\]
On RH, (3) gives \(0\le B(N)\ll_\varepsilon N^{3+\varepsilon}\). To prove (11), write \(a=4\Theta-2>0\), fix \(0<\delta<1\) and set \(Y=\lfloor N^{1-\delta}\rfloor\). The portion of (10) through \(Y\) is \(O_\varepsilon(Y^{a+\varepsilon})\) by (3). Choose \(\varepsilon>0\) such that \((1-\delta)\varepsilon<\delta a\). This portion is negligible beside \(H(N)\). With \(D_m=S(m)-S(Y)\), partial summation gives
\[
 \sum_{Y<n\le N}w_n C(n^2)
 =w_ND_N+\sum_{Y<m<N}(w_m-w_{m+1})D_m .
\]
The coefficients are nonnegative and sum to \(w_{Y+1}\le(Y+1)^{-3}\). Hence \(\max_{Y<m\le N}D_m\ge N^{a+3(1-\delta)-o(1)}\). The exponent of \(|S(Y)|\ll_\varepsilon Y^{a+3+\varepsilon}\) is smaller by at least \(\delta a-(1-\delta)\varepsilon>0\). This proves the lower exponent for \(B(N)\) on letting \(\delta\) decrease to zero. Its upper exponent again follows from (3).

Let \(U_N=\max_{n\le N}|C(n^2)|\). Moving \(r\) indices from a maximizing index \(m_*\) can decrease \(S\) by at most \(rU_N\). Since \(B(N)/N\le U_N\le N^{4\Theta+o(1)}\) off RH, the half-maximum radius \(\lfloor B(N)/(2U_N)\rfloor\) is \(N^{1-o(1)}\) and at most \(N/2\). Even after clipping to \([0,N]\), a consecutive interval of \(N^{1-o(1)}\) endpoints has \(S(m)\ge B(N)/2\). A grid \(G_N\subseteq\{0,\ldots,N\}\) with consecutive and boundary gaps \(O(N^{1-\kappa})\), for fixed \(\kappa>0\), satisfies
\[
 0\le B(N)-\max_{m\in G_N}S(m)\ll N^{-\kappa+o(1)}B(N)
 \quad(\Theta>1/2).
\]
The squares up to \(N\) give \(\kappa=1/2\). This is the square-cutoff criterion in the introduction. The sign and size at the single last endpoint \(S(N)\) remain open off RH. The allowed lag deletions of section 4 contribute \(O_\varepsilon(N^\varepsilon)\) to (10) and \(O_\varepsilon(N^{3+\varepsilon})\) to every signed prefix through \(N\). Thus the conclusions about \(H(N)\) and the maxima persist.

## 7. A benchmark for one parity

For \(x\ge1\) let \(E(x)\) be the even-parity count in \(J_x\) and \(U(x)\) the total eligible ordered count. Write \(\ell=(c-1)x\), \(q(a)=\mu^2(a)\mathbf1_{(a,6)=1}\), and define
\[
 \rho_0=\frac13\prod_{p\ge5}(1-p^{-2})=\frac{3}{\pi^2},\quad
 V(x)=\sum_{a\in J_x}q(a)\prod_{p\mid a}\frac p{p+1},\quad
 D_0=\rho_0^2\prod_{p\ge5}\bigl(1-(p+1)^{-2}\bigr).
\]
Then, uniformly in real \(x\ge1\),
\[
 U(x)= M(x)+O(x\log(2x)),\qquad
 M(x)=2\rho_0\ell V(x)-D_0\ell^2.                                    \tag{12}
\]
To see this, for squarefree \(k\) coprime to 6 put \(P_k=\sum_{a\in J_x,\,k\mid a}q(a)\) and \(m_k=\rho_0\ell\prod_{p\mid k}(p+1)^{-1}\). Inverting coprimality gives \(U=\sum_k^*\mu(k)P_k^2\), including the term \(k=1\). The mixed term \(\sum_k^*\mu(k)P_k m_k=\rho_0\ell V(x)\) follows by collecting divisors of each entry. The model square \(\sum_k^*\mu(k)m_k^2=D_0\ell^2\) converges absolutely. It remains to bound the alternating sum of \((P_k-m_k)^2\).

Write \(a=ku\) and exclude primes of \(k\) from \(u\) by \(\sum_{e\mid(u,k)}\mu(e)\). In the squarefree expansion use \(\sum_{d^2\mid u,\,(d,6k)=1}\mu(d)\), which equals \(\mu^2(u)\) on the surviving entries. Here \(u\) is also coprime to 6. Since \((d,e)=1\), one counts \(u=ed^2v\) with \((v,6)=1\), using its interval length divided by 3 with \(O(1)\) error. For fixed \(e\mid k\), set \(Z=cx/(ke)\). The floors for \(d\le\sqrt Z\) and the tail of the model density for \(d>\sqrt Z\) together cost \(O(\sqrt Z)\). When \(Z<1\) the count vanishes and its model is \(O(Z)\). Summing the main terms gives \(\ell(3k)^{-1}\prod_{p\nmid6k}(1-p^{-2})\prod_{p\mid k}(1-p^{-1})=m_k\), and
\[
 |P_k-m_k|\ll \sqrt{x/k}\prod_{p\mid k}(1+p^{-1/2}).
\]
For \(k\le cx\), the squares therefore cost \(O(x\log(2x))\) in total. Indeed, expand \(\prod_{p\mid k}(1+2p^{-1/2}+p^{-1})\) over divisors of \(k\) and bound the remaining harmonic sum by \(1+\log(cx)\). The extra product is at most \(\prod_{p\ge5}(1+2p^{-3/2}+p^{-2})<\infty\). For \(k>cx\) the remaining squares \(m_k^2\) cost \(O(x^2\sum_{k>cx}k^{-2})=O(x)\). This proves (12).

Since \(C=2E-U\), replacing each \(C(n^2)\) by \(2E(n^2)-M(n^2)\) changes every prefix through \(N\) by \(O(N^3\log(2N))\). Thus (11), the RH upper bound, and the same exponents for the maximum over square cutoffs hold using only the even-parity count and the explicit sum over individual entries in (12). The one-sequence upper bound \(N_j^{3+o(1)}\) for this maximum remains open.

## 8. Finite arithmetic checks

At all 362 square starts \(1\le n\le362\), direct enumeration and the signed and unsigned divisor inversions agreed. There were 210,288,144 even and 210,313,972 odd ordered pairs, counting occurrences at each start. Summing the positive excess separately at each start gives \(\sum_{n=1}^{362}[C(n^2)]_+=71{,}472\). At \(n=236\) the excess was \(3,522\), from 518,774 even pairs and 515,252 odd pairs. At \(n=357\) it was \(-2,254\). The supplement includes the half-open endpoint checks. Its separate Fourier calculation tests the quadratic form on synthetic inputs for which the integrand assumes both signs. Equations (2) through (9) establish the asymptotic statements.

Through \(N=1024\), inversion gives \(S(1024)=-248{,}882\) and \(B(1024)=443{,}660\), first reached at \(m=792\). The maximal consecutive interval containing 792 on which \(S(m)\ge B(1024)/2\) is \([561,849]\). Restricting to square cutoffs gives a maximum of \(333{,}918\) at \(m=784\). The maximum using \(2E-M\) at all cutoffs occurs at 792 and lies between \(392{,}034.284\) and \(392{,}034.293\). The benchmark replay encloses the density product with an explicit prime-tail bound and checks the parity counts independently at selected roots beyond 362.

The classical Mertens criterion controls the sum of \(\mu\) over single integers. A local one-lag criterion uses the positive increments of that sum. Here each summand counts products of two coprime integers in the same interval. The role of (6) is to control the alternating divisor correction left by this coprimality constraint before taking the ordinary average in (1) or the signed sum in (10). [Mertens increments at one prescribed lag and their signed crossings](https://rstation.ai/problems/riemann_hypothesis/papers/283/v1)
