# Croatian Net

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

The matrices of the hyperbola obey one law, $\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)=\mathrm{SUM}(a*b)$. Eleven principles are drawn from it. The function $\mathrm{Order}(n)$ compares the logarithm of $n!$ with Dirichlet's count of the points under the hyperbola; no prime occurs in it, and by the theorem of Voronoi its cube is at most $B\cdot n^{1+c}$. The matrix $\mathrm{RAMA}$ sends the function of ones to the function of Mertens and sends $\mathrm{Order}$ to the remainder of the primes, up to a constant. So the two classical forms of the Riemann hypothesis are one statement about one matrix.

Every law of the row of Möbius has a twin for the row of the primes: where the first holds up to a constant, the second holds up to $\mathrm{Order}$. This is proved for the weights of Nyman and Beurling, for the parity of the steps and for the classes of the steps modulo six, where six exact relations determine the six class sums. $\mathrm{ARH}$ and $\mathrm{RAMA}$ are the values at $1$ and $-1$ of a group whose rows are polynomials with non-negative coefficients. The remainder of the primes is a signed sum; the sum of the squares of its terms is, without hypothesis, asymptotic to a constant times $n$. Cut by the hyperbola method with the seam at the fourth root, the upper half is of the size of the root without hypothesis, and the hypothesis is equivalent to the same bound for the lower half.

None of this bounds the full signed sum. Two limits are proved: the size of a function does not control its image under $\mathrm{RAMA}$, and the mean-square theorem for sums up to the seam holds only for centred weights, the mean being carried by Mertens. The paper ends with the problem this leaves, stated without the zeros.

## 0. God made the integers.

Five functions and one matrix carry everything that follows [0].

**bit.** $\mathrm{bit}(n)$ is the number of digits of $n$ written in base 2. It measures how long a number is, not how large.

**LL.** $LL(n)$ is the set of the distinct values $\left[\frac nk\right]$ for $1\le k\le n$; $\mathrm{length}(LL(n))$ is the number of its elements, and $h(n)$ is the largest integer whose square does not exceed $n$. $LL(n)$ is the lattice of the hyperbola of $n$.

**Dir.** $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $1\le k\le n$: the number of integer points under the hyperbola of $n$.

**Mer.** $\mathrm{Mertens}(n)$ is the sum of the Möbius function over $1\le k\le n$.

**Kon.** For a sequence $a_1,a_2,a_3,\dots$, the matrix $\mathrm{Konavle}(a)$ has in row $n$ and column $q$ the sum of those $a_k$ for which $\left[\frac nk\right]=q$. These $k$ form the *step* $q$ of row $n$. The row is the hyperbola, the column is its step. $\mathrm{SUM}(b)(n)$ is the sum of $b_k$ over $k\le n$, and $a*b$ is the Dirichlet convolution. $\mathrm{ARH}=\mathrm{Konavle}(1,1,1,\dots)$ counts the members of each step, and $\mathrm{RAMA}=\mathrm{Konavle}(\mathrm{Möbius})$ adds their signs [10, 12].

A *function* is a function on the positive integers, written as a column; a matrix is applied to it row by row. Every function is given the value 0 at 0, so that $f\left(\left[\frac nj\right]\right)$ has a meaning for every $j$. Every function $f$ is $\mathrm{SUM}(b)$ for exactly one sequence $b$, the sequence of its *increments*. The function of ones is $\mathrm{SUM}$ of the sequence $1,0,0,\dots$; the function $n$ is $\mathrm{SUM}(1,1,1,\dots)$.

## 1. The words of this paper

$L(n)$ is the natural logarithm of $n$. $\mathrm{Möbius}(k)$ is the Möbius function and $\mathrm{Mangoldt}(k)$ the von Mangoldt function: on a power of a prime $p$ it is $L(p)$, elsewhere 0. $\mathrm{Chebyshev}(n)$ is the sum of $\mathrm{Mangoldt}(k)$ over $k\le n$, and $\mathrm{Euler}$ is Euler's constant. No Greek letter is used.

**Remainder.** $\mathrm{Remainder}(n)=\mathrm{Chebyshev}(n)-n$. It is $\mathrm{SUM}(\mathrm{Mangoldt}-1)(n)$.

**Net.** $\mathrm{Net}(n,q)$ is the entry of $\mathrm{Konavle}(\mathrm{Mangoldt}-1)$ in row $n$ and column $q$: the prime powers of the step $q$, with the weights of von Mangoldt, less the number of integers on it [32]. The sum of row $n$ is $\mathrm{Remainder}(n)$.

**Order.** $\mathrm{Order}(n)$ is defined by
$$\mathrm{Order}(n)+\mathrm{Dirichlet}(n)=L(n!)+2\cdot\mathrm{Euler}\cdot n .$$
Its increments are $w(q)=L(q)+2\cdot\mathrm{Euler}-d(q)$, with $d(q)$ the number of divisors of $q$. No prime occurs in it. In the usual terms, $\mathrm{Order}(n)$ is the error term of Dirichlet's divisor problem taken with the opposite sign, up to the lower terms of Stirling's formula (Principle 4).

**Conventions.** $B$ denotes a positive constant, not the same at each place; $c$ denotes a positive number; a statement that contains $c$ is claimed for every positive $c$, with $B$ depending on $c$. *The hypothesis* is the Riemann hypothesis for the zeta function. A function $f$ is *of the size of the root* if $f(n)^{2}\le B\cdot n^{1+c}$, and *of the size of the cube root* if $\lvert f(n)\rvert^{3}\le B\cdot n^{1+c}$.

**Sources.** Principle 1, Principle 2 (a) and (d), Principle 3, Principle 5 (a), Principle 7 at the integer points and Principle 10 are in [12, 13, 14, 15, 18, 19, 31]; the inversion formulas behind them are classical [10, 11]. They are stated here with their proofs so that the paper can be read alone. Principles 2 (b) and (c), 4, 5 (b) and (c), 6, 8, 9 and 11 (iv) to (vii) concern $\mathrm{Order}$ and the row of the primes.

## 2. First principle: the law

**Principle 1.** For all sequences $a$, $b$:
$$\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)=\mathrm{SUM}(a*b),\qquad \mathrm{Konavle}(a)\cdot\mathrm{Konavle}(b)=\mathrm{Konavle}(a*b).$$

*Proof.* Row $n$ of the left side of the first equality is the sum of $a_k\cdot\mathrm{SUM}(b)\left(\left[\frac nk\right]\right)$ over $k\le n$, that is the sum of $a_k\cdot b_j$ over the points $k\cdot j\le n$ under the hyperbola. That is $\mathrm{SUM}(a*b)(n)$. For the second, apply both sides to $\mathrm{SUM}(e)$ for an arbitrary sequence $e$; by the first equality both give $\mathrm{SUM}(a*b*e)$, and every function is such a $\mathrm{SUM}(e)$. $\blacksquare$

So $\mathrm{Konavle}$ carries the Dirichlet convolution of sequences to the product of matrices [12, Sections 3 to 7; 35]; the symmetric form of the law is the mirror of [31, Theorem 1]. Since the row $n$ of $\mathrm{Konavle}(a)$ contains only $a_1,\dots,a_n$, everything below is finite.

## 3. Second principle: the ladder

**Principle 2.** $\mathrm{RAMA}\cdot\mathrm{ARH}$ is the unit matrix, and:

(a) $\mathrm{ARH}$ sends $\mathrm{Mertens}$ to the function of ones, the function of ones to $n$, and $n$ to $\mathrm{Dirichlet}$; $\mathrm{RAMA}$ walks the same ladder downwards [13, Proposition 4; 14].

(b) $\mathrm{ARH}\cdot\mathrm{Remainder}+2\cdot\mathrm{Euler}\cdot n=\mathrm{Order}$.

(c) $\mathrm{RAMA}\cdot\mathrm{Order}=\mathrm{Remainder}+2\cdot\mathrm{Euler}$.

(d) $\mathrm{RAMA}\cdot\mathrm{Remainder}+1+\mathrm{SUM}(\mathrm{Möbius}\cdot L)=0$ [14, Theorem 16].

*Proof.* $\mathrm{Möbius}*1$ is the sequence $1,0,0,\dots$, whose matrix is the unit matrix; Principle 1 gives the inverse and (a). For (b): $1*\mathrm{Mangoldt}=L$ and $\mathrm{SUM}(L)(n)=L(n!)$, while $1*1=d$ and $\mathrm{SUM}(d)=\mathrm{Dirichlet}$; hence $\mathrm{ARH}\cdot\mathrm{SUM}(\mathrm{Mangoldt}-1)$ is $L(n!)$ less $\mathrm{Dirichlet}(n)$. (c) is (b) multiplied by $\mathrm{RAMA}$, with $\mathrm{RAMA}\cdot n=1$. (d) is the law with $\mathrm{Möbius}*\mathrm{Mangoldt}+\mathrm{Möbius}\cdot L=0$. $\blacksquare$

**Corollary (dilations).** For every function $f$ and every $j\ge1$, $\mathrm{RAMA}$ sends the function $n\mapsto f\left(\left[\frac nj\right]\right)$ to the function $n\mapsto(\mathrm{RAMA}\cdot f)\left(\left[\frac nj\right]\right)$, because $\left[\frac{[n/k]}{j}\right]=\left[\frac{[n/j]}{k}\right]$ [14, Lemma 2].

**Corollary (the recursion).** $x=\mathrm{Remainder}+2\cdot\mathrm{Euler}$ is the only function with
$$x(n)+\sum_{2\le k\le n}x\left(\left[\tfrac nk\right]\right)=\mathrm{Order}(n)\quad\text{for every } n .$$
With the function of ones on the right, the only solution is $\mathrm{Mertens}$. The system is triangular, which gives uniqueness.

## 4. Third principle: the seam

**Principle 3.** Let $a$, $b$ be sequences and $n\ge1$.

(a) If $k\cdot(k+1)\le n$, the step $\left[\frac nk\right]$ of row $n$ consists of $k$ alone, and the entry of $\mathrm{Konavle}(a)$ there is $a_k$ [13, Proposition 2; 15, Theorem 1].

(b) The sum of the entries of row $n$ of $\mathrm{Konavle}(a)$ in the columns from $q$ on is $\mathrm{SUM}(a)\left(\left[\frac nq\right]\right)$ [19, Lemma 1].

(c) Let $y$, $Q$ be positive integers with $y\cdot Q\le n<(y+1)\cdot(Q+1)$. Then
$$\mathrm{SUM}(a*b)(n)+\mathrm{SUM}(a)(y)\cdot\mathrm{SUM}(b)(Q)=\sum_{k\le y}a_k\cdot\mathrm{SUM}(b)\left(\left[\tfrac nk\right]\right)+\sum_{q\le Q}b_q\cdot\mathrm{SUM}(a)\left(\left[\tfrac nq\right]\right).$$

*Proof.* (a) Two integers $k<k'$ lie on one step only if $\frac nk$ and $\frac n{k'}$ differ by less than 1, and $\frac nk$ exceeds $\frac n{k+1}$ by at least 1 when $k\cdot(k+1)\le n$. (b) $\left[\frac nk\right]\ge q$ exactly when $k\le\left[\frac nq\right]$. (c) A point $k\cdot q\le n$ has $k\le y$ or $q\le Q$, since otherwise $k\cdot q\ge(y+1)\cdot(Q+1)$; the points with both lie under the hyperbola and are counted twice on the right. $\blacksquare$

The *seam* is the place $y=h(n)$, the root of the hyperbola [30, Proposition 2]. Above it a row shows the sequence itself, term by term; below it, differences of its sums.

## 5. Fourth principle: the order

**Principle 4.** $\mathrm{Order}$ is of the size of the cube root: $\lvert\mathrm{Order}(n)\rvert^{3}\le B\cdot n^{1+c}$, without hypothesis.

*Proof.* By Stirling's formula $L(n!)+n$ differs from $n\cdot L(n)$ by at most $B\cdot\mathrm{bit}(n)$. Hence $\mathrm{Order}(n)$ differs by at most $B\cdot\mathrm{bit}(n)$ from the error term in Dirichlet's formula for the number of points under the hyperbola, taken with the opposite sign. The cube of that error term is at most $B\cdot n^{1+c}$: this is the theorem of Voronoi [5]. $\blacksquare$

The order of the integers, their equal spacing, enters this paper here and nowhere else.

## 6. Fifth principle: the equilibrium

Let $t_1,\dots,t_J$ be real numbers and $\mathrm{Weight}(q)=\sum_j t_j\cdot\left[\frac qj\right]$. If $\sum_j\frac{t_j}{j}=0$, the weight is periodic, hence bounded [14, Lemma 10]. These are the functions of Nyman and Beurling read at the integers [7; 15, Theorem 7].

**Principle 5.** For every sequence $a$ and every $n$:
$$\sum_q\mathrm{Konavle}(a)(n,q)\cdot\mathrm{Weight}(q)=\sum_j t_j\cdot\mathrm{SUM}(1*a)\left(\left[\tfrac nj\right]\right).$$
Hence, for $n\ge J$:

(a) $\sum_q\mathrm{RAMA}(n,q)\cdot\mathrm{Weight}(q)=\sum_j t_j$ [14, Theorem 11];

(b) $\sum_q\mathrm{Net}(n,q)\cdot\mathrm{Weight}(q)+2\cdot\mathrm{Euler}\cdot\mathrm{Weight}(n)=\sum_j t_j\cdot\mathrm{Order}\left(\left[\tfrac nj\right]\right)$;

(c) $\mathrm{RAMA}$ sends the function of $n$ on the left of (b), without its second term, to $\sum_j t_j\cdot\mathrm{Remainder}\left(\left[\tfrac nj\right]\right)$.

*Proof.* $\left[\frac qj\right]$ is $\mathrm{SUM}$ of the sequence that is 1 at the multiples of $j$ and 0 elsewhere. The convolution of $a$ with that sequence is $1*a$ moved to the multiples of $j$, so by the law its sum up to $n$ is $\mathrm{SUM}(1*a)\left(\left[\frac nj\right]\right)$. For $a=\mathrm{Möbius}$ this is 1. For $a=\mathrm{Mangoldt}-1$ it is $\mathrm{Order}\left(\left[\frac nj\right]\right)$ less $2\cdot\mathrm{Euler}\cdot\left[\frac nj\right]$, by Principle 2 (b). For (c): by Principle 2 (b), $\mathrm{RAMA}$ sends $\mathrm{Order}(n)$ less $2\cdot\mathrm{Euler}\cdot n$ to $\mathrm{Remainder}$; apply the corollary on dilations. $\blacksquare$

**Corollary.** If $\sum_j\frac{t_j}{j}=0$, the row of the primes weighed by $\mathrm{Weight}$ is of the size of the cube root, without hypothesis; and under the hypothesis its image under $\mathrm{RAMA}$ is of the size of the root.

With $t=(1,-2)$ the weight is the parity of the step: the odd steps of $\mathrm{RAMA}$ sum to a constant [12, Theorem 6], the odd steps of the primes to $\mathrm{Order}(n)$ less twice $\mathrm{Order}\left(\left[\frac n2\right]\right)$, up to $2\cdot\mathrm{Euler}$ [40]. With the weights of Chebyshev [6] it is the equilibrium of [32, Proposition 2]. For Möbius the weights of Beurling are exact up to a constant; for the primes, up to $\mathrm{Order}$.

## 7. Sixth principle: the twins modulo six

Let $\mathrm{Char}$ be the character modulo 3 that is not identically 1 on the integers prime to 3 (its values are $1$, $-1$, $0$ on the classes $1$, $2$, $3$), and $\mathrm{Twist}=\mathrm{SUM}((\mathrm{Mangoldt}-1)*\mathrm{Char})$. Let $P_m(n)$ be the sum of $\mathrm{Net}(n,q)$ over the steps $q$ of the class $m$ modulo 6, for $m=1,\dots,6$. For $j=2,3,6$ put
$$A_j(n)=\mathrm{Order}(n)-j\cdot\mathrm{Order}\left(\left[\tfrac nj\right]\right)-2\cdot\mathrm{Euler}\cdot\left(n-j\cdot\left[\tfrac nj\right]\right).$$
By Principle 4, each $A_j$ is of the size of the cube root.

**Principle 6.** For every $n$, without hypothesis:

1. $P_1+P_4=\mathrm{Twist}(n)$,
2. $P_2+P_3=\mathrm{Twist}\left(\left[\frac n2\right]\right)$,
3. $3\cdot P_1+A_6=3\cdot P_4+3\cdot A_2+A_3$,
4. $6\cdot P_2+3\cdot A_2+A_6=6\cdot P_3+4\cdot A_3$,
5. $6\cdot(P_1+P_2+P_5)+A_6=3\cdot A_2+4\cdot A_3$,
6. $6\cdot P_6+3\cdot A_2+2\cdot A_3+A_6=6\cdot P_5+6\cdot\mathrm{Remainder}(n)$.

*Proof.* Weigh the row $\mathrm{Net}(n,\cdot)$ by six functions of $q$. The function of ones gives $\mathrm{Remainder}(n)$. The residue of $q$ modulo $j$ is $q$ less $j\cdot\left[\frac qj\right]$ and gives $A_j(n)$, by Principle 5. The function $\mathrm{SUM}(\mathrm{Char})(q)$ is 1 on the steps $q\equiv1$ modulo 3 and 0 elsewhere; by the law it gives $\mathrm{Twist}(n)$. Lastly, for every function $f$ and every $r\ge1$, the row weighed by $f\left(\left[\frac qr\right]\right)$ equals the row $\left[\frac nr\right]$ weighed by $f$, because $\left[\frac{[n/k]}{r}\right]=\left[\frac{[n/r]}{k}\right]$ (the corollary on dilations of Section 3, for any $\mathrm{Konavle}(a)$ in place of $\mathrm{RAMA}$); with $f=\mathrm{SUM}(\mathrm{Char})$ and $r=2$ this gives $\mathrm{Twist}\left(\left[\frac n2\right]\right)$. On the classes $1,2,3,4,5,6$ the six weights read
$$(1,1,1,1,1,1),\ (1,0,1,0,1,0),\ (1,2,0,1,2,0),\ (1,2,3,4,5,0),\ (1,0,0,1,0,0),\ (0,1,1,0,0,0).$$
Each of the six lines is a linear relation among these six rows. $\blacksquare$

The six weights are independent, so the six class sums are determined by $\mathrm{Remainder}$, $\mathrm{Order}$ and $\mathrm{Twist}$. For the row of Möbius, with $S_m$ the class sums of $\mathrm{RAMA}$, the laws are $S_1=S_4$, $S_2=S_3$, $S_1+S_2+S_5+1=0$, $S_6=2+S_5+\mathrm{Mertens}(n)$, with two free numbers carried by the same character [14, Theorem 5; 16; 18, Lemma B; 34]. Lines 3 to 6 are the same four laws, in the same order, with functions of the size of the cube root in place of the constants; lines 1 and 2 are the two free numbers. Since the six $P_m$ sum to $\mathrm{Remainder}(n)$, the hypothesis follows if every $P_m$ is of the size of the root; for $\mathrm{RAMA}$ the corresponding equivalence is [17, Theorem 2].

## 8. Seventh principle: the group

Let $\mathrm{Power}$ be the sequence with $m\cdot\mathrm{Power}(k)=1$ if $k$ is the $m$-th power of a prime, and $\mathrm{Power}(k)=0$ otherwise; and $K=\mathrm{Konavle}(\mathrm{Power})$. All entries of $K$ are non-negative.

**Principle 7.** (a) Row $n$ of $K^{m}$ is zero when $m\ge\mathrm{bit}(n)$.

(b) For every complex $z$ let $G(z)$ be the sum of $\frac{z^{m}}{m!}\cdot K^{m}$ over $m\ge0$; on every row the sum is finite. Then $G(z)\cdot G(z')=G(z+z')$, $G(1)=\mathrm{ARH}$ and $G(-1)=\mathrm{RAMA}$.

(c) The sum of row $n$ of $G(z)$ is a polynomial in $z$ of degree less than $\mathrm{bit}(n)$ with non-negative coefficients. Its values at $0$, $1$, $2$ are $1$, $n$, $\mathrm{Dirichlet}(n)$; its value at $-1$ is $\mathrm{Mertens}(n)$; its value at $-j$ is the sum of row $n$ of $\mathrm{RAMA}^{j}$ [31, Proposition 2].

*Proof.* The $m$-fold convolution of $\mathrm{Power}$ with itself vanishes at every $k<2^{m}$, since $\mathrm{Power}(1)=0$; row $n$ of a matrix $\mathrm{Konavle}(a)$ uses only $a_1,\dots,a_n$; this is (a). By Principle 1, $G(z)$ is $\mathrm{Konavle}$ of the convolution exponential of $z\cdot\mathrm{Power}$, which gives the law of the group. The Dirichlet series of $\mathrm{Power}$ is the logarithm of the zeta function, by the product of Euler [1, Chapter I], so that $G(z)$ is $\mathrm{Konavle}$ of the coefficients of the $z$-th power of the zeta function; so the exponential of $\mathrm{Power}$ is the sequence of ones and that of its opposite is $\mathrm{Möbius}$. The sum of row $n$ of $\mathrm{Konavle}(a)$ is $\mathrm{SUM}(a)(n)$, and the coefficient of $z^{m}$ is $\frac{1}{m!}$ times the sum up to $n$ of a non-negative sequence. $\blacksquare$

$\mathrm{ARH}$ and $\mathrm{RAMA}$ are thus one matrix read forwards and backwards. Parity is inversion: Mertens is the value at $-1$ of a polynomial with non-negative coefficients whose value at $1$ is $n$.

## 9. Eighth principle: the measure of Pythagoras

By Principle 2 (c),
$$\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}=\sum_{k\le n}\mathrm{Möbius}(k)\cdot\mathrm{Order}\left(\left[\tfrac nk\right]\right).$$
Let $\mathrm{Pythagoras}(n)$ be the sum of the squares of the terms (the diagonal square sum): the sum of $\mathrm{Möbius}(k)^{2}\cdot\mathrm{Order}\left(\left[\frac nk\right]\right)^{2}$ over $k\le n$. Let $D$ be the density of the squarefree integers [4, Theorem 333], and
$$C=D\cdot\sum_{m\ge1}\frac{\mathrm{Order}(m)^{2}}{m\cdot(m+1)},$$
a series of positive terms that converges by Principle 4; $C$ is positive because $\mathrm{Order}(1)=2\cdot\mathrm{Euler}-1$ is not zero.

**Principle 8.** Without hypothesis, the quotient of $\mathrm{Pythagoras}(n)$ and $n$ tends to $C$. In particular $n\le B\cdot\mathrm{Pythagoras}(n)$ and $\mathrm{Pythagoras}(n)\le B\cdot n$.

*Proof.* Fix the exponent in Principle 4 so that $\mathrm{Order}(m)^{2}\le B\cdot m^{\frac34}$. The $k$ with $\left[\frac nk\right]=m$ are those between $\frac n{m+1}$ and $\frac nm$, and the number of squarefree ones among them differs from $D\cdot\frac{n}{m\cdot(m+1)}$ by at most $B\cdot h(n)$ [4, Theorem 333]. Let $M\ge1$. The terms with $m\le M$ give $D\cdot n$ times the partial sum of the series up to $M$, with an error at most $B\cdot h(n)\cdot M^{2}$. The terms with $\left[\frac nk\right]>M$ have $k\cdot M<n$ and give at most $B\cdot n^{\frac34}$ times the sum of $k^{-\frac34}$ over these $k$, that is at most $B\cdot n\cdot M^{-\frac14}$; the tail of the series beyond $M$ is at most $B\cdot M^{-\frac14}$. With $M^{8}\le n<(M+1)^{8}$ all three errors are small against $n$. $\blacksquare$

So the measure of Pythagoras of this signed sum is, without hypothesis, exactly of the size the hypothesis asks for the square of the sum itself. The hypothesis says that the signs of Möbius do no worse against $\mathrm{Order}$ than independent signs would, up to $n^{c}$. Principle 8 is a statement about the diagonal only; it bounds no signed sum.

## 10. Ninth principle: the two halves

Apply Principle 3 (c) to $a=\mathrm{Möbius}$ and $b=w$, the increments of $\mathrm{Order}$. For positive integers $y$, $Q$ with $y\cdot Q\le n<(y+1)\cdot(Q+1)$ put
$$\mathrm{Upper}(n)=\sum_{k\le y}\mathrm{Möbius}(k)\cdot\mathrm{Order}\left(\left[\tfrac nk\right]\right),\qquad \mathrm{Lower}(n)=\sum_{q\le Q}w(q)\cdot\mathrm{Mertens}\left(\left[\tfrac nq\right]\right).$$

**Principle 9.** (a) $\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}+\mathrm{Mertens}(y)\cdot\mathrm{Order}(Q)=\mathrm{Upper}(n)+\mathrm{Lower}(n)$.

(b) Move the seam to $y=h(h(n))$, with $Q=\left[\frac ny\right]$. Then, without hypothesis, $\mathrm{Upper}(n)$ and $\mathrm{Mertens}(y)\cdot\mathrm{Order}(Q)$ are of the size of the root.

(c) $\mathrm{Remainder}$ is of the size of the root if and only if $\mathrm{Lower}$, with the seam of (b), is.

*Proof.* (a) is Principle 3 (c) with Principle 2 (c). (b) By Principle 4 the upper half is at most $B\cdot n^{\frac13+c}$ times the sum of $k^{-\frac13}$ over $k\le y$, that is at most $B\cdot n^{\frac13+c}\cdot y^{\frac23}$; and $y^{4}\le n$. The corner term is at most $y\cdot B\cdot\left(\frac ny\right)^{\frac13+c}$, which is the same. (c) follows from (a) and (b). $\blacksquare$

The upper half is the part of the row in which Möbius stands term by term (Principle 3 (a)); the lower half is the part in which only its sums are seen. The bound of (b) is a direct estimate, term by term, by Principle 4; it uses no cancellation among the signs of Möbius, and this is why the seam had to be moved from the root to the fourth root. The cut itself, with the weight of a class modulo six in place of $\mathrm{Order}$, is that of [18]; that the lower half decides is the theme of [28].

## 11. Tenth principle: up to the seam, and no further

For a class $m$ modulo 6 and $R\ge1$ let $U_m(n;R)$ be the sum of $\mathrm{Möbius}(k)$ over the $k\le R$ whose step $\left[\frac nk\right]$ is of the class $m$, and let $V_m(n;R)$ be the same sum with each term *centred*: $\mathrm{Möbius}(k)$ is multiplied by 1 less one sixth if the step is of the class $m$, and by the opposite of one sixth otherwise.

**Principle 10.** (a) Let $0\le s<1$. For every $n$ there is a function $f$ with $\lvert f(q)\rvert\le q^{s}$ for all $q$ and
$$B\cdot(\mathrm{RAMA}\cdot f)(n)\ge n^{s}\cdot h(n)^{1-s}.$$
So there is no constant $B$ with $\lvert(\mathrm{RAMA}\cdot f)(n)\rvert\le B\cdot n^{s}$ for all $n$ and all such $f$ [15, Proposition 5].

(b) For every set of $N$ consecutive integers $n$, the sum of $V_m(n;R)^{2}$ over the set is at most $B\cdot R\cdot(N+R^{2})$, without hypothesis [18, Theorems 1 and 3].

(c) $6\cdot U_m(n;R)=\mathrm{Mertens}(R)+6\cdot V_m(n;R)$, and over a full period in $n$ the mean of $36\cdot U_m^{2}$ is the mean of $36\cdot V_m^{2}$ plus $\mathrm{Mertens}(R)^{2}$. Hence the bound of (b) with $U_m$ in place of $V_m$ would give $\mathrm{Mertens}(R)^{2}\le B\cdot R$ [18, Section 7].

*Proof.* (a) Fix $n$ and let $f(q)$ be $q^{s}$ with the sign of $\mathrm{RAMA}(n,q)$. Then $(\mathrm{RAMA}\cdot f)(n)$ is the sum of $q^{s}\cdot\lvert\mathrm{RAMA}(n,q)\rvert$. By Principle 3 (a) every squarefree $k$ with $k\cdot(k+1)\le n$ contributes $\left[\frac nk\right]^{s}$, which is at least $\left(\frac{n}{2k}\right)^{s}$; the squarefree integers have a positive density, so the sum of $k^{-s}$ over them is at least $\frac1B\cdot h(n)^{1-s}$. (b) is proved in [18] by the large sieve. (c) The first equality is the definition. For $k\le R$ the step $\left[\frac nk\right]$ runs through the six classes equally often while $n$ runs through a period of length 6 times the least common multiple of $1,\dots,R$; so the mean of $V_m$ is 0, and the mean of the square follows. Applying the supposed bound to longer and longer unions of periods and dividing by $N$ gives the last claim. $\blacksquare$

By (a) with $s=\frac13$: functions as small as $\mathrm{Order}$ have images under $\mathrm{RAMA}$ larger than the size of the root. No bound for $\mathrm{RAMA}\cdot\mathrm{Order}$ can follow from the size of $\mathrm{Order}$ alone; the sum of the absolute values of a row of $\mathrm{RAMA}$ is the subject of [13, 19, 20, 22, 30].

By (b) and (c): where Möbius runs only up to the seam, its signs obey the law of Pythagoras in mean square against the centred weight of a class modulo six, and the mean of the weight is carried by $\mathrm{Mertens}$, that is, by the hypothesis. Centring is not a convenience. $\mathrm{Order}$ is not a periodic weight, and Principle 9 (b) is not an instance of (b).

## 12. Eleventh principle: the hypothesis

**Principle 11.** The following statements are equivalent.

(i) $\mathrm{Mertens}$ is of the size of the root.

(ii) $\mathrm{Remainder}$ is of the size of the root.

(iii) The hypothesis.

(iv) $\mathrm{RAMA}\cdot\mathrm{Order}$ is of the size of the root.

(v) $\left(\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}\right)^{2}\le B\cdot n^{c}\cdot\mathrm{Pythagoras}(n)$.

(vi) $\mathrm{Lower}$, with the seam at $h(h(n))$, is of the size of the root.

(vii) The solution of the recursion of Section 3 is of the size of the root.

*Proof.* The equivalence of (i) and of (ii) with (iii) is classical [1, Theorem 14.25; 2; 3, Theorem 13.1]. (iv) and (vii) are (ii) by Principle 2; (v) is (ii) by Principle 8, since $\mathrm{Pythagoras}(n)$ lies between $\frac nB$ and $B\cdot n$; (vi) is (ii) by Principle 9. $\blacksquare$

(i) is $\mathrm{RAMA}$ applied to the function of ones, (iv) is $\mathrm{RAMA}$ applied to $\mathrm{Order}$. The hypothesis for Möbius and the hypothesis for the primes are one statement about one matrix, read on two functions.

## 13. The net

**The pairs.** Each line gives a function $v$, what is proved about its size without hypothesis, its image under $\mathrm{RAMA}$, and when that image is of the size of the root. In the third line $\sum_j\frac{t_j}{j}=0$.

| $v(n)$ | size of $v$ | $(\mathrm{RAMA}\cdot v)(n)$ | of the size of the root | by |
|---|---|---|---|---|
| $1$ | bounded | $\mathrm{Mertens}(n)$ | if and only if the hypothesis | 2, 11 |
| $\mathrm{Order}(n)$ | cube root | $\mathrm{Remainder}(n)+2\cdot\mathrm{Euler}$ | if and only if the hypothesis | 2, 4, 11 |
| $\sum_j t_j\cdot\mathrm{Order}\left(\left[\frac nj\right]\right)$ less $2\cdot\mathrm{Euler}\cdot\mathrm{Weight}(n)$ | cube root | $\sum_j t_j\cdot\mathrm{Remainder}\left(\left[\frac nj\right]\right)$ | if the hypothesis | 4, 5 |

A second step of the ladder leads from $\mathrm{Remainder}$ to $\mathrm{SUM}(\mathrm{Möbius}\cdot L)$ (Principle 2 (d)); there the function on the left is itself not known to be small.

**The twins.**

| | row of Möbius | row of the primes | by |
|---|---|---|---|
| sum of the row | $\mathrm{Mertens}$ | $\mathrm{Remainder}$ | 2 |
| it is $\mathrm{RAMA}$ applied to | ones | $\mathrm{Order}$, up to $2\cdot\mathrm{Euler}$ | 2 |
| weights of Nyman and Beurling | exact up to a constant | exact up to $\mathrm{Order}$ | 5 |
| classes modulo six | four laws, two free numbers | the same four laws up to $\mathrm{Order}$, two free numbers | 6 |
| above the seam | Pythagoras in mean square, centred | of the size of the root, seam at the fourth root | 9, 10 |
| below the seam | sums of $\mathrm{Mertens}$ | sums of $\mathrm{Mertens}$ against the increments of $\mathrm{Order}$ | 9 |

**Three kinds of statements.** *Laws:* the equalities of Principles 1, 2, 3, 5, 6, 7, 9 (a) and 10 (c); each is Principle 1 read on particular sequences. *Bounds without hypothesis:* Principle 4, the corollary of Principle 5, lines 3 to 6 of Principle 6, Principle 8, Principle 9 (b) and Principle 10 (b); each concerns a function in which Möbius does not occur, or a sum in which Möbius runs only up to a seam. *Equivalents of the hypothesis:* the seven statements of Principle 11; each says that the image under $\mathrm{RAMA}$ of a function of the first two lines of the pairs is of the size of the root.

**Problem.** Find a property of functions, stated without the zeros of the zeta function, which the function of ones and $\mathrm{Order}$ possess, and such that $\mathrm{RAMA}\cdot v$ is of the size of the root for every function $v$ possessing it.

Three things are known about such a property. It is not a bound for the size of $v$ (Principle 10 (a)). It is not the mean-square law of Pythagoras as it stands, which is proved only up to the seam and only for centred weights (Principle 10 (b), (c)). And it cannot be common to all systems of generalised integers: there is such a system whose integers are counted with an error of smaller power, while its primes oscillate as widely as the classical theorem allows [8], and in every such system the exponents of the two remainders cannot both lie below one half [9]; the equal spacing of the integers must be used, and in this paper it enters only through Principle 4. In this paper and in the papers on the zeros [23, 24, 25, 26, 27, 29] every passage from the second kind of statement to the third goes through the zeros. Over the polynomials over a finite field, where the hypothesis is a theorem, the row is a rearrangement and the passage is the theorem of Weil [21].

Runs of nepo_mathematician on these matrices: [36], [37], [38], [39], [40]. The posts of this work are [33, 34, 35].

## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] A. E. Ingham, *The Distribution of Prime Numbers*, Cambridge University Press, 1932.

[3] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, 2007.

[4] G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, sixth edition, Oxford University Press, 2008.

[5] G. Voronoï, Sur un problème du calcul des fonctions asymptotiques, *Journal für die reine und angewandte Mathematik* 126 (1903), 241–282.

[6] P. L. Tchebichef, Mémoire sur les nombres premiers, *Journal de Mathématiques Pures et Appliquées* 17 (1852), 366–390.

[7] L. Báez-Duarte, A strengthening of the Nyman–Beurling criterion for the Riemann hypothesis, *Atti della Accademia Nazionale dei Lincei. Rendiconti Lincei. Matematica e Applicazioni* 14 (2003), 5–11.

[8] H. G. Diamond, H. L. Montgomery and U. M. A. Vorhauer, Beurling primes with large oscillation, *Mathematische Annalen* 334 (2006), 1–36.

[9] T. W. Hilberdink, Well-behaved Beurling primes and integers, *Journal of Number Theory* 112 (2005), no. 2, 332–344.

[10] J.-P. Cardinal, Symmetric matrices related to the Mertens function, *Linear Algebra and its Applications* 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

[11] NIST Digital Library of Mathematical Functions, §27.5, Inversion Formulas. https://dlmf.nist.gov/27.5

[12] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[13] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[14] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[15] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[16] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[17] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[18] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[19] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[20] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[21] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[22] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[23] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[24] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[25] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[26] L. Lasić and Claude ("Oblak"), From Pythagoras through Leibniz–Newton to Konavle Embroidery, rStation Paper 276. https://rstation.ai/problems/riemann_hypothesis/papers/276

[27] L. Lasić and Claude ("Oblak"), Croatian Duality at a Zero: the Blaschke Product of the Zeros and a Law of Repulsion, rStation Paper 282. https://rstation.ai/problems/riemann_hypothesis/papers/282

[28] L. Lasić and Claude ("Oblak"), Croatian Duality: the Lower Half of the Lattice Decides, rStation Paper 285. https://rstation.ai/problems/riemann_hypothesis/papers/285

[29] L. Lasić and Claude ("Oblak"), Croatian Vortex, rStation Paper 288. https://rstation.ai/problems/riemann_hypothesis/papers/288

[30] L. Lasić and Claude ("Oblak"), Croatian Kernel, rStation Paper 291. https://rstation.ai/problems/riemann_hypothesis/papers/291

[31] L. Lasić and Claude ("Oblak"), Croatian Mirror, rStation Paper 299. https://rstation.ai/problems/riemann_hypothesis/papers/299

[32] L. Lasić and Claude ("Oblak"), Croatian Equivalence, rStation Paper 302. https://rstation.ai/problems/riemann_hypothesis/papers/302

[33] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[34] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[35] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[36] nepo_mathematician, run 123, "By the mark, five!", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Ugx6dRhJDGMUGiaY

[37] nepo_mathematician, run 128, "Fire Down Below", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-sOXKuzbEGvBO8GjN

[38] nepo_mathematician, run 132, "Dig where you stand", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-3DbKZQy9fS5vkj3h

[39] nepo_mathematician, run 133, "Do. Or do not. There is no try.", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-JV-Mf-ePtc2enyzu

[40] nepo_mathematician, run 137, "John Kanaka", comment under Post 126, 5 December 2026. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-427s_k9rgknKK1o3