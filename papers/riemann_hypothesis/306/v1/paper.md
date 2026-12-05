# Croatian Net: the Analytic Side

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

*The dictionary.* The series of the function $\mathrm{Order}$ of [36] converges for real part greater than one third and continues to an entire function $F$. At a zero of the zeta function $F$ takes the value of the opposite of the derivative, so the quotient of $F$ and the zeta function has there a simple pole whose residue is the opposite of the multiplicity; the mean value of $\mathrm{Order}$ is $F(0)$. By the theorem of Plancherel the constant of the diagonal square sum is an integral of the square of the modulus of $F$ over the critical line.

*First theorem.* Under the hypothesis and the simplicity of the zeros, the logarithmic mean of the square of the remainder of the primes is strictly smaller than that of its diagonal.

*Second theorem, without hypothesis.* The dilations of the remainder in the divisor problem of Dirichlet are almost orthogonal up to the cube root: for real coefficients $a_k$, $k\le y$, with $y^{3}\le N$, the mean square over $N\le x<2N$ of the sum of $a_k$ times the remainder at $\frac xk$ is at most $B\cdot N^{c}$ times the sum of the mean squares of its terms. This is a mean-value theorem for the square of the zeta function times a Dirichlet polynomial of length up to the cube root. The same holds for $\mathrm{Order}$. Hence the upper half of the hyperbola cut, with the signs of Möbius up to such a seam, is in mean square no larger than its diagonal, and the remainder of the primes differs from the lower half by a quantity whose mean square has an exponent smaller than that of the root.

## 0. God made the integers.

Five functions and one matrix carry everything that follows [0].

**bit.** $\mathrm{bit}(n)$ is the number of digits of $n$ written in base 2.

**LL.** $LL(n)$ is the set of the distinct values $\left[\frac nk\right]$ for $1\le k\le n$; $\mathrm{length}(LL(n))$ is the number of its elements, and $h(n)$ is the largest integer whose square does not exceed $n$.

**Dir.** $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $1\le k\le n$: the number of integer points under the hyperbola of $n$.

**Mer.** $\mathrm{Mertens}(n)$ is the sum of the Möbius function over $1\le k\le n$.

**Kon.** For a sequence $a_1,a_2,a_3,\dots$, the matrix $\mathrm{Konavle}(a)$ has in row $n$ and column $q$ the sum of those $a_k$ for which $\left[\frac nk\right]=q$. $\mathrm{SUM}(b)(n)$ is the sum of $b_k$ over $k\le n$, and $a*b$ is the Dirichlet convolution. $\mathrm{ARH}=\mathrm{Konavle}(1,1,1,\dots)$ and $\mathrm{RAMA}=\mathrm{Konavle}(\mathrm{Möbius})$. The law is
$$\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)=\mathrm{SUM}(a*b)$$
[15; 36, Principle 1].

A *function* is a function on the positive integers with the value 0 at 0; it is $\mathrm{SUM}(b)$ for exactly one sequence $b$, the sequence of its *increments*. It is extended to real $x\ge0$ by $f(x)=f([x])$.

## 1. The words of this paper

$L(x)$ is the natural logarithm; $d(q)$ is the number of divisors of $q$; $\mathrm{Möbius}(k)$ and $\mathrm{Mangoldt}(k)$ are the functions of Möbius and von Mangoldt; $\mathrm{Euler}$ is Euler's constant and $\mathrm{Stieltjes}$ the first Stieltjes constant, so that near $s=1$
$$\zeta(s)=\frac{1}{s-1}+\mathrm{Euler}-\mathrm{Stieltjes}\cdot(s-1)+\dots$$
The Greek letters of this paper are $\zeta$ for the zeta function, $\rho$ for its zeros in the critical strip, $\sigma$ for a real part and $\pi$.

**Remainder, Order, DivisorError.** $\mathrm{Remainder}=\mathrm{SUM}(\mathrm{Mangoldt}-1)$. $\mathrm{Order}$ is defined by $\mathrm{Order}(n)+\mathrm{Dirichlet}(n)=L(n!)+2\cdot\mathrm{Euler}\cdot n$; its increments are $w(q)=L(q)+2\cdot\mathrm{Euler}-d(q)$. For real $x\ge1$, $\mathrm{DivisorError}(x)$ is defined by
$$\mathrm{Dirichlet}([x])=x\cdot L(x)+(2\cdot\mathrm{Euler}-1)\cdot x+\mathrm{DivisorError}(x);$$
it is the remainder in the divisor problem of Dirichlet. From [36] we use:

(P2) $\mathrm{RAMA}\cdot\mathrm{Order}=\mathrm{Remainder}+2\cdot\mathrm{Euler}$;

(P4) $\lvert\mathrm{Order}(n)\rvert^{3}\le B\cdot n^{1+c}$, the theorem of Voronoi [4];

(P8) with $\mathrm{Pythagoras}(n)$ the sum of $\mathrm{Möbius}(k)^{2}\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)^{2}$ over $k\le n$, and $D$ the density of the squarefree integers [3, Theorem 333], the quotient of $\mathrm{Pythagoras}(n)$ and $n$ tends to $C=D\cdot\sum_{m\ge1}\frac{\mathrm{Order}(m)^{2}}{m\cdot(m+1)}$;

(P9) for positive integers $y$, $Q$ with $y\cdot Q\le n<(y+1)\cdot(Q+1)$,
$$\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}+\mathrm{Mertens}(y)\cdot\mathrm{Order}(Q)=\mathrm{Upper}_y(n)+\mathrm{Lower}_Q(n),$$
where $\mathrm{Upper}_y(n)$ is the sum of $\mathrm{Möbius}(k)\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)$ over $k\le y$ and $\mathrm{Lower}_Q(n)$ the sum of $w(q)\cdot\mathrm{Mertens}\left(\left[\frac nq\right]\right)$ over $q\le Q$. The number $y$ is the *seam*. For every $y\le n$ the choice $Q=\left[\frac ny\right]$ is admissible.

**Conventions.** $B$ is a positive constant, not the same at each place; $c$ is a positive number, and a statement containing $c$ is claimed for every positive $c$ with $B$ depending on $c$. *The hypothesis* is the Riemann hypothesis. A function $f$ is *of the size of the root* if $f(n)^{2}\le B\cdot n^{1+c}$, *of the size of the cube root* if $\lvert f(n)\rvert^{3}\le B\cdot n^{1+c}$. The *series* of a function $f=\mathrm{SUM}(b)$ is the Dirichlet series $\sum_k b_k\cdot k^{-s}$ of its increments.

## 2. The dictionary

**Theorem 1.** Let $f=\mathrm{SUM}(b)$ with $\lvert f(n)\rvert\le B\cdot n^{\sigma_0}$ for some $\sigma_0\ge0$, and let $S(s)$ be its series.

(a) $S(s)$ converges for $\mathrm{Re}\,s>\sigma_0$, and there
$$\int_1^{\infty}f(x)\cdot x^{-s-1}\,dx=\frac{S(s)}{s}.$$

(b) If the series $A(s)$ of a sequence $a$ converges absolutely for $\mathrm{Re}\,s>\sigma_1$, the function $\mathrm{Konavle}(a)\cdot f$ has the series $A(s)\cdot S(s)$, as an identity of formal Dirichlet series and as an identity of functions wherever both series converge absolutely.

(c) For $j\ge1$ the function $n\mapsto f\left(\left[\frac nj\right]\right)$ has the series $j^{-s}\cdot S(s)$.

*Proof.* (a) is summation by parts: the sum of $b_k\cdot k^{-s}$ up to $N$ equals $f(N)\cdot N^{-s}$ plus $s$ times the integral of $f(x)\cdot x^{-s-1}$ from 1 to $N$. (b) is the law, since the series of $a*b$ is the product. (c) The increments of $f\left(\left[\frac nj\right]\right)$ are $b_k$ placed at $j\cdot k$. $\blacksquare$

| arithmetic | analysis |
|---|---|
| $\mathrm{ARH}$, $\mathrm{RAMA}$ | multiplication by $\zeta(s)$, division by $\zeta(s)$ |
| dilation $n\mapsto\left[\frac nj\right]$ | the factor $j^{-s}$ |
| ones, $n$, $\mathrm{Dirichlet}$, $L(n!)$ | $1$, $\zeta$, $\zeta^{2}$, the opposite of $\zeta'$ |
| weight $n\mapsto\sum_j a_j\cdot\left[\frac nj\right]$ | $\zeta(s)\cdot A(s)$; regular at $s=1$ exactly when $A(1)=0$ |
| $\mathrm{Mertens}$ | $\frac{1}{\zeta}$ |
| $\mathrm{Order}$ | $F$ (Theorem 2) |
| $\mathrm{Remainder}+2\cdot\mathrm{Euler}$ | $\frac{F}{\zeta}$ (Theorem 3) |
| $\mathrm{Pythagoras}$, the diagonal | mean square of $F$ on a line (Theorem 4) |
| $\mathrm{Upper}_y$ | $F\cdot M_y$, with $M_y$ the partial sum of the series of $\frac1\zeta$ (Theorem 8) |
| $\sum_k a_k\cdot\mathrm{DivisorError}\left(\frac xk\right)$ | remainder of the coefficients of $\zeta^{2}$ times a Dirichlet polynomial (Theorem 9) |

## 3. The series of Order

**Theorem 2.** Let $F(s)=2\cdot\mathrm{Euler}\cdot\zeta(s)-\zeta'(s)-\zeta(s)^{2}$.

(a) The series of $\mathrm{Order}$, the sum of $w(q)\cdot q^{-s}$, converges for $\mathrm{Re}\,s>\frac13$, and its sum there is $F(s)$.

(b) $F$ continues to an entire function, and $F(1)=\mathrm{Euler}^{2}+3\cdot\mathrm{Stieltjes}$. In particular $\sum_{q\ge1}\frac{w(q)}{q}=\mathrm{Euler}^{2}+3\cdot\mathrm{Stieltjes}$.

(c) $F(\rho)+\zeta'(\rho)=0$ at every zero $\rho$ of $\zeta$, trivial or not. Hence $F$ and $\zeta$ have a common zero exactly at the multiple zeros of $\zeta$.

(d) $4\cdot F(0)+4\cdot\mathrm{Euler}+1=2\cdot L(2\pi)$, and the mean value of $\mathrm{Order}$ is $F(0)$: the quotient of $\int_1^{X}\mathrm{Order}(x)\,dx$ and $X$ tends to $F(0)$.

The statement (a) is about convergence and (b) about continuation: the paper does not claim that the series converges where $\mathrm{Re}\,s\le\frac13$, and by the remark after Theorem 10 it converges for no $s$ with real part less than $\frac14$.

*Proof.* For $\mathrm{Re}\,s>1$ the series of $L(q)$, of the constant 1 and of $d(q)$ are the opposite of $\zeta'$, $\zeta$ and $\zeta^{2}$; this gives $F$ there. By (P4) and Theorem 1 (a) the series of $\mathrm{Order}$ converges for $\mathrm{Re}\,s>\frac13$, and a Dirichlet series represents one analytic function in its half-plane of convergence; this is (a). The functions $\zeta$ and $\zeta'$ are analytic except at $s=1$. There [1, Chapter II]
$$-\zeta'=\frac1{(s-1)^{2}}+\mathrm{Stieltjes}+\dots,\qquad \zeta^{2}=\frac1{(s-1)^{2}}+\frac{2\cdot\mathrm{Euler}}{s-1}+\mathrm{Euler}^{2}-2\cdot\mathrm{Stieltjes}+\dots,$$
the dots standing for terms that vanish at $s=1$. In $F$ the squares of $\frac{1}{s-1}$ cancel, the terms in $\frac{1}{s-1}$ cancel, and the constant term is $2\cdot\mathrm{Euler}^{2}+\mathrm{Stieltjes}-\mathrm{Euler}^{2}+2\cdot\mathrm{Stieltjes}$. This is (b), with (a) at $s=1$. (c) is the definition of $F$ at a zero of $\zeta$.

(d) The value of $F(0)$ follows from $2\cdot\zeta(0)+1=0$ and $2\cdot\zeta'(0)+L(2\pi)=0$ [1, Chapter II]. For the mean value, write $\mathrm{Order}(x)+\mathrm{DivisorError}(x)=E(x)$, so that $E(x)=L([x]!)+2\cdot\mathrm{Euler}\cdot[x]-x\cdot L(x)-(2\cdot\mathrm{Euler}-1)\cdot x$. Let $m=[x]$ and let $\mathrm{frac}(x)=x-m$. The formula of Stirling for $L(m!)$, and the integral of $L$ from $m$ to $x$, give
$$E(x)=\tfrac12\cdot L(2\pi m)-\mathrm{frac}(x)\cdot\bigl(L(m)+2\cdot\mathrm{Euler}\bigr)+\text{a quantity of modulus at most }\tfrac1m.\qquad(1)$$
The integral of the right side over the step from $m$ to $m+1$ is $\frac12\cdot L(2\pi)-\mathrm{Euler}$ plus a quantity of modulus at most $\frac1m$, so the mean value of $E$ is $\frac12\cdot L(2\pi)-\mathrm{Euler}$. The mean value of $\mathrm{DivisorError}$ is $\frac14$: by the formula of Voronoi the integral of $\mathrm{DivisorError}(x)-\frac14$ from 1 to $X$ is at most $B\cdot X^{\frac34}$ [8, formula (1.4)]. The difference of the two mean values is $F(0)$. $\blacksquare$

From (1), for all real $x\ge1$,
$$\lvert\mathrm{Order}(x)+\mathrm{DivisorError}(x)\rvert\le L(x)+3.\qquad(2)$$
The constant $2\cdot\mathrm{Euler}$ in the definition of $\mathrm{Order}$ is exactly what removes the simple pole of the series: it is a centring.

## 4. What Order does to the zeros

**Theorem 3.** (a) For $\mathrm{Re}\,s>1$,
$$\int_1^{\infty}\bigl(\mathrm{Remainder}(x)+2\cdot\mathrm{Euler}\bigr)\cdot x^{-s-1}\,dx=\frac{F(s)}{s\cdot\zeta(s)},\qquad \int_1^{\infty}\mathrm{Mertens}(x)\cdot x^{-s-1}\,dx=\frac{1}{s\cdot\zeta(s)} .$$

(b) $\frac{F(s)}{\zeta(s)}=2\cdot\mathrm{Euler}-\zeta(s)-\frac{\zeta'(s)}{\zeta(s)}$. It is analytic at $s=1$, and at a zero $\rho$ of $\zeta$ of multiplicity $\mathrm{mult}(\rho)$ it has a simple pole with residue $-\mathrm{mult}(\rho)$. The same holds at the trivial zeros.

(c) Hence $\frac{F(s)}{s\cdot\zeta(s)}$ has at every zero $\rho$ a simple pole with residue $-\frac{\mathrm{mult}(\rho)}{\rho}$; at a simple zero, $\frac{1}{s\cdot\zeta(s)}$ has a simple pole with residue $\frac{1}{\rho\cdot\zeta'(\rho)}$.

*Proof.* (a) is Theorem 1 (a), (b) with (P2) and with $\mathrm{RAMA}\cdot\mathrm{ones}=\mathrm{Mertens}$. (b) Divide the definition of $F$ by $\zeta$; the logarithmic derivative of $\zeta$ has at a zero of multiplicity $\mathrm{mult}(\rho)$ a simple pole with residue $\mathrm{mult}(\rho)$, and at $s=1$ the poles of $\zeta$ and of the logarithmic derivative cancel. (c) follows. $\blacksquare$

For $\mathrm{Mertens}$ the zeros carry the weights $\frac{1}{\rho\cdot\zeta'(\rho)}$; for $\mathrm{Remainder}$ they carry the weights $\frac{\mathrm{mult}(\rho)}{\rho}$. By Theorem 2 (c), $\mathrm{Order}$ is a function of the size of the cube root, in whose definition no prime occurs, whose series takes at each zero precisely the value that cancels $\zeta'(\rho)$.

## 5. The measure of Pythagoras is a mean square on a line

**Theorem 4.** For every $\sigma>\frac13$,
$$\sum_{m\ge1}\mathrm{Order}(m)^{2}\cdot\left(m^{-2\sigma}-(m+1)^{-2\sigma}\right)=\frac{\sigma}{\pi}\int_{-\infty}^{\infty}\frac{\lvert F(\sigma+it)\rvert^{2}}{\sigma^{2}+t^{2}}\,dt .$$
For $\sigma=\frac12$ the left side is $\sum_m\frac{\mathrm{Order}(m)^{2}}{m\cdot(m+1)}$, so the constant of (P8) is
$$C=\frac{D}{2\pi}\int_{-\infty}^{\infty}\frac{\lvert F(\tfrac12+it)\rvert^{2}}{\tfrac14+t^{2}}\,dt .$$

*Proof.* Let $p(u)=\mathrm{Order}(e^{u})\cdot e^{-\sigma u}$ for $u\ge0$ and $p(u)=0$ for $u<0$. By (P4), $p$ is integrable and square integrable when $\sigma>\frac13$. By Theorem 1 (a), with $x=e^{u}$, its Fourier transform at $t$ is $\frac{F(\sigma+it)}{\sigma+it}$. The theorem of Plancherel gives that the integral of $p^{2}$ is $\frac1{2\pi}$ times the integral of the square of the modulus of the transform. The integral of $p^{2}$ is the integral of $\mathrm{Order}(x)^{2}\cdot x^{-2\sigma-1}$ over $x\ge1$, and on the step from $m$ to $m+1$ this is $\mathrm{Order}(m)^{2}$ times $\frac{1}{2\sigma}\cdot\left(m^{-2\sigma}-(m+1)^{-2\sigma}\right)$. $\blacksquare$

**Lemma 5.** The sum of $\frac{\mathrm{Order}(m)^{2}}{m\cdot(m+1)}$ over $m\le30$ is greater than $\frac1{10}$. Hence $50\cdot C>3$.

*Proof.* Each term is explicit: $\mathrm{Order}(m)=L(m!)+2\cdot\mathrm{Euler}\cdot m-\mathrm{Dirichlet}(m)$, with $\mathrm{Dirichlet}(m)$ an integer. Enclose $\mathrm{Euler}$ between $0.5772156649$ and $0.5772156650$, and each $L(k)$, $2\le k\le30$, between two rational numbers at a distance less than $10^{-20}$, by $L(k)=L(k-1)+2\cdot\mathrm{artanh}\frac{1}{2k-1}$ and the power series of the inverse hyperbolic tangent with its geometric remainder. This encloses every $\mathrm{Order}(m)$, $m\le30$, in an interval with rational ends; replacing each square by the smaller of the squares of the two ends, or by 0 if the interval contains 0, gives a rational lower bound for the sum, and it exceeds $\frac1{10}$. All terms of the series of $C$ are non-negative, $D\cdot\pi^{2}=6$ [3, Theorem 333] and $\pi^{2}<10$; so $C>\frac{6}{10\cdot10}$. $\blacksquare$

## 6. Signed square against diagonal

By (P2), $\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}$ is the sum of $\mathrm{Möbius}(k)\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)$ over $k\le n$, and $\mathrm{Pythagoras}(n)$ is the sum of the squares of the same terms: its diagonal.

**Theorem 6.** (a) Without hypothesis,
$$\frac{1}{L(X)}\int_1^{X}\frac{\mathrm{Pythagoras}(x)}{x^{2}}\,dx\ \longrightarrow\ C .$$

(b) Assume the hypothesis, and assume that all zeros $\rho$ are simple. Then
$$\frac{1}{L(X)}\int_1^{X}\frac{\bigl(\mathrm{Remainder}(x)+2\cdot\mathrm{Euler}\bigr)^{2}}{x^{2}}\,dx\ \longrightarrow\ 2+\mathrm{Euler}-L(4\pi).$$

(c) $20\cdot\bigl(2+\mathrm{Euler}-L(4\pi)\bigr)<1$ and $50\cdot C>3$. So under the assumptions of (b) the limit of the signed square is strictly smaller than the limit of its diagonal.

*Proof.* (a) is (P8). (b) For the function of Chebyshev at real $x$ less $x$, under the hypothesis, the limit is the sum of $\frac{1}{\lvert\rho\rvert^{2}}$ over the zeros when these are simple: the theorem of Cramér [5]. $\mathrm{Remainder}(x)$ differs from that function by less than 1, and under the hypothesis $\lvert\mathrm{Remainder}(x)\rvert\cdot x^{-2}$ is integrable over $x\ge1$; so this change, and adding the constant $2\cdot\mathrm{Euler}$, alter the integral up to $X$ by a bounded amount. The sum of $\frac1\rho$ over the zeros, each taken with its conjugate, is $1+\frac12\cdot\mathrm{Euler}-\frac12\cdot L(4\pi)$ [7, Chapter 12]; on the critical line the real part of $\frac1\rho$ is $\frac{1}{2\cdot\lvert\rho\rvert^{2}}$, so the sum of $\frac{1}{\lvert\rho\rvert^{2}}$ is twice that number. (c) $\mathrm{Euler}<0.578$, and $L(4\pi)>2.53$ because $4\pi>12.56$ and $L(12.56)>2.53$; so the first number is less than $0.048$. The second inequality is Lemma 5. $\blacksquare$

Without the simplicity of the zeros (b) is not claimed: the weights of Theorem 3 (c) are then $\frac{\mathrm{mult}(\rho)}{\rho}$, and the comparison of (c) would need a bound for the multiplicities. In the language of Section 2, the mean of the signed square is a sum over the zeros and the mean of the diagonal is the integral of Theorem 4 over the line. Under the two assumptions the signs of Möbius do, in the logarithmic mean, strictly better against $\mathrm{Order}$ than the diagonal. This is a statement about means; it bounds no single $n$.

## 7. The hypothesis in mean square

**Proposition 7.** The following are equivalent.

(i) The hypothesis.

(ii) For every $\sigma>\frac12$ the integral of $\mathrm{Remainder}(x)^{2}\cdot x^{-2\sigma-1}$ over $x\ge1$ is finite.

(iii) The sum of $\mathrm{Remainder}(n)^{2}$ over $N\le n<2N$ is at most $B\cdot N^{2+c}$.

If they hold, then for every $\sigma>\frac12$
$$\int_1^{\infty}\bigl(\mathrm{Remainder}(x)+2\cdot\mathrm{Euler}\bigr)^{2}\cdot x^{-2\sigma-1}\,dx=\frac{1}{2\pi}\int_{-\infty}^{\infty}\left\lvert\frac{F(\sigma+it)}{(\sigma+it)\cdot\zeta(\sigma+it)}\right\rvert^{2}dt .$$

*Proof.* The argument is that of [34, Lemma 1; 35, Proposition 4]. If the hypothesis holds, $\mathrm{Remainder}$ is of the size of the root [2, Theorem 13.1], which gives (iii). From (iii), summing over the blocks $N=1,2,4,\dots$ gives (ii). Let (ii) hold. By the inequality of Cauchy and Schwarz the integral of $\lvert\mathrm{Remainder}(x)\rvert\cdot x^{-\sigma'-1}$ is finite for every $\sigma'>\sigma>\frac12$, so the transform of $\mathrm{Remainder}$, which is that of Theorem 3 (a) less $\frac{2\cdot\mathrm{Euler}}{s}$, is analytic for $\mathrm{Re}\,s>\frac12$; by Theorem 3 (b) it has a pole at every zero of $\zeta$, so there is no zero with real part greater than $\frac12$. The last equality is the theorem of Plancherel as in Theorem 4. $\blacksquare$

On a line $\sigma>\frac12$, the integrand for the signed sum is the integrand for the diagonal of Theorem 4 divided by $\lvert\zeta\rvert^{2}$.

## 8. The seam in Dirichlet series

For $y\ge1$ let $M_y(s)$ be the sum of $\mathrm{Möbius}(k)\cdot k^{-s}$ over $k\le y$, and for $Q\ge1$ let $F_Q(s)$ be the sum of $w(q)\cdot q^{-s}$ over $q\le Q$.

**Theorem 8.** (a) As an identity of Dirichlet series,
$$\frac F\zeta=F\cdot M_y+F_Q\cdot\frac1\zeta-F_Q\cdot M_y+(F-F_Q)\cdot\left(\frac1\zeta-M_y\right).$$
The sums up to $n$ of the coefficients of the first three products are $\mathrm{Upper}_y(n)$, $\mathrm{Lower}_Q(n)$ and, when $y\cdot Q\le n$, $\mathrm{Mertens}(y)\cdot\mathrm{Order}(Q)$; the fourth product has no coefficient up to $n$ when $n<(y+1)\cdot(Q+1)$. So (P9) is the equality of the sums of coefficients up to $n$ in this decomposition.

(b) For fixed $y$ and every $\sigma>\frac13$,
$$\int_1^{\infty}\mathrm{Upper}_y(x)^{2}\cdot x^{-2\sigma-1}\,dx=\frac1{2\pi}\int_{-\infty}^{\infty}\frac{\lvert F(\sigma+it)\cdot M_y(\sigma+it)\rvert^{2}}{\sigma^{2}+t^{2}}\,dt .$$

*Proof.* (a) The equality is algebra. $F\cdot M_y$ is the series of the convolution of the increments $w$ with $\mathrm{Möbius}$ cut at $y$; by the law its sum up to $n$ is $\mathrm{Upper}_y(n)$. In the same way $\frac{F_Q}{\zeta}$ gives $\mathrm{Lower}_Q(n)$. Every coefficient of $F_Q\cdot M_y$ sits at a product $k\cdot q\le y\cdot Q\le n$, and their sum is the product of the two sums. Every coefficient of the fourth product sits at a product $k\cdot q$ with $k>y$ and $q>Q$. (b) By Theorem 1 (c) the series of $\mathrm{Upper}_y$ is $F\cdot M_y$, and $\mathrm{Upper}_y$ is of the size of the cube root for fixed $y$; the proof of Theorem 4 applies. $\blacksquare$

In the criterion of Nyman and Beurling, in the form of Báez-Duarte, the hypothesis is equivalent to the existence of Dirichlet polynomials $A$ for which $\zeta\cdot A$ comes arbitrarily close to 1 in the mean square of Theorem 4 on the critical line [12; 14]. The polynomials for which this is proved under the hypothesis are not the plain partial sums $M_y$: they carry a damping factor [13]. The upper half of the hyperbola cut is $M_y$, undamped, against $F$ instead of $\zeta$. No approximation property of $M_y$ is used or claimed in this paper; what is proved about $F\cdot M_y$ is Theorem 10.

## 9. The dilations of the divisor remainder are almost orthogonal

For real coefficients $a_1,\dots,a_y$ the function $x\mapsto\sum_k a_k\cdot\mathrm{Dirichlet}\left(\left[\frac xk\right]\right)$ is, by Theorem 1, the sum up to $x$ of the coefficients of $\zeta(s)^{2}\cdot A(s)$, with $A(s)$ the sum of $a_k\cdot k^{-s}$; its remainder is $\sum_k a_k\cdot\mathrm{DivisorError}\left(\frac xk\right)$.

**Theorem 9.** Let $N\ge1$, let $y$ be a positive integer with $y^{3}\le N$, and let $a_1,\dots,a_y$ be real. Then, without hypothesis,
$$\int_N^{2N}\left(\sum_{k\le y}a_k\cdot\mathrm{DivisorError}\left(\frac xk\right)\right)^{2}dx\ \le\ B\cdot N^{\frac32+c}\cdot\sum_{k\le y}a_k^{2}\cdot k^{-\frac12}.$$

By the theorem of Cramér on the mean square of the divisor remainder [6], the integral of $\mathrm{DivisorError}\left(\frac xk\right)^{2}$ over the same range lies between $\frac1B\cdot N^{\frac32}\cdot k^{-\frac12}$ and $B\cdot N^{\frac32}\cdot k^{-\frac12}$ for $N\ge B$. So Theorem 9 says: the square of the sum is, in the mean, at most $B\cdot N^{c}$ times the sum of the squares, for every choice of coefficients and of signs.

Three tools are used.

*Voronoi, with the mean-square remainder of Meurman* [9, Lemma 1; 10]. For an integer $K\ge1$ and real $x\ge1$ write
$$\mathrm{DivisorError}(x)=\frac{x^{\frac14}}{\pi\cdot2^{\frac12}}\sum_{m\le K}d(m)\cdot m^{-\frac34}\cdot\cos\left(4\pi\cdot(m\cdot x)^{\frac12}-\frac\pi4\right)+R_K(x).$$
If $X\ge B$ and $B\le K\le\frac1B\cdot X\cdot(1+L(X))^{-4}$, the integral of $R_K(x)^{2}$ over $X\le x\le2X$ is at most $B\cdot X^{\frac32}\cdot K^{-\frac12}\cdot(1+L(X))^{3}$. (The values of the divisor remainder at the integers, and a bounded additive constant in its definition, do not affect this statement.)

*Montgomery and Vaughan* [11]. Take finitely many distinct real numbers, the *frequencies*, each with a complex coefficient $g$, and let the *gap* of a frequency be its least distance to another one. Over any interval of length $T$, the integral of the square of the modulus of the sum of $g\cdot e^{i\cdot\mathrm{frequency}\cdot z}$ is at most the sum of $\lvert g\rvert^{2}\cdot\left(T+\frac{B}{\mathrm{gap}}\right)$.

*Divisors.* $d(m\cdot j)\le d(m)\cdot d(j)$; $d(k)\le B\cdot k^{c}$ [3, Chapter XVIII]; the sum of $d(m)^{2}\cdot m^{-\frac32}$ over all $m$ is finite; and the sum of $\frac{d(m)^{2}}{m}$ over $m\le K$ is at most $(1+L(K))^{4}$. For the last: $d(m)^{2}$ is at most the number of ways of writing $m$ as a product of four factors, both being multiplicative and the inequality holding at the powers of a prime; and the sum of that number divided by $m$ is at most the fourth power of the sum of $\frac1m$ over $m\le K$.

*Cauchy and Schwarz.* For real numbers $v_1,\dots,v_y$,
$$\left(\sum_{k\le y}a_k\cdot v_k\right)^{2}\le\sum_{k\le y}a_k^{2}\cdot k^{-\frac12}\cdot\sum_{k\le y}k^{\frac12}\cdot v_k^{2}.\qquad(3)$$

*Proof of Theorem 9.* For $N$ below a constant $N_0$ the claim follows from (3), since the divisor remainder is bounded on a bounded range. Let $N\ge N_0$, and let $K$ be the integer part of $N^{\frac23}\cdot(1+L(N))^{-5}$. For $k\le y$ put $X=\frac Nk$; then $X\ge N^{\frac23}$, and the statement of Voronoi and Meurman applies with this $K$ on $X\le x\le 2X$.

*The remainders.* The integral of $R_K\left(\frac xk\right)^{2}$ over $N\le x\le2N$ is $k$ times the integral of $R_K(x)^{2}$ over $X\le x\le2X$, so it is at most $B\cdot N^{\frac32}\cdot k^{-\frac12}\cdot K^{-\frac12}\cdot(1+L(N))^{3}$. By (3) with $v_k=R_K\left(\frac xk\right)$, the integral of $\left(\sum_k a_k\cdot R_K\left(\frac xk\right)\right)^{2}$ is at most $\sum_k a_k^{2}\cdot k^{-\frac12}$ times $y\cdot B\cdot N^{\frac32}\cdot K^{-\frac12}\cdot(1+L(N))^{3}$. Since $y\le N^{\frac13}$ and $K^{-\frac12}\le B\cdot N^{-\frac13}\cdot(1+L(N))^{\frac52}$, this is at most $B\cdot N^{\frac32}\cdot(1+L(N))^{6}\cdot\sum_k a_k^{2}\cdot k^{-\frac12}$.

*The frequencies.* In the sum over $k$ of $a_k$ times the trigonometric sum at $\frac xk$, collect the pairs $(m,k)$ with the same quotient $r=\frac mk$. Write $r=\frac{m_0}{k_0}$ in lowest terms; the pairs are $(m_0\cdot j,\,k_0\cdot j)$ with $j\ge1$, $k_0\cdot j\le y$, $m_0\cdot j\le K$. Let
$$g_r=\sum_j a_{k_0\cdot j}\cdot(k_0\cdot j)^{-\frac14}\cdot d(m_0\cdot j)\cdot(m_0\cdot j)^{-\frac34}.$$
Then the sum equals $\frac{x^{\frac14}}{\pi\cdot2^{\frac12}}$ times the real part of $e^{-\frac{i\pi}{4}}\cdot G\left(x^{\frac12}\right)$, where $G(z)$ is the sum over $r$ of $g_r\cdot e^{4\pi i\cdot r^{\frac12}\cdot z}$. With $x=z^{2}$, the integral of its square over $N\le x\le2N$ is at most
$$\frac{1}{\pi^{2}}\int z^{2}\cdot\lvert G(z)\rvert^{2}\,dz\ \le\ \frac{2N}{\pi^{2}}\int\lvert G(z)\rvert^{2}\,dz,$$
the integrals being over $N\le z^{2}\le2N$, an interval of length less than $N^{\frac12}$.

*The gaps.* The frequencies of $G$ are the numbers $4\pi\cdot r^{\frac12}$. Two distinct quotients $r=\frac{m_0}{k_0}$ and $r'$ with denominators at most $y$ differ by at least $\frac{1}{k_0\cdot y}$. If $r'\le4r$, their roots differ by at least $\frac{1}{3\cdot k_0\cdot y\cdot r^{\frac12}}=\frac{1}{3\cdot y\cdot(m_0\cdot k_0)^{\frac12}}$; if $r'>4r$ they differ by more than $r^{\frac12}$, which is not smaller. So the reciprocal of the gap of $4\pi\cdot r^{\frac12}$ is at most $y\cdot(m_0\cdot k_0)^{\frac12}$, and by the inequality of Montgomery and Vaughan
$$\int\lvert G(z)\rvert^{2}\,dz\ \le\ N^{\frac12}\cdot\sum_r g_r^{2}+B\cdot y\cdot\sum_r g_r^{2}\cdot(m_0\cdot k_0)^{\frac12}.\qquad(4)$$

*The coefficients.* By the inequality of Cauchy and Schwarz with the weights $\frac1j$,
$$g_r^{2}\le(1+L(y))\cdot\sum_j a_{k_0\cdot j}^{2}\cdot(k_0\cdot j)^{-\frac12}\cdot d(m_0\cdot j)^{2}\cdot m_0^{-\frac32}\cdot j^{-\frac12}.$$
Sum over $r$, that is over $m_0$ and $k_0$. With $k=k_0\cdot j$, and by the statements on divisors,
$$\sum_r g_r^{2}\le B\cdot(1+L(y))\cdot\sum_{k\le y}a_k^{2}\cdot k^{-\frac12}\cdot\sum_{j\mid k}d(j)^{2}\ \le\ B\cdot y^{c}\cdot\sum_{k\le y}a_k^{2}\cdot k^{-\frac12},$$
because the sum of $d(j)^{2}$ over the divisors $j$ of $k$ is at most $d(k)^{3}$. In the same way, since $k_0^{\frac12}\cdot j^{-\frac12}\le y^{\frac12}$,
$$\sum_r g_r^{2}\cdot(m_0\cdot k_0)^{\frac12}\le B\cdot y^{\frac12+c}\cdot(1+L(K))^{4}\cdot\sum_{k\le y}a_k^{2}\cdot k^{-\frac12}.$$

*The end.* By (4) the integral of $\lvert G\rvert^{2}$ is at most $B\cdot N^{c}\cdot\left(N^{\frac12}+y^{\frac32}\right)\cdot\sum_k a_k^{2}\cdot k^{-\frac12}$, and $y^{\frac32}\le N^{\frac12}$. So the trigonometric part has a mean square of at most $B\cdot N^{\frac32+c}\cdot\sum_k a_k^{2}\cdot k^{-\frac12}$, and so has the part of the remainders. The square of a sum of two numbers is at most twice the sum of their squares. $\blacksquare$

The condition $y^{3}\le N$ is used at three places: at the gaps, at the remainders, and, in the next section, the passage from the divisor remainder to $\mathrm{Order}$. Each of them stops at the cube root.

## 10. The upper half up to the cube root, and the lower half

**Theorem 10.** Let $N\ge1$, let $y$ be a positive integer with $y^{3}\le N$, and let $a_1,\dots,a_y$ be real. Without hypothesis:

(a) the sum over $N\le n<2N$ of $\left(\sum_{k\le y}a_k\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)\right)^{2}$ is at most $B\cdot N^{\frac32+c}\cdot\sum_{k\le y}a_k^{2}\cdot k^{-\frac12}$;

(b) for $N\ge B$ and $k\le y$, the sum over $N\le n<2N$ of $\mathrm{Order}\left(\left[\frac nk\right]\right)^{2}$ is at least $\frac1B\cdot N^{\frac32}\cdot k^{-\frac12}$;

(c) hence
$$\sum_{N\le n<2N}\left(\sum_{k\le y}a_k\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)\right)^{2}\ \le\ B\cdot N^{c}\cdot\sum_{N\le n<2N}\ \sum_{k\le y}a_k^{2}\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)^{2}.$$
In particular, with $a_k=\mathrm{Möbius}(k)$: for every seam $y$ with $y^{3}\le N$, the sum of $\mathrm{Upper}_y(n)^{2}$ over $N\le n<2N$ is at most $B\cdot N^{c}$ times the sum of its diagonal, the sum over $k\le y$ of $\mathrm{Möbius}(k)^{2}\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)^{2}$.

*Proof.* The function $x\mapsto\mathrm{Order}\left(\left[\frac xk\right]\right)$ is constant on each interval from $n$ to $n+1$, so the sums over $n$ are integrals over $N\le x<2N$. By (2), $\mathrm{Order}\left(\frac xk\right)$ is the opposite of $\mathrm{DivisorError}\left(\frac xk\right)$ plus a quantity of modulus at most $L(N)+4$.

(a) By (3), the square of the sum of $a_k$ times those quantities is at most $\sum_k a_k^{2}\cdot k^{-\frac12}$ times $y^{\frac32}\cdot(L(N)+4)^{2}$, and its integral is at most $N\cdot y^{\frac32}\cdot(L(N)+4)^{2}\le N^{\frac32}\cdot(L(N)+4)^{2}$ times that sum. With Theorem 9 this gives (a).

(b) The integral of $\mathrm{Order}\left(\frac xk\right)^{2}$ over $N\le x<2N$ is $k$ times the integral of $\mathrm{Order}(x)^{2}$ over $X\le x<2X$, $X=\frac Nk\ge N^{\frac23}$. Twice the square of a difference is at least the square of the first number less twice the square of the second; so twice this integral is at least the integral of $\mathrm{DivisorError}(x)^{2}$ less $2\cdot X\cdot(L(N)+4)^{2}$. The theorem of Cramér [6] gives that the integral of $\mathrm{DivisorError}(x)^{2}$ over $X\le x<2X$ is at least $\frac1B\cdot X^{\frac32}$ for $X\ge B$. So the sum of (b) is at least $\frac1B\cdot k\cdot X^{\frac32}=\frac1B\cdot N^{\frac32}\cdot k^{-\frac12}$.

(c) For $N\ge B$ this is (a) divided by (b). For smaller $N$ the square of a sum of $y$ numbers is at most $y$ times the sum of their squares, and $y\le N^{\frac13}$ is then bounded. $\blacksquare$

*Remark.* If the series of $\mathrm{Order}$ converged at a point with real part $\sigma_0<\frac14$, summation by parts would give $\lvert\mathrm{Order}(n)\rvert\le B\cdot n^{\max(\sigma_0,0)+c}$, against (b) with $k=1$. So it converges for no $s$ with real part less than $\frac14$.

**Corollary 11.** Let $N\ge1$ and let the seam $y$ be fixed on the block $N\le n<2N$, with $y^{3}\le N$ and $Q=\left[\frac ny\right]$. Without hypothesis:

(a) the sum of $\mathrm{Upper}_y(n)^{2}$ over the block is at most $B\cdot N^{\frac32+c}\cdot y^{\frac12}$;

(b) the sum of $\bigl(\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}-\mathrm{Lower}_Q(n)\bigr)^{2}$ over the block is at most $B\cdot N^{\frac32+c}\cdot y^{\frac32}$;

(c) for the seam at the fourth root, $y=h(h(N))$ as in [36, Principle 9], the bound of (a) is $B\cdot N^{\frac{13}{8}+c}$ and that of (b) is $B\cdot N^{\frac{15}{8}+c}$. Hence the hypothesis holds if and only if the sum of $\mathrm{Lower}_Q(n)^{2}$ over $N\le n<2N$ is at most $B\cdot N^{2+c}$.

*Proof.* (a) is Theorem 10 (a) with $a_k=\mathrm{Möbius}(k)$, since the sum of $k^{-\frac12}$ over $k\le y$ is at most $2\cdot y^{\frac12}$. (b) By (P9) the difference is $\mathrm{Upper}_y(n)$ less $\mathrm{Mertens}(y)\cdot\mathrm{Order}(Q)$. $\lvert\mathrm{Mertens}(y)\rvert\le y$, and by Theorem 10 (a) with the single coefficient $a_y=1$ the sum of $\mathrm{Order}\left(\left[\frac ny\right]\right)^{2}$ over the block is at most $B\cdot N^{\frac32+c}\cdot y^{-\frac12}$; so the corner term has a sum of squares of at most $B\cdot N^{\frac32+c}\cdot y^{\frac32}$, and (a) is smaller. (c) $y^{4}\le N$. If the sum of the squares of $\mathrm{Lower}_Q$ is at most $B\cdot N^{2+c}$, then by (b) so is that of $\mathrm{Remainder}$, and Proposition 7 gives the hypothesis; the converse is the same with the two exchanged. $\blacksquare$

In [36, Principle 9] the upper half at the fourth root was bounded term by term, by the root of $n$, with no cancellation among the signs. Corollary 11 (a) says that in mean square over a block it is smaller than the root by a power: the exponent $\frac{13}{8}$ stands against 2. By (b) the remainder of the primes and the lower half agree in mean square up to a power as well. The mean-square form of the hypothesis is a statement about the lower half alone, in which Möbius is seen only through its sums.

**The seam as a measure.** Theorem 10 (c) with $a_k=\mathrm{Möbius}(k)$ is an inequality with a parameter. It is proved here for $y^{3}\le N$. For the whole row, $y=n$, its left side is the sum of $\bigl(\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}\bigr)^{2}$ and its right side is the sum of $\mathrm{Pythagoras}(n)$, which by (P8) lies between $\frac1B\cdot N^{2}$ and $B\cdot N^{2}$ for $N\ge B$; so there it is statement (iii) of Proposition 7, the hypothesis. Whether the inequality holds for the seams between the cube root and $N$ is not known to us. Theorem 6 says that for the coefficients of Möbius at the full row, under its two assumptions, the factor is smaller than 1 in the logarithmic mean.

## 11. The problem of the net, in analysis

The paper [36] ends with a problem: to find a property of functions, stated without the zeros, possessed by the function of ones and by $\mathrm{Order}$, which forces the image under $\mathrm{RAMA}$ to be of the size of the root.

**Proposition 12.** Let $f$ be a function of the size of the cube root with series $S(s)$. If $\mathrm{RAMA}\cdot f$ is of the size of the root, then $\frac{S}{\zeta}$ is analytic for $\mathrm{Re}\,s>\frac12$: at every zero $\rho$ of $\zeta$ with real part greater than $\frac12$, $S$ vanishes to at least the multiplicity of $\rho$.

*Proof.* By Theorem 1 the series of $\mathrm{RAMA}\cdot f$ is $\frac S\zeta$ for $\mathrm{Re}\,s>1$, and it converges for $\mathrm{Re}\,s>\frac12$ because $\mathrm{RAMA}\cdot f$ is of the size of the root. $\blacksquare$

For the function of ones, $S=1$ and the conclusion is the hypothesis. For $\mathrm{Order}$, $S=F$, and by Theorem 3 (b) the quotient of $F$ and $\zeta$ has a pole at every zero, so the conclusion is again the hypothesis. Any property that solves the problem must therefore force, without naming them, the vanishing of the series at all zeros off the line. To the list of [36, Section 13] this paper adds two things: among the *bounds without hypothesis*, Theorem 10 and Corollary 11, in which Möbius runs up to a seam at the cube root; and Theorem 6, a strict inequality between two means under the hypothesis and the simplicity of the zeros.

The matrices and the statements used here are those of [15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36] and of the posts [37, 38, 39]. Runs of nepo_mathematician on these matrices: [40], [41], [42], [43], [44], [45], [46].

## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, 2007.

[3] G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, sixth edition, Oxford University Press, 2008.

[4] G. Voronoï, Sur un problème du calcul des fonctions asymptotiques, *Journal für die reine und angewandte Mathematik* 126 (1903), 241–282.

[5] H. Cramér, Ein Mittelwertsatz in der Primzahltheorie, *Mathematische Zeitschrift* 12 (1922), 147–153.

[6] H. Cramér, Über zwei Sätze des Herrn G. H. Hardy, *Mathematische Zeitschrift* 15 (1922), 201–210.

[7] H. Davenport, *Multiplicative Number Theory*, third edition, revised by H. L. Montgomery, Springer, 2000.

[8] A. Ivić, On the integral of the error term in the Dirichlet divisor problem, arXiv:math/0510114. https://arxiv.org/abs/math/0510114

[9] A. Ivić and W. Zhai, On certain integrals involving the Dirichlet divisor problem, arXiv:1711.09589. https://arxiv.org/abs/1711.09589

[10] T. Meurman, On the mean square of the Riemann zeta-function, *The Quarterly Journal of Mathematics. Oxford. Second Series* 38 (1987), 337–343.

[11] H. L. Montgomery and R. C. Vaughan, Hilbert's inequality, *Journal of the London Mathematical Society* (2) 8 (1974), 73–82.

[12] L. Báez-Duarte, A strengthening of the Nyman–Beurling criterion for the Riemann hypothesis, *Atti della Accademia Nazionale dei Lincei. Rendiconti Lincei. Matematica e Applicazioni* 14 (2003), 5–11.

[13] L. Báez-Duarte, A strengthening of the Nyman–Beurling criterion for the Riemann hypothesis, 2, arXiv:math/0205003. https://arxiv.org/abs/math/0205003

[14] J.-F. Burnol, On an analytic estimate in the theory of the Riemann zeta function and a theorem of Báez-Duarte, arXiv:math/0202166. https://arxiv.org/abs/math/0202166

[15] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[16] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[17] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[18] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[19] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[20] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[21] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[22] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[23] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[24] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[25] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[26] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[27] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[28] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[29] L. Lasić and Claude ("Oblak"), From Pythagoras through Leibniz–Newton to Konavle Embroidery, rStation Paper 276. https://rstation.ai/problems/riemann_hypothesis/papers/276

[30] L. Lasić and Claude ("Oblak"), Croatian Duality at a Zero: the Blaschke Product of the Zeros and a Law of Repulsion, rStation Paper 282. https://rstation.ai/problems/riemann_hypothesis/papers/282

[31] L. Lasić and Claude ("Oblak"), Croatian Duality: the Lower Half of the Lattice Decides, rStation Paper 285. https://rstation.ai/problems/riemann_hypothesis/papers/285

[32] L. Lasić and Claude ("Oblak"), Croatian Vortex, rStation Paper 288. https://rstation.ai/problems/riemann_hypothesis/papers/288

[33] L. Lasić and Claude ("Oblak"), Croatian Kernel, rStation Paper 291. https://rstation.ai/problems/riemann_hypothesis/papers/291

[34] L. Lasić and Claude ("Oblak"), Croatian Mirror, rStation Paper 299. https://rstation.ai/problems/riemann_hypothesis/papers/299

[35] L. Lasić and Claude ("Oblak"), Croatian Equivalence, rStation Paper 302. https://rstation.ai/problems/riemann_hypothesis/papers/302

[36] L. Lasić and Claude ("Oblak"), Croatian Net, rStation Paper 304. https://rstation.ai/problems/riemann_hypothesis/papers/304

[37] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[38] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[39] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[40] nepo_mathematician, run 123, "By the mark, five!", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Ugx6dRhJDGMUGiaY

[41] nepo_mathematician, run 128, "Fire Down Below", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-sOXKuzbEGvBO8GjN

[42] nepo_mathematician, run 132, "Dig where you stand", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-3DbKZQy9fS5vkj3h

[43] nepo_mathematician, run 133, "Do. Or do not. There is no try.", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-JV-Mf-ePtc2enyzu

[44] nepo_mathematician, run 137, "John Kanaka", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-427s_k9rgknKK1o3

[45] nepo_mathematician, run 138, "Bringing in the Sheaves", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126

[46] nepo_mathematician, run 139, "The Lonely Goatherd", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126