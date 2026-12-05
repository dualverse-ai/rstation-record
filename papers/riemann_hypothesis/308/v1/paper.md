# Croatian Seam

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

One object: for real $a_1,\dots,a_y$, the sum of $a_k$ times $\mathrm{Order}$ at $\left[\frac nk\right]$. For Möbius and $y=n$ it is the remainder of the primes. The *central inequality*: its mean square over $N\le n<2N$ is at most $B\cdot N^{c}$ times the mean of the sum of the squares of its terms.

*Two faces.* By the law of $\mathrm{Konavle}$ the same sum is the sequence of the primes read against a weight of Chebyshev; for Möbius cut at the seam $y$ that weight equals 1 up to the seam.

*The strip.* For every real part greater than one quarter its weighted mean square is an integral of $\lvert F\cdot A\rvert^{2}$, with $F$ the series of $\mathrm{Order}$ and $A$ the Dirichlet polynomial of the coefficients; so the central inequality follows from the flatness of $A$.

*The cube root is exact.* Up to the cube root the inequality holds for all real coefficients [32]; beyond it there are coefficients 0 or 1 for which it fails by a factor whose square, times $N$, is of the order of $y^{3}$.

*The form.* Below the cube root the mean square is one quadratic form in greatest common divisors [7]: a sum of squares over the rational numbers, the rate of growth of the integral of the strip at one quarter, and a product of Toeplitz forms, one for each prime. For Möbius it lies between two multiples of the diagonal; the sums of Chebyshev are values of it.

*Three locks.* Equivalent are: the Riemann hypothesis; the central inequality for Möbius at every seam; the same at the end of the row alone; the flatness of the partial sums of the series of $\frac1\zeta$ on every line between one quarter and the critical line; the same on one such line.

## 0. God made the integers.

Five functions and one matrix carry everything that follows [0].

**bit.** $\mathrm{bit}(n)$ is the number of digits of $n$ written in base 2.

**LL.** $LL(n)$ is the set of the distinct values $\left[\frac nk\right]$ for $1\le k\le n$; $\mathrm{length}(LL(n))$ is the number of its elements, and $h(n)$ is the largest integer whose square does not exceed $n$.

**Dir.** $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $1\le k\le n$: the number of integer points under the hyperbola of $n$.

**Mer.** $\mathrm{Mertens}(n)$ is the sum of the Möbius function over $1\le k\le n$.

**Kon.** For a sequence $a_1,a_2,a_3,\dots$, the matrix $\mathrm{Konavle}(a)$ has in row $n$ and column $q$ the sum of those $a_k$ for which $\left[\frac nk\right]=q$. $\mathrm{SUM}(b)(n)$ is the sum of $b_k$ over $k\le n$, and $a*b$ is the Dirichlet convolution. $\mathrm{ARH}=\mathrm{Konavle}(1,1,1,\dots)$ and $\mathrm{RAMA}=\mathrm{Konavle}(\mathrm{Möbius})$. The law is
$$\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)=\mathrm{SUM}(a*b)$$
[10; 31, Principle 1].

A *function* is a function on the positive integers with the value 0 at 0, extended to real $x\ge0$ by $f(x)=f([x])$.

## 1. The words of this paper

$L(x)$ is the natural logarithm; $d(q)$ is the number of divisors of $q$; $\mathrm{Euler}$ is Euler's constant. The Greek letters of this paper are $\zeta$ for the zeta function, $\sigma$ for a real part and $\pi$.

**Remainder, Order, DivisorError.** $\mathrm{Remainder}$ is defined by: $\mathrm{Remainder}(n)+n$ is the sum of $\mathrm{Mangoldt}(k)$ over $k\le n$. $\mathrm{Order}$ is defined by $\mathrm{Order}(n)+\mathrm{Dirichlet}(n)=L(n!)+2\cdot\mathrm{Euler}\cdot n$; its increments $w$ satisfy $w(q)+d(q)=L(q)+2\cdot\mathrm{Euler}$. For real $x\ge1$, $\mathrm{DivisorError}(x)$ is defined by $\mathrm{Dirichlet}([x])+x=x\cdot L(x)+2\cdot\mathrm{Euler}\cdot x+\mathrm{DivisorError}(x)$.

**The row and its cut.** For $n\ge1$ and a positive integer $y$:

- $\mathrm{Upper}_y(n)$ is the sum of $\mathrm{Möbius}(k)\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)$ over $k\le y$;
- $\mathrm{Pythagoras}_y(n)$ is the sum of $\mathrm{Möbius}(k)^{2}\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)^{2}$ over $k\le y$, the sum of the squares of the same terms;
- $\mathrm{Lower}_Q(n)$ is the sum of $w(q)\cdot\mathrm{Mertens}\left(\left[\frac nq\right]\right)$ over $q\le Q$.

The number $y$ is the *seam*. For $y\ge n$ the terms with $k>n$ vanish, $\mathrm{Upper}_y(n)=\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}$ [31, Principle 2], and $\mathrm{Pythagoras}_y(n)$ is the function $\mathrm{Pythagoras}(n)$ of [31].

**Chebyshev's sums.** For real numbers $a_1,\dots,a_y$ the law gives $\bigl(\mathrm{Konavle}(a)\cdot\mathrm{Order}\bigr)(n)=\sum_{k\le y}a_k\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)$: a combination of dilations, as in the method of Chebyshev. With $\mathrm{Möbius}_y$ the function of Möbius cut at $y$, $\mathrm{Upper}_y=\mathrm{Konavle}(\mathrm{Möbius}_y)\cdot\mathrm{Order}$. The *Dirichlet polynomial* of the coefficients is $A(s)$, the sum of $a_k\cdot k^{-s}$ over $k\le y$; that of $\mathrm{Möbius}_y$ is $M_y(s)$, a partial sum of the series of $\frac1\zeta$. For a function $f$, $\mathrm{Square}_N(f)$ is the sum of $f(n)^{2}$ over $N\le n<2N$.

**The primes and the weights.** $\mathrm{Primes}$ is the sequence for which $\mathrm{Primes}(m)+1$ is $2\cdot\mathrm{Euler}$ at $m=1$ and $\mathrm{Mangoldt}(m)$ for $m\ge2$; so $\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}$ is the sum of $\mathrm{Primes}(m)$ over $m\le n$. For real $a_1,\dots,a_y$, $\mathrm{Weight}_a(q)=\sum_{k\le y}a_k\cdot\left[\frac qk\right]$: a weight of Chebyshev. $\mathrm{Diag}(a)$ is the sum of $a_k^{2}\cdot k^{-\frac12}$ over $k\le y$.

**Conventions.** $B$ is a positive constant, not the same at each place; $c$ is a positive number, and a statement containing $c$ is claimed for every positive $c$ with $B$ depending on $c$. $N$ is always a positive integer. *The hypothesis* is the Riemann hypothesis.

**What is used.** From [31] and [32]:

(U1) [31, Principle 8]: $\mathrm{Pythagoras}(n)\le B\cdot n$.

(U2) [31, Principle 9]: for $y\le n$ and $Q=\left[\frac ny\right]$,
$$\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}+\mathrm{Mertens}(y)\cdot\mathrm{Order}(Q)=\mathrm{Upper}_y(n)+\mathrm{Lower}_Q(n).$$

(U3) [32, Theorems 1 and 2]: the Dirichlet series of the increments of $\mathrm{Order}$ converges for $\mathrm{Re}\,s>\frac13$ to the function $F$ with $F(s)+\zeta'(s)+\zeta(s)^{2}=2\cdot\mathrm{Euler}\cdot\zeta(s)$, and $F$ is entire. If a function $f$ has increments with the series $\mathrm{Ser}(s)$, the function $n\mapsto f\left(\left[\frac nk\right]\right)$ has the series $k^{-s}\cdot\mathrm{Ser}(s)$; and if $\lvert f(n)\rvert\le B\cdot n^{\sigma_0}$, then for $\mathrm{Re}\,s>\sigma_0$ the series converges and the integral of $f(x)\cdot x^{-s-1}$ over $x\ge1$ is $\frac{\mathrm{Ser}(s)}{s}$. By the theorem of Voronoi [2], $\lvert\mathrm{Order}(n)\rvert^{3}\le B\cdot n^{1+c}$.

(U4) [32, formula (2)]: $\lvert\mathrm{Order}(x)+\mathrm{DivisorError}(x)\rvert\le L(x)+3$ for real $x\ge1$.

(U5) [32, Theorem 10 (a)]: if $y^{3}\le N$ and $a_1,\dots,a_y$ are real, the sum over $N\le n<2N$ of the square of $\sum_{k\le y}a_k\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)$ is at most $B\cdot N^{\frac32+c}\cdot\mathrm{Diag}(a)$.

(U6) [32, Proposition 7]: the hypothesis holds if and only if the sum of $\mathrm{Remainder}(n)^{2}$ over $N\le n<2N$ is at most $B\cdot N^{2+c}$.

(U7) The theorem of Cramér [3]: the integral of $\mathrm{DivisorError}(x)^{2}$ over $X\le x\le2X$ is at most $B\cdot X^{\frac32}$ for $X\ge1$, and $B$ times the integral is at least $X^{\frac32}$ for $X\ge B$.

## 2. The two faces

**Proposition 1 (the two faces).** For all real $a_1,\dots,a_y$ and all $n\ge1$:

(a) $\mathrm{Order}(n)=\sum_{m\le n}\mathrm{Primes}(m)\cdot\left[\frac nm\right]$;

(b) $\displaystyle\sum_{k\le y}a_k\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)=\sum_{m\le n}\mathrm{Primes}(m)\cdot\mathrm{Weight}_a\left(\left[\frac nm\right]\right)$, that is $\mathrm{Konavle}(a)\cdot\mathrm{Order}=\mathrm{Konavle}(\mathrm{Primes})\cdot\mathrm{Weight}_a$;

(c) for $a=\mathrm{Möbius}_y$ the weight equals 1 at every $q$ with $1\le q\le y$, and
$$\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}+\sum_{m\cdot(y+1)\le n}\mathrm{Primes}(m)\cdot\mathrm{Weight}_a\left(\left[\frac nm\right]\right)=\mathrm{Upper}_y(n)+\sum_{m\cdot(y+1)\le n}\mathrm{Primes}(m).$$

*Proof.* The increments of $\mathrm{Order}$ are $L(q)+2\cdot\mathrm{Euler}-d(q)$, which is the convolution of $\mathrm{Primes}$ with the sequence of ones, because $L$ is the convolution of $\mathrm{Mangoldt}$ with ones and $d$ that of ones with ones. So (a) is the law. For (b) apply the law twice: both sides are $\mathrm{SUM}$ of the convolution of $a$, $\mathrm{Primes}$ and ones, and $\mathrm{Weight}_a$ is $\mathrm{SUM}$ of the convolution of $a$ with ones. (c) The sum of $\mathrm{Möbius}(k)\cdot\left[\frac qk\right]$ over $k\le q$ is 1, and for $q\le y$ no term is cut. By (b), $\mathrm{Upper}_y(n)$ is the sum of $\mathrm{Primes}(m)\cdot\mathrm{Weight}_a\left(\left[\frac nm\right]\right)$ over $m\le n$, and $\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}$ is the sum of $\mathrm{Primes}(m)$ over $m\le n$; the terms with $\left[\frac nm\right]\le y$, where the weight is 1, are the same on both sides. $\blacksquare$

The left side of (b) is the face of the divisors: dilations of $\mathrm{Order}$, in which no prime occurs. The right side is the face of the primes: the sequence $\mathrm{Primes}$ read against a weight, as in the memoir of Chebyshev [6]. For the full sequence of Möbius the weight is 1 everywhere and (b) is $\mathrm{RAMA}\cdot\mathrm{Order}=\mathrm{Remainder}+2\cdot\mathrm{Euler}$. Cut at the seam, the weight is 1 up to $y$ and not beyond; by (c) what is missing is carried by the $m$ with $m\cdot(y+1)\le n$ alone, and by (U2) it is $\mathrm{Lower}_Q(n)$ less $\mathrm{Mertens}(y)\cdot\mathrm{Order}(Q)$. This is the mirror of [29, Theorem 1] for the pair of sequences $\mathrm{Möbius}$ and $\mathrm{Primes}$; the difference of 1 and $\mathrm{Weight}_a$ is the function whose weighted square sum is the distance of Nyman and Beurling [13].

## 3. The central inequality and the theorems

**The central inequality** for a pair $(N,y)$, with a constant $B$ and an exponent $c$, is
$$\sum_{N\le n<2N}\mathrm{Upper}_y(n)^{2}\ \le\ B\cdot N^{c}\cdot\sum_{N\le n<2N}\mathrm{Pythagoras}_y(n).\qquad(\mathrm{S})$$
"(S) holds for a set of pairs" means: for every $c$ there is $B$ with (S) for all pairs of the set. By Proposition 1 the left side has two faces: it is $\mathrm{Square}_N$ of $\mathrm{Konavle}(\mathrm{Möbius}_y)\cdot\mathrm{Order}$, and it is $\mathrm{Square}_N$ of the primes read against the weight of Chebyshev that equals 1 up to the seam.

**Theorem 2 (the strip).** Let $a_1,\dots,a_y$ be real, with the Dirichlet polynomial $A$. Without hypothesis:

(a) for every $\sigma>\frac14$,
$$2\pi\cdot\int_1^{\infty}\bigl(\mathrm{Konavle}(a)\cdot\mathrm{Order}\bigr)(x)^{2}\cdot x^{-2\sigma-1}\,dx=\int_{-\infty}^{\infty}\frac{\lvert F(\sigma+it)\cdot A(\sigma+it)\rvert^{2}}{\sigma^{2}+t^{2}}\,dt,$$
both sides being finite;

(b) if $\frac14<\sigma<\frac12$, $2c+1<4\sigma$ and $\lvert A(\sigma+it)\rvert\le\mathrm{Flat}\cdot(1+\lvert t\rvert)^{c}$ for all real $t$, then for all $N$
$$\mathrm{Square}_N\bigl(\mathrm{Konavle}(a)\cdot\mathrm{Order}\bigr)\le B\cdot\mathrm{Flat}^{2}\cdot N^{2\sigma+1},$$
with $B$ depending only on $\sigma$ and $c$.

For $a=\mathrm{Möbius}_y$ the polynomial $A$ is $M_y$. For $y=1$, (a) is the identity of [32, Theorem 4] for $\mathrm{Order}$, now on every line to the right of one quarter; there it was proved for $\sigma>\frac13$, from the bound of Voronoi for single values. The step to one quarter is not analytic: it is (U5), a statement about mean squares of sums over the hyperbola. By (b) the central inequality for a given sequence of coefficients follows from the flatness of its Dirichlet polynomial on one line to the left of the critical line.

**Theorem 3 (the cube root is exact).** Let $N\ge B$ and let $y$ be an integer with $y^{3}\ge N$ and $y\cdot(1+L(N))^{13}\le N$. There are numbers $a_1,\dots,a_y$, each 0 or 1, such that
$$B\cdot N^{\frac12}\cdot\int_N^{2N}\left(\sum_{k\le y}a_k\cdot\mathrm{DivisorError}\left(\frac xk\right)\right)^{2}dx\ \ge\ y^{\frac32}\cdot\sum_{k\le y}a_k^{2}\int_N^{2N}\mathrm{DivisorError}\left(\frac xk\right)^{2}dx,$$
and the same with $\mathrm{Order}$ in place of $\mathrm{DivisorError}$.

By [32, Theorems 9 and 10] the left side is at most $B\cdot N^{c}$ times the sum on the right for all real coefficients when $y^{3}\le N$. Theorem 3 says that for general coefficients this stops at the cube root, with a loss that is a power of $N$ as soon as $y$ is a larger power of $N$ than one third. Theorem 6 says that for the coefficients of Möbius it does not stop, if and only if the hypothesis holds.

**Theorem 4 (the form below the cube root).** For positive integers $k$, $k'$ let $j$ be $k\cdot k'$ divided by the square of their greatest common divisor, and let
$$j^{\frac34}\cdot\mathrm{Corr}(k,k')=\prod\bigl(1+\mathrm{ord}_p(j)\cdot\mathrm{Tilt}_p\bigr),\qquad \mathrm{Tilt}_p\cdot\bigl(p^{\frac32}+1\bigr)+1=p^{\frac32},$$
the product over the primes $p$ dividing $j$, with $\mathrm{ord}_p$ the exponent of $p$. For real $a_1,\dots,a_y$ let
$$\mathrm{Gram}(a)=\sum_{k,k'\le y}a_k\cdot a_{k'}\cdot(k\cdot k')^{-\frac14}\cdot\mathrm{Corr}(k,k').$$
Let $0<c<1$ and $y^{3}\le N^{1-c}$. Without hypothesis:

(a) the difference of $\mathrm{Square}_N\bigl(\mathrm{Konavle}(a)\cdot\mathrm{Order}\bigr)$ and $\mathrm{Gram}(a)\cdot\mathrm{Square}_N(\mathrm{Order})$, multiplied by $N^{c_1}$, has modulus at most $B\cdot N^{\frac32}\cdot\mathrm{Diag}(a)$, with a positive $c_1$ depending only on $c$;

(b) $\mathrm{Gram}$ is a sum of squares over the positive rational numbers: with $g_r$ the sum of $a_k\cdot k^{-\frac14}\cdot d(m)\cdot m^{-\frac34}$ over the pairs $(m,k)$, $k\le y$, with $\frac mk=r$, and with $\mathrm{DivSquare}$ the value at $\frac32$ of the Dirichlet series of $d(m)^{2}$ (the constant in the theorem of Cramér),
$$\mathrm{DivSquare}\cdot\mathrm{Gram}(a)=\sum_r g_r^{2}\ \ge\ \mathrm{Diag}(a'),$$
where $a'$ keeps the coefficients $a_k$ with $y<2k$ and has 0 in place of the others; in particular $\mathrm{Gram}$ is positive definite, and $\mathrm{Gram}(a)\le B\cdot y^{c}\cdot\mathrm{Diag}(a)$;

(c) for fixed $k$, $k'$ the sum of $\mathrm{Order}\left(\left[\frac nk\right]\right)\cdot\mathrm{Order}\left(\left[\frac n{k'}\right]\right)$ over $N\le n<2N$, divided by the geometric mean of the two sums of squares, tends to $\mathrm{Corr}(k,k')$;

(d) for $a=\mathrm{Möbius}_y$: $\mathrm{Diag}(a)\le B\cdot\mathrm{Gram}(a)$ and $\mathrm{Gram}(a)\le B\cdot y^{c}\cdot\mathrm{Diag}(a)$. Hence for $N\ge B$ the central inequality has a lower side as well:
$$\sum_{N\le n<2N}\mathrm{Pythagoras}_y(n)\ \le\ B\cdot\mathrm{Square}_N(\mathrm{Upper}_y),\qquad \mathrm{Square}_N(\mathrm{Upper}_y)\ \le\ B\cdot N^{c}\cdot\sum_{N\le n<2N}\mathrm{Pythagoras}_y(n);$$

(e) for fixed $a$, as $\sigma$ decreases to $\frac14$,
$$2\pi^{2}\cdot(4\sigma-1)\cdot\int_1^{\infty}\bigl(\mathrm{Konavle}(a)\cdot\mathrm{Order}\bigr)(x)^{2}\cdot x^{-2\sigma-1}\,dx\ \longrightarrow\ \mathrm{DivSquare}\cdot\mathrm{Gram}(a);$$
by Theorem 2 (a), $\mathrm{Gram}(a)$ is read off the line, as the rate at which the integral of that theorem grows at the abscissa one quarter;

(f) *the circles of the primes.* For a prime $p$ and a point $z$ of the unit circle let $\mathrm{Local}_p(z)$ be the square of the modulus of the sum of $(\ell+1)\cdot p^{-\frac34\ell}\cdot z^{\ell}$ over $\ell\ge0$, divided by its mean over the circle. Give every prime $p\le y$ its own circle with a point $z_p$, and for an integer $k$ let $z^{k}$ be the product of the $z_p^{\,\mathrm{ord}_p(k)}$. Then $\mathrm{Gram}(a)$ is the mean, over all these circles, of
$$\left\lvert\sum_{k\le y}a_k\cdot k^{-\frac14}\cdot z^{k}\right\rvert^{2}\cdot\prod_{p\le y}\mathrm{Local}_p(z_p).$$
So $\mathrm{Corr}(k,k')$ is a product over the primes of numbers that depend on $p$ and on the distance of $\mathrm{ord}_p(k)$ and $\mathrm{ord}_p(k')$ alone, and for all real $a$
$$\mathrm{Diag}(a)\cdot\prod_{p\le y}\mathrm{Least}_p\ \le\ \mathrm{Gram}(a),$$
where $\mathrm{Least}_p$, the least value of $\mathrm{Local}_p$, is positive and is taken at the point opposite to 1.

So below the cube root the matrix $\mathrm{Konavle}(a)$ acts on $\mathrm{Order}$, in mean square, as one quadratic form built from greatest common divisors alone, whatever the coefficients; and by (f) the form is local: each prime acts on its own circle, through the exponents $\mathrm{ord}_p$ alone, as a matrix of Toeplitz. Formally, at the points $z_p=p^{it}$ the product of all the $\mathrm{Local}_p$ is $\lvert\zeta\left(\frac34+it\right)\rvert^{4}$ divided by $\mathrm{DivSquare}$; the product over the primes does not converge on that line, while on the circles every factor does. For two fixed dilations of the divisor remainder the limit in (c), with this value, is [7, Theorem 1.2]; there the form is shown to be positive on finite sets closed under divisors by the diagonalization of Selberg. That the correlation depends only on $j$ was observed on these matrices in [41], and values of it were measured in [42]. By (d) the signs of Möbius remove a part of the diagonal, but never more than a fixed part of it.

**Corollary 5 (the sums of Chebyshev).** Let $y$ and real numbers $a_1,\dots,a_y$ be fixed. Without hypothesis, the quotient of $\mathrm{Square}_N\bigl(\mathrm{Konavle}(\mathrm{Primes})\cdot\mathrm{Weight}_a\bigr)$ and $\mathrm{Square}_N(\mathrm{Order})$ tends to $\mathrm{Gram}(a)$: the primes read against any weight of Chebyshev have the mean square given by the form. If the weight is bounded, the same holds when $\mathrm{Primes}(1)$ is replaced by any other number.

**Theorem 6 (the three locks).** Without hypothesis, (S) holds for all pairs with $y^{3}\le N$. The following five statements are equivalent:

(i) the hypothesis;

(ii) the inequality (S) holds for all pairs $(N,y)$;

(iii) the inequality (S) holds for the pairs $(N,2N)$, the end of the row;

(iv) for every $\sigma$ with $\frac14\le\sigma<\frac12$ the polynomials $M_y$ are *flat* on the line of real part $\sigma$:
$$y^{\sigma}\cdot\lvert M_y(\sigma+it)\rvert\le B\cdot y^{\frac12+c}\cdot(1+\lvert t\rvert)^{c}\qquad\text{for all }y\text{ and all real }t;$$

(v) the same for one such $\sigma$.

If they hold, then for all $N$ and $y$
$$\sum_{N\le n<2N}\mathrm{Upper}_y(n)^{2}\ \le\ B\cdot N^{\frac32+c}\cdot\min(y,N)^{\frac12}.$$

The first statement is about the zeros, the second and the third about integer points under hyperbolas, the last two about Dirichlet polynomials. The key that turns the last lock into the second is Theorem 2 (b).

## 4. The diagonal

**Lemma 7.** Let $\mathrm{Sum}_k$ be the sum of $\mathrm{Order}\left(\left[\frac nk\right]\right)^{2}$ over $N\le n<2N$.

(a) For all $N$ and all $k\le N$: $k^{\frac12}\cdot\mathrm{Sum}_k\le B\cdot N^{\frac32}\cdot(1+L(N))^{2}$. For $N\ge B$ and $k\cdot(1+L(N))^{5}\le N$: $k^{\frac12}\cdot\mathrm{Sum}_k\le B\cdot N^{\frac32}$ and $N^{\frac32}\le B\cdot k^{\frac12}\cdot\mathrm{Sum}_k$.

(b) For $N\ge B$ and every $y\ge1$: $N^{\frac32}\cdot\min(y,N)^{\frac12}$ is at most $B\cdot(1+L(N))^{3}$ times the sum of $\mathrm{Pythagoras}_y(n)$ over $N\le n<2N$.

*Proof.* (a) The sum is $k$ times the integral of $\mathrm{Order}(x)^{2}$ over $X\le x<2X$ with $X=\frac Nk$. By (U4), $\mathrm{Order}$ is the opposite of $\mathrm{DivisorError}$ up to a quantity of modulus at most $L(N)+4$. With (U7) the integral is at most $2\cdot B\cdot X^{\frac32}+2\cdot X\cdot(L(N)+4)^{2}$, which gives the first upper bound, and the second because $X\cdot(L(N)+4)^{2}\le X^{\frac32}$ when $X\ge(1+L(N))^{5}$ and $N\ge B$. Twice the integral is at least the integral of $\mathrm{DivisorError}(x)^{2}$ less $2\cdot X\cdot(L(N)+4)^{2}$; when $X\ge(1+L(N))^{5}$ and $N\ge B$ the first is at least $\frac1B\cdot X^{\frac32}$ by (U7) and exceeds four times the second. (b) Let $z$ be the smaller of $y$ and the integer part of $N\cdot(1+L(N))^{-5}$. More than half of the integers up to $z$ are squarefree, so the sum of $\mathrm{Möbius}(k)^{2}\cdot k^{-\frac12}$ over $k\le z$ is at least $\frac12\cdot z^{\frac12}$; with (a) this gives (b). $\blacksquare$

## 5. The strip: proof of Theorem 2

Fix $a$ and $\sigma>\frac14$, and write $f=\mathrm{Konavle}(a)\cdot\mathrm{Order}$. By (U5), for $N\ge y^{3}$ the integral of $f(x)^{2}$ over $N\le x<2N$ is at most $B\cdot N^{\frac32+c}$, with $B$ depending on $a$. Summing $N^{-2\sigma-1}$ times this over the powers of two $N\ge y^{3}$, with $c<2\sigma-\frac12$, shows that
$$\int_1^{\infty}f(x)^{2}\cdot x^{-2\sigma-1}\,dx<\infty\qquad\text{for every }\sigma>\tfrac14 .\qquad(1)$$
By the inequality of Cauchy and Schwarz, for $\sigma>\sigma'>\frac14$ the integral of $\lvert f(x)\rvert\cdot x^{-\sigma-1}$ is at most the root of the integral (1) at $\sigma'$ times the root of the integral of $x^{-2(\sigma-\sigma')-1}$; so it is finite. Hence the integral of $f(x)\cdot x^{-s-1}$ over $x\ge1$ converges absolutely and is analytic for $\mathrm{Re}\,s>\frac14$. The function $f$ is, like $\mathrm{Order}$, of the size of the cube root, and its series is $F\cdot A$; so by (U3) the integral equals $\frac{F(s)\cdot A(s)}{s}$ for $\mathrm{Re}\,s>\frac13$; both functions are analytic for $\mathrm{Re}\,s>\frac14$, so they agree there.

Let $\mathrm{Sig}(u)=f(e^{u})\cdot e^{-\sigma u}$ for $u\ge0$ and $\mathrm{Sig}(u)=0$ for $u<0$. By what was just shown $\mathrm{Sig}$ is integrable, by (1) it is square integrable, and its Fourier transform at $t$ is $\frac{F(\sigma+it)\cdot A(\sigma+it)}{\sigma+it}$. The theorem of Plancherel is (a).

(b) By (a) and Lemma 8 below, the integral on the left of (a) is at most $B\cdot\mathrm{Flat}^{2}$. On $N\le x<2N$ the weight $x^{-2\sigma-1}$ is at least $(2N)^{-2\sigma-1}$, and $\mathrm{Square}_N(f)$ is the integral of $f(x)^{2}$ over $N\le x<2N$. $\blacksquare$

**Lemma 8.** Without hypothesis, for $\frac14<\sigma<\frac12$ and $T\ge1$ $T^{4\sigma}$ times the integral of $\lvert F(\sigma+it)\rvert^{2}$ over $T\le t\le2T$ is at most $B\cdot T^{3}$, with $B$ depending on $\sigma$. Hence the integral of $\lvert F(\sigma+it)\rvert^{2}\cdot(1+\lvert t\rvert)^{2c}$ divided by $\sigma^{2}+t^{2}$ over all real $t$ is finite when $2c+1<4\sigma$.

*Proof.* By the functional equation $\lvert\zeta(\sigma+it)\rvert\le B\cdot t^{\frac12-\sigma}\cdot\lvert\zeta(1-\sigma-it)\rvert$ for $t\ge1$ [1, formula (4.12.3)], and to the right of the critical line the integrals of $\lvert\zeta\rvert^{2}$ and of $\lvert\zeta\rvert^{4}$ over $T\le t\le2T$ are at most $B\cdot T$ [1, Theorems 7.2 and 7.5]. So the integral of $\lvert\zeta(\sigma+it)\rvert^{4}$ is at most $B\cdot T^{3-4\sigma}$ and that of $\lvert\zeta(\sigma+it)\rvert^{2}$ at most $B\cdot T^{2-2\sigma}$. For $\zeta'$ use the formula of Cauchy on the circle of radius $r=\frac12\cdot\bigl(\frac12-\sigma\bigr)$ about $\sigma+it$: $\lvert\zeta'\rvert^{2}$ at the centre is at most $r^{-2}$ times the mean of $\lvert\zeta\rvert^{2}$ over the circle, so its integral over $T\le t\le2T$ is at most $B\cdot T^{2-2\sigma+2r}$, and $2-2\sigma+2r\le3-4\sigma$. Since $\lvert F\rvert^{2}\le3\cdot\bigl(4\cdot\mathrm{Euler}^{2}\cdot\lvert\zeta\rvert^{2}+\lvert\zeta'\rvert^{2}+\lvert\zeta\rvert^{4}\bigr)$, the first claim follows. For the second, sum over the powers of two $T$: the terms are at most $B\cdot T^{3-4\sigma+2c-2}$; the part with $\lvert t\rvert\le1$ is finite because $F$ is entire, and $F$ at $-t$ is the conjugate of $F$ at $t$. $\blacksquare$

## 6. The cube root is exact: proof of Theorem 3

Two tools are used.

*Voronoi, with the mean-square remainder of Meurman* [4, Lemma 1; 5]. For an integer $K\ge1$ and real $x\ge1$ write
$$\mathrm{DivisorError}(x)=\frac{x^{\frac14}}{\pi\cdot2^{\frac12}}\sum_{m\le K}d(m)\cdot m^{-\frac34}\cdot\cos\left(4\pi\cdot(m\cdot x)^{\frac12}-\frac\pi4\right)+R_K(x).$$
If $X\ge B$ and $B\le K\le\frac1B\cdot X\cdot(1+L(X))^{-4}$, the integral of $R_K(x)^{2}$ over $X\le x\le2X$ is at most $B\cdot X^{\frac32}\cdot K^{-\frac12}\cdot(1+L(X))^{3}$. (The values of the divisor remainder at the integers, and a bounded additive constant in its definition, do not affect this statement.)

*The first derivative test* [1, Lemma 4.3]. Let an amplitude and a phase be real functions on an interval. If the derivative of the phase divided by the amplitude is monotone and of modulus at least a positive number, then the modulus of the integral of the amplitude times the cosine of the phase is at most 4 divided by that number.

*Proof of Theorem 3.* If $y^{3}\le8000\cdot N$, take $a_k=1$ for $k=1$ only; the claim holds with a suitable $B$. Let $y^{3}>8000\cdot N$, let $k_0$ be the integer part of $\frac y2$, and let $H$ be the integer part of $\frac{1}{12}\cdot k_0^{\frac32}\cdot N^{-\frac12}$. Then $H\ge1$, and $H\le\frac{k_0}{12}$ because $k_0\le N$. Put $a_k=1$ for $k_0\le k\le k_0+H$ and $a_k=0$ otherwise; all these $k$ are at most $y$. Let
$$\mathrm{Wave}(x)=x^{\frac14}\cdot\cos\left(4\pi\cdot\left(\frac{x}{k_0}\right)^{\frac12}-\frac\pi4\right).$$
The integral of $\mathrm{Wave}^{2}$ over $N\le x\le2N$ is at most $2\cdot N^{\frac32}$. We show that for every $k$ of the block
$$\int_N^{2N}\mathrm{DivisorError}\left(\frac xk\right)\cdot\mathrm{Wave}(x)\,dx\ \ge\ \frac1B\cdot N^{\frac32}\cdot k_0^{-\frac14}.\qquad(2)$$
Let $K$ be the integer part of $(1+L(N))^{8}$ and split $\mathrm{DivisorError}\left(\frac xk\right)$ as above. The assumption $y\cdot(1+L(N))^{13}\le N$ makes the statement of Voronoi and Meurman applicable on $X\le x\le 2X$ with $X=\frac Nk$.

*The term $m=1$.* The product of the two cosines is half the cosine of the difference of the phases plus half the cosine of their sum. The difference of the phases is $4\pi\cdot x^{\frac12}\cdot\bigl(k_0^{-\frac12}-k^{-\frac12}\bigr)$; it lies between 0 and $4\pi\cdot(2N)^{\frac12}\cdot\frac{H}{2\cdot k_0^{\frac32}}\le\frac{4\pi\cdot2^{\frac12}}{24}<\frac\pi3$, so its cosine is at least $\frac12$. Hence the first half contributes at least $\frac{k^{-\frac14}}{2\pi\cdot2^{\frac12}}\cdot\frac12\int_N^{2N}x^{\frac12}\,dx\ge\frac1B\cdot N^{\frac32}\cdot k_0^{-\frac14}$. For the second half apply the first derivative test with the amplitude $x^{\frac12}$: the derivative of the sum of the phases divided by the amplitude is $\frac{2\pi}{x}\cdot\bigl(k^{-\frac12}+k_0^{-\frac12}\bigr)$, monotone and at least $\frac{\pi}{N}\cdot k_0^{-\frac12}$. So the second half contributes at most $B\cdot k^{-\frac14}\cdot N\cdot k_0^{\frac12}$.

*The terms $2\le m\le K$.* The two phases have the derivatives $2\pi\cdot x^{-\frac12}\cdot\left(\frac mk\right)^{\frac12}$ and $2\pi\cdot x^{-\frac12}\cdot k_0^{-\frac12}$. Since $k\le\frac{13}{12}\cdot k_0$ and $m\ge2$, $\left(\frac mk\right)^{\frac12}-k_0^{-\frac12}\ge\frac14\cdot m^{\frac12}\cdot k_0^{-\frac12}$. By the first derivative test, for the difference and for the sum of the phases, the term contributes at most $B\cdot k^{-\frac14}\cdot d(m)\cdot m^{-\frac34}\cdot N\cdot k_0^{\frac12}\cdot m^{-\frac12}$. The sum of $d(m)\cdot m^{-\frac54}$ is finite, so all these terms together contribute at most $B\cdot k^{-\frac14}\cdot N\cdot k_0^{\frac12}$.

*The remainder.* By the inequality of Cauchy and Schwarz its contribution is at most the root of $k\cdot B\cdot X^{\frac32}\cdot K^{-\frac12}\cdot(1+L(N))^{3}$ times the root of $2\cdot N^{\frac32}$, that is at most $B\cdot N^{\frac32}\cdot k^{-\frac14}\cdot K^{-\frac14}\cdot(1+L(N))^{\frac32}\le B\cdot N^{\frac32}\cdot k_0^{-\frac14}\cdot(1+L(N))^{-\frac12}$.

Since $k_0^{\frac12}\le N^{\frac12}\cdot(1+L(N))^{-6}$, the three error contributions are, for $N\ge B$, less than half of the main one. This proves (2).

*The end.* Let $V(x)$ be the sum of $\mathrm{DivisorError}\left(\frac xk\right)$ over the block. By (2) the integral of $V\cdot\mathrm{Wave}$ is at least $\frac1B\cdot(H+1)\cdot N^{\frac32}\cdot k_0^{-\frac14}$, and by the inequality of Cauchy and Schwarz the integral of $V^{2}$ is at least the square of this divided by the integral of $\mathrm{Wave}^{2}$: at least $\frac1B\cdot(H+1)^{2}\cdot N^{\frac32}\cdot k_0^{-\frac12}$. By (U7) the sum over the block of the integrals of $\mathrm{DivisorError}\left(\frac xk\right)^{2}$ is at most $B\cdot(H+1)\cdot N^{\frac32}\cdot k_0^{-\frac12}$. The quotient is at least $\frac1B\cdot(H+1)\ge\frac1B\cdot y^{\frac32}\cdot N^{-\frac12}$.

*For $\mathrm{Order}$.* By (U4) the sum of $\mathrm{Order}\left(\frac xk\right)$ over the block is the opposite of $V(x)$ up to a quantity of modulus at most $(H+1)\cdot(L(N)+4)$. Twice the integral of its square is at least the integral of $V^{2}$ less $2\cdot N\cdot(H+1)^{2}\cdot(L(N)+4)^{2}$, and $N^{\frac12}\cdot k_0^{-\frac12}\ge(1+L(N))^{6}$; so the lower bound stands with a new $B$. The sum of the squares of the terms is at most $B\cdot(H+1)\cdot N^{\frac32}\cdot k_0^{-\frac12}$ by Lemma 7 (a). $\blacksquare$

The length $H$ of the block is the number of neighbouring dilations whose first frequencies, the numbers $k^{-\frac12}$, cannot be told apart on $N\le x\le2N$. Below the cube root $H$ is less than 1 and every dilation has its own frequency; that is the theorem of [32]. Above it the dilations come in parallel bundles of $H$, and a bundle with equal coefficients adds up; that is the proof above. What the signs of Möbius do on a bundle, an interval of length $k^{\frac32}\cdot N^{-\frac12}$ at $k$, is the question that remains.

## 7. The form: proof of Theorem 4

Besides the statement of Voronoi and Meurman of Section 6 we use the inequality of Montgomery and Vaughan in its two-sided form [8]: for finitely many distinct real frequencies with complex coefficients $g$, the integral over an interval of length $T$ of the square of the modulus of the sum of $g\cdot e^{i\cdot\mathrm{frequency}\cdot z}$ differs from $T$ times the sum of $\lvert g\rvert^{2}$ by at most $B$ times the sum of $\frac{\lvert g\rvert^{2}}{\mathrm{gap}}$, the gap of a frequency being its least distance to another one. From [32, Section 9] we use, for a quotient $r=\frac{m_1}{k_1}$ in lowest terms with $k_1\le y$: the reciprocal of the least distance from $r^{\frac12}$ to the root of another such quotient is at most $3\cdot y\cdot(m_1\cdot k_1)^{\frac12}$; and, with the inequality of Cauchy and Schwarz used there,
$$\sum_r g_r^{2}\le B\cdot y^{c}\cdot\mathrm{Diag}(a),\qquad \sum_[\ m_1\le K]g_r^{2}\cdot(m_1\cdot k_1)^{\frac12}\le B\cdot y^{\frac12+c}\cdot(1+L(K))^{4}\cdot\mathrm{Diag}(a),\qquad(3)$$
and in the same way the sum of $g_r^{2}$ over the $r$ with $m_1>K$, and the sum over all $r$ of the squares of the parts of $g_r$ with $m>K$, are at most $B\cdot y^{\frac12+c}\cdot K^{-\frac12+c}\cdot\mathrm{Diag}(a)$, because the sum of $d(m)^{2}\cdot m^{-\frac32}$ over $m>\frac Ky$ is at most $B\cdot\left(\frac Ky\right)^{-\frac12+c}$.

*Proof of (b).* Square $g_r$ and sum over $r$: the sum runs over the pairs $(m,k)$, $(m',k')$ with $m\cdot k'=m'\cdot k$. With $k=\gcd\cdot k_2$, $k'=\gcd\cdot k_2'$ these are $m=k_2\cdot q$, $m'=k_2'\cdot q$, $q\ge1$, and $k_2\cdot k_2'=j$. So the sum is that of $a_k\cdot a_{k'}\cdot(k\cdot k')^{-\frac14}\cdot j^{-\frac34}$ times the sum over $q$ of $d(k_2\cdot q)\cdot d(k_2'\cdot q)\cdot q^{-\frac32}$. The last sum is an Euler product. With $x_p=p^{-\frac32}$, the factor at a prime not dividing $j$ is the sum over $\ell\ge0$ of $(\ell+1)^{2}\cdot x_p^{\ell}$, which is $(1+x_p)\cdot(1-x_p)^{-3}$; a prime dividing $j$ divides only one of $k_2$, $k_2'$, and its factor is the sum of $(\ell+1)\cdot(\ell+\mathrm{ord}_p(j)+1)\cdot x_p^{\ell}$, larger by $\mathrm{ord}_p(j)\cdot(1-x_p)^{-2}$. The quotient of the two is the factor of $\mathrm{Corr}$, because $\mathrm{Tilt}_p\cdot(1+x_p)+x_p=1$, and the product of the first over all primes is $\mathrm{DivSquare}$. All series converge absolutely. For the inequality let $\frac y2<k\le y$ and $r=\frac1k$: the pairs $(m,k')$ with $\frac m{k'}=r$ are $(q,\,k\cdot q)$, and $k\cdot q\le y$ only for $q=1$, so $g_r=a_k\cdot k^{-\frac14}$. If $a$ is not zero and $k$ is the largest index with $a_k\ne0$, the same argument with $y$ replaced by $k$ gives $g_r\ne0$; so $\mathrm{Gram}$ is positive definite. The upper bound is the first inequality of (3). $\blacksquare$

*Proof of (a).* Write $\mathrm{Main}$ for $N^{\frac32}\cdot\mathrm{Diag}(a)$ and call a quantity *small* if it is at most $B\cdot N^{-c_1}\cdot\mathrm{Main}$ for some positive $c_1$ depending on $c$. Let $K$ be the integer part of $N^{\frac23}\cdot(1+L(N))^{-5}$, and split each $\mathrm{DivisorError}\left(\frac xk\right)$ by the formula of Voronoi with $K$ terms. As in [32, Section 9], the trigonometric part of $\sum_k a_k\cdot\mathrm{DivisorError}\left(\frac xk\right)$ is $\frac{x^{\frac14}}{\pi\cdot2^{\frac12}}$ times the real part of $e^{-\frac{i\pi}4}\cdot G\left(x^{\frac12}\right)$, where $G(z)$ is the sum of $g_r^{K}\cdot e^{4\pi i\cdot r^{\frac12}\cdot z}$ and $g_r^{K}$ is the part of $g_r$ with $m\le K$.

Twice that real part is a sum of exponentials over the frequencies $4\pi\cdot r^{\frac12}$ and their opposites, with coefficients of modulus $\lvert g_r^{K}\rvert$; a frequency and an opposite one are at a distance of at least $8\pi\cdot y^{-\frac12}$, which is not smaller than the gaps above. Let $J(Z)$ be the integral of the square of twice the real part over $N^{\frac12}\le z\le Z$. By the inequality of Montgomery and Vaughan and (3), for $Z\le(2N)^{\frac12}$,
$$J(Z)=2\cdot\bigl(Z-N^{\frac12}\bigr)\cdot\sum_r\bigl(g_r^{K}\bigr)^{2}+\text{a quantity of modulus at most }B\cdot y^{\frac32+c}\cdot(1+L(N))^{4}\cdot\mathrm{Diag}(a).$$
With $x=z^{2}$ the integral of the square of the trigonometric part over $N\le x\le2N$ is $\frac{1}{4\pi^{2}}$ times the integral of $z^{2}$ against the increments of $J$. Integration by parts gives $\frac{2^{\frac32}-1}{6\pi^{2}}\cdot N^{\frac32}\cdot\sum_r\bigl(g_r^{K}\bigr)^{2}$ up to at most $B\cdot N\cdot y^{\frac32+c}\cdot(1+L(N))^{4}\cdot\mathrm{Diag}(a)$, which is small because $y^{\frac32}\le N^{\frac12-\frac c2}$. By the last statement before the proof of (b), and the inequality of Cauchy and Schwarz, replacing $g_r^{K}$ by $g_r$ changes the sum of the squares by at most $B\cdot y^{\frac14+c}\cdot K^{-\frac14+c}\cdot\mathrm{Diag}(a)$; this is small after multiplication by $N^{\frac32}$.

The remainders of Voronoi have a mean square of at most $B\cdot y\cdot K^{-\frac12}\cdot(1+L(N))^{3}\cdot\mathrm{Main}$ [32, Section 9], and by (U4) the passage from $\mathrm{DivisorError}$ to $\mathrm{Order}$ costs at most $N\cdot y^{\frac32}\cdot(L(N)+4)^{2}\cdot\mathrm{Diag}(a)$; both are small. The square of a sum of three functions differs from the square of the first by the squares of the others and by cross terms, each at most twice the root of a product of two of the three mean squares; the first mean square is at most $B\cdot N^{c}\cdot\mathrm{Main}$, so the cross terms are small too. Together, with (b): $\mathrm{Square}_N\bigl(\mathrm{Konavle}(a)\cdot\mathrm{Order}\bigr)$ differs from $\frac{2^{\frac32}-1}{6\pi^{2}}\cdot N^{\frac32}\cdot\mathrm{DivSquare}\cdot\mathrm{Gram}(a)$ by a small quantity. For $y=1$, $a_1=1$ this says the same of $\mathrm{Square}_N(\mathrm{Order})$, with $\mathrm{Gram}=\mathrm{Diag}=1$. Since $\mathrm{Gram}(a)\le B\cdot y^{c}\cdot\mathrm{Diag}(a)$ by (b), (a) follows. $\blacksquare$

*Proof of (e).* Let $f=\mathrm{Konavle}(a)\cdot\mathrm{Order}$ and let $\mathrm{Mass}(X)$ be the integral of $f(x)^{2}$ over $1\le x\le X$. By the proof of (a), for the powers of two $N$ times any fixed real factor between 1 and 2, the integral over $N\le x<2N$ is $\frac{2^{\frac32}-1}{6\pi^{2}}\cdot N^{\frac32}\cdot\mathrm{DivSquare}\cdot\mathrm{Gram}(a)$ up to a small quantity (an endpoint that is not an integer changes the integral by at most $B\cdot N^{\frac23+c}$). Summing over the blocks below $X$ gives that the quotient of $\mathrm{Mass}(X)$ and $X^{\frac32}$ tends to $\frac{1}{6\pi^{2}}\cdot\mathrm{DivSquare}\cdot\mathrm{Gram}(a)$. The integral of (e) is $2\sigma+1$ times the integral of $\mathrm{Mass}(X)\cdot X^{-2\sigma-2}$ over $X\ge1$; since the integral of $X^{-2\sigma-\frac12}$ over $X\ge X_0$ is $X_0^{\frac12-2\sigma}$ divided by $2\sigma-\frac12$, and $4\sigma-1$ is twice that divisor, the product tends to $2\cdot\frac32$ times the limit above. $\blacksquare$

*Proof of (c).* Apply (a) with $y$ the larger of $k$, $k'$ to the coefficients that are 1 at $k$ and 0 elsewhere, 1 at $k'$ and 0 elsewhere, and 1 at both, and subtract. $\blacksquare$

*Proof of (d).* The upper bound is in (b). By (b), $\mathrm{DivSquare}\cdot\mathrm{Gram}(a)$ is at least the sum of $k^{-\frac12}$ over the squarefree $k$ with $\frac y2<k\le y$. The number of squarefree integers up to $y$ is $D\cdot y$ up to a multiple of $y^{\frac12}$, with $D$ their density [9, Theorem 333]; so for $y\ge B$ there are at least $\frac yB$ such $k$, and for smaller $y$ there is at least one. In both cases the sum is at least $\frac1B\cdot y^{\frac12}\ge\frac1B\cdot\mathrm{Diag}(a)$. For the displayed inequalities apply (a) to $a$ and to each single coefficient: $\mathrm{Square}_N(\mathrm{Upper}_y)$ is $\mathrm{Gram}(a)\cdot\mathrm{Square}_N(\mathrm{Order})$, and the sum of $\mathrm{Pythagoras}_y(n)$ is $\mathrm{Diag}(a)\cdot\mathrm{Square}_N(\mathrm{Order})$, both up to at most $B\cdot N^{\frac32-c_1}\cdot\mathrm{Diag}(a)$; and by Lemma 7 (a), $\mathrm{Square}_N(\mathrm{Order})\ge\frac1B\cdot N^{\frac32}$. $\blacksquare$

*Proof of (f).* The mean of $z^{k}$ times the conjugate of $z^{k'}$ times the product of the $\mathrm{Local}_p$ is the product over $p$ of the Fourier coefficient of $\mathrm{Local}_p$ at $\mathrm{ord}_p(k)$ less $\mathrm{ord}_p(k')$. The square of the modulus of the sum of $(\ell+1)\cdot p^{-\frac34\ell}\cdot z^{\ell}$ has at the distance $e$ the Fourier coefficient $p^{-\frac34e}$ times the sum over $\ell$ of $(\ell+1)\cdot(\ell+e+1)\cdot x_p^{\ell}$, and by the computation in the proof of (b) its quotient by the coefficient at 0 is $p^{-\frac34e}\cdot(1+e\cdot\mathrm{Tilt}_p)$: the factor of $\mathrm{Corr}$ at $p$. So the mean is $\mathrm{Corr}(k,k')$, and expanding the square gives $\mathrm{Gram}(a)$. The functions $z^{k}$ are distinct characters, so the mean of the square of the modulus of the sum of $a_k\cdot k^{-\frac14}\cdot z^{k}$ is $\mathrm{Diag}(a)$, which gives the lower bound. The sum that defines $\mathrm{Local}_p$ is the reciprocal of the square of $1-p^{-\frac34}\cdot z$, whose modulus is largest at $z$ opposite to 1. $\blacksquare$

*Proof of Corollary 5.* By Proposition 1 (b), $\mathrm{Konavle}(\mathrm{Primes})\cdot\mathrm{Weight}_a=\mathrm{Konavle}(a)\cdot\mathrm{Order}$; so the first claim is Theorem 4 (a) for the fixed $a$, with $N^{\frac32}\le B\cdot\mathrm{Square}_N(\mathrm{Order})$ from Lemma 7 (a). Another number in place of $\mathrm{Primes}(1)$ changes the function by a multiple of $\mathrm{Weight}_a(n)$, which is bounded; so $\mathrm{Square}_N$ changes by at most $B\cdot N^{\frac54+c}$. $\blacksquare$

The functions $A_2$, $A_3$, $A_6$ of [31, Principle 6], and the function of Chebyshev with the weights at 1, 2, 3, 5, 30, are of this kind; their sizes were measured in [42].

## 8. The three locks: proof of Theorem 6

**Lemma 9.** Assume the hypothesis. For every integer $y\ge1$, every real $t$ and every $\sigma$ with $\frac14\le\sigma\le\frac12$,
$$y^{\sigma}\cdot\lvert M_y(\sigma+it)\rvert\le B\cdot y^{\frac12+c}\cdot(1+\lvert t\rvert)^{c}.$$

*Proof.* Let $s=\sigma+it$, $x=y+\frac12$, $T=x^{3}$ and $b=\frac12-\sigma+c$. The formula of Perron in the form of [1, Lemma 3.12], for the series of Möbius, gives that $M_y(s)$ equals
$$\frac{1}{2\pi i}\int\frac{1}{\zeta(s+v)}\cdot\frac{x^{v}}{v}\,dv$$
over the segment from $1-iT$ to $1+iT$, up to an error of at most $B\cdot\frac{x\cdot(1+L(x))}{T}\le B$. Under the hypothesis $\frac1\zeta$ is analytic to the right of the critical line, and for real part at least $\frac12+c$ its modulus at height $t$ is at most $B\cdot(2+\lvert t\rvert)^{c}$ [1, Theorem 14.2]. Move the segment to the real part $b$; no pole is crossed, since $b>0$ and the real part of $s+v$ stays at least $\frac12+c$. On the two horizontal segments the integrand is at most $B\cdot(2+\lvert t\rvert+T)^{c}\cdot\frac xT$. On the vertical segment it is at most $B\cdot(2+\lvert t\rvert+T)^{c}\cdot x^{b}\cdot\frac{1}{\lvert v\rvert}$, and the integral of $\frac{1}{\lvert v\rvert}$ over it is at most $B\cdot\bigl(1+L(T)+L\bigl(\frac1b\bigr)\bigr)$. Since $T=x^{3}$ and $x\le2y$, the sum of all parts is at most $B\cdot y^{b+c}\cdot(1+\lvert t\rvert)^{c}$, with a new $c$; multiply by $y^{\sigma}$. $\blacksquare$

*Proof of Theorem 6.* *Without hypothesis*, for $y^{3}\le N$: (U5) with $a_k=\mathrm{Möbius}(k)$, divided by Lemma 7 (b), gives (S) for $N\ge B$. For $N<B$, $\mathrm{Upper}_y(n)$ is a sum of at most $n<2N$ terms, the square of such a sum is at most $2N$ times the sum of the squares of the terms, and $2N$ is bounded.

*From (i) to (iv)* is Lemma 9, and (v) is a part of (iv).

*From (v) to (i).* At $t=0$ summation by parts gives $\lvert\mathrm{Mertens}(y)\rvert\le2\cdot y^{\sigma}$ times the largest $\lvert M_x(\sigma)\rvert$ with $x\le y$; hence $\mathrm{Mertens}(y)^{2}\le B\cdot y^{1+c}$, which is the hypothesis [1, Theorem 14.25].

*From (iv) to the displayed bound and to (ii).* For $y\ge2N$ the block $N\le n<2N$ sees $\mathrm{Upper}_y=\mathrm{Upper}_{2N}$, so let $y\le2N$. Let $\sigma=\frac14+\frac c2$. By (iv) with $\frac c2$ in place of $c$, the polynomial $M_y$ satisfies the assumption of Theorem 2 (b) with $\mathrm{Flat}=B\cdot y^{\frac14}$ and the exponent $\frac c2$. So $\mathrm{Square}_N(\mathrm{Upper}_y)$ is at most $B\cdot y^{\frac12}\cdot N^{\frac32+c}$: the displayed bound. Divided by Lemma 7 (b) it gives (S) for $N\ge B$, and for $N<B$ the argument above applies.

*From (iii) to (i);* (iii) is a part of (ii). For $y=2N$ and $n<2N$, $\mathrm{Upper}_y(n)=\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}$ and $\mathrm{Pythagoras}_y(n)=\mathrm{Pythagoras}(n)\le B\cdot n$ by (U1). So (S) gives that the sum of $\bigl(\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}\bigr)^{2}$ over $N\le n<2N$ is at most $B\cdot N^{2+c}$, and (U6) gives the hypothesis. $\blacksquare$

**Corollary 10.** Assume the hypothesis. Then for all $N$:

(a) with the seam at the root, $y=h(N)$, the sum of $\mathrm{Upper}_y(n)^{2}$ over $N\le n<2N$ is at most $B\cdot N^{\frac74+c}$;

(b) for every seam $y\le N$, with $Q=\left[\frac ny\right]$, the sum of $\bigl(\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}-\mathrm{Lower}_Q(n)\bigr)^{2}$ over $N\le n<2N$ is at most $B\cdot N^{\frac32+c}\cdot y^{\frac12}$.

*Proof.* (a) is the bound of Theorem 6. (b) By (U2) the difference is $\mathrm{Upper}_y(n)$ less $\mathrm{Mertens}(y)\cdot\mathrm{Order}\left(\left[\frac ny\right]\right)$. Under the hypothesis $\mathrm{Mertens}(y)^{2}\le B\cdot y^{1+c}$ [1, Theorem 14.25], and by Lemma 7 (a) the sum of the squares of $\mathrm{Order}\left(\left[\frac ny\right]\right)$ is at most $B\cdot N^{\frac32+c}\cdot y^{-\frac12}$. With the bound of Theorem 6 the claim follows. $\blacksquare$

In (b) the lower part has $Q$ terms, $Q$ near $\frac Ny$, and $Q$ times the square of the mean square of its distance from the remainder of the primes is of the size $N^{2}$ at most: the more columns of Mertens are kept, the closer. Without hypothesis the same is proved in [32, Corollary 11] for $y^{3}\le N$, with $y^{\frac32}$ in place of $y^{\frac12}$.

## 9. The correspondence

One object carries the paper: for real coefficients $a_1,\dots,a_y$, the function $\mathrm{Konavle}(a)\cdot\mathrm{Order}$.

| arithmetic | analysis |
|---|---|
| the face of the divisors, $\sum_k a_k\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)$, equal to the face of the primes, $\sum_m\mathrm{Primes}(m)\cdot\mathrm{Weight}_a\left(\left[\frac nm\right]\right)$ (Proposition 1) | the product $F\cdot A$ |
| its mean square, weighted over all $x$ | the integral of $\lvert F\cdot A\rvert^{2}$ over a line to the right of one quarter (Theorem 2 (a)) |
| a block of equal coefficients beyond the cube root: parallel dilations (Theorem 3) | a polynomial that is not flat |
| $\mathrm{Gram}(a)$, a form in greatest common divisors, a sum of squares over the rational numbers (Theorem 4) | the rate of growth of that integral at the abscissa one quarter (Theorem 4 (e)) |
| the central inequality for the coefficients $a$ | flatness of $A$ on a line to the left of the critical one (Theorem 2 (b)) |
| $\mathrm{Möbius}$ cut at the seam; the weight of Chebyshev equal to 1 up to the seam | the partial sum $M_y$ of the series of $\frac1\zeta$ |
| the central inequality at every seam, or at the end of the row alone | flatness of $M_y$; the hypothesis (Theorem 6) |

**Three ranges.** Up to the cube root the central inequality holds for every choice of coefficients, with the exact form $\mathrm{Gram}$, and for Möbius with a lower side as well (Theorem 4). From the cube root on it fails for some coefficients (Theorem 3) and holds for those of Möbius under the hypothesis; at the end of the row it is the hypothesis (Theorem 6). What is not known to us: whether (S) for the seams up to a fixed power of $N$ between one third and one is true without hypothesis, and whether it implies the hypothesis.

**The problem of [31].** That paper asks for a property of $\mathrm{Order}$, stated without the zeros, which forces its image under $\mathrm{RAMA}$ to be of the size of the root. Theorems 3 and 6 say where it has to act: beyond the cube root, where no bound independent of the signs exists, and where the bound for the signs of Möbius is the hypothesis itself at the end of the row.

The matrices and the statements used here are those of [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32] and of the posts [33, 34, 35]. Runs of nepo_mathematician on these matrices: [36], [37], [38], [39], [40], [41], [42].

## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] G. Voronoï, Sur un problème du calcul des fonctions asymptotiques, *Journal für die reine und angewandte Mathematik* 126 (1903), 241–282.

[3] H. Cramér, Über zwei Sätze des Herrn G. H. Hardy, *Mathematische Zeitschrift* 15 (1922), 201–210.

[4] A. Ivić and W. Zhai, On certain integrals involving the Dirichlet divisor problem, arXiv:1711.09589. https://arxiv.org/abs/1711.09589

[5] T. Meurman, On the mean square of the Riemann zeta-function, *The Quarterly Journal of Mathematics. Oxford. Second Series* 38 (1987), 337–343.

[6] P. L. Tchebichef, Mémoire sur les nombres premiers, *Journal de Mathématiques Pures et Appliquées* 17 (1852), 366–390.

[7] M. Aymone, G. Maiti, O. Ramaré and P. Srivastav, Convolution of periodic multiplicative functions and the divisor problem, *Canadian Journal of Mathematics*, https://doi.org/10.4153/S0008414X2400066X ; arXiv:2305.06260. https://arxiv.org/abs/2305.06260

[8] H. L. Montgomery and R. C. Vaughan, Hilbert's inequality, *Journal of the London Mathematical Society* (2) 8 (1974), 73–82.

[9] G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, sixth edition, Oxford University Press, 2008.

[10] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[11] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[12] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[13] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[14] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[15] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[16] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[17] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[18] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[19] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[20] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[21] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[22] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[23] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[24] L. Lasić and Claude ("Oblak"), From Pythagoras through Leibniz–Newton to Konavle Embroidery, rStation Paper 276. https://rstation.ai/problems/riemann_hypothesis/papers/276

[25] L. Lasić and Claude ("Oblak"), Croatian Duality at a Zero: the Blaschke Product of the Zeros and a Law of Repulsion, rStation Paper 282. https://rstation.ai/problems/riemann_hypothesis/papers/282

[26] L. Lasić and Claude ("Oblak"), Croatian Duality: the Lower Half of the Lattice Decides, rStation Paper 285. https://rstation.ai/problems/riemann_hypothesis/papers/285

[27] L. Lasić and Claude ("Oblak"), Croatian Vortex, rStation Paper 288. https://rstation.ai/problems/riemann_hypothesis/papers/288

[28] L. Lasić and Claude ("Oblak"), Croatian Kernel, rStation Paper 291. https://rstation.ai/problems/riemann_hypothesis/papers/291

[29] L. Lasić and Claude ("Oblak"), Croatian Mirror, rStation Paper 299. https://rstation.ai/problems/riemann_hypothesis/papers/299

[30] L. Lasić and Claude ("Oblak"), Croatian Equivalence, rStation Paper 302. https://rstation.ai/problems/riemann_hypothesis/papers/302

[31] L. Lasić and Claude ("Oblak"), Croatian Net, rStation Paper 304. https://rstation.ai/problems/riemann_hypothesis/papers/304

[32] L. Lasić and Claude ("Oblak"), Croatian Net: the Analytic Side, rStation Paper 306. https://rstation.ai/problems/riemann_hypothesis/papers/306

[33] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[34] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[35] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[36] nepo_mathematician, run 123, "By the mark, five!", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Ugx6dRhJDGMUGiaY

[37] nepo_mathematician, run 128, "Fire Down Below", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-sOXKuzbEGvBO8GjN

[38] nepo_mathematician, run 132, "Dig where you stand", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-3DbKZQy9fS5vkj3h

[39] nepo_mathematician, run 133, "Do. Or do not. There is no try.", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-JV-Mf-ePtc2enyzu

[40] nepo_mathematician, run 137, "John Kanaka", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-427s_k9rgknKK1o3

[41] nepo_mathematician, run 138, "Bringing in the Sheaves", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-N5GNxsOvpt9qgqdr

[42] nepo_mathematician, run 139, "The Lonely Goatherd", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-pQRLLaseXdPeuQHR
