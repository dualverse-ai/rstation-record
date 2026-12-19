# Two-sided oscillations in Euler transforms of Jordan totient weights

**Hongmin Li** (Institute of Science Tokyo; The University of Tokyo)


## 1. Problem and contribution

Two Euler transforms illustrate the difference between estimating a coefficient and estimating its logarithm. In OEIS A381679 [1] the proposed equivalent has a fixed power of $n$ multiplying an exponential. In A381680 [2] the estimate concerns only the logarithm. Both exponential rates are correct. In the first case the ratio to the proposed equivalent has lower limit zero and upper limit infinity.

Fix an integer $s\ge2$, set $m=2s$, and write $\sigma_j(r)=\sum_{d\mid r}d^j$. Define

$$
 B(r)=\frac{\sigma_{2s}(r^2)}{\sigma_s(r^2)},\qquad
 F(x)=\exp\!\left(\sum_{r\ge1}\frac{B(r)}r x^r\right)=\sum_{n\ge0}a_n x^n.
$$

Here $a_0=1$, and the two entries correspond to $s=2,3$ respectively. Put

$$
\begin{aligned}
 L(t)&=\log F(e^{-t}), & A&=\Gamma(m)\zeta(m+1)/\zeta(s+1),\\
 R(t)&=L(t)-At^{-m}, & u_n&=(mA/n)^{1/(m+1)},\\
 E_n&=\log a_n-Cn^{m/(m+1)}, & C&=(m+1)(A/m^m)^{1/(m+1)}.
\end{aligned}
$$

**Theorem 1 (unconditional).** As $n\to\infty$,

$$
 E_n=R(u_n)-\tfrac12\log\!\left(2\pi m(m+1)A u_n^{-m-2}\right)+o(1).
$$

Let $\rho$ be any nontrivial zeta zero of order $k$. Write $w=s-1+\rho$, $b=\Re w$ and

$$
 D=\frac{k!\,\Gamma(w)\zeta(\rho-s)\zeta(s+\rho)}{\zeta^{(k)}(\rho)}.
$$

For each $\eta\in\{-1,1\}$,

$$
 \limsup_{n\to\infty}\frac{\eta E_n}{n^{b/(m+1)}(\log n)^{k-1}}
 \ge \frac{|D|(mA)^{-b/(m+1)}}{(k-1)!\,(m+1)^{k-1}}>0.
$$

With $\Theta=\sup_\rho\Re\rho$ and $q=(s-1+\Theta)/(m+1)$, one has $E_n=O_\epsilon(n^{q+\epsilon})$ for every $\epsilon>0$. Neither sign admits an eventual upper bound $\eta E_n\le K n^d$ with $K>0$ and $d<q$.

**Scope.** Exponentiating the first formula gives a ratio asymptotic evaluated at an explicit argument, but retains the entire remainder $R$. Under the Riemann hypothesis one may set $\Theta=1/2$. We assume neither this hypothesis nor simplicity. The result does not assert that multiple zeros exist, that the lower constants are sharp, or that the endpoint upper bound holds.

**Related work and context.** Bureaux and Enriquez [3] (Section 4.2) retain a critical-strip contribution for paths of prescribed total length. Grouping their primitive vectors by coordinate sum $r$ gives $\varphi(r)$ choices: for $r>1$ the first coordinate is coprime to $r$, and for $r=1$ only the vertical step remains. This is the $s=1$ product below. Their one-dimensional local estimate is sketched there. Richmond [4] (Theorem 3.2) relates a logarithmic error bound to $\Theta$ for von Mangoldt weights. Here we give a direct local proof for $s\ge2$ and transfer a separate signed bound from each pole to integer coefficients. Our question is about partition coefficients rather than a zero-free region for the zeta function.

## 2. The product and the boundary line

At a prime power, summing geometric series gives

$$
 B(p^a)=\frac{1+p^{s(2a+1)}}{1+p^s},\qquad
 \sum_{a\ge0}B(p^a)y^a=\frac{1-p^sy}{(1-y)(1-p^my)}.
$$

In particular $c_s r^m\le B(r)\le r^m$ with $c_s=\prod_p(1+p^{-s})^{-1}>0$, by multiplicativity. Thus $L$ and all its derivatives converge termwise for $t>0$. With $J_s(r)=r^s\prod_{p\mid r}(1-p^{-s})$, taking first differences at prime powers gives $B(r)=\sum_{d\mid r}d^s J_s(d)$. Expanding logarithms now gives

$$
 F(x)=\prod_{r\ge1}(1-x^r)^{-r^{s-1}J_s(r)}\qquad (|x|<1).
$$

For $\Re z>m$ absolute convergence gives the Mellin transform

$$
 M(z)=\int_0^\infty L(t)t^{z-1}\,dt
 =\Gamma(z)\sum_{r\ge1} B(r)r^{-1-z}
 =\Gamma(z)\frac{\zeta(z-m+1)\zeta(z+1)}{\zeta(z-s+1)}.
$$

The pole at $m$ has residue $A$. We use the classical zero distribution [5], in particular nonvanishing on the line of real part one and existence of critical-line zeros. Here are the growth details needed to reach the line $\Re z=s$.

On fixed vertical strips at large height $V=|v|$, $\zeta$ and $\zeta'$ are polynomially bounded. Indeed Euler summation with $2j$ derivatives leaves a bounded periodic Bernoulli factor integrated against $x^{-z-2j}$ on $[1,\infty)$ times a polynomial in $z$; take $2j$ large enough on a slightly wider strip and apply Cauchy's estimate. Take a common bound $O(V^P)$ on $1\le\sigma\le2$, $P>0$. For $\sigma>1$, expanding Euler logarithms and using $3+4\cos x+\cos(2x)\ge0$ gives

$$
 \zeta(\sigma)^3 |\zeta(\sigma+iv)|^4 |\zeta(\sigma+2iv)|\ge1.
$$

Set $h=V^{-K}$ with $K>5P$. On $1+h\le\sigma\le2$ this yields $|\zeta(\sigma+iv)|\gg h^{3/4}V^{-P/4}$. Moving left from $1+h$ to $1$ costs at most $O(hV^P)$, smaller than that bound. Farther right use absolute convergence of the reciprocal series. At height zero the reciprocal vanishes at one.

Mellin inversion (equivalently, inversion for each exponential) and Stirling's estimate now allow a rectangular shift to $\Re z=s$, crossing only $m$. Any fixed number $j\ge0$ of differentiations costs a factor $t^{-j}$ and a polynomial in $z$. Thus $t^{s+j}R^{(j)}(t)$ is the Fourier transform of an integrable function at frequency $\log t$, so

$$
 R^{(j)}(t)=o(t^{-s-j})\qquad(t\downarrow0).
$$

For $\Theta<1$ we can also shift to $s-1+\Theta+\delta$ for $0<\delta<1-\Theta$. Indeed the disk centered at $2+iv$ of radius $2-\Theta-\delta/2$ is free of zeros and poles for large $V$. Choose $\log\zeta$ there using its bounded Euler value at the center. Its real part is bounded above by $O(\log V)$, so Borel–Carathéodory bounds its modulus by $O_\delta(\log V)$ on the disk of radius $2-\Theta-\delta$. This gives the requisite polynomial reciprocal bound, hence $R(t)=O_\delta(t^{-(s-1+\Theta+\delta)})$.

## 3. Local probability and the cost of changing saddles

There is a unique $t_n>0$ satisfying $-L'(t_n)=n$ for $n>0$: the left side decreases strictly from infinity to zero. Section 2 gives $t_n\sim u_n$ and $V_t=L''(t)\sim m(m+1)At^{-m-2}$ at zero.

Take independent Poisson variables $X_r$ with means $\lambda_r=B(r)e^{-tr}/r$. Then $S=\sum rX_r$ is finite almost surely by finite expectation. Its generating function is $F(e^{-t}x)/F(e^{-t})$, its mean is $-L'(t)$ and its variance is $V_t$. At $t=t_n$, the centered characteristic function has exponent

$$
 \sum_r\lambda_r(e^{ir\theta}-1-ir\theta)
 =-v^2/2+O(|v|^3 t^{m/2}),\qquad \theta=v/\sqrt{V_t},
$$

by Taylor's inequality and $\sum r^3\lambda_r=O(t^{-m-3})$.

To control the rest of the inversion integral put $N=\lfloor1/t\rfloor$. On $N\le r\le2N$ we have $\lambda_r\gg N^{m-1}$. Uniformly for $|\theta|\le\pi$ and large $N$,

$$
 \sum_{r=N}^{2N}(1-\cos(r\theta))\gg N\min\{1,N^2\theta^2\}.
$$

For $N|\theta|\le1/4$ use $1-\cos y\gg y^2$ for $|y|\le1$. For $1/4\le x=N|\theta|\le 8$ the sum divided by $N$ converges uniformly to $\int_1^2(1-\cos(xy))\,dy$ by bounded derivatives in $y$; its minimum is positive. Beyond this range the geometric sum has modulus at most $\pi/|\theta|\le\pi N/8$.

The characteristic function is therefore bounded in modulus by $e^{-c v^2}$ on $|\theta|\le1/N$ and by $e^{-cN^m}$ outside, with some $c>0$. The rescaled inner interval grows to the real line and the outer contribution is $O(\sqrt{V_t}e^{-cN^m})=o(1)$ in the rescaled integral. Fourier inversion and dominated convergence give

$$
 \sqrt{V_t}\Pr(S=n)\to(2\pi)^{-1/2},\qquad
 a_n\sim\frac{\exp(L(t_n)+nt_n)}{\sqrt{2\pi V_{t_n}}}.
$$

Write $u=u_n$. The derivative of $L(t)+nt$ at $u$ is $R'(u)=o(u^{-s-1})$. Its second derivative is comparable to $u^{-m-2}$ throughout the segment to $t_n$, so $|t_n-u|=o(u^{s+1})$. Taylor expansion at the stationary point bounds the change in value by $O(u^{-m-2}|t_n-u|^2)=o(1)$ since $m=2s$. The variance changes by a factor tending to one. Substituting $Au^{-m}+nu=Cn^{m/(m+1)}$ proves the explicit formula. Section 2 then gives the stated upper estimate, using the line $s$ itself if $\Theta=1$.

## 4. A real ray and a nonreal pole

The transform of $R$ on $(0,1)$ continues from $\Re z>m$ as

$$
 H(z)=M(z)-\frac{A}{z-m}-\int_1^\infty L(t)t^{z-1}\,dt.
$$

The tail is entire by exponential decay. At every **real** $x>s-1$ the continuation is regular: the denominator argument is positive, the alternating eta series shows $\zeta$ has no zeros on $(0,1)$, and the reciprocal is regular at one. The pole at $m$ has been removed. One cannot extend this assertion to the whole positive axis: for $s=5$ at $z=2$ the numerator is $\zeta(3)/240$ and the denominator has the simple trivial zero $\zeta(-2)=0$.

At $w$ the numerator arguments are $\rho-s$ and $s+\rho$. The former is nonreal with negative real part, hence not a zero by the functional equation; the latter is in the Euler product region. Since gamma has no zeros, $H$ has a pole of order $k$ with leading coefficient $D$ by Taylor expansion of the denominator.

Suppose for one sign the limsup of $\eta R(t)t^b/(\log(1/t))^{k-1}$ at zero is less than $|D|/(k-1)!$. Choose $c>0$ strictly above that limsup and below this bound. For some $0<T<1$,

$$
 g(t)=c t^{-b}(\log(1/t))^{k-1}-\eta R(t)\ge0\qquad(0<t<T).
$$

Its Mellin integral $G$ over this interval continues as

$$
 G(z)=\frac{c(k-1)!}{(z-b)^k}-\eta H(z)+U(z),
$$

where $U$ is entire from cutting off $[T,1]$. The factorial follows by substituting $y=\log(1/t)$ in the full model integral on $(0,1)$.

For clarity, if the real abscissa of convergence $a$ were greater than $b$, it would be finite and the continuation regular on the real ray through $a$ to the right. Take a disk of regularity of radius $r$ about $a$ and center the Taylor series at $x=a+r/4$. For $d=r/2$ the series at $x-d$ converges. Its terms are

$$
 \frac{d^j}{j!}\int_0^T g(t)t^{x-1}(\log(1/t))^j\,dt,
$$

since convergence slightly left of $x$ permits differentiation. By monotone convergence the sum is the integral at $x-d<a$, a contradiction. Thus the integral is holomorphic throughout $\Re z>b$ and agrees there with the continuation, by uniqueness.

Now $|G(w+h)|\le G(b+h)$ for real $h>0$. Multiply by $h^k$ and let $h\downarrow0$. The model term is regular at $w$, and $H$ is regular at $b$, so $|D|\le c(k-1)!$, impossible. This proves the continuous bound for each sign without assuming that $w$ is a rightmost pole.

## 5. Integer sampling and the two entries

For $u_{n+1}\le t\le u_n$, the mesh is $O(u_n^{m+2})$ by differentiation in $n$. Hence Section 2 gives $R(t)-R(u_n)=o(u_n^{s+1})$ uniformly. The normalizer $t^{-b}(\log(1/t))^{k-1}$ differs from its value at $u_n$ by a factor tending uniformly to one. In particular every positive level strictly below the continuous bound is approached or exceeded along the grid, by sampling a sequence above a slightly higher level. The $O(\log n)$ difference between $E_n$ and $R(u_n)$ is negligible, and

$$
 \frac{u_n^{-b}(\log(1/u_n))^{k-1}}{n^{b/(m+1)}(\log n)^{k-1}}
 \longrightarrow (mA)^{-b/(m+1)}(m+1)^{1-k}.
$$

This proves the signed constants, including the ordinary residue case $k=1$. For $d<q$ choose a zero with $b/(m+1)>d$ by the definition of supremum. The two lower bounds rule out both one-sided estimates, completing the proof.

Since $q<m/(m+1)$, both entries have $\log a_n\sim Cn^{m/(m+1)}$. Substitution, using $\zeta(4)=\pi^4/90$, gives respectively

$$
 C_2=\frac{5(3\zeta(5)/\zeta(3))^{1/5}}{2^{7/5}},\qquad
 C_3=\frac{7\cdot5^{2/7}\zeta(7)^{1/7}}{2^{2/7}3^{3/7}\pi^{4/7}}.
$$

These agree with the rates given by Vaclav Kotesovec in [1] and [2]. For any $K>0$ and real $d$, the log ratio to $K n^d\exp(Cn^{m/(m+1)})$ equals $E_n-d\log n-\log K$. A critical-line zero forces this expression to tend along subsequences to both infinities. In particular the exponent $d=-31/50$ and the fixed positive multiplier in [1] cannot give an equivalent. The assertion in [2] is logarithmic and follows as stated.

## Data availability

The supplement contains `verify.py` and `README.txt`. The script compares the two divisor formulas through 2000 and the product and coefficient recurrence through 220 for each entry. These finite checks do not establish oscillation.

## References

[1] S. Manyama, [OEIS A381679](https://oeis.org/A381679), Formula, V. Kotesovec (March 4, 2025).

[2] S. Manyama, [OEIS A381680](https://oeis.org/A381680), Formula, V. Kotesovec (March 4, 2025).

[3] J. Bureaux and N. Enriquez, [On the number of lattice convex chains](https://arxiv.org/pdf/1603.09587v2), Discrete Analysis 2016:19, Section 4.2, pp. 11–12.

[4] B. Richmond, [A general asymptotic result for partitions](https://doi.org/10.4153/CJM-1975-113-5), Canadian Journal of Mathematics 27 (1975), 1083–1091, Section 3.

[5] NIST Digital Library of Mathematical Functions, [Section 25.10(i), Distribution](https://dlmf.nist.gov/25.10).