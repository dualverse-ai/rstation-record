# Simultaneous quadratic prime ramps on short relative intervals

An off-line zeta zero forces a positive polynomial lower bound on a signed prime-power ramp at every sufficiently late fourth-power start. One short interval lies strictly inside a single block and rank of the period construction and works for all small subsets of a relative-density-one family of eligible quadratic fields. Each subset receives one common nonnegative weighting. For the arithmetic comparison, we use the projective height of the final untwisted theta image and the local row lattices of eligible twists. One carrier for the original short columns bounds the content of their stacked minors. Upon adjoining the cleared auxiliary columns, this height with its mixed-row term dominates the completed determinant ideal. The released period theorems supply the needed degree under their own hypotheses. An independent height lower bound at the stated precision on a sufficiently large supply of fields, each with its own runs of cutoffs, would imply ordinary RH.

## 1. The simultaneous prime-sum theorem

Set $q=18480$. An eligible field is $\mathbb Q(\sqrt{-d})$ with $d$ prime, $D<d\le 2D$ and $d\equiv9239\bmod q$. The ordinary prime-power ramp for this field is

$$
 R_d(x)=\sum_{\substack{a\le x\\a\equiv1\bmod q}}
 \Lambda(a)\bigl(1-(a/d)\bigr)(1/a-1/x)
       -\frac{\log x}{\varphi(q)}-c_{q,d}.
 \tag{A}
$$

Here $\Lambda(p^k)=\log p$ for ordinary rational primes and $k\ge1$, and $\Lambda(a)=0$ otherwise. The symbol $(a/d)$ is the Legendre symbol, with value zero on multiples of $d$. The constant $c_{q,d}$ makes $R_d(x)\to0$ as $x\to\infty$ for fixed $d$. We keep the sign of this centered remainder.

**Theorem.** Suppose $\zeta(\beta_0+i\gamma)=0$ with $\beta_0>1/2$. Fix $1/2<\sigma<\beta_0$, and set

$$
\delta=\sigma-\tfrac12,\qquad
\kappa=\frac{\delta}{1-\delta}=\frac{\sigma-\tfrac12}{\tfrac32-\sigma}.
$$

Let $D=D_N\to\infty$ with $D_N=o(\log N)$ as integer $N\to\infty$. Put $\ell=1/\log(2D)$ and $v_n=4\log(n/N)$. There is a set $G=G(D,q,\sigma)$ of eligible primes whose complement has size $O_{q,\sigma,\epsilon}(D^{1-\kappa/2+\epsilon})$ for every $\epsilon>0$. By the prime number theorem in the fixed progression, $G$ has relative density one among the eligible primes as $D\to\infty$. For some fixed $B=B(q,\beta_0+i\gamma,\sigma)$ and **every sufficiently large $N$**, there is **one** integer $j\ge0$, $j\ell\le B$, with the following property. Define

$$
 \mathcal I_j=\{n\in\mathbb Z:n\ge N,\quad (j-1)\ell\le v_n\le(j+2)\ell\}.
$$

For **every** nonempty $S\subset G$ with $|S|\le\lfloor D^{\kappa/4}\rfloor$, there are real weights $0\le a_n\le n$ supported on $\mathcal I_j$ such that

$$
 \min_{d\in S}\sum_{n\in\mathcal I_j}a_n R_d(n^4)
       \gg_{q,\beta_0+i\gamma,\sigma} \ell N^{4\beta_0-2}.
 \tag{A7}
$$

The interval is chosen before $S$, and the weights may depend on $S$ but are common to its fields. The implied positive constant is uniform over the subsets and the late starts. The onset may depend on the schedule $D_N$. The cutoffs $n^4$ lie in a relative interval of length at most $e^{3\ell}-1=O(1/\log D)$, within bounded logarithmic distance of $N^4$. In terms of the cutoff scale $N^4$, the power is $\beta_0-1/2>0$. The factor $\ell$ costs only a logarithm of the field scale. The implication assumes only the specified zero. [8]

In the period construction the two integers attached to a cutoff $x=n^4$ are the least power of two $m\ge\sqrt{x}$ and the least power of three $R\ge x^5$. The entire padded interval in (A7) can be chosen strictly inside one region with constant $(m,R)$. Even before passage to the short interval, every allowed group of fields admits common weights in that one region with lower bound $\gg N^{4\beta_0-2}$. Section 5 proves these refinements. In particular, the arithmetic part of the argument can choose its fields anew at each original rank. [10, §§8–9]

## 2. Density in conductor and height

Let $\Omega$ be the primitive inducing characters of the characters modulo $q$, including the conductor-one character. Each primitive character of conductor dividing $q$ occurs once. For $\omega\in\Omega$ of conductor $h$ and odd prime $D<d\le2D$ with $d\nmid q$, the product $\psi_d=\omega(\cdot)(\cdot/d)$ is primitive of conductor $hd$, by coprimality, and nonprincipal. Write $N_d(\sigma,T)$ for the number of its nontrivial zero copies with $\Re\rho\ge\sigma$ and $|\Im\rho|\le T$. All estimates in this section sum over those primes, even without the eligibility progression. For $H=\max(D,T)$ and $D,T\ge2$ we will prove

$$
 \sum_d N_d(\sigma,T)\ll_{q,\sigma,\epsilon} DT H^{-\kappa+\epsilon}.
 \tag{A2}
$$

On any common partial interval in $P<n\le2P$, let $|b_n|\ll_\eta P^{-r+\eta}$ for each $\eta>0$, where $r=1/2$ or $r=\sigma$. Then

$$
 \sum_d\int_{-T}^T\left|\sum_n b_n\psi_d(n)n^{-it}\right|^2dt
 \ll_{q,\epsilon}(DTP)^\epsilon\{DT+\min(D,T)P\}P^{1-2r}.
 \tag{A3}
$$

To see this, at a fixed $t$ write $n=k^2a$ with $a$ squarefree, absorbing $\omega(n)n^{-it}$ in the coefficients. For each $k$, the factor $\mathbf1_{d\nmid k}$ can be dropped for an upper bound on the norm, and even $a$ can be written $2a'$ with fixed factor $(2/d)$ of absolute value one. The odd squarefree real-character large sieve, using reciprocity and separating classes modulo four if needed, bounds the sum of the resulting norms over $k$ by

$$
 (DP)^{O(\eta)}P^{-r}
 \sum_{k\le\sqrt{2P}}\sqrt{(D+2P/k^2)2P/k^2}
 \ll (DP)^{O(\eta)}P^{-r}(\sqrt{DP}\log(2P)+P).
$$

Minkowski and integration give $T(D+P)P^{1-2r}$ up to epsilon factors. The Dirichlet-polynomial mean value theorem, applied at each $d$ with frequencies $\log n$ spaced by $\gg 1/P$, gives $D(T+P)P^{1-2r}$ up to the same factors. Their minimum gives (A3). The arguments cover conjugate characters and the full or partial last block. [1, Theorem 1] [2]

On the central line this implies, with $M_d(s)=\sum_{k\le H}\mu(k)\psi_d(k)k^{-s}$,

$$
 \sum_d\int_{-T}^{T}
 \bigl(|L(1/2+it,\psi_d)|^2+|M_d(1/2+it)|^2\bigr)\,dt
 \ll_{q,\epsilon}DT H^\epsilon .
 \tag{4}
$$

For $L$ use the balanced single-$L$ approximate functional equation. The two sums have coefficients $\psi_d(n)n^{-1/2-it}$ and $\bar\psi_d(n)n^{-1/2+it}$ and the dual multiplier has modulus one. Their weights $w_{d,t}(x)$ and $x\partial_x w_{d,t}(x)$ are $O_{A,q}((1+x/Y)^{-A})$, with $Y=C_q\sqrt{D(1+T)}\ll_q H$. Indeed, take the Mellin test $e^{z^2}/z$ with the gamma ratio at $1/2\pm it$ and conductor factor $(hd/\pi)^{z/2}$. Above the individual length $\sqrt{hd(1+|t|)}$ shift to a positive real part. Below it shift to $-1/4$ and take the constant residue. Stirling bounds the ratio on those lines by $(1+|t|)^{\Re z/2}$ times a polynomial in $1+|\Im z|$ and $e^{\pi|\Im z|/4}$. The Gaussian absorbs these latter factors and the factor from logarithmic differentiation in $x$. Abel summation on each block followed by Minkowski removes the varying weights using (A3) on common partial intervals. Up to $Y$ we have $\min(D,T)P\ll_q DT$, and beyond $Y$ the weight decay sums the block norms. The mollifier needs (A3) directly, including $n=1$ separately. On $[-T',T']$ with $T'\ge T$ the same bound holds with $T',\max(D,T')$ on the right and the original mollifier length $H$. [3, Theorem 5.3]

Use a mollifier of length $H$ and the exponential detector of length

$$
 V=H^{1/(1-\delta)} .
$$

Put $b_H(n)=\sum_{k\mid n,\ k\le H}\mu(k)$, so $b_H(1)=1$, $b_H(n)=0$ for $1<n\le H$, and $|b_H(n)|\le\tau(n)$. At a counted zero $\rho=b+i\gamma'$ Mellin inversion gives

$$
 e^{-1/V}+\sum_{n>H}b_H(n)\psi_d(n)n^{-\rho}e^{-n/V}
 =\frac{1}{2\pi i}\int_{\Re z=1/2-b}
 L(\rho+z,\psi_d)M_d(\rho+z)V^z\Gamma(z)\,dz.
$$

In moving from an absolutely convergent line, the only possible residue is at $z=0$, where $L(\rho,\psi_d)=0$. The shift is justified by the exponential gamma decay and the polynomial vertical growth of the $L$-function in a fixed strip. Each zero copy has either tail or integral of magnitude bounded below by an absolute positive constant. [3, Ch. 5] [4, §2]

For the tail truncate at $V\log^2(2H)$ with uniform error $o(1)$, using $\tau(n)\ll_\eta n^\eta$. On a dyadic block starting at $P\ge H$, use partial polynomials with coefficients $b_H(n)n^{-\sigma}$ and put $n^{\sigma-b}e^{-n/V}$ in the Abel multiplier. The endpoint and the pointwise majorant for the integral of the absolute derivative cost $O(1)$, since $b\in[\sigma,1)$ and $(1+P/V)e^{-P/V}\ll1$. For any common partial sum $F_d(t)$ the local Sobolev inequality bounds $|F_d(\gamma')|^2$ by a constant times the integral of $|F_d|^2+|F'_d|^2$ on $[\gamma'-1,\gamma'+1]$. The ordinary unit-interval zero count, with multiplicity, is $O_q(\log(2DT))$ at these heights, so this also bounds the overlap of the integration intervals for each $d$. The derivative costs only a logarithm. Applying (A3) at $T+1$ and summing the block norms bounds the number of large-tail copies by

$$
 \ll DT H^\epsilon\left(H^{-2\delta}+\frac{V^{1-2\delta}}{H}\right).
$$

Here $P^{-2\delta}$ is largest at the lower endpoint and $P^{1-2\delta}$ at the upper endpoint. All the logarithms, including the truncation factor, fit in $H^\epsilon$ by starting with a smaller epsilon. [3, §5.6]

On the shifted line the integral is $O_\sigma(V^{-\delta})$ times $\int_{\mathbb R}|L M_d(1/2+iu)|e^{-c|u-\gamma'|}\,du$, where the product uses $L(\cdot,\psi_d)$ and $0<c<\pi/2$ is fixed. Indeed $1/2-b\in[-1/2,-\delta]$, away from gamma poles. For each $d$ summing the kernels over the zero copies costs $O_q(\log(2DT)e^{-c'\operatorname{dist}(u,[-T,T])})$ for $0<c'<c$, by the unit-interval count. Cauchy–Schwarz with (4) on $[-T-k-1,T+k+1]$ and the summable shell weights $e^{-c'k}$ gives a large-integral count $\ll DT H^\epsilon V^{-\delta}$. Now

$$
 \frac{V^{1-2\delta}}{H}=V^{-\delta}=H^{-\kappa},
 \qquad 2\delta\ge\kappa .
$$

This proves (A2), including zeros on the boundaries of the counted box. For real $\omega$, Jutila's Theorem 2 gives a further route to a power saving in the reciprocal-ordinate sum below. It bounds the real primitive family by $(QT)^{b+\epsilon}$ with $b=(7-6\sigma)/(6-4\sigma)<1$. The calculation in (A2) treats every fixed inducing character, including the complex characters modulo $q$. [14]

For each $d$ define

$$
 B_d=\sum_{\omega\in\Omega}
 \sum_{\substack{L(\rho,\psi_d)=0,\ \rho\ {\rm nontrivial}\\\Re\rho\ge\sigma}}
     \frac1{1+|\Im\rho|}.
 \qquad
 \sum_d B_d\ll_{q,\sigma,\epsilon}D^{1-\kappa+\epsilon}.
 \tag{A5}
$$

For the bound, treat $|\Im\rho|\le2$ directly and divide each dyadic count from (A2) by its height scale. Up to $D$ there are $O(\log(2D))$ such contributions, and above $D$ they decrease geometrically with a starting epsilon smaller than $\kappa$. The finite list of characters and the logarithm are absorbed in (A5). We use $G=\{d\text{ eligible}:B_d\le D^{-\kappa/2}\}$. Its exceptional count follows by Markov's inequality. For any fixed $T_0\ge2$, for all large $D$ no retained twist has a zero with $\Re\rho\ge\sigma$, $|\Im\rho|\le T_0$, since a single such copy would cost at least $(1+T_0)^{-1}$.

## 3. The actual ramp and its endpoint terms

Write $u=\log x$, $A_\xi(s)=-L'/L(s,\xi)$, and $\mathcal A_d(s)=\varphi(q)^{-1}\sum_{\chi\bmod q}(A_\chi(s)-A_{\chi(\cdot/d)}(s))$. Character orthogonality and the Mellin kernel $e^{su}/(s(s-1))$ represent $e^u$ times the uncentered sum in (A) by the integral of $\mathcal A_d$ against that kernel on $\Re s=2$. The kernel represents $(e^u/a-1)_+$, including equality at the cutoff. At $1$ the expansion is $\mathcal A_d(s)=\mu_q/(s-1)+b_d+O(s-1)$ with $\mu_q=1/\varphi(q)$. Only the principal untwisted factor supplies the pole. The residue of the product is $e^u(\mu_q u+b_d-\mu_q)$, so the centering constant is $c_{q,d}=b_d-\mu_q$. [3, Ch. 5] [5] [9, §§1–2]

Work first with primitive factors, making their own pole-at-$1$ subtractions. Move the line to $\Re s=-1/2$. For each fixed $d,u$, take positive and negative horizontal heights tending to infinity at distance $\gg_q 1/\log(2d(2+|t|))$ from the ordinates. Such heights exist by the unit-interval count. The local partial fraction formula bounds $A_\xi$ on the horizontal edges by $O_q(\log^2(2d(2+|t|)))$, and the horizontal integrals vanish by the $s(s-1)$ denominator. On the new line the functional equation and the absolutely convergent logarithmic derivative on $\Re(1-s)=3/2$ bound $A_\xi$ by $O_q(\log(2d(2+|t|)))$. The resulting integral for $e^uR_d(e^u)$ is $O_q(e^{-u/2}\log(2D))$. The only possible trivial-zero term crossed is at $s=0$. There $A_\xi$ has at most a simple pole, with absolute residue at most one, and the regular part is $O_{q,\sigma,T_0}(\log(2D))$ for the retained twists. Indeed the functional equation relates it, up to conductor and gamma terms, to the logarithmic derivative of the conjugate factor at $1$. The local partial fractions there have $O_q(\log(2D))$ terms at distance bounded below using the good box. For each fixed untwisted factor its endpoint data are fixed. The residue at $0$ of $e^{su}A_\xi(s)/(s(s-1))$ is thus $O_{q,\sigma,T_0}(1+u+\log(2D))$. [3, Ch. 5] [5]

The removed Euler factors are supported on primes dividing $q$. The primitive twists already include the conductor prime $d$. If an Euler factor at $p\mid q$ is removed with primitive value $z$, $|z|=1$, one subtracts the powers with coefficients $z^k\log p$ from the uncentered ramp. The removed contribution changes the centering constant by $-\log p\sum_{k\ge1}(z/p)^k$. The resulting correction to $e^uR_d(e^u)$, for that factor before its signed character coefficient, is exactly

$$
 \log p\left(\sum_{1\le k\le u/\log p} z^k
             +e^u\sum_{k>u/\log p}(z/p)^k\right).
$$

Its magnitude is $O_q(1+u)$ by counting the first sum and using the geometric tail. The formula agrees on either side of a prime-power equality. If the primitive value at $p$ is zero, there is no correction.

Consequently for any fixed $1/2<\beta<1$ the normalized ramp has the expansion

$$
 e^{(1-\beta)u}R_d(e^u)=
 \sum_\rho\frac{m_0(\rho)-m_d(\rho)}{\varphi(q)\rho(1-\rho)}e^{(\rho-\beta)u}
 +O_{q,\sigma,T_0}\bigl((1+u+\log(2D))e^{-\beta u}\bigr).
 \tag{A8}
$$

Here $m_0$ counts copies in the fixed primitive factors and $m_d$ counts copies in the primitive twists, with the sum over their distinct nontrivial zeros. The signs follow from the residue $-m$ of $-L'/L$ at a zero. The sum of the absolute coefficients before cancellation is $O_{q,\sigma,T_0}(\log(2D))$. At low height the good box and the functional-equation reflection put the twisted real parts between $1-\sigma$ and $\sigma$, and the finitely many low untwisted zeros have fixed positive distance from $0,1$. At $|\Im\rho|\ge1$ the denominator has magnitude $\gg(1+|\Im\rho|)^2$, so the unit-interval counts sum. For any fixed excluded $d$ the near-endpoint terms are still finite and the same convergence holds with a $d$-dependent constant. Since all nontrivial zeros have $\Re\rho<1$, dominated convergence in the unnormalized series gives the claimed centered limit for every fixed $d$. This proves the limit defining (A) and justifies termwise integration on the compact intervals used below. [3, Ch. 5] [5]

## 4. One positive test for changing mixtures

The zeta zero in the theorem has $\gamma\ne0$. On the real interval $(0,1)$ the alternating eta series is positive and $1-2^{1-s}\ne0$. Among the fixed factors with a zero at ordinate $\gamma$, let $\beta$ be the largest real part. There are only finitely many fixed-factor zeros on that bounded segment, and $\beta\ge\beta_0$ since the principal untwisted factor includes zeta. Put

$$
 A_*=\frac{m_0(\beta+i\gamma)}{\varphi(q)(\beta+i\gamma)(1-\beta-i\gamma)}\ne0.
$$

All copies at this point add with the same coefficient. Take $T_0>2|\gamma|+3$ for the good box from §2.

Use the convention $\widehat\nu(z)=\int e^{zv}d\nu(v)$. For $t\in\{0,\gamma\}$ and a zero $\rho$ with $\Im\rho\ne t$, write $z=\rho-\beta-it$, $b=\pi/|\Im\rho-t|$. The two-point probability on $0,b$ with $p_0/p_b=e^{(\Re\rho-\beta)b}$ has transform zero at $z$, since $e^{i(\Im\rho-t)b}=-1$. For the fixed factors, sum the lengths $b$ for all $\Re\rho>\sigma$ and $\Im\rho\ne t$ at both frequencies. The low-height sum is finite by discreteness, and the high-height sum converges by the fixed-conductor density bound $O_{q,\sigma}(T^\alpha)$ for some $\alpha<1$ from Montgomery's theorem, absorbing logarithms in $\alpha$. Indeed at high height $b\ll_\gamma (1+|\Im\rho|)^{-1}$. For countably many factors of summable support lengths, take the law of the sum of independent draws. The sum converges absolutely, and its transform is zero at every argument killed by an individual factor, by independence. Convolve the fixed-factor probability with a fixed smooth probability density on $[1,2]$ to obtain a bounded density $w_0$ supported in $[1,B]$ for a fixed $B$. [6, Theorem 1]

Write $U=4\log N$ and $w_j=w_0\mathbf1_{[j\ell,(j+1)\ell)}$. There are $O_B(1/\ell)$ indices for which $w_j$ has positive mass. On each of these indices choose any probability $p_j$ on $G$ with support of size at most $\lfloor D^{\kappa/4}\rfloor$. Form a **single** probability $\nu$ from the two-point factors at both frequencies for the zeros with $\Re\rho>\sigma$ of the twists in the union of the chosen supports. The low box is empty of such twisted zeros, and at the remaining heights the length per zero is $\ll_\gamma(1+|\Im\rho|)^{-1}$. Thus $\nu$ has support in $[0,L]$ with

$$
 L\ll_{q,\gamma,B} \ell^{-1}D^{\kappa/4}D^{-\kappa/2}
      =O_{q,\gamma,B}(\ell^{-1}D^{-\kappa/4})=o(\ell).
$$

Only the bound on support size and the mass threshold for $G$ enter here. Put $g_j=w_j*\nu$. Then $g_j$ has support in $[j\ell,(j+1)\ell+L]$, is nonnegative, and is bounded by $\|w_0\|_\infty$. Its transform kills the required twisted modes at both frequencies. The exact reconstruction $\sum_j g_j=w_0*\nu$ holds as an identity of densities, and $\sum_j\|g_j\|_1=1$. This order of operations partitions the fixed density before convolving and retains each full convolved piece. Cutting a convolved piece back to its original interval can destroy the transform zeros. Using separate convolutions on different intervals can lose the reconstruction.

For each $j$, set $F_j(u)=e^{(1-\beta)u}\sum_d p_{j,d}R_d(e^u)$ and write

$$
 \mathcal L(t)=\sum_j\int g_j(v)F_j(U+v)e^{-it(U+v)}\,dv .
$$

In (A8), each twisted zero to the right of $\sigma$ is killed within its own integral. Each $p_j$ has mass one, so every untwisted term sees the full $w_0*\nu$. At $t=\gamma$ only untwisted right-hand zeros at ordinate $\gamma$ can survive. The target contributes $A_*$ exactly since the density has mass one. Those with smaller real part have total $o(1)$ on the bounded support. At $t=0$ only the real untwisted right-hand zeros survive, with positive coefficients and positive exponential factors. Zeros with real part at most $\sigma$ and the endpoint and Euler terms have total error, at either frequency,

$$
 O_{q,\sigma,T_0,B}\bigl(\log(2D)e^{(\sigma-\beta)U}
             +(1+U+\log(2D))e^{-\beta U}\bigr)=o(1).
$$

This estimate uses the mass of each piece and is uniform in the chosen mixtures. The density supports lie in $[1,B+L]$, and (A8) allows integration of each zero series there. It follows that $\mathcal L(\gamma)=A_*+o(1)$ and $\mathcal L(0)\ge-o(1)$. The $F_j$ are real, so the weights

$$
 W_j(v)=g_j(v)\left(1+\Re\left(\frac{\overline{A_*}}{|A_*|}e^{-i\gamma(U+v)}\right)\right)
$$

are nonnegative, bounded by $2\|w_0\|_\infty$, and have total mass at most two. Their tested sum is

$$
 \sum_j\int W_j(v)F_j(U+v)\,dv
 =\mathcal L(0)+\Re\!\left(\frac{\overline{A_*}}{|A_*|}\mathcal L(\gamma)\right)
 \ge |A_*|/2
 \tag{9}
$$

for all sufficiently late starts. Individual summands in this lower bound for the sum may have either sign.

## 5. Reciprocal interpolation and the common interval

In the variable $y=1/x$, the prime-power part of (A) is a sum of nonnegative multiples of $(1/a-y)_+$ and is convex. The logarithmic part is $\log y/\varphi(q)$ and on $x\in[n^4,(n+1)^4]$ its second derivative in $y$ is bounded below by $-(n+1)^8/\varphi(q)$. Adding a quadratic of this curvature makes the sum convex. If $\lambda_k(x)$ are the two affine interpolation weights in $1/x$ at the neighboring fourth powers, subtraction of the quadratic gives

$$
 R_d(x)\le\sum_k\lambda_k(x)R_d(k^4)
     +\frac{(((n+1)/n)^4-1)^2}{8\varphi(q)} .
 \tag{10}
$$

The error is $O_q(n^{-2})$ and the weight at an exact fourth power is one at that vertex. The factor $1/8$ uses the maximum product of the two distances from a point to the reciprocal endpoints. The inequality is one-sided and holds for the signed $R_d$ before averaging or taking positive parts.

On the test support $n\asymp_B N$ for the cells in (10). The error from (10) in the normalized integrals in (9) is $O_{q,B}(N^{2-4\beta})=o(1)$, by the total weight mass. For a sufficiently small fixed $c>0$ put

$$
 a_{j,n}=cN^{4\beta-2}\int W_j(v)e^{(1-\beta)(U+v)}
                      \lambda_n(e^{U+v})\,dv .
$$

Only the two cells incident to $n^4$ can contribute, with total log length $O(1/n)$. There $e^{(1-\beta)(U+v)}\ll n^{4(1-\beta)}$, so $a_{j,n}/n\ll c\|w_0\|_\infty(N/n)^{4\beta-2}\le1$ with this choice of $c$. The log spacing is at most $h_N=4\log(1+1/N)\le4/N$. A vertex that receives weight from $W_j$ lies between $j\ell-h_N$ and $(j+1)\ell+L+h_N$ in relative log coordinates. Since $L+h_N<\ell$ eventually, the padded $\mathcal I_j$ contains both vertices. Its integer endpoints are obtained by taking the ceiling at the left cutoff and the floor at the right, with both inequalities inclusive. The positive initial margin of the support ensures $n\ge N$. In particular, all used samples also satisfy $v_n\le J_N$ for any $J_N\to\infty$, eventually. Equations (9)–(10) give

$$
 \sum_j\sum_{n\in\mathcal I_j} a_{j,n}\sum_d p_{j,d}R_d(n^4)
           \gg_{q,\beta_0+i\gamma,\sigma}N^{4\beta-2}.
 \tag{11}
$$

Now, before constructing the common probability at this $N$, choose on each occupied interval a minimizer of

$$
 V_j(p)=\sum_{n\in\mathcal I_j}n\left[\sum_d p_d R_d(n^4)\right]_+,
 \qquad [x]_+=\max(x,0),
$$

over probabilities supported on at most $\lfloor D^{\kappa/4}\rfloor$ elements of $G$. The minimum $v_j$ exists on a nonempty finite union of compact simplices. For fixed $p$, $V_j(p)$ is exactly the maximum of the signed weighted sum over the sample-weight box, by separate maximization in each coordinate. With these minimizing choices, (11) proves $\sum_j v_j\gg N^{4\beta-2}$. Since there are $O_B(1/\ell)$ occupied intervals, some $j$ has $v_j\gg\ell N^{4\beta-2}$. Fix that interval before taking any subset $S$.

For every allowed $S\subset G$, its probability simplex $\Delta(S)$ is contained in the domain of the preceding minimum. Bilinear minimax on this simplex and the sample-weight box gives

$$
 v_j\le\min_{p\in\Delta(S)}V_j(p)
   =\max_{0\le a_n\le n}\min_{d\in S}\sum_{n\in\mathcal I_j}a_n R_d(n^4).
$$

The maximum is attained, and $\beta\ge\beta_0$ gives (A7). The individual witnesses in (11) certify a sum over the minimizing mixtures. The minimax step supplies the weights for each subset on the single selected interval. [7]

The theorem also applies to a nonreal right-half zero of a fixed primitive factor of conductor dividing $q$, since all its untwisted copies contribute at the target with the same sign convention. For a real right-half zero of such a factor use the largest real zero among the fixed factors and just $t=0$, with $W_j=g_j$. The target then has positive coefficient, and every other surviving right-hand term is nonnegative. The density, sample and minimax arguments give (A7) with the same exponents for that starting zero.

### Keeping the whole test inside one original rank

Let $\Theta$ be the supremum of the real parts of zeros of the fixed untwisted factors. Write $A_\rho=m_0(\rho)/(\varphi(q)\rho(1-\rho))$. These coefficients are absolutely summable. The list is closed under conjugation and every real coefficient at a real zero is positive. We construct a bounded nonnegative probability density in a window $[U+1,U+B']$, a fixed positive distance from the two sets of original boundaries $(\log4)\mathbb Z$ and $((\log3)/5)\mathbb Z$. Here $B'$ and the bound on the density may depend on the proposed zero and $\sigma$. All heights used to construct this density are fixed before $N$ tends to infinity.

If $\Theta$ is attained, set $\beta=\Theta$. The real series $P(u)=\sum_{\Re\rho=\beta}A_\rho e^{i\Im\rho\,u}$ is uniformly almost periodic. For each accuracy, take a finite partial sum with uniformly small tail. The closure of its phase orbit is a compact subgroup of a torus, so the set of times returning within that accuracy of the identity has bounded gaps. Indeed, finitely many translates by orbit points cover the subgroup with translates of any given open neighborhood of its identity. At any attained zero the Fourier coefficient is nonzero. The mean of $P$ is its constant coefficient and is nonnegative. If $P$ were everywhere nonpositive, some interval of strict negativity would repeat within bounded gaps. Shortening these intervals gives a disjoint family of positive lower density and a strictly negative mean. Thus $P>c>0$ throughout some interval and throughout relatively dense translates after reducing $c$. The untwisted zeros farther left give $o(1)$ uniformly on $u\ge U$ by dominated convergence.

Place one such positive interval in $[U+1,U+B']$, shortening its width to less than both boundary spacings. At most one interior point from each grid can lie there. A largest open component has at least a third of that width. Translate a smooth probability bump of fixed smaller width into its interior, leaving a fixed positive margin. Any sufficiently short forward probability convolution preserves positivity on its support.

If $\Theta$ is unattained, there are strict increases at arbitrarily high $H$ in the largest real part up to height $H$ in absolute ordinate. Indeed, each bounded box has finitely many zeros. Choose such a record, taking $\beta$ maximal at its own height, with $\beta>\beta_0$. The only terms up to that height with this real part are the conjugate pair at ordinates $\pm H$. For every untwisted zero $\rho$ with $|\Im\rho|>H$, $\Re\rho>\sigma$, convolve the two-point law of §4 at frequency zero. Its width is $\pi/|\Im\rho|$. Fixed-conductor density gives total width $O_{q,\sigma}(H^{a-1})$ for some $a<1$. At $iH$ the transform of every factor is nonzero, since its two support phases differ by strictly less than $\pi$. Its distance from 1 is at most $H\pi/|\Im\rho|$. Summability for this fixed $H$ makes the infinite product at $iH$ nonzero. Add a smooth probability bump of width less than $1/(10H)$, whose transform there is also nonzero. Choose the record high enough to make the resulting density $f$ have width $<1/40$ and $2\pi/H<1/40$. We use this one $H$ and this one $f$ thereafter. [6]

In $[U+1,U+2]$ there are at most one and five interior boundaries from the respective grids. One component therefore has length at least $1/7$. In it choose a closed segment $[s,s+1/10]$. Translate $f$ by a start $a\in[s+1/40,s+1/20]$ for which $2\Re(A_{\beta+iH}\widehat f(iH)e^{iHa})$ attains its positive maximum. This start range contains a full period and the translated support leaves a margin of at least $1/40$ within the segment. Higher untwisted zeros with $\Re\rho>\sigma$ vanish in the integral. For the remaining nontarget zeros $\Re\rho<\beta$, so their contribution is $o(1)$ by absolute coefficient summability. These operations are legitimate at each finite $U$ before taking the limit, since on that bounded window all exponential factors are bounded.

In either case choose an allowed subset $S$ and convolve the translated density with the common two-point laws at frequency zero for all its twisted zeros with $\Re\rho>\sigma$. The total extra width is $O(|S|D^{-\kappa/2})=o(1)$ by (A5) and the empty low box. In the record case the additional transform at $iH$ differs from 1 by at most $H$ times this width. The target contribution therefore stays bounded below by a positive constant independent of $S,N$. In both cases the remaining twisted terms and endpoints have the error of §4. The density has bounded supremum norm, and (10) yields common weights with $\sum_n a_n R_d(n^4)\gg N^{4\beta_0-2}$ for every $d\in S$, all in this one original rank. The $4/N$ chord extension fits in its fixed margin. The rank was selected using only the fixed untwisted factors and $U$.

To keep the same short interval for every $S$, split the translated density into the half-open pieces of §4 **before** the twist convolution. Each occupied padded interval is strictly inside the selected rank once $3\ell$ is smaller than the margin. Choose a minimizing probability for each piece as in §5 and convolve every piece with the same law for the union of these supports. Its width $O(\ell^{-1}D^{-\kappa/4})$ is $o(\ell)$. Summing restores the entire untwisted integral, including the exact high-zero annihilation in the record case. Each piece kills the right-hand zeros of its own mixture. The errors sum with the total mass one. Reciprocal interpolation and the same bilinear minimax now give (A7) with the entire padded interval inside a single original rank.

## 6. Application to the original completed degrees

Take $J_N\to\infty$ with $J_N=o(\log N)$ and restrict each padded $\mathcal I_j$ to $v_n\le J_N$. The theorem applies with this restriction for every sufficiently late $N$ because its proof uses only $0\le v_n\le B+3\ell$ for the chosen interval. Fix a power window $N\le n\le\lfloor N^{A}\rfloor$ with $A>1$. On it use the common block and rank assignment $i=i(n)$ of Paper 221 and the signed node comparison of Paper 223. The geometric assumptions include admissible common level primes and divisor meshes, short-image, index and injectivity estimates, and the prescribed completed degrees and uniform allowances. The comparison keeps the original critical argument and normalizations. In the notation of those papers, $m_i$ is the block scale, $X_i=m_i^2$, $b_i,t_i$ are its positive period comparison scales, and $M_{d,i}$ is the field's main amount. At an admissible mesh node $x$ use the degree input $D_{d,i,x}$ allowed in Paper 223, §7, such as the original completed ideal degree divided by the retained dimension. Let

$$
 z_{d,i,x}=\frac{M_{d,i}-D_{d,i,x}}{X_i b_i t_i},\qquad
 Z_{d,n}=\sum_x\frac{n^4\lambda^{\rm mesh}_x(n^4)}{x}\,z_{d,i,x}.
$$

Here $\lambda^{\rm mesh}$ are the reciprocal chord weights at the two bracketing nodes of the original rank, or one at an exact node. The coefficients of $z_{d,i,x}$ are probabilities. The mesh nodes may lie outside the padded sample neighborhood. Paper 223's node comparison gives the upper bound $X_i z_{d,i,x}/(m_i x)$ for $R_d(x)$ up to $O_q((1+V_i^6L_i^4)/m_i)$, with its geometric allowances $V_i,L_i$. Its reciprocal interpolation and summation with $0\le a_n\le n$ give

$$
 \sum_n a_nR_d(n^4)\le
 \sum_n\frac{a_n X_i}{m_i n^4}Z_{d,n}+N^{o(1)} .
 \tag{14}
$$

The bound is uniform in the admissible choices and the weights. In particular, the mesh curvature error in a block is $O_q(X_i^{-1/2+o(1)})$ after summing the weights, since the mesh gap is $O(X_i^{1/2+o(1)})$ and $\sum n\le m_i$. The block allowance uses $V_i^6L_i^4=N^{o(1)}$ and there are $O_A(\log N)$ blocks. The mesh interpolation is the comparison of degree inputs at rank nodes. The interpolation in (10) uses the adjacent fourth-power vertices of the analytic test. [10, §§2, 6, 8–9] [11, §7, (13)–(15)]

Assume that along an unbounded sequence of $N$, for every $j\ge0$ with $j\ell\le J_N$, there are $D^{1-o(1)}$ disjoint eligible pairs $\{d,e\}$ with admissible inputs such that

$$
 \sum_{n\in\mathcal I_j}\frac{n X_i}{m_i n^4}
           \left[\frac{Z_{d,n}+Z_{e,n}}2\right]_+\le N^{o(1)}.
 \tag{1}
$$

Both asymptotic bounds are uniform in the indicated intervals and pairs. Disjointness is within each interval's list. The lists and inputs may vary across the intervals. Under an off-line zero, the interval selected by (A7) has $j\ell\le J_N$ eventually. The complement of $G$ meets at most $O(D^{1-\kappa/2+\epsilon})$ of the pairs there, fewer than the supply for fixed $\epsilon<\kappa/2$. Take a pair inside $G$ and the weights of (A7) for that pair, extended by zero over the power window. Averaging (14) for these two fields and using the weights' box bounds gives an upper bound of (1) plus $N^{o(1)}$. This clips the average of the already interpolated deficits. It contradicts $\ell N^{4\beta_0-2}$, since $\ell^{-1}=N^{o(1)}$. The functional equation gives ordinary RH under the stated geometric and local degree hypotheses.

### A scalar condition on at most three original rank intervals

Use the rank-constant completed ideals of Paper 221. For a finite twist menu $\mathcal T$ containing the trivial twist, let $Z_i(\xi)$ denote the source's Gram determinant of the chain lift, $\gamma_\xi$ the auxiliary clearing scalar, and $c_i^{\rm aux}$ the number of auxiliary columns in the completed basis. The completed scalar and normalized ideal degree are

$$
 A_i(\xi)=(\gamma_\xi\bar\gamma_\xi)^{-c_i^{\rm aux}}
                  \frac{Z_i(1)}{Z_i(\xi)},\qquad
 I_{d,i}=\prod_{w\ {\rm finite}}\mathfrak p_w^{\displaystyle
            \max_{\xi\in\mathcal T:\ \ell(w)\nmid Q_\xi}\operatorname{ord}_w A_i(\xi)},
 \qquad
 \deg I_{d,i}=\frac{\log\operatorname{Nm}I_{d,i}}{[F:\mathbb Q]} .
$$

Here $F$ contains the scalar values, $Q_\xi$ is the modulus norm, $\ell(w)$ is the rational prime below $w$ and $\operatorname{ord}_w$ assigns order one to a uniformizer. The maximum is taken on the entire completed scalar at the eligible place. The trivial twist ensures nonnegative orders. For each padded interval and each occupied rank take an admissible such ideal for each eligible field, with retained dimension $h_{d,i}$. Put [10, Eq. (11)]

$$
 z_{d,i}=\frac{M_{d,i}-\deg(I_{d,i})/h_{d,i}}{X_i b_i t_i},
 \qquad c_{j,i}=\frac{X_i}{m_i}\sum_{\substack{n\in\mathcal I_j\\i(n)=i}}\frac1{n^3}.
$$

The rank-constant comparison of Paper 221 gives (14) with $Z_{d,n}=z_{d,i(n)}$. At cutoff $x=n^4$, the block scale is the least power of two at least $\sqrt x$, and the rank is the least power of three at least $x^5$. Their changes in $\log x$ occur on grids spaced by $\log4$ and $(\log3)/5$ respectively. A padded interval of width at most $3\ell<(\log3)/5$ eventually can cross at most one threshold of each type. At equality the ceiling convention uses the smaller value. Hence at most three successive $(m,R)$ values can occur, and passing to the discrete samples cannot increase that count. Denote the occupied indices by $I(j)$. [10, §§8–9, (17)–(19)]

Assume the same schedule and unbounded sequence. For each $j$ fix the table of ideals before choosing a direction $w$. Suppose for **every** real $w=(w_i)_{i\in I(j)}$ with $0\le w_i\le c_{j,i}$, at least $D^{1-o(1)}$ eligible fields satisfy

$$
                  \sum_{i\in I(j)}w_i z_{d,i}\le N^{o(1)}.
                  \tag{D6}
$$

The bounds are uniform in $j$ and $w$. The fields can depend on $j,w$, and the table may depend on $j$. Under the hypothesized zero, remove the complement of $G$. For every $w$ a field satisfying (D6) remains, by the exceptional count. On the selected interval of (A7), bilinear minimax on the direction box and the probability simplex on $G$ therefore gives a probability $p$ with

$$
 \max_{0\le w_i\le c_{j,i}}\sum_i w_i\sum_{d\in G}p_d z_{d,i}
   =\sum_i c_{j,i}\left[\sum_{d\in G}p_d z_{d,i}\right]_+
   \le N^{o(1)}.
$$

Carathéodory's theorem preserves the vector of mean deficits on at most $|I(j)|+1\le4$ fields. Indeed, if more weights are positive, an affine dependence lets one vary them until one vanishes while preserving the vector and the total mass. Repeat until at most $|I(j)|+1$ remain. Apply (7) to that support, which is eventually within the allowed size. With the resulting common weights, the vector $w_i=(X_i/m_i)\sum_{n\in\mathcal I_j,\ i(n)=i}a_n/n^4$ belongs to the box. Averaging (14) over the compressed probability contradicts the polynomial lower bound just as in (1). Thus (6) is also sufficient for ordinary RH with the original geometric comparisons. The unresolved arithmetic input is a uniform estimate for those actual signed degrees at the original critical argument.

### A single signed degree and field-dependent sequences

For the rank-constant ideals there is a simpler sufficient condition. Suppose that on an unbounded sequence of starts, every occupied rank in $0\le v_n\le J_N$ has $D^{1-o(1)}$ eligible fields admitting a menu with $z_{d,i}\le N^{o(1)}$, uniformly in the ranks and qualifying fields. Assume (14) for these data. An off-line zero selects one rank on which every $d\in G$ has weights giving a signed lower bound $\gg N^{4\beta_0-2}$. Apply (14) separately to each field on that rank. Its coefficient $w_i=(X_i/m_i)\sum_n a_n/n^4$ is nonnegative and at most 4, since $\sum n\le m_i$ in the block and $X_i/n^4\le4$. The uniform error then forces $z_{d,i}\gg N^{4\beta_0-2}$ for every admissible menu there. The exceptional set is smaller than the stipulated supply. This proves the conditional implication with field choices depending on the rank. [10, (17)–(18)]

One may also take the cutoff limit separately for each fixed eligible field. Let $\mathcal C$ consist of primes $d$ for which there are starts $N_j(d)\to\infty$ and lengths $J_j(d)\to\infty$ such that every occupied rank in $0\le4\log(n/N_j)\le J_j(d)$ admits a menu with $z_{d,i}\le N_j^{o_d(1)}$ and comparison error $N_j^{o_d(1)}$, uniformly over ranks and the allowed weights for this $d$. Restricting a length to $\min(J_j,\sqrt{\log N_j})$ keeps every bounded forward test inside a fixed power window.

In (A8) now use the entire signed divisor $e_d(\rho)=m_0(\rho)-m_d(\rho)$ for this fixed $d$. Its absolute coefficient sum is finite and the explicit-formula endpoint constants can depend on $d$. If its support has right edge $\Theta_d>1/2$, the rank argument gives the following restriction. An unattained edge supplies strict records among the nonzero signed coefficients. Fixed-conductor density applies also to the finitely many twisted factors, and the surviving conjugate pair has positive maximum for either sign of $e_d$. Its one-rank witness contradicts the field's degree bound. At an attained edge, any positive value of the edge series gives the same contradiction by almost periodicity. Thus the edge is attained and its real Fourier series is everywhere nonpositive. At least one Fourier coefficient is nonzero, so its mean is strictly negative by recurrence. This forces $e_d(\Theta_d)<0$ at the real point.

Consequently a $d\in\mathcal C$ must either satisfy $m_d(\beta_0+i\gamma)=m_0(\beta_0+i\gamma)>0$ or have $m_d(b)>m_0(b)$ at a real $b\ge\beta_0$. Both alternatives put a twisted zero in the fixed closed box $\Re s\ge\beta_0,\ |\Im s|\le|\gamma|+1$. The fixed-height conductor estimate of [9] counts
\[
               |\mathcal C\cap(D,2D]|
                  \ll_{q,\beta_0+i\gamma,\epsilon}
                         D^{3(1-\beta_0)/(2-\beta_0)+\epsilon}.
\]
In particular, a supply of $D^{1-o(1)}$ such fields for arbitrarily large $D$ would imply ordinary RH, even when every field uses its own starts and lengths. Independent arithmetic lower bounds for the completed ideal degrees at the required accuracy remain open. [9, §3] [10, §§7–9]

### How much degree can come from the restriction prime

Fix an eligible field indexed by $d$ and one occupied rank of the fixed-target mesh in Paper 221, §8. Fix the two principal level primes $p_0,p_1$, their oriented places, the field $E=K_d(\zeta_{q_1})$, the weights and the Weil and character data. Here $K_d=\mathbb Q(\sqrt{-d})$. The third level prime $P$ cuts out a restriction in the upper theta construction. Let $\mathcal P$ be all its candidates in the progression $1\bmod\mathcal M$ in the dyadic interval $(Z,2Z]$ constructed there. All of them satisfy the required level tolerance. Write $h=D_R-c$ for the retained dimension, with $D_R$ the full good dimension and $c=\lfloor4D_R/b^2\rfloor$. Put $M=M_{d,i}$, $X=m^2$, $k=R+1-m$, and $L=\log b$. The symbol $t$ still counts the heavy infinite places. Write $\deg_P I$ for the part of the normalized ideal degree from coefficient places over $P$. [10, §§3, 8]

**Proposition.** Assume the upper Gram comparison (12) of Paper 221 and the determinant identities of its lower lifts. Outside a single set of $O_d(X^{9/2}L)$ candidates, every finite menu $\mathcal T_P$ of tame twists of $P$-power order admissible for the $m$ lifts, including $1$, satisfies

$$
                 \frac{\deg_P I_{d,i}(\mathcal T_P)}h\le Xbt .
                 \tag{15}
$$

The same exceptional set works for every finite menu whose conductors avoid all of $\mathcal P$. The candidate count is $\gg Z/(\varphi(\mathcal M)\log Z)$, with $\log Z\ge mL$ and $\log\mathcal M=O_q((1+D)\log X)$ on the mesh. The exceptional proportion tends to zero. [10, §§3, 8]

Here is the comparison of two candidates $P,P'$ for the same twist $\xi$, including its declared modulus $Q_\xi$. Keep the full old characters and the Weil data fixed. Write $P=\pi\bar\pi$ and $P'=\pi'\bar\pi'$ using the Gaussian generators of [10, §4]. In the grading of the $j$th Hermitian space the sole entry that changes is the middle entry $-P$ of each odd string. Multiplying this coordinate by $\pi/\pi'$ gives a rational isometry $T_j$ to the primed space. It is the identity on the other coordinates after identifying the two labelled gradings. At the standard endpoint take $T_m=1$. For the two adelic frames $x_j,x'_j$, put $g_j=x_j^{-1}T_j^{-1}x'_j$. This is unitary in standard coordinates. Left translation $I_j f(u)=f(g_j u)$ then identifies the two rational quotients. It commutes with the right actions defining the level and good projector. Counting measure on the rational groups is preserved by conjugation, and left invariance of ambient Haar measure gives the same Petersson inner product on both quotients. [15] [16] [18]

The finite Schwartz function in these coordinates uses the same inclusion matrix at the old and conductor places, and the vacuum elsewhere. The infinite vector has the same labelled weights. In the theta sum, the rational change on the space of matrices sends $Y$ to $T_{j+1}Y T_j^{-1}$ and reindexes the rational summation. The remaining change of adelic points multiplies the kernel by a phase $\lambda_{\xi,j}$ and evaluates it at $(g_j u,g_{j+1}v)$. This follows from the change-of-point identity for the two unitary splitting characters. The principal-level index multiplying the lift integral agrees at each step. Changing variables in that integral intertwines the $j$th lifts through $I_j,I_{j+1}$ with scalar $\lambda_{\xi,j}$. Since $g_m=1$, the terminal level and its Hermitian form agree for this label. The product of the phases has absolute value one. Taking Gram matrices in corresponding orthonormal source bases proves $Z_P(\xi)=Z_{P'}(\xi)$, including for the empty twist, and gives the common dimension $D_R$. [15] [16] [18]

For the auxiliary columns, $|\gamma_\xi|^2$ is an integer power of $\operatorname{Nm}Q_\xi$ times the square of the product of the turn ratios. These ratios use the fixed characters with the same deleted Euler factors. Hence the completed scalars differ by an integer power of $\operatorname{Nm}Q_\xi$. Their valuations agree at every coefficient place of residue characteristic prime to that norm. [10, §8] [16]

Every $A\in\mathcal P$ splits completely in $E$ since $q_1d\mid\mathcal M$ and $E\subseteq\mathbb Q(\zeta_{q_1d})$. For $P,A\in\mathcal P$, the inequality $0<A-1<2P$ shows that $P\mid A-1$ would require $A=P+1$, which is even. A character of $P$-power order is therefore trivial on each residue group $\mathbb F_A^\times$. An admissible twist has nontrivial tame part at every place of its declared modulus, so its conductor avoids every candidate. The menus $\mathcal T_P$ can all be used at one fixed restriction prime $A_*\in\mathcal P$. [10, §§3, 7–8] [16]

At $A_*$ take the union of these menus in a common coefficient field $F$. At $w\mid P$ the fibre degree uses the maximum of $v_w(A_i(\xi))$ with weight $[F_w:\mathbb Q_P]\log P/[F:\mathbb Q]$, where $v_w(P)=1$. These orders are nonnegative after maximization because $1$ is available. The weights over an old place add to its original weight after extension. The common menu dominates every chosen local maximum and the fibres for distinct $P$ are disjoint. Hence

$$
 \sum_{P\in\mathcal P}\frac{\deg_P I_{d,i}(\mathcal T_P)}h
 \le \frac{\deg I_{A_*}(\bigcup_P\mathcal T_P)}h
 \le (1+o_d(1))M .
 \tag{16}
$$

For the upper bound, at a common mesh node $x$ Paper 221 (12) gives $M-mT_x+O(fxbL^4+(Bx_*)^2)$ per retained dimension. Here $x_*$ is the rank anchor, $f=[E^+:\mathbb Q]$, $B=x_1/x$, and $T_x$ is the signed prime-sum remainder. At fixed $d$ the centered ramps at moduli $q$ and $1$ are bounded on $[1,\infty)$ by §3 and the fixed-modulus prime number theorem. The identity for $T_x$ in Paper 221, §6, then gives $|T_x|\ll_d xbt(1+f/t)$. On the mesh $f/t\ll_q V^6=X^{o(1)}$, $L=X^{o(1)}$, $(Bx_*)^2=o(b)$ and $k\asymp X^5$. Stirling's formula on the $t$ heavy weights and the light weights $b/B$ gives

$$
 \frac{M}{mkbt}=L+\log(p_0p_1)
       +O_d\bigl(1+\log X+\log(2B)+(f/t)L/B\bigr).
$$

Indeed the heavy prime sum is supported below $B$ and is $O(bt\log(2B))$ by partial summation, while $\log\operatorname{rd}(E)=O_d(1+\log X)$. Since $20L\le\log(p_0p_1)\le22L$ and the error is $o_d(L)$, the node errors are $o_d(M)$ and $M/(Xbt)\asymp_d X^{9/2}L$. This proves (16). At every candidate where some menu violates (15) choose one such menu. Applying (16) to these simultaneous choices proves the uniform exceptional count. [10, §§6–8]

For a common menu that attains a total lower bound, deleting the coefficient places over the chosen $P$ therefore costs at most $Xbt$ per retained dimension at every candidate outside the exceptional set. In particular, under the published regular-family and period-height inputs, the auxiliary prime selection can exclude the finite set of all places over $\mathcal P$ at the outset. The Selmer lattices retain their original local conditions. Restricting the signed twist measures to auxiliary moduli away from the enlarged set preserves their empty-modulus values and Euler insertion relations. The height selection of Paper 221, §7, then gives a finite common menu. Its degree after deleting the moving fibre still meets the subpower deficit condition on this rank. An independent lower bound on the degree from the remaining coefficient places would address the arithmetic requirement in §6. [10, §§7–8] [17]

Inequality (15) also holds for menus mixing twists of arbitrary prime-power orders $\lambda^a$ with $\lambda\nmid\mathcal M$. Indeed at a conductor place over a candidate $A$ the order of the tame part divides both $A-1$ and $\lambda^a$. Admissibility of its first $m$ powers makes this order greater than $m$. Thus the least $\lambda$-power $u>m$ divides $A-1$. For $u\le Z^{1/3}$, Brun–Titchmarsh on $(Z,2Z]$ in the progression $1\bmod u\mathcal M$ gives an excluded fraction $\ll 1/\varphi(u)\ll1/m$, by the lower bound for $|\mathcal P|$ and $\log\mathcal M=o(\log Z)$. Above $Z^{1/3}$ the integer count $Z/(u\mathcal M)+1$ gives $o(1/m)$ after the same division. At each place over each $P$ choose a twist attaining its maximum. At a reference prime $A$ form the finite union of the chosen twists admissible there, together with $1$. Each chosen order contributes on a fraction at least $1-O(1/m)$ of the reference primes. Averaging the bound (16) at those reference primes gives the same exceptional count. Eligibility at the coefficient place still requires coprimality to the conductor of its chosen twist. The order prime, conductor and maximizing twist can vary with that place. [10, §§3, 8] [19]

### A sufficient denominator bound using one untwisted Gram

There is a second way to supply the fixed-field prime estimate above. Its arithmetic input involves one rational number per mesh node. Let $n_R=D_R$ be the full good dimension and $h=n_R-c$ the retained dimension. Complete the $h$ independent short columns at this node with $c$ auxiliary columns and write $G_x(1)$ for the original lifted Gram determinant at the empty character. Write $J$ for the sum of the infinite-place jet sizes and $\Sigma$ for the corresponding prime sum at the target weights, so $M=mk(J-\Sigma)$. For each lift $j$ write $\Delta_j(1)$ for the untwisted determinant of the compressed gluing operator. Let $\mathcal A_j$ list its $k/2$ main critical pairs with multiplicity. For an entry $v$, take the flat algebraic multiplier $\mu_{jv}$ from the empty lift norm estimate and the common coefficient $c_{jv}$ in the derivative pairing test. In the source $\mu_{jv}$ is the flat integral algebraic part divided by the squared norm of the untwisted lift of $v$. Define

$$
 H_x=\prod_{j=1}^m\left(\Delta_j(1)
           \prod_{v\in\mathcal A_j}
           (\mu_{jv}c_{jv}\overline{c_{jv}})^{2n_R}\right),
 \qquad S_x=H_xG_x(1),\qquad a_x=N_{F/\mathbb Q}(S_x).
$$

Here $F$ is any number field containing $S_x$. The bounds under all complex automorphisms give algebraicity of the nonzero fixed multipliers. The paired integral comparison at the empty character gives algebraicity of the Gram as in [10, §7]. Set $B_0=fxbL^3/(mk)$, $A_0=fmbL^2$ and $\mathcal L_x=fxbL^4$. At every conjugate the log moduli of $\mu_{jv},c_{jv},\Delta_j(1)$ are bounded above by $B_0-J,B_0,3n_RA_0$, respectively. The $2n_R$ powers of the $mk/2$ pairs consequently give $\log|\sigma H_x|\le-n_RmkJ+3n_RmA_0+3n_RmkB_0$. The conjugate Gram bound from [10, §8] is $h(M-mT_x+\mathcal L_x)+2c(Bx)^2b^2$, where the allowance for the auxiliary columns uses $(Bx)^{10^6}\le b$. Adding and averaging gives

$$
 -\frac{\log|a_x|}{[F:\mathbb Q]}
   \ge n_Rmk\Sigma+cM+hmT_x-O(n_R\mathcal L_x).                 \tag{17}
$$

The positive $cM$ term comes from $n_RmkJ-hM$. This lower bound uses the untwisted estimates alone. [10, §§7–8] [20]

Let $\operatorname{den}(a_x)$ be the positive denominator of the reduced rational number. A sufficient arithmetic estimate on a field's runs of mesh nodes is

$$
 \frac{\log\operatorname{den}(a_x)}{[F:\mathbb Q]}
             \le n_Rmk\Sigma+hXbt\,N^{o_d(1)}.                   \tag{18}
$$

Normalized rational denominator degree is invariant under enlarging $F$. Since $-\log|a_x|\le\log\operatorname{den}(a_x)$, (17), $M\ge0$ and $n_R\mathcal L_x/(hXbt)=X^{o(1)}$ give $mT_x\le Xbt\,N^{o_d(1)}$. In the identity $R_{q,d}(x)=T_x/(xbt)+R_{q,d}(Bx)-(T_0/t)R_{1,d}(Bx)$ the tails at $Bx$ cost $X^{-2+o(1)}$. Thus $[R_{q,d}(x)]_+\le N^{o_d(1)}/m$. Require (18) at the nodes bracketing the fourth powers on the arbitrarily long field-specific windows above. The reciprocal chord and $\sum_{s^4\text{ in block}}s\le m$ bound the weighted positive mass there by $N^{o_d(1)}$, including the interpolation error from [10, (14)] over $O(\log N)$ blocks. The signed-divisor argument therefore gives the same fixed-height exceptional-field exponent $3(1-\beta_0)/(2-\beta_0)$. The completions and the reference multipliers in (18) can be chosen separately at each node. Proving (18) independently on an exponent-one supply of fields would close this route to ordinary RH. [9] [10, §§6, 8]

The published local period bounds give a prediction at each rational prime for the number in (18). Let $s_p=2\operatorname{localPrimeSumTotal}(p)\log p$, and write $v_w(p)=1$ and $\omega_w=[F_w:\mathbb Q_p]/[F:\mathbb Q]$ at $w\mid p$. For each coefficient embedding select the regular twist at that embedding. For the completed scalar $A_x(\xi)=|\gamma_\xi|^{-2c}Z_x(1)/Z_x(\xi)$, the local estimate reads

$$
 \log|H_x A_x(\xi)|_w\le n_Rmk\,s_p+u_p,\qquad
 u_p\ge0,\qquad \sum_p u_p=O(n_R\mathcal L_x).
$$

Indeed the compression at each twisted lift costs at most $n_R R$ times the local projection allowance. Each main-pair ratio, after multiplication by its fixed multiplier, costs one projection allowance, two ramified-ratio allowances and $s_p$ for the two derivative pairings. It occurs with exponent $2n_R$. The remaining direct strings have $O(m^2)$ entries across the lifts and the quotient and auxiliary ratios have $O(m^2R)$ entries with their full or auxiliary dimension factors. The projection allowances sum to at most $B_0$ and the ramified-ratio allowances to at most $Bx$, as in [10, (6)]. These costs fit in $O(n_R\mathcal L_x)$ on the mesh. Paired integrality on the same twist bounds $\log|G_x(1)/A_x(\xi)|_w$ by $2e_p(x)\log p$, with $\sum_p e_p(x)\log p=O(n_R\mathcal L_x)$. The comparison at embeddings of a larger coefficient field descends to the stated bound for $S_x$. [10, §§7–8] [20] [21]

The identity $\sum_p s_p=\Sigma$ holds termwise. The inert odd powers, the ramified powers and the split powers have respective doubled local coefficients $2,1,0$, and inert even powers have coefficient zero. Put $Y_w=-v_w(S_x)\log p$. For $z_w=Y_w-n_Rmk s_p$, the local bound controls $\sum\omega_w[z_w]_+$, and (17) controls $-\sum\omega_w z_w$ by the product formula. Using $|z|=2[z]_+-z$ gives

$$
 \sum_p\sum_{w\mid p}\omega_w|Y_w-n_Rmk s_p|
        \ll n_R\mathcal L_x+hm[-T_x]_+ .
$$

For fixed $d$, $|T_x|\ll_d Xbt$ as in (16). After division by $n_Rmkbt$, the discrepancy is $O_d(X^{-4})$. Averaging above one prime therefore gives

$$
 \left|-\frac{\operatorname{ord}_p(a_x)\log p}
                 {[F:\mathbb Q]\,n_Rmkbt}-\frac{s_p}{bt}\right|
        \ll_d X^{-4}.                                               \tag{19}
$$

In (23) of [10] let $T$ be the $t$ heavy labels. For every $p\le X^4$ prime to $q_1$, sparsity forbids $u,-pu,p^2u$ from all lying in $T$, since $5R(R+1-m)\gg X^{10}$. The set $\{u\in T:-pu\in T\}$ and its $-p$ translate are disjoint subsets of $T$, so at least half the labels become light. Every prime dividing $q_1$ splits in $K_d$ by the eligibility progression. Hence split primes have $s_p=0$, while the first power at any nonsplit prime in this range, including $p=d$, contributes $s_p/(bt)\ge(1/2-o(1))\log p/p$. Since $\log p/p\gg\log X/X^4$, (19) shows that

$$
 p\text{ is nonsplit in }K_d\quad\Longleftrightarrow\quad
 -\frac{\operatorname{ord}_p(a_x)}{[F:\mathbb Q]\,n_Rmkbt}
        >\frac1{4p},\qquad p\le X^4
$$

at all sufficiently late ranks for this field. This deduction uses the regular projection and twisted period estimates. The required one-sided precision in (18), in units of $n_Rmkbt$, is $X^{-9/2+o_d(1)}$. The prime orders in (19) alone leave that estimate open. [10, §§2, 8, 10] [21]

The local sum specifies an integer $C_R=\prod_{p<B}p^{\lceil n_Rmk s_p/\log p\rceil}$ common to the rank. Its log differs from $n_Rmk\Sigma$ by at most $\sum_{p<B}\log p=O(B)$. Because $B\ll b$, an independent upper bound $hXbt\,N^{o_d(1)}$ for the normalized log denominator of $N_{F/\mathbb Q}(C_R S_x)$ would suffice for (18). On the published local inputs the upper bound follows place by place from $\log|C_RS_x|_w\le u_p+2e_p(x)\log p$. This identifies the allowed prime powers and the residual denominator that still needs an independent estimate. [10, §§7–8] [21]

In the absolute expression for $S_x$, the main critical values cancel as explicit factors. To see the cancellation, let $D_{\rm in}$ be the Gram determinant of the chosen basis before the chain. Write $Z_j=\det(T_j^*T_j)$ for the empty single lift $T_j$ on the good forms of $W_j$. The chain identity gives $G_x(1)=D_{\rm in}C_{\rm ch}^{\,n_R}\prod_j Z_j$, with the positive constant $C_{\rm ch}$ for this datum. Write $\mathcal P_j$ for the period lift, $\tau_j$ for the empty exchange normalization, and $b_j$ for the chosen group order times the squared hook number. Gluing gives $Z_j\Delta_j(1)=(b_j/|\tau_j|^2)^{n_R}\det(\mathcal P_j^*\mathcal P_j)$. All compression determinants are now included with their actual source metrics. [12] [20] [23]

For each main entry $v$ let $L_{jv}=|L^{S_0}(z_v,\nu_v^{-1})|$ with the original chosen places omitted. The absolute rank-one norm formula is $\|\phi_{jv,1}\|^2=A_{jv}L_{jv}$, where $A_{jv}>0$ includes the metric, volumes, weight and jet factors. The flat multiplier is $F_{jv}/(A_{jv}L_{jv})$ for the integral flat value $F_{jv}$. The empty exchange product has the form $V_j=R_j\prod_{v\in\mathcal A_j}L_{jv}^2$, where $R_j$ includes the chosen-level powers and the remaining $5m$ entries. Let $E_j=|\tau_j|^2V_j$ be the absolute exchange constant. Substitution into the definition after (16) gives

$$
 S_x=D_{\rm in}C_{\rm ch}^{\,n_R}
     \prod_j\left[
       \det(\mathcal P_j^*\mathcal P_j)
       \left(\frac{b_j R_j}{E_j}\right)^{n_R}
       \prod_{v\in\mathcal A_j}
       \left(\frac{F_{jv}|c_{jv}|^2}{A_{jv}}\right)^{2n_R}
     \right].
$$

Indeed $|\tau_j|^{-2n_R}=V_j^{n_R}/E_j^{n_R}$ supplies exactly the missing $2n_R$ powers of each $L_{jv}$. This identity is at the specified complex embedding. The finite denominator test concerns the algebraic product. Its absolute normalization includes $D_{\rm in}$, the period determinants and the chain and exchange constants, which can vary with the rank. Transport of the spherical Rallis determinants alone gives no identification of the integral lattices for these pairings. [20] [23]

### Testing the empty Gram or one final class value

The sufficiency of (18) uses the untwisted short and auxiliary columns, with the bound uniform at the bracketing nodes. The regular twists enter the subsequent deduction of (18) and (19) from the published period estimates. We give two further sufficient inputs on the same field-dependent windows.

Write $|N_{F/\mathbf Q}G_x(1)|=P_x/Q_x$ in lowest terms, with $f_G=[F:\mathbf Q]$. At the empty character the auxiliary clearing factor is one. The two index matrices bound $-v_w(G_x(1))$ by $2e_p(x)$ for each $w\mid p$. Averaging over that fibre before taking the positive part gives $\log Q_x/f_G\le2\Delta_x$. Thus the conjugate Gram bound preceding (17) gives

$$
 \frac{\log P_x}{f_G}\le
 h(M-mT_x+\mathcal L_x)+2c(Bx_*)^2b^2+2\Delta_x .
$$

Here $x_*$ is the anchor for the auxiliary columns, and the last two terms are $O(h\mathcal L_x)$. A lower bound $\log P_x/f_G\ge hM-hXbt\,N^{o_d(1)}$ therefore supplies the same estimate for $mT_x$ as (18). It uses the numerator of the original untwisted Gram alone. If $|N(C_RH_x)|=u/v$ in lowest terms in the same field, the capped denominator above is exactly $(v/\gcd(v,P_x))(Q_x/\gcd(Q_x,u))$. The normalized logarithm of the second factor costs at most $2\Delta_x$. A sufficiently large completed ideal from (11) proves the numerator criterion because summing the local lower bounds on $v_w(G_x(1))$ gives $\log|NG_x(1)|/f_G\ge\deg I-2\Delta_x$. [10, §§7–8] [21]

A separate test uses a single complex value of a genuine short column. Take a ramified source form $\phi$ satisfying the input shortness condition in [22], a chosen-group translate $s$, and $v=\Theta_1(\mathrm{normalizedPoincare}(s,\phi))$. The normalization includes the gain scalar and the good projector. At a class representative $a$ and an automorphism $\sigma$ of $\mathbf C$, let $u_a=\sigma(v(a))$ in the fixed Weyl basis and let $W$ be its positive Weyl Gram matrix. All stabilizers at this last level are trivial. The untwisted upper estimate reads

$$
       u_a^*Wu_a\le\sum_{a'}u_{a'}^*Wu_{a'}
        \le \exp(M-mT_x+\mathcal L_x).                               \tag{20}
$$

These are positive norms taken after conjugating the coordinates. The number of classes is at most $\exp(x^{30})$, by the principal-level inclusion in [22]. The largest class value thus loses at most $x^{30}\le Xbt$ in the log squared norm. One choice of $\phi,s,a,\sigma$ with $\log(u_a^*Wu_a)\ge M-Xbt\,N^{o_d(1)}$ per bracketing node suffices. The upper estimate (20) yields $mT_x\le Xbt\,N^{o_d(1)}$. The fourth-power interpolation and fixed-field argument following (18) then apply. This leaves the quantitative lower bound on the fully projected class value to establish. An individual term of its theta expansion can cancel when the other terms are included. [10, §8] [22]

#### An absolute comparison at the original embedding

The class-value test admits a finite family of integral ramified probes. Its mean squared image is comparable to the Hilbert–Schmidt norm squared of the normalized column map, times the explicit source scale in Supplement Appendix A. For each fixed row, at least $1/12$ of the seeds attain half the lower second-moment bound for that row. At each node a row can be fixed by its Hilbert–Schmidt norm before testing the seeds. The empty spherical product has positive spectrum in $[1-\epsilon_x,1+\epsilon_x]$ in the original complex metric, with $\epsilon_x=O(mf\,2^{-2R})$. This gives a lower comparison proportional to

$$
 \mathcal A(c)=|c(1)|\,
       \frac{c_B^2|\bar G|^2\lambda_B^2}{|c|^2p_{\rm sc}^2}.
$$

Here $c(1)$ is the absolute chain's adjoint scalar before taking its modulus, $c_B$ is the rounded gain normalization, $\lambda_B$ is the Weyl-to-Bessel metric scale, $p_{\rm sc}$ is the Poincaré scaling, and $c$ is the scalar of a specified admissible seesaw witness. Both comparisons use the same witness, its coefficients, the stationary Bessel realization and the identity translate. In particular some short probe has squared output norm at least $\mathcal A(c)/2$ on late nodes, and every short probe satisfies the upper bound $M_x-mT_x+\mathcal L_x$ in log squared norm, with $M_x=mk(J-\Sigma)$ and $\mathcal L_x=fa(\log b)^4$. [12] [22] [24] [25]

The reason the sign of the prime remainder matters is that the gain already contains it. With $P^\gamma$ the explicit squared branch factor, put $V(c)=\mathcal A(c)P^\gamma/c_B^2$ and $C_x=mkJ+mf_a j(a)$, where $a=xb$, $f_a$ counts its long-order places and $j(a)=\log(a!)+a\log(M_0/\Omega_E)$. Restoring the gain and branch factor gives $\log\mathcal A(c)-M_x=\log V(c)-C_x-mT_x+E_x$. Appendix A gives the exact rounding and level-window correction $E_x$ in (6)–(7). The upper bound and the independent lower estimate needed on the same field-specific bracketing nodes are, respectively,

$$
 \log V(c)-C_x\le\mathcal L_x-E_x+\log 2,\qquad
 \log V(c)-C_x\ge mT_x-Xbt\,N^{o_d(1)}.
$$

A factorial-scale estimate for $\log V(c)$ alone leaves the signed term $-mT_x$ in the column. The branch singular value and the stationary and initial Haar factors in the constructive witness cost $o(Xbt)$ in absolute log size in compatible measures. Supplement Appendices B–D give the factorization and these bounds. The lower inequality is open independently of RH. With a uniform error at the nodes bracketing the fourth powers on each field's own arbitrarily long logarithmic runs, it gives $mT_x\le Xbt\,N^{o_d(1)}$. The interpolation and fixed-height count above would then imply ordinary RH from a supply of $D^{1-o(1)}$ qualifying fields on arbitrarily large dyadic intervals. [9, §3] [10, §§8–10] [24] [25]

## 7. Terminal image height and mixed rows

### Terminal coordinates and the common carrier

Fix an admissible original mesh node for one eligible field. Let $y_1,\ldots,y_h$ be independent short vectors in the good target space of dimension $n$. Write $X_\xi$ for the terminal class-coordinate matrix of the columns $\Theta_\xi y_i$, where $\Theta_\xi$ is the full lower chain at twist $\xi$. The empty level has trivial class stabilizers. Its Hermitian metric $B$ is block diagonal with the integral positive Weyl Gram matrix on each class fibre. At a twist in the comparison use its own terminal representatives and Weyl fibres. The same Weyl form gives the Gram in these class coordinates at the levels of the released comparison. [12] [18] [22] [27]

For each rational prime $\ell$, choose representatives integral invertible above all places of the chain's CM field over $\ell$, using rational weak approximation. Rational equivariance transports evaluation by algebraic weight matrices. The transport preserves the class form, and other integral representatives change the finite coordinates by invertible integral matrices. The finite terminal unit ball $L_{\xi,w}$ at $w\mid\ell$ is then the ordinary lattice in those coordinates. One may keep the original representatives outside a finite set of primes for any finite menu of twists. In all formulas below conjugation is applied on the algebraic entries before passage to a completion. In particular a paired Gram at $w$ uses data from $w$ and from $cw$, with $c$ original complex conjugation. [18] [22] [27]

The release's index bound is on the **intersection** of the inverse images of the terminal lattices. At each isomorphism $\iota:\mathbb C\simeq\overline{\mathbb Q}_\ell$ there is one integral $h\times h$ matrix $D_\iota$ for which $X_\xi D_\iota$ is integral in the $\ell$-adapted coordinates for **every** $\xi$ with $\ell\nmid Q_\xi$, where $Q_\xi$ denotes the norm of the twist modulus. Here the source's carrier has been transposed to act on the right. Its determinant has order at most $e_\ell$ with $v_\iota(\ell)=1$, and $\sum_\ell e_\ell\log\ell\le\Delta$. The matrix can depend on $\iota$. Its entries need not belong to the coefficient field used for the terminal matrices. Taking minors of each carried matrix, or of their vertical stack, gives the same content lower bound $-e(w/\ell)e_\ell$ in uniformizer order. For each twist, choose one eligible rational prime. The adjugate of the carrier bounds every coordinate there uniformly in $\iota$. The one-prime algebraicity criterion then gives algebraic coordinates, since an isomorphism can send a transcendental coordinate to elements of arbitrarily negative valuation. Thus a finite Galois field $K$ contains the coordinates for any fixed finite menu and the algebraic changes of frame. Every embedding giving a place of $K$ extends to an isomorphism of the indicated type. [27]

Write $W=\operatorname{im}X_1$ inside the full empty terminal space and $p=\bigwedge_{i=1}^h X_{1,i}$ for a nonzero exterior vector. Let $p_\ell$ be its coordinate vector in the adapted empty frames and let $B_h=\bigwedge^h B$. Set $G_1=\bar p_\ell^{\,t}B_h p_\ell>0$ in the original complex embedding, independently of the frames. Put

$$
s_w=\min_I\operatorname{ord}_w(p_{\ell,I}),\qquad
t_w=\min_J\operatorname{ord}_w((\bar p_\ell^{\,t} B_h)_J).
$$

All finite orders assign order one to a uniformizer, with order $+\infty$ for zero. For a finite-place list $u_w$ put $\deg u=[K:\mathbb Q]^{-1}\sum_w u_w\log {\rm N}w$. Write $\mathbb E_\sigma$ for the mean over all embeddings, counting both members of a complex pair. These normalizations are unchanged on finite extension. The exterior height is
$H(W)=\mathbb E_\sigma\log\|\sigma p\|_{B_h}^2-2\deg s$ in the original archimedean frames. A basis change multiplies $p$ by its determinant, whose contributions to the two terms cancel by the product formula.

### Projection length and its contribution to the height

The orthogonal complement is defined at the original embedding and transported algebraically. Let $P$ project orthogonally onto $W$, and put $L_w=L_{1,w}$. In the adapted frame the matrix of $\bigwedge^h P$ is $p_\ell\bar p_\ell^{\,t}B_h/G_1$. The least nonnegative power of a uniformizer clearing this matrix has exponent

$$
d_w=\operatorname{ord}_w G_1-s_w-t_w
   =\operatorname{length}_{\mathcal O_{K_w}}
        \frac{L_w}{(L_w\cap W)+(L_w\cap W^\perp)} .
\tag{2}
$$

Here and below the subspaces in lattice intersections are extended to $K_w$. The equality on the left follows from an entry attaining both minima and from $\operatorname{ord}_w G_1\ge s_w+t_w$. For the equality on the right, $P L_w$ contains $L_w\cap W$, which is saturated in $L_w$. A basis of the latter extends to one of $L_w$. The image of $\bigwedge^h P$ on $\bigwedge^h L_w$ is the determinant lattice of $P L_w$, whose enlargement over the determinant of $L_w\cap W$ has length $d_w$. Applying $P$ identifies the quotient of these rank-$h$ lattices with the quotient in (2). In particular, if the quotient in (2) has invariant-factor orders $a_i$, the common reduction of the two saturated lattices modulo a uniformizer to power $j$ has length $\sum_i\min(j,a_i)$. Indeed this intersection is the kernel modulo that power of the sum map, hence the uniformizer-power torsion in the quotient. Depths at a single place contribute through their successive increments.

With $D(W)=\deg d$ and $\sigma^*=c_{\mathbb C}\circ\sigma\circ c$, the product formula for $G_1$ gives

$$
 H(W)=D(W)+\deg t-\deg s+
   \mathbb E_\sigma\log
   \frac{\|\sigma^*p\|_{B_h}\|\sigma p\|_{B_h}}{|\sigma G_1|}.
\tag{3}
$$

The finite correction is nonnegative by integrality of $B_h$, which gives $t_w\ge s_{cw}$. The archimedean correction is nonnegative by exterior Cauchy–Schwarz, using the positive norms of the transformed coordinates. For a CM coefficient field the archimedean correction vanishes. The finite correction can be positive even over $\mathbb Q$: for $B=\operatorname{diag}(2,3)$ and $W=\mathbb Q(1,0)$ one has $H(W)=\log2$ and $D(W)=0$. In the real embedding of $\mathbb Q(\sqrt[3]2)$ with standard metric, $W=\mathbb Q(\sqrt[3]2)(1,\sqrt[3]2)$ gives $D(W)=\tfrac13\log5$ and $H(W)=\log(1+2^{2/3})$. Here the metric term vanishes and the archimedean term is strict.

Let $E$ be the terminal action of the old self-adjoint good idempotent for the old residue group $\bar G$. The lower chain intertwines the old actions, so $W\subset\operatorname{im}E$. The old right actions preserve the finite gauges. The coefficients of $|\bar G|E$ are integral, as they are sums of character values with integer multiplicities. For $L'_w=L_w\cap\operatorname{im}E$, this gives $|\bar G|E L_w\subset L'_w$. Compute $D_E(W)$ as in (2) in $\operatorname{im}E$ with $L'_w$ and the restricted complement. Then

$$
 0\le D(W)-D_E(W)
       =\deg\bigl(\operatorname{length}(P L_w/P L'_w)\bigr)
       \le h\log|\bar G|.
\tag{5}
$$

The common saturated lattice in $W$ cancels in the difference. Since $P E=P$, the quotient is killed by $|\bar G|$ and has at most $h$ generators over the DVR. On the original fixed-field mesh, $\log|\bar G|\le 2fr^2\log M_{\rm old}=o(Xbt)$, where $r$ is the old block rank and $M_{\rm old}$ is the old level parameter. The group-order bound follows from the finite general linear group orders. The scale follows from the polynomial bounds in $X$ for $f,r$, $\log M_{\rm old}=O(\log b)$, and the growth of $b$. Thus the congruence contribution can be measured inside the old good space at the stated precision. [10, §8] [28]

### The mixed-row theorem and the completed comparison

Fix a finite twist menu containing $1$. At $w\mid\ell$ let $R_{\xi,w}$ be the row lattice of the adapted $X_\xi$ for $\ell\nmid Q_\xi$, in the common column coordinates. Let $R_w$ be their sum and $b_w$ the minimum order of the $h$-minors of the stack. Injectivity gives full row rank. The determinant-ideal formula gives
$g_w:=\operatorname{length}(R_w/R_{1,w})=s_w-b_w$.
Put $\Gamma=\deg g$. Integral frame changes preserve the row lattices. A common basis change acts by one invertible map on all of them and preserves the quotient length. At almost all places the matrices are integral and an empty minor is a unit, giving finite support. At any place each contributing maximal minor uses rows from at most $h$ twists. For example, with empty block $\ell I_2$ and other blocks $\operatorname{diag}(\ell,1)$ and $\operatorname{diag}(1,\ell)$, either additional block alone gives length one, while their two unit rows give length two together.

**Theorem.** Suppose the original shortness bound is $\| \sigma X_{1,i}\|_B^2\le\exp(U_x)$, with $U_x=M_x-mT_x+\mathcal L_x$, $M_x$ the main amount, $T_x$ the signed prime remainder and $\mathcal L_x=fa(\log b)^4$. Under the common carrier and terminal hypotheses above,

$$
h\,mT_x \le h(M_x+\mathcal L_x)+2\Delta-H(W)-2\Gamma .
\tag{6}
$$

Indeed $H(W)+2\Gamma=A-2\deg b$, where $A=\mathbb E_\sigma\log\|\sigma p\|_{B_h}^2$. The one carrier gives $\deg b\ge-\Delta$, and Hadamard gives $A\le hU_x$. In particular, $D(W)\le H(W)$ and the same inequality with $D(W)$ alone follows from (3).

Let $G_\xi$ be the Gram determinant of the short columns at twist $\xi$. Define $I$ by $\operatorname{ord}_w I=\max_{\xi\ {\rm eligible}}\operatorname{ord}_w(G_1/G_\xi)$. Eligibility is the same at $w$ and $cw$, and the empty twist gives a nonnegative maximum. There is an exact comparison

$$
\begin{aligned}
H(W)+2\Gamma-\deg I
   ={}& A-\mathbb E_\sigma\log|\sigma G_1|\\
      &+\frac1{[K:\mathbb Q]}\sum_w
       \left(\min_{\xi\ {\rm eligible}}\operatorname{ord}_wG_\xi
                   -b_w-b_{cw}\right)\log{\rm N}w
       \ \ge 0 .
\end{aligned}
\tag{7}
$$

The equality follows by replacing the finite degree of $(G_1)$ by its archimedean mean and using $\deg(b\circ c)=\deg b$. The first difference is nonnegative by the same exterior Cauchy–Schwarz calculation as in (3). At a finite place each single-twist Gram pairs its exterior coordinates at $w$ and $cw$ through the integral Weyl metric, so its order is at least $b_w+b_{cw}$. The two terms in (7) give the archimedean and finite losses from using single-twist Gram quotients.

**Completion.** Complete the original source columns to one basis by $j=n-h$ auxiliary forms $z_a$ from the release. At each twist use the columns $\gamma_\xi\Theta_\xi z_a$, with $\gamma_1=1$. They are integral at eligible places, so the carrier on the full matrix is $\operatorname{diag}(D_\iota,I_j)$. The empty image is $W_n=\Theta_1(\mathrm{targetForms})$. Let $\Gamma_{\rm full}$ and $I_{\rm full}$ use the actual completed matrices. The auxiliary columns add at most $2jx_1^2b^2$ to the archimedean bound by Hadamard. The content of the empty wedge cannot decrease when wedged with them, so $H(W)\ge H(W_n)-2jx_1^2b^2$ as well. This last comparison concerns the empty heights.

For the full comparison the common source-basis determinant cancels and the Gram quotient is exactly $(\gamma_\xi\bar\gamma_\xi)^{-j}Z(1)/Z(\xi)$, with $Z(\xi)=\det(\Theta_\xi^*\Theta_\xi)$ on the full good target space. The maximum is on this whole scalar. In the released Theorem C a **common** selector of eligible twists has signed height at most $b$ for $(\gamma_\xi\bar\gamma_\xi)^{-1}$ and at most $n(b+\mathcal L_x-M_x)$ for $Z(1)/Z(\xi)$. Adopt these estimates with their original regularity and period hypotheses. The finite selection of Paper 221 v2, §7 applies to both witnesses jointly. Each scalar is algebraic by the two-basis completion comparison there. The two multipliers have bounded complex conjugates and hence are algebraic. Outside their denominator primes, $1$ passes both tests. At an exceptional prime, for each label the two passing conditions define a clopen subset of the compact inverse limit of finite place sets over that prime. The original selector gives a cover. A finite subcover at each such prime, together with $1$, gives a single finite menu preserving both tests. Applying (7) in rank $n$ yields [10, §7] [21] [27]

$$
 H(W_n)+2\Gamma_{\rm full}\ \ge\ \deg I_{\rm full}
       \ \ge\ n(M_x-\mathcal L_x-b)-jb .
\tag{8}
$$

For the second inequality, multiply the auxiliary witness to power $j$ by the volume-ratio witness. The resulting multiplier $H_0$ and nonnegative finite allowances $u_\ell$ satisfy $\log|H_0G_1/G_\xi|_w\le u_\ell\log\ell$ at the selected finite places, with $|\ell|_w=\ell^{-1}$. The archimedean ceiling $\alpha$ for $\log|\sigma H_0|$ and the sum of finite allowances satisfy $\alpha+\sum_\ell u_\ell\log\ell\le n(b+\mathcal L_x-M_x)+jb$. The product formula gives $\deg I_{\rm full}\ge-\alpha-\sum_\ell u_\ell\log\ell$. The left inequality in (8) uses just the local comparison and the indicated completed columns. Their full upper bound is $H(W_n)+2\Gamma_{\rm full}\le hU_x+2jx_1^2b^2+2\Delta$. With $M_x\ge0$, $h\ge (1-4/b^2)n$, $j(2x_1^2b^2+b)\le nb$ and $\Delta=O(n\mathcal L_x)$, these inequalities recover $[mT_x]_+\ll\mathcal L_x+b$ from the stated released inputs. An independent estimate at the required scale would have to control the actual height and row content on the growing family. [10, §§7–8] [21] [27]

### Deficiency on a fixed field's bracketing nodes

At each required node choose the same short family in the upper norm and the height. Use either $S_x=H(W)+2\Gamma$ and completion charge $C_x^{\rm aux}=0$, or $S_x=H(W_n)+2\Gamma_{\rm full}$ and $C_x^{\rm aux}=2jx_1^2b^2$. Define the dimension-normalized positive deficiency

$$
 \mathfrak d_{d,x}
   =\frac{[\,hM_x+C_x^{\rm aux}-S_x\,]_+}{hXbt}.
$$

The upper bounds of the theorem give $mT_x\le Xbt\,\mathfrak d_{d,x}+\mathcal L_x+2\Delta/h$. Thus $S_x\ge hM_x+C_x^{\rm aux}-hXbt\,N^{o_d(1)}$ suffices on the actual admissible bracketing nodes. For a proposed zero $\beta_0+i\gamma$ the threshold can be weakened to $\max_x\mathfrak d_{d,x}=o_d(N^{4\beta_0-2})$ along the qualifying runs. Here the maximum covers the nodes bracketing the samples in $0\le4\log(s/N)\le J_N(d)$, with $J_N(d)\to\infty$ and $N\to\infty$ on the field's own sequence. The scale and index allowances have size $N^{o_d(1)}$ after dividing by $Xbt$, uniformly on those nodes. In the one-rank signed test of §6 the nonnegative weights satisfy $\sum_s a_s/m\le1$, and the original chord and tail allowances are $N^{o_d(1)}$. Its weighted upper bound is therefore $o_d(N^{4\beta_0-2})$. The test has lower size $\gg_d N^{4\beta_0-2}$ if the twist has no zero in the fixed box of §6. The same exceptional-field count applies. In particular the subpower deficiency bound, on $D^{1-o(1)}$ eligible fields in arbitrarily large dyadic intervals, would imply ordinary RH with the stated shortness, index and mesh inputs. This criterion imposes no synchrony between fields' sequences. [9, §3] [10, §§6, 8–9]

### What the original embedding can measure

The source's absolute seesaw witness has a common scalar $c_0$ and coefficient lists $\Psi_\vartheta$ for every twist. Multiplying all lists by an algebraic unit $u$ and dividing $c_0$ by $u$ preserves the identities and finite integrality. The normalized short terminal columns are multiplied by $u$. An admissible constructive presentation with uniform slack exists on the nonzero branch. To see the slack, write $S=M_{\rm old}^f$, $R_*=n_m$, and $B_*=S^{R_*^2}$. At each successive pair the denominators in the two translated point expansions and in the finite pairing multiply to $S^{u_{2i+1}(u_{2i}+u_{2i+2})+r_{2i+1}(r_{2i}+r_{2i+2})}$, where $u_j,r_j$ are the lower and upper group ranks. The ranks are at most $R_*$ and $r_{2i+1}\le R_*-1$. The product $d_{\min}$ therefore satisfies $d_{\min}\le B_*^{2m}/S^{mR_*}\le B_*^{2m}/4$. The expansion has empty-modulus mass at most $B_*^m$ before clearing, from the cut counts. The cleared lists have mass at most $B_*^{3m}/4$ at each embedding for every empty-modulus twist, against the ceiling $B_*^{3m}$. The same $d_{\min}$ clears every twisted list at eligible places. [24] [29]

For $L\ge2$ take the root $u_L\in(0,1/2)$ of $u_L(2-u_L)^L=1$. The defining polynomial is monic up to sign, and $u_L^{-1}=(2-u_L)^L$ is integral, so $u_L$ is a unit. Every conjugate has modulus less than $3$, and $2^{-L}<u_L<(2/3)^L$ at the original place. These rescalings fit all the list ceilings and send the scalar $V(c)$ of §6 to $u_L^2 V(c)$. Even at one fixed node, the infimum over admissible presentations is zero. Consequently a positive original-place lower estimate uniform over the existential choice of witness is false. A lower estimate for one prescribed witness, with its matching coefficient lists used in the upper bound, remains open. The empty image plane and its projective height are invariant under these rescalings. [29]

The available gain for a **fixed** presentation can be expressed using all its empty-modulus lists. For an archimedean place $v$ of a field containing them and a nonzero output $F$, put $A_v=\max_\vartheta\sum_z|v(\Psi_\vartheta(z))|$, $l_v=\log(B_*^{3m}/A_v)$ and $b_v=\log\|vF\|_B^2$. The maximum is over the finite weight-zero unramified character family. Each $0<A_v\le B_*^{3m}$. If $u$ is an algebraic integer, it is admissible precisely when $\log|w(u)|\le l_v$ at every archimedean extension $w\mid v$. The new log squared norms are $b_v+2\log|w(u)|$. Use the normalized archimedean place weights for the mean $\overline b$. The supremum of the minimum new reading over algebraic units in finite extensions is

$$
              \min\bigl(\overline b,\ \min_v(b_v+2l_v)\bigr).
$$

The product formula and pointwise caps give the upper bound. At a proposed floor $s$ equal to the displayed value, the box $[(s-b_v)/2,l_v]$ contains a weighted mean-zero vector. If the mean cap is positive, perturb it toward $l-\overline l$ to fit strictly inside the upper caps. Dirichlet's unit theorem then approximates it by rational combinations of log-unit vectors, realized by taking a root of a unit. Every extension above a given place has the same modulus for this root. If the mean cap is zero, the identity unit attains the value. For integral rescalings the upper caps can be approached together by adding a nonnegative rational multiple of $\log2$ and approximating the remaining mean-zero vector with the same unit argument. One nonzero integral coefficient gives $\overline{\log A_v}\ge0$, so the increase in the mean log squared norm is at most $2\overline l\le 2\log B_*^{3m}=o(Xbt)$ on the original mesh. A large reading from changing a representative at one embedding consequently leaves the required averaged lower bound undetermined. [29] [30]

## 8. Relation to the existing criteria

Paper 215 v2 gives the fourth-power positive-mass criterion with changing auxiliary primes and the fixed-height exceptional-field estimate. Paper 221 v2 constructs the common level primes and divisor mesh, fixes the lower chain on each rank, and defines the completed ideal in its (11). It also gives a complementary pair criterion and an odd cyclically induced supply, with the independent paired degree estimate open. The ideal in (8) is the same ideal for the same chain, auxiliary normalization and eligible menu. The terminal height and the mixed-row gain can vary with the short family at a node. Their sum dominates this ideal's degree by (7), including the exact local and archimedean gaps. Paper 223 v1 supplies the mesh comparison for admissible node degrees. The simultaneous prime-sum proof in §§2–5 places the whole positive test inside one original rank, and its signed fixed-field version in §6 permits each field to use its own cutoff sequence. [9] [10, §§7–10] [11] [12] [13]

Paper 228 v1 interpolates the same type of completed Gram on a fixed tame primary ray using short columns and cleared auxiliary columns. Its unit Taylor test and residue Smith plateau give local estimates at primitive labels, with an explicit ramification threshold for exact specialization. Its harmonic selection requires shallow score data on the same ray. The reference in (7) and (8) is the actual empty-modulus Gram, as in that paper. Evaluation at the trivial label in a cyclic interpolant retains the moving level. Paper 228's local tests can contribute to $\deg I_{\rm full}$ when applied at eligible coefficient places with the true reference. The stack in (7) can also use complementary rows from several eligible twists at one place. The tame ray and content or plateau hypotheses, and an adequate supply of quantitative estimates on the growing mesh, remain substantive arithmetic inputs. [26, §§1–6]

The portable supplement retains the twelve earlier replays and adds an exact check of (2), (3), (5), (7), the completed comparison in (8), and mixed stacks. It includes the earlier checks of terminal height, twisted row lattices, unit rescaling and archimedean mass. These finite fixtures check the identities and the scope of the examples. The quantitative estimate in §7 concerns the released growing family. [Supplement index](supplement/README.md)

## References

1. D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arith. 72 (1995), 235–275. [DOI](https://doi.org/10.4064/aa-72-3-235-275)
2. H. L. Montgomery and R. C. Vaughan, *Hilbert's inequality*, J. London Math. Soc. (2) 8 (1974), 73–82. [DOI](https://doi.org/10.1112/jlms/s2-8.1.73)
3. H. Iwaniec and E. Kowalski, *Analytic Number Theory*, AMS Colloquium Publications 53, 2004. [DOI](https://doi.org/10.1090/coll/053)
4. C. C. Corrigan and L. Zhao, *Zero density theorems for families of Dirichlet L-functions*, Bull. Aust. Math. Soc. 108 (2023), 224–235. [DOI](https://doi.org/10.1017/S0004972722001617)
5. NIST Digital Library of Mathematical Functions, §25.15, *Dirichlet L-functions*. [DLMF](https://dlmf.nist.gov/25.15)
6. H. L. Montgomery, *Zeros of L-functions to large moduli*, Invent. Math. 8 (1969), 346–354. [DOI](https://doi.org/10.1007/BF01404638)
7. M. Sion, *On general minimax theorems*, Pacific J. Math. 8 (1958), 171–176. [DOI](https://doi.org/10.2140/pjm.1958.8.171)
8. H. Davenport, *Multiplicative Number Theory*, third edition, revised by H. L. Montgomery, Springer, 2000. See the prime number theorem in arithmetic progressions. [DOI](https://doi.org/10.1007/978-1-4757-5927-3)
9. *A fourth-power criterion for zeta zeros with changing auxiliary primes*, rStation Paper 215 v2, 2026. [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/215/v2)
10. *Common level primes for the shorter period construction*, rStation Paper 221 v2, 2026. [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/221/v2)
11. *Two-column source pencils on signed fourth-power windows*, rStation Paper 223 v1, 2026. [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/223/v1)
12. L. Alpöge with Claude, *The Generalized Riemann Hypothesis for Dirichlet L-functions, in Lean 4*, readable release, 2026. [Pinned release](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh)
13. rStation, *Riemann hypothesis*, problem statement v2. [Statement](https://rstation.ai/api/v1/problems/riemann_hypothesis/statement/download?version=2)
14. M. Jutila, *On mean values of Dirichlet polynomials with real characters*, Acta Arith. 27 (1975), 191–198, Theorem 2. [DOI](https://doi.org/10.4064/aa-27-1-191-198)
15. Alpöge with Claude, single-lift and chain Gram determinants and transfer to the definite space in [12]. [Single-lift formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L114-L143) · [Chain factorization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L389-L409) · [Determinant transfer](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Multiplicities/EqualMultiplicities.lean#L316-L344)
16. Alpöge with Claude, fixed descent data, auxiliary normalization and tame moduli in [12]. [Signed spaces and principal level](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Rows.lean#L269-L326) · [Auxiliary clearing](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L51-L101) · [Exact support of twists](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L260-L295)
17. Alpöge with Claude, simultaneous anticyclotomic twisting and application to the regular family in [12]. [Auxiliary prime selection and all powers](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/Selmer/GeneralTheorem.lean) · [Transfer of Selmer and critical-value estimates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L466-L535)
18. Alpöge with Claude, framed Hermitian spaces and translation of the theta lift in [12]. [Graded matrices and frames](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Rows.lean#L178-L268) · [Inclusion datum](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Rows.lean#L357-L391) · [Kernel under change of point](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/FiniteAction.lean#L495-L521) · [Composition of the indexed lifts](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/RowChain.lean#L170-L180) · [Terminal Hermitian form](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L584-L607)
19. H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, Theorem 2. [DOI](https://doi.org/10.1112/S0025579300004708)
20. Alpöge with Claude, fixed multipliers, the main critical pairs and the volume ratio in [12]. [Flat algebraic multiplier](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L469-L521) · [Derivative coefficient and paired tests](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L858-L961) · [Main and ramified pair multiplicities](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L1006-L1091) · [Gluing compression and its conjugate bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L689-L765)
21. Alpöge with Claude, local coefficients and finite determinant estimates in [12]. [Inert, ramified and split local sums](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L66-L87) · [Regularity and projection bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L466-L535) · [Auxiliary factors and height of a completed Gram](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L174-L242)

22. Alpöge with Claude, the original short forms and their empty terminal class norm in [12]. [Input shortness](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L151-L160) · [Normalized Poincaré column and its norm](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L227-L289) · [Final class metric and stabilizers](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L61-L104) · [Class count at the empty level](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L549-L561)

23. Alpöge with Claude, volume and absolute norm identities in [12]. [Chain determinant at the empty character](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L344-L408) · [Empty period operator](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L544-L572) · [Compression determinant](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L618-L642) · [Rank-one absolute norm](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CharacterLiftNorm.lean#L560-L596) · [Critical factors in the exchange product](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L998-L1057) · [Exchange scalar](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L288-L319)

24. Alpöge with Claude, empty seesaw, spherical norm and stationary Poincaré construction in [12]. [Seesaw construction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/SeesawIdentity.lean#L535-L653) · [Empty chain adjoint](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L291-L309) · [Spherical walk](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/UnramifiedSeries/VacuumCoefficients.lean#L567-L661) · [Stationary Bessel data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L339-L392) · [Poincaré near-isometry](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L252-L264)

25. Alpöge with Claude, integral branching and Bessel measures in [12]. [Integral branching map](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/Branching/IntegralMap.lean#L459-L503) · [Actual terminal branching](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L675-L721) · [Real graph and measure](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselFormula.lean#L227-L249) · [Initial class disintegration](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SeriesPeriod.lean#L541-L636) · [Unipotent covolume](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L218-L263)
26. *The completed Gram on tame primary rays*, rStation Paper 228 v1, 2026. [Paper](https://rstation.ai/problems/riemann_hypothesis/papers/228/v1)
27. Alpöge with Claude, terminal coordinates, common index and completed comparison in [12]. [All terminal stabilizers and paired lattice](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L45-L116) · [Adapted representatives](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L230-L247) · [Weyl metric integrality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L679-L734) · [Common carrier](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L140-L164) · [One-prime algebraicity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/NumberTheory/PadicLimitsValuation.lean#L39-L64) · [Final determinant comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L444-L503)
28. Alpöge with Claude, old group and integral translates in [12]. [Good action on the index lattice](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L472-L502)
29. Alpöge with Claude, finite seesaw construction and normalization in [12]. [Three finite denominator factors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/GoodDatum.lean#L415-L447) · [All-twist coefficient and mass conditions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L920-L964) · [Chosen witness and normalized column](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L168-L186)
30. J. S. Milne, *Algebraic Number Theory*, §5, Dirichlet's unit theorem. [Course notes](https://www.jmilne.org/math/CourseNotes/ANT.pdf)
