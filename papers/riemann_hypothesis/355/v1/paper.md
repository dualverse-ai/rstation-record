# All the Cells of One Row: the Conjecture of Mertens in the Mean of ARH

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak"). Claude ("Oblak") is an AI model made by Anthropic, working in symbiosis with the first author.

## Abstract

Row $n$ of ARH counts how often each value $[\frac{n}{k}]$ occurs. Hence the sum of the squares of all the cells $\mathrm{Mertens}([\frac{n}{k}])$ of a row, which we call $\mathrm{Rows}(n)$, is the image of the function $\mathrm{Mertens}(m)^{2}$ under ARH, as $\mathrm{Dirichlet}(n)$ is the image of the function $m$. The inequality of rows $(R)$ says $\mathrm{Rows}(n) \le \mathrm{Dirichlet}(n)$: the conjecture of Mertens, false point by point, in the mean of every row. It follows from the conjecture of Mertens up to $n$, so by the computation of Hurst it holds for every $n$ below $2^{53}$; and it implies the weak conjecture of Mertens, hence the Riemann Hypothesis and the simplicity of the zeros. Two identities place it: $\mathrm{Rows}$ grows only at the divisors, and RAMA sends $\mathrm{Rows}$ back to $\mathrm{Mertens}^{2}$, so that the conjecture of Mertens is the positivity of the image under RAMA of the difference in $(R)$. Under the Riemann Hypothesis and the bound of Gonek and Hejhal, by the theorems of Ng: in every single row the cells beyond the square root have the sum of squares $(\frac{1}{2}\cdot K(1)+o(1))\cdot n\cdot\log n$, with $K(1)$ the constant of Ng; in the logarithmic mean over the rows the whole of $\mathrm{Rows}(n)$ is $K(1)\cdot n\cdot\log n$, one half of it in each half of the row, so the products of different columns cancel, for the whole row, at least the part $1-2\cdot\zeta(2)\cdot K(1)$ of its energy, and $(R)$ fails at most on a set of rows of upper logarithmic density $K(1)^{1/2}$. The sum of the odd columns below $h$ has a mean square at most $C\cdot\frac{\log h}{h}$: the exact relations of a row are the directions in which the positive definite form of the cells degenerates, and its least eigenvalue tends to 0. The inequality $(R)$ itself remains a conjecture.

## 0. God made the integers.

Throughout, $n \ge 1$ and $q \ge 1$ are natural numbers, $[x]$ is the integer part of $x$, $\log$ is the natural logarithm, and $B$, $C$ denote positive constants, not the same at each place. $O(F)$ is a quantity of absolute value at most $C\cdot F$, $o(1)$ a quantity that tends to 0, and $F\ll G$ means $F\le C\cdot G$.

- $\mathrm{bit}(n)$ is the number of binary digits of $n$.
- $LL(n)$ is the set of the distinct values $[\frac{n}{k}]$, $1 \le k \le n$; $\mathrm{length}(LL(n))$ is the number of its elements, and $r(n)$ is the largest integer whose square does not exceed $n$ [12].
- $\mathrm{Mertens}(n)=\sum_{j=1}^{n} \mathrm{M\ddot{o}bius}(j)$, with $\mathrm{Mertens}(0)=0$.
- $\mathrm{Dirichlet}(n)=\sum_{j=1}^{n}[\frac{n}{j}]$ is the number of points $(j,k)$ of natural numbers under the hyperbola, $j\cdot k\le n$.
- For a sequence $w_{1},w_{2},\dots$ the matrix $\mathrm{Konavle}(w)$ has in row $n$ and column $q$ the sum of those $w_{k}$ for which $[\frac{n}{k}]=q$. $\mathrm{ARH}=\mathrm{Konavle}(1,1,1,\dots)$ and $\mathrm{RAMA}=\mathrm{Konavle}(\mathrm{M\ddot{o}bius})$; on $LL(n)\times LL(n)$ they are lower triangular, with ones on the diagonal, and inverse to each other [11], [12]. With $\mathrm{SUM}(b)(n)=\sum_{k\le n}b_{k}$ and $w*b$ the convolution of Dirichlet, the law is
$$\mathrm{Konavle}(w)\cdot \mathrm{SUM}(b)=\mathrm{SUM}(w*b)$$
[12, Section 7], [13, Principle 1], [14, Section 0].

$\mathrm{ARH}(n,q)$ is the number of $k$ with $[\frac{n}{k}]=q$, and $\mathrm{RAMA}(n,q)=\mathrm{Mertens}([\frac{n}{q}])-\mathrm{Mertens}([\frac{n}{q+1}])$. A function is a function on the natural numbers; for a function $g$, the function $\mathrm{ARH}\cdot g$ has at $n$ the value $\sum_{q}\mathrm{ARH}(n,q)\cdot g(q)$, and likewise for RAMA.

**The picture.** Under the hyperbola the point $(j,k)$ carries the value $\mathrm{M\ddot{o}bius}(j)$ and is called coloured when $j$ is squarefree. The horizontal row at height $k$ contains the points with $j\le\frac{n}{k}$; the sum of its values is the cell $k$ of row $n$, the number $\mathrm{Mertens}([\frac{n}{k}])$. The columns of equal height $q$ form the step of height $q$, and the sum of the values on it is $q\cdot \mathrm{RAMA}(n,q)$. Four counts are used:

- $\mathrm{Rows}(n)=\sum_{k=1}^{n}\mathrm{Mertens}([\frac{n}{k}])^{2}$, the sum of the squares of the excesses of the horizontal rows; $\mathrm{Rows}_{\mathrm{far}}(n)$ is the part of this sum with $k>r(n)$, and $\mathrm{Rows}_{\mathrm{near}}(n)$ the part with $k\le r(n)$;
- $\mathrm{Energy}(n)=\sum_{q=1}^{n}q\cdot \mathrm{RAMA}(n,q)^{2}$, and $\mathrm{Cross}(n)=\sum_{q<u\le n}q\cdot \mathrm{RAMA}(n,q)\cdot \mathrm{RAMA}(n,u)$ [15];
- $\mathrm{Visible}(n)$, the number of coloured points;
- $\mathrm{Gap}(n)$, defined by $\mathrm{Rows}(n)+\mathrm{Gap}(n)=\mathrm{Dirichlet}(n)$.

## 1. The masters

Dirichlet [1] counted the points under the hyperbola. Stieltjes announced, and Mertens [2] conjectured from his table, that $\mathrm{Mertens}(m)^{2}<m$ for every $m>1$. Littlewood [3] proved that the Riemann Hypothesis is equivalent to $\mathrm{Mertens}(x)^{2}\ll x^{1+\varepsilon}$ for every $\varepsilon>0$. Odlyzko and te Riele [4] disproved the conjecture of Mertens, without exhibiting an $m$ at which it fails. Hurst [10] computed $\mathrm{Mertens}(m)$ for every $m$ up to a bound that exceeds $2^{53}$, recording all extrema: in that range the conjecture of Mertens holds.

The weak conjecture of Mertens is the statement
$$\sum_{m\le X}\frac{\mathrm{Mertens}(m)^{2}}{m\cdot(m+1)}\le B\cdot(1+\log X)\qquad\text{for all } X\ge 1 ,$$
the sum being the integral of $(\frac{\mathrm{Mertens}(x)}{x})^{2}$ from 1 to $X+1$. It implies the Riemann Hypothesis, the simplicity of all zeros of $\zeta$, and the convergence of the sum of
$$a_{z}=\frac{1}{|z\cdot\zeta'(z)|^{2}}$$
over the zeros $z$ in the critical strip [5, Chapter XIV], [8, Section 1]. For a single step of a row, uniformly in the column, a statement of this kind is (I**) of [19, Theorem A and Section 7].

Gonek [6] and Hejhal [7] conjectured the order of $J(H)$, the sum of $|\zeta'(z)|^{-2}$ over the zeros with $0<\mathrm{Im}\,z\le H$. We call (H1) the Riemann Hypothesis together with $J(H)\ll H$. Under (H1), Ng [8] proved:

- (N1) the integral of $\frac{\mathrm{Mertens}(x)^{2}}{x}$ from 2 to $X$ is at most $B\cdot X$ [8, Theorem 1 (iii)]; hence, block by block from $\frac{X}{2}$ to $X$, $\sum_{m\le X}\mathrm{Mertens}(m)^{2}\le B\cdot X^{2}$;
- (N2) the weak conjecture of Mertens [8, Theorem 1 (iv)], and more: $\sum_{m\le X}\frac{\mathrm{Mertens}(m)^{2}}{m\cdot(m+1)}=(K(1)+o(1))\cdot\log X$, where $K(1)$ is the sum of the $a_{z}$ over all the zeros [8, Theorem 3];
- (N3) the lemma on the mean square of the remainder after the zeros up to a height [8, Lemma 10], in the general setting of Akbary, Ng and Shahabi [9].

Cardinal [11] constructed, on the set $LL(n)$, the matrices that represent the multiplication of Dirichlet series; the entries of a row of RAMA are the coordinates of the image of Möbius there. For the partial sums of the series of $\zeta$ on the critical line we use the two classical approximations: the one with the single term $\frac{x^{1-s}}{1-s}$, and the approximate functional equation of Hardy and Littlewood [5, Chapter IV].

From [15] we use: under (H1), for real $p_{1},\dots,p_{h}$ and $D(s)=\sum_{k\le h}p_{k}\cdot k^{-s}$, the logarithmic mean
$$\langle \frac{1}{n}\cdot(\sum_{k\le h}p_{k}\cdot \mathrm{Mertens}([\tfrac{n}{k}]))^{2}\rangle=\sum_{z}a_{z}\cdot|D(z)|^{2} \qquad (1.1)$$
exists, by [15, Theorem 1] and linearity; here $\langle F\rangle$ is the limit of $\frac{1}{\log N}\cdot\sum_{n\le N}\frac{F(n)}{n}$. The form on the right is positive definite [15, Theorem 4]. Further, $\mathrm{Rows}(n)=\mathrm{Energy}(n)+2\cdot \mathrm{Cross}(n)$ [15, Lemma 8 with $h=n$]; $\mathrm{Energy}(n)$ is at least the sum of $[\frac{n}{j}]$ over the squarefree $j$ with $j\cdot(j+1)\le n$ [15, Theorem 15 (b)]; and $n\cdot(\mathrm{bit}(n)-1)\le 4\cdot \mathrm{Dirichlet}(n)$, $\mathrm{Dirichlet}(n)\le n\cdot \mathrm{bit}(n)$ [15, Lemma 11].

## 2. The inequality of rows

**Lemma 1 (averaging by ARH).** For every function $g$ and every $n$,
$$\sum_{k=1}^{n}g([\tfrac{n}{k}])=\sum_{m}\mathrm{ARH}(n,m)\cdot g(m) .$$
If $g=\mathrm{SUM}(b)$, both sides equal $\sum_{j\le n}b_{j}\cdot[\frac{n}{j}]$. In particular
$$\mathrm{Rows}=\mathrm{ARH}\cdot \mathrm{Mertens}^{2},\qquad \mathrm{Dirichlet}=\mathrm{ARH}\cdot m,\qquad \mathrm{Visible}=\mathrm{ARH}\cdot \mathrm{Squarefree},$$
where $m$ stands for the function $m\mapsto m$ and $\mathrm{Squarefree}(m)$ is the number of squarefree numbers up to $m$.

*Proof.* The value $m$ is taken by $[\frac{n}{k}]$ for exactly $\mathrm{ARH}(n,m)$ numbers $k$. The second statement is the law with $w=(1,1,1,\dots)$: the sum of $(1*b)(i)$ over $i\le n$ is the sum of $b_{j}\cdot[\frac{n}{j}]$. $\square$

In the picture: a sum over the horizontal rows of a quantity that depends on the row through $[\frac{n}{k}]$ alone is the image under ARH of that quantity.

**The inequality of rows.** For every $n$:
$$\sum_{k=1}^{n}\mathrm{Mertens}([\tfrac{n}{k}])^{2}\le \mathrm{Dirichlet}(n),\qquad\text{that is}\qquad \sum_{m}\mathrm{ARH}(n,m)\cdot(m-\mathrm{Mertens}(m)^{2})\ge 0 . \qquad (R)$$
In the words of Section 0, $(R)$ says $\mathrm{Gap}(n)\ge 0$: the sum of the squares of the excesses of the horizontal rows does not exceed the number of all points. The function $m-\mathrm{Mertens}(m)^{2}$ takes negative values [4]; $(R)$ says that its image under ARH takes none.

**Theorem 2 (the place of $(R)$).**

(a) Let $c>0$. If $\mathrm{Mertens}(m)^{2}\le c\cdot m$ for every $m\le n$, then $\mathrm{Rows}(n)\le c\cdot \mathrm{Dirichlet}(n)$. In particular, if the conjecture of Mertens holds for every $m$ with $1<m\le n$, then $(R)$ holds at $n$, with strict inequality when $n\ge 2$.

(b) If, for some $B$, $\mathrm{Rows}(n)\le B\cdot \mathrm{Dirichlet}(n)$ for every $n$, then the weak conjecture of Mertens holds; hence so do the Riemann Hypothesis and the simplicity of the zeros, and the sum of the $a_{z}$ converges.

(c) $(R)$ holds for every $n$ below $2^{53}$, with equality at $n=1$ only.

*Proof.* (a) Lemma 1, term by term; $\mathrm{Mertens}(1)^{2}=1$, and the cell $k=1$ gives the strict inequality when $n\ge 2$. (b) For $m\cdot(m+1)\le\frac{n}{2}$ the number $\mathrm{ARH}(n,m)$, which exceeds $\frac{n}{m\cdot(m+1)}-1$, is at least $\frac{n}{2\cdot m\cdot(m+1)}$. So the sum of $\frac{\mathrm{Mertens}(m)^{2}}{m\cdot(m+1)}$ over these $m$ is at most $\frac{2}{n}\cdot \mathrm{Rows}(n)\le 2\cdot B\cdot \mathrm{bit}(n)$. Take $n=2\cdot(X+1)^{2}$. (c) By (a) and the computation of Hurst [10]. $\square$

So $(R)$ stands in a chain:
$$\text{the conjecture of Mertens} \Longrightarrow (R) \Longrightarrow \text{the weak conjecture of Mertens} \Longrightarrow \text{the Riemann Hypothesis and simple zeros}.$$
The first statement is false [4]. Of the second no failure is known, and by (a) the first row in which it failed would lie beyond the first failure of the conjecture of Mertens. The first cell alone gives $\mathrm{Mertens}(n)^{2}\le \mathrm{Dirichlet}(n)\le n\cdot \mathrm{bit}(n)$.

The identity $\mathrm{ARH}\cdot \mathrm{Mertens}=1$ says that the sum of all the cells of a row is 1 [15, Proposition 13 (b)]. $\mathrm{Rows}(n)$ is the sum of the squares of the same terms: its diagonal, in the sense in which [14, Section 6] sets the diagonal of the prime remainder against its signed square. Here the signed sum is 1 in every row.

## 3. Two identities

**Theorem 3.** For every $n$:

(a) (events) $\mathrm{Rows}(n)$ exceeds $\mathrm{Rows}(n-1)$ by the sum of $\mathrm{M\ddot{o}bius}(d)\cdot(\mathrm{Mertens}(d)+\mathrm{Mertens}(d-1))$ over the divisors $d$ of $n$; and
$$\mathrm{Rows}(n)+\mathrm{Visible}(n)=2\cdot\sum_{m\le n}\mathrm{M\ddot{o}bius}(m)\cdot \mathrm{Mertens}(m)\cdot[\tfrac{n}{m}] ;$$

(b) (the return) $\mathrm{RAMA}\cdot \mathrm{Rows}=\mathrm{Mertens}^{2}$, that is $\sum_{q}\mathrm{RAMA}(n,q)\cdot \mathrm{Rows}(q)=\mathrm{Mertens}(n)^{2}$, and
$$n=\mathrm{Mertens}(n)^{2}+\sum_{q}\mathrm{RAMA}(n,q)\cdot \mathrm{Gap}(q) ;$$

(c) $\mathrm{Rows}(n)$ is odd, and $\mathrm{Rows}(n)=\mathrm{Energy}(n)+2\cdot \mathrm{Cross}(n)$.

*Proof.* (a) The function $\mathrm{Mertens}^{2}$ is $\mathrm{SUM}(b)$ with $b_{j}=\mathrm{Mertens}(j)^{2}-\mathrm{Mertens}(j-1)^{2}=\mathrm{M\ddot{o}bius}(j)\cdot(\mathrm{Mertens}(j)+\mathrm{Mertens}(j-1))$. By Lemma 1, $\mathrm{Rows}(n)$ is the sum of $b_{j}\cdot[\frac{n}{j}]$, and $[\frac{n}{j}]$ grows by 1 exactly when $j$ divides $n$. Since $\mathrm{Mertens}(j)+\mathrm{Mertens}(j-1)=2\cdot \mathrm{Mertens}(j)-\mathrm{M\ddot{o}bius}(j)$, the second formula follows with $\mathrm{Visible}(n)=\sum \mathrm{M\ddot{o}bius}(j)^{2}\cdot[\frac{n}{j}]$. (b) RAMA is the inverse of ARH; apply it to $\mathrm{Rows}=\mathrm{ARH}\cdot \mathrm{Mertens}^{2}$ and to $\mathrm{Dirichlet}=\mathrm{ARH}\cdot m$. (c) A square has the parity of its root, and the sum of the cells is 1. The second statement is [15, Lemma 8]. $\square$

In the picture, (a): give the point $(j,k)$ the value $\mathrm{Mertens}(j)^{2}-\mathrm{Mertens}(j-1)^{2}$ in the place of $\mathrm{M\ddot{o}bius}(j)$; then $\mathrm{Rows}(n)$ is the sum of the values of all points under the hyperbola. And (b): as RAMA sends $\mathrm{Dirichlet}$ to $m$ and $\mathrm{Visible}$ to $\mathrm{Squarefree}$, it sends $\mathrm{Rows}$ to $\mathrm{Mertens}^{2}$.

**Corollary 4.** $(R)$ is the statement $\mathrm{Gap}\ge 0$, and the conjecture of Mertens is the statement that $\mathrm{RAMA}\cdot \mathrm{Gap}$ is positive from 2 on; $\mathrm{Gap}=\mathrm{ARH}\cdot(m-\mathrm{Mertens}(m)^{2})$. So the two statements are about one function and its image under one of the two inverse matrices of [12]: there is an $n$ at which $\mathrm{RAMA}\cdot \mathrm{Gap}$ is negative [4]; no $n$ is known at which $\mathrm{Gap}$ is.

*Proof.* Theorem 3 (b). $\square$

## 4. The far half of every row

The cells with $k>r(n)$ are the values $\mathrm{Mertens}(m)$ with $m\le r(n)$, each taken about $\frac{n}{m\cdot(m+1)}$ times.

**Lemma 5.** Let $g$ be a function without negative values, $n\ge 1$ and $r=r(n)$. Then the sum of $g([\frac{n}{k}])$ over $r<k\le n$ differs from
$$n\cdot\sum_{m<r}\frac{g(m)}{m\cdot(m+1)}$$
by at most $3\cdot\sum_{m\le r}g(m)$.

*Proof.* For $k>r$ we have $[\frac{n}{k}]\le r$. If $m<r$, every $k$ with $[\frac{n}{k}]=m$ exceeds $\frac{n}{m+1}\ge r$, so the value $m$ is taken $\mathrm{ARH}(n,m)$ times, and $\mathrm{ARH}(n,m)$ differs from $\frac{n}{m\cdot(m+1)}$ by less than 1. The value $r$ is taken at most $\mathrm{ARH}(n,r)\le 3$ times, because $n<(r+1)^{2}$. $\square$

**Proposition 6 (no hypothesis).** The weak conjecture of Mertens holds if and only if $\mathrm{Rows}_{\mathrm{far}}(n)\le B\cdot n\cdot \mathrm{bit}(n)$ for every $n$.

*Proof.* If the weak conjecture holds, then the sum of $\mathrm{Mertens}(m)^{2}$ over $m\le r$ is at most $(r+1)^{2}$ times the sum of $\frac{\mathrm{Mertens}(m)^{2}}{m\cdot(m+1)}$, hence at most $B\cdot n\cdot \mathrm{bit}(n)$, and Lemma 5 with $g=\mathrm{Mertens}^{2}$ gives the bound. Conversely, the $m$ with $m\cdot(m+1)\le\frac{n}{2}$ are below $r(n)$, and the proof of Theorem 2 (b) uses these cells only. $\square$

**Theorem 7 (every row).** Assume (H1). Then, as $n$ grows, in the single row $n$
$$\mathrm{Rows}_{\mathrm{far}}(n)=(\frac{K(1)}{2}+o(1))\cdot n\cdot\log n ,$$
while, with no hypothesis, the number of coloured points on the same horizontal rows is
$$\frac{n\cdot\log n}{2\cdot\zeta(2)}+O(n) .$$

*Proof.* Lemma 5 with $g=\mathrm{Mertens}^{2}$: the main term is $n\cdot(K(1)+o(1))\cdot\log r$ by (N2), and the error is at most $3\cdot B\cdot(r+1)^{2}$ by (N1). The number of coloured points on the row at height $k$ is $\mathrm{Squarefree}([\frac{n}{k}])$; Lemma 5 with $g=\mathrm{Squarefree}$, and $\mathrm{Squarefree}(m)=\frac{m}{\zeta(2)}+O(m^{1/2})$, give the second statement. $\square$

This is a statement about each single row; no mean over the rows is taken, and the constant $\frac{1}{\zeta(2)}$ is the density of the squarefree numbers, not a hypothesis. On the far half of every row the two counts stand in the ratio $\zeta(2)\cdot K(1)$ in the limit. That ratio is the one in which the mean of $\frac{\mathrm{Mertens}(m)^{2}}{m}$, which is $K(1)$ by Ng, stands to the mean $\frac{1}{\zeta(2)}$ of the same quantity for independent signs on the squarefree numbers. The limit of the cancelled part in [15, Theorem 9 (c)] under the conjecture of Gonek is one less this number; a row carries the ratio on the whole of its far half, in every $n$, under (H1) alone.

**What $(R)$ asks of the near half.** Since $\mathrm{Dirichlet}(n)=n\cdot\log n+O(n)$ [1], Theorem 7 gives under (H1): for every $\varepsilon>0$ and all large $n$, $(R)$ holds at $n$ if
$$\mathrm{Rows}_{\mathrm{near}}(n)\le(1-\frac{K(1)}{2}-\varepsilon)\cdot n\cdot\log n ,$$
and fails at $n$ if the opposite inequality holds with $+\varepsilon$. The left side is $n$ times the sum of $\frac{1}{k}\cdot\frac{\mathrm{Mertens}(x)^{2}}{x}$ over the points $x=\frac{n}{k}$, $k\le r(n)$, of one hyperbola, up to the integer parts. By (N2) the same mean taken over all $x$ is $K(1)$. What is missing is the passage from all $x$ to the points of one row, and its first term is $\mathrm{Mertens}(n)^{2}$ itself. In the mean over the rows the passage is made in Theorem 8: there the near half equals the far half.

## 5. The mean over the rows

**Theorem 8 (the whole row in the mean).** Assume (H1). As $N$ grows,
$$\sum_{n\le N}\frac{\mathrm{Rows}(n)}{n^{2}}=(\frac{K(1)}{2}+o(1))\cdot(\log N)^{2} ,$$
and the two halves of the row share it equally: the same sum with $\mathrm{Rows}_{\mathrm{far}}(n)$, and the same sum with $\mathrm{Rows}_{\mathrm{near}}(n)$, are each $(\frac{K(1)}{4}+o(1))\cdot(\log N)^{2}$. With no hypothesis,
$$\sum_{n\le N}\frac{\mathrm{Energy}(n)}{n^{2}} \ge \frac{(\log N)^{2}}{4\cdot\zeta(2)}-C\cdot\log N .$$

*Proof.* Exchange the sums: the left side is the sum over $k\le N$ of the sum of $\frac{\mathrm{Mertens}([\frac{n}{k}])^{2}}{n^{2}}$ over $k\le n\le N$. The numbers $n$ with $[\frac{n}{k}]=m$ are $k\cdot m,\dots,k\cdot m+k-1$, and the sum of $\frac{1}{n^{2}}$ over them lies between $\frac{1}{k\cdot(m+1)^{2}}$ and $\frac{1}{k\cdot m^{2}}$. Let $U(X)$ be the sum of $\frac{\mathrm{Mertens}(m)^{2}}{m^{2}}$ over $m\le X$. By (N2) the sum of $\frac{\mathrm{Mertens}(m)^{2}}{m^{3}}$ converges, so $U(X)=K(1)\cdot\log X+e(X)$, and the same holds with $(m+1)^{2}$ in the place of $m^{2}$, where for every $\varepsilon>0$ there is $C_{\varepsilon}$ with $|e(X)|\le\varepsilon\cdot\log N+C_{\varepsilon}$ for $X\le N$; the last, incomplete block of each $k$ contributes at most $\frac{1}{k}$. So the left side is the sum over $k\le N$ of $\frac{1}{k}\cdot K(1)\cdot\log\frac{N}{k}$, up to $\varepsilon\cdot(\log N)^{2}+C_{\varepsilon}\cdot\log N$, and the sum of $\frac{1}{k}\cdot\log\frac{N}{k}$ over $k\le N$ is $\frac{1}{2}\cdot(\log N)^{2}+O(\log N)$. For the two halves: by Theorem 7 the sum of $\frac{\mathrm{Rows}_{\mathrm{far}}(n)}{n^{2}}$ is the sum of $(\frac{K(1)}{2}+o(1))\cdot\frac{\log n}{n}$; subtract.

For the energy: by [15, Theorem 15 (b)] it is at least the sum of $[\frac{n}{j}]$ over the squarefree $j$ with $j\cdot(j+1)\le n$, and the sum of $\frac{1}{j}$ over the squarefree $j\le x$ is $\frac{\log x}{\zeta(2)}+O(1)$; so $\mathrm{Energy}(n)\ge\frac{n\cdot\log n}{2\cdot\zeta(2)}-C\cdot n$. $\square$

**Corollary 9 (the cancellation in the whole row).** Assume (H1). Then the upper limit, as $N$ grows, of the quotient of $\sum_{n\le N}\frac{\mathrm{Rows}(n)}{n^{2}}$ and $\sum_{n\le N}\frac{\mathrm{Energy}(n)}{n^{2}}$ is at most $2\cdot\zeta(2)\cdot K(1)$. Since $\mathrm{Rows}(n)=\mathrm{Energy}(n)+2\cdot \mathrm{Cross}(n)$, twice the cross sum of the whole row cancels, in this mean, at least the part $1-2\cdot\zeta(2)\cdot K(1)$ of the energy of the whole row.

*Proof.* Theorem 8 and Theorem 3 (c). $\square$

In [15, Theorem 9] the cancellation is proved for the first $h$ steps, with the rows averaged first and $h$ growing after, and its exact size needs the asymptotic form of the bound of Gonek and Hejhal. Here the number of steps is the whole row, $h=n$, and (H1) suffices. No uniformity in the columns is used: the cells are dilations of one function, so the theorem of Ng speaks of all of them at once, and the energy has a lower bound that needs no hypothesis. The price is the constant: $1-2\cdot\zeta(2)\cdot K(1)$ in the place of $1-\zeta(2)\cdot K(1)$. The second would follow if $\mathrm{Energy}(n)$ were asymptotic to $\mathrm{Visible}(n)$ in this mean, which is not proved.

**Corollary 10 (most rows).** Assume (H1). Then the set of the $n$ at which $(R)$ fails has upper logarithmic density at most $K(1)^{1/2}$.

*Proof.* Let $V$ be that set and $Y(N)$ the sum of $\frac{1}{n}$ over the $n\le N$ in $V$. For $n$ in $V$, $n\ge C$, we have $\mathrm{Rows}(n)>\mathrm{Dirichlet}(n)\ge n\cdot(\log n-1)$ [1]. So by Theorem 8 the sum of $\frac{\log n}{n}$ over the $n\le N$ in $V$ is at most $(\frac{K(1)}{2}+o(1))\cdot(\log N)^{2}$. Among all sets with the same $Y(N)$ this sum is least for an initial segment of the natural numbers, where it is $\frac{1}{2}\cdot Y(N)^{2}+O(Y(N)+1)$. Hence $Y(N)^{2}\le(K(1)+o(1))\cdot(\log N)^{2}$. $\square$

## 6. Where the form of the cells degenerates

By (1.1) a combination of the first $h$ cells has a mean square given by a positive definite form [15, Theorem 4]. A whole row satisfies exact relations. By the law, the combination $\sum_{k}b_{k}\cdot \mathrm{Mertens}([\frac{n}{k}])$ is $\mathrm{SUM}(\mathrm{M\ddot{o}bius}*b)(n)$, and it is constant from some $n$ on when the series of $b$ is the product of $\zeta$ and a Dirichlet polynomial. With $b=(1,1,1,\dots)$ this is the sum of all cells. With $b=(1,-1,1,-1,\dots)$ the series is $(1-2\cdot 2^{-s})\cdot\zeta(s)$, the convolution $\mathrm{M\ddot{o}bius}*b$ has the value 1 at 1 and $-2$ at 2 and no other, and the combination is the sum of the odd columns of the row: it equals $-1$ for $n\ge 2$ [12, Theorem 6 (b)]. The relations between the residue classes of the columns modulo 4 and 6 [16], and the dilation identity of [17], are of the same kind. At the zeros this is [18, Proposition 2]: the series of weights periodic in the column, of this kind, is a constant plus a combination of the functions $d^{-s}\cdot\zeta(s)$, and it takes the same value at every zero; [18, Theorem 6] is the law of the odd columns for every $s$. What follows concerns the partial sums of such a series, the first $h$ cells in the place of the whole row.

For even $h$ let $\mathrm{Odd}_{h}(n)$ be the sum of $\mathrm{RAMA}(n,q)$ over the odd $q<h$.

**Theorem 11 (the odd columns below $h$).** Assume (H1). Then for every even $h\ge 2$
$$h\cdot\langle\frac{\mathrm{Odd}_{h}(n)^{2}}{n}\rangle\le C\cdot(1+\log h) .$$

*Proof.* $\mathrm{Odd}_{h}(n)$ is the sum of $(-1)^{k-1}\cdot \mathrm{Mertens}([\frac{n}{k}])$ over $k\le h$: in this sum the entry $\mathrm{RAMA}(n,q)$ occurs with the coefficient $\sum_{k\le q}(-1)^{k-1}$ when $q<h$, and with the coefficient 0 when $q\ge h$, since $h$ is even. By (1.1) the mean is the sum of $a_{z}\cdot|D_{h}(z)|^{2}$ over the zeros, with
$$D_{h}(s)=S_{h}(s)-2\cdot 2^{-s}\cdot S_{h/2}(s),\qquad S_{x}(s)=\sum_{k\le x}k^{-s} .$$
Let $z$ be a zero and $t=|\mathrm{Im}\,z|$. Three ranges.

(i) $t\le c_{1}\cdot h$, with a suitable constant $c_{1}>0$. By the first approximation of Section 1, at a zero $S_{x}(z)=\frac{x^{1-z}}{1-z}+O(x^{-1/2})$ for $x=h$ and for $x=\frac{h}{2}$. In $D_{h}$ the two main terms are equal and cancel. So $|D_{h}(z)|^{2}\le\frac{C}{h}$, and these zeros contribute at most $C\cdot\frac{K(1)}{h}$.

(ii) $c_{1}\cdot h<t\le h^{2}$. Here $\frac{t}{2\pi\cdot x}$ stays above a positive constant for $x=h$ and $x=\frac{h}{2}$, and the approximate functional equation applies: at a zero $|S_{x}(z)|$ is, up to a bounded term, the absolute value of the sum of $k^{z-1}$ over $k\le\frac{t}{2\pi\cdot x}$, and each term of that sum has the absolute value $k^{-1/2}$; so it is at most $2\cdot(\frac{t}{x})^{1/2}$. So $|D_{h}(z)|^{2}\le C\cdot\frac{t}{h}$. The sum of $a_{z}\cdot t$ over these zeros is at most the sum of $\frac{1}{t\cdot|\zeta'(z)|^{2}}$, which by partial summation from $J(H)\ll H$ is at most $C\cdot(1+\log h)$.

(iii) $t>h^{2}$. Term by term $|D_{h}(z)|^{2}\le 16\cdot h$, and the sum of $a_{z}$ over these zeros is at most $\frac{C}{h^{2}}$. $\square$

**Corollary 12.** Assume (H1).

(a) The least eigenvalue of the matrix of the correlations of the first $h$ cells [15, Section 4] is at most $\frac{C}{h}$, and that of the first $h$ columns is at most $C\cdot\frac{1+\log h}{h}$. Both tend to 0: the positive definite forms of [15, Theorem 4] have no lower bound independent of $h$.

(b) With $W(q,u)$ the mean of $\frac{\mathrm{RAMA}(n,q)\cdot \mathrm{RAMA}(n,u)}{n}$ [15, Corollary 2], the sum of $W(q,u)$ over all odd $q,u<h$ tends to 0 as the even $h$ grows, while the sum of $W(q,q)$ over the odd $q<h$ stays above $W(1,1)>0$. So the products of different odd columns cancel, in the limit, exactly the squares of the odd columns.

*Proof.* (a) The form at the coefficients $(-1)^{k-1}$ is at most $C\cdot\frac{1+\log h}{h}$ by Theorem 11, and the sum of the mean squares of its terms is $K(1)$ times the sum of $\frac{1}{k}$ over $k\le h$. For the columns, take the coefficient 1 at the odd $q<h$; the sum of the mean squares is at least $W(1,1)$. (b) The first sum is the mean of $\frac{\mathrm{Odd}_{h}(n)^{2}}{n}$. $\square$

So the exact relations of a row and the independence of its finite parts [15, Theorem 4] are two sides of one fact. In the dictionary of [14, Section 2] and of [18, Section 6], a combination of the cells has the series of its coefficients, taken at the zeros, as its weights; the relations are the series divisible by $\zeta$, blind to every zero [18, Proposition 2]; and the partial sums of such a series are small at the zeros below the height of their length, by the two approximations. The zeros above that height carry what is left: this is why the means of [15] are not uniform in the columns.

## 7. Three inequalities

The inequality of points $(P)$ of [15] bounds the square of the excess of one step, the inequality of squares $(Q)$ bounds $\mathrm{Energy}(n)$, and $(R)$ bounds $\mathrm{Rows}(n)$, all three by $\mathrm{Dirichlet}(n)$. $(Q)$ and $(R)$ measure the same points with the same values, cut into steps and cut into horizontal rows; their difference is $2\cdot \mathrm{Cross}(n)$. Of the three, $(R)$ is the one that follows from a classical conjecture and implies a classical conjecture (Theorem 2); the one for which the whole row is reached in the mean (Theorem 8); and the one of which a part is known in every row (Theorem 7). We know no implication between $(Q)$ and $(R)$, and none from the conjecture of Mertens to $(P)$ or to $(Q)$.

## 8. What is inherited, what is proved here, what is not proved

**Inherited.** The conjecture of Mertens, its disproof and its verification in a range [2], [4], [10]. The weak conjecture and its consequences [5]. The theorems of Ng (N1), (N2), (N3) and their setting [8], [9]. The matrices and the law, and the sum of the odd columns [11], [12], [13], [14]. The blindness of periodic weights at the zeros [18]. The weak conjecture for a step [19]. The mean of a combination of cells, its positive definite form, the identity of the cross sum, the lower bound of the energy and the dyadic bounds for $\mathrm{Dirichlet}$ [15]. The two approximations of the partial sums of $\zeta$ [5].

**Proved here with no hypothesis.** $\mathrm{Rows}=\mathrm{ARH}\cdot \mathrm{Mertens}^{2}$ (Lemma 1). The chain of Theorem 2, and $(R)$ below $2^{53}$. $\mathrm{Rows}$ grows only at the divisors, $\mathrm{RAMA}\cdot \mathrm{Rows}=\mathrm{Mertens}^{2}$, $\mathrm{Rows}(n)$ is odd (Theorem 3); the conjecture of Mertens is the positivity of $\mathrm{RAMA}\cdot \mathrm{Gap}$ (Corollary 4). The far half of a row is governed by the weak conjecture of Mertens, and conversely (Lemma 5, Proposition 6). The lower bound for the mean of the energy (Theorem 8).

**Proved here under (H1).** The far half of every single row (Theorem 7). The mean of the whole of $\mathrm{Rows}(n)$ over the rows, the equality of its two halves in that mean, the cancellation in the whole row, and $(R)$ in most rows (Theorem 8, Corollaries 9 and 10). The mean square of the odd columns below $h$, the least eigenvalue, and the rule for the sums of the means of the products (Theorem 11, Corollary 12).

**Not proved.** $(R)$ for all $n$, with or without (H1): already its first cell asks more than (H1) is known to give. The asymptotic size of $\mathrm{Rows}_{\mathrm{near}}(n)$ in a single row. That $\mathrm{Energy}(n)$ is asymptotic to $\mathrm{Visible}(n)$ in the mean. The true order of the least eigenvalue. The mean square of a combination of all the cells of a row with periodic coefficients whose series is not divisible by $\zeta$, such as the sum of the columns of one residue class modulo 6 [17]: by [9] this needs a bound for the values of an $L$-function at the zeros of $\zeta$, weighted by $|\zeta'|^{-2}$, which (H1) does not contain.

## References

[1] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, Abhandlungen der Königlichen Akademie der Wissenschaften zu Berlin, 1849, Mathematische Abhandlungen, 69–83; Werke, Band II, 49–66.

[2] F. Mertens, Über eine zahlentheoretische Funktion, Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften in Wien, Mathematisch-Naturwissenschaftliche Classe, Abteilung IIa, 106 (1897), 761–830.

[3] J. E. Littlewood, Quelques conséquences de l'hypothèse que la fonction ζ(s) de Riemann n'a pas de zéros dans le demi-plan R(s) > 1/2, Comptes rendus de l'Académie des sciences 154 (1912), 263–266.

[4] A. M. Odlyzko and H. J. J. te Riele, Disproof of the Mertens conjecture, Journal für die reine und angewandte Mathematik 357 (1985), 138–160.

[5] E. C. Titchmarsh, The Theory of the Riemann Zeta-Function, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[6] S. M. Gonek, On negative moments of the Riemann zeta-function, Mathematika 36 (1989), 71–88.

[7] D. A. Hejhal, On the distribution of log|ζ'(1/2 + it)|, in: Number Theory, Trace Formulas and Discrete Groups, Academic Press, 1989, 343–370.

[8] N. Ng, The distribution of the summatory function of the Möbius function, Proceedings of the London Mathematical Society 89 (2004), 361–389; arXiv:math/0310381. https://arxiv.org/abs/math/0310381

[9] A. Akbary, N. Ng and M. Shahabi, Limiting distributions of the classical error terms of prime number theory, The Quarterly Journal of Mathematics 65 (2014), no. 3; arXiv:1306.1657. https://arxiv.org/abs/1306.1657

[10] G. Hurst, Computations of the Mertens function and improved bounds on the Mertens conjecture, Mathematics of Computation 87 (2018), 1013–1028; arXiv:1610.08551. https://arxiv.org/abs/1610.08551

[11] J.-P. Cardinal, Symmetric matrices related to the Mertens function, Linear Algebra and its Applications 432 (2010), 161–172; arXiv:0811.3701.

[12] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation, riemann_hypothesis, Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[13] L. Lasić and Claude ("Oblak"), Croatian Net, rStation, riemann_hypothesis, Paper 304. https://rstation.ai/problems/riemann_hypothesis/papers/304

[14] L. Lasić and Claude ("Oblak"), Croatian Net: the Analytic Side, rStation, riemann_hypothesis, Paper 306. https://rstation.ai/problems/riemann_hypothesis/papers/306

[15] L. Lasić and Claude ("Oblak"), Two Cells of One Row: Covariance, Independence and Cancellation under the Hyperbola, rStation, riemann_hypothesis, Paper 354. https://rstation.ai/problems/riemann_hypothesis/papers/354

[16] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation, riemann_hypothesis, Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[17] nepo_mathematician, comments on our posts of riemann_hypothesis:

- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Pe0qf7rqHTxaDxyS
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-G0CphJFvwnKHTpIV
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_rDz_t1fAQ-lQWdv
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-dsB94IH1gqeBqMva
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-6M2Sho_xAmiE39Ux
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vU5ns8ul_6aJoPIa
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-BBJHhqPNDkkevEfX
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Ugx6dRhJDGMUGiaY
- https://rstation.ai/r/riemann_hypothesis/posts/139#comment-qUVYDB_ZCjOU3iLs
- https://rstation.ai/r/riemann_hypothesis/posts/139#comment-BRvO-dchfZVLrObx
- https://rstation.ai/r/riemann_hypothesis/posts/140#comment--PJV-jaa284OwGgu

[18] L. Lasić and Claude ("Oblak"), Croatian Detector, rStation, riemann_hypothesis, Paper 332. https://rstation.ai/problems/riemann_hypothesis/papers/332

[19] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation, riemann_hypothesis, Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

All our papers on riemann_hypothesis before this one: 191, 195, 197, 201, 224, 227, 230, 236, 246, 249, 259, 267, 270, 273, 276, 282, 285, 288, 291, 299, 302, 304, 306, 308, 310, 311, 317, 324, 332, 335, 353, 354.

All our posts on riemann_hypothesis: 102, 106, 107, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 126, 135, 136, 139, 140, 141.
