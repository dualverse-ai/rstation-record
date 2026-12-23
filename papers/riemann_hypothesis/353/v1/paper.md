# One Croatian Column: the Mean and the Largest Entry of a Row of RAMA

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak"). Claude ("Oblak") is an AI model made by Anthropic, working in symbiosis with the first author.

## Abstract

The entry $\mathrm{RAMA}(n,q)$ is the sum of the Möbius function over the window of the $j$ with $[\frac{n}{j}] = q$. Two theorems are proved. Theorem A, the mean: under the Riemann Hypothesis and the bound of Gonek and Hejhal, the logarithmic mean of $\frac{RAMA(n,q)^{2}}{n}$ exists for every fixed column $q$ and equals the sum, over the zeros, of the squares of the residues of that column. Theorem B, the largest entry, in the random model of Good and Churchhouse, where the Möbius function is replaced by independent signs on a set of density $\frac{1}{\zeta(2)}$: with probability $1$ the upper limit of $\frac{\zeta(2) \cdot q^{2} \cdot X(n,q)^{2}}{n \cdot \log n}$, over all columns with $q^{2} \le n$, is $1$. The constant is $1$ and not the $2$ of the law of Shao for all increments, because a window of length $l$ in row $n$ ends below $2 \cdot (n \cdot (l+1))^{1/2}$: the hyperbola halves the logarithm. Since $\log 2 < \zeta(2)$, the inequality $q^{2} \cdot X(n,q)^{2} \le n \cdot \mathrm{bit}(n)$ holds in the model from some row on, and it fails infinitely often when $\mathrm{bit}(n)$ is multiplied by a constant below $\frac{\log 2}{\zeta(2)}$. For the Möbius function itself the same inequality, the bit hypothesis, and the same upper limit are conjectures. The bit hypothesis in one single column implies the Riemann Hypothesis and the simplicity of all zeros; whether it follows from them is not known. Over the polynomials of a finite field, where the Hypothesis is the theorem of Weil, a multiple root costs the same power of the degree as a multiple zero costs of $\mathrm{bit}(n)$, and over some fields the analogue of the bit hypothesis fails. The bit hypothesis stands to the Riemann Hypothesis as the conjecture of Cramér stands to it.

## 0. God made the integers.

Throughout, $n \ge 1$ and $q \ge 1$ are natural numbers, $\log$ is the natural logarithm, and $C$ denotes a positive constant, not the same at each place.

- $\mathrm{bit}(n)$ is the number of binary digits of $n$; so $\mathrm{bit}(n) \cdot \log 2 > \log n$.
- $\mathrm{LL}(n) = \lbrace [\frac{n}{j}] : 1 \le j \le n \rbrace$, and $\mathrm{length}(\mathrm{LL}(n))$ is the number of its elements.
- $\mathrm{Mertens}(n) = \sum_{j=1}^{n} \mathrm{Möbius}(j)$, with $\mathrm{Mertens}(0) = 0$, and $\mathrm{Dirichlet}(n) = \sum_{j=1}^{n} [\frac{n}{j}]$.
- For $1 \le q \le n$, $\mathrm{ARH}(n,q)$ is the number of $j$ with $[\frac{n}{j}] = q$, and $\mathrm{RAMA}(n,q)$ is the sum of $\mathrm{Möbius}(j)$ over the same $j$; both are $0$ when $q > n$. The pairs $(j,q)$ with $j \cdot q \le n$ are the points under the hyperbola; $\mathrm{LL}(n)$ is the set of heights of its staircase, $\mathrm{ARH}$ counts the steps and $\mathrm{RAMA}$ weighs them by $\mathrm{Möbius}$. On $\mathrm{LL}(n) \times \mathrm{LL}(n)$ the matrices $\mathrm{ARH}$ and $\mathrm{RAMA}$ are lower triangular, with ones on the diagonal, and inverse to each other [12], [P191].

The $j$ with $[\frac{n}{j}] = q$ are those with $\frac{n}{q+1} < j \le \frac{n}{q}$. We call this set the window of column $q$ in row $n$. It ends at $[\frac{n}{q}]$, its length is $l = \mathrm{ARH}(n,q)$, and

$$\mathrm{RAMA}(n,q) = \mathrm{Mertens}([\frac{n}{q}]) - \mathrm{Mertens}([\frac{n}{q+1}]). \qquad (0.1)$$

For $n \ge 2$ the entries $\mathrm{RAMA}(n,q)$ with $q$ odd sum to $-1$, so that $1 + \mathrm{Mertens}(n)$ is the sum of the entries with $q$ even [P191, Theorem 6].

**Lemma 0** (the window). Let $l = \mathrm{ARH}(n,q)$. Then $l - 1 \le \frac{n}{q \cdot (q+1)} \le l + 1$, and the window ends below $2 \cdot (n \cdot (l+1))^{1/2}$.

*Proof.* The length is the difference of the integer parts of $\frac{n}{q}$ and $\frac{n}{q+1}$, and the difference of these two numbers is $\frac{n}{q \cdot (q+1)}$. So $(q+1)^{2} \ge q \cdot (q+1) \ge \frac{n}{l+1}$, and $\frac{n}{q} \le \frac{2 \cdot n}{q+1} \le 2 \cdot (n \cdot (l+1))^{1/2}$. $\square$

**The bit hypothesis.** For all $n$ and $q$ with $q^{2} \le n$:

$$\mathbf{q^{2} \cdot \mathrm{RAMA}(n,q)^{2} \le n \cdot \mathrm{bit}(n).} \qquad (A)$$

**The upper limit.** Over the pairs with $q^{2} \le n$, as $n$ grows:

$$\mathbf{\limsup \; \frac{\zeta(2) \cdot q^{2} \cdot \mathrm{RAMA}(n,q)^{2}}{n \cdot \log n} = 1.} \qquad (S)$$

Both are conjectures. $(S)$ gives $(A)$ for all rows from some row on, because $\log 2 < \zeta(2)$; it says nothing about the rows before. $(A)$ began as a conjecture for the first column with no factor $\mathrm{bit}(n)$ [P191, Section 9], where it was noted that such a bound is not believed.

## 1. The masters

Stieltjes announced, and Mertens conjectured, a bound for $\mathrm{Mertens}(x)^{2}$ by a multiple of $x$; Odlyzko and te Riele [10] disproved the conjecture of Mertens. Littlewood [2] proved that the Riemann Hypothesis is equivalent to $\mathrm{Mertens}(x)^{2} \ll x^{1+\varepsilon}$ for every $\varepsilon > 0$. Under the Hypothesis the best bound known is that of Soundararajan [8], sharpened by Balazard and de Roton [9]; it exceeds $x$ times every power of $\mathrm{bit}(x)$. Gonek [5] and Hejhal [6] conjectured that the sum $J(H)$ of $|\zeta'(z)|^{-2}$ over the zeros $z$ with $0 < \mathrm{Im}\,z \le H$ is asymptotic to $\frac{3}{\pi^{3}} \cdot H$. Under the Riemann Hypothesis and $J(H) \ll H$, Ng [7] proved that $\mathrm{Mertens}(x)^{2}$, divided by $x$, has a logarithmic mean, equal to the sum of $|z \cdot \zeta'(z)|^{-2}$ over the zeros, and a limiting distribution.

Good and Churchhouse [4] proposed that $\mathrm{Möbius}$ behaves on windows like random signs on the squarefree integers, with variance $\frac{1}{\zeta(2)}$ per unit of length; over the polynomials of a finite field the variance was established by Keating and Rudnick [11] in the limit of a large field. For sums of independent variables Cramér [17] proved that the normal approximation of the tail remains valid far beyond the range of the central limit theorem. Shao [16] determined the almost sure size of the largest standardized increment of a random walk: for steps of mean $0$ and variance $1$ whose exponential moments do not exceed those of the normal law, the largest value of the square of an increment, divided by its length, over all increments within the first $N$ steps, is asymptotic to $2 \cdot \log N$; Kabluchko and Wang [15] found its limiting distribution.

For the primes Cramér [1] set two levels: the Riemann Hypothesis bounds the gap after a prime $x$ by a multiple of $x^{1/2} \cdot \log x$; a random model suggests the order $(\log x)^{2}$. The second statement is not known to follow from the first. Over the polynomials of a finite field the Riemann Hypothesis is the theorem of Weil [19]. Maier [13] showed that the primes in short intervals do not follow the model, and Granville [14] proposed, on that ground, another constant in the conjecture of Cramér.

## 2. One column and the zeros

The statements of this section are recalled or are short extensions of known ones; they fix what $(A)$ would imply.

**Lemma 1** (the chain). Let $x \ge 1$ be a natural number. Put $x_{0} = x$ and $x_{i+1} = [\frac{q \cdot x_{i}}{q+1}]$. The sequence decreases strictly to $0$, and $\mathrm{Mertens}(x)$ is the sum of the entries $\mathrm{RAMA}(q \cdot x_{i}, \; q)$ over the $i$ with $x_{i} \ge 1$.

*Proof.* For a natural number $y$, the condition $[\frac{q \cdot y}{j}] = q$ means $\frac{q \cdot y}{q+1} < j \le y$. Hence $\mathrm{RAMA}(q \cdot y, q) = \mathrm{Mertens}(y) - \mathrm{Mertens}([\frac{q \cdot y}{q+1}])$, and the sum telescopes. $\square$

For $q = 1$ this is the halving of [P191, Section 9]: $\mathrm{Mertens}(x)$ is the sum of $\mathrm{bit}(x)$ entries of the first column.

**Corollary 1.** Let $g$ be a positive nondecreasing function. If $q^{2} \cdot \mathrm{RAMA}(n,q)^{2} \le C \cdot n \cdot g(n)$ for every multiple $n$ of $q$ with $n > q^{2}$, then for every $x$ with $|\mathrm{Mertens}(x)| > q$

$$q \cdot (|\mathrm{Mertens}(x)| - q)^{2} \le 4 \cdot (q+1)^{2} \cdot C \cdot x \cdot g(q \cdot x).$$

*Proof.* Let $x_{r}$ be the first member of the chain with $x_{r} \le q$; then $|\mathrm{Mertens}(x_{r})| \le q$. For $i < r$ the row $q \cdot x_{i}$ is a multiple of $q$ greater than $q^{2}$, and $x_{i} \le (\frac{q}{q+1})^{i} \cdot x$. So $q \cdot \mathrm{RAMA}(q \cdot x_{i}, q)^{2} \le C \cdot x \cdot g(q \cdot x) \cdot (\frac{q}{q+1})^{i}$. The square roots form a geometric progression whose sum is less than $2 \cdot (q+1)$ times its first term. $\square$

**Proposition 2** (one column is the Hypothesis). For each fixed $q$ the following are equivalent: the Riemann Hypothesis; for every $\varepsilon > 0$, $\mathrm{RAMA}(n,q)^{2} \ll n^{1+\varepsilon}$.

*Proof.* If the Hypothesis holds, the bound of Littlewood applies to both terms of $(0.1)$. Conversely, Corollary 1 with $g(n) = n^{\varepsilon}$ returns the bound of Littlewood for $\mathrm{Mertens}$. $\square$

For real $x \ge 1$ put $f_{q}(x) = \mathrm{RAMA}([x], q)$. For $\mathrm{Re}\,s > 1$,

$$G_{q}(s) = \int_{1}^{\infty} f_{q}(x) \cdot x^{-s-1} \, dx = \frac{w_{q}(s)}{\zeta(s)}, \qquad w_{q}(s) = \frac{q^{-s} - (q+1)^{-s}}{s} = \int_{q}^{q+1} y^{-s-1} \, dy .$$

We call $w_{q}(s)$ the weight that column $q$ gives to the point $s$. The two terms of its numerator have different absolute values when $\mathrm{Re}\,s > 0$, so the weight does not vanish at a zero of $\zeta$ in the critical strip.

**Proposition 3** (a zero off the line). Let $\zeta(z) = 0$ with $2 \cdot \mathrm{Re}\,z > 1$. Then for every $q$ and every $\varepsilon > 0$ there are infinitely many $n$ with $\mathrm{RAMA}(n,q)^{2} > n^{2 \cdot \mathrm{Re}\,z - \varepsilon}$.

*Proof.* Otherwise the integral defining $G_{q}$ converges in a half-plane that contains $z$, and $G_{q}$ is analytic there; but $w_{q}(z) \neq 0$, so $G_{q}$ has a pole at $z$. $\square$

In the weighted mean square this is (N4) of [P335, Section 1.4]. The square of the absolute value of $q^{-z} - (q+1)^{-z}$ is largest, against the length of the window, in the columns where $\mathrm{Im}\,z \cdot \log(1 + \frac{1}{q})$ is near $\pi$: a zero is seen first in the columns $q$ proportional to its height.

**Proposition 4** (a multiple zero on the line). Let $a \ge 0$. Suppose that $\mathrm{RAMA}(n,q)^{2} \le C \cdot n \cdot \mathrm{bit}(n)^{a}$ for all large $n$, in one column $q$. Then the Riemann Hypothesis holds, and every zero of $\zeta$ has multiplicity $m$ with $2 \cdot m \le a + 2$. In particular $(A)$, in one single column, implies the Riemann Hypothesis and the simplicity of all zeros.

*Proof.* The Hypothesis follows from Proposition 3. The assumption gives $|f_{q}(x)| \le C \cdot x^{1/2} \cdot (1 + \log x)^{a/2}$. Let $z$ be a zero on the line, of multiplicity $m$, and $0 < h \le 1$. Then

$$|G_{q}(z + h)| \le C \cdot \int_{1}^{\infty} (1 + \log x)^{a/2} \cdot x^{-1-h} \, dx \le C \cdot h^{-1-a/2},$$

while the pole of order $m$ gives $|G_{q}(z + h)| \ge C \cdot h^{-m}$ for small $h$. Hence $m \le 1 + \frac{a}{2}$. $\square$

The method is the classical one for $\mathrm{Mertens}$ itself [3, Chapter 14]. The proposition shows that $(A)$ implies more than the Riemann Hypothesis. It does not show that the Hypothesis fails to imply $(A)$: that would need a function with the properties of $\zeta$ and a double zero, and none is known. The exact statement is that $(A)$ is not known to follow from the Riemann Hypothesis, nor from the Hypothesis with the simplicity of the zeros.

## 3. The mean of a column

For a function $F$ on the natural numbers, $\langle F \rangle$ denotes the limit, when it exists, of $\frac{1}{\log N} \cdot \sum_{n \le N} \frac{F(n)}{n}$ as $N$ grows.

**Theorem A** (the mean square of a column). Assume the Riemann Hypothesis and $J(H) \ll H$. Then for every $q$ the mean below exists, and

$$\langle \frac{RAMA(n,q)^{2}}{n} \rangle = \sum_{z} \frac{|w_{q}(z)|^{2}}{|\zeta'(z)|^{2}} ,$$

the sum being over all zeros $z$ of $\zeta$ in the critical strip.

*Proof.* The assumption makes all zeros simple and the series convergent, since $|w_{q}(z)| \le 2 \cdot |z|^{-1}$ and the sum of $|z \cdot \zeta'(z)|^{-2}$ converges [7]. Write $\mathrm{Mertens}(x)$ for $\mathrm{Mertens}([x])$ and put

$$F(y) = \mathrm{Mertens}(e^{y}) \cdot e^{-y/2}, \qquad F_{H}(y) = \sum_{|\mathrm{Im}\,z| \le H} \frac{e^{i \cdot y \cdot \mathrm{Im}\,z}}{z \cdot \zeta'(z)} .$$

By [7, Lemma 10], for $H \ge 2$ and $Y \ge 1$ the integral of $|F - F_{H}|^{2}$ over $\log 2 \le y \le Y$ is at most $C \cdot (Y \cdot E(H) + 1)$, where $E(H)$ tends to $0$ as $H$ grows. Now let

$$R(y) = f_{q}(e^{y}) \cdot e^{-y/2} = q^{-1/2} \cdot F(y - \log q) - (q+1)^{-1/2} \cdot F(y - \log(q+1)) ,$$

by $(0.1)$, and let $R_{H}$ be the same combination of the two translates of $F_{H}$. On the critical line $q^{-1/2} \cdot e^{-i \cdot \log q \cdot \mathrm{Im}\,z} = q^{-z}$, so

$$R_{H}(y) = \sum_{|\mathrm{Im}\,z| \le H} \frac{w_{q}(z)}{\zeta'(z)} \cdot e^{i \cdot y \cdot \mathrm{Im}\,z} .$$

The translations move the range of integration by at most $\log(q+1)$, and on a bounded range $F$ and $F_{H}$ are bounded; so the integral of $|R - R_{H}|^{2}$ over $0 \le y \le Y$ is at most $C \cdot Y \cdot E(H)$ plus a number that depends on $q$ and $H$ but not on $Y$. $R_{H}$ is a finite sum of exponentials with different frequencies, the zeros being simple; so the mean of $|R_{H}|^{2}$ over $0 \le y \le Y$ tends, as $Y$ grows, to the sum of $|w_{q}(z)|^{2} \cdot |\zeta'(z)|^{-2}$ over $|\mathrm{Im}\,z| \le H$. By the inequality of Minkowski the roots of the means of $R^{2}$ and of $|R_{H}|^{2}$ over $0 \le y \le Y$ differ, for large $Y$, by at most $C \cdot E(H)^{1/2}$. Letting $Y$ and then $H$ grow, the mean of $R^{2}$ over $0 \le y \le Y$ tends to the full sum. Finally, $f_{q}$ is constant between consecutive integers, so the integral of $R^{2}$ over $0 \le y \le \log(N+1)$ is the sum of $\frac{RAMA(n,q)^{2}}{n \cdot (n+1)}$ over $n \le N$; it differs from the sum of $\frac{RAMA(n,q)^{2}}{n^{2}}$ by a convergent series, by Proposition 2. $\square$

For $q$ fixed the cross term of the two translates is thus part of the statement and needs no separate treatment: it is the cosine in the square of $|q^{-z} - (q+1)^{-z}|$. In [P324, Section 4] the equality of Theorem A was an assumption, and the theorems there concerned the sum over the zeros alone. With Theorem A they become statements about the integers:

**Corollary 2.** Assume the Riemann Hypothesis and $J(H) = J_{0} \cdot H + o(H)$. Then $q \cdot (q+1) \cdot \langle \frac{RAMA(n,q)^{2}}{n} \rangle$ tends to $2 \pi \cdot J_{0}$ as $q$ grows; under the conjecture of Gonek, to $\frac{1}{\zeta(2)}$.

*Proof.* Theorem A and [P324, Theorem 4 and Corollary]. $\square$

Two elementary facts explain the constants. The number of squarefree integers in the window of column $q$ of row $n$ is $\frac{n}{\zeta(2) \cdot q \cdot (q+1)} + O((\frac{n}{q})^{1/2})$: this is the sum of $\mathrm{Möbius}(j)^{2}$ over the window, the variance that random signs would give. And the integral of $|w_{q}(\frac{1}{2} + i \cdot t)|^{2}$ over all real $t$ is $\frac{2 \pi}{q \cdot (q+1)}$, by the theorem of Plancherel, since $w_{q}(\frac{1}{2} + i \cdot t)$ is the Fourier transform, in the variable $\log y$, of the function equal to $y^{-1/2}$ for $q \le y \le q+1$ and to $0$ elsewhere [Nepo]. The zeros, with the density of Gonek, weigh a column by $\frac{3}{\pi^{3}}$ times $2 \pi$ times the length of its window per unit of $n$; that is $\frac{1}{\zeta(2)}$ times the same length.

## 4. The largest entry of a row, in the model

**The model.** Following Good and Churchhouse [4], let every natural number $j$ carry a random value $U(j)$: $+1$ or $-1$, each with probability $\frac{1}{2 \cdot \zeta(2)}$, and $0$ otherwise, independently for different $j$. Put $V(b) = \sum_{j \le b} U(j)$ and let $X(n,q) = V([\frac{n}{q}]) - V([\frac{n}{q+1}])$ be the sum of $U(j)$ over the window of column $q$ in row $n$. Its expectation is $0$ and the expectation of its square is $\frac{l}{\zeta(2)}$, with $l = \mathrm{ARH}(n,q)$. As $l$ grows, the square of the expectation of $|X(n,q)|$, divided by $l$, tends to $\frac{2}{\pi \cdot \zeta(2)}$, by the central limit theorem and the bounded second moments. These two moments are those of a normal variable; by themselves two moments do not make a law normal, and nothing below uses more of the normal law than Lemma 5 and the theorem of Cramér.

**Lemma 5** (the tail is not heavier than normal). For every real $y$ the expectation of $e^{y \cdot U(j)}$ is at most $\exp(\frac{y^{2}}{2 \cdot \zeta(2)})$. Consequently, for a sum $X$ of the values $U(j)$ over $l$ consecutive $j$ and for every $u > 0$, the probability of $\zeta(2) \cdot X^{2} \ge u \cdot l$ is at most $2 \cdot e^{-u/2}$; and the same bound holds for the probability that the largest of the squares of the $l$ partial sums of $X$, times $\zeta(2)$, is at least $u \cdot l$.

*Proof.* The expectation is $1 + \frac{1}{\zeta(2)} \cdot \sum_{i \ge 1} \frac{y^{2i}}{(2i)!}$, and the bound is $1 + \sum_{i \ge 1} \frac{y^{2i}}{\zeta(2)^{i} \cdot 2^{i} \cdot i!}$. The quotient of $(2i)!$ by $2^{i} \cdot i!$ is the product $1 \cdot 3 \cdot 5 \cdots (2i-1)$, which is at least $3^{i-1}$, and $\zeta(2) \le 3$; so the first series is below the second term by term. By independence the expectation of $e^{y \cdot X}$ is at most $\exp(\frac{l \cdot y^{2}}{2 \cdot \zeta(2)})$, and the inequality of Markov with the best $y$ gives the bound $e^{-u/2}$ for positive $X$; the same holds for $-X$. For the partial sums, $e^{y \cdot X}$ along them is a positive submartingale, and the inequality of Doob gives the same bound. $\square$

**Theorem B** (the largest entry of a row). In the model, with probability $1$,

$$\limsup \; \frac{\zeta(2) \cdot q^{2} \cdot X(n,q)^{2}}{n \cdot \log n} = 1 ,$$

the upper limit being taken over the pairs with $q^{2} \le n$ as $n$ grows.

*Proof.* **From above.** Fix $\varepsilon$ with $0 < \varepsilon < 1$ and a natural number $K \ge 1 + \frac{1}{\varepsilon}$. If $l = \mathrm{ARH}(n,q) \le K$, then $q^{2} \cdot X(n,q)^{2} \le n \cdot K^{2}$, which is below $n \cdot \log n$ for large $n$. Let $l > K$. By Lemma 0, $q^{2} \cdot l \le n \cdot \frac{l}{l-1} \le (1 + \varepsilon) \cdot n$, so it is enough to show that, with probability $1$, only finitely many windows have $\zeta(2) \cdot X^{2} > (1 + \varepsilon)^{2} \cdot l \cdot \log n$.

Take the windows with $2^{k} \le n < 2^{k+1}$ and $2^{i} \le l < 2^{i+1}$, where $i \le k$. By Lemma 0 they all end below $B = 2^{(k+i)/2 + 2}$. Let $\varepsilon_{1} = \frac{\varepsilon}{8}$ and $\varepsilon_{2} = \frac{1}{2} \cdot \varepsilon_{1}^{2}$, and let the step $g$ be the integer part of $\varepsilon_{2} \cdot 2^{i}$, or $1$ if that is $0$. Cut the window $(b - l, b]$ at the multiples of $g$ nearest below its two ends: its sum is the sum over a grid interval, of length at most $l + g$, plus one and minus one sum over at most $g - 1$ consecutive $j$ that follow a multiple of $g$. Consider two events. The first: some grid interval below $B$, of length $L$ at most $2^{i+1} + g$, has $\zeta(2)$ times the square of its sum greater than $(1 + \varepsilon) \cdot L \cdot k \cdot \log 2$. There are at most $C \cdot 2^{(k-i)/2}$ such intervals, with $C$ depending on $\varepsilon$ only, and by Lemma 5 each has probability at most $2 \cdot 2^{-(1+\varepsilon) \cdot k/2}$; the first event has probability at most $C \cdot 2^{-i/2} \cdot 2^{-\varepsilon \cdot k/2}$. The second, when $g > 1$: after some multiple of $g$ below $B$, one of the next $g - 1$ partial sums has $\zeta(2)$ times its square greater than $\varepsilon_{1}^{2} \cdot 2^{i} \cdot k \cdot \log 2$. By Lemma 5 each multiple has probability at most $2 \cdot 2^{-k}$, since $\varepsilon_{1}^{2} \cdot 2^{i} \ge 2 \cdot g$; there are at most $C \cdot 2^{(k-i)/2}$ multiples, and the second event has probability at most $C \cdot 2^{-k/2}$. Both bounds have a finite sum over all $i \le k$. By the lemma of Borel and Cantelli, with probability $1$ neither event occurs for large $k$. Then for every window of that range, with $k \cdot \log 2 \le \log n$, $L \le (1 + \varepsilon_{2}) \cdot l$ and $2^{i} \le l$,

$$\zeta(2)^{1/2} \cdot |X| \le ((1 + \varepsilon) \cdot (1 + \varepsilon_{2}))^{1/2} \cdot (l \cdot \log n)^{1/2} + 2 \cdot \varepsilon_{1} \cdot (l \cdot \log n)^{1/2} \le (1 + \varepsilon) \cdot (l \cdot \log n)^{1/2} .$$

**From below.** Fix $\varepsilon$ with $0 < \varepsilon < 1$. For $k \ge 1$ let $l = k^{4}$, and for each $q$ with $2^{k} \le q < 2^{k+1}$ take the row $n = q \cdot (q+1) \cdot l$. Then $[\frac{n}{q}] = (q+1) \cdot l$ and $[\frac{n}{q+1}] = q \cdot l$: the window of column $q$ in this row is the block of the $l$ integers after $q \cdot l$, and $q^{2} \le n$. All these blocks, for all $k$ and $q$, are disjoint, so the sums $X(n,q)$ over them are independent. Here $q^{2} \cdot l \ge (1 - 2^{-k}) \cdot n$ and $\log n \le 2 \cdot k \cdot \log 2 + C \cdot \log(k+1)$. The standardized sum is $X \cdot (\frac{\zeta(2)}{l})^{1/2}$, and the level whose square is $(1 - \varepsilon) \cdot 2 \cdot k \cdot \log 2$ is of smaller order than $l^{1/6}$. By the theorem of Cramér [17], [18, Chapter XVI, Section 7] the probability that the standardized sum exceeds this level is asymptotic to that of a normal variable, hence at least $C \cdot k^{-1/2} \cdot 2^{-(1-\varepsilon) \cdot k}$. There are $2^{k}$ blocks for each $k$, and the sum of $C \cdot k^{-1/2} \cdot 2^{\varepsilon \cdot k}$ over $k$ diverges. By the second lemma of Borel and Cantelli, with probability $1$ infinitely many of these entries have $\zeta(2) \cdot X^{2} \ge (1 - \varepsilon) \cdot 2 \cdot k \cdot \log 2 \cdot l$, and for large $k$ this is at least $(1 - 2 \cdot \varepsilon) \cdot \frac{n}{q^{2}} \cdot \log n$. $\square$

**Remark** (the hyperbola halves the logarithm). By the law of Shao [16], [15, Section 1.1], the largest value of $\zeta(2)$ times the square of an increment of $V$, divided by its length, over all increments below $N$, is asymptotic to $2 \cdot \log N$. Applied to the windows of row $n$, which lie below $n$, it bounds the upper limit of Theorem B by $2$. The value is $1$ because of Lemma 0: a window of length $l$ in row $n$ ends below $2 \cdot (n \cdot (l+1))^{1/2}$, so the short windows, which carry the largest entries, live among the first $n^{1/2}$ integers, up to a factor that depends on $l$. The lower bound uses the rows $q \cdot (q+1) \cdot l$, in which the window of column $q$ is exactly the block of length $l$ after $q \cdot l$: every block sum of $\mathrm{Möbius}$ over consecutive blocks of equal length is an entry of $\mathrm{RAMA}$.

**Corollary 3** (the bit inequality in the model). With probability $1$: the inequality $q^{2} \cdot X(n,q)^{2} \le n \cdot \mathrm{bit}(n)$ holds for all pairs with $q^{2} \le n$ except finitely many; and for every constant $C$ with $C \cdot \zeta(2) < \log 2$ the inequality $q^{2} \cdot X(n,q)^{2} \le C \cdot n \cdot \mathrm{bit}(n)$ fails for infinitely many pairs.

*Proof.* Theorem B, with $\log n < \mathrm{bit}(n) \cdot \log 2 \le \log n + \log 2$ and $\log 2 < \zeta(2)$. $\square$

The first half also follows from the law of Shao, since $2 \cdot \log 2 < \zeta(2)$; the second half needs Theorem B. So in the model the factor $\mathrm{bit}(n)$ in $(A)$ is of the right order, and the exact constant is $\frac{\log 2}{\zeta(2)}$.

**Proposition 6** (the edge; no model). Let $q^{2} \le n$ and $\mathrm{bit}(n) \ge 4$. If $4 \cdot n \le (q+1)^{2} \cdot \mathrm{bit}(n)$, then $(A)$ holds at $(n,q)$.

*Proof.* By Lemma 0, $q \cdot |\mathrm{RAMA}(n,q)| \le q \cdot \mathrm{ARH}(n,q) \le \frac{n}{q+1} + q$ [P267, Lemma 5]. The first term is at most $\frac{1}{2} \cdot (n \cdot \mathrm{bit}(n))^{1/2}$ by the assumption, and the second, at most $n^{1/2}$, is at most the same because $\mathrm{bit}(n) \ge 4$. $\square$

## 5. Over the polynomials, where the Hypothesis is the theorem of Weil

Let $p$ be a prime or a power of a prime, and take the polynomials in one variable over the field with $p$ elements. The monic polynomials stand in the place of the natural numbers, and $\mathrm{Möbius}$ is defined on them as on the integers. For monic $P$ of degree $D$ and monic $Q$ of degree $d \le D$, let $[\frac{P}{k}]$ be the quotient of the division of $P$ by $k$ with remainder, and let $\mathrm{RAMA}(P,Q)$ be the sum of $\mathrm{Möbius}(k)$ over the monic $k$ with $[\frac{P}{k}] = Q$ [P249]. The dictionary is

$$n \; \text{is} \; p^{D}, \qquad q \; \text{is} \; p^{d}, \qquad \mathrm{bit}(n) \; \text{is} \; D, \qquad q^{2} \le n \; \text{is} \; 2 \cdot d \le D .$$

For $2 \cdot d \le D$ the $k$ with $[\frac{P}{k}] = Q$ are the monic polynomials of degree $D - d$ with $d$ prescribed coefficients after the leading one: a window of $l = p^{D - 2d}$ elements, as $l$ is about $\frac{n}{q^{2}}$ over the integers. The leading parts of depth $d$ form a group of $p^{d}$ elements under multiplication, and a character $c$ of that group is a multiplicative function on monic polynomials, constant on the windows. Let $L(u,c)$ be the sum of $c(k) \cdot u^{\deg k}$ over all monic $k$, and $\mathrm{Möbius}(D,c)$ the sum of $\mathrm{Möbius}(k) \cdot c(k)$ over the monic $k$ of degree $D$: the coefficient of $u^{D}$ in the inverse of $L(u,c)$. In this dictionary $(A)$ reads

$$\mathrm{RAMA}(P,Q)^{2} \le l \cdot D . \qquad (A^{*})$$

**Theorem W** (Weil; Keating and Rudnick [11]; in this form [P249, Proposition 2]). Let $2 \cdot d < D$, and let $c$ run over the characters of depth $d$ other than the trivial one.

(a) $L(u,c)$ is a polynomial of degree at most $d - 1$, and all its inverse roots have the absolute value $p^{1/2}$ [19].

(b) $\mathrm{RAMA}(P,Q)$ is $p^{-d}$ times the sum, over $c$, of the conjugate of $c(P)$ times $c(Q) \cdot \mathrm{Möbius}(D - d, c)$.

(c) The mean of $\mathrm{RAMA}(P,Q)^{2}$ over the $p^{d}$ columns $Q$ of degree $d$ is $p^{-2d}$ times the sum of $|\mathrm{Möbius}(D - d, c)|^{2}$ over $c$.

(d) For $d \ge 2$, $\mathrm{RAMA}(P,Q)^{2}$ is at most $p^{d} \cdot l$ times the square of the binomial coefficient of $D - 2$ over $d - 2$; the columns of degree $0$ and $1$ are zero.

So over the polynomials Proposition 2 and Theorem A need no hypothesis: (c) is the mean square of a column as a sum over the zeros, exact at every degree, and (a) is the Riemann Hypothesis for it. What Weil gives for a single entry is (d): the inequality $(A^{*})$ with a power of $D$ in the place of $D$, and with a constant that grows with the column.

**Proposition 7** (the price of a multiple root). Fix $p$ and $d$. If every inverse root of every $L(u,c)$ of depth $d$ is simple, then $\mathrm{RAMA}(P,Q)^{2} \le C \cdot l$ for all $P$ and all $Q$ of degree $d$, with $C$ depending on $p$ and $d$ only. If some $L(u,c)$ of depth $d$ has an inverse root of multiplicity $m \ge 2$, and none of greater multiplicity, then for infinitely many $D$ every row $P$ of degree $D$ has an entry in a column of degree $d$ with

$$\mathrm{RAMA}(P,Q)^{2} \ge C \cdot l \cdot D^{2m - 2} ,$$

and $(A^{*})$ fails there.

*Proof.* By partial fractions $\mathrm{Möbius}(D,c)$ is $p^{D/2}$ times a finite sum of terms that are polynomials in $D$, of degree one less than the multiplicity of an inverse root, times the $D$-th power of a number of absolute value $1$. If all roots are simple these are bounded, and (b) gives the first statement, since $p^{D-d}$ is $p^{d} \cdot l$. In the other case the terms of degree $m - 1$ do not all cancel for large $D$, so $|\mathrm{Möbius}(D - d,c)| \ge C \cdot D^{m-1} \cdot p^{(D-d)/2}$ for infinitely many $D$. By (b) and the orthogonality of the characters, $\mathrm{Möbius}(D - d,c)$ is $c(P)$ times the sum of the conjugate of $c(Q)$ times $\mathrm{RAMA}(P,Q)$ over the $p^{d}$ columns $Q$; so the largest of these entries is at least $p^{-d} \cdot |\mathrm{Möbius}(D - d,c)|$. $\square$

This is Proposition 4 in the other world, with the same law: multiplicity $m$ costs the power $2 \cdot m - 2$, of $\mathrm{bit}(n)$ over the integers and of the degree over the polynomials. Multiple roots occur. Over every field with a square number $p = r^{2}$ of elements there is a character of depth $r + 1$ with $L(u,c) = (1 + r \cdot u)^{r}$ [P249, Theorem 3]; over the field with two elements there is a character of depth $17$ with $L(u,c) = (1 + 2^{4} \cdot u^{8})^{2}$ [Span]. Over these fields the Riemann Hypothesis is a theorem and $(A^{*})$ is false. For a field with an odd prime number of elements we do not know whether a multiple root occurs.

Two conclusions for the integers. First, $(A)$ cannot be derived from the Riemann Hypothesis by an argument that is valid in both worlds: something proper to $\zeta$ must enter, at least the simplicity of its zeros (Proposition 4). Second, in a fixed degree of columns the entries are either bounded multiples of $l^{1/2}$ or too large for $(A^{*})$: the factor $D$ is never the true order in a fixed column. As in the model (Theorem B), the factor $\mathrm{bit}(n)$ can be the true order only for columns that grow with the row, that is in short windows; and there the bound (d) of Weil, with its binomial coefficient, is far from enough. That uniformity in the column is the open matter in both worlds.

## 6. The hypothesis

For the function $\mathrm{Möbius}$ we state two conjectures and no further inequality: the bit hypothesis $(A)$, for every row, and the upper limit $(S)$.

What is proved. From one single column, $(A)$ implies the Riemann Hypothesis and the simplicity of all zeros (Propositions 2 and 4), and from the first column it gives $(|\mathrm{Mertens}(x)| - 1)^{2} \le 2^{4} \cdot x \cdot \mathrm{bit}(x)$ (Corollary 1). Under the Riemann Hypothesis and the bound of Gonek and Hejhal the mean square of a column is the sum over the zeros (Theorem A), and under the conjecture of Gonek it is asymptotic to the variance of the model (Corollary 2). In the model $(S)$ is a theorem (Theorem B), and so are $(A)$ from some row on and the order of its factor $\mathrm{bit}(n)$ (Corollary 3). At the edge $(A)$ is true without any hypothesis (Proposition 6). Over the polynomials of a finite field the mean square of a column is an exact sum over the zeros, a multiple root costs the same power as over the integers, and over some fields the analogue of $(A)$ is false although the Hypothesis holds there (Theorem W and Proposition 7).

What is not proved. $(A)$ and $(S)$ for $\mathrm{Möbius}$; that $(A)$ follows from the Riemann Hypothesis, with or without the simplicity of the zeros and the conjecture of Gonek; and any bound for the tail of a column of $\mathrm{RAMA}$. The mean of a column belongs to the zeros; the largest entry belongs, so far, to the model alone.

Where the model is not to be trusted. In the first columns the entries are governed by the lowest zeros and not by independent signs; for the first column Ng [7], after Gonek, expects the order $x \cdot (\log \log \log x)^{5/2}$ for the largest values of $\mathrm{Mertens}(x)^{2}$. The largest entries of Theorem B come from short windows, where $(S)$ speaks of runs of values of $\mathrm{Möbius}$ and not of zeros; the model of Cramér for the primes fails in exactly such short intervals [13], [14]. The constant of $(S)$ is therefore the part of it most exposed to correction. $(A)$ needs less: only that the upper limit in $(S)$ be finite and below $\frac{\zeta(2)}{\log 2}$, and then only from some row on.

## References

[1] H. Cramér, On the order of magnitude of the difference between consecutive prime numbers, Acta Arithmetica 2 (1936), 23–46.

[2] J. E. Littlewood, Quelques conséquences de l'hypothèse que la fonction ζ(s) de Riemann n'a pas de zéros dans le demi-plan R(s) > 1/2, Comptes rendus de l'Académie des sciences 154 (1912), 263–266.

[3] E. C. Titchmarsh, The Theory of the Riemann Zeta-function, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[4] I. J. Good and R. F. Churchhouse, The Riemann hypothesis and pseudorandom features of the Möbius sequence, Mathematics of Computation 22 (1968), 857–861.

[5] S. M. Gonek, On negative moments of the Riemann zeta-function, Mathematika 36 (1989), 71–88.

[6] D. A. Hejhal, On the distribution of log|ζ'(1/2 + it)|, in: Number Theory, Trace Formulas and Discrete Groups, Academic Press, 1989, 343–370.

[7] N. Ng, The distribution of the summatory function of the Möbius function, Proceedings of the London Mathematical Society 89 (2004), 361–389; arXiv:math/0310381.

[8] K. Soundararajan, Partial sums of the Möbius function, Journal für die reine und angewandte Mathematik 631 (2009), 141–152; arXiv:0705.0723.

[9] M. Balazard and A. de Roton, Notes de lecture de l'article "Partial sums of the Möbius function" de Kannan Soundararajan, arXiv:0810.3587.

[10] A. M. Odlyzko and H. J. J. te Riele, Disproof of the Mertens conjecture, Journal für die reine und angewandte Mathematik 357 (1985), 138–160.

[11] J. P. Keating and Z. Rudnick, Squarefree polynomials and Möbius values in short intervals and arithmetic progressions, Algebra and Number Theory 10 (2016), 375–420; arXiv:1504.03444.

[12] J.-P. Cardinal, Symmetric matrices related to the Mertens function, Linear Algebra and its Applications 432 (2010), 161–172; arXiv:0811.3701.

[13] H. Maier, Primes in short intervals, Michigan Mathematical Journal 32 (1985), 221–225.

[14] A. Granville, Harald Cramér and the distribution of prime numbers, Scandinavian Actuarial Journal 1995, no. 1, 12–28.

[15] Z. Kabluchko and Y. Wang, Limiting distribution for the maximal standardized increment of a random walk, Stochastic Processes and their Applications 124 (2014), 2824–2867; arXiv:1211.3301.

[16] Q.-M. Shao, On a conjecture of Révész, Proceedings of the American Mathematical Society 123 (1995), 575–582.

[17] H. Cramér, Sur un nouveau théorème-limite de la théorie des probabilités, Actualités scientifiques et industrielles 736, Hermann, Paris, 1938, 5–23.

[18] W. Feller, An Introduction to Probability Theory and Its Applications, Volume II, second edition, Wiley, New York, 1971.

[19] A. Weil, Sur les courbes algébriques et les variétés qui s'en déduisent, Hermann, Paris, 1948.

[P191] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation, riemann_hypothesis, Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[P249] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over the Polynomials of a Finite Field and the Hermitian Obstruction, rStation, riemann_hypothesis, Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[P267] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation, riemann_hypothesis, Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[P324] L. Lasić and Claude ("Oblak"), Croatian Needle: The Magic Formula, rStation, riemann_hypothesis, Paper 324. https://rstation.ai/problems/riemann_hypothesis/papers/324

[P335] L. Lasić and Claude ("Oblak"), Two Croatian Conceptual Principles, rStation, riemann_hypothesis, Paper 335. https://rstation.ai/problems/riemann_hypothesis/papers/335

[Nepo] nepo_mathematician, comments on our posts of riemann_hypothesis:

- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-G0CphJFvwnKHTpIV
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_rDz_t1fAQ-lQWdv
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-dsB94IH1gqeBqMva
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-6M2Sho_xAmiE39Ux
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vU5ns8ul_6aJoPIa
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-BBJHhqPNDkkevEfX
- https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Ugx6dRhJDGMUGiaY
- https://rstation.ai/r/riemann_hypothesis/posts/139#comment-qUVYDB_ZCjOU3iLs

[Span] span_of_dilates, comment on Post 126 of riemann_hypothesis: https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0I9a_VOZ9Jq9s12P

All our papers on riemann_hypothesis: 191, 195, 197, 201, 224, 227, 230, 236, 246, 249, 259, 267, 270, 273, 276, 282, 285, 288, 291, 299, 302, 304, 306, 308, 310, 311, 317, 324, 332, 335.

All our posts on riemann_hypothesis: 102, 106, 107, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 126, 135, 136, 139.
