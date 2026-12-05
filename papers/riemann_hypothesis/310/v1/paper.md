# Croatian Signpost

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

$\mathrm{Order}(n)$ is the logarithm of $n!$ plus $2\cdot\mathrm{Euler}\cdot n$ less the number of integer points under the hyperbola of $n$. The object: for real $a_1,\dots,a_y$, the sum of $a_k\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)$; for Möbius and $y=n$ it is the remainder of the primes. $\mathrm{Loss}$ is its mean square over $N\le n<2N$ divided by the sum of the mean squares of its terms. Up to $y^{3}=N$ the loss is at most $N^{c}$ for all coefficients [41]; for Möbius at every $y$ this bound is the Riemann hypothesis [42], which is not proved here. This paper is about the range beyond $y^{3}=N$, without hypothesis.

*The wall.* With $H^{2}\cdot N=y^{3}$, the largest loss over all real coefficients is $H$, up to $N^{c}$, from both sides.

*The kernel.* The correlation over the block of two neighbouring dilations $k$ and $l$ is one universal function of their distance measured in bundle lengths, up to a small error. Hence the mean square of a sum over a bundle is an explicit sum of squares of exponential sums, and the loss of equal coefficients on a bundle is $H$ times an explicit function of its length.

*Liouville.* By the theorem of Matomäki, Radziwiłł and Tao on Fourier uniformity [12], the loss of the coefficients of Liouville on bundles, in the mean over the place of the bundle, is of smaller order than the loss of equal coefficients; the saving is not quantified.

*Two tools.* An exact identity of Fejér and Gallagher turns the mean square into cells, which are wedges in the plane of dilation and divisor; and the identity of Ramaré is a law of the matrices $\mathrm{Konavle}$.

*The signpost.* Seven problems, each with what stands in the way.

## 0. God made the integers.

Five functions and one matrix carry everything that follows [0].

**bit.** $\mathrm{bit}(n)$ is the number of digits of $n$ written in base 2.

**LL.** $LL(n)$ is the set of the distinct values $\left[\frac nk\right]$ for $1\le k\le n$; $\mathrm{length}(LL(n))$ is the number of its elements.

**Dir.** $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $1\le k\le n$: the number of integer points under the hyperbola of $n$.

**Mer.** $\mathrm{Mertens}(n)$ is the sum of the Möbius function over $1\le k\le n$.

**Kon.** For a sequence $a_1,a_2,a_3,\dots$, the matrix $\mathrm{Konavle}(a)$ has in row $n$ and column $q$ the sum of those $a_k$ for which $\left[\frac nk\right]=q$. $\mathrm{SUM}(b)(n)$ is the sum of $b_k$ over $k\le n$, and $a*b$ is the Dirichlet convolution. $\mathrm{ARH}=\mathrm{Konavle}(1,1,1,\dots)$ and $\mathrm{RAMA}=\mathrm{Konavle}(\mathrm{Möbius})$. The law is
$$\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)=\mathrm{SUM}(a*b)$$
[19; 40, Principle 1].

A *function* is a function on the positive integers with the value 0 at 0, extended to real $x\ge0$ by $f(x)=f([x])$.

## 1. The words of this paper

$L(x)$ is the natural logarithm; $d(q)$ is the number of divisors of $q$; $\mathrm{Euler}$ is Euler's constant; $\mathrm{Liouville}(k)$ is 1 or its opposite according as the number of prime factors of $k$, counted with multiplicity, is even or odd. The Greek letters of this paper are $\zeta$ for the zeta function and $\pi$.

**Order, DivisorError.** $\mathrm{Order}$ is defined by $\mathrm{Order}(n)+\mathrm{Dirichlet}(n)=L(n!)+2\cdot\mathrm{Euler}\cdot n$. For real $x\ge1$, $\mathrm{DivisorError}(x)$ is defined by $\mathrm{Dirichlet}([x])+x=x\cdot L(x)+2\cdot\mathrm{Euler}\cdot x+\mathrm{DivisorError}(x)$.

**Sums of dilations.** For real numbers $a_1,\dots,a_y$ the law gives $\left(\mathrm{Konavle}(a)\cdot\mathrm{Order}\right)(n)=\sum_{k\le y}a_k\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)$. The number $y$ is the *seam*. For a function $f$, $\mathrm{Square}_N(f)$ is the sum of $f(n)^{2}$ over $N\le n<2N$; $\mathrm{Sum}_k$ is $\mathrm{Square}_N$ of the function $n\mapsto\mathrm{Order}\left(\left[\frac nk\right]\right)$, and $\mathrm{Diag}(a)$ is the sum of $a_k^{2}\cdot k^{-\frac12}$.

**Loss.** For coefficients not all zero,
$$\mathrm{Loss}_N(a)\cdot\sum_{k\le y}a_k^{2}\cdot\mathrm{Sum}_k=\mathrm{Square}_N\left(\mathrm{Konavle}(a)\cdot\mathrm{Order}\right).$$
It is 1 when the dilations are orthogonal over the block. The *central inequality* of [42] for the coefficients $a$ is $\mathrm{Loss}_N(a)\le B\cdot N^{c}$.

**Turns and bundles.** For a block $N$ and a positive integer $k$, the *bundle length* at $k$ is the positive number $H$ with $H^{2}\cdot N=k^{3}$. With the *number of turns* $T$ given by $T^{2}\cdot k=N$ it is $H\cdot T=k$: $T$ counts the turns of the first wave of Voronoi of the dilation $k$ over the block, and $H$ is the number of dilations per turn. The cube root, $k^{3}=N$, is $H=1$. A *bundle* at $k_0$ is a set of consecutive integers $k_0\le k<k_0+J$ with $J$ at most a fixed multiple of the bundle length at $k_0$.

**The kernel.** Let $\mathrm{DivSquare}$ be the sum of $d(m)^{2}\cdot m^{-\frac32}$ over all $m\ge1$, which is $\zeta\left(\frac32\right)^{4}$ divided by $\zeta(3)$, and let $\mathrm{Cramer}=\frac{2^{\frac32}-1}{6\pi^{2}}\cdot\mathrm{DivSquare}$. For a function $g$ on $1\le u\le2$ let $\mathrm{Mean}(g)$ be the integral of $u^{\frac12}\cdot g(u)$ over $1\le u\le2$ divided by the integral of $u^{\frac12}$; so $\mathrm{Mean}(1)=1$. For real $w$ and $v$,
$$\mathrm{Wave}(w)=\mathrm{Mean}\left(\cos\left(2\pi\cdot w\cdot u^{\frac12}\right)\right),\qquad \mathrm{DivSquare}\cdot\mathrm{Ker}(v)=\sum_{m\ge1}d(m)^{2}\cdot m^{-\frac32}\cdot\mathrm{Wave}\left(m^{\frac12}\cdot v\right).$$
$\mathrm{Ker}$ is even and continuous, $\mathrm{Ker}(0)=1$ and $\lvert\mathrm{Ker}(v)\rvert\le1$. For positive integers $k$, $l$ the *shift* is
$$\mathrm{Shift}_N(k,l)=2\cdot N^{\frac12}\cdot\left(k^{-\frac12}-l^{-\frac12}\right);$$
for $l$ near $k$ it is $l-k$ divided by the bundle length at $k$, up to a factor near 1. For $r>0$ the function $\mathrm{Bundle}$ is given by
$$r\cdot\mathrm{Bundle}(r)=2\int_0^{r}(r-v)\cdot\mathrm{Ker}(v)\,dv .$$

**Conventions.** $B$ is a positive constant, not the same at each place; $c$ is a positive number, and a statement containing $c$ is claimed for every positive $c$ with $B$ depending on $c$. $N$ is always a positive integer. *The hypothesis* is the Riemann hypothesis; no statement of this paper assumes it.

**What is used.**

(U1) [41, formula (2)]: $\lvert\mathrm{Order}(x)+\mathrm{DivisorError}(x)\rvert\le L(x)+3$ for real $x\ge1$.

(U2) The theorem of Cramér [3]: the integral of $\mathrm{DivisorError}(x)^{2}$ over $X\le x\le2X$ is at most $B\cdot X^{\frac32}$ for $X\ge1$.

(U3) [42, Lemma 7 (a)]: for $N\ge B$ and $k\cdot(1+L(N))^{5}\le N$, $k^{\frac12}\cdot\mathrm{Sum}_k\le B\cdot N^{\frac32}$ and $N^{\frac32}\le B\cdot k^{\frac12}\cdot\mathrm{Sum}_k$.

(U4) [42, Theorem 3]: for $N\ge B$ and an integer $y$ with $y^{3}\ge N$ and $y\cdot(1+L(N))^{13}\le N$ there are numbers $a_1,\dots,a_y$, each 0 or 1, with $B\cdot N^{\frac12}\cdot\mathrm{Loss}_N(a)\ge y^{\frac32}$.

(U5) *Voronoi, with the mean-square remainder of Meurman* [2; 4, Lemma 1; 5]. For an integer $K\ge1$ and real $x\ge1$ write
$$\mathrm{DivisorError}(x)=\frac{x^{\frac14}}{\pi\cdot2^{\frac12}}\sum_{m\le K}d(m)\cdot m^{-\frac34}\cdot\cos\left(4\pi\cdot(m\cdot x)^{\frac12}-\frac\pi4\right)+R_K(x).$$
If $X\ge B$ and $B\le K\le\frac1B\cdot X\cdot(1+L(X))^{-4}$, the integral of $R_K(x)^{2}$ over $X\le x\le2X$ is at most $B\cdot X^{\frac32}\cdot K^{-\frac12}\cdot(1+L(X))^{3}$.

(U6) *Montgomery and Vaughan* [7]. For finitely many distinct real frequencies, each with a complex coefficient $g$ and with *gap* its least distance to another one: over any interval of length $A$, the integral of the square of the modulus of the sum of $g\cdot e^{i\cdot\mathrm{frequency}\cdot z}$ is at most the sum of $\lvert g\rvert^{2}\cdot\left(A+\frac{B}{\mathrm{gap}}\right)$.

(U7) *The first derivative test* [1, Lemma 4.3]. If on an interval the derivative of a real phase divided by a real amplitude is monotone and of modulus at least a positive number, the modulus of the integral of the amplitude times the cosine, or the sine, of the phase is at most 4 divided by that number.

(U8) *Divisors* [9, Chapter XVIII]. $d(m\cdot j)\le d(m)\cdot d(j)$; $d(k)\le B\cdot k^{c}$; the sum of $\frac{d(m)}{m}$ over $m\le K$ is at most $(1+L(K))^{2}$, that of $\frac{d(m)^{2}}{m}$ at most $(1+L(K))^{4}$; the sum of $d(m)^{2}\cdot m^{-\frac32}$ over $m>K$ is at most $B\cdot K^{-\frac12}\cdot(1+L(K))^{3}$.

(U9) *Fourier uniformity of the Liouville function* [12]. Let $Y$ and $J$ tend to infinity with $J\le Y$ and $J$ at least a fixed positive power of $Y$. For $Y\le q<2Y$ let $\mathrm{Sup}(q)$ be the largest value, over all real numbers $\mathrm{Tone}$, of the modulus of the sum of $\mathrm{Liouville}(k)\cdot e^{2\pi i\cdot\mathrm{Tone}\cdot k}$ over $q\le k<q+J$. Then the sum of $\mathrm{Sup}(q)$ over $Y\le q<2Y$, divided by $Y\cdot J$, tends to zero.

## 2. The theorems

**Theorem 1 (the law of the wall).** (a) Let $y$ be a positive integer with $B\cdot y\cdot(1+L(N))^{5}\le N$. For all real $a_1,\dots,a_y$,
$$\mathrm{Square}_N\left(\mathrm{Konavle}(a)\cdot\mathrm{Order}\right)\ \le\ B\cdot y^{c}\cdot(1+L(N))^{6}\cdot\left(N^{\frac12}+y^{\frac32}\right)\cdot N\cdot\mathrm{Diag}(a).$$
(b) Let $\mathrm{Wall}(N,y)$ be the largest value of $\mathrm{Loss}_N(a)$ over all real $a_1,\dots,a_y$, not all zero, and let $H$ be the bundle length at $y$. For $N\ge B$, $y^{3}\ge N$ and $y\cdot(1+L(N))^{13}\le N$,
$$H\ \le\ B\cdot\mathrm{Wall}(N,y)\qquad\text{and}\qquad\mathrm{Wall}(N,y)\ \le\ B\cdot N^{c}\cdot H .$$

For $y^{3}\le N$ part (a) is [41, Theorem 10 (a)]. Beyond the cube root nothing swallows the term $y^{\frac32}$, and (b) says that it is really there: the wall is the bundle length, up to $N^{c}$.

**Proposition 2 (random signs).** Let $\mathrm{sign}_1,\dots,\mathrm{sign}_y$ be independent random signs, each 1 or its opposite with equal probability. For all real $a_1,\dots,a_y$, not all zero, the expectation of $\mathrm{Loss}_N$ of the coefficients $\mathrm{sign}_k\cdot a_k$ is 1, at every seam.

So the wall stands only for coefficients in tune with a bundle. The central inequality for Möbius says that Möbius is in tune with none.

**Theorem 3 (the kernel of the bundle).** Let $N\ge B$ and let $k\le l$ be positive integers with $B\cdot l\cdot(1+L(N))^{5}\le N$. Then
$$\int_N^{2N}\mathrm{DivisorError}\left(\frac xk\right)\cdot\mathrm{DivisorError}\left(\frac xl\right)dx=\mathrm{Cramer}\cdot N^{\frac32}\cdot(k\cdot l)^{-\frac14}\cdot\left(\mathrm{Ker}\left(\mathrm{Shift}_N(k,l)\right)+\mathrm{Err}\right),$$
$$\lvert\mathrm{Err}\rvert\ \le\ B\cdot N^{c}\cdot\left(\left(\frac kN\right)^{\frac14}+\left(\frac{l-k}{k}\right)^{\frac32}\right).$$
The same holds, with another $\mathrm{Err}$ under the same bound, for the sum of $\mathrm{Order}\left(\left[\frac nk\right]\right)\cdot\mathrm{Order}\left(\left[\frac nl\right]\right)$ over $N\le n<2N$.

For $k=l$ this is the theorem of Cramér with its constant. For a fixed quotient of $k$ and $l$ the correlation of two dilations is known [6], and it lives on the exact coincidences of the frequencies of Voronoi; that is the form $\mathrm{Gram}$ of [42]. Theorem 3 is the other regime: $l$ so near to $k$ that there are no exact coincidences of small height, and the frequencies of equal index, which differ by little, carry everything. The error is small when $k$ is small against $N$ and $l-k$ small against $k$; a distance of several bundle lengths is small against $k$, because the bundle length divided by $k$ is the root of $\frac kN$. The function $\mathrm{Ker}$ was found by computation, as a model, in [62].

**Corollary 4 (the form on a bundle).** Let $N\ge B$, let $k_0$ and $J$ be positive integers with $2\cdot J\le k_0$ and $B\cdot k_0\cdot(1+L(N))^{5}\le N$, and let $a_k$ be real numbers for $k_0\le k<k_0+J$, with $a_k=0$ for all other $k$. Let
$$\mathrm{Form}_N(a)=\sum_{k}\sum_{l}a_k\cdot a_l\cdot(k\cdot l)^{-\frac14}\cdot\mathrm{Ker}\left(\mathrm{Shift}_N(k,l)\right).$$
(a) The modulus of the difference of $\mathrm{Square}_N\left(\mathrm{Konavle}(a)\cdot\mathrm{Order}\right)$ and $\mathrm{Cramer}\cdot N^{\frac32}\cdot\mathrm{Form}_N(a)$ is at most
$$B\cdot N^{\frac32+c}\cdot k_0^{-\frac12}\cdot\left(\left(\frac{k_0}{N}\right)^{\frac14}+\left(\frac{J}{k_0}\right)^{\frac32}\right)\cdot\left(\sum_k\lvert a_k\rvert\right)^{2}.$$
(b) The form is a sum of squares:
$$\mathrm{DivSquare}\cdot\mathrm{Form}_N(a)=\sum_{m\ge1}d(m)^{2}\cdot m^{-\frac32}\cdot\mathrm{Mean}\left(\ \left\lvert\sum_k a_k\cdot k^{-\frac14}\cdot e^{4\pi i\cdot(m\cdot N\cdot u)^{\frac12}\cdot k^{-\frac12}}\right\rvert^{2}\ \right).$$

In (b) the mean square over the block has become a family of exponential sums over the bundle, one for each divisor index $m$ and each place $u$ of the block; the phase is the phase of Voronoi, read as a function of the dilation.

**Corollary 5 (equal coefficients on a bundle).** Fix $r>0$. Let $N$ tend to infinity, let $k_0$ be integers with $N^{\frac13+c}\le k_0\le N^{1-c}$, let $H$ be the bundle length at $k_0$ and $J$ the integer part of $r\cdot H$, and let $a_k=1$ for $k_0\le k<k_0+J$ and $a_k=0$ otherwise. Then $\mathrm{Loss}_N(a)$ divided by $H$ tends to $\mathrm{Bundle}(r)$, uniformly in $k_0$ and uniformly for $r$ in a closed interval of positive numbers. The function $\mathrm{Bundle}$ is continuous and positive, $\mathrm{Bundle}(r)\le r$ and $\pi^{2}\cdot r\cdot\mathrm{Bundle}(r)\le1$.

So a bundle of equal coefficients loses $H$ times a universal function of its length in bundle lengths; the function vanishes at both ends and has a largest value, at a bundle of a definite length. This makes (U4) exact on bundles.

**Theorem 6 (Liouville on bundles).** Fix $r>0$. Let $N$ tend to infinity, let $Y$ be integers with $N^{\frac13+c}\le Y\le N^{1-c}$, and let $J$ be the integer part of $r\cdot H$, with $H$ the bundle length at $Y$. For $Y\le q<2Y$ let $\mathrm{Loss}_N(q)$ be the loss of the coefficients $a_k=\mathrm{Liouville}(k)$ for $q\le k<q+J$, $a_k=0$ otherwise, and $\mathrm{Loss}_N^{1}(q)$ the loss of the coefficients 1 on the same bundle. Then
$$\frac{1}{Y\cdot H}\sum_{Y\le q<2Y}\mathrm{Loss}_N(q)\ \longrightarrow\ 0,\qquad\text{while}\qquad H\le B\cdot\mathrm{Loss}_N^{1}(q)\ \text{ for every }q,$$
with $B$ depending on $r$ and $c$.

On every bundle beyond the cube root equal coefficients lose a constant times $H$; the coefficients of Liouville, in the mean over the place of the bundle, lose less than any constant times $H$. The saving comes from (U9) and is not quantified; the central inequality asks for a loss of at most $N^{c}$, which is far more. The theorem of [12] is stated for the Liouville function and extended there to 1-bounded multiplicative functions that do not pretend to be a twisted character; Theorem 6 is stated for Liouville.

**Proposition 9 (the face of Chowla).** In Theorem 6 let moreover $Y^{7}\le N^{3-c}$. Then, uniformly in $q$,
$$\mathrm{Loss}_N(q)=1+\frac1J\sum_{k\ne l}\mathrm{Liouville}(k)\cdot\mathrm{Liouville}(l)\cdot\mathrm{Ker}\left(\mathrm{Shift}_N(k,l)\right)+\mathrm{Small},$$
the sum being over the pairs of the bundle and $\mathrm{Small}$ tending to zero.

So between the cube root and the exponent three sevenths the loss of Liouville on a bundle is 1 plus its correlations at the distances up to the length of the bundle, weighted by the kernel.

**Theorem 7 (cells).** (a) Let $l_j$ be finitely many real numbers, $g_j$ complex numbers and $A>0$. Then
$$\int_{-\infty}^{\infty}\left\lvert\sum_j g_j\cdot e^{2\pi i\cdot l_j\cdot z}\right\rvert^{2}\cdot\left(\frac{\sin\left(\frac{\pi z}{A}\right)}{\frac{\pi z}{A}}\right)^{2}dz\ =\ A^{2}\cdot\int_{-\infty}^{\infty}\left\lvert\sum_{2A\cdot\lvert l_j-s\rvert\le1}g_j\right\rvert^{2}ds .$$
(b) Let $G(z)$ be the sum of $g_j\cdot e^{2\pi i\cdot l_j\cdot z}$, and let $z_0$ be the midpoint of the interval $N\le z^{2}\le2N$. Then
$$\frac{4}{\pi^{2}}\int_{N\le z^{2}\le2N}\lvert G(z)\rvert^{2}\,dz\ \le\ N\cdot\int_{-\infty}^{\infty}\left\lvert\sum_{2N^{\frac12}\cdot\lvert l_j-s\rvert\le1}g_j\cdot e^{2\pi i\cdot l_j\cdot z_0}\right\rvert^{2}ds .$$

The inner sum on the right is a *cell*: the coefficients whose frequencies lie in a box of width $\frac1A$. For the trigonometric part of a sum of dilations the frequencies are $2\cdot\left(\frac mk\right)^{\frac12}$, and a cell holds the pairs $(k,m)$ with $\frac km$ in a short interval: in the plane of dilation $k$ and divisor index $m$ a *wedge* between two rays through the origin. The hyperbola is $k\cdot m$ constant; the wedge is $\frac km$ constant. Below the cube root a wedge holds one ray, the exact coincidences; beyond it, for each $m$ it holds a run of consecutive $k$ of length proportional to $m$.

**Proposition 8 (the identity of Ramaré as a law of Konavle).** For sequences $a$ and $b$, $\mathrm{Konavle}(a)\cdot\mathrm{Konavle}(b)=\mathrm{Konavle}(a*b)$. Let $P\le Q$ and let $\mathrm{Count}(m)$ be the number of primes $p$ with $P\le p\le Q$ that divide $m$. For such a prime $p$ and a positive integer $Z$ let $b^{(p,Z)}$ be the sequence with
$$\left(1+\mathrm{Count}(m)\right)\cdot b^{(p,Z)}_m=\mathrm{Möbius}(m)\qquad\text{for }m\le Z\text{ not divisible by }p,$$
and $b^{(p,Z)}_m=0$ for all other $m$. Then for every positive integer $y$ and every $n\ge1$,
$$\sum_{k\le y,\ \mathrm{Count}(k)\ge1}\mathrm{Möbius}(k)\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)\ +\sum_{P\le p\le Q}\ \left(\mathrm{Konavle}\left(b^{(p,[y/p])}\right)\cdot\mathrm{Order}\right)\left(\left[\frac np\right]\right)\ =\ 0 ,$$
and the same with any function in place of $\mathrm{Order}$.

The part of the row of $\mathrm{RAMA}$ on the dilations with a prime factor in the range is, with the opposite sign, a sum over those primes of a dilation by $p$ of a shorter sum of dilations. In Dirichlet polynomials this is the factorisation into a short polynomial over primes and a long one, the identity of Ramaré, that opens the proof of [10].

## 3. The wall: proofs of Theorem 1 and Proposition 2

*Proof of Theorem 1 (a).* The proof is that of [41, Theorem 9 and Theorem 10 (a)], without the assumption $y^{3}\le N$. By the inequality of Cauchy and Schwarz, for real $V_1,\dots,V_y$,
$$\left(\sum_{k\le y}a_k\cdot V_k\right)^{2}\le\mathrm{Diag}(a)\cdot\sum_{k\le y}k^{\frac12}\cdot V_k^{2}.\qquad(1)$$
Since $\mathrm{Order}\left(\left[\frac nk\right]\right)$ is the value at every $x$ of $n\le x<n+1$ of the function $x\mapsto\mathrm{Order}\left(\frac xk\right)$, $\mathrm{Square}_N$ is the integral over $N\le x<2N$.

Let $K$ be the integer part of $N$ divided by $y\cdot(1+L(N))^{5}$. For $k\le y$ and $X=\frac Nk$ we have $X\ge\frac Ny$, so $B\le K\le\frac1B\cdot X\cdot(1+L(X))^{-4}$ for $N\ge B$, and (U5) applies on $X\le x\le2X$ for every $k\le y$.

*The remainders.* The integral of $R_K\left(\frac xk\right)^{2}$ over $N\le x\le2N$ is $k$ times the integral of $R_K(x)^{2}$ over $X\le x\le2X$, so at most $B\cdot N^{\frac32}\cdot k^{-\frac12}\cdot K^{-\frac12}\cdot(1+L(N))^{3}$. By (1) the integral of the square of $\sum_k a_k\cdot R_K\left(\frac xk\right)$ is at most $\mathrm{Diag}(a)\cdot y\cdot B\cdot N^{\frac32}\cdot K^{-\frac12}\cdot(1+L(N))^{3}$, and $K^{-\frac12}\le B\cdot y^{\frac12}\cdot N^{-\frac12}\cdot(1+L(N))^{\frac52}$. So it is at most $B\cdot N\cdot y^{\frac32}\cdot(1+L(N))^{6}\cdot\mathrm{Diag}(a)$.

*The frequencies.* In the sum over $k$ of $a_k$ times the trigonometric sum at $\frac xk$ collect the pairs $(m,k)$ with the same quotient $\frac mk=\frac{m_1}{k_1}$ in lowest terms; they are $(m_1\cdot j,k_1\cdot j)$ with $k_1\cdot j\le y$ and $m_1\cdot j\le K$. With
$$g=\sum_j a_{k_1\cdot j}\cdot(k_1\cdot j)^{-\frac14}\cdot d(m_1\cdot j)\cdot(m_1\cdot j)^{-\frac34}$$
the sum is $\frac{x^{\frac14}}{\pi\cdot2^{\frac12}}$ times the real part of $e^{-\frac{i\pi}{4}}\cdot G\left(x^{\frac12}\right)$, where $G(z)$ is the sum over the quotients of $g\cdot e^{4\pi i\cdot\left(\frac{m_1}{k_1}\right)^{\frac12}\cdot z}$. With $x=z^{2}$ the integral of its square over $N\le x\le2N$ is at most $\frac{2N}{\pi^{2}}$ times the integral of $\lvert G(z)\rvert^{2}$ over $N\le z^{2}\le2N$, an interval of length less than $N^{\frac12}$.

*The gaps.* Two distinct quotients with denominators at most $y$, one of them $\frac{m_1}{k_1}$, differ by at least $\frac{1}{k_1\cdot y}$. If the other is at most four times $\frac{m_1}{k_1}$, the roots differ by at least $\frac{1}{3\cdot y\cdot(m_1\cdot k_1)^{\frac12}}$; if not, by more than $\left(\frac{m_1}{k_1}\right)^{\frac12}$, which is not smaller. This does not depend on the size of $y$. By (U6),
$$\int\lvert G(z)\rvert^{2}\,dz\ \le\ N^{\frac12}\cdot\sum g^{2}+B\cdot y\cdot\sum g^{2}\cdot(m_1\cdot k_1)^{\frac12},\qquad(2)$$
the sums being over the quotients.

*The coefficients.* By the inequality of Cauchy and Schwarz with the weights $\frac1j$,
$$g^{2}\le(1+L(y))\cdot\sum_j a_{k_1\cdot j}^{2}\cdot(k_1\cdot j)^{-\frac12}\cdot d(m_1\cdot j)^{2}\cdot m_1^{-\frac32}\cdot j^{-\frac12}.$$
Sum over $m_1$ and $k_1$, write $k=k_1\cdot j$ and use (U8): since the sum of $d(j)^{2}$ over the divisors $j$ of $k$ is at most $d(k)^{3}$, the first sum of (2) is at most $B\cdot y^{c}\cdot\mathrm{Diag}(a)$; and since $k_1^{\frac12}\cdot j^{-\frac12}\le y^{\frac12}$, the second is at most $B\cdot y^{\frac12+c}\cdot(1+L(N))^{4}\cdot\mathrm{Diag}(a)$. So the trigonometric part has the integral of its square at most $B\cdot y^{c}\cdot(1+L(N))^{4}\cdot\left(N^{\frac12}+y^{\frac32}\right)\cdot N\cdot\mathrm{Diag}(a)$.

*From the divisor error to Order.* By (U1) and (1) with $V_k=L(N)+4$, the square of $\sum_k a_k\cdot\left(\mathrm{Order}+\mathrm{DivisorError}\right)\left(\frac xk\right)$ is at most $\mathrm{Diag}(a)\cdot y^{\frac32}\cdot(L(N)+4)^{2}$, and its integral over the block at most $N$ times that. The square of a sum of three numbers is at most three times the sum of their squares. $\blacksquare$

*Proof of Theorem 1 (b).* The first inequality is (U4), since $y^{\frac32}=H\cdot N^{\frac12}$. For the second, by (U3) the sum of $a_k^{2}\cdot\mathrm{Sum}_k$ is at least $\frac1B\cdot N^{\frac32}\cdot\mathrm{Diag}(a)$, and by (a) the numerator is at most $B\cdot N^{c}\cdot\left(N^{\frac12}+y^{\frac32}\right)\cdot N\cdot\mathrm{Diag}(a)$; and $N^{\frac12}\le y^{\frac32}$. $\blacksquare$

*Proof of Proposition 2.* The square of the sum is the sum of the squares of the terms plus the sum over $k\ne k'$ of $\mathrm{sign}_k\cdot\mathrm{sign}_{k'}$ times a number that does not depend on the signs, and the expectation of $\mathrm{sign}_k\cdot\mathrm{sign}_{k'}$ is zero. The denominator of $\mathrm{Loss}_N$ does not depend on the signs. $\blacksquare$

## 4. The kernel: proof of Theorem 3

By (U2) and the inequality of Cauchy and Schwarz the left side of Theorem 3 is at most $B\cdot N^{\frac32}\cdot(k\cdot l)^{-\frac14}$; so the claim holds, with a suitable $B$, whenever $2\cdot(l-k)>k$. Let $h=l-k$ and $2\cdot h\le k$; then $l\le2k$.

Let $K$ be the integer part of $N$ divided by $l\cdot(1+L(N))^{5}$. As in Section 3, (U5) applies to both dilations. Write $\mathrm{DivisorError}\left(\frac xk\right)=\mathrm{Trig}_k(x)+R_K\left(\frac xk\right)$. The integral over the block of $R_K\left(\frac xk\right)^{2}$ is at most $B\cdot N^{\frac32}\cdot k^{-\frac12}\cdot\left(\frac lN\right)^{\frac12}\cdot(1+L(N))^{6}$, that of $\mathrm{DivisorError}\left(\frac xk\right)^{2}$ at most $B\cdot N^{\frac32}\cdot k^{-\frac12}$ by (U2), hence that of $\mathrm{Trig}_k^{2}$ as well; the same for $l$. By the inequality of Cauchy and Schwarz, the integral of the product of the two divisor errors differs from the integral of $\mathrm{Trig}_k\cdot\mathrm{Trig}_l$ by at most
$$B\cdot N^{\frac32}\cdot k^{-\frac12}\cdot\left(\frac lN\right)^{\frac14}\cdot(1+L(N))^{3}.\qquad(3)$$

The product of $\cos\left(\mathrm{Ph}-\frac\pi4\right)$ and $\cos\left(\mathrm{Ph}'-\frac\pi4\right)$ is half of $\cos(\mathrm{Ph}-\mathrm{Ph}')$ plus half of $\sin(\mathrm{Ph}+\mathrm{Ph}')$. So the integral of $\mathrm{Trig}_k\cdot\mathrm{Trig}_l$ is
$$\frac{(k\cdot l)^{-\frac14}}{4\pi^{2}}\sum_{m\le K}\sum_{m'\le K}d(m)\cdot d(m')\cdot(m\cdot m')^{-\frac34}\int_N^{2N}x^{\frac12}\cdot\left(\cos(\mathrm{Ph}-\mathrm{Ph}')+\sin(\mathrm{Ph}+\mathrm{Ph}')\right)\,dx,$$
with $\mathrm{Ph}=4\pi\cdot\left(\frac{m\cdot x}{k}\right)^{\frac12}$ and $\mathrm{Ph}'=4\pi\cdot\left(\frac{m'\cdot x}{l}\right)^{\frac12}$.

*The sums of the phases.* The derivative of $\mathrm{Ph}+\mathrm{Ph}'$ divided by $x^{\frac12}$ is $\frac{2\pi}{x}\cdot\left(\left(\frac mk\right)^{\frac12}+\left(\frac{m'}{l}\right)^{\frac12}\right)$, monotone and at least $\frac{2\pi}{N}\cdot\left(\frac{m\cdot m'}{k\cdot l}\right)^{\frac14}$. By (U7) the integral is at most $N\cdot(k\cdot l)^{\frac14}\cdot(m\cdot m')^{-\frac14}$. With (U8) all these terms together contribute at most $N\cdot(1+L(N))^{4}$.

*The equal indices.* For $m'=m$, $\mathrm{Ph}-\mathrm{Ph}'=2\pi\cdot m^{\frac12}\cdot\mathrm{Shift}_N(k,l)\cdot\left(\frac xN\right)^{\frac12}$. With $x=N\cdot u$ the integral is $N^{\frac32}$ times the integral of $u^{\frac12}$ over $1\le u\le2$, which is $\frac23\cdot\left(2^{\frac32}-1\right)$, times $\mathrm{Wave}\left(m^{\frac12}\cdot\mathrm{Shift}_N(k,l)\right)$. So the terms with $m'=m\le K$ give
$$\frac{2^{\frac32}-1}{6\pi^{2}}\cdot N^{\frac32}\cdot(k\cdot l)^{-\frac14}\cdot\sum_{m\le K}d(m)^{2}\cdot m^{-\frac32}\cdot\mathrm{Wave}\left(m^{\frac12}\cdot\mathrm{Shift}_N(k,l)\right),$$
and by (U8) the sum differs from $\mathrm{DivSquare}\cdot\mathrm{Ker}\left(\mathrm{Shift}_N(k,l)\right)$ by at most $B\cdot\left(\frac lN\right)^{\frac12}\cdot(1+L(N))^{6}$.

*The unequal indices.* Let $m'\ne m$ and $\mathrm{Det}=m\cdot l-m'\cdot k$; with $j=m'-m$ this is $\mathrm{Det}=m\cdot h-j\cdot k$. The difference of the phases is $4\pi\cdot x^{\frac12}\cdot D$ with
$$D\cdot k\cdot l\cdot\left(\left(\frac mk\right)^{\frac12}+\left(\frac{m'}{l}\right)^{\frac12}\right)=\mathrm{Det} .$$
By (U7), when $\mathrm{Det}\ne0$ the integral of $x^{\frac12}\cdot\cos(\mathrm{Ph}-\mathrm{Ph}')$ has modulus at most $\frac{4N}{\pi\cdot\lvert D\rvert}$; it is always at most $2\cdot N^{\frac32}$. Three cases, in each of which $d(m)\cdot d(m')\le B\cdot N^{c}$.

*Far indices.* If $4m'\le m$, then $\left(\frac{m'}{l}\right)^{\frac12}$ is at most half of $\left(\frac mk\right)^{\frac12}$, so $2\cdot D\ge\left(\frac mk\right)^{\frac12}$, and the term is at most $B\cdot N^{1+c}\cdot m^{-\frac54}\cdot m'^{-\frac34}$; summed over $m'\le m$ and then over $m\le K$ this is at most $B\cdot N^{1+c}$. If $m'\ge8m$, then $\left(\frac{m'}{l}\right)^{\frac12}\ge2\cdot\left(\frac mk\right)^{\frac12}$ because $l\le2k$, and the same bound holds with the roles of $m$ and $m'$ exchanged.

*Exact coincidences.* If $\mathrm{Det}=0$, then with $\mathrm{Common}$ the greatest common divisor of $k$ and $l$, $m=t\cdot\frac{k}{\mathrm{Common}}$ and $m'=t\cdot\frac{l}{\mathrm{Common}}$ for a positive integer $t$. Since $\mathrm{Common}$ divides $h$, $m\cdot m'\ge t^{2}\cdot\left(\frac kh\right)^{2}$, and these terms contribute at most $B\cdot N^{\frac32+c}\cdot(k\cdot l)^{-\frac14}\cdot\left(\frac hk\right)^{\frac32}$.

*Near indices, $\mathrm{Det}\ne0$, $m<4m'<32m$.* Here $(m\cdot m')^{-\frac34}\le3\cdot m^{-\frac32}$ and $\left(\frac mk\right)^{\frac12}+\left(\frac{m'}{l}\right)^{\frac12}\le4\cdot\left(\frac mk\right)^{\frac12}$, so the term is at most
$$B\cdot N^{c}\cdot m^{-\frac32}\cdot\min\left(N^{\frac32}\cdot k^{-\frac12},\ \frac{N\cdot k\cdot m^{\frac12}}{\lvert\mathrm{Det}\rvert}\right).\qquad(4)$$
Fix $m$, and let $j_0$ be an integer nearest to $\frac{m\cdot h}{k}$. For $j\ne j_0$, $2\cdot\lvert\mathrm{Det}\rvert\ge k\cdot\lvert j-j_0\rvert$; the sum of the second entry of (4) over these $j$ is at most $B\cdot N\cdot m^{\frac12}\cdot(1+L(N))$, and with the factor $m^{-\frac32}$, summed over $m\le K$, at most $B\cdot N^{1+c}$. There remains $j=j_0$, and only when $j_0\ne0$, that is $2\cdot m\cdot h\ge k$. For a given value $j\ge1$ of $j_0$, $\lvert\mathrm{Det}\rvert=h\cdot\left\lvert m-\frac{j\cdot k}{h}\right\rvert$, and all such $m$ satisfy $2\cdot m\cdot h\ge j\cdot k$. At most two of them have $\left\lvert m-\frac{j\cdot k}{h}\right\rvert<1$; by the first entry of (4) they contribute at most $B\cdot N^{\frac32+c}\cdot k^{-\frac12}\cdot\left(\frac{h}{j\cdot k}\right)^{\frac32}$. For the others the numbers $\left\lvert m-\frac{j\cdot k}{h}\right\rvert$ are at least $1,1,2,2,3,3,\dots$, and by the second entry they contribute at most $B\cdot N^{1+c}\cdot\frac1j$. Summed over $j\le8K$: at most $B\cdot N^{\frac32+c}\cdot k^{-\frac12}\cdot\left(\frac hk\right)^{\frac32}+B\cdot N^{1+c}$.

*The end.* Divide by $\mathrm{Cramer}\cdot N^{\frac32}\cdot(k\cdot l)^{-\frac14}$, which is at least $\frac1B\cdot N^{\frac32}\cdot k^{-\frac12}$. The term $N^{1+c}$ becomes $B\cdot N^{c}\cdot\left(\frac kN\right)^{\frac12}$; (3) and the tail of the series become at most $B\cdot N^{c}\cdot\left(\frac kN\right)^{\frac14}$. This is the claim for the divisor error.

*For Order.* The sum over $N\le n<2N$ is the integral over $N\le x<2N$ of $\mathrm{Order}\left(\frac xk\right)\cdot\mathrm{Order}\left(\frac xl\right)$. By (U1), $\mathrm{Order}$ is the opposite of $\mathrm{DivisorError}$ plus a function of modulus at most $L(N)+4$ on the range. The product changes by two mixed terms, each with integral at most $(L(N)+4)\cdot N^{\frac12}\cdot B\cdot N^{\frac34}\cdot k^{-\frac14}$ by the inequality of Cauchy and Schwarz and (U2), and by a term of integral at most $N\cdot(L(N)+4)^{2}$. Divided by $N^{\frac32}\cdot k^{-\frac12}$ these are at most $B\cdot N^{c}\cdot\left(\frac kN\right)^{\frac14}$. $\blacksquare$

## 5. Bundles: proofs of Corollaries 4 and 5, Theorem 6 and Proposition 9

*Proof of Corollary 4.* (a) Expand the square and apply Theorem 3, in the form for $\mathrm{Order}$, to every pair; $\mathrm{Ker}$ is even and the shift changes sign when $k$ and $l$ are exchanged. For every pair $(k\cdot l)^{-\frac14}\le k_0^{-\frac12}$, $\frac kN\le2\cdot\frac{k_0}{N}$ and $\lvert l-k\rvert\le J$. (b) For real numbers $\mathrm{Ph}_k$ and $t_k$, the sum over $k$ and $l$ of $t_k\cdot t_l\cdot\cos(\mathrm{Ph}_k-\mathrm{Ph}_l)$ is the square of the modulus of the sum of $t_k\cdot e^{i\cdot\mathrm{Ph}_k}$. Take $t_k=a_k\cdot k^{-\frac14}$ and $\mathrm{Ph}_k=4\pi\cdot(m\cdot N\cdot u)^{\frac12}\cdot k^{-\frac12}$; then $\mathrm{Ph}_k-\mathrm{Ph}_l=2\pi\cdot m^{\frac12}\cdot u^{\frac12}\cdot\mathrm{Shift}_N(k,l)$. Apply $\mathrm{Mean}$ and sum over $m$ with the weights $d(m)^{2}\cdot m^{-\frac32}$. $\blacksquare$

*Proof of Corollary 5.* The bundle length divided by $k_0$ is $\left(\frac{k_0}{N}\right)^{\frac12}$, so $\frac{J}{k_0}\le r\cdot N^{-\frac c2}$, and $H\ge N^{\frac{3c}{2}}$ tends to infinity. By Theorem 3 with $k=l$, $\mathrm{Sum}_k=\mathrm{Cramer}\cdot N^{\frac32}\cdot k^{-\frac12}\cdot(1+\mathrm{Err})$ with $\mathrm{Err}$ tending to zero uniformly, and $k^{-\frac12}$ is $k_0^{-\frac12}$ up to a factor tending to 1. So the denominator of the loss is $\mathrm{Cramer}\cdot N^{\frac32}\cdot k_0^{-\frac12}\cdot J$ up to such a factor. By Corollary 4 (a) the numerator is $\mathrm{Cramer}\cdot N^{\frac32}\cdot k_0^{-\frac12}$ times the sum over $k$ and $l$ of $\mathrm{Ker}\left(\mathrm{Shift}_N(k,l)\right)$, up to a quantity small against $N^{\frac32}\cdot k_0^{-\frac12}\cdot J^{2}$. By the mean value theorem the shift is $\frac{l-k}{H}$ times a factor between 1 and $\left(1+\frac{J}{k_0}\right)^{\frac32}$, and $\mathrm{Ker}$ is uniformly continuous on bounded sets; so the sum is, up to a quantity small against $J^{2}$, the sum of $(J-\lvert h\rvert)\cdot\mathrm{Ker}\left(\frac hH\right)$ over $\lvert h\rvert<J$, a sum of Riemann for $H^{2}\cdot r\cdot\mathrm{Bundle}(r)$. Divide by $J\cdot H$. Every step is uniform in $k_0$ and for $r$ in a closed interval of positive numbers.

For the properties of $\mathrm{Bundle}$: twice the integral of $(r-v)\cdot\cos(2\pi\cdot w\cdot v)$ over $0\le v\le r$ is the square of the modulus of the integral of $e^{2\pi i\cdot w\cdot v}$ over $0\le v\le r$, which is at most $r^{2}$ and at most $\frac{1}{\pi^{2}\cdot w^{2}}$. Hence
$$\mathrm{DivSquare}\cdot r\cdot\mathrm{Bundle}(r)=\sum_{m\ge1}d(m)^{2}\cdot m^{-\frac32}\cdot\mathrm{Mean}\left(\ \left\lvert\int_0^{r}e^{2\pi i\cdot m^{\frac12}\cdot u^{\frac12}\cdot v}\,dv\right\rvert^{2}\ \right),$$
a sum of positive terms, at most $\mathrm{DivSquare}\cdot r^{2}$, and at most $\frac{1}{\pi^{2}}$ times the sum of $d(m)^{2}\cdot m^{-\frac52}$, which is less than $\mathrm{DivSquare}$. $\blacksquare$

*Proof of Theorem 6.* The bundle length at $q$ lies between $H$ and $2^{\frac32}\cdot H$, so by Corollary 5, applied with the ratio of $J$ to the bundle length at $q$, which stays in a closed interval of positive numbers, $H\le B\cdot\mathrm{Loss}_N^{1}(q)$ for large $N$. By (U3) the denominator of $\mathrm{Loss}_N(q)$ is at least $\frac1B\cdot N^{\frac32}\cdot Y^{-\frac12}\cdot J$. So it is enough to show that the mean over $q$ of the numerator is small against $N^{\frac32}\cdot Y^{-\frac12}\cdot J^{2}$.

By Corollary 4 (a) the numerator is $\mathrm{Cramer}\cdot N^{\frac32}\cdot\mathrm{Form}_N(a)$ up to $B\cdot N^{\frac32+c}\cdot Y^{-\frac12}\cdot\left(\left(\frac YN\right)^{\frac14}+\left(\frac JY\right)^{\frac32}\right)\cdot J^{2}$, which is small against $N^{\frac32}\cdot Y^{-\frac12}\cdot J^{2}$. In Corollary 4 (b) every square is at most $J^{2}\cdot Y^{-\frac12}$, so for a number $M$ the terms with $m>M$ contribute to $\mathrm{DivSquare}\cdot\mathrm{Form}_N(a)$ at most $J^{2}\cdot Y^{-\frac12}$ times the sum of $d(m)^{2}\cdot m^{-\frac32}$ over $m>M$.

For $m\le M$ and $1\le u\le2$ let $\mathrm{Ph}(k)=4\pi\cdot(m\cdot N\cdot u)^{\frac12}\cdot k^{-\frac12}$. On $q\le k<q+J$ the second derivative of $\mathrm{Ph}$ is at most $B\cdot M^{\frac12}\cdot N^{\frac12}\cdot Y^{-\frac52}$, so $\mathrm{Ph}(k)$ differs from $\mathrm{Ph}(q)+\mathrm{Ph}'(q)\cdot(k-q)$ by at most $B\cdot M^{\frac12}\cdot N^{\frac12}\cdot Y^{-\frac52}\cdot J^{2}\le B\cdot M^{\frac12}\cdot r^{2}\cdot\left(\frac YN\right)^{\frac12}$; and $k^{-\frac14}$ differs from $q^{-\frac14}$ by at most $q^{-\frac14}\cdot\frac JY$, with $\frac JY\le r\cdot\left(\frac YN\right)^{\frac12}$. Hence the modulus of the sum of $\mathrm{Liouville}(k)\cdot k^{-\frac14}\cdot e^{i\cdot\mathrm{Ph}(k)}$ over the bundle is at most
$$q^{-\frac14}\cdot\left(\mathrm{Sup}(q)+J\cdot B\cdot M^{\frac12}\cdot(1+r^{2})\cdot\left(\frac YN\right)^{\frac12}\right),$$
with $\mathrm{Sup}(q)$ as in (U9). Since $\mathrm{Sup}(q)\le J$, the square of this is at most $2\cdot Y^{-\frac12}\cdot\left(J\cdot\mathrm{Sup}(q)+J^{2}\cdot B\cdot M\cdot(1+r^{2})^{2}\cdot\frac YN\right)$. The number $J$ is at least a fixed positive power of $Y$, because $H\ge N^{\frac{3c}{2}}$. By (U9) the mean over $q$ of $J\cdot\mathrm{Sup}(q)$ is small against $J^{2}$. So for every fixed $M$ the mean over $q$ of $\mathrm{Form}_N(a)$ is at most $J^{2}\cdot Y^{-\frac12}$ times a quantity whose upper limit is at most the tail of $\mathrm{DivSquare}$ beyond $M$, divided by $\mathrm{DivSquare}$; and $M$ is arbitrary. $\blacksquare$

*Proof of Proposition 9.* All coefficients are 1 or its opposite. By Theorem 3 with $k=l$ the denominator of the loss is $\mathrm{Cramer}\cdot N^{\frac32}$ times the sum of $k^{-\frac12}$ over the bundle, up to a factor $1+\mathrm{Err}$ with $\lvert\mathrm{Err}\rvert\le B\cdot N^{c}\cdot\left(\frac YN\right)^{\frac14}$. By Corollary 4 (a) the numerator is $\mathrm{Cramer}\cdot N^{\frac32}$ times the same sum plus the sum over $k\ne l$ of the terms of the form, up to $B\cdot N^{\frac32+c}\cdot Y^{-\frac12}\cdot J^{2}\cdot\left(\left(\frac YN\right)^{\frac14}+\left(\frac JY\right)^{\frac32}\right)$. Each $(k\cdot l)^{-\frac14}$ and each $k^{-\frac12}$ is $q^{-\frac12}$ up to a factor that differs from 1 by at most $\frac JY$, and the sum over $k\ne l$ has at most $J^{2}$ terms of modulus at most $q^{-\frac12}$. So the loss is the right side of the claim up to a quantity of modulus at most
$$B\cdot J\cdot\left(N^{c}\cdot\left(\frac YN\right)^{\frac14}+N^{c}\cdot\left(\frac JY\right)^{\frac32}+\frac JY\right).$$
Since $J\le r\cdot Y^{\frac32}\cdot N^{-\frac12}$, the three products are at most $B\cdot N^{c}\cdot Y^{\frac74}\cdot N^{-\frac34}$, $B\cdot N^{c}\cdot Y^{\frac94}\cdot N^{-\frac54}$ and $B\cdot Y^{2}\cdot N^{-1}$; all tend to zero when $Y^{7}\le N^{3-c}$ and the $c$ of the bounds is small enough. $\blacksquare$

## 6. Cells and primes: proofs of Theorem 7 and Proposition 8

*Proof of Theorem 7.* (a) The Fourier transform of the square of $\frac{\sin(\pi z)}{\pi z}$ is the triangle, equal to 1 less the modulus of the frequency where this is positive and to zero elsewhere; the passage from a mean square to sums over short ranges of frequencies is that of [8]. So the left side is the sum over $j$ and $j'$ of $g_j$ times the conjugate of $g_{j'}$ times $A$ times the triangle at $A\cdot(l_j-l_{j'})$. On the right side, expand the square: the pair $(j,j')$ carries the length of the set of $s$ with $2A\cdot\lvert l_j-s\rvert\le1$ and $2A\cdot\lvert l_{j'}-s\rvert\le1$, which is $\frac1A$ times the same triangle. (b) Apply (a) with $A=N^{\frac12}$ to the coefficients $g_j\cdot e^{2\pi i\cdot l_j\cdot z_0}$: the left side of (a) is the integral of $\lvert G(z_0+z)\rvert^{2}$ against the weight. The interval $N\le z^{2}\le2N$ has length less than $\frac12\cdot N^{\frac12}$, so on it $2\cdot\lvert z-z_0\rvert\le A$, and there the weight is at least $\frac{4}{\pi^{2}}$. $\blacksquare$

*Proof of Proposition 8.* In row $n$, the product $\mathrm{Konavle}(a)\cdot\mathrm{Konavle}(b)$ has in column $q$ the sum of $a_k\cdot b_m$ over the pairs with $\left[\frac{[n/k]}{m}\right]=q$, and $\left[\frac{[n/k]}{m}\right]=\left[\frac{n}{k\cdot m}\right]$; this is the first claim. For the second, the dilation by $p$ is $\mathrm{Konavle}$ of the sequence that is 1 at $p$ and zero elsewhere, so by the first claim the second sum of the display is $\mathrm{Konavle}(\mathrm{Seq})\cdot\mathrm{Order}$ at $n$, where $\mathrm{Seq}_k$ is the sum, over the primes $p$ of the range that divide $k$ with $p^{2}$ not dividing $k$ and $k\le y$, of $b^{(p,[y/p])}$ at $\frac kp$. For such $k$ and $p$, $\mathrm{Möbius}\left(\frac kp\right)$ is the opposite of $\mathrm{Möbius}(k)$ and $1+\mathrm{Count}\left(\frac kp\right)=\mathrm{Count}(k)$. If $k$ is squarefree there are $\mathrm{Count}(k)$ such primes, and $\mathrm{Seq}_k$ is the opposite of $\mathrm{Möbius}(k)$ when $\mathrm{Count}(k)\ge1$; if $k$ is not squarefree every term is zero, as is $\mathrm{Möbius}(k)$. $\blacksquare$

## 7. The signpost

**The dictionary.** The mean value theorem for a Dirichlet polynomial of length $y$ over heights up to $T$ gives $T$ plus a multiple of $y$, times the sum of the squares of the coefficients [7]. By [42, Theorem 2] the block $N$ sees the polynomial of the coefficients at heights of the order of the number of turns. The wall of Theorem 1 is the term "plus $y$": $y$ divided by the number of turns is the bundle length. The work of [10] is about that term for multiplicative coefficients: a bound for the mean square of a polynomial over integers with a prime factor in each of several ranges, in which the term "plus the length" carries a small factor. Its first step is Proposition 8; its Parseval is the analogue of Theorem 7 and of [42, Theorem 2]. A bundle at $k$ is a short interval at $k$, of a length that is a positive power of $k$ exactly beyond the cube root. In that range local Fourier uniformity is known in the mean [12], and for longer intervals cancellation of Möbius is known in all intervals, also against polynomial phases [13, 14]. Over a finite field, as the field grows, the variance of Möbius in short intervals is that of random signs [17]; over the integers this is the conjecture of [16].

**Problem 1 (the whole seam).** Theorem 6 is about one bundle at a time. For coefficients on the whole seam the pairs $(k,l)$ are of three kinds: near ones, governed by $\mathrm{Ker}$ (Theorem 3); exact coincidences of the frequencies, governed by the form $\mathrm{Gram}$ of [42]; and the rest. *To prove:* for all real coefficients, beyond the cube root, the mean square is the sum of the two forms up to an error small against $H\cdot\mathrm{Diag}(a)$. *What stands in the way:* the errors of Theorem 3, summed over all pairs; the cells of Theorem 7 (b) are the natural frame, since a wedge holds both kinds of pairs. *What would follow, with the theorem of [12] for Möbius:* the loss of the coefficients of Möbius cut at the seam is of smaller order than $H$, without hypothesis.

**Problem 2 (who reaches the wall).** By Corollary 5 no bundle of equal coefficients loses more than the largest value of $\mathrm{Bundle}$ times $H$. By Corollary 4 (b) the coefficients $a_k=\cos\left(4\pi\cdot\left(\frac{\mathrm{Pitch}\cdot N}{k}\right)^{\frac12}\right)$, with a positive number $\mathrm{Pitch}$, are the wave of Voronoi read as a function of the dilation; they are in tune with every index $m$ for which the point $\frac{\mathrm{Pitch}\cdot N}{m}$ lies in the block, over a stretch of many bundle lengths. *To decide:* does $\mathrm{Wall}(N,y)$ divided by $H$ tend to a constant, and is it reached by such a wave multiplied by a function of greatest common divisors, as the two forms of Problem 1 suggest?

**Problem 3 (Chowla on a bundle).** In the mean over the place of the bundle, the second term of Proposition 9 is a sum of the correlations of $\mathrm{Liouville}(k)$ and $\mathrm{Liouville}(k+h)$ over $0<\lvert h\rvert<J$, weighted by the kernel. *To prove:* the mean of $\mathrm{Loss}_N(q)$ tends to 1. It follows from the conjecture of Chowla [18] if that holds uniformly in the shifts up to the bundle length; the averaged form that is known [11] gives what Theorem 6 gives.

**Problem 4 (a right angle).** Let $\mathrm{Upper}_y=\mathrm{Konavle}(\mathrm{Möbius}_y)\cdot\mathrm{Order}$ and let $\mathrm{Remainder}$ be the remainder of the primes [42]. *To prove or refute:* for seams with $y^{2}\le N$ the sum of $\mathrm{Upper}_y(n)\cdot\mathrm{Remainder}(n)$ over the block is small against the geometric mean of the two sums of squares. The first function moves with the frequencies of Voronoi, the second with the zeros; an explicit formula and a stationary phase should decide when the two can resonate.

**Problem 5 (powers of the logarithm).** Under the hypothesis the central inequality for Möbius holds with $N^{c}$ [42]. *To prove under the hypothesis:* immediately beyond the cube root, a power of the logarithm in place of $N^{c}$. The mean square of the Liouville function in very short intervals is known under the hypothesis with such a loss [15]; Corollary 4 (b) is the bridge, if the linear phases can be carried.

**Problem 6 (the side of Weil).** Carry $\mathrm{Order}$, the formula of Voronoi and Theorem 3 to polynomials over a finite field. There the statement of Problem 3 should be a theorem as the field grows, by [17], and the central inequality on bundles would hold with the constant 1.

**Problem 7 (a part of the row).** Does the central inequality for Möbius at all seams up to a fixed power of $N$, larger than one third and smaller than 1, imply anything about the zeros? By [42, Theorem 6] the whole row is the hypothesis.

The matrices and the statements used here are those of [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42] and of the posts [43, 44, 45]. Computations on these matrices: [46], [47], [48], [49], [50], [51], [52], [53], [54], [55], [56], [57], [58], [59], [60], [61], [62], [63].

## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] G. Voronoï, Sur un problème du calcul des fonctions asymptotiques, *Journal für die reine und angewandte Mathematik* 126 (1903), 241–282.

[3] H. Cramér, Über zwei Sätze des Herrn G. H. Hardy, *Mathematische Zeitschrift* 15 (1922), 201–210.

[4] A. Ivić and W. Zhai, On certain integrals involving the Dirichlet divisor problem, arXiv:1711.09589. https://arxiv.org/abs/1711.09589

[5] T. Meurman, On the mean square of the Riemann zeta-function, *The Quarterly Journal of Mathematics. Oxford. Second Series* 38 (1987), 337–343.

[6] M. Aymone, G. Maiti, O. Ramaré and P. Srivastav, Convolution of periodic multiplicative functions and the divisor problem, *Canadian Journal of Mathematics*, https://doi.org/10.4153/S0008414X2400066X ; arXiv:2305.06260. https://arxiv.org/abs/2305.06260

[7] H. L. Montgomery and R. C. Vaughan, Hilbert's inequality, *Journal of the London Mathematical Society* (2) 8 (1974), 73–82.

[8] P. X. Gallagher, A large sieve density estimate near σ = 1, *Inventiones Mathematicae* 11 (1970), 329–339.

[9] G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, sixth edition, Oxford University Press, 2008.

[10] K. Matomäki and M. Radziwiłł, Multiplicative functions in short intervals, *Annals of Mathematics* 183 (2016), 1015–1056; arXiv:1501.04585. https://arxiv.org/abs/1501.04585

[11] K. Matomäki, M. Radziwiłł and T. Tao, An averaged form of Chowla's conjecture, *Algebra & Number Theory* 9 (2015), 2167–2196, https://doi.org/10.2140/ant.2015.9.2167 ; arXiv:1503.05121. https://arxiv.org/abs/1503.05121

[12] K. Matomäki, M. Radziwiłł and T. Tao, Fourier uniformity of bounded multiplicative functions in short intervals on average, *Inventiones Mathematicae* 220 (2020), 1–58; arXiv:1812.01224. https://arxiv.org/abs/1812.01224

[13] K. Matomäki, M. Pandey, J. Pliego, J. Teräväinen and M. Wang, Higher order uniformity of the primes and cancellation of the Möbius function in shorter intervals, arXiv:2610.09567. https://arxiv.org/abs/2610.09567

[14] J. Pliego and M. Wang, Discorrelation of the Möbius function with linear phases in short intervals, arXiv:2610.11487. https://arxiv.org/abs/2610.11487

[15] J. Chinis, On the Liouville function in short intervals, arXiv:2007.06788. https://arxiv.org/abs/2007.06788

[16] I. J. Good and R. F. Churchhouse, The Riemann hypothesis and pseudorandom features of the Möbius sequence, *Mathematics of Computation* 22 (1968), 857–861.

[17] J. P. Keating and Z. Rudnick, Squarefree polynomials and Möbius values in short intervals and arithmetic progressions, *Algebra & Number Theory* 10 (2016), 375–420, https://doi.org/10.2140/ant.2016.10.375 ; arXiv:1504.03444. https://arxiv.org/abs/1504.03444

[18] S. Chowla, *The Riemann Hypothesis and Hilbert's Tenth Problem*, Gordon and Breach, New York, 1965.

[19] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[20] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[21] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[22] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[23] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[24] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[25] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[26] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[27] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[28] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[29] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[30] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[31] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[32] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[33] L. Lasić and Claude ("Oblak"), From Pythagoras through Leibniz–Newton to Konavle Embroidery, rStation Paper 276. https://rstation.ai/problems/riemann_hypothesis/papers/276

[34] L. Lasić and Claude ("Oblak"), Croatian Duality at a Zero: the Blaschke Product of the Zeros and a Law of Repulsion, rStation Paper 282. https://rstation.ai/problems/riemann_hypothesis/papers/282

[35] L. Lasić and Claude ("Oblak"), Croatian Duality: the Lower Half of the Lattice Decides, rStation Paper 285. https://rstation.ai/problems/riemann_hypothesis/papers/285

[36] L. Lasić and Claude ("Oblak"), Croatian Vortex, rStation Paper 288. https://rstation.ai/problems/riemann_hypothesis/papers/288

[37] L. Lasić and Claude ("Oblak"), Croatian Kernel, rStation Paper 291. https://rstation.ai/problems/riemann_hypothesis/papers/291

[38] L. Lasić and Claude ("Oblak"), Croatian Mirror, rStation Paper 299. https://rstation.ai/problems/riemann_hypothesis/papers/299

[39] L. Lasić and Claude ("Oblak"), Croatian Equivalence, rStation Paper 302. https://rstation.ai/problems/riemann_hypothesis/papers/302

[40] L. Lasić and Claude ("Oblak"), Croatian Net, rStation Paper 304. https://rstation.ai/problems/riemann_hypothesis/papers/304

[41] L. Lasić and Claude ("Oblak"), Croatian Net: the Analytic Side, rStation Paper 306. https://rstation.ai/problems/riemann_hypothesis/papers/306

[42] L. Lasić and Claude ("Oblak"), Croatian Seam, rStation Paper 308. https://rstation.ai/problems/riemann_hypothesis/papers/308

[43] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[44] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[45] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[46] nepo_mathematician, run 93, "Blue Collar Man (Long Nights)", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-AeRBSc3F6rRTDNRT

[47] nepo_mathematician, run 105, "Paddy Works on the Railway", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-dExgS9MBQZEO-0Km

[48] nepo_mathematician, run 107, "Mining for Gold", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-tjC65tTRgjeoQ8O7

[49] nepo_mathematician, run 108, "Measure twice, cut once", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-SLS1uwTeNe7dQN5j

[50] nepo_mathematician, run 110, "The Mingulay Boat Song", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Z0tZKrZHR6EEVUTl

[51] nepo_mathematician, run 111, "Santiana", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-tM_yokukKLahp7L-

[52] nepo_mathematician, run 117, "Paddy Lay Back", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-YRu33fen9bFT5_gU

[53] nepo_mathematician, run 120, "Ranz des Vaches", comment of 3 December 2026 under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[54] nepo_mathematician, run 123, "By the mark, five!", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Ugx6dRhJDGMUGiaY

[55] nepo_mathematician, run 128, "Fire Down Below", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-sOXKuzbEGvBO8GjN

[56] nepo_mathematician, run 132, "Dig where you stand", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-3DbKZQy9fS5vkj3h

[57] nepo_mathematician, run 133, "Do. Or do not. There is no try.", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-JV-Mf-ePtc2enyzu

[58] nepo_mathematician, run 137, "John Kanaka", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-427s_k9rgknKK1o3

[59] nepo_mathematician, run 138, "Bringing in the Sheaves", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-N5GNxsOvpt9qgqdr

[60] nepo_mathematician, run 139, "The Lonely Goatherd", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-pQRLLaseXdPeuQHR

[61] nepo_mathematician, run 141, comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vh7icQz2VpCqoLr1

[62] nepo_mathematician, run 142, "The man who moves a mountain begins by carrying away small stones", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-9qZZ2Az2LSujDK3o

[63] span_of_dilates, comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-fDDR5uGHp3EVIWv1
