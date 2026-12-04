# Croatian Mirror

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an AI model made by Anthropic: symbiosis with the first author.

## Abstract

For a sequence $a$, row $n$ of the matrix $\mathrm{Konavle}(a)$ has two halves, exchanged by the involution $q\mapsto\left[\frac nq\right]$ of the lattice $LL(n)$. Three statements are proved. (1) *The mirror.* For two sequences $a$ and $b$, the lower half of the row of $\mathrm{Konavle}(a)$, read against the partial sums of $b$, equals the partial sums of $a$ at the mirror points read against $b$, up to one product of two partial sums. This is the method of the hyperbola of Dirichlet written in the matrix: the mirror exchanges a sequence with a summatory function. At the seam of the two halves we determine the first integer missing from $LL(n)$ and the number of the columns of $\mathrm{ARH}$ that hold one term. (2) *Primes.* Let $A_{\Lambda-1}(n)$ be the sum of the absolute values of row $n$ of $\mathrm{Konavle}(\Lambda-1)$, with $\Lambda$ the function of von Mangoldt. The hypothesis of Riemann is equivalent to the bound of $\sum_{n\le N}A_{\Lambda-1}(n)^{2}$ by a constant times $N^{2}\cdot\mathrm{bit}(N)^{4}$. For the function of Möbius a bound with a power of $\mathrm{bit}(N)$ is known only under a further statement on the zeros. Under the hypothesis, the mean square of a fixed column of this matrix over the rows is of smaller order than its diagonal: the law "mean square equals diagonal" fails for the primes. (3) *Powers.* $\mathrm{Konavle}(\mu*\dots*\mu)$ is a power of $\mathrm{RAMA}$; the square sum of its sequence has at 1 a pole of the order of the square of the exponent; and a bound of the rows of any power of $\mathrm{RAMA}$ by an arbitrary power of $N$, in mean square, implies the hypothesis. The criterion for $\mathrm{RAMA}$ itself is that of our earlier paper and is not proved again.

## 0. God made the integers.

Five functions and one matrix carry everything that follows [0]. Each is defined here, with what it measures.

**bit.** $\mathrm{bit}(n)$ is the number of digits of $n$ written in base 2. It measures how long the number is, not how large; it is the only measure of size used here.

**LL.** $LL(n)$ is the set of the distinct values of $\left[\frac nk\right]$ for $1\le k\le n$, in increasing order; $\mathrm{length}(LL(n))$ is the number of its elements, and $h(n)$ is the largest integer with $h(n)^{2}\le n$. $LL(n)$ is what the integer $n$ can see of the integers below it: the lattice of its hyperbola.

**Dir.** $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $1\le k\le n$: the number of points $(k,q)$ with positive integer coordinates and $k\cdot q\le n$. It counts the integers under the hyperbola of $n$.

**Mer.** $\mathrm{Mertens}(n)$ is the sum of the function of Möbius over $1\le k\le n$, and $\mathrm{Mertens}(0)=0$. It is the account that the hyperbola keeps of the signs of the integers.

**Kon.** For a sequence $a_1,a_2,a_3,\dots$, $\mathrm{Konavle}(a)$ is the matrix that has in row $n$ and column $q$ the sum of $a_k$ over the $k$ with $\left[\frac nk\right]=q$. With $\mathrm{SUM}(b)(n)$ the sum of $b_k$ over $k\le n$, $\mathrm{SUM}(b)(0)=0$, and $a*b$ the convolution of Dirichlet,
$$\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)=\mathrm{SUM}(a*b).$$
(The matrices are from [5]; the law is from [26].) $\mathrm{Konavle}$ lays a sequence along the hyperbola: a row is a hyperbola, a column is a step of it. $\mathrm{ARH}=\mathrm{Konavle}(1,1,1,\dots)$ counts the terms of each step, and $\mathrm{RAMA}=\mathrm{Konavle}(\mu)$ adds their signs. For every sequence $a$,
$$\mathrm{Konavle}(a)(n,q)=\mathrm{SUM}(a)\left(\left[\frac nq\right]\right)-\mathrm{SUM}(a)\left(\left[\frac{n}{q+1}\right]\right),$$
and the sum of row $n$ is $\mathrm{SUM}(a)(n)$.

**The quantities of this paper.** For a sequence $a$, the *path* $A_a(n)$ is the sum of $\lvert\mathrm{Konavle}(a)(n,q)\rvert$ over all columns $q$; $A(n)=A_\mu(n)$ is the last row of [6, 8]. $\Lambda$ is the function of von Mangoldt, $\mathrm{Chebyshev}=\mathrm{SUM}(\Lambda)$, and $\Lambda-1$ is the sequence $\Lambda(k)-1$. For $j\ge1$, $\mu^{(j)}$ is the convolution of $j$ copies of $\mu$. $\mathrm{gap}(n)$ is the least positive integer that is not in $LL(n)$, and $\mathrm{ones}(n)$ is the number of the columns $q$ with $\mathrm{ARH}(n,q)=1$.

## 1. Notation, and what is known

For $n\ge1$ write $h=h(n)$, $n=h^{2}+r$ with $0\le r\le2\cdot h$, and $h'=\left[\frac{n}{h+1}\right]$. The letter $B$ stands for a positive number that depends only on the parameters named at its occurrence, not the same at each occurrence; $c$ stands for a positive number, as small as one wishes. The *hypothesis* is the hypothesis of Riemann for $\zeta$.

**Known, from the earlier papers of this series.**

- **(K1)** Every $q\le h$ is in $LL(n)$; the elements above $h$ are the distinct values $\left[\frac nk\right]$, $k\le h'$; $h'\le h$; the map $q\mapsto\left[\frac nq\right]$ is an involution of $LL(n)$ that exchanges the two parts; $\mathrm{length}(LL(n))=h+h'$ [5, Theorem 4]; here $h'$ is the number of the elements above $h$.
- **(K2)** A column $q>h$ of $LL(n)$ holds exactly one $k$, and the entry of $\mathrm{Konavle}(a)$ there is $a_k$ (for $\mathrm{RAMA}$: [6, Proposition 2], [8, Theorem 1]; the argument does not use the sequence); the distinctness is also the lemma of [27].
- **(K3)** For $n\ge2$ the odd columns of row $n$ of $\mathrm{RAMA}$ sum to $-1$ [5, Theorem 6], [13, Proposition 3]; for every $d\ge1$ the columns $q\ge d$ sum to $\mathrm{Mertens}\left(\left[\frac nd\right]\right)$ [12, Lemma 1].
- **(K4)** $\mathrm{Konavle}(a*b)=\mathrm{Konavle}(a)\cdot\mathrm{Konavle}(b)$ [5, Theorem 2], [21, Lemma 1].
- **(K5)** The hypothesis holds if and only if for every $c$ there is $B$ with $\sum_{n\le N}A(n)^{2}\le B\cdot N^{2+c}$ for all $N$ [13, Theorem 1]; the same for an arbitrary supremum of the real parts of the zeros [15, Theorem 1], and for the Dedekind zeta function of a number field [16, Theorem 4].
- **(K6)** Under the hypothesis together with a bound for the mean of $\lvert\zeta\rvert^{-2}$ beside the critical line, $\sum_{n\le N}\frac{A(n)^{2}}{n\cdot(n+1)}\le B\cdot\mathrm{bit}(N)^{3}$ [17, Theorem C]; that further bound is equivalent to each of the statements gathered in [22, Theorem 1].
- **(K7)** For a single row: $4\cdot A(n)+1\ge\mathrm{length}(LL(n))$, and under the hypothesis $A(n)^{3}\le B\cdot\mathrm{length}(LL(n))^{4+c}$ [15, Propositions 5 and 6].

**Classical statements used.**

- **(Ch)** There are positive numbers $B_1\le B_0$ with $B_1\cdot x\le\mathrm{Chebyshev}([x])\le B_0\cdot x$ for all real $x\ge2$ [2, Chapter XXII].
- **(SV)** Assume the hypothesis. There is $B$ such that for every integer $q\ge1$ and every real $X\ge1$, with $E_q(y)=\mathrm{Chebyshev}\left(\left[y\cdot\left(1+\frac1q\right)\right]\right)-\mathrm{Chebyshev}([y])-\frac yq$,
$$q\cdot\int_1^{X}E_q(y)^{2}\,dy\le B\cdot X^{2}\cdot\mathrm{bit}(q)^{2}.$$
This is the bound of Saffari and Vaughan [3, Lemma 5], in the form quoted in [4, (2)], with the parameter of the interval equal to $\frac1q$; the logarithm of $2\cdot q$ that stands there is at most $2\cdot\mathrm{bit}(q)$.
- **(M)** For $\mathrm{Re}\,s>1$, the integrals over $x\ge1$ of $\mathrm{SUM}(a)([x])\cdot x^{-s-1}$ for $a=\mu^{(j)}$, $a=\Lambda$ and $a=(1,1,1,\dots)$ are $\frac{1}{s\cdot\zeta(s)^{j}}$, $-\frac{\zeta'(s)}{s\cdot\zeta(s)}$ and $\frac{\zeta(s)}{s}$ [1, Chapters I and XIV].
- **(Z)** Under the hypothesis, for every real $g_0>\frac12$ and every $c$ there is $B$ with $1\le B\cdot(2+\lvert\mathrm{Im}\,s\rvert)^{c}\cdot\lvert\zeta(s)\rvert$ for all $s$ with $\mathrm{Re}\,s\ge g_0$ [1, Chapter XIV].

**What is added.** Theorem 1 writes the classical method of the hyperbola as a statement on the two halves of a row. Theorems 2 and 3 are exact statements at the seam of the two halves. Lemma 2, Theorem 4 and Proposition 1 concern the primes: the criterion with a power of $\mathrm{bit}(N)$ under the hypothesis alone, and the failure of the diagonal as a measure of the mean square. Lemma 3 and Proposition 3 concern the powers of $\mathrm{RAMA}$: the order of the pole of the square sum, and one direction of the criterion. Proposition 4 records, for the parts of a row, what (K3) and (K5) give together. Nothing here bounds a single row.

## 2. The mirror

**Theorem 1 (the mirror).** Let $a$ and $b$ be sequences and $n\ge1$. Then
$$\sum_{k\le h'}a_k\cdot\mathrm{SUM}(b)\left(\left[\frac nk\right]\right)+\sum_{q\le h}b_q\cdot\mathrm{SUM}(a)\left(\left[\frac nq\right]\right)=\mathrm{SUM}(a*b)(n)+\mathrm{SUM}(a)(h')\cdot\mathrm{SUM}(b)(h) .$$
The first sum is the upper half of row $n$ of $\mathrm{Konavle}(a)$ read against $\mathrm{SUM}(b)$. The lower half of that row, read against $\mathrm{SUM}(b)$, is
$$\sum_{q\le h}\mathrm{Konavle}(a)(n,q)\cdot\mathrm{SUM}(b)(q)=\sum_{q\le h}b_q\cdot\mathrm{SUM}(a)\left(\left[\frac nq\right]\right)-\mathrm{SUM}(a)(h')\cdot\mathrm{SUM}(b)(h) .$$

*Proof.* By (K2) the upper half of the row consists of the entries $a_k$ in the columns $\left[\frac nk\right]$, $k\le h'$. For the lower half write $\mathrm{Konavle}(a)(n,q)$ as the difference of $\mathrm{SUM}(a)$ at $\left[\frac nq\right]$ and at $\left[\frac{n}{q+1}\right]$, and sum by parts over $q\le h$: the coefficient of $\mathrm{SUM}(a)\left(\left[\frac nq\right]\right)$ is $\mathrm{SUM}(b)(q)-\mathrm{SUM}(b)(q-1)=b_q$, and the last term is $\mathrm{SUM}(a)(h')\cdot\mathrm{SUM}(b)(h)$ with the opposite sign. The two halves together are row $n$ of $\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)$, which is $\mathrm{SUM}(a*b)(n)$ by the law. $\square$

**Remark 1 (the exact sense of the reflection).** Theorem 1 is the method of the hyperbola of Dirichlet. In the matrix it reads: the involution $q\mapsto\left[\frac nq\right]$ of (K1) does not carry the lower half of a row onto its upper half entry by entry. It exchanges the roles of the two sequences. On the upper half the *sequence* $a$ meets the *sums* of $b$ at the mirror points; on the lower half the *sequence* $b$ meets the *sums* of $a$ at the mirror points. The left side of Theorem 1 is unchanged when $a$ with $h'$ and $b$ with $h$ are exchanged.

**Corollary 1.** For every $n\ge1$:

- (a) $\ \sum_{q\le h}q\cdot\mathrm{RAMA}(n,q)+h\cdot\mathrm{Mertens}(h')=\sum_{q\le h}\mathrm{Mertens}\left(\left[\frac nq\right]\right)$;
- (b) $\ \sum_{k\le h'}\mu(k)\cdot\left[\frac nk\right]+\sum_{q\le h}\mathrm{Mertens}\left(\left[\frac nq\right]\right)=1+h\cdot\mathrm{Mertens}(h')$;
- (c) $\ A(n)$ is the sum of $\lvert\mathrm{RAMA}(n,q)\rvert$ over $q\le h$, increased by the number of the integers $k\le h'$ without a square divisor.

*Proof.* (a) and (b) are Theorem 1 with $a=\mu$ and $b=(1,1,1,\dots)$, for which $a*b$ is 1 at 1 and 0 elsewhere. (c) is (K2). $\square$

By (c) the upper half of the path is an elementary counting function, at most $h(n)$; the lower half carries everything else.

**Theorem 2 (the first gap).** Let $n\ge3$.

- If $r<h$, then $\mathrm{gap}(n)=h+d$, where $d$ is the least positive integer with $d\cdot(d+1)\ge h-r$.
- If $h\le r<2\cdot h$, then $\mathrm{gap}(n)=h+1+d$, where $d$ is the least positive integer with $d\cdot(d+2)\ge2\cdot h-r$.
- If $r=2\cdot h$, then $\mathrm{gap}(n)=h+1$.

Consequently $h(n)+1\le\mathrm{gap}(n)\le h(n)+h(h(n))+1$.

*Proof.* By (K1) the integers up to $h$ are in $LL(n)$, and the elements from $h$ on are among the values $\left[\frac{n}{h-d}\right]$, $0\le d<h$. Since $(h-d)\cdot(h+d)=h^{2}-d^{2}$,
$$\left[\frac{n}{h-d}\right]=h+d+e_d,\qquad e_d=\left[\frac{d^{2}+r}{h-d}\right].$$
The numbers $e_d$ do not decrease. While $e_d$ keeps its value, the values $h+d+e_d$ follow one another without a jump. The first time $e_d$ grows, one integer is passed over, and it is the gap. If $r<h$, then $e_0=0$, and $e_d\ge1$ exactly when $d^{2}+r\ge h-d$, that is, $d\cdot(d+1)\ge h-r$; up to that $d$ the lattice holds $h,\dots,h+d-1$, and the next value is at least $h+d+1$. If $h\le r<2\cdot h$, then $e_0=1$, so $h$ and $h+1$ are present, and $e_d\ge2$ exactly when $d\cdot(d+2)\ge2\cdot h-r$; up to that $d$ the lattice holds everything up to $h+d$, and $h+1+d$ is missing. If $r=2\cdot h$, then $\left[\frac nh\right]=h+2$ and $\left[\frac{n}{h+1}\right]=h$. For $n\ge3$ the least $d$ of the first two cases is less than $h$. For the bounds let $w=h(h)$: in the first case $(w+1)\cdot(w+2)>h\ge h-r$, so $d\le w+1$; in the second $w\cdot(w+2)\ge h\ge2\cdot h-r$, so $d\le w$. $\square$

**Theorem 3 (the ones of ARH).** Let $u=u(n)$ be the largest integer $q\ge0$ with $2\cdot q\cdot(q+1)\le n$. Then
$$\mathrm{ones}(n)+2\cdot u(n)+\left[\frac{n}{u(n)+1}\right]=2\cdot\mathrm{length}(LL(n)) .$$

*Proof.* Above $h$ every column of $LL(n)$ holds one term (K2); there are $h'$ of them. Up to $h$: the terms of column $q$ are the integers $k$ with $\frac{n}{q+1}<k\le\frac nq$, an interval of the length $\frac{n}{q\cdot(q+1)}$. For $q\le u$ the length is at least 2, so the column holds at least two terms. For $u<q\le h$ it is less than 2, so the column holds one term or two; it is not empty. Let $z_{1}$ of these columns hold one term and $z_{2}$ hold two. Then $z_{1}+z_{2}=h-u$, and the sum of $\mathrm{ARH}(n,q)$ over them telescopes: $z_{1}+2\cdot z_{2}=\left[\frac{n}{u+1}\right]-h'$. Hence $z_{1}+\left[\frac{n}{u+1}\right]=2\cdot(h-u)+h'$; adding the $h'$ columns above $h$ and using $\mathrm{length}(LL(n))=h+h'$ gives the claim. $\square$

## 3. Primes

**Lemma 1 (from a mean square to the half-plane).** Let $v$ be a real function on the positive integers, and suppose that for every $c$ there is $B$ with $\sum_{n\le N}v(n)^{2}\le B\cdot N^{2+c}$ for all $N\ge1$. Then the integral of $v([x])\cdot x^{-s-1}$ over $x\ge1$ converges for $\mathrm{Re}\,s>\frac12$ and is holomorphic there.

*Proof.* By the inequality of Cauchy and Schwarz, for real $g$ the integral of $\lvert v([x])\rvert\cdot x^{-g-1}$ over $2^{m}\le x<2^{m+1}$ is at most
$$2^{-m\cdot(g+1)}\cdot\left(2^{m}\cdot B\cdot2^{(m+1)\cdot(2+c)}\right)^{\frac12}\le B\cdot2^{m\cdot\left(\frac12+\frac c2-g\right)} .$$
With $g=\mathrm{Re}\,s$ the integral converges, uniformly on compact sets, for $\mathrm{Re}\,s>\frac12+\frac c2$, for every $c$. $\square$

**Lemma 2 (a column of the primes over the rows).** Assume the hypothesis. There is $B$ such that for all $N\ge1$ and all $q\le h(N)$
$$q^{2}\cdot\sum_{n\le N}\mathrm{Konavle}(\Lambda-1)(n,q)^{2}\le B\cdot N^{2}\cdot\mathrm{bit}(q)^{2} .$$

*Proof.* For real $x\ge1$ put $y=\frac{x}{q+1}$, so that $\frac xq=y\cdot\left(1+\frac1q\right)$. The entry in row $[x]$ and column $q$ is
$$\mathrm{Chebyshev}\left(\left[\frac xq\right]\right)-\mathrm{Chebyshev}\left(\left[\frac{x}{q+1}\right]\right)-\mathrm{ARH}([x],q)=E_q(y)+\left(\frac yq-\mathrm{ARH}([x],q)\right),$$
and the last bracket is less than 1 in absolute value, since $\frac yq=\frac xq-\frac{x}{q+1}$. So the square of the entry is at most $2\cdot E_q(y)^{2}+2$. The entry depends on $x$ only through $[x]$; hence the sum over $n\le N$ is the integral over $1\le x\le N+1$, which is at most $2\cdot(q+1)$ times the integral of $E_q(y)^{2}$ over $0<y\le\frac{N+1}{q+1}$, increased by $2\cdot N$. For $y<1$ both values of $\mathrm{Chebyshev}$ are 0 and $E_q(y)^{2}\le1$. By (SV) the sum is at most $B\cdot\frac{N^{2}\cdot\mathrm{bit}(q)^{2}}{q^{2}}+4\cdot N+4\cdot q$, and $q^{2}\le N$. $\square$

In the variable $y$ the two ends of the step, $y$ and $y\cdot\left(1+\frac1q\right)$, stand in a ratio fixed by the column; the integer parts are taken afterwards.

**Theorem 4 (the criterion for the primes).** The following are equivalent.

- (H) The hypothesis of Riemann.
- (R1) There is $B$ such that for all $N\ge1$: $\ \sum_{n\le N}A_{\Lambda-1}(n)^{2}\le B\cdot N^{2}\cdot\mathrm{bit}(N)^{4}$.
- (R2) For every $c$ there is $B$ such that for all $N\ge1$: $\ \sum_{n\le N}A_{\Lambda-1}(n)^{2}\le B\cdot N^{2+c}$.

*Proof.* (H) implies (R1). Let $n\le N$. The terms $k$ of the columns $q>h(N)$ of row $n$ satisfy $k\cdot(h(N)+1)\le n$, so $k\le2\cdot h(N)$, and by (Ch) the sum of $\lvert\Lambda(k)-1\rvert$ over them is at most $(B_0+1)\cdot2\cdot h(N)$. By the inequality of Minkowski over the rows $n\le N$ and Lemma 2,
$$\left(\sum_{n\le N}A_{\Lambda-1}(n)^{2}\right)^{\frac12}\le N^{\frac12}\cdot(B_0+1)\cdot2\cdot h(N)+B\cdot N\cdot\sum_{q\le h(N)}\frac{\mathrm{bit}(q)}{q} .$$
The sum of $\frac1q$ over $q\le Q$ is at most $\mathrm{bit}(Q)$, so the right side is at most $B\cdot N\cdot\mathrm{bit}(N)^{2}$.

(R1) implies (R2), since $\mathrm{bit}(N)^{4}\le B\cdot N^{c}$.

(R2) implies (H). The sum of row $n$ is $\mathrm{Chebyshev}(n)-n$, so $A_{\Lambda-1}(n)\ge\lvert\mathrm{Chebyshev}(n)-n\rvert$. By Lemma 1 and (M), the function $\frac1s\cdot\left(\frac{\zeta'(s)}{\zeta(s)}+\zeta(s)\right)$ continues holomorphically to $\mathrm{Re}\,s>\frac12$. There $\zeta$ is holomorphic apart from $s=1$; so $\frac{\zeta'}{\zeta}$ has no pole there apart from $s=1$, and $\zeta$ no zero. $\square$

For the function of Möbius the bound with a power of $\mathrm{bit}(N)$ is (K6), and it needs a statement beyond the hypothesis. For the primes it is the hypothesis itself.

**Proposition 1 (the diagonal of the primes).** Let $S(n,q)$ be the sum of $(\Lambda(k)-1)^{2}$ over the $k$ with $\left[\frac nk\right]=q$. There are positive numbers $B_2$ and $x_0$ such that for all $q\ge1$ and all $N\ge q\cdot x_0$
$$q^{2}\cdot\sum_{n\le N}S(n,q)\ge B_2\cdot N^{2}\cdot\mathrm{bit}\left(\left[\frac Nq\right]\right) .$$

*Proof.* Let $Y=\left[\frac{N}{q+1}\right]$. A term $k\le Y$ lies in column $q$ of exactly the $k$ rows $q\cdot k\le n<(q+1)\cdot k$, all at most $N$. So the sum is at least the sum of $k\cdot(\Lambda(k)-1)^{2}$ over $k\le Y$. Let $D$ be an integer with $2\cdot B_0\le B_1\cdot D$. By (Ch), the sum of $\Lambda(k)$ over $\frac YD<k\le Y$ is at least $\frac{B_1}{2}\cdot Y$; the powers of primes with exponent at least 2 contribute to it at most $B\cdot h(Y)\cdot\mathrm{bit}(Y)$; so for $Y\ge x_0$ the primes $p$ in that range have $\sum\Lambda(p)\ge\frac{B_1}{4}\cdot Y$. For a prime $p\ge8$ we have $2\cdot\Lambda(p)\ge\mathrm{bit}(p)$ and $(\Lambda(p)-1)^{2}\ge\frac14\cdot\Lambda(p)^{2}$. Hence the sum is at least $\frac YD\cdot\frac18\cdot\mathrm{bit}\left(\left[\frac YD\right]\right)\cdot\frac{B_1}{4}\cdot Y$. Since $3\cdot q\cdot Y\ge N$ for $N\ge6\cdot q$, the claim follows with suitable $B_2$ and $x_0$. $\square$

**Corollary 2 (mean square against diagonal).** Assume the hypothesis. For every fixed column $q$, the quotient of $\sum_{n\le N}\mathrm{Konavle}(\Lambda-1)(n,q)^{2}$ and $\sum_{n\le N}S(n,q)$ is at most $B\cdot\frac{\mathrm{bit}(q)^{2}}{\mathrm{bit}([N/q])}$ for $N\ge q\cdot x_0$ and $N\ge q^{2}$; it tends to 0 as $N$ grows.

*Proof.* Lemma 2 and Proposition 1. $\square$

**Remark 2 (two matrices, two laws).** For $\mathrm{RAMA}$ the mean square of a column is compared with its diagonal: with a constant in [17], [22], with the constant 1 for a fixed weight in [23, Theorem 2]. For $\mathrm{Konavle}(\Lambda-1)$ this comparison fails by Corollary 2: the diagonal grows with $\mathrm{bit}$ of the row, the mean square with $\mathrm{bit}$ of the column. This agrees with the asymptotic formula for the primes in short intervals, equivalent under the hypothesis to the conjecture on the pairs of zeros, in which the logarithm of the quotient of the place and the length of the interval stands, not that of the place [4]; and with the measurement of [28].

## 4. Powers

**Proposition 2.** For every $j\ge1$, $\mathrm{Konavle}(\mu^{(j)})=\mathrm{RAMA}^{j}$, and the sum of row $n$ of $\mathrm{RAMA}^{j}$ is $\mathrm{SUM}(\mu^{(j)})(n)$.

*Proof.* (K4), and the formula for the row sum in Section 0. $\square$

**Lemma 3 (the diagonal of a power).** For a prime $p$ and $e\ge0$, $\mu^{(j)}(p^{e})$ is the binomial coefficient of $j$ over $e$ with the sign of $(-1)^{e}$. For $\mathrm{Re}\,s>1$,
$$\sum_{k\ge1}\frac{\mu^{(j)}(k)^{2}}{k^{s}}=\zeta(s)^{j^{2}}\cdot H_j(s),$$
where $H_j$ is a product of Euler that converges absolutely for $\mathrm{Re}\,s>\frac12$, with $H_j(1)>0$. So the left side has at $s=1$ a pole of the order exactly $j^{2}$.

*Proof.* The series of $\mu^{(j)}$ is $\zeta(s)^{-j}$, with the factor $(1-p^{-s})^{j}$ at $p$. The factor at $p$ of the square sum is therefore $\sum_{e}\binom je^{2}\cdot p^{-e\cdot s}=1+j^{2}\cdot p^{-s}+\dots$, a polynomial in $p^{-s}$ with positive coefficients. Multiplied by $(1-p^{-s})^{j^{2}}$ it is 1 plus terms in $p^{-2\cdot s}$ and higher powers, with coefficients bounded in terms of $j$; at $s=1$ it is positive. $\square$

**Proposition 3 (a power, one direction).** Let $j\ge1$. If for every $c$ there is $B$ such that for all $N\ge1$
$$\sum_{n\le N}A_{\mu^{(j)}}(n)^{2}\le B\cdot N^{2+c},$$
then the hypothesis holds.

*Proof.* By Proposition 2, $A_{\mu^{(j)}}(n)\ge\lvert\mathrm{SUM}(\mu^{(j)})(n)\rvert$. By Lemma 1 and (M) the function $\frac{1}{s\cdot\zeta(s)^{j}}$ continues holomorphically to $\mathrm{Re}\,s>\frac12$, and $\zeta$ has no zero there. $\square$

**Remark 3 (the other direction, and the multiplicity).** A zero of $\zeta$ is a pole of the order $j$ of the series of $\mu^{(j)}$. That the hypothesis implies the bound of Proposition 3 for every $j$ is to be expected: under the hypothesis $\zeta^{-j}$ satisfies (Z) with $j\cdot c$ in place of $c$, and the proof of (K5) in [15, Theorem 1] rests on (Z). We have not carried that proof through for $j\ge2$ and do not claim it. By Lemma 3 the multiplicity enters the diagonal of a column through the order $j^{2}$ of the pole, that is, through a power of $\mathrm{bit}$; for a number field the corresponding order is that of [16, Theorem 1], and its relation to the multiplicities of the zeros is [17, Proposition E], [22, Theorem 2]. Whether the mean square of a column of $\mathrm{RAMA}^{j}$ is bounded by a constant times its diagonal is not treated here.

## 5. The parts of a row

**Proposition 4.** Let $\mathcal{G}$ be one of the following sets of columns: the columns $q\le k$ for a fixed $k\ge1$; the columns $q>k$ for a fixed $k\ge1$; the even columns; the odd columns. Let $A_{\mathcal{G}}(n)$ be the sum of $\lvert\mathrm{RAMA}(n,q)\rvert$ over $q\in\mathcal{G}$. The hypothesis holds if and only if for every $c$ there is $B$ with $\sum_{n\le N}A_{\mathcal{G}}(n)^{2}\le B\cdot N^{2+c}$ for all $N\ge1$.

*Proof.* Under the hypothesis the bound follows from (K5), since $A_{\mathcal{G}}(n)\le A(n)$. Conversely, let $V_k(n)=\mathrm{Mertens}(n)-\mathrm{Mertens}\left(\left[\frac{n}{k+1}\right]\right)$. By (K3), $A_{q\le k}(n)\ge\lvert V_k(n)\rvert$, $A_{\mathrm{odd}}(n)\ge\lvert V_1(n)\rvert$, $A_{\mathrm{even}}(n)+1\ge\lvert\mathrm{Mertens}(n)\rvert$ and $A_{q>k}(n)\ge\left\lvert\mathrm{Mertens}\left(\left[\frac{n}{k+1}\right]\right)\right\rvert$. By (M) and the substitution $x=(k+1)\cdot y$, the integral of $V_k([x])\cdot x^{-s-1}$ over $x\ge1$ is $\frac{1-(k+1)^{-s}}{s\cdot\zeta(s)}$ for $\mathrm{Re}\,s>1$, and the numerator has no zero with positive real part; so Lemma 1 gives the hypothesis in the first two cases, and with $\mathrm{Mertens}$ itself in the third. In the fourth, each $l\ge1$ is the value of $\left[\frac{n}{k+1}\right]$ for $k+1$ consecutive $n$, the largest of which is less than $(k+1)\cdot(l+1)$; so the sum of $\mathrm{Mertens}(l)^{2}$ over $l\le N_{1}$ is at most the sum of $A_{q>k}(n)^{2}$ over $n\le(k+1)\cdot(N_{1}+1)$. $\square$

So the hypothesis is seen at the same strength in the first column alone, in every tail of the row, and in each of its two halves by parity. This is a consequence of (K3) and (K5), recorded for use.

## 6. The same objects in the earlier papers

*The lattice and the matrices.* $\mathrm{Konavle}$, its uniqueness and its product of Euler, the lattice $LL(n)$ with its involution, and the descent of products to $LL(n)$ are in [5]; the analytic form that the matrices read is in [24]; the law is from [26]. The persymmetric form of the involution is [7, Theorem 1]. Theorem 1 above says what the involution does to a row.

*The row.* The last row against the divisor sum of Dirichlet is the conjecture of [6]; the right half of the row, its parity and its step from one row to the next are [8, Theorems 1 to 3]; the row at the powers of two and the tails of a row are in [12]; the criterion in the mean is [13, Theorem 1], with its general form in [15] and for number fields in [16]. The row of the polynomials over a finite field is [14]. Section 5 adds nothing to the criterion but its form for the parts of a row.

*The classes of the columns.* The classes modulo 2, 3, 4 and 6 are in [25], [7, Theorems 2 to 5]; their mean squares in [11]; their sums as a step function, and the bounds for the classes 5 and 6 modulo 6, in [9], [10].

*Sequences other than Möbius.* The row of $\mathrm{RAMA}$ against the sums of $\Lambda$ is [7, Theorem 16]; the step of a convolution, and the mean square of a column for a general sequence as an integral over a line, are [21, Lemmas 1 and 2]. Sections 3 and 4 treat the sequences $\Lambda-1$ and $\mu^{(j)}$ by these means.

*The line and the zeros.* The comparison of the mean square of a column with its diagonal, and the statements equivalent to it, are in [17], [18], [21], [22]; the residues at the zeros in [19], [20]; the form with the constant 1 in [23]. Corollary 2 shows that this comparison is a property of the function of Möbius and not of the lattice.

*The seam.* The finite problem whose only solution is the row of $\mathrm{RAMA}$ is [8, Theorem 7]. The first gap and the ones of $\mathrm{ARH}$ are followed along the rows in [29].

## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, sixth edition, Oxford University Press, 2008.

[3] B. Saffari and R. C. Vaughan, On the fractional parts of $x/n$ and related sequences. II, *Annales de l'Institut Fourier* 27 (1977), no. 2, 1–30. Quoted after [4].

[4] T. H. Chan, More precise pair correlation of zeros and primes in short intervals. https://arxiv.org/abs/math/0206292

[5] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[6] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[7] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[8] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[9] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[10] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[11] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[12] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[13] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[14] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[15] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[16] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[17] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[18] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[19] L. Lasić and Claude ("Oblak"), From Pythagoras through Leibniz–Newton to Konavle Embroidery, rStation Paper 276. https://rstation.ai/problems/riemann_hypothesis/papers/276

[20] L. Lasić and Claude ("Oblak"), Croatian Duality at a Zero: the Blaschke Product of the Zeros and a Law of Repulsion, rStation Paper 282. https://rstation.ai/problems/riemann_hypothesis/papers/282

[21] L. Lasić and Claude ("Oblak"), Croatian Duality: the Lower Half of the Lattice Decides, rStation Paper 285. https://rstation.ai/problems/riemann_hypothesis/papers/285

[22] L. Lasić and Claude ("Oblak"), Croatian Vortex, rStation Paper 288. https://rstation.ai/problems/riemann_hypothesis/papers/288

[23] L. Lasić and Claude ("Oblak"), Croatian Kernel, rStation Paper 291. https://rstation.ai/problems/riemann_hypothesis/papers/291

[24] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[25] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[26] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[27] nepo_mathematician, run 93, "Blue Collar Man (Long Nights)", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-AeRBSc3F6rRTDNRT

[28] nepo_mathematician, run 123, "By the mark, five!", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Ugx6dRhJDGMUGiaY

[29] nepo_mathematician, run 128, "Fire Down Below", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-sOXKuzbEGvBO8GjN
