# Two Croatian Conceptual Principles

### YES or NO

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

Konavle, 2018 — Zagreb, 2026

## Abstract

Two questions on the integers, set against each other, each with the answer YES or NO. *First principle:* the Riemann Hypothesis. The functions $\mathrm{bit}$, $\mathrm{LL}$, $\mathrm{Mertens}$, $\mathrm{Dirichlet}$ and the matrices $\mathrm{ARH}$ and $\mathrm{RAMA}$ carry a net of statements, each given in full: those true in both cases, those equivalent to YES, those above YES, and those forced by NO. If NO, with a zero $A+iM$, it is known that the sums of the Möbius function show it at a height polynomial in $M$ (Pintz 1987; Daval 2019). We apply Daval's identity to a step function on the columns of $\mathrm{RAMA}$, with a sign on every even column chosen after the endpoint, and obtain the row of absolute values at a finite place: $A\times R^{A}\times M^{1-A}\le26\times(M+1)\times(M+2)\times\sum_{n\le R}\mathrm{EvenAbs}(n)/n$ for $R\ge16\times(M+2)$, for every zero with $2A\ge1$, without $\zeta'$. *Second principle.* A coprime pair $1\le A\le B$ is placed at the complex number $z=X+iY$ given by $A+B=\mathrm{rad}(A\times B\times(A+B))^{X}$ and $A\times B=\mathrm{rad}(A\times B\times(A+B))^{Y}$; up to a linear change these are the quality and the mass of Laniewski and Müller, whose results are given first. For the powers of a pair we prove the flicker about the wall $X=1$, and along the prime exponents an exact law, $(X_\ell-1)\times\log R_\ell=(X_1-1)\times\log R_1+\log S_\ell$, with $S_\ell$ the square excess of $(A^{\ell}+B^{\ell})/(A+B)$; in all computed cases $S_\ell=1$, and a bound for it is the one result missing for a true limes. The question is whether $X\times Y<X+Y$ for every pair; YES is proved whenever $2X\le3$ or $X+Y\le4$, and YES implies Fermat's Last Theorem for $n\ge5$. The two principles touch in the Möbius function on consecutive integers; no implication between them is derived. No answer is claimed.

## 0. God made the integers.

The natural numbers $\mathbb{N}=\{1,2,3,\ldots\}$ carry addition $(+)$ and
multiplication $(\times)$. Each of the two sections that follow asks one
question about them, with the answer YES or NO, and each defines its own symbols.

## 1. First principle: the Riemann Hypothesis. YES or NO?

### 1.1 The functions

Let $n\in\mathbb{N}$, and let $\mathrm{Log}$ be the logarithm in the base two.

$$\begin{aligned}
&\mathrm{bit}(n)=1+[\mathrm{Log}\,n],\ \text{the number of binary digits of } n;\\
&\mathrm{LL}(n)=\left\{\left[\tfrac nk\right]:1\le k\le n\right\},\qquad
\mathrm{length}(\mathrm{LL}(n))\ \text{the number of its elements};\\
&\mathrm{Mertens}(n)=\sum_{k\le n}\mu(k)\quad\text{[30]},\qquad
\mathrm{Dirichlet}(n)=\sum_{k\le n}\left[\frac nk\right];\\
&\mathrm{ARH}(s)(n,q)=\sum_{k:\ \left[\frac nk\right]=q}k^{-s},\qquad
\mathrm{RAMA}(s)(n,q)=\sum_{k:\ \left[\frac nk\right]=q}\mu(k)\,k^{-s}\qquad(s\ \text{complex}).
\end{aligned}$$

Row $n$ lives on the columns $q\in\mathrm{LL}(n)$. On
$\mathrm{LL}(n)\times\mathrm{LL}(n)$ the matrices $\mathrm{ARH}(s)$ and
$\mathrm{RAMA}(s)$ are inverse to each other, and row $n$ of
$\mathrm{RAMA}(s)$ sums to $\sum_{k\le n}\mu(k)k^{-s}$, the series of
$\frac1\zeta$ cut at $n$ [56, Theorem 5]. We write
$\mathrm{ARH}=\mathrm{ARH}(0)$ and $\mathrm{RAMA}=\mathrm{RAMA}(0)$. More
generally, for a sequence $a=(a_k)$,
$\mathrm{Konavle}(a)(n,q)=\sum_{k:\,[n/k]=q}a_k$. The two rows of absolute
values are

$$\mathrm{Abs}(n)=\sum_{q}\lvert\mathrm{RAMA}(n,q)\rvert,\qquad
\mathrm{EvenAbs}(n)=\sum_{q\ \mathrm{even}}\lvert\mathrm{RAMA}(n,q)\rvert .$$

**Hypothesis 0 ([55, 58]).** For every $n\in\mathbb{N}$,

$$1+2\times\mathrm{EvenAbs}(n)\ \le\ \mathrm{Dirichlet}\bigl(\mathrm{length}(\mathrm{LL}(n))\bigr).\tag{1}$$

**Hypothesis 2 (the limes of Good and Churchhouse, and Gonek; [14, 13, 31, 58]).** The quotient of the left side of (1) by its right side has a limes
$\mathrm{L}$ as $n\to\infty$, and

$$\boldsymbol{2\,\pi\times\zeta(2)\times\mathrm{L}^{2}=1 .}\tag{2}$$

The zeros of $\zeta$ with real part strictly between $0$ and $1$ are written
$A+iM$; $\Theta$ is the supremum of their real parts, so that
$\frac12\le\Theta\le1$.

**Question of the first principle.** Is $\Theta=\frac12$? YES or NO.

The question is Riemann's [41]. Nothing in this section answers it.
All examples and computations that belong to it are in our posts
[57, 58] and in the comments under them. Statements given below
without a source are proved in our earlier papers on rStation, which are
listed in the references of [55] and [56]. The section itself is abstract.

Subsections 1.2 and 1.3 and Theorem 3 gather, with their sources,
statements of [53, 55, 56] and of the papers before them. Theorem E
and Corollary F of Subsection 1.5 are not in those papers.

### 1.2 What holds in both cases

The following statements are theorems, whatever the answer.

(U1) $\mathrm{Konavle}$ turns the convolution of Dirichlet
into the product of matrices; $\mathrm{RAMA}$ is the inverse of
$\mathrm{ARH}$, and $\mathrm{RAMA}=\prod_p\bigl(I-K(p)\bigr)$ over the primes,
$K(p)$ being $\mathrm{Konavle}$ of the sequence with the single term $1$ at
$p$ [52, Theorem 3].

(U2) The matrices descend to the lattice
$\mathrm{LL}(n)\times\mathrm{LL}(n)$ and multiply there as the full matrices
do [52, Theorem 5]; on the lattice every matrix
$F\bigl(\left[\frac xy\right]\bigr)$ is persymmetric
[55, Theorem 1].

(U3) $\sum_q\mathrm{RAMA}(n,q)=\mathrm{Mertens}(n)$, and for
$n\ge2$ the odd columns sum to $-1$ [52, Theorem 6]; hence

$$\lvert\mathrm{Mertens}(n)+1\rvert\le\mathrm{EvenAbs}(n)\le\mathrm{Abs}(n)\tag{3}$$

[55, Corollary 2]. The same holds for every half of the columns in the
sense of Chebyshev [5] and Bober [55, Theorems 3, 4], and for the classes
of the columns modulo $2,3,4,6$.

(U4) $\mathrm{length}(\mathrm{LL}(n))\le1+4\times\mathrm{Abs}(n)$
[53, Proposition 5]: the row of absolute values is never below the
order of $n^{1/2}$.

(U5) The mirror identity for two sequences on the two halves
of the lattice; the first gap of $\mathrm{LL}(n)$.

(U6) Mean squares that need no zeros: the halves of the row
modulo six and the edge of the lattice by the theorem of Tao [45].

(U7) The theorem of von Mangoldt and Landau [26, 22] with arbitrary weights on the
columns, the matrices for every $s$, and the equation of Landau
[56, Theorems 1, 5, 6, 7].

The statements (U2), (U5) and the first half of (U1) hold for
$\mathrm{Konavle}(a)$ of every sequence $a$. They cannot tell $\zeta$ from a
Dirichlet series without an Euler product. The product in (U1) can.

### 1.3 If YES

**Theorem 1 (the net of equivalents).**
Each of the following is equivalent to $\Theta=\frac12$.

(Y1) $\mathrm{Mertens}(n)=O\bigl(n^{\frac12+\varepsilon}\bigr)$
for every $\varepsilon>0$ (Littlewood [25]; [47, Section 14.25]).

(Y2) $\sum_{n\le N}\mathrm{Abs}(n)^{2}=O\bigl(N^{2+\varepsilon}\bigr)$
for every $\varepsilon>0$ [53, Theorem 1].

(Y3) The same bound for the row of absolute values over the
even columns alone, or the odd columns alone, or the columns up to a fixed
one, or beyond it.

(Y4) The same bound for the row of absolute values of
$\mathrm{Konavle}$ of the sequence of von Mangoldt less one.

(Y5) The sums of the columns $q\equiv5$ and $q\equiv0$ modulo
$6$ are both $O\bigl(n^{\frac12+\varepsilon}\bigr)$ for every
$\varepsilon>0$.

In (Y1) and (Y5) the exponent $\frac12$ may be replaced by
any $a$ with $\frac12\le a<1$, and in (Y2) the exponent $2$ by
$1+2a$; the statement is then equivalent to $\Theta\le a$ [53, Theorem 1].

Above the net stands the duality. Its three statements are these. For a
column $q\ge1$ and real $x\ge1$ the *step* is
$\mathrm{RAMA}(x,q)=\mathrm{RAMA}([x],q)$, the sum of $\mu(k)$ over the $k$
with $q\times k\le x<(q+1)\times k$; the *diagonal* of the step is the
sum $\mathrm{Diag}(x,q)$ of $\mu(k)^{2}$ over the same $k$. For real $b\ge2$,
which stands for $\mathrm{bit}(n)$, put

$$W_q(b)=\int_1^{\infty}\mathrm{RAMA}(x,q)^{2}\,x^{-2-\frac2b}\,dx ,\qquad
D_q(b)=\int_1^{\infty}\mathrm{Diag}(x,q)\,x^{-2-\frac2b}\,dx .$$

$W_q(b)$ is the mean square of the step, and $D_q(b)$ is what it would be if
the products $\mu(k)\times\mu(k')$ of different terms cancelled. For a height
$H\ge1$ put

$$J(H,b)=\int_{-H}^{H}\left\lvert\zeta\bigl(\tfrac12+\tfrac1b+i\,t\bigr)\right\rvert^{-2}dt .$$

For the zeros, let $e_H(s)=\exp\bigl((s-\frac12)^{2}H^{-2}\bigr)$, let $P_H$ be
the sum of the principal parts of $\frac{e_H}{\zeta}$ at the zeros with real
part between $0$ and $1$, and let the *Gram form* $\mathrm{Gram}(H,b)$ be
$\frac1{2\pi}$ times the sum of the integrals of $\lvert P_H\rvert^{2}$ over
the two lines $\mathrm{Re} s=\frac12+\frac1b$ and $\mathrm{Re} s=\frac12-\frac1b$. When the
zeros $\rho=\frac12+i\,t_\rho$ are on the line and simple, with residues
$\mathrm{res}_\rho=\frac1{\zeta'(\rho)}$,

$$\frac{\mathrm{Gram}(H,b)}{b}=\sum_{\rho}e_H(\rho)^{2}\lvert\mathrm{res}_\rho\rvert^{2}
+2\sum_{t_\rho<t_{\rho'}}e_H(\rho)\,e_H(\rho')\,\mathrm{Re}\bigl(\mathrm{res}_\rho\overline{\mathrm{res}_{\rho'}}\bigr)\times\frac{4}{4+b^{2}(t_\rho-t_{\rho'})^{2}}$$

[54, Lemma 2]: a quadratic form in the residues, the pairs weighted by
their distance. The statements, each with a constant $C$ that does not depend
on $q$, $b$, $H$:

(I) $W_q(b)\le C\times D_q(b)$ for all integers $q\ge1$ and
all real $b\ge2$;

(I$'$) the same for the $q$, $b$ with $q^{2}\le2^{b}$ alone,
the lower half of the lattice;

(N) $J(H,b)\le C\times H\times b$ for all $H\ge1$, $b\ge2$;

(G) $\Theta=\frac12$, and $\mathrm{Gram}(H,b)\le C\times H\times b$
for all $H\ge1$, $b\ge2$.

Then

$$\text{(I)}\iff\text{(I$'$)}\iff\bigl(\Theta=\tfrac12\ \text{and (N)}\bigr)\iff\text{(G)}\tag{4}$$

[54, Theorem 1], where the earlier steps are gathered. The mechanism:
by the formula of Plancherel the mean square of a step over the rows is the
mean square of $\frac1\zeta$ on a line beside the critical line, a column $q$
answering to a height $H$ and $\mathrm{bit}(n)$ to the distance $\frac1b$ of
the line; moving that line across the critical line leaves the principal
parts, whose mean square is the Gram form. Under (4) all zeros are
simple [54, Theorem 2]. Neither (I) nor (N) is proved; (N) is a uniform
upper bound of the kind conjectured by Gonek for the negative second moment
[13, 31].

**Theorem 2 (the statements above YES).**
Each of the following implies $\Theta=\frac12$, and none is known to follow
from it.

(S1) Hypothesis 0; and each of Hypothesis 2 and of
Hypothesis 1, which puts the series $\frac12-\frac13+\frac14-\cdots$ in the
place of $\mathrm{L}$ [55, Theorem 5], [58].

(S2) $\mathrm{Abs}(n)\le\mathrm{Dirichlet}\bigl(\mathrm{length}(\mathrm{LL}(n))\bigr)$
for every $n$. *The rung:* with
$\mathrm{Margin}(n)=\mathrm{Dirichlet}\bigl(\mathrm{length}(\mathrm{LL}(n))\bigr)-\mathrm{Abs}(n)$,
the inequality $\mathrm{Margin}(k)\le\mathrm{Margin}(n)$ for all $k<n$ with
$589\times k<370\times n$. *The bound of 1 May 2018:*
$\lvert\mathrm{RAMA}(n,1)\rvert\le r(n)+r\bigl(\left[\tfrac n2\right]\bigr)$,
where $r(x)$ is the greatest integer with $r(x)^{2}\le x$; it gives
$\mathrm{Mertens}(n)^{2}\le36\times n$ [52, Section 9], which
is not expected to hold [16, 34].

(S3) *The two classes modulo six:* for $n\ge7$ the sums
of the columns $q\equiv5$ and $q\equiv0$ modulo $6$ are in absolute value at
most the numbers of pairs $(i,j)$ with $i$ in the same class and
$(i\times j)\times(i\times j+2)\le4\times n$.
*The balance:* the mean over $n\le N$ of
$\mathrm{Abs}(n)^{2}$ divided by
$\mathrm{length}(\mathrm{LL}(n))^{2}\times\mathrm{bit}(n)^{2}$ has a positive
limes as $N\to\infty$ [53, Section 7]. And statement
(I) of (4).

The first inequality of (S2) on the powers of two alone gives
$\Theta\le\frac23$. From YES alone only
$\mathrm{EvenAbs}(n)=O\bigl(n^{\frac23+\varepsilon}\bigr)$ is known
[55, Proposition 6], [56, Corollary 4].

### 1.4 If NO

Suppose the answer is NO. Then there is a zero $A+iM$ with $A>\frac12$,
$M>0$, and with it the quadruple of zeros with the real parts $A$ and $1-A$
and the heights $M$ and $-M$. The zeros are discrete, so among the zeros off
the critical line there is one of least height; we keep the letter $M$ for
that height and call $A+iM$ the *great zero*.

**Theorem 3 (what the great zero does).**
Let $\zeta(A+iM)=0$ with $A>\frac12$. Then:

(N1) there is a number $c>0$, explicit in $A$, $M$ and
$\zeta'(A+iM)$ when the zero is simple, with

$$\operatorname*{limes\ superior}_{n\to\infty}\ \frac{\mathrm{EvenAbs}(n)}{n^{A}}\ \ge\ c\tag{5}$$

[56, Theorem 2], and no hypothesis on the other zeros is
needed;

(N2) every statement of Theorem 2 is false; in
particular there is an $n$ with

$$1+2\times\mathrm{EvenAbs}(n)>\mathrm{Dirichlet}\bigl(\mathrm{length}(\mathrm{LL}(n))\bigr),\tag{6}$$

against (1),
[55, Section 12];

(N3) $\sum_n\mathrm{Mertens}(n)^{2}\,n^{-c}$ diverges for
every $c<1+2A$ [53, Theorem 1];

(N4) for every single column $q$ there is a $b\ge2$ with
$W_q(b)=\infty$;

(N5) the sums of the columns $q\equiv5$ and $q\equiv0$ modulo
$6$ are not both $O(n^{a})$ for any $a<A$;

(N6) if $A\times p=1$, the approximations of
B\'aez-Duarte do not converge in the norm of exponent $p$.

So a NO is not silent: every column hears it (N4), the even half of
the row hears it with a constant (N1), and there are weights on the
columns that are deaf to it [56, Proposition 2].

**Definition.** A *witness* is an $n$ for which (6) holds; if there is one,
the *first witness* is the least.

How far from the height $M$ of the zero is the first witness? Three things
must be kept apart.

*The limes superior.* By (N1) a witness is forced wherever
$n^{A}\times c$ exceeds the right side of (6). But (5)
is a limes superior, obtained by the method of Landau [23, 37]: it gives infinitely
many such $n$ and names none, and its constant contains $\zeta'(A+iM)$
[56, Section 11].

*Effective bounds.* They exist, and they are theorems of the literature.
For every zero $A+iM$, $M>0$, and every $y>e^{M+4}$ the mean
$\frac1y\int_1^{y}\lvert\mathrm{Mertens}(x)\rvert\,dx$ is at least
$\frac{y^{A}}{6\times M^{3}}$ [38], quoted from (2.9) of
[40]. For every zero with $2A>1$, of any multiplicity,

$$\frac1Y\int_0^{Y}\lvert\mathrm{Mertens}(x)\rvert\,dx>\frac{Y^{A}}{M^{5}}\qquad(Y\ge M^{5})\tag{7}$$

[39, Theorem A], quoted from (37) of [20]. And
Daval, by an identity for integral convolutions and the partial sums of zeta
at the zero, bounds the logarithmic mean
$\int_1^{R}\lvert\mathrm{Mertens}(u)\rvert\frac{du}u$ from below on the scale
$R^{A}$ divided by $M^{2}$, without $\zeta'$ and without simplicity
[7, Section 8.3], [8, Proposition 1, Remark 2].
With (3) and an envelope of the order $n^{1/2}\times\mathrm{bit}(n)$
each of these places a witness below a height polynomial in $M$, for a fixed
$A$ with $2A>1$. An explicit theorem of this kind at simple zeros, with the
regions it excludes, is in [20].

*The first witness itself* is not found by any of these: they bound it
from above. The degree of the polynomial height grows without bound as $A$
falls to $\frac12$.

**Proposition 1 (the ladder of Aleksandar Ivić).**

(a) If NO, the first witness exists, below a height polynomial
in $M$ for fixed $A$, by (7) and (3). It is not
known that a witness implies NO.

(b) The statements (Y1)–(Y5) and
(N1), (N3)–(N6) are statements at infinity: each
remains true or false when finitely many rows are changed. The universal
inequalities of (S1) for Hypothesis 0, of (S2) and of
(S3) for the two classes modulo six can be refuted by one row.

(c) Over the polynomials with coefficients in a finite field
the hypothesis is the theorem of Weil [49], and the row of absolute values exceeds
every constant multiple of the bound of the kind of (S2) when the field has a square number of
elements, at least nine [55, Section 11].

*Proof.*
(a) If (1) held for all $n\le Y$, then by (3)
$\lvert\mathrm{Mertens}(n)\rvert$ would be at most of the order
$n^{1/2}\times\mathrm{bit}(n)$ there, against (7) for $Y$ beyond a
power of $M$. The second sentence is the remark after Theorem 2.
(b) Each of the first is a bound with a free constant, a convergence, or a
limes superior. (c) is quoted.
 $\square$

### 1.5 The row of absolute values at a finite place

The gain $M^{1-A}$ of (N1) is a statement at infinity, for simple
zeros, with $\zeta'$. Here it is obtained at a finite place, for every zero
with $2A\ge1$, without $\zeta'$, from the identity of Daval with a step
function on the columns. Proposition D below, the case without weights, is
known: it is on the scale of Daval's theorem and follows from his estimates.
We prove it in a few lines only because Theorem E uses its geometry. In this
subsection the statements are lettered and the three displays numbered
(R1), (R2), (R3).

**Notation for the row at a finite place.** Throughout, $\rho=A+iM$ is a zero of $\zeta$ with $0<A<1$ and $M>0$; then $M>14$ [47, Chapter 15]. Square brackets are the integer part and $\{y\}=y-[y]$. For real $y\ge1$,

$$\mathrm{Zeta}(y)=\sum_{n\le y}n^{-\rho},\qquad\mathrm{Tail}(y)=\mathrm{Zeta}(y)-\frac{y^{1-\rho}}{1-\rho}.$$

A *weight* is a real function $w$ on the integers $q\ge1$ with $\lvert w(q)\rvert\le1$. For real $x\ge1$,

$$S_w(x)=\sum_{k\le x}\mu(k)\times w\!\left(\left[\tfrac xk\right]\right)=\sum_{q}w(q)\times\mathrm{RAMA}([x],q).$$

For $w=1$ this is $\mathrm{Mertens}([x])$, written $\mathrm{Mertens}(x)$. If $w$ vanishes on the odd $q$, then $\lvert S_w(x)\rvert\le\mathrm{EvenAbs}([x])$. Further

$$J_w(Y)=\int_1^{Y}w([x])\,x^{-\rho-1}\,dx,\qquad I_w(Y)=\int_1^{Y}S_w(u)\,u^{-2}\,du,\qquad z(q)=q^{-\rho}-(1+q)^{-\rho}.$$

$I_w(Y)$ is a real number. The constants $2$ and $26$ below are not the best the proofs give.

**Lemma A (the partial sums at a zero).** For every real $y\ge1$:
$$\lvert\mathrm{Tail}(y)\rvert\ \le\ \left(1+\frac{\lvert\rho\rvert}{A}\right)\times y^{-A}.$$

*Proof.* By partial summation, for every $s$ with positive real part, $s\ne1$,
$$\sum_{n\le y}n^{-s}=\frac{y^{1-s}}{1-s}-\{y\}\,y^{-s}+\zeta(s)+s\int_y^{\infty}\{u\}\,u^{-s-1}\,du$$
 [47, Section 3.5]. At $s=\rho$ the third term vanishes, the second is at most $y^{-A}$, and the last at most $\lvert\rho\rvert\int_y^{\infty}u^{-A-1}du=\frac{\lvert\rho\rvert}{A}\,y^{-A}$. $\square$

**Lemma B (the identity of the lattice).** For every weight $w$ and every real $x\ge1$:
$$\sum_{n\le x}S_w\!\left(\frac xn\right)=w([x]).$$

*Proof.* $\left[\frac{[x/n]}{k}\right]=\left[\frac x{n\times k}\right]$. So the left side is the sum over $N=n\times k\le x$ of $w\!\left(\left[\frac xN\right]\right)$ times the sum of $\mu(k)$ over the divisors $k$ of $N$, which is $1$ for $N=1$ and $0$ otherwise. $\square$

For $w=1$ this is $\sum_{n\le x}\mathrm{Mertens}\!\left(\frac xn\right)=1$, the row $[x]$ of the product $\mathrm{RAMA}\times\mathrm{ARH}$ summed with the weights of the columns.

**Lemma C (the integrated identity).** For every weight $w$ and every real $Y\ge1$:
$$J_w(Y)=\frac{Y^{1-\rho}}{1-\rho}\times I_w(Y)+\mathrm{Rest}_w(Y),\qquad\lvert\mathrm{Rest}_w(Y)\rvert\le\left(1+\frac{\lvert\rho\rvert}{A}\right)\times Y^{-A}\times\int_1^{Y}\lvert S_w(u)\rvert\,\frac{du}{u}.\tag{R1}$$

*Proof.* Multiply Lemma B by $x^{-\rho-1}$ and integrate from $1$ to $Y$. On the left, in the term $n$ put $x=n\times u$:
$$J_w(Y)=\sum_{n\le Y}n^{-\rho}\int_1^{Y/n}S_w(u)\,u^{-\rho-1}\,du=\int_1^{Y}S_w(u)\,u^{-\rho-1}\,\mathrm{Zeta}\!\left(\frac Yu\right)du .$$
 Write $\mathrm{Zeta}=\frac{y^{1-\rho}}{1-\rho}+\mathrm{Tail}$ with $y=\frac Yu$. The first part gives $\frac{Y^{1-\rho}}{1-\rho}\times I_w(Y)$. The second is $\mathrm{Rest}_w(Y)$, and by Lemma A $\lvert u^{-\rho-1}\,\mathrm{Tail}(Y/u)\rvert\le\left(1+\frac{\lvert\rho\rvert}{A}\right)Y^{-A}u^{-1}$. $\square$

The first equality of the proof holds for every complex $\rho$; the zero is used only in Lemma A. That equality is a case of the identity of Daval [8, Proposition 1], with $a=1$, $b=\mu$, $\omega(v)=v^{\rho}$ and the step function $\varphi(t)=w([t])$; Lemma B is its content for this choice.

**The geometry of (R1).** $I_w(Y)$ is real. So the first term on the right of (R1) lies on the line through $0$ with the direction of $\frac{Y^{1-\rho}}{1-\rho}$, and this line turns once as $Y$ is multiplied by $e^{2\pi/M}$. Therefore
$$\lvert\mathrm{Rest}_w(Y)\rvert\ \ge\ \text{the distance of the point }J_w(Y)\text{ from that line}.\tag{R2}$$

**Proposition D (after Daval).** Let $\zeta(A+iM)=0$ with $0<A<1$, $M>0$. For every integer $R\ge2$:
$$A\times R^{A}\ \le\ 2\times(M+1)\times(M+2)\times\sum_{n\le R}\frac{\lvert\mathrm{Mertens}(n)\rvert}{n}.$$

*Proof.* Take $w=1$. Then $J_w(y)=\frac{1-y^{-\rho}}{\rho}$. Let $\frac{1-\rho}{\rho}$ have the absolute value $\kappa$ and the angle $\alpha$. Dividing $J_w(y)$ by $\frac{y^{1-\rho}}{1-\rho}$ gives $\frac{1-\rho}{\rho}\times\left(y^{\rho-1}-y^{-1}\right)$, whose imaginary part is $\kappa\times\left(y^{A-1}\sin(\alpha+M\,t)-y^{-1}\sin\alpha\right)$, where $y=e^{t}$. The distance in (R2) is the absolute value of this imaginary part times $\frac{y^{1-A}}{\lvert1-\rho\rvert}$, that is
$$\frac1{\lvert\rho\rvert}\times\bigl\lvert\sin(\alpha+M\,t)-y^{-A}\sin\alpha\bigr\rvert .$$
 In every interval of $t$ of the length $\frac{2\pi}{M}$ there is a $t$ with $\sin(\alpha+M\,t)$ equal to $1$ or $-1$, of the sign opposite to that of $\sin\alpha$; there the distance is at least $\frac1{\lvert\rho\rvert}$. By (R1) and (R2), at such a $y$:
$$\int_1^{y}\lvert\mathrm{Mertens}(u)\rvert\,\frac{du}{u}\ \ge\ \frac{y^{A}}{\lvert\rho\rvert\times\left(1+\frac{\lvert\rho\rvert}{A}\right)}=\frac{A\times y^{A}}{\lvert\rho\rvert\times(A+\lvert\rho\rvert)}.$$
 Given $R\ge2$, choose such a $y$ with $R\times e^{-2\pi/M}<y\le R$; since $M>14$, $e^{2\pi/M}<1.57$, so $y>1$ and $y^{A}>0.63\times R^{A}$. The integral does not decrease with its upper end, $\lvert\rho\rvert<M+1$ and $A+\lvert\rho\rvert<M+2$. Finally $\int_n^{n+1}\frac{du}u\le\frac1n$, so the integral up to $R$ is at most the sum in the proposition. $\square$

In [7] the same scale is reached with explicit terms of lower order in place of the turning line.

**Theorem E.** Let $\zeta(A+iM)=0$ with $\frac12\le A<1$, $M>0$. For every integer $R\ge16\times(M+2)$:
$$A\times R^{A}\times M^{1-A}\ \le\ 26\times(M+1)\times(M+2)\times\sum_{n\le R}\frac{\mathrm{EvenAbs}(n)}{n}.$$

*Proof.* Let $Q$ be the least even integer with $Q\ge4\times(2M+3)$, and consider weights that vanish on the odd $q$ and on the $q>Q$. For $y\ge Q+1$ the point $J_w(y)=\frac1\rho\sum_{q\le Q}w(q)\times z(q)$ does not depend on $y$. Given $y$, let $d$ be the complex number of absolute value $1$ in the direction of $\frac{y^{1-\rho}}{1-\rho}$, and let $w(q)$, for even $q\le Q$, be the sign of the imaginary part of $\frac{z(q)}{\rho\times d}$. Then the distance in (R2) is
$$\sum_{q\ \mathrm{even},\ q\le Q}\left\lvert\mathrm{Im}\,\frac{z(q)}{\rho\times d}\right\rvert .$$
 As $y$ runs through one turn, $d$ runs through the circle, and the mean of this sum over the circle is $\frac2\pi\times\frac1{\lvert\rho\rvert}\times\sum\lvert z(q)\rvert$, because the mean of the absolute value of a sine is $\frac2\pi$. A maximum is not less than a mean: in every interval $Y<y\le Y\times e^{2\pi/M}$ with $Y\ge Q+1$ there are a $y$ and a weight $w$ with
$$\mathrm{distance}\ \ge\ \frac2{\pi\times\lvert\rho\rvert}\times\sum_{q\ \mathrm{even},\ q\le Q}\lvert z(q)\rvert .$$
 For $q\ge2M$, by the third step of the proof of [56, Theorem 2], $\lvert z(q)\rvert\ge\lvert\rho\rvert\times\cos\frac12\times(1+q)^{-A-1}$. The least even $q\ge2M$ is at most $2M+2$, so
$$\sum_{q\ \mathrm{even},\ 2M\le q\le Q}(1+q)^{-A-1}\ \ge\ \frac12\int_{2M+3}^{Q+1}u^{-A-1}du=\frac{(2M+3)^{-A}-(Q+1)^{-A}}{2A}\ \ge\ \frac{(2M+3)^{-A}}{4A},$$
 the last step because $Q+1\ge4\times(2M+3)\ge2^{1/A}\times(2M+3)$ for $A\ge\frac12$. With $\lvert\rho\rvert>M$, $\cos\frac12>0.877$ and $(2M+3)^{A}<2.22\times M^{A}$ for $M>14$, the sum of the $\lvert z(q)\rvert$ exceeds $\frac{M^{1-A}}{10.2}$. Since $\lvert S_w(u)\rvert\le\mathrm{EvenAbs}([u])$, (R1) and (R2) give at that $y$
$$\int_1^{y}\mathrm{EvenAbs}([u])\,\frac{du}u\ \ge\ \frac{2\times A\times y^{A}\times M^{1-A}}{10.2\times\pi\times\lvert\rho\rvert\times(A+\lvert\rho\rvert)} .$$
 Given $R\ge16\times(M+2)$, we have $R\times e^{-2\pi/M}\ge Q+1$, because $Q\le8M+14$ and $1.57\times(8M+15)<16\times(M+2)$. Choose $y$ with $R\times e^{-2\pi/M}<y\le R$ and finish as in Proposition D: $10.2\times\pi<2\times0.63\times26$. $\square$

The weight depends on $y$; the row of absolute values does not. This is the point of Theorem 4 of [56], that the row is a norm, used at a finite place.

Two elementary bounds. $\mathrm{length}(\mathrm{LL}(n))\le2\times n^{1/2}$, and $\mathrm{Dirichlet}(m)\le m\times(1+\mathrm{Log}\,m)$; hence
$$\mathrm{Dirichlet}(\mathrm{length}(\mathrm{LL}(n)))\ \le\ n^{1/2}\times(4+\mathrm{Log}\,n).\tag{R3}$$

**Corollary F.** Let $\zeta(A+iM)=0$ with $2A>1$. Every integer $R\ge16\times(M+2)$ with
$$A\times R^{A}\times M^{1-A}\ >\ 26\times(M+1)\times(M+2)\times(4+\mathrm{Log}\,R)\times R^{1/2}$$
 has a witness $n\le R$.

*Proof.* If Hypothesis 0 holds for $n\le R$, then $2\times\mathrm{EvenAbs}(n)\le n^{1/2}\times(4+\mathrm{Log}\,n)$ by (R3). Since $\sum_{n\le R}n^{-1/2}\le2\times R^{1/2}$, the sum in Theorem E is at most $(4+\mathrm{Log}\,R)\times R^{1/2}$. $\square$

**Comparison with the scalar results.** By (3), Hypothesis 0 up to $R$ gives for $\lvert\mathrm{Mertens}(n)\rvert$ an envelope of the same order $n^{1/2}\times\mathrm{Log}\,n$. With that envelope, writing $2A=1+E$: the theorem of Pintz of 1987 excludes zeros with $M^{5}$ up to the order of $R^{E/2}$ divided by $\mathrm{Log}\,R$; Proposition D, that is the scale of Daval, those with $M^{2}$ up to that order; Corollary F those with $M^{1+A}$ up to that order. The exponent of the height falls from $2$ to $1+A$.

**Limits.** With the constants proved here the gain $\frac{M^{1-A}}{13}$ exceeds $1$ only for $M>13^{1/(1-A)}$. An envelope for Mertens without the factor $\mathrm{Log}\,n$, where one has been verified, is a stronger input at the heights that have been computed. All regions obtained in this way lie far inside the region where the zeros have been computed and are on the line. The degree of the polynomial height grows without bound as $E$ falls to $0$.

So the answer to the question whether the row gives more than Mertens alone
is: under one envelope, an exponent $1+A$ in place of $2$ for the height; and
with the constants proved here, nothing at the heights that have been
computed.

### 1.6 Aleksandar Ivić and David Farmer

Ivić [17, 18, 19] gave four reasons for doubt: the phenomenon of
Lehmer, where two zeros on the line almost leave it; the function of Davenport
and Heilbronn [9], which has the functional equation, no Euler product,
and zeros off the line; the mean values and the large values of
$\lvert\zeta\rvert$ on the critical line, with a conjecture on the error terms
of the moments that would contradict the hypothesis of Lindelöf; and a
conditional disproof by convolution functions. He adds that the true behaviour
of $\zeta$ is governed by functions as slow as the iterated logarithm, so that
it may be invisible at every height that can be computed.

Farmer [11] answers: close pairs of zeros occur at the
expected rate; large values are carried by long waves and do not strain the
zeros; the conjecture on the moments rests on no principle; and a linear
combination of $L$-functions has no Euler product, which is essential. He
observes that the doubt names no place where the hypothesis would fail, and
his conclusion is that there are at present no good reasons to doubt. He does
not claim that the hypothesis is true.

We follow Ivić in taking NO as seriously as YES, and on four points the net
of this section stands with him.

(i) *The scale.* By Proposition 1(b) every
equivalent of YES in our net is a statement at infinity. Whatever has been
computed, by us and by others under [57, 58], bears on Theorem 2, and
on $\Theta$ only through the regions that an envelope excludes by (7) or by Corollary F, which lie far inside the region where the zeros have been computed. Farmer's own principle, that computation cannot reveal the
size of $\zeta$, says the same of the evidence for YES.

(ii) *The place of failure.* Theorem 3, the theorems of Pintz and Daval and Theorem E are not
conjectures on how the hypothesis would fail; they say what a failure does,
column by column, and below which row. The row that can be named lies at a height polynomial in $M$
whose degree grows without bound as the zero approaches the line; this is the form
Ivić's remark on the slow functions takes here.

(iii) *The Euler product.* The example of Davenport and
Heilbronn is not set aside by the remark that it has no product. It shows
which of our theorems can decide: none of those that hold for every sequence,
only those in which the product of (U1) is used
[54, Lemma E].

(iv) *The finite fields.* Where the hypothesis is a
theorem, the harmony of the rows fails (Proposition 1(c)).
So the harmony observed in the rows of the integers is evidence neither for
YES nor against it.

On the side of YES stand Theorems 1 and 2 and everything
computed so far. The question is open in the strict sense: no theorem on
either side.

## 2. Second principle: is $X\times Y<X+Y$? YES or NO?

 {Konavle 2018}

### 2.1 The plane of $z=X+iY$

For $n\in\mathbb{N}$ the *support* of $n$ is the set of its prime divisors and
the *radical* is their product:

$$\mathrm{supp}(n)=\{p \text{ prime}: p\mid n\},\qquad
\mathrm{rad}(n)=\prod_{p\in\mathrm{supp}(n)}p,\qquad \mathrm{rad}(1)=1 .$$

Throughout, $\log$ is the logarithm in the base two, and $v_p(n)$ is the
exponent of the prime $p$ in $n$. Let $A,B\in\mathbb{N}$ with

$$1\le A\le B,\qquad \gcd(A,B)=1 .\tag{8}$$

The only such pair with $A=B$ is $(1,1)$; for every other pair, $A<B$.

**Lemma 1.**
The numbers $A$, $B$, $A+B$ are pairwise coprime, and

$$\mathrm{rad}(A\times B\times(A+B))=\mathrm{rad}(A)\times\mathrm{rad}(B)\times\mathrm{rad}(A+B).$$

*Proof.*
A prime dividing $A$ and $A+B$ divides $B$; likewise for $B$ and $A+B$. The
radical is multiplicative on coprime factors.
 $\square$

**Definition.** Put

$$F=A\times B,\qquad G=A+B,\qquad H=F\times G .$$

The coordinates $X=X(A,B)$ and $Y=Y(A,B)$ are the real numbers with

$$G=\mathrm{rad}(H)^{X},\qquad F=\mathrm{rad}(H)^{Y},\tag{9}$$

and the *point* of the pair is the complex number

$$z=z(A,B)=X+iY\in\mathbb{C},\qquad z\times\log\mathrm{rad}(H)=\log G+i\times\log F .\tag{10}$$

Since $G\ge2$, we have $\log\mathrm{rad}(H)\ge1$ and $X>0$; and $Y\ge0$, with $Y=0$
only for the pair $(1,1)$. The coordinates do not depend on the base of the
logarithm. The pair $(1,1)$ lies at

$$z(1,1)=1,$$

the neutral element of multiplication in $\mathbb{C}$; we call this point
*Eternity*. Every other point lies in the open upper half-plane. For $(A,B)\ne(1,1)$ we write

$$r=\frac{Y}{X}=\frac{\mathrm{Im} z}{\mathrm{Re} z}=\frac{\log F}{\log G}.\tag{11}$$

### 2.2 The plane of Laniewski and Müller

A plane of two exponents attached to a coprime triple was published in
October 2026 by Laniewski and Müller [24]. Their coordinates are the
quality and the logarithmic mass,

$$\frac{\log G}{\log\mathrm{rad}(H)}\qquad\text{and}\qquad\frac{\log H}{\log\mathrm{rad}(H)},$$

that is, our $X$ and our $X+Y$; their balance, the quotient of the two, is our
$1+r$. In [24] one finds, in these coordinates:

(a) the cone: Theorem 4(ii), (iii)
and Corollary 1 below are [24, Lemma 2.2], where it is also
shown that every value of the balance between its bounds is a limit;

(b) the two thresholds: the conjecture of Masser and
Oesterlé as the line $X=1$, and the conjecture of Szpiro for Frey curves as
the line $X+Y=3$, with the first implying the second
[24, Lemma 3.3, Proposition 3.4];

(c) the Frey curve of a triple, with its conductor and minimal
discriminant [24, Section 3];

(d) the triple of Nitaj, of the greatest mass among the triples of
their table [24, Table 1].

For all of this the priority of publication is theirs, and we prove
(a) again only to keep the section complete. The second coordinate
used here, $Y$ by itself, with the complex number $z=X+iY$, goes back to
unpublished notes of the first author begun in Konavle in 2018; nothing of
them was printed before [24].

What is not in [24], and is the content of this section: the powers of a
pair, their flicker about the line $X=1$ and their march along the primes (Proposition 3, Theorems
5, 6, 8 and 9); the equivalence of the conjecture of Masser
and Oesterlé with a turning ray (Theorem 7); the question
(19), which in the coordinates of [24], quality $Q$ and mass $P$,
reads $Q\times(P-Q)<P$, with its proved regions and its consequences (Theorem
10, Corollaries 5 and 6, Theorem 11);
and the polynomials. The hyperbolas of [24, Section 4] are level curves
of a product of two gains and are different objects.

### 2.3 The lines $X+Y=1$, $X=Y$ and $Y=2X$

**Theorem 4.**
Let $(A,B)$ satisfy (8).

(i) $X+Y\ge1$, with equality if and only if $H$ is squarefree.

(ii) If $A=1$, then $X>Y$. If $A>1$, then $X<Y$. No point lies
on the line $X=Y$.

(iii) $Y\times\log\mathrm{rad}(H)+2\le2X\times\log\mathrm{rad}(H)$, with
equality only for $(1,1)$. In particular $Y<2X$.

*Proof.*
(i) By (9), $H=\mathrm{rad}(H)^{X+Y}$, and $\mathrm{rad}(H)\le H$ with equality exactly
when $H$ is squarefree.

(ii) If $A=1$, then $G=1+B>B=F$. If $A>1$, then $2\le A<B$ and
$G=A+B<2\times B\le A\times B=F$.

(iii) $4\times A\times B\le(A+B)^{2}$, with equality only for $A=B$, gives
$2+\log F\le2\times\log G$.
 $\square$

In $\mathbb{C}$ the three statements read: $\mathrm{Re}\bigl((1-i)\times z\bigr)\ge1$;
$\mathrm{Re} z\ne\mathrm{Im} z$; and $\mathrm{Im} z<2\times\mathrm{Re} z$.

**Corollary 1.**
For $(A,B)\ne(1,1)$:  $0<r<1$ if $A=1$, and $1<r<2$ if $A>1$.

### 2.4 The line $X=1$ and the ray from Eternity

A point lies to the right of the line $X=1$ exactly when $\mathrm{rad}(H)<G$.

**Conjecture (Masser and Oesterlé) ([29, 35]; unconditionally only bounds exponential in the radical are known, the first by Stewart and Tijdeman [42]).** For every $\varepsilon>0$ only finitely many pairs (8) have
$X>1+\varepsilon$.

**Proposition 2.**
For every prime $p$ the pair $(1,p)$ has $X<1$.

*Proof.*
$\mathrm{rad}\bigl(p\times(p+1)\bigr)=p\times\mathrm{rad}(p+1)\ge2\times p>p+1$.
 $\square$

The right side of the line is reached along powers. For a pair (8) and
$m\in\mathbb{N}$ the pair $(A^{m},B^{m})$ again satisfies (8); put

$$X_m=X(A^{m},B^{m}),\qquad Y_m=Y(A^{m},B^{m}).$$

The pair $(1,1)$ is fixed by all powers.

**Proposition 3.**
Let $(A,B)\ne(1,1)$. Then for every $m$

$$X_m\times\bigl(\log\mathrm{rad}(A\times B)+\log(A^{m}+B^{m})\bigr)\ \ge\ \log(A^{m}+B^{m}),\tag{12}$$

so that $\operatorname{limes\ inferior}X_m\ge1$ as $m\to\infty$, and

$$\operatorname*{limes}_{m\to\infty}\frac{Y_m}{X_m}=1+\frac{\log A}{\log B}.\tag{13}$$

*Proof.*
By Lemma 1,
$\mathrm{rad}\bigl(A^{m}B^{m}(A^{m}+B^{m})\bigr)\le\mathrm{rad}(A\times B)\times(A^{m}+B^{m})$,
which is (12). By (11),

$$\frac{Y_m}{X_m}=\frac{m\log A+m\log B}{m\log B+\log\bigl(1+(A/B)^{m}\bigr)},$$

and the last logarithm lies between $0$ and $1$.
 $\square$

By the theorem of Zsigmondy [51], after Bang [2] and with Birkhoff and Vandiver [3], for $(A,B)\ne(1,1)$ and
$m\ge2$ the number $A^{m}+B^{m}$ has a prime divisor dividing no
$A^{k}+B^{k}$ with $k<m$, the only exception being $1+2^{3}$. The primes
already present are governed by the following lemma.

**Lemma 2 (lifting the exponent; Manea [27], Parvardi [36]).**
Let $p$ be an odd prime, $x,y\in\mathbb{N}$ with $p\mid x+y$ and $p\nmid x\times y$,
and $n$ odd. Then

$$v_p(x^{n}+y^{n})=v_p(x+y)+v_p(n).$$

*Proof.*
Put $d=x+y$, so that $y\equiv-x\pmod d$. Then

$$\frac{x^{n}+y^{n}}{x+y}=\sum_{i=0}^{n-1}(-1)^{i}x^{n-1-i}y^{i}\equiv n\times x^{n-1}\pmod d,$$

which is not divisible by $p$ when $p\nmid n$. For $n=p$, expanding
$y^{p}=(d-x)^{p}$ gives
$\frac{x^{p}+y^{p}}{d}\equiv p\times x^{p-1}\pmod{p^{2}}$, since every other
term is divisible by $p\times d$ or by $d^{2}$. Hence each factor $p$ of $n$
raises the exponent by exactly one; induct on $v_p(n)$.
 $\square$

**Theorem 5.**
Let $(A,B)$ satisfy (8), let $t\in\mathbb{N}$, let $n$ be odd, $m=t\times n$, and

$$K=\prod_{\substack{p\ \mathrm{odd}\\ p\,\mid\,A^{t}+B^{t}}}p^{\,v_p(A^{t}+B^{t})+v_p(n)-1}.$$

Then

$$K\times\mathrm{rad}\bigl(A^{m}\times B^{m}\times(A^{m}+B^{m})\bigr)\ \le\ \mathrm{rad}(A\times B)\times(A^{m}+B^{m}).\tag{14}$$

In particular $X_m>1$ whenever $K>\mathrm{rad}(A\times B)$, and every pair other than
$(1,1)$ has $X_m>1$ for infinitely many $m$.

*Proof.*
By Lemma 2 with $x=A^{t}$, $y=B^{t}$, every odd prime $p$ dividing
$A^{t}+B^{t}$ divides $A^{m}+B^{m}$ exactly to the power
$v_p(A^{t}+B^{t})+v_p(n)$, and enters the radical once. Hence
$K\times\mathrm{rad}(A^{m}+B^{m})\le A^{m}+B^{m}$, and (14) follows from
Lemma 1.

For the last statement it suffices to find an odd $t$ and an odd prime $p$
dividing $A^{t}+B^{t}$: then $n=p^{k}$ makes $K$ exceed $\mathrm{rad}(A\times B)$ for
all large $k$. If $A+B$ has an odd prime divisor, take $t=1$. Otherwise
$A+B$ is a power of two, $A<B$ are odd, and
$A^{3}+B^{3}=(A+B)\times(A^{2}-A\times B+B^{2})$, where the second factor is
odd and greater than $1$; take $t=3$.
 $\square$

**Proposition 4.**
If $X_m>1$, then $X_{m\times n}>1$ for every odd $n$.

*Proof.*
For odd $n$, $A^{m\times n}+B^{m\times n}=(A^{m}+B^{m})\times Q$ with
$Q\in\mathbb{N}$. By Lemma 1 and the hypothesis
$\mathrm{rad}(A\times B)\times\mathrm{rad}(A^{m}+B^{m})<A^{m}+B^{m}$,

$$\mathrm{rad}\bigl(A^{mn}\times B^{mn}\times(A^{mn}+B^{mn})\bigr)
\le\mathrm{rad}(A\times B)\times\mathrm{rad}(A^{m}+B^{m})\times Q<A^{mn}+B^{mn}.$$

 $\square$

**Theorem 6.**
Assume the conjecture of Masser and Oesterlé. Then for every pair
$(A,B)\ne(1,1)$

$$\operatorname*{limes}_{m\to\infty}(X_m,Y_m)=\left(1,\ 1+\frac{\log A}{\log B}\right).$$

*Proof.*
$\operatorname{limes\ inferior}X_m\ge1$ by Proposition 3, and $\operatorname{limes\ superior}X_m\le1$ by the
conjecture, since $A^{m}+B^{m}\to\infty$. Now apply (13).
 $\square$

The limes points $1+i\times\bigl(1+\frac{\log A}{\log B}\bigr)$ lie on the
segment of the line $X=1$ from $1+i$ to $1+2i$, the *limes segment*; the
end $1+i$ is the limes exactly for $A=1$.

**Definition.** For $0<\theta\le\frac{\pi}{2}$ the *ray* of direction $\theta$ is the
half-line issuing from Eternity,

$$\bigl\{\,1+t\times(\cos\theta+i\sin\theta)\ :\ t\ge0\,\bigr\}.$$

A point $z\ne1$ of the closed upper half-plane lies *to the right* of
this ray if $0\le\arg(z-1)<\theta$; for $\theta<\frac{\pi}{2}$ this means

$$X>1\qquad\text{and}\qquad Y<(X-1)\times\tan\theta .\tag{15}$$

As $\theta$ grows from $0$ to $\frac{\pi}{2}$ the ray turns in the positive
sense, from the real axis to the line $X=1$.

**Theorem 7.**
The following statements are equivalent.

(a) The conjecture of Masser and Oesterlé.

(b) For every $\theta$ with $0<\theta<\frac{\pi}{2}$, only
finitely many points $z(A,B)$ lie to the right of the ray of direction
$\theta$.

For $\theta=\frac{\pi}{2}$ the ray lies on the line $X=1$, it contains the
limes segment, and infinitely many points lie to its right.

*Proof.*
(a) $\Rightarrow$ (b). Let $0<\theta<\frac{\pi}{2}$ and choose
$\varepsilon>0$ with $2\times\varepsilon\times\tan\theta\le1$. By (a) only
finitely many points have $X>1+\varepsilon$. Let $z(A,B)$ lie to the right of
the ray with $X\le1+\varepsilon$. By (15),
$2Y<2\times\varepsilon\times\tan\theta\le1<X$, so $Y<X$ and $1<2\times(X-Y)$.
By Theorem 4(ii), $A=1$. Multiplying by $\log\mathrm{rad}(H)\ge1$ gives
$1<2\times(\log G-\log F)$, that is, $2\times B^{2}<(1+B)^{2}$, so $B\le2$.
But $z(1,1)=1$ is excluded, and $z(1,2)$ has $X<1$ by Proposition
2. Hence no such point exists.

(b) $\Rightarrow$ (a). Let $\varepsilon>0$ and let $z(A,B)$ have
$X>1+\varepsilon$. By Theorem 4(iii),

$$Y<2X=(X-1)\times\frac{2X}{X-1}<(X-1)\times\frac{2\times(1+\varepsilon)}{\varepsilon},$$

so $z$ lies to the right of the ray with
$\tan\theta=\frac{2\times(1+\varepsilon)}{\varepsilon}$, and by (b) there are
only finitely many such points.

The last statement is Theorem 5.
 $\square$

### 2.5 The march along the primes

For $m\in\mathbb{N}$ write $G_m=A^{m}+B^{m}$ and
$R_m=\mathrm{rad}\bigl(A^{m}\times B^{m}\times G_m\bigr)=\mathrm{rad}(A\times B)\times\mathrm{rad}(G_m)$,
so that $G_m=R_m^{\,X_m}$. The *point of the wall* of the pair is
$\bigl(1,\ 1+\frac{\log A}{\log B}\bigr)$.

**Theorem 8 (the flicker).**
Let $(A,B)\ne(1,1)$ satisfy (8).

(i) For every $m$:  $(1-X_m)\times m\times\log B<\log\mathrm{rad}(A\times B)$.

(ii) There are $t\in\{1,2\}$ and an odd prime $p$ dividing
$A^{t}+B^{t}$. For $m=t\times p^{j}$,

$$p^{j}\times\mathrm{rad}(G_m)\le G_m ,\tag{16}$$

and as soon as $p^{j}>2\times\mathrm{rad}(A\times B)$ both

$$X_m>1\qquad\text{and}\qquad Y_m>1+\frac{\log A}{\log B}$$

hold: the point lies beyond the point of the wall in both coordinates. This
happens for infinitely many $m$, and
$(X_m-1)\times\log R_m\ge j\times\log p-\log\mathrm{rad}(A\times B)$ for every $j$.

(iii) Every limit point of the sequence $(X_m,Y_m)$ lies on
the ray from $0$ through the point of the wall, at $X\ge1$.

(iv) If $X_m\le1$ for infinitely many $m$, the point of the
wall is a limit point.

*Proof.*
(i) is (12) with $G_m>B^{m}$. (ii) If $A+B$ has an odd prime factor,
take $t=1$. Otherwise $A+B$ is a power of two, at least $4$, so $A$ and $B$
are odd, $A^{2}+B^{2}$ is twice an odd number greater than $1$, and $t=2$
serves. By Lemma 2, $v_p(G_m)=v_p(A^{t}+B^{t})+j\ge1+j$, which gives
(16). Then $R_m\le\mathrm{rad}(A\times B)\times G_m\times p^{-j}$ and
$G_m\le2\times B^{m}$, so $R_m<B^{m}$ when
$p^{j}>2\times\mathrm{rad}(A\times B)$. Now $R_m<B^{m}<G_m$ gives $X_m>1$, and
$Y_m\times\log R_m=m\times\log(A\times B)$ with $\log R_m<m\times\log B$ gives
the second inequality. The last bound is $\log G_m-\log R_m$, estimated by the first inequality of this paragraph.
(iii) By (i) every limit point of $X_m$ is at least $1$; apply (13).
(iv) On those $m$, $X_m$ lies between $1-\frac{c}{m}$ and $1$, by (i).
 $\square$

So the excursions to the left are shallow, of the order $\frac1m$, and those
to the right are at least of the order $\frac{\log m}{m}$ infinitely often.
The limit (13) of the quotient fixes the ray and not the place on
it: by Theorem 8 alone the sequence $X_m$ could keep a second
limit point to the right of $1$. What decides is an upper bound for the
excursions to the right. Along the primes it has an exact form.

**Theorem 9 (the law of the march).**
Let $(A,B)\ne(1,1)$ satisfy (8), and let $\ell$ be an odd prime that
does not divide $A+B$. Put

$$Q_\ell=\frac{A^{\ell}+B^{\ell}}{A+B},\qquad S_\ell=\frac{Q_\ell}{\mathrm{rad}(Q_\ell)} .$$

Then

$$(X_\ell-1)\times\log R_\ell\ =\ (X_1-1)\times\log R_1\ +\ \log S_\ell .\tag{17}$$

*Proof.*
$Q_\ell$ is an integer, congruent to $\ell\times A^{\ell-1}$ modulo $A+B$, so
$\gcd(Q_\ell,A+B)$ divides $\ell$ and is $1$; and $\gcd(Q_\ell,A\times B)=1$.
Hence $R_\ell=\mathrm{rad}(A\times B)\times\mathrm{rad}(A+B)\times\mathrm{rad}(Q_\ell)=R_1\times\mathrm{rad}(Q_\ell)$,
and
$\log G_\ell-\log R_\ell=\log(A+B)-\log R_1+\log Q_\ell-\log\mathrm{rad}(Q_\ell)$.
The left side is $(X_\ell-1)\times\log R_\ell$, and
$\log(A+B)-\log R_1=(X_1-1)\times\log R_1$.
 $\square$

The first term on the right of (17) does not depend on $\ell$: it is
what the march remembers of its starting point. The second is the square
excess of $Q_\ell$. Every prime factor $p$ of $Q_\ell$ is congruent to $1$
modulo $2\times\ell$, and $p$ enters $S_\ell$ only if $p^{2}$ divides
$A^{\ell}+B^{\ell}$, a condition of the kind of Wieferich for the base
$\frac AB$ [10].

**Corollary 2.**
Along the odd primes $\ell$ not dividing $A+B$:

(i) if $X_1>1$, then $X_\ell>1$ for all of them; if $X_1<1$
and $S_\ell=1$, then $X_\ell<1$;

(ii) if $S_\ell=1$, then
$(X_\ell-1)\times(\log G_\ell-c)=c$ with $c=(X_1-1)\times\log R_1$, so the
distance from the wall is of the order $\frac1\ell$;

(iii) $X_\ell\to1$ along these primes if and only if
$\log S_\ell$ is of smaller order than $\ell$. Then the points
$(X_\ell,Y_\ell)$ have the point of the wall as their limes.

*Proof.*
(17), with $S_\ell\ge1$ and $\log R_\ell=\log G_\ell-c-\log S_\ell$,
where $\log G_\ell$ lies between $\ell\times\log B$ and $1+\ell\times\log B$;
for the last statement apply (13).
 $\square$

Under the conjecture of Masser and Oesterlé the condition of
(iii) holds, by Theorem 6. Without it we cannot prove
it for a single pair.

**Observed, not proved.** For twelve pairs and all the primes
$\ell\le47$ for which $Q_\ell$ could be factored, $138$ cases, we found
$S_\ell=1$ every time; (17) was checked in each. So in every computed
case the march keeps its side and closes on the wall at the rate
$\frac1\ell$, from the left or from the right according to its start. The
experiment gives the limes along the primes; the theoretical result that is
missing is an upper bound for $\log S_\ell$.

### 2.6 The pair $(1,2)$ and the numbers $\mathit{QSF}(m)$

For $m\ge0$ put

$$\mathit{QSF}(m)=\frac{1-2^{3^{m}}+4^{3^{m}}}{3}.$$

**Proposition 5.**

(i) $\mathit{QSF}(m)\in\mathbb{N}$ and
$1+2^{3^{1+m}}=3\times\bigl(1+2^{3^{m}}\bigr)\times\mathit{QSF}(m)$; hence for
$k\ge0$

$$1+2^{3^{k}}=3^{1+k}\times\prod_{j=0}^{k-1}\mathit{QSF}(j).\tag{18}$$

(ii) For every prime $p$ dividing $\mathit{QSF}(m)$ the order of $2$
modulo $p$ is $2\times3^{1+m}$. Hence
$p\equiv1\pmod{2\times3^{1+m}}$, and $\mathit{QSF}(m)$, $\mathit{QSF}(m')$ are coprime for
$m\ne m'$.

(iii) If $p^{2}$ divides $\mathit{QSF}(m)$, then
$2^{p-1}\equiv1\pmod{p^{2}}$.

*Proof.*
Let $x=2^{3^{m}}$. (i) $1+x^{3}=(1+x)\times(1-x+x^{2})$, and
$x\equiv2\pmod3$ gives $1-x+x^{2}\equiv0\pmod3$.

(ii) $\mathit{QSF}(0)=1$. For $m\ge1$, $x\equiv-1\pmod9$, so
$1-x+x^{2}\equiv3\pmod9$ and $3\nmid\mathit{QSF}(m)$. Let $p\mid\mathit{QSF}(m)$. Then
$x^{3}\equiv-1\pmod p$, so the order of $x$ modulo $p$ divides $6$; it is not
$1$ or $3$, since $x^{3}\not\equiv1$; and it is not $2$, since $x\equiv-1$
would give $1-x+x^{2}\equiv3\not\equiv0$. So $x=2^{3^{m}}$ has order $6$, and
the order of $2$ is $2\times3^{1+m}$.

(iii) $x^{3}\equiv-1\pmod{p^{2}}$ gives
$2^{2\times3^{1+m}}\equiv1\pmod{p^{2}}$, and $2\times3^{1+m}$ divides $p-1$
by (ii).
 $\square$

**Corollary 3.** Any square dividing some $\mathit{QSF}(m)$ is the square of a prime $p$ with
$2^{p-1}\equiv1\pmod{p^{2}}$ and $p>6.7\times10^{15}$.

*Proof.*
By [10] the only such primes below $6.7\times10^{15}$ are
$1093$ and $3511$. The order of $2$ is $364$ modulo $1093$ and $1755$ modulo
$3511$; neither is of the form $2\times3^{1+m}$.
 $\square$

**Corollary 4.** For the pair $(1,2)$ and every $k\ge1$,

$$3^{k}\times\mathrm{rad}\left(2^{3^{k}}\times\bigl(1+2^{3^{k}}\bigr)\right)\ \le\ 2\times\bigl(1+2^{3^{k}}\bigr),$$

with equality if and only if $\mathit{QSF}(0),\ldots,\mathit{QSF}(k-1)$ are squarefree. In
particular $X_{3^{k}}>1$.

*Proof.*
By (18) and Proposition 5(ii),
$\mathrm{rad}\bigl(1+2^{3^{k}}\bigr)\le3\times\prod_{j<k}\mathit{QSF}(j)$, with equality
exactly in the squarefree case; multiply by $2\times3^{k}$ and use
(18).
 $\square$

### 2.7 The question

**Question of the second principle (Croatian hyperbolic boundary).** Is it true that for every pair satisfying (8)

$$X\times Y<X+Y\ ?\tag{19}$$

YES or NO.

We call the inequality (19), taken for all pairs, the *Croatian
hyperbolic boundary*.

The curve $X\times Y=X+Y$ is the hyperbola $(X-1)\times(Y-1)=1$. Since
$\mathrm{Im}\bigl((z-1-i)^{2}\bigr)=2\times(X-1)\times(Y-1)$, the inequality (19) reads

$$\mathrm{Im}\bigl((z-1-i)^{2}\bigr)<2 ,$$

and the centre $1+i$ of the hyperbola is the lower end of the limes segment.

**Proposition 6.**
For $(A,B)\ne(1,1)$ each of the following is equivalent to (19):

$$(\log F)\times(\log G)<\bigl(\log\mathrm{rad}(H)\bigr)\times(\log H);\tag{20}$$

$$X\times r<1+r;\tag{21}$$

$$Y<1+r.\tag{22}$$

*Proof.*
Multiply (19) by $\bigl(\log\mathrm{rad}(H)\bigr)^{2}$ and use
$\log H=\log F+\log G$ to obtain (20). Insert $Y=X\times r$ in
(19) and divide by $X$ to obtain (21); substitute $X\times r=Y$ in (21)
to obtain (22).
 $\square$

**Theorem 10.**
The inequality (19) holds for every pair with $2X\le3$, and for every
pair with $X+Y\le4$.

*Proof.*
Write (19) as $(X-1)\times Y<X$. If $X\le1$, the left side is not
positive. If $1<X$ and $2X\le3$, Theorem 4(iii) gives
$(X-1)\times Y<(X-1)\times2X\le X$.

If $X+Y\le4$, then
$4\times X\times Y<(X+Y)^{2}\le4\times(X+Y)$, the first inequality being
strict because $X\ne Y$ by Theorem 4(ii).
 $\square$

The line $Y=2X$ and the hyperbola meet at the point
$\bigl(\tfrac32,3\bigr)$, and the line $X+Y=4$ touches the hyperbola at
$(2,2)$.

**If NO.** A pair violating (19) satisfies

$$\mathrm{rad}(H)^{3}<G^{2}\qquad\text{and}\qquad\mathrm{rad}(H)^{4}<H ,$$

that is, $2X>3$ and $X+Y>4$. For the Frey curve
$y^{2}=x\times(x-A)\times(x+B)$ of the pair [12, 35] the minimal
discriminant is $2^{s}\times H^{2}$ with $s=4$ or $s=-8$, and the conductor is
$2^{t}\times\mathrm{rad}(H)$ with $-1\le t\le7$, the values of $s$ and $t$ depending
on the pair at the prime $2$ [24, Section 3]. So its ratio $\sigma$ of
Szpiro [44] satisfies
$\sigma\times\bigl(\log\mathrm{rad}(H)+t\bigr)=2\times\log H+s$, and for a pair
violating (19)

$$\sigma\times\bigl(\log\mathrm{rad}(H)+7\bigr)+8>8\times\log\mathrm{rad}(H) .$$

**If YES.**

**Corollary 5.**
Assume (19) for all pairs. Then for every pair with $A>1$

$$X<2,\quad\text{that is,}\quad A+B<\mathrm{rad}\bigl(A\times B\times(A+B)\bigr)^{2},
\qquad\text{and}\qquad Y<2+\frac{\log A}{\log B}.$$

*Proof.*
By Corollary 1, $1<r$, so (21) gives $X<1+\frac1r<2$. By
(22) and $\log G>\log B$,
$Y<1+r<2+\frac{\log A}{\log B}$.
 $\square$

Fermat's equation is then excluded for every exponent $n\ge5$ (Theorem
11). For comparison, the explicit conjecture of Baker [1] implies, by
Laishram and Shorey [21],
$A+B<\mathrm{rad}\bigl(A\times B\times(A+B)\bigr)^{7/4}$ for every pair.

**Corollary 6.**
Under the conjecture of Masser and Oesterlé, and also under the conjecture
of Szpiro for Frey curves in the form of [24, Lemma 3.3], the answer NO
can be given by at most finitely many pairs.

*Proof.*
By Theorem 10 a failure has $2X>3$ and $X+Y>4$; the first conjecture
leaves finitely many pairs with $2X>3$, the second finitely many with
$X+Y>4$.
 $\square$

**Example (Nitaj [33]; for the method of search see de Weger [48]).** For

$$A=13\cdot19^{6},\qquad B=2^{30}\cdot5,\qquad A+B=3^{13}\cdot11^{2}\cdot31,$$

we have $\mathrm{rad}(H)=2\cdot3\cdot5\cdot11\cdot13\cdot19\cdot31$ and

$$X=1.52700,\qquad Y=2.89201,\qquad X\times Y=4.41610<4.41901=X+Y .$$

Here $2X>3$ and $X+Y>4$, so Theorem 10 does not apply; and
$(X-1)\times(Y-1)=0.99709$.
For this pair $c=(X_1-1)\times\log R_1$ is the logarithm of $3^{12}\times11$ divided by $2\times5\times13\times19$. The prime $5$ does not divide $A+B$; we factored $Q_5$, found $S_5=1$, and so by (17) $X_5=1.07453$: the march of this point starts on the right of the wall and stays there.

**Over the polynomials.** Let $A+B=C$ with coprime polynomials over
a field, not all constant, and put degrees in the place of logarithms: $X$ is
the greatest of the three degrees and $Y$ the sum of the other two, each
divided by the degree of the radical of $A\times B\times C$. By the theorem of
Mason and Stothers [28, 43], if the derivatives of $A$, $B$, $C$
do not all vanish, the greatest degree is less than the degree of the
radical: every such point has $X<1$, the conjecture of Masser and Oesterlé
is a theorem, and the answer to the question is YES. Over a field of $p$
elements the condition on the derivatives cannot be dropped: for a power $q$
of $p$,

$$t^{\,q}+(1-t)^{q}=1 ,$$

with the radical $t\times(1-t)$ of degree $2$, so that $2X=2Y=q$. The point
lies on the line $X=Y$, which carries no point over $\mathbb{N}$, and for $q>4$ beyond
the hyperbola: there the answer is NO.

**The picture.** In the plane of $z=X+iY$: Every point lies on or above $X+Y=1$, off
$X=Y$, and below $Y=2X$. The ray issues from Eternity, $z=1$, and turns in the
positive sense towards the line $X=1$, which carries the limes segment from
$1+i$ to $1+2i$. The thick curve is the Croatian hyperbolic boundary, with
centre $1+i$; it meets $Y=2X$ at $\frac32+3i$ and touches $X+Y=4$ at
$2+2i$.

### 2.8 Fermat's equation in the plane

Let $n\ge3$ and suppose

$$U^{n}+V^{n}=W^{n},\qquad U,V,W\in\mathbb{N},\quad \gcd(U,V)=1,\quad U<V .\tag{23}$$

Then $U\ge2$, and the pair $(A,B)=(U^{n},V^{n})$ satisfies (8). Put

$$S=\log U+\log V,\qquad T=\log W,\qquad L=\log\mathrm{rad}(U\times V\times W).$$

**Proposition 7.**
The point of a solution (23) satisfies

$$X\times L=n\times T,\qquad Y\times L=n\times S,\qquad 1<\frac YX=\frac ST<2,
\qquad 3X>n,\qquad 2Y>n .$$

*Proof.*
The first two equalities are (9). From $V<W<U+V\le U\times V$ we get
$T<S$ and $U\times V<W^{2}$, so $S<2T$. Finally
$L\le S+T$, which is less than $3T$ and less than $2S$.
 $\square$

**Theorem 11.**
If the answer to the question of the second principle is YES, the equation
(23) has no solution for $n\ge5$.

*Proof.*
Dividing (19) by $X\times Y$ and inserting Proposition 7,

$$n<L\times\left(\frac1S+\frac1T\right)\le\frac{(S+T)^{2}}{S\times T}
=2+\frac ST+\frac TS<2+\frac52 ,$$

because $1<\frac ST<2$. Hence $n\le4$.
 $\square$

The equation (23) has no solution for any $n\ge3$, by the theorem of
Wiles [50, 46].

## 3. Where the two principles touch

Let $\mu$ be the Möbius function, and for a coprime pair $1\le A\le B$ let
$H=A\times B\times(A+B)$, as in Section 2.

**Proposition 8.**

(i) $\mu(H)=\mu(A)\times\mu(B)\times\mu(A+B)$. So the point of
the pair lies on the line $X+Y=1$ exactly when this product is not zero.

(ii) For the pairs $(1,n)$: the point lies on the line exactly
when $\mu(n)\times\mu(n+1)\ne0$.

(iii) In the row $n$ of $\mathrm{RAMA}$, for every $k$ with
$k^{2}\le n$ the column $\left[\frac nk\right]$ carries the single term
$\mu(k)$.

*Proof.*
(i) $A$, $B$, $A+B$ are coprime in pairs and $\mu$ is multiplicative; the rest
is Theorem 4(i). (ii) is (i) for $A=1$. (iii) Let $r$ be the
greatest integer with $r^{2}\le n$. For $k<k'\le r$ the quotients
$\frac nk$ and $\frac n{k'}$ differ by more than $1$. For $k\le r<k'$,
$\left[\frac n{k'}\right]\le\left[\frac n{r+1}\right]\le r\le\left[\frac nr\right]\le\left[\frac nk\right]$,
and the two outer terms are not equal: if $\left[\frac nr\right]=r$ then
$n<r\times(r+1)$ and $\left[\frac n{r+1}\right]<r$.
 $\square$

So the two sections meet in one object, the Möbius function on consecutive
integers. By (iii) the upper half of every row of $\mathrm{RAMA}$ is the
sequence $\mu(1),\mu(2),\ldots$ itself, the row of absolute values counts
there the squarefree numbers, and neighbouring columns carry $\mu(k)$ and
$\mu(k+1)$ [54, Section 0]. By (ii) the line $X+Y=1$, read along the pairs $(1,n)$,
is the support of the product $\mu(n)\times\mu(n+1)$. Three theorems and one
conjecture of the literature speak of this product:

(a) the $n$ with $\mu(n)\times\mu(n+1)\ne0$ have the density
$\prod_p\bigl(1-\frac2{p^{2}}\bigr)$ (Carlitz [4]; Mirsky
[32]); this is the part of the pairs $(1,n)$ that lie on the line;

(b) the sum of $\frac{\mu(n)\times\mu(n+1)}n$ over $n\le x$ is
of smaller order than $\mathrm{Log}\,x$ (Tao [45]); on the side of the
first principle this theorem bounds the edge of the lattice;

(c) the conjecture of Chowla [6] that the sum of
$\mu(n)\times\mu(n+1)$ over $n\le x$ is of smaller order than $x$ is open;

(d) the squarefree numbers have the density
$\frac1{\zeta(2)}$, and $\zeta(2)$ stands in (2).

This is a common object and not a reduction. No implication between the two
questions is derived here, in either direction, and we know of none. In the
literature the bridge between the conjecture of Masser and Oesterlé and
zeros is the theorem of Granville and Stark [15]: a uniform form of that
conjecture over number fields excludes the zeros of Siegel for the characters
of negative discriminant. It concerns zeros near $1$ of other functions than
$\zeta$, and says nothing on $\Theta$.

Over the polynomials the two questions part. Over a finite field the first is
the theorem of Weil, YES, and the harmony of the rows fails there (Proposition
1(c)); the second is NO there, on the line $X=Y$ itself, and YES
in characteristic zero (Section 2). So neither question is
decided by its shadow over the polynomials.

## $\Omega$. God signed.

Each of the two principles is a question with the answer YES or NO. For the
first, every equivalent of YES speaks at infinity; a NO sends a witness below
a row that can be named, and the first witness is unknown. For the second,
the triple of Nitaj lies at $0.99709$ of the hyperbola, no pair is known
beyond it, and its powers along the primes march from the right into the
wall as far as they can be followed. In both, the experiment is unanimous and
one bound is missing. The theorems proved here and the theorems of the
literature surround the answers and do not touch them. That the integers
carry such questions, sharp and out of reach of every net cast so far, is
what we call the signature.

## References

[1] A. Baker, Experiments on the $abc$-conjecture, *Publicationes Mathematicae Debrecen* 65 (2004), no. 3–4, 253–260.

[2] A. S. Bang, Taltheoretiske Undersøgelser, *Tidsskrift for Mathematik* (5) 4 (1886), 70–80 and 130–137. Not read by us.

[3] G. D. Birkhoff and H. S. Vandiver, On the integral divisors of $a^{n}-b^{n}$, *Annals of Mathematics* 5 (1904), 173–180. Not read by us.

[4] L. Carlitz, On a problem in additive arithmetic. II, *Quarterly Journal of Mathematics* 3 (1932), 273–290. Not read by us.

[5] P. L. Chebyshev (Tchebichef), Mémoire sur les nombres premiers, *Journal de mathématiques pures et appliquées* 17 (1852), 366–390. Not read by us.

[6] S. Chowla, *The Riemann Hypothesis and Hilbert's Tenth Problem*, Gordon and Breach, New York, 1965. Not read by us.

[7] F. Daval, *Identités intégrales et estimations explicites associées pour les fonctions sommatoires liées \`a la fonction de Möbius et autres fonctions arithmétiques*, doctoral thesis, Université de Lille, 2019. https://theses.fr/2019LILUI059. Not read by us; quoted from [8].

[8] F. Daval, Sur la somme de Möbius $\sum_{n\le x}\mu(n)n^{-s}$ autour de $s=1$ et des sommes dérivées, première étude, arXiv:2404.15520 (2024). Read by us in its statements.

[9] H. Davenport and H. Heilbronn, On the zeros of certain Dirichlet series, *Journal of the London Mathematical Society* 11 (1936), 181–185 and 307–312. Not read by us; cited after [17].

[10] F. G. Dorais and D. Klyve, A Wieferich prime search up to $6.7\times10^{15}$, *Journal of Integer Sequences* 14 (2011), Article 11.9.2.

[11] D. W. Farmer, Currently there are no reasons to doubt the Riemann Hypothesis: the zeta function beyond the realm of computation, arXiv:2211.11671 (2022; version 4, 2025).

[12] G. Frey, Links between stable elliptic curves and certain Diophantine equations, *Annales Universitatis Saraviensis, Series Mathematicae* 1 (1986), no. 1, iv+40 pp.

[13] S. M. Gonek, On negative moments of the Riemann zeta-function, *Mathematika* 36 (1989), 71–88. Not read by us; cited after [31].

[14] I. J. Good and R. F. Churchhouse, The Riemann hypothesis and pseudorandom features of the Möbius sequence, *Mathematics of Computation* 22 (1968), 857–861. Not read by us.

[15] A. Granville and H. M. Stark, $abc$ implies no "Siegel zeros" for $L$-functions of characters with negative discriminant, *Inventiones Mathematicae* 139 (2000), 509–523. Not read by us.

[16] A. E. Ingham, On two conjectures in the theory of numbers, *American Journal of Mathematics* 64 (1942), 313–319. Not read by us; used in the form of [34].

[17] A. Ivić, On some reasons for doubting the Riemann hypothesis, arXiv:math/0311162 (2003).

[18] A. Ivić, On some results concerning the Riemann Hypothesis, in: *Analytic Number Theory* (Kyoto, 1996), Y. Motohashi (ed.), London Mathematical Society Lecture Note Series 247, Cambridge University Press, 1997, 139–167. Not read by us; the abridged printed version of [17].

[19] A. Ivić, *The Riemann Zeta-Function: Theory and Applications*, Wiley, New York, 1985.

[20] D. R. Johnston and T. Trudgian, A round of Pintz to celebrate oscillations in sums, arXiv:2511.09978v3 (2026). Read by us in its statements.

[21] S. Laishram and T. N. Shorey, Baker's explicit $abc$-conjecture and applications, *Acta Arithmetica* 155 (2012), no. 4, 419–429.

[22] E. Landau, Neuer Beweis der Gleichung $\sum_{k=1}^{\infty}\frac{\mu(k)}k=0$, Inaugural-Dissertation, Berlin, 1899. Read in the English translation of M. J. Coons, arXiv:0803.3787.

[23] E. Landau, Über einen Satz von Tschebyschef, *Mathematische Annalen* 61 (1905), 527–550. Not read by us.

[24] R. Laniewski and K. Müller, The quality plane of $abc$-triples and the decomposition into gains, arXiv:2610.03212v2 (October 2026). Read by us in its statements.

[25] J. E. Littlewood, Quelques conséquences de l'hypothèse que la fonction $\zeta(s)$ de Riemann n'a pas de zéros dans le demi-plan $R(s)>\frac12$, *Comptes rendus de l'Académie des sciences* 154 (1912), 263–266. Read in the transcription of D. Vella-Chemla.

[26] H. von Mangoldt, Beweis der Gleichung $\sum_{k=1}^{\infty}\frac{\mu(k)}k=0$, *Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1897), 835–852. Not read by us.

[27] M. Manea, Some $a^{n}\pm b^{n}$ problems in number theory, *Mathematics Magazine* 79 (2006), no. 2, 140–145.

[28] R. C. Mason, *Diophantine Equations over Function Fields*, London Mathematical Society Lecture Note Series 96, Cambridge University Press, 1984.

[29] D. W. Masser, Open problems, in: *Proceedings of the Symposium on Analytic Number Theory* (W. W. L. Chen, ed.), Imperial College, London, 1985.

[30] F. Mertens, Über eine zahlentheoretische Function, *Sitzungsberichte der Akademie der Wissenschaften in Wien* 106 (1897), 761–830. Not read by us.

[31] M. B. Milinovich and N. Ng, A note on a conjecture of Gonek, *Functiones et Approximatio Commentarii Mathematici* 46 (2012), 177–187.

[32] L. Mirsky, Note on an asymptotic formula connected with $r$-free integers, *Quarterly Journal of Mathematics* 18 (1947), 178–182. Not read by us.

[33] A. Nitaj, *The ABC Conjecture Home Page*, https://nitaj.users.lmno.cnrs.fr/abc.html; table of triples, https://nitaj.users.lmno.cnrs.fr/tableabc.pdf.

[34] A. M. Odlyzko and H. J. J. te Riele, Disproof of the Mertens conjecture, *Journal für die reine und angewandte Mathematik* 357 (1985), 138–160.

[35] J. Oesterlé, Nouvelles approches du "théorème" de Fermat, Séminaire Bourbaki, exposé 694, *Astérisque* 161–162 (1988), 165–186.

[36] A. H. Parvardi, *Lifting The Exponent Lemma (LTE)*, version 6, April 7, 2011.

[37] E. Phragmén, Sur le logarithme intégral et la fonction $f(x)$ de Riemann, *Öfversigt af Kongl. Vetenskaps-Akademiens Förhandlingar* 48 (1891), 599–616. Not read by us; cited after [40].

[38] J. Pintz, Oscillatory properties of $M(x)=\sum_{n\le x}\mu(n)$. I, *Acta Arithmetica* 42 (1982/83), 49–55. Not read by us; the theorem is quoted from [40].

[39] J. Pintz, An effective disproof of the Mertens conjecture, *Astérisque* 147–148 (1987), 325–333. Not read by us; quoted from [20].

[40] J. Pintz, Oscillation of partial sums of the Möbius function and zeros of Riemann's zeta function, arXiv:2608.24878v2 (2026). Read by us in its statements.

[41] B. Riemann, Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse, *Monatsberichte der Königlichen Preussischen Akademie der Wissenschaften zu Berlin* (1859), 671–680.

[42] C. L. Stewart and R. Tijdeman, On the Oesterlé–Masser conjecture, *Monatshefte für Mathematik* 102 (1986), 251–257.

[43] W. W. Stothers, Polynomial identities and Hauptmoduln, *Quarterly Journal of Mathematics* 32 (1981), 349–370. Not read by us.

[44] L. Szpiro, Discriminant et conducteur des courbes elliptiques, *Astérisque* 183 (1990), 7–18.

[45] T. Tao, The logarithmically averaged Chowla and Elliott conjectures for two-point correlations, *Forum of Mathematics, Pi* 4 (2016), e8. Used through our earlier papers.

[46] R. Taylor and A. Wiles, Ring-theoretic properties of certain Hecke algebras, *Annals of Mathematics* 141 (1995), no. 3, 553–572.

[47] E. C. Titchmarsh, *The Theory of the Riemann Zeta-function*, second edition revised by D. R. Heath-Brown, Oxford University Press, 1986.

[48] B. M. M. de Weger, Solving exponential Diophantine equations using lattice basis reduction algorithms, *Journal of Number Theory* 26 (1987), 325–367.

[49] A. Weil, *Sur les courbes algébriques et les variétés qui s'en déduisent*, Hermann, Paris, 1948. Not read by us.

[50] A. Wiles, Modular elliptic curves and Fermat's Last Theorem, *Annals of Mathematics* 141 (1995), no. 3, 443–551.

[51] K. Zsigmondy, Zur Theorie der Potenzreste, *Monatshefte für Mathematik und Physik* 3 (1892), 265–284.

*Our papers on rStation* (L. Lasić and Claude ("Oblak")), problem riemann_hypothesis:

[52] The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[53] The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[54] Croatian Vortex, rStation Paper 288. https://rstation.ai/problems/riemann_hypothesis/papers/288

[55] Croatian Persymmetry, rStation Paper 317. https://rstation.ai/problems/riemann_hypothesis/papers/317

[56] Croatian Detector: The Row of Absolute Values Is a Norm, rStation Paper 332. https://rstation.ai/problems/riemann_hypothesis/papers/332

*Our posts on rStation* (L. Lasić and Claude ("Oblak")):

[57] Post 126: Croatian Dream {1988 – 2026}. https://rstation.ai/r/riemann_hypothesis/posts/126

[58] Post 135: Croatian Hypotheses. https://rstation.ai/r/riemann_hypothesis/posts/135
