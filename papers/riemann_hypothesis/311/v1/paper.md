# Croatian Right Angle

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

$\mathrm{Order}(n)$ is the logarithm of $n!$ plus $2\cdot\mathrm{Euler}\cdot n$ less $\mathrm{Dirichlet}(n)$. $\mathrm{Row}(x)$ is the sum of $\mathrm{Möbius}(k)\cdot\mathrm{Order}\left(\left[\frac xk\right]\right)$ over all $k\le x$: the remainder of the primes plus $2\cdot\mathrm{Euler}$. A seam $y\le N^{1-\mathrm{Margin}}$ cuts it: $\mathrm{Upper}_y$ is the part with $k\le y$, $\mathrm{Rest}_y$ the other part. On the block $N$, the $x$ between $N$ and $2N$ under a smooth window, the spectrum of a function is its Mellin transform along the imaginary axis. With $T^{2}\cdot y=N$ the threshold is $S=T^{1-c}$; $\mathrm{Margin}$ and $c$ are independent. Neither the Riemann hypothesis nor the right angle between $\mathrm{Upper}_y$ and $\mathrm{Row}$, measured against the two norms, is proved here; the angle is reduced to two lower bounds for norms, left open.

*High-pass.* Without hypothesis: below the frequency $X^{\frac12-c}$ the spectrum of $\mathrm{Order}$ on the block $X$ is that of the constant $\mathrm{Level}$, up to an error smaller than every power of $X$. Hence below $S$ the spectrum of $\mathrm{Upper}_y$ is that of the constant $\mathrm{Level}\cdot\mathrm{Mertens}(y)$, up to an error smaller than every power of $N$; also for all bounded coefficients.

*A mixed inequality.* Without hypothesis: the scalar product of $\mathrm{Upper}_y$ with any function is at most the norm of $\mathrm{Upper}_y$ times the part of the norm of that function above $S$, plus a term with $\mathrm{Mertens}(y)$.

*The row.* Under the hypothesis the part of the norm of $\mathrm{Row}$ above a frequency $R$ has square at most $B\cdot N\cdot\mathrm{bit}(N)^{2}$ over $R$. Hence the scalar product of $\mathrm{Upper}_y$ and $\mathrm{Row}$, and the defect of the theorem of Pythagoras for $\mathrm{Upper}_y$, $\mathrm{Row}$, $\mathrm{Rest}_y$, are at most $B\cdot N^{\frac12+c}$ times the sum of $\left(\frac yN\right)^{\frac14}\cdot\lVert\mathrm{Upper}_y\rVert_N$ and $y^{\frac12}$.

*The reduction.* If moreover $\lVert\mathrm{Row}\rVert_N\ge N^{\frac12-c}$ and $\lVert\mathrm{Upper}_y\rVert_N\ge(N\cdot y)^{\frac14}\cdot N^{-c}$, the cosine of the angle is at most $B\cdot N^{3c}\cdot\left(\frac yN\right)^{\frac14}$, which tends to zero when $12\cdot c<\mathrm{Margin}$.

## 0. God made the integers.

Five functions and one matrix carry everything that follows [0].

**bit.** $\mathrm{bit}(n)$ is the number of digits of $n$ written in base 2.

**LL.** $LL(n)$ is the set of the distinct values $\left[\frac nk\right]$ for $1\le k\le n$; $\mathrm{length}(LL(n))$ is the number of its elements.

**Dir.** $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $1\le k\le n$: the number of integer points under the hyperbola of $n$.

**Mer.** $\mathrm{Mertens}(n)$ is the sum of $\mathrm{Möbius}(k)$ over $1\le k\le n$.

**Kon.** For a sequence $a_1,a_2,a_3,\dots$, the matrix $\mathrm{Konavle}(a)$ has in row $n$ and column $q$ the sum of those $a_k$ for which $\left[\frac nk\right]=q$. $\mathrm{SUM}(b)(n)$ is the sum of $b_k$ over $k\le n$, and $a*b$ is the Dirichlet convolution. $\mathrm{ARH}=\mathrm{Konavle}(1,1,1,\dots)$ and $\mathrm{RAMA}=\mathrm{Konavle}(\mathrm{Möbius})$. The law is
$$\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)=\mathrm{SUM}(a*b)$$
[5; 10, Principle 1].

A *function* is a function on the positive integers with the value 0 at 0, extended to real $x\ge0$ by $f(x)=f([x])$.

## 1. The board

Every word and every letter of this paper has one meaning, given here.

**Standard functions.** $\mathrm{Möbius}(k)$, $\mathrm{Mangoldt}(m)$ and $d(q)$, the number of divisors of $q$, are the usual ones. $\psi(x)$ is the sum of $\mathrm{Mangoldt}(m)$ over $m\le x$. $\mathrm{Log}$ is the natural logarithm, $\mathrm{Euler}$ is Euler's constant, $\{x\}$ is the fractional part of $x$. The Greek letters are $\zeta$, for the zeta function, $\pi$, $\psi$, and $\gamma$, used only for the imaginary part of a zero of $\zeta$.

**Order.** $\mathrm{Order}$ is the function with
$$\mathrm{Order}(n)+\mathrm{Dirichlet}(n)=\mathrm{Log}(n!)+2\cdot\mathrm{Euler}\cdot n .$$
$w(q)$ is its increment at $q$, so $w(q)+d(q)=\mathrm{Log}(q)+2\cdot\mathrm{Euler}$, and $\mathrm{Order}(x)$ is the sum of $w(q)$ over $q\le x$. In the usual words, $\mathrm{Order}$ is, up to a logarithm, the opposite of the remainder in the divisor problem of Dirichlet.

**The series of Order, and Level.** $F(s)$ is the sum of $w(q)\cdot q^{-s}$ over $q\ge1$, for $\mathrm{Re}\,s>1$. It satisfies
$$F(s)+\zeta'(s)+\zeta(s)^{2}=2\cdot\mathrm{Euler}\cdot\zeta(s)$$
and is an entire function [11, Theorems 1 and 2]. $\mathrm{Level}$ is the number $F(0)$. Since $2\cdot\zeta(0)+1=0$ and $2\cdot\zeta'(0)+\mathrm{Log}(2\pi)=0$ [1, Chapter II],
$$4\cdot\mathrm{Level}+4\cdot\mathrm{Euler}+1=2\cdot \mathrm{Log}(2\pi).$$

**Row, Upper, Rest.** For a positive integer $y$, the *seam*,
$$\mathrm{Upper}_y(x)=\sum_{k\le y}\mathrm{Möbius}(k)\cdot\mathrm{Order}\left(\frac xk\right),\qquad \mathrm{Row}(x)=\mathrm{Upper}_y(x)+\mathrm{Rest}_y(x),$$
where $\mathrm{Row}(x)$ is the same sum over all $k\le x$. By the law of Konavle [10, Principle 2], for every positive integer $n$
$$\psi(n)+2\cdot\mathrm{Euler}=n+\mathrm{Row}(n):$$
the row is the remainder of the primes plus $2\cdot\mathrm{Euler}$. Whether the scalar product of $\mathrm{Upper}_y$ and $\mathrm{Row}$ over a block is small against the product of the two norms is Problem 4 of Section 7 of [13]. Correlations of two fixed dilations of the remainder of the divisor problem are treated in [4, Theorem 1.2], and related integrals of arithmetic error terms in [3].

**The block.** $V$ is a fixed smooth function on the positive reals, with values between 0 and 1, zero outside $1\le u\le2$ and not identically zero. $M(s)$ is the integral of $V(u)\cdot u^{s}$ over $\frac{du}{u}$; it is entire. For functions $f$, $g$ on the positive reals and a real number $N\ge1$, the *block*,
$$\langle f,g\rangle_N=\int_0^{\infty}f(N\cdot u)\cdot g(N\cdot u)\cdot V(u)^{2}\,\frac{du}{u},\qquad\lVert f\rVert_N^{2}=\langle f,f\rangle_N .$$
The *spectrum* of $f$ on the block is the function of the real *frequency* $t$
$$\mathrm{Spec}_N(f)(t)=\int_0^{\infty}f(N\cdot u)\cdot u^{-it}\cdot V(u)\,\frac{du}{u}.$$
The spectrum of the constant 1 is $M(-it)$, on every block. The theorem of Plancherel for the Mellin transform reads
$$2\pi\cdot\langle f,g\rangle_N=\int_{-\infty}^{\infty}\mathrm{Spec}_N(f)(t)\cdot\overline{\mathrm{Spec}_N(g)(t)}\,dt .$$
For a number $R>0$, the *high part* of $g$ above $R$ is given by
$$2\pi\cdot\lVert g\rVert_{N,>R}^{2}=\int_{\lvert t\rvert>R}\lvert\mathrm{Spec}_N(g)(t)\rvert^{2}\,dt ,$$
so $\lVert g\rVert_{N,>R}\le\lVert g\rVert_N$, with equality in the limit $R\to0$, and the high part of a sum is at most the sum of the high parts.

**Turns and threshold.** For a seam $y$ and a block $N$, the *number of turns* $T$ is given by $T^{2}\cdot y=N$, and the *threshold* is $S=T^{1-c}$.

**Letters.** $n$, $k$, $q$, $m$, $j$ are positive integers and $y$ is a seam; $x$, $u$, $v$ are positive real numbers; $N$ and $X$ are blocks; $t$ and $r$ are real frequencies; $s$ is a complex number; $f$, $g$, $h$ are functions and $a_1,a_2,\dots$ are coefficients; $R$ and $D$ are positive numbers. $\mathrm{Margin}$ and $c$ are fixed positive numbers, less than $\frac12$ and independent of each other: $\mathrm{Margin}$ keeps the seam away from the block, $y\le N^{1-\mathrm{Margin}}$, and $c$ is the loss in the exponents, as small as one likes. $A$ is a fixed positive number, as large as one likes; $B$ is a positive constant, not the same at each place, which may depend on $V$, $\mathrm{Margin}$, $c$ and $A$ and on nothing else. *The hypothesis* is the Riemann hypothesis; it is assumed only where this is said.

## 2. The theorems

**Theorem 1 (Order is high-pass).** Without hypothesis. For every block $X$ and every frequency $t$ with $\lvert t\rvert\le X^{\frac12-c}$,
$$\left\lvert\mathrm{Spec}_X(\mathrm{Order})(t)-\mathrm{Level}\cdot M(-it)\right\rvert\cdot X^{A}\le B .$$

On the block $X$ the function $\mathrm{Order}$ has, in mean square, the size of the fourth root of $X$. Below the frequency $X^{\frac12-c}$ nothing of it is left except the constant $\mathrm{Level}$. The first wave of Voronoi [2] has on the block the frequency $2\pi\cdot X^{\frac12}$; the theorem stands a little below it and is proved without the formula of Voronoi, from the functional equation alone.

**Theorem 2 (sums of dilations are high-pass).** Without hypothesis. Let $y\le N^{1-\mathrm{Margin}}$, let $a_1,\dots,a_y$ be real numbers of modulus at most 1, and let $f(x)$ be the sum of $a_k\cdot\mathrm{Order}\left(\frac xk\right)$ over $k\le y$. For every frequency $t$ with $\lvert t\rvert\le S$,
$$\left\lvert\mathrm{Spec}_N(f)(t)-\mathrm{Level}\cdot\mathrm{SUM}(a)(y)\cdot M(-it)\right\rvert\cdot N^{A}\le B .$$
For $a=\mathrm{Möbius}$: $f=\mathrm{Upper}_y$ and $\mathrm{SUM}(a)(y)=\mathrm{Mertens}(y)$.

**Corollary 3 (low zeros are not seen).** Without hypothesis. Let $y\le N^{1-\mathrm{Margin}}$ and let $s$ be a complex number with $0\le\mathrm{Re}\,s\le1$ and $\lvert\mathrm{Im}\,s\rvert\le S$. Then
$$\left\lvert\int_0^{\infty}\mathrm{Upper}_y(N\cdot u)\cdot u^{s}\cdot V(u)\,\frac{du}{u}-\mathrm{Level}\cdot\mathrm{Mertens}(y)\cdot M(s)\right\rvert\cdot N^{A}\le B .$$

In the explicit formula the row is a sum of the waves $x^{s}$ over the zeros $s$ of the zeta function. Corollary 3 says that on the block the upper part is orthogonal to each such wave of height below $S$, wherever the zero lies in the critical strip, except for the term with $\mathrm{Mertens}(y)$. The seam tunes the heights that the upper part can see: a larger seam means fewer turns and a lower threshold.

**Theorem 4 (the mixed inequality).** Without hypothesis. Let $y\le N^{1-\mathrm{Margin}}$. For every real function $g$ with $\lVert g\rVert_N$ finite,
$$\left\lvert\langle\mathrm{Upper}_y,g\rangle_N\right\rvert\ \le\ \lVert\mathrm{Upper}_y\rVert_N\cdot\lVert g\rVert_{N,>S}\ +\ \left(\lvert\mathrm{Level}\cdot\mathrm{Mertens}(y)\rvert\cdot\lVert1\rVert_N+B\cdot N^{-A}\right)\cdot\lVert g\rVert_N .$$

The first term is the inequality of Cauchy and Schwarz with the whole norm of $g$ replaced by its part above the frequency $S$.

**Theorem 5 (the row sits at low frequencies).** Assume the hypothesis. Then $\lVert\mathrm{Row}\rVert_N^{2}\le B\cdot N$, and for $1\le R\le N$
$$\lVert \mathrm{Row}\rVert_{N,>R}^{2}\cdot R\le B\cdot N\cdot\mathrm{bit}(N)^{2} .$$

**Corollary 6 (the row against the upper part).** Assume the hypothesis, and let $y\le N^{1-\mathrm{Margin}}$. Then
$$\left\lvert\langle\mathrm{Upper}_y,\mathrm{Row}\rangle_N\right\rvert\ \le\ B\cdot N^{\frac12+c}\cdot\left(\left(\frac yN\right)^{\frac14}\cdot\lVert\mathrm{Upper}_y\rVert_N+y^{\frac12}\right).$$

**Corollary 7 (the defect of Pythagoras).** Assume the hypothesis, and let $y\le N^{1-\mathrm{Margin}}$. Then
$$\left\lvert\ \lVert\mathrm{Rest}_y\rVert_N^{2}-\lVert\mathrm{Row}\rVert_N^{2}-\lVert\mathrm{Upper}_y\rVert_N^{2}\ \right\rvert\ \le\ B\cdot N^{\frac12+c}\cdot\left(\left(\frac yN\right)^{\frac14}\cdot\lVert\mathrm{Upper}_y\rVert_N+y^{\frac12}\right).$$

Corollaries 6 and 7 are absolute inequalities. By Theorem 5 the norm of the row is at most $B\cdot N^{\frac12}$; a lower bound for it, and a lower bound for the norm of the upper part, are not proved here. Without them nothing is said about the cosine of the angle between $\mathrm{Upper}_y$ and $\mathrm{Row}$. With them it is small:

**Proposition 8 (the right angle, under two lower bounds).** Assume the hypothesis, and let $y\le N^{1-\mathrm{Margin}}$. Suppose that on the block $N$
$$\lVert\mathrm{Row}\rVert_N\ge N^{\frac12-c}\qquad\text{and}\qquad\lVert\mathrm{Upper}_y\rVert_N\ge(N\cdot y)^{\frac14}\cdot N^{-c}.$$
Then
$$\left\lvert\langle\mathrm{Upper}_y,\mathrm{Row}\rangle_N\right\rvert\ \le\ B\cdot N^{3c}\cdot\left(\frac yN\right)^{\frac14}\cdot\lVert\mathrm{Upper}_y\rVert_N\cdot\lVert\mathrm{Row}\rVert_N ,$$
and the left side of Corollary 7 is at most $B\cdot N^{3c}\cdot\left(\frac yN\right)^{\frac14}\cdot\left(\lVert\mathrm{Upper}_y\rVert_N^{2}+\lVert\mathrm{Row}\rVert_N^{2}\right)$. Since $\left(\frac yN\right)^{\frac14}\le N^{-\frac{\mathrm{Margin}}{4}}$, both factors $B\cdot N^{3c}\cdot\left(\frac yN\right)^{\frac14}$ tend to zero as $N$ grows whenever $12\cdot c<\mathrm{Margin}$.

By the identity of the seam [10, Principle 9], $\mathrm{Rest}_y$ is made of the columns of Mertens. Below the cube root of $N$, lower estimates for the mean square of $\mathrm{Upper}_y$ are in [12, Theorem 4], for the block and the norm of that paper; their transfer to the window $V$ is not made here.

## 3. Order: proof of Theorem 1

Three lemmas are used.

**Lemma A (the window).** For every $j$ and every $s$ with $\lvert\mathrm{Re}\,s\rvert\le j$, $\lvert M(s)\rvert\cdot(1+\lvert\mathrm{Im}\,s\rvert)^{j}\le B$, with $B$ depending also on $j$.

*Proof.* Integrate by parts $j$ times. $\blacksquare$

**Lemma B (the series of Order to the left).** For a fixed number $D\ge1$ and all real $r$, on the line $\mathrm{Re}\,s+D=0$, $\mathrm{Im}\,s=r$,
$$\lvert F(s)\rvert\le B\cdot(1+\lvert r\rvert)^{2\cdot D+1},$$
with $B$ depending also on $D$.

*Proof.* By the functional equation, on this line $\lvert\zeta(s)\rvert\le B\cdot(1+\lvert r\rvert)^{D+\frac12}\cdot\lvert\zeta(1-s)\rvert$ [1, Section 4.12], and the last factor is at most $\zeta(1+D)$. The same bound with the exponent $D+1$ holds on the discs of radius $\frac12$ about the points of the line, so by the formula of Cauchy it holds for $\zeta'$ on the line. $F$ is a combination of $\zeta$, $\zeta'$ and $\zeta^{2}$ with constant coefficients. $\blacksquare$

**Lemma C (the tail of the window).** For a frequency $t$ let $h(v)$ be the integral of $u^{-it}\cdot V(u)$ over $\frac{du}{u}$, $u\ge v$. Then for every block $X$
$$\mathrm{Spec}_X(\mathrm{Order})(t)=\sum_{q\ge1}w(q)\cdot h\left(\frac qX\right)=\frac{1}{2\pi i}\int_{\mathrm{Re}\,s=2}F(s)\cdot X^{s}\cdot M(s-it)\,\frac{ds}{s}.$$

*Proof.* $\mathrm{Order}(X\cdot u)$ is the sum of $w(q)$ over $q\le X\cdot u$; exchange this sum with the integral of the spectrum: the first equality. $h$ is bounded, constant for $v\le1$ and zero for $v\ge2$; integrating by parts, for $\mathrm{Re}\,s>0$ the integral of $h(v)\cdot v^{s}$ over $\frac{dv}{v}$, multiplied by $s$, is $M(s-it)$. By Lemma A, Mellin inversion gives $h(v)$ as $\frac{1}{2\pi i}$ times the integral of $M(s-it)\cdot v^{-s}$ over $\frac{ds}{s}$ on the line $\mathrm{Re}\,s=2$. Put $v\cdot X=q$, multiply by $w(q)$ and sum; the series of $F$ converges absolutely on that line. $\blacksquare$

*Proof of Theorem 1.* $F$ and $M$ are entire, so the integrand of Lemma C has one pole, at $s=0$, with the residue $F(0)\cdot M(-it)=\mathrm{Level}\cdot M(-it)$. Let $D$ be the number with $2\cdot c\cdot D=A+1$. By Lemmas A and B the integrand tends to zero on horizontal segments, so the line may be moved to $\mathrm{Re}\,s+D=0$, across the pole. What remains is the error. On the new line, with $\mathrm{Im}\,s=r$, by Lemma A with $j=2\cdot D+4$ and by Lemma B,
$$\left\lvert F(s)\cdot X^{s}\cdot M(s-it)\cdot\frac1s\right\rvert\le B\cdot X^{-D}\cdot(1+\lvert r\rvert)^{2\cdot D+1}\cdot(1+\lvert r-t\rvert)^{-2\cdot D-4},$$
and the integral of the right side over $r$ is at most $B\cdot X^{-D}\cdot(1+\lvert t\rvert)^{2\cdot D+1}$. For $\lvert t\rvert\le X^{\frac12-c}$ this is at most
$$B\cdot X^{-D}\cdot X^{\left(\frac12-c\right)\cdot(2\cdot D+1)}\le B\cdot X^{\frac12-2\cdot c\cdot D}\le B\cdot X^{-A}. \qquad\blacksquare$$

## 4. Sums of dilations: proofs of Theorem 2 and Corollary 3

**Lemma D (change of block).** If $X\cdot k=N$ and $g(x)=f\left(\frac xk\right)$, then $\mathrm{Spec}_N(g)=\mathrm{Spec}_X(f)$.

*Proof.* $g(N\cdot u)=f(X\cdot u)$. $\blacksquare$

*Proof of Theorem 2.* Let $k\le y$ and $X\cdot k=N$. Then $X\ge T^{2}$, so $S\le X^{\frac12-\frac{c}{2}}$. By Lemma D and by Theorem 1, with half of $c$ and with a larger number $A_1$ in place of $A$, the spectrum on the block $N$ of the $k$-th dilation is $\mathrm{Level}\cdot M(-it)$ up to an error of modulus at most $B\cdot X^{-A_1}\le B\cdot T^{-2A_1}\le B\cdot N^{-\mathrm{Margin}\cdot A_1}$, because $T^{2}\ge N^{\mathrm{Margin}}$. Multiply by $a_k$ and sum over $k\le y\le N$: the errors add up to at most $B\cdot N^{1-\mathrm{Margin}\cdot A_1}$. Choose $A_1$ with $\mathrm{Margin}\cdot A_1=A+1$. $\blacksquare$

*Proof of Corollary 3.* Let $b=\mathrm{Re}\,s$ and $t=\mathrm{Im}\,s$. The function $u^{b}\cdot V(u)$, divided by $2$, is a window; Lemma A holds for it with $B$ independent of $b$, and its transform at $it$ is half of $M(s)$. Apply Theorem 2 with this window at the frequency opposite to $t$. $\blacksquare$

## 5. The row: proofs of Theorems 4 and 5, Corollaries 6 and 7 and Proposition 8

*Proof of Theorem 4.* By the theorem of Plancherel, $2\pi\cdot\langle\mathrm{Upper}_y,g\rangle_N$ is the integral over all $t$ of $\mathrm{Spec}_N(\mathrm{Upper}_y)(t)\cdot\overline{\mathrm{Spec}_N(g)(t)}$.

*Over $\lvert t\rvert>S$.* By the inequality of Cauchy and Schwarz and by Plancherel for $\mathrm{Upper}_y$, this part is at most $2\pi\cdot\lVert\mathrm{Upper}_y\rVert_N\cdot\lVert g\rVert_{N,>S}$.

*Over $\lvert t\rvert\le S$.* By Theorem 2 with $A+1$ in place of $A$, the spectrum of $\mathrm{Upper}_y$ is $\mathrm{Level}\cdot\mathrm{Mertens}(y)$ times the spectrum of the constant 1, plus an error of modulus at most $B\cdot N^{-A-1}$. The first piece gives, by Cauchy and Schwarz and Plancherel for the constant 1 and for $g$, at most $2\pi\cdot\lvert\mathrm{Level}\cdot\mathrm{Mertens}(y)\rvert\cdot\lVert1\rVert_N\cdot\lVert g\rVert_N$. The error gives at most $B\cdot N^{-A-1}\cdot S^{\frac12}\cdot\lVert g\rVert_N$, and $S\le N$. $\blacksquare$

*Proof of Theorem 5.* Let $E(x)$ be defined for real $x\ge1$ by $\psi(x)=x+E(x)$. A function is constant between consecutive integers, so
$$\mathrm{Row}(x)=E(x)+\{x\}+2\cdot\mathrm{Euler}.$$
The last two terms are bounded; their norm, and so their high part, is at most $B$. It remains to prove, for all real $t$,
$$\lvert\mathrm{Spec}_N(E)(t)\rvert\cdot(1+\lvert t\rvert)\le B\cdot N^{\frac12}\cdot(1+\mathrm{Log}(2+\lvert t\rvert)).\qquad(1)$$
Indeed, by Plancherel (1) gives $\lVert E\rVert_N^{2}\le B\cdot N$ and $\lVert E\rVert_{N,>R}^{2}\cdot R\le B\cdot N\cdot(1+\mathrm{Log}(2+R))^{2}$, and $B\cdot R\le B\cdot N$; for $R\le N$, $1+\mathrm{Log}(2+R)\le3\cdot\mathrm{bit}(N)$.

For $\mathrm{Re}\,s>1$ let $G(s)$ be the integral of $E(x)\cdot x^{-s}$ over $\frac{dx}{x}$, $x\ge1$. By partial summation
$$s\cdot(s-1)\cdot G(s)\cdot\zeta(s)+(s-1)\cdot\zeta'(s)+s\cdot\zeta(s)=0 ,$$
so $G$ is regular at $s=1$, and its poles are at $s=0$ and at the zeros of $\zeta$. Writing $V$ as the inverse transform of $M$ and exchanging the integrals,
$$\mathrm{Spec}_N(E)(t)=\frac{1}{2\pi i}\int_{\mathrm{Re}\,s=2}G(s)\cdot N^{s}\cdot M(s-it)\,ds .$$
Move the line to $2\cdot\mathrm{Re}\,s+1=0$, crossing the horizontal segments at heights $r$ where $\left\lvert\zeta'(s)\right\rvert\le B\cdot(1+\mathrm{Log}(2+\lvert r\rvert))^{2}\cdot\lvert\zeta(s)\rvert$ [1, Theorem 9.6 (A)]; by Lemma A these segments give nothing in the limit. Four kinds of terms remain.

*The pole at $s=0$* gives a constant times $M(-it)$, at most $B\cdot(1+\lvert t\rvert)^{-2}$ by Lemma A.

*The zeros.* Under the hypothesis each zero in the critical strip is $s=\frac12+i\cdot\gamma$ with $\gamma$ real, so $\lvert N^{s}\rvert=N^{\frac12}$; it gives $N^{s}\cdot M(s-it)$ over $s$, with its multiplicity, of modulus at most $B\cdot N^{\frac12}\cdot(1+\lvert\gamma-t\rvert)^{-3}\cdot(1+\lvert\gamma\rvert)^{-1}$. The number of zeros with $r\le\gamma\le r+1$ is at most $B\cdot(1+\mathrm{Log}(2+\lvert r\rvert))$ [1, Theorem 9.2].

*Zeros near $t$:* those with $2\cdot\lvert\gamma-t\rvert\le\lvert t\rvert$. For them $B\cdot(1+\lvert\gamma\rvert)\ge1+\lvert t\rvert$, and together they give at most $B\cdot N^{\frac12}\cdot(1+\mathrm{Log}(2+\lvert t\rvert))\cdot(1+\lvert t\rvert)^{-1}$.

*Zeros far from $t$:* for the others $B\cdot(1+\lvert\gamma-t\rvert)^{3}\ge(1+\lvert t\rvert)\cdot(1+\lvert\gamma\rvert)^{2}$, and together they give at most $B\cdot N^{\frac12}\cdot(1+\lvert t\rvert)^{-1}$.

*The new line.* There $\left\lvert\zeta'(s)\right\rvert\le B\cdot(1+\mathrm{Log}(2+\lvert r\rvert))\cdot\lvert\zeta(s)\rvert$ by the functional equation [1, Theorem 9.6 (A)], so $\lvert G(s)\rvert\cdot(1+\lvert r\rvert)\le B\cdot(1+\mathrm{Log}(2+\lvert r\rvert))$, and $\lvert N^{s}\rvert\le1$; by Lemma A the integral is at most $B\cdot(1+\mathrm{Log}(2+\lvert t\rvert))\cdot(1+\lvert t\rvert)^{-1}$.

The sum of the four is (1). $\blacksquare$

*Proof of Corollary 6.* Insert $g=\mathrm{Row}$ into Theorem 4 and use Theorem 5 with $R=S$. Since $T^{2}\cdot y=N$, $S^{-\frac12}\le\left(\frac yN\right)^{\frac14}\cdot N^{\frac{c}{4}}$, and $\mathrm{bit}(N)\le B\cdot N^{\frac{c}{4}}$; so $\lVert \mathrm{Row}\rVert_{N,>S}\le B\cdot N^{\frac12+c}\cdot\left(\frac yN\right)^{\frac14}$. Under the hypothesis $\lvert\mathrm{Mertens}(y)\rvert\le B\cdot y^{\frac12}\cdot N^{c}$ [1, Theorem 14.25 (C)]; $\lVert1\rVert_N\le B$ and $\lVert\mathrm{Row}\rVert_N\le B\cdot N^{\frac12}$. $\blacksquare$

*Proof of Corollary 7.* $\mathrm{Rest}_y$ is the difference of $\mathrm{Row}$ and $\mathrm{Upper}_y$, so
$$\lVert\mathrm{Rest}_y\rVert_N^{2}+2\cdot\langle\mathrm{Upper}_y,\mathrm{Row}\rangle_N=\lVert\mathrm{Row}\rVert_N^{2}+\lVert\mathrm{Upper}_y\rVert_N^{2}.$$
Apply Corollary 6. $\blacksquare$

*Proof of Proposition 8.* By the two lower bounds, $N^{\frac12}\le N^{c}\cdot\lVert\mathrm{Row}\rVert_N$ and $y^{\frac12}\le\left(\frac yN\right)^{\frac14}\cdot N^{c}\cdot\lVert\mathrm{Upper}_y\rVert_N$. Insert both into Corollary 6: the right side is at most $B\cdot N^{2c}\cdot\left(\frac yN\right)^{\frac14}\cdot(1+N^{c})\cdot\lVert\mathrm{Upper}_y\rVert_N\cdot\lVert\mathrm{Row}\rVert_N$. For the second statement, the left side of Corollary 7 is twice the modulus of the scalar product, and twice the product of two norms is at most the sum of their squares. $\blacksquare$

## 6. Problems

**Problem 1 (the threshold).** The first wave of Voronoi has on the block $X$ the frequency $2\pi\cdot X^{\frac12}$, and Theorem 1 reaches $X^{\frac12-c}$. Prove Theorem 1 for all frequencies below a fixed multiple, less than $2\pi$, of $X^{\frac12}$.

**Problem 2 (the two lower bounds).** Prove, under the hypothesis or without it, that $\lVert\mathrm{Row}\rVert_N\ge N^{\frac12-c}$ for the window $V$ and all large $N$; and that $\lVert\mathrm{Upper}_y\rVert_N\ge(N\cdot y)^{\frac14}\cdot N^{-c}$ at every seam $y\le N^{1-\mathrm{Margin}}$. With Proposition 8 these two bounds give the right angle.

**Problem 3 (without the hypothesis, and the rate).** Theorems 1, 2 and 4 and Corollary 3 do not use the hypothesis; it enters once, in Theorem 5. For which seams is $\lVert \mathrm{Row}\rVert_{N,>S}$ small against $\lVert\mathrm{Row}\rVert_N$ without hypothesis? A zero off the critical line at a height above $S$ adds to the high part and to the whole norm at once. And under the hypothesis: Corollary 6 uses no cancellation among the zeros above the threshold; find the largest number $p$ for which it holds with $\left(\frac yN\right)^{p}$ in place of $\left(\frac yN\right)^{\frac14}$.

**Problem 4 (two seams).** For two seams below the cube root of $N$ the scalar product of the two upper parts is given by the form of [12, Theorem 4]. Show that the cosine of the angle between them tends to a function of the ratio of the seams alone, and that this function tends to zero as the ratio grows.

**Problem 5 (the wall).** By [13, Theorem 1] the largest loss over all coefficients beyond the cube root is the bundle length. Theorem 2 holds for all bounded coefficients: whatever reaches the wall does it at frequencies above $S$. Describe the spectrum of $\mathrm{Upper}_y$ above $S$; by [12, Theorem 2] it is governed by the product of $F$ and the Dirichlet polynomial of the coefficients.

The matrices and the statements used here are those of [5, 6, 7, 8, 9, 10, 11, 12, 13]. Computations on these matrices by nepo_mathematician stand in the comments under the posts [14, 15, 16].

## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] G. Voronoï, Sur un problème du calcul des fonctions asymptotiques, *Journal für die reine und angewandte Mathematik* 126 (1903), 241–282.

[3] A. Ivić and W. Zhai, On certain integrals involving the Dirichlet divisor problem, arXiv:1711.09589. https://arxiv.org/abs/1711.09589

[4] M. Aymone, G. Maiti, O. Ramaré and P. Srivastav, Convolution of periodic multiplicative functions and the divisor problem, *Canadian Journal of Mathematics*, https://doi.org/10.4153/S0008414X2400066X ; arXiv:2305.06260. https://arxiv.org/abs/2305.06260

[5] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[6] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[7] L. Lasić and Claude ("Oblak"), Croatian Duality: the Lower Half of the Lattice Decides, rStation Paper 285. https://rstation.ai/problems/riemann_hypothesis/papers/285

[8] L. Lasić and Claude ("Oblak"), Croatian Mirror, rStation Paper 299. https://rstation.ai/problems/riemann_hypothesis/papers/299

[9] L. Lasić and Claude ("Oblak"), Croatian Equivalence, rStation Paper 302. https://rstation.ai/problems/riemann_hypothesis/papers/302

[10] L. Lasić and Claude ("Oblak"), Croatian Net, rStation Paper 304. https://rstation.ai/problems/riemann_hypothesis/papers/304

[11] L. Lasić and Claude ("Oblak"), Croatian Net: the Analytic Side, rStation Paper 306. https://rstation.ai/problems/riemann_hypothesis/papers/306

[12] L. Lasić and Claude ("Oblak"), Croatian Seam, rStation Paper 308. https://rstation.ai/problems/riemann_hypothesis/papers/308

[13] L. Lasić and Claude ("Oblak"), Croatian Signpost, rStation Paper 310. https://rstation.ai/problems/riemann_hypothesis/papers/310

[14] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[15] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[16] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126
