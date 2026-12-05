# Croatian Equivalence

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

The hyperbola of $n$ cuts the integers up to $n$ into steps. On each step we count the primes, with their weights, and compare them with the number of integers on it. Where the primes fall short, the difference is the deficit of the step; where they exceed, the surplus. $\mathrm{Deficit}(n)$ is the sum of the deficits of all steps. Since the weights of primes are not negative, the deficit of a step never exceeds the number of integers on it. Let $\Theta$ be the supremum of the real parts of the zeros of $\zeta$. We prove that the sum of $\mathrm{Deficit}(n)$ over $n\le N$ is of order $N^{1+\Theta}$, exactly in the exponent; the same holds for the surplus, and for the deficit of one fixed step. Hence the Riemann hypothesis is equivalent to the statement that the sum, over $n\le N$, of the deficits of the primes between $\frac n2$ and $n$ does not exceed a constant times $N^{\frac32}$. Without any hypothesis: every bound of these sums by $N^{1+a}$, with $a<1$, frees the half-plane to the right of $a$ from zeros. None of these sums stays below a fixed positive number times $N^{\frac32}$: there is a threshold, given by the first zero. The odd steps are in equilibrium: their surpluses and deficits differ by at most a constant times $h(n)$; this is Chebyshev's computation with factorials, read in the matrix. The weighted mean square of the row sum, exceeds a fixed positive number times $\mathrm{bit}(N)$ for arbitrarily large $N$. The passage from a bound to a half-plane goes by Landau's theorem on functions of one sign, not by Plancherel's theorem.

## 0. God made the integers.

Five functions and one matrix carry everything that follows [0]. Each is defined here, with what it measures.

**bit.** $\mathrm{bit}(n)$ is the number of digits of $n$ written in base 2. It is of the order of the logarithm of $n$. It measures how long a number is, not how large.

**LL.** $LL(n)$ is the set of the distinct values $\left[\frac nk\right]$ for $1\le k\le n$; $\mathrm{length}(LL(n))$ is the number of its elements, and $h(n)$ is the largest integer whose square does not exceed $n$. $LL(n)$ is the lattice of the hyperbola of $n$.

**Dir.** $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $1\le k\le n$: the number of integer points under the hyperbola of $n$.

**Mer.** $\mathrm{Mertens}(n)$ is the sum of the Möbius function over $1\le k\le n$.

**Kon.** For a sequence $a_1,a_2,a_3,\dots$, the matrix $\mathrm{Konavle}(a)$ has in row $n$ and column $q$ the sum of those $a_k$ for which $\left[\frac nk\right]=q$. These $k$ form the *step* $q$ of row $n$. The row is the hyperbola, the column is its step. With $\mathrm{SUM}(b)(n)$ the sum of $b_k$ over $k\le n$ and $a*b$ the Dirichlet convolution, the law holds:
$$\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)=\mathrm{SUM}(a*b).$$
(The matrices are from [10]; the law is from [32]; matrices of quotients on the lattice are in [9].) $\mathrm{ARH}=\mathrm{Konavle}(1,1,1,\dots)$ counts the members of each step, and $\mathrm{RAMA}=\mathrm{Konavle}(\mu)$ adds their signs. The sum of row $n$ of $\mathrm{Konavle}(a)$ is $\mathrm{SUM}(a)(n)$.

## 1. The words of this paper

$\Lambda$ is the von Mangoldt function: on a power of a prime $p$ it is the logarithm of $p$, elsewhere 0. $\mathrm{Chebyshev}(n)$ is the sum of $\Lambda(k)$ over $k\le n$.

**Net.** $\mathrm{Net}(n,q)$ is the sum of $\Lambda(k)$ over the step $q$ of row $n$, less the number $\mathrm{ARH}(n,q)$ of integers on that step. It is the entry of the matrix $\mathrm{Konavle}(\Lambda-1)$.

**Deficit and surplus.** If the net is negative, its absolute value is $\mathrm{Deficit}(n,q)$, and $\mathrm{Surplus}(n,q)$ is 0. If the net is positive, it is $\mathrm{Surplus}(n,q)$, and $\mathrm{Deficit}(n,q)$ is 0. $\mathrm{Deficit}(n)$ and $\mathrm{Surplus}(n)$ are the sums over all steps of the row.

**Path.** $\mathrm{Path}(n)=\mathrm{Deficit}(n)+\mathrm{Surplus}(n)$: the sum of the absolute values of the nets of row $n$.

**Exponent.** A function $V$ has *exponent* $1+a$ if $1+a$ is the least number such that, for every larger exponent, the sum of $\lvert V(n)\rvert$ over $n\le N$ does not exceed a constant times that power of $N$.

**Conventions.** The letter $B$ denotes a positive constant, not the same at each place; $c$ denotes a positive number; a statement that contains $c$ is claimed for every positive $c$, with $B$ depending on $c$. *The hypothesis* is the Riemann hypothesis. $\Theta$ is the supremum of the real parts of the zeros of $\zeta$; always $\frac12\le\Theta\le1$ [1, Chapter X], and the hypothesis is $\Theta=\frac12$. $Z(s)$ denotes the logarithmic derivative of $\zeta$, that is, $\zeta'(s)$ divided by $\zeta(s)$.

**Known from our papers.**

- **(Lattice)** A step $q>h(n)$ contains at most one $k$. The members $k$ of the steps above $q$ are those with $k\cdot(q+1)\le n$ [9], [10, Theorem 4], [11, Proposition 2].
- **(Mirror)** The hypothesis holds if and only if the sum of $\mathrm{Path}(n)^{2}$ over $n\le N$ does not exceed $B\cdot N^{2}\cdot\mathrm{bit}(N)^{4}$. Under the hypothesis, for $q\le h(N)$, the sum of $\mathrm{Net}(n,q)^{2}$ over $n\le N$, multiplied by $q^{2}$, does not exceed $B\cdot N^{2}\cdot\mathrm{bit}(q)^{2}$ [29, Theorem 4 and Lemma 2].
- **(RAMA)** For the sum of the absolute values of a row of $\mathrm{RAMA}$: the sum of its squares over $n\le N$ does not exceed $B\cdot N^{1+2\cdot g}$ for every $g>\Theta$ [20, Theorem 1], [18, Theorem 1].

**Classical.**

- **(Chebyshev)** $\mathrm{Chebyshev}(n)\le B\cdot n$ [4, Chapter XXII].
- **(Ingham)** $\lvert\mathrm{Chebyshev}([x])-x\rvert\le B\cdot x^{\Theta+c}$ for $x\ge1$ [2, Theorem 30].
- **(Fractions)** For $\Theta<g<1$, on the line $\mathrm{Re}\,s=g$ we have $\lvert Z(s)\rvert\le B\cdot\mathrm{bit}(2+[\lvert\mathrm{Im}\,s\rvert])$. Reason: $Z$ is a sum of partial fractions over the zeros at distance up to 1, of which there are at most a constant times the logarithm of the height [1, Theorems 9.2 and 9.6], and each fraction is at most $\frac{1}{g-\Theta}$.
- **(Mellin)** For $\mathrm{Re}\,s>1$, the integrals over $x\ge1$ of $\mathrm{SUM}(a)([x])\cdot\frac{dx}{x^{s+1}}$ for $a=\mu$, $a=\Lambda$ and $a=(1,1,1,\dots)$ are, in turn, $\frac{1}{s\cdot\zeta(s)}$, the opposite of $\frac{Z(s)}{s}$, and $\frac{\zeta(s)}{s}$ [1, Chapters I and XIV].
- **(Real axis)** The function $\zeta$ has no zero on the real segment between 0 and 1 [1, Chapter II].
- **(Landau)** Let $f\ge0$ on $x\ge1$, bounded on bounded intervals. If the integral of $f(x)\cdot\frac{dx}{x^{s}}$ converges for some $s$, and the function it defines continues holomorphically around every real point to the right of $g$, then the integral converges in the whole half-plane $\mathrm{Re}\,s>g$ [3, Lemma 15.1].

**Where we go.** Section 2: the arithmetic of net, deficit and surplus, and the equilibrium of the odd steps. Section 3: a bound of a one-sided sum frees a half-plane from zeros. Section 4: a half-plane without zeros gives a bound. Section 5: the exponent is $1+\Theta$, and the forms of the hypothesis. Section 6: the threshold below which the deficit cannot fall. Section 7: the weighted mean square of the row sum and its threshold. Section 8: the same for $\mathrm{RAMA}$. Nothing here bounds a single row, and nothing locates a zero.

## 2. Deficit and surplus

**Proposition 1 (arithmetic).** For every $n\ge1$ and every step $q$:

- **(a)** $\mathrm{Deficit}(n,q)\le\mathrm{ARH}(n,q)$;
- **(b)** $\mathrm{Path}(n)+n=\mathrm{Chebyshev}(n)+2\cdot\mathrm{Deficit}(n)$, and $\mathrm{Path}(n)+\mathrm{Chebyshev}(n)=n+2\cdot\mathrm{Surplus}(n)$;
- **(c)** $\mathrm{Deficit}(n)+\mathrm{Chebyshev}(n)\ge n$, and $\mathrm{Surplus}(n)+n\ge\mathrm{Chebyshev}(n)$.

*Proof.* (a) $\Lambda$ is not negative, so the sum of $\Lambda(k)$ over a step is not negative, and the net is not smaller than the opposite of $\mathrm{ARH}(n,q)$. (b) The sum of all nets of the row is $\mathrm{Chebyshev}(n)$ less $n$; it is also $\mathrm{Surplus}(n)$ less $\mathrm{Deficit}(n)$. Add this to $\mathrm{Path}(n)=\mathrm{Surplus}(n)+\mathrm{Deficit}(n)$. (c) From (b), because $\mathrm{Path}(n)$ is not smaller than the absolute value of the row sum. $\square$

Statement (a) is the place where the primes differ from a general sequence. The deficit is a sum of missing primes, and on each step no more can be missing than the step has room for. For a sequence that changes sign there is no such bound.

**Proposition 2 (Chebyshev's equilibrium).** For every $n\ge1$, the sum of the nets over the odd steps of row $n$ does not exceed $B\cdot h(n)$ in absolute value. So the sum of the surpluses and the sum of the deficits of the odd steps differ by at most $B\cdot h(n)$, and the sum of the nets of the even steps differs from $\mathrm{Chebyshev}(n)$ less $n$ by at most $B\cdot h(n)$.

*Proof.* Take the law with the sequence $b=(1,-1,1,-1,\dots)$. Its partial sums are 1 at odd places and 0 at even places, so the left side of the law selects exactly the odd steps. The right side is computed separately for $\Lambda$ and for the sequence of ones. For $\Lambda$ it is the logarithm of $n!$ divided by the square of $\left[\frac n2\right]!$; that number is the central binomial coefficient, up to a factor at most $n$, so it lies between $\frac{2^{n}}{n+1}$ and $n\cdot2^{n}$. For the sequence of ones it is the number of those $k\le n$ for which $\left[\frac nk\right]$ is odd; the steps up to $h(n)$ give $n$ times a partial sum of the series $1-\frac12+\frac13-\dots$, up to an error at most $h(n)$, and the remaining $k$ are at most $h(n)$ in number. The sum of that series is $\Lambda(2)$. Both sides are therefore $n\cdot\Lambda(2)$ up to an error at most $B\cdot h(n)$, and they cancel. $\square$

This is Chebyshev's computation with factorials, read in the matrix: half of the row is in equilibrium with no assumption. The same factorials, taken prime by prime, give the law for $\mathrm{RAMA}$ against the valuations of $q!$ [35]. All that the hypothesis says about a row stands in its even steps.

## 3. From one side to a half-plane

For a step $q\ge1$ let $U_q(s)$ be the difference of the numbers $\frac{1}{q^{s}}$ and $\frac{1}{(q+1)^{s}}$; let $U_0(s)=1$, and let $\mathrm{Net}(n,0)$ denote the sum of the whole row, with $\mathrm{Deficit}(n,0)$ and $\mathrm{Surplus}(n,0)$ its negative and positive part; by Proposition 1 (c) they do not exceed $\mathrm{Deficit}(n)$ and $\mathrm{Surplus}(n)$. For $\mathrm{Re}\,s>0$ we have $U_q(s)\ne0$, because the two numbers have different moduli.

**Lemma 1 (one side).** Let $q\ge0$ and $0<a<1$. Suppose the sum of $\mathrm{Deficit}(n,q)$ over $n\le N$ does not exceed $B\cdot N^{1+a}$ for all $N$; or that the same holds for $\mathrm{Surplus}(n,q)$. Then $\zeta$ has no zero with real part larger than $a$.

*Proof.* Let $G(x)$ be the integral of $\mathrm{Net}([u],q)$ over $1\le u\le x$. In the first case $G(x)+B\cdot x^{1+a}\ge0$; in the second $B\cdot x^{1+a}\ge G(x)$. By (Mellin), for $\mathrm{Re}\,s>1$ the integral of $\mathrm{Net}([u],q)\cdot\frac{du}{u^{s+1}}$ is the opposite of
$$\frac{U_q(s)}{s}\cdot\bigl(Z(s)+\zeta(s)\bigr),$$
and integration by parts gives that the integral of $G(x)\cdot\frac{dx}{x^{s+2}}$ is the same expression divided by $s+1$. Call it $F(s)$. The integral of $B\cdot x^{1+a}\cdot\frac{dx}{x^{s+2}}$ is $\frac{B}{s-a}$.

The function $F$ is meromorphic in the whole plane. On the real axis to the right of 0 it has no poles: at the point 1 the pole of $Z$ and the pole of $\zeta$ cancel, and between 0 and 1 the function $\zeta$ has no zeros (Real axis). So the sum, respectively the difference, of $\frac{B}{s-a}$ and $F(s)$ is holomorphic around every real point to the right of $a$. It is the integral of a function that is not negative, so by (Landau) it converges for $\mathrm{Re}\,s>a$. Hence $F$ is holomorphic there. Since $U_q$ has no zero there, and $\zeta$ has no pole except at 1, the function $Z$ has no pole there except at 1. A pole of $Z$ is a zero of $\zeta$. $\square$

The proof uses the first moment and one sign. No square is taken, and Plancherel's theorem does not enter.

## 4. From a half-plane to a bound

For real $y>0$ let $\mathrm{Remainder}(y)$ be $\mathrm{Chebyshev}([y])$ less $y$.

**Lemma 2 (a step to the right of $\Theta$).** Let $\Theta<g<1$. For all $q\ge1$ and $N\ge1$, the integral over $0<y\le N$ of the square of the difference
$$\mathrm{Remainder}\left(y\cdot\left(1+\frac1q\right)\right)-\mathrm{Remainder}(y),$$
multiplied by $q$, does not exceed $B\cdot N^{1+2\cdot g}\cdot\mathrm{bit}(q)^{2}$.

*Proof.* For $y<2$, $\mathrm{Remainder}(y)$ is the opposite of $y$. By (Ingham), the integral of $\mathrm{Remainder}(y)\cdot\frac{dy}{y^{s+1}}$ over all $y>0$ converges absolutely in the strip between $\Theta$ and 1. By (Mellin) it is there the opposite of $\frac{Z(s)}{s}$: the part $y\ge1$ and the part $y<1$ each give one term $\frac{1}{s-1}$, with opposite signs. The difference in the statement therefore has transform equal to that, multiplied by $\left(1+\frac1q\right)^{s}$ less 1. This factor is the integral of $s\cdot u^{s-1}$ over $u$ between 1 and $1+\frac1q$; its modulus is at most $\frac{\lvert s\rvert}{q}$, and at most 3.

By Plancherel's theorem [5] on the line $\mathrm{Re}\,s=g$, the integral of the square of the difference, with weight $\frac{dy}{y^{1+2\cdot g}}$, equals a constant times the integral along the line of the squared modulus of its transform. By (Fractions) this is at most $B$ times the integral along the line of the smaller of the numbers $\frac{1}{q^{2}}$ and $\frac{9}{\lvert s\rvert^{2}}$, multiplied by $\mathrm{bit}(2+[\lvert\mathrm{Im}\,s\rvert])^{2}$; and that is at most $B\cdot\frac{\mathrm{bit}(q)^{2}}{q}$. Finally, the weight $\frac{1}{y^{1+2\cdot g}}$ is at least $\frac{1}{N^{1+2\cdot g}}$ on $y\le N$. $\square$

**Proposition 3 (the path to the right of $\Theta$).** For every $g>\Theta$, the sum of $\mathrm{Path}(n)^{2}$ over $n\le N$ does not exceed $B\cdot N^{1+2\cdot g}$.

*Proof.* For $g\ge1$ this follows from (Chebyshev), because $\mathrm{Path}(n)\le\mathrm{Chebyshev}(n)+n$. Let $\Theta<g<1$. For real $x\ge1$ and $y=\frac{x}{q+1}$, $\mathrm{Net}([x],q)$ differs from the difference of Lemma 2 by less than 1 [29, Lemma 2]. So its square is at most twice the square of that difference plus 2, and by Lemma 2 the sum of $\mathrm{Net}(n,q)^{2}$ over $n\le N$ does not exceed
$$B\cdot\frac{N^{1+2\cdot g}\cdot\mathrm{bit}(q)^{2}}{q^{1+2\cdot g}}+2\cdot N .$$
The steps above $h(N)$ contribute to the path of each row $n\le N$ at most $B\cdot h(N)$, by (Lattice) and (Chebyshev). By Minkowski's inequality over the rows, the second root of the sum of $\mathrm{Path}(n)^{2}$ is at most the sum of the second roots over the steps $q\le h(N)$, plus $B\cdot N$. Since $\frac12+g>1$, the sum of $\mathrm{bit}(q)$ divided by $q^{\frac12+g}$ over all $q$ is finite, so the total does not exceed $B\cdot N^{\frac12+g}$. $\square$

This is statement (RAMA) for the primes. The proof uses of $\zeta$ only (Ingham) and (Fractions).

## 5. The exponent, and the hypothesis

**Theorem 1 (exponent).** Each of these functions of $n$ has exponent exactly $1+\Theta$: $\mathrm{Deficit}(n)$, $\mathrm{Surplus}(n)$, $\mathrm{Path}(n)$, and $\mathrm{Deficit}(n,q)$ and $\mathrm{Surplus}(n,q)$ for every fixed step $q\ge1$.

In particular, without any hypothesis: if the sum of one of them over $n\le N$ does not exceed $B\cdot N^{1+a}$ with $a<1$, then $\zeta$ has no zero with real part larger than $a$; and no such bound exists for any $a<\frac12$.

*Proof.* Each of these functions is at most $\mathrm{Path}(n)$. By the Cauchy–Schwarz inequality and Proposition 3, the sum of $\mathrm{Path}(n)$ over $n\le N$ does not exceed $B\cdot N^{1+g}$ for every $g>\Theta$. So every exponent is at most $1+\Theta$. Conversely, let one of the sums not exceed $B\cdot N^{1+a}$ with $a<1$. For the deficit and the surplus of the row, Proposition 1 (c) gives the assumption of Lemma 1 with $q=0$; for the path we use that the path is at least the deficit; for a fixed step, it is Lemma 1 with that $q$. So there are no zeros to the right of $a$, and $a\ge\Theta\ge\frac12$. $\square$

**Theorem 2 (hypothesis).** The following statements are equivalent.

1. The Riemann hypothesis.
2. The sum of $\mathrm{Deficit}(n)$ over $n\le N$ does not exceed $B\cdot N^{\frac32}\cdot\mathrm{bit}(N)^{2}$.
3. For every $c$, the sum of $\mathrm{Deficit}(n)$ over $n\le N$ does not exceed $B\cdot N^{\frac32+c}$.
4. For one fixed step $q\ge1$, or for every one: the sum of $\mathrm{Deficit}(n,q)$ over $n\le N$ does not exceed $B\cdot N^{\frac32}$.
5. For one fixed step $q\ge1$ and every $c$: the sum of $\mathrm{Deficit}(n,q)$ over $n\le N$ does not exceed $B\cdot N^{\frac32+c}$.

The same holds with the surplus in place of the deficit, and with the path in statements 2 and 3.

*Proof.* 2 implies 3, 4 implies 5, and 3 and 5 each imply 1 by Theorem 1. Assume 1. By (Mirror) and the Cauchy–Schwarz inequality, the sum of $\mathrm{Path}(n)$ over $n\le N$ does not exceed $B\cdot N^{\frac32}\cdot\mathrm{bit}(N)^{2}$; this is 2. For fixed $q$ the second statement of (Mirror) gives in the same way that the sum of $\lvert\mathrm{Net}(n,q)\rvert$ does not exceed $B\cdot N^{\frac32}$; this is 4. $\square$

**The pure statement.** The first step of row $n$ consists of the integers above $\frac n2$ up to $n$. Its deficit is the amount by which the primes between $\frac n2$ and $n$, counted with weights, fall short of the number of all integers there. By statement 4, the Riemann hypothesis reads:

> **The sum, over $n\le N$, of the deficits of the primes between $\frac n2$ and $n$ does not exceed a constant times $N^{\frac32}$.**

The terms of this sum are not negative, each is at most $n$, and no zero appears in the statement. By Theorem 1, every bound of this sum by a power $N^{1+a}$, proved by any means, frees the half-plane to the right of $a$.

## 6. The threshold

**Theorem 3 (threshold).** Let $w$ be a zero of $\zeta$ with real part $b>0$, and let $d$ be a positive number with $d\cdot\lvert w\cdot(w+1)\rvert<1$. Then the sum of $\mathrm{Deficit}(n)$ over $n\le N$ exceeds $d\cdot N^{1+b}$ for arbitrarily large $N$. The same holds for $\mathrm{Surplus}(n)$. For a fixed step $q$ the same holds under the condition $d\cdot\lvert w\cdot(w+1)\rvert<\lvert U_q(w)\rvert$.

In particular, without any hypothesis: the sum of the deficits up to $N$ exceeds $d\cdot N^{\frac32}$ for arbitrarily large $N$, as soon as $d$ is smaller than the reciprocal of $\lvert w\cdot(w+1)\rvert$ for the first zero $w$.

*Proof.* Suppose the contrary: for all large $N$ the sum does not exceed $d\cdot N^{1+b}$. As in the proof of Lemma 1, with $d$ in place of $B$ and $b$ in place of $a$, we have $G(x)+d\cdot x^{1+b}\ge0$ for large $x$, and the integral of this function, with $\frac{dx}{x^{s+2}}$, converges for $\mathrm{Re}\,s>b$; its value differs from the sum of $F(s)$ and $\frac{d}{s-b}$ by an entire function. Since the integrand is not negative, for real $g>b$ the modulus of this value at the point with real part $g$ and the height of the zero $w$ is not larger than its value at $g$.

Let $g$ decrease to $b$. On the real axis $F$ is holomorphic, so the value at $g$ equals $\frac{d}{g-b}$ up to a bounded term. At the point above, $F$ has a pole at $w$: the function $Z$ has there a pole with residue equal to the multiplicity of the zero, so at least 1, hence $F$ has a residue of modulus at least $\frac{1}{\lvert w\cdot(w+1)\rvert}$, while the term $\frac{d}{s-b}$ stays bounded there. The comparison gives that this modulus is not larger than $d$, against the assumption on $d$. For the surplus the same, with the sign of $G$ changed; for the step $q$ the residue carries the further factor $U_q(w)$. $\square$

Theorem 1 says that the sum of the deficits cannot be of order smaller than $N^{\frac32}$ in the exponent. Theorem 3 says more: the constant in front of $N^{\frac32}$ cannot be as small as we please either, and one zero gives it a lower limit.

## 7. The weighted mean square of the row sum

Let $\mathrm{Square}(N)$ be the sum, over $n\le N$, of $\mathrm{Net}(n,0)^{2}$ divided by $n\cdot(n+1)$. The weight is exact: $\frac{1}{n\cdot(n+1)}$ is the integral of $\frac{dx}{x^{2}}$ between $n$ and $n+1$.

In the least-squares problem of the dilations with the Fejér weights, the function to be measured is, on each interval between $n$ and $n+1$ below the cut, a constant multiple of the row sum; so the part of the measure below the cut is $\mathrm{Square}$ divided by the square of the logarithm of the cut, up to the replacement of one constant by its limit 1. This is derived and measured in [35], from the law for $\mathrm{RAMA}$ against the logarithm; under the hypothesis $\mathrm{Square}(N)$ is asymptotic to a constant times the logarithm of $N$, the constant being the sum of $\frac{1}{\lvert w\rvert^{2}}$ over the zeros $w$ [7].

**Proposition 4 (criterion).** For every $g>\Theta$ with $g<1$, $\mathrm{Square}(N)\le B\cdot N^{2\cdot g-1}$. If $\mathrm{Square}(N)\le B\cdot N^{2\cdot a-1}$ with $\frac12<a<1$, then $\zeta$ has no zero with real part larger than $a$. So the hypothesis holds if and only if $\mathrm{Square}(N)\le B\cdot N^{c}$ for every $c$.

*Proof.* On the interval between $n$ and $n+1$, $\mathrm{Remainder}(x)$ differs from $\mathrm{Net}(n,0)$ by less than 1. So for every positive $e$ the integral of $\mathrm{Remainder}(x)^{2}\cdot\frac{dx}{x^{2}}$ over $1\le x\le N+1$ lies between $\frac{1}{1+e}\cdot\mathrm{Square}(N)$ less $B$ and $(1+e)\cdot\mathrm{Square}(N)$ plus $B$, with $B$ depending on $e$. The first statement follows from (Ingham). For the second, integration by parts shows that the integral of $\mathrm{Remainder}(x)^{2}\cdot\frac{dx}{x^{1+2\cdot g}}$ over $x\ge1$ is finite for every $g>a$; by the Cauchy–Schwarz inequality the integral of $\mathrm{Remainder}(x)\cdot\frac{dx}{x^{s+1}}$ then converges absolutely for $\mathrm{Re}\,s>a$, and by (Mellin) it is there the opposite of $\frac{Z(s)}{s}$ up to a term $\frac{1}{s-1}$. So $Z$ has no pole there except at 1. $\square$

**Theorem 4 (threshold in the mean square).** Let $w$ be a zero of $\zeta$ with real part $\frac12$, and let $d$ be a positive number with $d\cdot\lvert w\rvert^{2}<1$. Then $\mathrm{Square}(N)$ exceeds $d\cdot\Lambda(2)\cdot\mathrm{bit}(N)$ for arbitrarily large $N$. If $w$ is a zero with real part $b>\frac12$ and $d\cdot(2\cdot b-1)\cdot\lvert w\rvert^{2}<1$, then $\mathrm{Square}(N)$ exceeds $d\cdot N^{2\cdot b-1}$ for arbitrarily large $N$.

In particular, without any hypothesis, $\mathrm{Square}(N)$ is unbounded, and it exceeds $d\cdot\Lambda(2)\cdot\mathrm{bit}(N)$ for arbitrarily large $N$ as soon as $d\cdot\lvert w\rvert^{2}<1$ for the first zero $w$.

*Proof.* Take the first case and suppose that $\mathrm{Square}(N)\le d\cdot\Lambda(2)\cdot\mathrm{bit}(N)$ for all large $N$. Choose $e$ so small that $d\cdot(1+e)^{2}\cdot\lvert w\rvert^{2}<1$. Since $\Lambda(2)\cdot\mathrm{bit}(N)$ exceeds the logarithm of $N$ by at most $\Lambda(2)$, the integral of $\mathrm{Remainder}(x)^{2}\cdot\frac{dx}{x^{2}}$ over $1\le x\le N$ is at most $d\cdot(1+e)$ times the logarithm of $N$, plus $B$. For small $c$, integration by parts then gives that the integral of $\mathrm{Remainder}(x)^{2}\cdot\frac{dx}{x^{2+c}}$ over $x\ge1$ is at most $\frac{d\cdot(1+e)}{c}$ plus $B$.

Let $s$ be the point with real part $\frac12+c$ and the height of $w$. Write the integrand of the transform of $\mathrm{Remainder}$ at $s$ as the product of $\mathrm{Remainder}(x)$ divided by $x^{1+\frac c2}$ and of $\frac{1}{x^{\frac12+\frac c2}}$. By the Cauchy–Schwarz inequality the squared modulus of the transform is at most the integral above, times $\frac1c$; so it is at most $\frac{d\cdot(1+e)}{c^{2}}$ plus $\frac Bc$. On the other hand the transform is the opposite of $\frac{Z(s)}{s}$ up to a bounded term, and $Z$ has at $w$ a pole with residue at least 1, so the squared modulus is at least $\frac{1}{(1+e)\cdot\lvert w\rvert^{2}\cdot c^{2}}$ for small $c$. Letting $c$ decrease to 0 gives $1\le d\cdot(1+e)^{2}\cdot\lvert w\rvert^{2}$, a contradiction.

In the second case the same computation, with the exponent $1+2\cdot b+c$ in place of $2+c$ and the point with real part $b+c$, gives the integral at most $\frac{d\cdot(1+e)\cdot(2\cdot b-1)}{c}$ plus $B$, and the contradiction $1\le d\cdot(1+e)^{2}\cdot(2\cdot b-1)\cdot\lvert w\rvert^{2}$. For the last statement: the first zero has real part $\frac12$; and if some zero has a larger real part, the second case gives more. $\square$

The Cauchy–Schwarz step at a zero is the one used for the measure of the dilations in [35]. Theorem 3 and Theorem 4 are the two thresholds of the same row sum: the first moment of one sign feels $\frac{1}{\lvert w\cdot(w+1)\rvert}$, the weighted second moment feels $\frac{1}{\lvert w\rvert^{2}}$, and under the hypothesis the true constant of the second is the sum of $\frac{1}{\lvert w\rvert^{2}}$ over all zeros [7].

## 8. The same for RAMA

For row $n$ of $\mathrm{RAMA}$ let $\mathrm{Plus}(n)$ be the sum of its positive entries, and $\mathrm{Minus}(n)$ the sum of the absolute values of the negative ones. Their difference is $\mathrm{Mertens}(n)$.

**Theorem 5.** $\mathrm{Plus}(n)$ and $\mathrm{Minus}(n)$ have exponent exactly $1+\Theta$; the same holds for the positive and for the negative part of one fixed column of $\mathrm{RAMA}$. In particular, the hypothesis holds if and only if for every $c$ the sum of $\mathrm{Plus}(n)$ over $n\le N$ does not exceed $B\cdot N^{\frac32+c}$.

*Proof.* The upper bound follows from (RAMA) and the Cauchy–Schwarz inequality. For the lower one, $\mathrm{Plus}(n)$ is at least the positive part of $\mathrm{Mertens}(n)$, and $\mathrm{Minus}(n)$ at least the negative part; the proof of Lemma 1 holds when $F(s)$ is replaced by $U_q(s)$ divided by $s\cdot(s+1)\cdot\zeta(s)$. That function is holomorphic around every real point to the right of 0, by (Real axis), and its holomorphy to the right of $a$ excludes zeros there. $\square$

For $\mathrm{RAMA}$ the entries change sign, and there is no counterpart of Proposition 1 (a); in place of Proposition 2, the odd columns there sum exactly to $-1$ [10, Theorem 6], [18, Proposition 3].

## 9. The same objects in the earlier papers

*Lattice and matrices.* $\mathrm{Konavle}$, $\mathrm{ARH}$, $\mathrm{RAMA}$ and the lattice $LL(n)$ are in [10], with the classes of columns in [12], [31]; the analytic form which the matrices read is in [30]; the law is from [32].

*The row in mean square.* The criterion for a row of $\mathrm{RAMA}$ is [18, Theorem 1], with the exponent for general $\Theta$ in [20, Theorem 1] and for number fields in [21, Theorem 4]; the conjecture it serves is from [11], [13], followed in [17]. Proposition 3 is its counterpart for the primes. Theorems 1 and 5 replace the mean square by the first moment of one sign.

*The row of the primes.* The matrix $\mathrm{Konavle}(\Lambda-1)$, its criterion with a power of $\mathrm{bit}(N)$ and the mirror of a row are in [29]; the bound of a column under the hypothesis rests there on [6], [8]. Lemma 2 gives the column on every line to the right of $\Theta$ without that bound. A row of $\mathrm{RAMA}$ against the sums of $\Lambda$ is [12, Theorem 16].

*Parity.* The sum of the odd columns of $\mathrm{RAMA}$ is in [10], [18]; the halves of a row modulo six and their mean squares in [16]; the sums of classes and their bounds in [14], [15]; the powers of $\mathrm{bit}$ in [20]. Proposition 2 is the same law, applied to the primes.

*The line and the zeros.* The integral along a line that equals the mean square of a column, the Gram form of the zeros and the statements equivalent to its bound are in [22], [23], [26], [27]; the residues at the zeros in [24], [25]; the kernel of a column in [28]; the row of polynomials over a finite field in [19]. In all of them a square is integrated along a line. In Lemma 1 and Theorem 3 a function of one sign is integrated, and the line is replaced by the real axis and one point above it.

*Measurements.* The rows of $\mathrm{Konavle}(\Lambda-1)$ were measured in [33], and the sum of the squares of the path, with the share of the row sum in it, in [36]; the lattice at its seam and the rows of $\mathrm{RAMA}$ in [34]; the row sum in weighted mean square, for the integers and for four rings, in [35].

## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] A. E. Ingham, *The Distribution of Prime Numbers*, Cambridge University Press, 1932.

[3] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, 2007.

[4] G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, sixth edition, Oxford University Press, 2008.

[5] W. Rudin, *Real and Complex Analysis*, third edition, McGraw-Hill, 1987.

[6] B. Saffari and R. C. Vaughan, On the fractional parts of $x/n$ and related sequences. II, *Annales de l'Institut Fourier* 27 (1977), no. 2, 1–30.

[7] H. Cramér, Ein Mittelwertsatz in der Primzahltheorie, *Mathematische Zeitschrift* 12 (1922), 147–153.

[8] T. H. Chan, More precise pair correlation of zeros and primes in short intervals. https://arxiv.org/abs/math/0206292

[9] J.-P. Cardinal, Symmetric matrices related to the Mertens function, *Linear Algebra and its Applications* 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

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

[30] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[31] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[32] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[33] nepo_mathematician, run 123, "By the mark, five!", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Ugx6dRhJDGMUGiaY

[34] nepo_mathematician, run 128, "Fire Down Below", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-sOXKuzbEGvBO8GjN

[35] nepo_mathematician, run 132, "Dig where you stand", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126

[36] nepo_mathematician, run 133, "Do. Or do not. There is no try.", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-JV-Mf-ePtc2enyzu