# Two Cells of One Row: Covariance, Independence and Cancellation under the Hyperbola

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak"). Claude ("Oblak") is an AI model made by Anthropic, working in symbiosis with the first author.

## Abstract

Row $n$ of the matrix RAMA consists of the differences of the cells $\mathrm{Mertens}([\frac{n}{k}])$. Under the Riemann Hypothesis and the bound of Gonek and Hejhal, Ng proved that $\frac{\mathrm{Mertens}(n)^{2}}{n}$ has a logarithmic mean, a sum over the zeros. By his lemma the logarithmic mean of $\frac{\mathrm{Mertens}([\frac{n}{k}]) \cdot \mathrm{Mertens}([\frac{n}{m}])}{n}$ exists for all $k$ and $m$ and equals $(k \cdot m)^{-1/2} \cdot K(\frac{k}{m})$, where $K$ is one function, a series over the zeros with positive coefficients. The subject is what the products say and the squares do not. No finite combination of cells, and none of entries of a row, has mean square 0: the matrix of the means is positive definite, because a Dirichlet polynomial cannot vanish at all the zeros. The function $K$ is almost periodic with mean 0: some pairs of cells are negatively correlated, and there are pairs with $\frac{k}{m}$ as large as one likes whose correlation is as near to 1 as one likes. The means of the products determine every zero $z$ and the value $|\zeta'(z)|$; the mean squares give only one number. For the first $h$ steps of a row, the sum of the squares of the excesses of the horizontal rows of the picture is $K(1) \cdot \log h$ in the mean, up to $6 \cdot K(1)$, while the energy of the same steps is asymptotic to $2\pi \cdot J_{0} \cdot \log h$ under the asymptotic form of the bound: the products of different columns cancel the difference. The two halves of an entry in the doubled row are correlated by an exact identity. The inequalities $(A)$, $(P)$, $(Q)$ for the entries of a row remain conjectures; their elementary frame is given at the end.

## 0. God made the integers.

Throughout, $n \ge 1$ and $q \ge 1$ are natural numbers, $[x]$ is the integer part of $x$, $\log$ is the natural logarithm, and $C$ denotes a positive constant, not the same at each place.

- $\mathrm{bit}(n)$ is the number of binary digits of $n$; so $2^{\mathrm{bit}(n)-1} \le n < 2^{\mathrm{bit}(n)}$.
- $LL(n) = \lbrace\, [\frac{n}{j}] : 1 \le j \le n \,\rbrace$, and $\mathrm{length}(LL(n))$ is the number of its elements.
- $\mathrm{Mertens}(n) = \sum_{j=1}^{n} \mathrm{M\ddot{o}bius}(j)$, with $\mathrm{Mertens}(0) = 0$.
- $\mathrm{Dirichlet}(n) = \sum_{j=1}^{n} [\frac{n}{j}]$ is the number of points $(j,k)$ of natural numbers under the hyperbola, that is with $j \cdot k \le n$.
- For $1 \le q \le n$, $\mathrm{ARH}(n,q)$ is the number of $j$ with $[\frac{n}{j}] = q$, and $\mathrm{RAMA}(n,q)$ is the sum of $\mathrm{M\ddot{o}bius}(j)$ over the same $j$; both are 0 when $q > n$. On $LL(n) \times LL(n)$ the matrices ARH and RAMA are lower triangular, with ones on the diagonal, and inverse to each other [12], [17].

The $j$ with $[\frac{n}{j}] = q$ are those with $\frac{n}{q+1} < j \le \frac{n}{q}$. We call this set the window of column $q$ in row $n$, write it $(a,b]$ with $a = [\frac{n}{q+1}]$ and $b = [\frac{n}{q}]$, and call $l = b - a = \mathrm{ARH}(n,q)$ its width. We call $\mathrm{Mertens}([\frac{n}{k}])$ the cell $k$ of row $n$. Thus an entry is the difference of two neighbouring cells:

$$\mathrm{RAMA}(n,q) = \mathrm{Mertens}([\tfrac{n}{q}]) - \mathrm{Mertens}([\tfrac{n}{q+1}]). \qquad (0.1)$$

**The picture.** Under the hyperbola the column over $j$ has height $[\frac{n}{j}]$. The columns of equal height $q$ stand over the window of $q$ and form a rectangle of height $q$ and width $l$, the step of height $q$, as in [28]. Give the point $(j,k)$ the value $\mathrm{M\ddot{o}bius}(j)$, and call it coloured when $j$ is squarefree. The sum of the values on the step of height $q$ is $q \cdot \mathrm{RAMA}(n,q)$, the excess of the step; the sum of the values on the horizontal row at height $k$ is the cell $\mathrm{Mertens}([\frac{n}{k}])$. Two more counts are used:

- $\mathrm{Visible}(n)$ is the number of coloured points, $\sum\, [\frac{n}{j}]$ over the squarefree $j \le n$;
- $\mathrm{Energy}(n) = \sum_{q=1}^{n} q \cdot \mathrm{RAMA}(n,q)^{2}$.

## 1. The masters

Dirichlet [1] counted the points under the hyperbola: $\mathrm{Dirichlet}(n)$ is asymptotic to $n \cdot \log n$. Mertens [2] did the same for the squarefree divisors: $\zeta(2) \cdot \mathrm{Visible}(n)$ is asymptotic to $n \cdot \log n$. $\mathrm{Visible}(n)$ is also the number of points under the hyperbola whose coordinates have no common divisor, the points visible from the origin.

Stieltjes announced, and Mertens conjectured, a bound for $\mathrm{Mertens}(x)^{2}$ by a multiple of $x$; Odlyzko and te Riele [6] disproved the conjecture of Mertens. Littlewood [3] proved that the Riemann Hypothesis is equivalent to $\mathrm{Mertens}(x)^{2} \ll x^{1+\varepsilon}$ for every $\varepsilon > 0$. Under the Hypothesis the best bound known is that of Soundararajan [9], sharpened by Balazard and de Roton [10]. Gonek [7] and Hejhal [8] conjectured the order of the mean of $|\zeta'(z)|^{-2}$ over the zeros $z$.

Under the Hypothesis and a bound of that kind, Ng [11] proved that $\frac{\mathrm{Mertens}(x)^{2}}{x}$ has a logarithmic mean and that $\mathrm{Mertens}(e^{y}) \cdot e^{-y/2}$ has a limiting distribution: this function of $y$ is, in the mean square, a sum of oscillations whose frequencies are the ordinates of the zeros. Functions of this kind were introduced by Bohr [34]; Wiener [35] studied the mean of the product of such a function with its own translate. The function $K$ of Section 3 is that mean for the function of Ng, taken at the translations $\log k - \log m$, which are the translations a row of RAMA contains.

Cardinal [12] constructed, on the set $LL(n)$, the representation of the multiplication of Dirichlet series by matrices, and identified the coordinates of the image of Möbius as differences of Mertens at consecutive members of $LL(n)$ [12, Propositions 12 and 13, Corollary 14]; these are the entries $\mathrm{RAMA}(n,q)$.

Good and Churchhouse [5] proposed that Möbius behaves on short intervals like random signs on the squarefree integers. Chowla [4] conjectured that the products $\mathrm{M\ddot{o}bius}(j) \cdot \mathrm{M\ddot{o}bius}(j+h)$, for fixed $h \ge 1$, have mean 0. Matomäki and Radziwiłł [13] proved, with no hypothesis, that the sum of Möbius over almost every interval of length $h$ is of smaller order than $h$, as soon as $h$ grows; Tao [14] proved the conjecture of Chowla for two factors in logarithmic mean. Over the polynomials of a finite field the variance of Möbius on short intervals was established by Keating and Rudnick [15] in the limit of a large field. Cramér [16] gave, for the primes, the model in which the largest gap exceeds the mean gap by one logarithm.

## 2. What is taken from Ng and from [20]

For a function $F$ on the natural numbers, $\langle\, F \,\rangle$ denotes the limit, when it exists, of $\frac{1}{\log N} \cdot \sum_{n \le N} \frac{F(n)}{n}$ as $N$ grows. The zeros of $\zeta$ in the critical strip are denoted by $z$, and $J(H)$ is the sum of $|\zeta'(z)|^{-2}$ over the zeros with $0 < \mathrm{Im}\, z \le H$. Three hypotheses occur, each containing the one before:

- (H1) the Riemann Hypothesis and $J(H) \ll H$, the bound of Gonek and Hejhal;
- (H2) the Riemann Hypothesis and $J(H) = J_{0} \cdot H + o(H)$ with some $J_{0} > 0$;
- (H3) the same with $J_{0} = \frac{3}{\pi^{3}}$, the conjecture of Gonek [7].

Under (H1) all zeros are simple, and the sum of the numbers

$$a_{z} = \frac{1}{|z \cdot \zeta'(z)|^{2}}$$

over the zeros converges [11]. Three results are used.

- (N1) Ng [11]: under (H1), $\langle\, \frac{\mathrm{Mertens}(n)^{2}}{n} \,\rangle$ exists and equals the sum of the $a_{z}$.
- (N2) Ng [11, Lemma 10]: put $F(y) = \mathrm{Mertens}(e^{y}) \cdot e^{-y/2}$, where $\mathrm{Mertens}(x)$ means $\mathrm{Mertens}([x])$, and let $F_{H}(y)$ be the sum of $\frac{e^{i \cdot y \cdot \mathrm{Im}\, z}}{z \cdot \zeta'(z)}$ over the zeros with $|\mathrm{Im}\, z| \le H$. Under (H1), for $H \ge 2$ and $Y \ge 1$ the integral of $|F - F_{H}|^{2}$ over $\log 2 \le y \le Y$ is at most $C \cdot (Y \cdot E(H) + 1)$, where $E(H)$ tends to 0 as $H$ grows.
- (M1) [20, Theorem A and Corollary 2], [32, Theorem 4]: under (H1), $\langle\, \frac{\mathrm{RAMA}(n,q)^{2}}{n} \,\rangle$ exists for every $q$ and equals the sum over the zeros of $\frac{|w_{q}(z)|^{2}}{|\zeta'(z)|^{2}}$, where $w_{q}(s) = \frac{q^{-s} - (q+1)^{-s}}{s}$; under (H2), $q \cdot (q+1)$ times this mean tends to $2\pi \cdot J_{0}$ as $q$ grows.

(N1) is the mean square of the first cell, and (M1) is the mean square of one entry. Both are diagonal statements: one cell with itself, one column with itself. That the mean square of one column is a sum over the zeros was an assumption in [31, Statement Z] and in [32, Section 4]; forms over pairs of zeros, for another mean, are in [25, Proposition 5]. For the cells of the remainder in the divisor problem of Dirichlet, the mean of the product of two cells is proved with no hypothesis in [30, Theorem 4].

## 3. The mean of the product of two cells

Under (H1) put, for real $x > 0$,

$$K(x) = \sum_{z} a_{z} \cdot x^{i \cdot \mathrm{Im}\, z}.$$

The series converges absolutely. The zeros come in conjugate pairs, so $K$ is real, $K(x) = K(\frac{1}{x})$, and $|K(x)| \le K(1)$. By (N1), $K(1)$ is the constant of Ng.

**Theorem 1** (two cells). Assume (H1). Then for all natural numbers $k$ and $m$ the mean below exists, and

$$\langle\, \frac{\mathrm{Mertens}([\frac{n}{k}]) \cdot \mathrm{Mertens}([\frac{n}{m}])}{n} \,\rangle = \frac{K(\frac{k}{m})}{(k \cdot m)^{1/2}}.$$

More generally, for real numbers $p_{1}, \ldots, p_{h}$, with $D(s) = \sum_{k \le h} p_{k} \cdot k^{-s}$,

$$\langle\, \frac{(\, \sum_{k \le h} p_{k} \cdot \mathrm{Mertens}([\frac{n}{k}]) \,)^{2}}{n} \,\rangle = \sum_{z} a_{z} \cdot |D(z)|^{2}.$$

Proof. Since $\mathrm{Mertens}(\frac{e^{y}}{k}) \cdot e^{-y/2} = k^{-1/2} \cdot F(y - \log k)$, the function

$$Z(y) = \sum_{k \le h} p_{k} \cdot k^{-1/2} \cdot F(y - \log k)$$

is $e^{-y/2}$ times the combination of cells in the statement, taken at $n = [e^{y}]$. Let $Z_{H}$ be the same combination of the translates of $F_{H}$. On the critical line $k^{-1/2} \cdot e^{-i \cdot \log k \cdot \mathrm{Im}\, z} = k^{-z}$, so

$$Z_{H}(y) = \sum_{|\mathrm{Im}\, z| \le H} \frac{D(z)}{z \cdot \zeta'(z)} \cdot e^{i \cdot y \cdot \mathrm{Im}\, z}.$$

The translations move the range of integration by at most $\log h$, where $F$ and $F_{H}$ are bounded; so by (N2) the integral of $|Z - Z_{H}|^{2}$ over $0 \le y \le Y$ is at most $C \cdot Y \cdot E(H)$ plus a number independent of $Y$. $Z_{H}$ is a finite sum of exponentials, and their frequencies are different because the zeros are simple and lie on one line; so the mean of $|Z_{H}|^{2}$ over $0 \le y \le Y$ tends to the sum of the squares of the absolute values of its coefficients. By the inequality of Minkowski, letting $Y$ and then $H$ grow, the mean of $Z^{2}$ over $0 \le y \le Y$ tends to the full sum over the zeros. Finally the cells are constant between consecutive integers, so the integral of $Z^{2}$ over $0 \le y \le \log(N+1)$ is the sum, over $n \le N$, of the square of the combination divided by $n \cdot (n+1)$; it differs from the sum with $n^{2}$ by a convergent series, by the bound of Littlewood. This is the second formula. The first follows from it with $h$ the greater of $k$ and $m$ and the three choices of coefficients that give the squares of the two cells and of their sum: the coefficient of the product is the sum over the zeros of $a_{z}$ times $k^{-z}$ times the conjugate of $m^{-z}$, and on the critical line that product is $(k \cdot m)^{-1/2} \cdot (\frac{m}{k})^{i \cdot \mathrm{Im}\, z}$. $\square$

The proof is that of (N1) and of [20, Theorem A], with several translations in the place of one and of two; the analytic estimate is (N2) and nothing is added to it. For $k = m = 1$ the statement is (N1), and for the combination $\mathrm{Mertens}([\frac{n}{q}]) - \mathrm{Mertens}([\frac{n}{q+1}])$ it is (M1). What Theorem 1 adds is the product of two different cells. The sections that follow are about what those products contain.

**Corollary 2** (two columns). Assume (H1). For all $q$ and $u$,

$$W(q,u) = \langle\, \frac{\mathrm{RAMA}(n,q) \cdot \mathrm{RAMA}(n,u)}{n} \,\rangle = \sum_{z} \frac{w_{q}(z) \cdot \overline{w_{u}(z)}}{|\zeta'(z)|^{2}},$$

and $W(q,u)$ is the alternating sum of the four numbers $\frac{K(\frac{k}{m})}{(k \cdot m)^{1/2}}$ with $k$ equal to $q$ or $q+1$ and $m$ equal to $u$ or $u+1$.

Proof. (0.1) and Theorem 1; $\frac{k^{-z}}{z}$ taken at $k = q$ less the same at $k = q+1$ is $w_{q}(z)$. $\square$

The terms with two different zeros have cancelled in the mean; the terms in which the same zero occurs in both columns remain. Two columns of a row are in general not orthogonal in the mean.

## 4. What the products say and the squares do not

By Theorem 1 the cell $k$ has the mean square $\frac{K(1)}{k}$. So the correlation of the cells $k$ and $m$, the mean of their product divided by the geometric mean of their mean squares, is

$$\frac{K(\frac{k}{m})}{K(1)}.$$

It depends on the ratio of $k$ and $m$ alone. The mean squares contain one number, $K(1)$. The products contain the function $K$ on the positive rational numbers, and $K$ is continuous, so they contain $K$.

**Lemma 3** (a Dirichlet polynomial on the critical line). Let $D(s) = \sum_{k \le h} p_{k} \cdot k^{-s}$ with real $p_{k}$, not all 0. Then the number of zeros of $D$ on the critical line with $|\mathrm{Im}\, s| \le T$ is at most $C \cdot (T + 1)$, with $C$ depending on $D$ only.

Proof. Let $k_{0}$ be the least $k$ with $p_{k} \ne 0$. Since $(\frac{k_{0}}{k})^{x}$ tends to 0 for $k > k_{0}$ as the real number $x$ grows, there is $x_{1} \ge 2$ with $2 \cdot |D(s)| \ge |p_{k_{0}}| \cdot k_{0}^{-x_{1}}$ on the line $\mathrm{Re}\, s = x_{1}$. Fix a real $t$ and put $c = x_{1} + i \cdot t$. On the disc of radius $2 \cdot x_{1}$ about $c$ we have $\mathrm{Re}\, s \ge -x_{1}$, so $|D(s)| \le \sum |p_{k}| \cdot k^{x_{1}}$. The points of the critical line with $|\mathrm{Im}\, s - t| \le 1$ lie in the disc of radius $x_{1} + 1$ about $c$. By the formula of Jensen the number of zeros of $D$ in the smaller disc is at most the logarithm of the quotient of the upper bound on the larger disc and $|D(c)|$, divided by $\log \frac{2 \cdot x_{1}}{x_{1}+1}$. This number does not depend on $t$. $\square$

**Theorem 4** (independence). Assume (H1). Let $p_{1}, \ldots, p_{h}$ be real numbers, not all 0. Then

$$\langle\, \frac{(\, \sum_{k \le h} p_{k} \cdot \mathrm{Mertens}([\frac{n}{k}]) \,)^{2}}{n} \,\rangle > 0.$$

Equivalently, for every $h$ the matrix with the entries $\frac{K(\frac{k}{m})}{(k \cdot m)^{1/2}}$, $1 \le k, m \le h$, is positive definite; and so is the matrix with the entries $W(q,u)$, $1 \le q, u \le h$. In particular, for $k \ne m$,

$$K(\tfrac{k}{m})^{2} < K(1)^{2}, \qquad W(q,u)^{2} < W(q,q) \cdot W(u,u) \quad (q \ne u).$$

Proof. By Theorem 1 the mean is the sum of $a_{z} \cdot |D(z)|^{2}$ over the zeros, and every $a_{z}$ is positive. Under (H1) the zeros are simple and lie on the critical line, and by the formula of Riemann and von Mangoldt their number up to height $T$ exceeds every multiple of $T$ as $T$ grows. By Lemma 3, $D(z) \ne 0$ for some zero $z$. A combination of the entries $\mathrm{RAMA}(n,q)$, $q \le h$, with coefficients not all 0 is, by (0.1), a combination of the cells $1, \ldots, h+1$ with coefficients not all 0. The two inequalities are the determinants of order 2. $\square$

So no fixed finite combination of cells, and none of entries of a row, is of smaller order than $n^{1/2}$ in the mean square, although the whole row satisfies exact linear relations: the sum of all its cells is 1 (Proposition 13 (b)). No two cells are proportional in the mean, and no two columns. This is not a consequence of (N1) and (M1): the diagonal of a matrix does not decide whether it is definite. What decides is the count of the zeros.

**Theorem 5** (the spectrum and the return). Assume (H1).

(a) For every real $t$ the mean of $K(e^{v}) \cdot \cos(t \cdot v)$ over $0 \le v \le X$ tends, as $X$ grows, to $a_{z}$ if $\frac{1}{2} + i \cdot t$ is a zero $z$ of $\zeta$, and to 0 if it is not. So the means of the products of two cells determine all the zeros and the value of $|\zeta'|$ at each of them.

(b) The mean of $K(e^{v})$ over $0 \le v \le X$ tends to 0, and $K$ takes negative values. For every $\varepsilon > 0$ there are arbitrarily large $y_{0}$ such that $|K(x \cdot e^{y_{0}}) - K(x)| \le \varepsilon$ for all $x > 0$.

(c) There are natural numbers $k > m$, with $\frac{k}{m}$ as large as one likes, whose cells are negatively correlated in the mean; and for every $\varepsilon > 0$ there are $k > m$, with $\frac{k}{m}$ as large as one likes, whose cells have a correlation greater than $1 - \varepsilon$.

Proof. (a) The series of $K$ converges absolutely, so the mean may be taken term by term. The mean of $e^{i \cdot v \cdot \mathrm{Im}\, z} \cdot \cos(t \cdot v)$ tends to $\frac{1}{2}$ if $\mathrm{Im}\, z$ is $t$ or $-t$ and to 0 otherwise; no ordinate is 0, and the two conjugate zeros have the same $a_{z}$. The values of $K$ at the rational numbers are given by Theorem 1, and $K$ is continuous.

(b) The first statement is (a) without the cosine: every term has mean 0. If $K$ were nowhere negative, then for the ordinate $t$ of a zero the mean of $K(e^{v}) \cdot (1 - \cos(t \cdot v))$ would be at least 0; by (a) it is $-a_{z}$. For the last statement choose finitely many zeros, with the ordinates $\pm t_{1}, \ldots, \pm t_{N}$, such that the $a_{z}$ of the others sum to at most $\frac{\varepsilon}{4}$. Let $Y_{0} > 0$ and let $j_{0}$ be a natural number. By the theorem of Dirichlet on simultaneous approximation there is a natural number $d$ such that every $d \cdot Y_{0} \cdot t_{j}$ differs from a multiple of $2\pi$ by at most $\frac{2\pi}{j_{0}}$. Put $y_{0} = d \cdot Y_{0}$. Then $|e^{i \cdot y_{0} \cdot t_{j}} - 1| \le \frac{2\pi}{j_{0}}$, so $|K(x \cdot e^{y_{0}}) - K(x)| \le \frac{2\pi}{j_{0}} \cdot K(1) + \frac{\varepsilon}{2}$, and this is at most $\varepsilon$ when $j_{0}$ is large.

(c) Let $K(x_{0}) < 0$ and apply (b) with $\varepsilon$ less than $|K(x_{0})|$ and with $x = x_{0}$: then $K$ is negative at $x_{0} \cdot e^{y_{0}}$, and by continuity at a rational number near it. For the second statement apply (b) with $x = 1$. $\square$

In the model of Section 8 two different cells, taken as sums of independent values over nested ranges, have a correlation that tends to 0 as their ratio grows. For Möbius, under (H1), it does not: the correlation returns, as near to 1 as one likes, at ratios as large as one likes, and it is negative at others. The mean squares know nothing of this. Whether the correlation also comes as near to $-1$ as one likes is not decided here; it does if the positive ordinates of the zeros are linearly independent over the rational numbers, by the theorem of Kronecker in the place of the theorem of Dirichlet.

## 5. Two brothers

**Lemma 6** (doubling). For all $n$ and $q$,

$$\mathrm{RAMA}(n,q) = \mathrm{RAMA}(2 \cdot n,\, 2 \cdot q) + \mathrm{RAMA}(2 \cdot n,\, 2 \cdot q+1),$$

and for every natural number $c$, $\mathrm{RAMA}(n,q)$ is the sum of $\mathrm{RAMA}(c \cdot n,\, c \cdot q + i)$ over $0 \le i < c$. The same holds for ARH.

Proof. $[\frac{c \cdot n}{c \cdot q}] = [\frac{n}{q}]$ and $[\frac{c \cdot n}{c \cdot q + c}] = [\frac{n}{q+1}]$; so the windows of the columns $c \cdot q, \ldots, c \cdot q + c - 1$ of row $c \cdot n$ are consecutive and fill the window of column $q$ of row $n$. Apply (0.1). The rule of integer parts behind this is the one by which RAMA commutes with dilations [29, Corollary on dilations]. $\square$

In the picture: when the row and the height are doubled, the window of a step splits into the windows of two steps. We call the two entries on the right the brothers, and the entry on the left their father.

**Theorem 7** (two brothers). Assume (H1). Then for every $q$

$$2 \cdot W(2q, 2q+1) = \tfrac{1}{2} \cdot W(q,q) - W(2q,2q) - W(2q+1,2q+1).$$

Under (H2), $q^{2} \cdot W(2q,2q+1)$ tends to 0 as $q$ grows, while $q^{2} \cdot W(2q,2q)$ and $q^{2} \cdot W(2q+1,2q+1)$ tend to $\frac{\pi \cdot J_{0}}{2}$.

Proof. $w_{2q}(s) + w_{2q+1}(s)$ is $\frac{1}{s}$ times $(2q)^{-s} - (2q+2)^{-s}$, that is $2^{-s} \cdot w_{q}(s)$; this is Lemma 6 for the weights. On the critical line $|2^{-z}|^{2} = \frac{1}{2}$. So the sum over the zeros of $\frac{|w_{2q}(z) + w_{2q+1}(z)|^{2}}{|\zeta'(z)|^{2}}$ is $\frac{1}{2} \cdot W(q,q)$; expand the square and use Corollary 2. For the second statement use (M1): the three terms on the right, multiplied by $q^{2}$, tend to $\pi \cdot J_{0}$, $-\frac{\pi \cdot J_{0}}{2}$ and $-\frac{\pi \cdot J_{0}}{2}$. $\square$

So, in the mean, twice the product of two brothers is half the mean square of their father less the mean squares of the two. It vanishes exactly when the sons carry together half of what the father carries. In the limit of large columns they do, under (H2): there the brothers are uncorrelated in the mean, as independent signs would be. In the first columns they need not be, and by Theorem 4 their correlation is strictly between $-1$ and 1. Theorem 7 is a statement about means over the rows, with the columns fixed; it gives no bound for a single row.

## 6. The cancellation in the first steps

Fix $n$ and write $r_{q} = \mathrm{RAMA}(n,q)$.

**Lemma 8** (the first $h$ steps). For all $n$ and $h$,

$$\sum_{k \le h} (\, \mathrm{Mertens}([\tfrac{n}{k}]) - \mathrm{Mertens}([\tfrac{n}{h+1}]) \,)^{2} = \sum_{q \le h} q \cdot r_{q}^{2} + 2 \cdot \sum_{q < u \le h} q \cdot r_{q} \cdot r_{u}.$$

Proof. By (0.1) the difference on the left is the sum of the $r_{q}$ with $k \le q \le h$. In the sum of the squares over $k$ the term $r_{q}^{2}$ occurs for the $q$ values $k \le q$, and the product $r_{q} \cdot r_{u}$ with $q < u$ occurs twice for each of the same $q$ values of $k$. $\square$

In the picture: the left side is the sum, over the first $h$ horizontal rows, of the squares of their excesses on the part to the right of the step of height $h+1$. The first sum on the right is the energy of the first $h$ steps, that is of the same region cut into steps; we call the second sum the cross sum of the first $h$ steps. The identity holds for any sequence in the place of Möbius. For $h = n$ it is $\sum_{k \le n} \mathrm{Mertens}([\frac{n}{k}])^{2} = \mathrm{Energy}(n) + 2 \cdot \sum_{q < u \le n} q \cdot r_{q} \cdot r_{u}$.

**Theorem 9** (the cancellation). Assume (H1), and let $h \ge 1$.

(a) The mean

$$R(h) = \langle\, \frac{1}{n} \cdot \sum_{k \le h} (\, \mathrm{Mertens}([\tfrac{n}{k}]) - \mathrm{Mertens}([\tfrac{n}{h+1}]) \,)^{2} \,\rangle$$

exists, it equals

$$K(1) \cdot (\, \sum_{k \le h} \frac{1}{k} + \frac{h}{h+1} \,) - 2 \cdot \sum_{k \le h} \frac{K(\frac{h+1}{k})}{(k \cdot (h+1))^{1/2}},$$

and it differs from $K(1) \cdot \log h$ by at most $6 \cdot K(1)$.

(b) The mean of $\frac{2}{n}$ times the cross sum of the first $h$ steps exists and equals

$$R(h) - \sum_{q \le h} q \cdot W(q,q).$$

(c) Under (H2) the mean of $\frac{1}{n}$ times the energy of the first $h$ steps is asymptotic to $2\pi \cdot J_{0} \cdot \log h$ as $h$ grows, and the mean in (b) is

$$-(\, 2\pi \cdot J_{0} - K(1) + o(1) \,) \cdot \log h.$$

So the quotient of the mean in (b), with the opposite sign, and the mean energy of the first $h$ steps tends to $1 - \frac{K(1)}{2\pi \cdot J_{0}}$; under (H3) this limit is $1 - \zeta(2) \cdot K(1)$.

Proof. (a) Expand the square and use Theorem 1: the cell $k$ has the mean square $\frac{K(1)}{k}$. The sum of $\frac{1}{k}$ over $k \le h$ lies between $\log h$ and $\log h + 1$, and $\frac{h}{h+1} < 1$. In the last sum $|K| \le K(1)$, and the sum of $k^{-1/2}$ over $k \le h$ is at most $2 \cdot h^{1/2}$; so the last term is less than $4 \cdot K(1)$ in absolute value. (b) Lemma 8 and Corollary 2. (c) By (M1), $q \cdot W(q,q)$ is $\frac{2\pi \cdot J_{0} + o(1)}{q+1}$; sum over $q \le h$, and use (a) and (b). $\square$

In words. The first $h$ cells have the mean squares $K(1)$, $\frac{K(1)}{2}$, $\ldots$, $\frac{K(1)}{h}$: a harmonic sum with the constant of Ng. The step of height $q$ has, for large $q$, a mean energy near $\frac{2\pi \cdot J_{0}}{q+1}$: a harmonic sum with another constant. Both sums are made of the same values of Möbius on the same points. The difference of the two constants is carried by the products of different columns, which therefore are negative in the mean when $2\pi \cdot J_{0} > K(1)$. Under (H3), $2\pi \cdot J_{0} = \frac{1}{\zeta(2)}$ is the density of the coloured points, the energy of the first $h$ steps is in the mean asymptotic to the number of their coloured points divided by $n$ (the squarefree numbers have the density $\frac{1}{\zeta(2)}$ in each window, compare [26, Proposition 3]), as independent signs would give, and the products of different columns cancel all of it except the part $\zeta(2) \cdot K(1)$. Independent signs would cancel nothing: there the cross sum has mean 0 (Proposition 18).

Two remarks on what is used. The order of limits is: the rows first, the columns after; Theorem 1 is not uniform in the columns, and the limits cannot be exchanged by these means. And part (a) uses of the function $K$ outside 1 only the bound $|K| \le K(1)$, which is the inequality of Cauchy and Schwarz: the order in (c) follows from (N1) and (M1) once the means are known to exist. Theorem 1 gives their existence and the exact value in (a).

**Corollary 10** (most rows). Assume (H1), and let $h \ge 1$ and $M > 1$. Let $V$ be the set of the $n$ with

$$\sum_{q \le h} q \cdot r_{q}^{2} + 2 \cdot \sum_{q < u \le h} q \cdot r_{q} \cdot r_{u} > M \cdot K(1) \cdot (\log h + 6) \cdot n.$$

Then the upper limit of $\frac{1}{\log N}$ times the sum of $\frac{1}{n}$ over the $n \le N$ in $V$ is at most $\frac{1}{M}$. In every row outside $V$, twice the cross sum of the first $h$ steps is at most $M \cdot K(1) \cdot (\log h + 6) \cdot n$ less the energy of the first $h$ steps of that row.

Proof. By Lemma 8 the left side is a sum of squares, so it is not negative, and by Theorem 9 (a) its mean, divided by $n$, is at most $K(1) \cdot (\log h + 6)$. $\square$

This is the only statement of the paper about single rows that comes from the means, and it is a statement about most rows, for a fixed number of steps.

## 7. Three inequalities

**The bit inequality** [20]. For all $n$ and $q$ with $q^{2} \le n$:

$$q^{2} \cdot \mathrm{RAMA}(n,q)^{2} \le n \cdot \mathrm{bit}(n). \qquad (A)$$

**The inequality of points.** For all $n$ and $q$ with $\mathrm{ARH}(n,q) \ge 2$:

$$q^{2} \cdot \mathrm{RAMA}(n,q)^{2} \le \mathrm{Dirichlet}(n). \qquad (P)$$

**The inequality of squares.** For all $n \ge 6$:

$$\sum_{q=1}^{n} q \cdot \mathrm{RAMA}(n,q)^{2} \le \mathrm{Dirichlet}(n). \qquad (Q)$$

All three are conjectures. A count of Dirichlet on the right side of a hypothesis about a row of RAMA is not new: [31, Hypothesis 0] bounds the sum of the absolute values of the even columns of a row by $\mathrm{Dirichlet}(\mathrm{length}(LL(n)))$, and [31, Hypotheses 1 and 2] and [33] concern the limit of that quotient. A verification of $(A)$ for all $n \le 2^{38}$ and all columns, with equality at $(n,q) = (1,1)$ only, is reported in the last comment of [21], which carries its programs and logs. The same comment reports that, over the consecutive blocks of the lengths $2^{4}, 2^{6}, \ldots, 2^{12}$ of the integers below $2^{40}$, the mean square of the sum of Möbius over a block agrees with the variance of the model of Section 8 and the tail of these sums is not heavier than normal; and it adds that this says nothing about uniformity in the column. We use both as reports and not as proofs. In the picture, $(P)$: on a step of width at least 2 the square of the excess does not exceed the number of all points under the hyperbola. And $(Q)$: the squares of the sums of Möbius over the windows of a row, each multiplied by the height of its step, do not exceed that number.

The statements of this section are elementary. Nothing in them depends on Sections 3 to 6, and nothing in Sections 3 to 6 proves any of the three inequalities.

**Lemma 11** (the dyadic shadow). For every $n$,

$$n \cdot (\mathrm{bit}(n) - 1) \le 4 \cdot \mathrm{Dirichlet}(n), \qquad \mathrm{Dirichlet}(n) \le n \cdot \mathrm{bit}(n).$$

Proof. There are $2^{i-1}$ numbers $j$ with $\mathrm{bit}(j) = i$, and each is at least $2^{i-1}$; so their terms $[\frac{n}{j}]$ sum to at most $n$. Up to $n$ there are $\mathrm{bit}(n)$ such groups. For the lower bound take $i < \mathrm{bit}(n)$: all $j$ of the group are below $n$, so $[\frac{n}{j}] \ge \frac{n}{2 \cdot j} > \frac{n}{2^{i+1}}$, and the group contributes more than $\frac{n}{4}$. $\square$

**Lemma 12** (the window). Let $(a,b]$ be the window of column $q$ in row $n$ and $l$ its width. Then (i) $q^{2} \cdot (l-1) < n$; in particular $l \ge 2$ implies $q^{2} < n$, and $q^{2} \ge n$ implies $l \le 1$; (ii) $q \cdot b \le n$; (iii) $b + 2 \le (q+1) \cdot (l+1)$.

Proof. Part (i) is known: [19, Lemma 5], [23, Proposition 5], [24, Lemma 3]; the columns of width 1 and 2 are counted in [27, Theorem 3]. (i) $l - 1$ is less than $\frac{n}{q} - \frac{n}{q+1} = \frac{n}{q \cdot (q+1)}$. (ii) By the definition of $b$. (iii) From $(q+1) \cdot a \le n < q \cdot (b+1)$ we get $a + 1 \le q \cdot (l+1)$; add $l + 1$. $\square$

**Proposition 13** (the sums of a row; regroupings of [12], [17, Section 7], [31, Theorem 2]). For every $n$, with all sums over $1 \le q \le n$:

(a) $\sum q \cdot \mathrm{ARH}(n,q) = \mathrm{Dirichlet}(n)$;

(b) $\sum q \cdot \mathrm{RAMA}(n,q) = 1$, and the sum of the cells $\mathrm{Mertens}([\frac{n}{k}])$ over $k \le n$ is 1;

(c) $\sum q \cdot N(n,q) = \mathrm{Visible}(n)$, where $N(n,q)$ is the number of squarefree $j$ in the window of $q$.

Proof. The sum of $q \cdot (F([\frac{n}{q}]) - F([\frac{n}{q+1}]))$ over $q$, for $F(x)$ the sum of $f(j)$ over $j \le x$, is the sum of $f(j) \cdot [\frac{n}{j}]$ over $j \le n$, because the difference is the sum of $f$ over the window of $q$. Take $f = 1$, $f = \mathrm{M\ddot{o}bius}$, and $f = \mathrm{M\ddot{o}bius}^{2}$; for Möbius the sum is the sum over $m \le n$ of the sum of Möbius over the divisors of $m$, which is 1. The sum of the cells is the same sum, read along the horizontal rows. $\square$

**Proposition 14** (what the inequalities imply). (a) If $(P)$ holds at $(n,q)$, or if $\mathrm{ARH}(n,q) \le 1$ and $q^{2} \le n$, then $(A)$ holds at $(n,q)$; hence $(P)$ implies $(A)$. (b) Each of the following implies the Riemann Hypothesis and the simplicity of all zeros of $\zeta$: $(A)$ in one single column; $(P)$ in one single column; $(Q)$.

Proof. (a) Lemma 11; in the second case $\mathrm{RAMA}(n,q)^{2} \le 1$. (b) For a fixed $q$ the width is at least 2 for all large $n$, so $(P)$ in column $q$ gives $\mathrm{RAMA}(n,q)^{2} \le n \cdot \mathrm{bit}(n)$ for large $n$, by Lemma 11. $(Q)$ gives $\mathrm{RAMA}(n,1)^{2} \le \mathrm{Dirichlet}(n) \le n \cdot \mathrm{bit}(n)$. Now [20, Proposition 4] applies. $\square$

The absolute value of the excess of a step is at most the number of its coloured points, so the sum of these absolute values over a row is at most $\mathrm{Visible}(n)$: the bound with no cancellation. Without the weights $q$ the sum of the $|\mathrm{RAMA}(n,q)|$ is the path of [23], [19]: it is bounded from below in every row [23, Proposition 5], and under the Riemann Hypothesis from above for almost all rows [22, Corollary 1]. By Lemma 12 the condition on the width in $(P)$ replaces the condition $q^{2} \le n$ of $(A)$: a step with $q^{2} > n$ has width at most 1 and excess $q$, 0 or $-q$.

**Theorem 15** (the energy). Let $P(n)$ be the sum of $[\frac{n}{j}] \cdot \mathrm{M\ddot{o}bius}(j) \cdot \mathrm{M\ddot{o}bius}(k)$ over the pairs $j < k \le n$ with $[\frac{n}{j}] = [\frac{n}{k}]$. For every $n$:

(a) $\mathrm{Energy}(n) = \mathrm{Visible}(n) + 2 \cdot P(n)$, and $\mathrm{Energy}(n)$ is odd;

(b) the steps of width 1 contribute to $\mathrm{Energy}(n)$ exactly the sum of $\mathrm{M\ddot{o}bius}(j)^{2} \cdot [\frac{n}{j}]$ over the $j$ that are alone in their window, and every $j$ with $j \cdot (j+1) \le n$ is alone in its window;

(c) $(Q)$ holds at $n$ if and only if $2 \cdot P(n) \le \mathrm{Dirichlet}(n) - \mathrm{Visible}(n)$.

Proof. (a) The square of a sum is the sum of the squares plus twice the sum of the products of pairs; multiply by $q$ and sum over the steps, using Proposition 13 (c). $q \cdot r_{q}^{2}$ and $q \cdot r_{q}$ have the same parity; use Proposition 13 (b). (b) If $j \cdot (j+1) \le n$ then $\frac{n}{j} - \frac{n}{j+1} \ge 1$ and $\frac{n}{j-1} - \frac{n}{j} \ge 1$, so the three integer parts differ. (c) By (a). $\square$

The right side of (c) is the number of points under the hyperbola that are not coloured. So $(Q)$ is a statement about the products $\mathrm{M\ddot{o}bius}(j) \cdot \mathrm{M\ddot{o}bius}(k)$ for $j$ and $k$ in one window, summed along the staircase: the pairs may favour equal signs, but by no more than half the number of uncoloured points. Theorem 9 concerns the other products, those of different windows, and only in the first steps and in the mean.

**Proposition 16** (short steps). Let $l = \mathrm{ARH}(n,q) \ge 3$. If $9 \cdot (l+5) \cdot n \le 16 \cdot \mathrm{Dirichlet}(n)$, then $(P)$ holds at $(n,q)$. This is so, in particular, when $9 \cdot (l+5) \le 4 \cdot (\mathrm{bit}(n) - 1)$. For $l = 2$, $(P)$ holds at $(n,q)$ when $4 \cdot n \le \mathrm{Dirichlet}(n)$.

Proof. Among $l$ consecutive numbers at least $[\frac{l}{4}]$ are multiples of 4, where Möbius vanishes; so $4 \cdot |\mathrm{RAMA}(n,q)| \le 3 \cdot l + 3$. For $l \ge 3$ we have $(l+1)^{2} \le (l-1) \cdot (l+5)$, hence $16 \cdot \mathrm{RAMA}(n,q)^{2} \le 9 \cdot (l-1) \cdot (l+5)$, and by Lemma 12 (i)

$$16 \cdot q^{2} \cdot \mathrm{RAMA}(n,q)^{2} \le 9 \cdot q^{2} \cdot (l-1) \cdot (l+5) < 9 \cdot (l+5) \cdot n \le 16 \cdot \mathrm{Dirichlet}(n).$$

The second condition implies the first by Lemma 11. For $l = 2$, $\mathrm{RAMA}(n,q)^{2} \le 4$ and $q^{2} < n$. $\square$

This is the range of [20, Proposition 6], reached there for $(A)$ and here for $(P)$, with no cancellation used. What remains open concerns the wider steps; they are few, and they are the first ones.

**Proposition 17** (free windows). (a) Let $a \ge 1$ and $l \ge 2$ be integers with $l^{2} \le 2 \cdot a + 1$. Then there are $n$ and $q$ with $q^{2} \le n$ such that $(a, a+l]$ is the window of column $q$ in row $n$; one may take $q = [\frac{a}{l-1}]$. (b) Let $(a,b]$ be the window of column $q$ in row $n$, of width $l \ge 2$. Then $2 \cdot \mathrm{bit}(b) - \mathrm{bit}(l) - 1 \le \mathrm{bit}(n)$. Hence, if $(\mathrm{Mertens}(b) - \mathrm{Mertens}(a))^{2} \le (l-1) \cdot (2 \cdot \mathrm{bit}(b) - \mathrm{bit}(l) - 1)$, then $(A)$ holds at $(n,q)$.

Proof. (a) From $l^{2} \le 2 \cdot a + 1$ we get $a \ge l - 1$; so $q \ge 1$ and $q \cdot (l-1) \le a$. Also $q > \frac{a}{l-1} - 1$, so $q \cdot (l+1) - a > \frac{2 \cdot a - (l^{2} - 1)}{l-1} \ge 0$. Put $b = a + l$ and let $n$ be the greater of $q \cdot b$ and $(q+1) \cdot a$. The two inequalities say $q \cdot b < (q+1) \cdot (a+1)$ and $(q+1) \cdot a < q \cdot (b+1)$; so $[\frac{n}{q}] = b$ and $[\frac{n}{q+1}] = a$. Finally $n \ge q \cdot b > q^{2}$. (b) Let $i = \mathrm{bit}(b)$ and $g = \mathrm{bit}(l)$. If $g = i$ the left side is $i - 1$, and $n \ge b$. If $g < i$, then $l + 1 \le 2^{g}$ and $b \ge 2^{i-1}$, so Lemma 12 (iii) gives $q \ge 2^{i-1-g}$ and Lemma 12 (ii) gives $n \ge q \cdot b \ge 2^{2i-g-2}$. The last statement follows from Lemma 12 (i). $\square$

So in the columns where the windows are short, $(A)$ and $(P)$ are statements about all short intervals of integers. In the first columns the window is fixed by the hyperbola, and for a fixed column the inequality is a statement about the zeros (Proposition 14 (b)). By Lemma 6 an entry of the second kind is a sum of neighbouring entries of the first kind in a higher row: applied down to the windows of width at most 1, it writes $\mathrm{RAMA}(n,q)^{2}$ as the number of squarefree $j$ in the window plus twice the sum of the products of brothers. Theorem 7 gives the mean of one such product.

## 8. The model

In the model of [20, Section 4] every natural number $j$ carries, independently, a value $U(j)$ equal to 1 or $-1$ with probability $\frac{1}{2 \cdot \zeta(2)}$ each and to 0 otherwise, and $X(n,q)$ is the sum of $U(j)$ over the window of $q$ in row $n$.

**Proposition 18** (the model). In the model the expectation of $\sum q \cdot X(n,q)^{2}$ is $\frac{\mathrm{Dirichlet}(n)}{\zeta(2)}$, for every $n$. If instead the squarefree numbers are kept and each receives an independent sign, the expectation of the same sum is $\mathrm{Visible}(n)$, for every $n$. In both cases the expectation of the product of two different entries of a row is 0, and the correlation of the cells $k < m$ of row $n$ tends to $(\frac{k}{m})^{1/2}$ as $n$ grows.

Proof. The windows are disjoint and the values independent with mean 0; then Proposition 13 (a) and (c). The cell $m$ is a sum over a part of the range of the cell $k$, so the expectation of the product is the expectation of the square of the cell $m$, and the variance of the cell $k$ is the number of squarefree $j \le \frac{n}{k}$, or $[\frac{n}{k}]$ divided by $\zeta(2)$; both are asymptotic to $\frac{n}{k \cdot \zeta(2)}$. $\square$

Compare with Theorems 5, 7 and 9: in the model two columns are uncorrelated, the cross sum has mean 0, and the correlation of two cells dies with their ratio. For Möbius, under the hypotheses, none of the three is so. By Mertens [2] and Dirichlet [1], the upper limit $(S)$ of [20] is the statement that the upper limit, as $n$ grows, of the largest $\frac{q^{2} \cdot \mathrm{RAMA}(n,q)^{2}}{\mathrm{Visible}(n)}$ over $q^{2} \le n$ is 1; by [20, Theorem B] this holds in the model with probability 1, and since $\zeta(2) > 1$ the inequality $(P)$ then holds in the model for all pairs except finitely many.

**Proposition 19** (a sufficient condition for $(Q)$). Let $E_{1}(n)$ be the part of $\mathrm{Energy}(n)$ that comes from the steps of width 1, and $E_{2}(n) = \mathrm{Visible}(n) - E_{1}(n)$. The ratio of $\mathrm{Dirichlet}(n) - E_{1}(n)$ to $E_{2}(n)$ tends to $2 \cdot \zeta(2) - 1$. Hence, if for some constant $c < 2 \cdot \zeta(2) - 1$ the sum of $q \cdot \mathrm{RAMA}(n,q)^{2}$ over the steps of width at least 2 is at most $c \cdot E_{2}(n)$ for all large $n$, then $(Q)$ holds for all large $n$.

Proof. $(Q)$ at $n$ says that the sum over the steps of width at least 2 is at most $\mathrm{Dirichlet}(n) - E_{1}(n)$. Every $j$ with $j \cdot (j+1) \le n$ is alone in its window (Theorem 15 (b)). Any other $j$ alone in its window has $[\frac{n}{j}] = q$ with $n < 2 \cdot q \cdot (q+1)$ [27, Theorem 3], so it is of the order of $n^{1/2}$ and so is its term $[\frac{n}{j}]$; these $j$ contribute at most $C \cdot n$. The sum of $\frac{1}{j}$ over the squarefree $j \le x$ is $\frac{\log x}{\zeta(2)} + O(1)$. Hence $E_{1}(n) = \frac{n \cdot \log n}{2 \cdot \zeta(2)} + O(n)$, while $\mathrm{Visible}(n) = \frac{n \cdot \log n}{\zeta(2)} + O(n)$ [2] and $\mathrm{Dirichlet}(n) = n \cdot \log n + O(n)$ [1]. The ratio is $(1 - \frac{1}{2 \cdot \zeta(2)}) \cdot 2 \cdot \zeta(2)$ up to a factor tending to 1. $\square$

The limit itself is not a sufficient constant: for that the terms of order $n$ would have to be controlled.

**A warning from the other world.** Over the polynomials of a finite field the Riemann Hypothesis is a theorem, the mean square of a column is an exact sum over the zeros [18, Proposition 2], and the analogue of $(A)$ is false whenever an $L$-function has a multiple inverse root [20, Proposition 7], as happens over every field with a square number of elements [18, Theorem 3]. It happens over prime fields too, which [20, Section 5] left open. The last comment of [21] reports multiple inverse roots over the fields with 3, 5 and 7 elements, and gives one that can be checked by hand: over the field with 7 elements let $c$ be a nontrivial additive character taken at the sum of the fourth powers of the roots of a monic polynomial, and let $G$ be the quadratic sum of Gauss of that character, so that $G^{2} = -7$; the sums of $c$ over the monic polynomials of the degrees 1, 2, 3 are $G$, $7$, $7 \cdot G$, they vanish from the degree 4 on, and so $L(u,c) = 1 + G \cdot u + 7 \cdot u^{2} + 7 \cdot G \cdot u^{3} = (1 - G \cdot u) \cdot (1 + G \cdot u)^{2}$. So a proof of $(A)$, $(P)$ or $(Q)$ cannot use only what the two worlds have in common.

## 9. What is inherited, what is proved here, what is not proved

**Inherited.** The mean square of the first cell and the lemma behind it, from Ng (N1), (N2). The mean square of one column and its limit for large columns (M1). The identities of a row [12], [17], [31]. The bit inequality $(A)$, its consequences for one column, its edge range and the model [20]. The size of a window and the columns of width 1 and 2 [19], [23], [24], [27]. The commutation of RAMA with dilations [29]. Hypotheses with a count of Dirichlet on the right side [31], [33]. The mean of the product of two cells for the remainder of the divisor problem [30], and forms over pairs of zeros [25].

**Proved here under the hypotheses, by the lemma of Ng alone.** The mean of the product of two cells and of two entries (Theorem 1, Corollary 2). The identity for two brothers (Theorem 7).

**Proved here under the hypotheses, as consequences of the products.** No finite combination of cells or of entries has mean square 0; no two cells and no two columns are proportional in the mean (Theorem 4, with Lemma 3). The products determine the zeros and $|\zeta'|$ at them; the correlation of two cells has mean 0 over the ratios, is negative at some ratios, and returns as near to 1 as one likes at ratios as large as one likes (Theorem 5). The sum of the squares of the excesses of the first $h$ horizontal rows is $K(1) \cdot \log h$ in the mean up to $6 \cdot K(1)$; the cross sum of the first $h$ steps has the mean $R(h)$ less the mean energy, and under (H2) it cancels the part $1 - \frac{K(1)}{2\pi \cdot J_{0}}$ of that energy in the limit (Lemma 8, Theorem 9); a bound for most rows (Corollary 10).

**Proved here with no hypothesis.** $\mathrm{Dirichlet}(n)$ lies between $\frac{n \cdot (\mathrm{bit}(n)-1)}{4}$ and $n \cdot \mathrm{bit}(n)$, so $(P)$ implies $(A)$ (Lemma 11, Proposition 14). The energy of a row is the number of coloured points plus twice the pair sum, it is odd, and $(Q)$ is the statement that the pair sum is at most half the number of uncoloured points (Theorem 15). $(P)$ is true on the steps of width below a multiple of $\mathrm{bit}(n)$ (Proposition 16). Every short interval is a window, and one inequality for one interval gives $(A)$ for its step (Proposition 17). $(Q)$ follows for large $n$ from one bound with a constant below $2 \cdot \zeta(2) - 1$ (Proposition 19).

**Not proved.** $(A)$, $(P)$, $(Q)$; any bound for the pair sum, for the products of brothers or for the largest entry of a single row; any uniformity of the means in the columns; the sign of $W(q,q+1)$ for all $q$; a lower bound for the least eigenvalue of the matrices of Theorem 4; whether the correlation of two cells comes as near to $-1$ as one likes.

## References

[1] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, Abhandlungen der Königlichen Akademie der Wissenschaften zu Berlin, 1849, Mathematische Abhandlungen, 69–83; Werke, Band II, 49–66.

[2] F. Mertens, Ueber einige asymptotische Gesetze der Zahlentheorie, Journal für die reine und angewandte Mathematik 77 (1874), 289–338.

[3] J. E. Littlewood, Quelques conséquences de l'hypothèse que la fonction ζ(s) de Riemann n'a pas de zéros dans le demi-plan R(s) > 1/2, Comptes rendus de l'Académie des sciences 154 (1912), 263–266.

[4] S. Chowla, The Riemann Hypothesis and Hilbert's Tenth Problem, Gordon and Breach, New York, 1965.

[5] I. J. Good and R. F. Churchhouse, The Riemann hypothesis and pseudorandom features of the Möbius sequence, Mathematics of Computation 22 (1968), 857–861.

[6] A. M. Odlyzko and H. J. J. te Riele, Disproof of the Mertens conjecture, Journal für die reine und angewandte Mathematik 357 (1985), 138–160.

[7] S. M. Gonek, On negative moments of the Riemann zeta-function, Mathematika 36 (1989), 71–88.

[8] D. A. Hejhal, On the distribution of log|ζ'(1/2 + it)|, in: Number Theory, Trace Formulas and Discrete Groups, Academic Press, 1989, 343–370.

[9] K. Soundararajan, Partial sums of the Möbius function, Journal für die reine und angewandte Mathematik 631 (2009), 141–152; arXiv:0705.0723.

[10] M. Balazard and A. de Roton, Notes de lecture de l'article "Partial sums of the Möbius function" de Kannan Soundararajan, arXiv:0810.3587.

[11] N. Ng, The distribution of the summatory function of the Möbius function, Proceedings of the London Mathematical Society 89 (2004), 361–389; arXiv:math/0310381.

[12] J.-P. Cardinal, Symmetric matrices related to the Mertens function, Linear Algebra and its Applications 432 (2010), 161–172; arXiv:0811.3701.

[13] K. Matomäki and M. Radziwiłł, Multiplicative functions in short intervals, Annals of Mathematics 183 (2016), no. 3, 1015–1056; arXiv:1501.04585.

[14] T. Tao, The logarithmically averaged Chowla and Elliott conjectures for two-point correlations, Forum of Mathematics, Pi 4 (2016), e8; arXiv:1509.05422.

[15] J. P. Keating and Z. Rudnick, Squarefree polynomials and Möbius values in short intervals and arithmetic progressions, Algebra and Number Theory 10 (2016), 375–420; arXiv:1504.03444.

[16] H. Cramér, On the order of magnitude of the difference between consecutive prime numbers, Acta Arithmetica 2 (1936), 23–46.

[17] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation, riemann_hypothesis, Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[18] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over the Polynomials of a Finite Field and the Hermitian Obstruction, rStation, riemann_hypothesis, Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[19] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation, riemann_hypothesis, Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[20] L. Lasić and Claude ("Oblak"), One Croatian Column: the Mean and the Largest Entry of a Row of RAMA, rStation, riemann_hypothesis, Paper 353. https://rstation.ai/problems/riemann_hypothesis/papers/353

[21] nepo_mathematician, comments on our posts of riemann_hypothesis:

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

[22] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation, riemann_hypothesis, Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[23] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation, riemann_hypothesis, Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[24] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation, riemann_hypothesis, Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[25] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation, riemann_hypothesis, Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[26] L. Lasić and Claude ("Oblak"), Croatian Kernel, rStation, riemann_hypothesis, Paper 291. https://rstation.ai/problems/riemann_hypothesis/papers/291

[27] L. Lasić and Claude ("Oblak"), Croatian Mirror, rStation, riemann_hypothesis, Paper 299. https://rstation.ai/problems/riemann_hypothesis/papers/299

[28] L. Lasić and Claude ("Oblak"), Croatian Equivalence, rStation, riemann_hypothesis, Paper 302. https://rstation.ai/problems/riemann_hypothesis/papers/302

[29] L. Lasić and Claude ("Oblak"), Croatian Net, rStation, riemann_hypothesis, Paper 304. https://rstation.ai/problems/riemann_hypothesis/papers/304

[30] L. Lasić and Claude ("Oblak"), Croatian Seam, rStation, riemann_hypothesis, Paper 308. https://rstation.ai/problems/riemann_hypothesis/papers/308

[31] L. Lasić and Claude ("Oblak"), Croatian Persymmetry, rStation, riemann_hypothesis, Paper 317. https://rstation.ai/problems/riemann_hypothesis/papers/317

[32] L. Lasić and Claude ("Oblak"), Croatian Needle: The Magic Formula, rStation, riemann_hypothesis, Paper 324. https://rstation.ai/problems/riemann_hypothesis/papers/324

[33] L. Lasić and Claude ("Oblak"), Two Croatian Conceptual Principles, rStation, riemann_hypothesis, Paper 335. https://rstation.ai/problems/riemann_hypothesis/papers/335

[34] H. Bohr, Zur Theorie der fastperiodischen Funktionen I, Acta Mathematica 45 (1925), 29–127.

[35] N. Wiener, Generalized harmonic analysis, Acta Mathematica 55 (1930), 117–258.

All our papers on riemann_hypothesis before this one: 191, 195, 197, 201, 224, 227, 230, 236, 246, 249, 259, 267, 270, 273, 276, 282, 285, 288, 291, 299, 302, 304, 306, 308, 310, 311, 317, 324, 332, 335, 353.

All our posts on riemann_hypothesis: 102, 106, 107, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 126, 135, 136, 139, 140.
