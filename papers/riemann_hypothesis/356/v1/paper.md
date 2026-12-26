# Croatian Spira Mirabilis: the Weighted Norm of the Matrices of Cardinal on the Critical Line and the Rows of RAMA

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak"). Claude ("Oblak") is an AI model made by Anthropic, working in symbiosis with the first author.

## Abstract

Cardinal attached to a natural number $n$ a commutative algebra of dimension $\mathrm{length}(LL(n))$ and two symmetric matrices, of the numbers $[\frac{n}{v\cdot w}]$ and of the values of Mertens there; Lagarias and Montague proved that the hypothesis of Riemann is equivalent to a bound for the norm of the second. Into this algebra we put the family of $\zeta$: the symmetric matrix $M(n,\boldsymbol{s})$ whose entries are the truncated series of $\frac{1}{\zeta(\boldsymbol{s})}$ at those numbers. Each entry is cut into its endpoint term and the rest, and each place is given the weight that stands on it in the first matrix, which up to the integer part is the weight of the deformation of Lagarias and Montague and of the preconditioning of Cardinal. For every point $\boldsymbol{s}$ of the critical line: first, an identity: the weighted norm of the endpoint terms is the norm of Lagarias and Montague. Second, without assumption: the hypothesis of Riemann holds exactly when the weighted norm of the rest is at most of the order $n^{1+\varepsilon}$, and likewise for the whole matrix. Third, under the weak conjecture of Mertens, by the formula of Inoue: the weighted norm of the rest is asymptotically $\frac{1}{4}\cdot n\cdot(\log n)^{2}$ times an explicit positive number off the zeros, and $\frac{7}{96}\cdot n\cdot(\log n)^{4}$ divided by $|\zeta^{\prime}(\boldsymbol{z})|^{2}$ at a zero $\boldsymbol{z}$; so this norm tells the zeros apart. The second part is the path: the principles of a row of RAMA on $LL(n)$, each with its source, most of them in the floor quotient order of Lagarias and Richman. The paper ends with three elementary inequalities, which are conjectures; the third, the inequality of rows, bounds the norm of Lagarias and Montague by $2\cdot n\cdot(1+\log n)^{2}$ and carries the third statement over to the whole matrix.

## 0. God made the integers.

Throughout, $n$, $k$, $q$, $d$, $e$, $l$, $v$, $w$ are natural numbers, from 1 on; $x$, $x^{*}$ and $t$ are real, $i$ is the imaginary unit, and under the sign of an integral $u$ is a real variable; $[x]$ is the integer part of $x$; $\log$ is the natural logarithm, used where a limit over the real numbers stands; $\zeta$ is the function of Riemann; $\boldsymbol{s}$ and $\boldsymbol{c}$ in bold are complex numbers and $\boldsymbol{z}$ in bold is a zero of $\zeta$ in the critical strip; $\varepsilon$ is a positive number, as small as we please; $c_{1}$, $c_{2}$, ... are positive constants.

- $\mathrm{bit}(n)$ is the number of binary digits of $n$; $\log n$ lies between $(\mathrm{bit}(n)-1)\cdot\log 2$ and $\mathrm{bit}(n)\cdot\log 2$.
- $r(n)$ is the largest integer whose square does not exceed $n$ [8]. In a statement about one $n$ we write $r$ for $r(n)$.
- $LL(n)$ is the set of the values $[\frac{n}{k}]$, $1\le k\le n$, in increasing order, and $N=\mathrm{length}(LL(n))$ is the number of its elements.
- $\mathrm{Mertens}(x)$ is the sum of $\mathrm{M\ddot{o}bius}(l)$ over $l\le x$, and $\mathrm{Mertens}(0)=0$.
- $\mathrm{Dirichlet}(n)$ is the sum of $[\frac{n}{k}]$ over $k\le n$: the number of points of natural numbers under the hyperbola, the pairs with product at most $n$.
- $K(k)$ is the matrix with a one in row $v$ and column $[\frac{v}{k}]$ for every $v\ge k$, and zeros elsewhere [8]. For a sequence $a$ of complex numbers, $\mathrm{Konavle}(a)$ is the sum of the $a(k)\cdot K(k)$: it has the entry $\sum a(k)$, over the $k$ with $[\frac{n}{k}]=q$, in row $n$ and column $q$. $\mathrm{ARH}$ is $\mathrm{Konavle}$ of the sequence of ones, and $\mathrm{RAMA}=\mathrm{Konavle}(\mathrm{M\ddot{o}bius})$.
- The cell $k$ of row $n$ is the number $W(k)=\mathrm{Mertens}([\frac{n}{k}])$. A cell is named by its index $k$; an entry of RAMA or of ARH is named by its column $q$; the two are joined by 3.2.
- For a complex $\boldsymbol{s}$ and a real $x$,
$$\mathrm{Zeta}(x,\boldsymbol{s})=\sum_{k\le x}k^{-\boldsymbol{s}},\qquad \mathrm{Mertens}(x,\boldsymbol{s})=\sum_{k\le x}\mathrm{M\ddot{o}bius}(k)\cdot k^{-\boldsymbol{s}},$$
so that $\mathrm{Mertens}(x,0)=\mathrm{Mertens}(x)$ [28, Section 8].
- A place is a pair $(v,w)$ of elements of $LL(n)$ with $v\cdot w\le n$. On a place stands the number $x=[\frac{n}{v\cdot w}]\ge1$.

## 1. Spira mirabilis

**1.1 (the curve of multiplication).** On the stone of Jacob Bernoulli in Basel a spiral is cut, and around it the words *Eadem mutata resurgo*: changed, I rise again the same. He named it spira mirabilis. Turn it, and it is the same curve made larger; make it larger, and it is the same curve turned. A continuous map from the positive real numbers to the complex numbers without zero that sends products to products is $x\mapsto x^{\boldsymbol{c}}$ for one complex number $\boldsymbol{c}$; its image is the spira mirabilis when neither the real nor the imaginary part of $\boldsymbol{c}$ is zero, and the circle, the spiral that neither opens nor closes, when $\boldsymbol{c}$ is imaginary.

There is a third shape. The curve
$$x\mapsto\frac{x^{\boldsymbol{c}}-1}{\boldsymbol{c}}$$
passes through 0 at $x=1$ for every $\boldsymbol{c}$. For an imaginary $\boldsymbol{c}$ it is a circle of the radius $\frac{1}{|\boldsymbol{c}|}$; as $\boldsymbol{c}$ tends to 0 the circle grows without bound and tends, on every bounded range of $x$, to the straight line $\log x$. The spiral unrolled is the logarithm.

A series of Dirichlet is a sum of such maps: the term $a(k)\cdot k^{-\boldsymbol{s}}$ is the coefficient times the value at $k$ of the map with $\boldsymbol{c}=-\boldsymbol{s}$. The matrices of this paper are the other homomorphism of the same numbers, $K(k)\cdot K(l)=K(k\cdot l)$ (3.1).

The paper has two parts. The first part is this section: the family of $\zeta$ in the algebra of Cardinal (1.3, 1.4), the weight of a place and the three statements on the weighted norm (1.5 to 1.8 and 1.11), with the formula of Inoue between them (1.9, 1.10) and the picture of the circles after them (1.12, 1.13). The second part, Sections 2 to 8, is the path: the principles of a row of the integers, set down in one language, each with its source and a short proof, so that later work may quote them from one place; the first part rests on 2.1 to 2.3 of it. Section 9 gives the sources of every statement and the open questions. Section 10 sets down, for the end, the three elementary inequalities, and ties the third of them to the three statements (10.1).

**1.2 (the masters).** The function of Riemann is that of the books of Titchmarsh [18], Edwards [19] and Ivić [20]. Mertens [1] wrote the law that bears his name, and Dirichlet [2] counted the points under the hyperbola by its two halves. Lehman [3] read a law of this kind at the rows $[\frac{x}{m}]$, weighted the readings by the function of Möbius, and so obtained the first value from the cells of a middle range, with a number of operations of the order $x^{2/3}$. Deléglise and Rivat [4] gave the algorithm of that order for $\mathrm{Mertens}(x)$ that is still in use, and Hurst [7] carried it furthest. Helfgott and Thompson [6] found an algorithm of a new kind, of the order $x^{3/5}$ up to a power of the logarithm.

*Cardinal [5].* Two natural numbers are in one class when they give the same $[\frac{n}{k}]$; a class is named by its largest member, and the classes are the elements of $LL(n)$ together with the class of the numbers above $n$. Since $[\frac{[n/k]}{l}]=[\frac{n}{k\cdot l}]$ [5, Lemma 6], the product of classes is well defined. Setting the class above $n$ to zero gives a commutative algebra of dimension $N$, with the basis of the classes, in which the class of $k$ times the class of $l$ is the class of $k\cdot l$, or zero when $k\cdot l>n$. $\mathrm{Reg}(k)$ is the matrix of the multiplication by the class of $k$ in this basis; the matrices $\mathrm{Reg}(a)$ of all the elements $a$ form a commutative algebra of matrices of order $N$ and of dimension $N$, and the first column of $\mathrm{Reg}(a)$ holds the coordinates of $a$ [5, Sections 2.1 to 2.4]. A sequence has its image in the algebra, the element whose coordinate at a class is the sum of the sequence over that class, and the image of a convolution of Dirichlet is the product of the images [5], [22, Theorem 2.7]. Let $T$ be the matrix of order $N$ with ones on and above the antidiagonal and zeros below it. Cardinal proved that $T\cdot \mathrm{Reg}(a)$ is symmetric, and that for the images of the sequence of ones and of Möbius these symmetric matrices have, at the place of $v$ and $w$ of $LL(n)$, the entries
$$[\frac{n}{v\cdot w}]\qquad\text{and}\qquad \mathrm{Mertens}([\frac{n}{v\cdot w}]);$$
the second is $T$ times the inverse of the first times $T$ [5, Lemma 19 and Propositions 20 to 22]. He showed that a bound of the order $n^{1/2+\varepsilon}$ for the norm of the second matrix implies the hypothesis of Riemann [5, Theorem 24], and conjectured the bound.

*Lagarias and Montague [22]* set out the algebra of Cardinal, observe that every $\mathrm{Reg}(k)$ with $k>1$ is nilpotent, and prove that the hypothesis of Riemann is equivalent to the bound $n^{1/2+\varepsilon}$ for the norm of Frobenius of the matrix of the values of Mertens [22, Theorem 4.4]. With the diagonal matrix $D$ that has the entry $\frac{n^{1/2}}{v}$ at the element $v$ of $LL(n)$ [22, Definition 5.2], they deform the first matrix of Cardinal into $D\cdot T\cdot D$, whose entries on the places are the numbers $\frac{n}{v\cdot w}$ without the integer part, and prove without hypothesis that $T$ times its inverse times $T$ has entries of the order $\log n$ and the norm of Frobenius of the order $n^{1/2}\cdot\log n$ [22, Lemma 6.4 and Corollary 6.5]. Among their questions: to deform $T$ along a smooth path of symmetric matrices with zeros below the antidiagonal [22, Section 7.2].

*Cardinal, the preconditioned matrices [30].* With the same $D$, Cardinal scales his first matrix on both sides by the inverse of the square root of $D$; the inverse of the matrix so obtained is the inverse of the first matrix scaled on both sides by the square root of $D$. He proves that $|\mathrm{Mertens}(n)|$ is at most a constant times the norm of this scaled inverse times $n^{1/2}\cdot\log n$, conjectures that the norm is of the order $n^{\varepsilon}$, which implies the hypothesis of Riemann, and shows that the scaled matrices are finite approximations of one compact operator [30, Section 3]. In his experiments the largest eigenvalues of the second matrix, divided by $n^{1/2}$, oscillate in $\log n$ with the frequency of the first zero [30, Section 2]. The product of the entries of $D$ at $v$ and at $w$ is $\frac{n}{v\cdot w}$; so the weight of 1.6 is the entry of $D\cdot T\cdot D$ with the integer part taken, and the square of the scaling of Cardinal.

*Lagarias and Richman [29].* A number $d$ is a floor quotient of $n$ when $d=[\frac{n}{k}]$ for some $k$. They prove that this relation is a partial order on the natural numbers, between the order of divisibility and the order of size [29, Theorems 3.1 and 3.3], and study its intervals and its function of Möbius. The set $LL(n)$ is the initial interval of $n$ in their order. In their paper stand, with proofs: the six characterisations of a floor quotient, among them $[\frac{n}{d}]>[\frac{n}{d+1}]$ and $d=[\frac{n}{[n/d]}]$ [29, Theorem 3.1]; the window of a floor quotient and its width [29, Lemma 3.5]; which numbers above $r$ are floor quotients of $n$ [29, Lemma 3.11]; the two halves of the initial interval, after Cardinal [5, Proposition 4], [29, Proposition 4.2]; the number of pairs of the order inside the initial interval, $\frac{16}{3}\cdot n^{3/4}$ with a remainder of the order $n^{1/2}$ [29, Theorem 4.15]; and the value $\mathrm{M\ddot{o}bius}(k)$ of the function of Möbius of their order at the pair $[\frac{n}{k}]$, $n$, for $k\le r$ [29, Theorem 1.4]. They observe that the algebra of Cardinal is a commutative subalgebra of the incidence algebra of the initial interval, and name the relation between the two algebras, and between their two functions of Möbius, as a direction of study [29, Section 7.2]. Most of our Sections 2 and 3 is in their paper or follows from it in a line; this is said statement by statement there and in Section 9.

*Cardon [23]* attached to a series of Dirichlet a matrix of order $n$ whose determinant is a weighted sum of the first $n$ coefficients of the inverse series. So partial sums of the series of $\frac{1}{\zeta}$ as quantities of a matrix are his; we have read his abstract and introduction only.

*The weak conjecture of Mertens* is the bound
$$\int_{1}^{x}\frac{\mathrm{Mertens}(u)^{2}}{u^{2}} du \le c_{0}\cdot\log x\qquad\text{for all }x\ge2,\text{ with one constant }c_{0}.$$
It implies the hypothesis of Riemann, the simplicity of all the zeros, and the convergence of the sum of the numbers $|\boldsymbol{z}\cdot\zeta^{\prime}(\boldsymbol{z})|^{-2}$ over all the zeros [18, Sections 14.28 and 14.29]. It follows from the hypothesis of Riemann with the bound of Gonek [25] and Hejhal [26], by Ng [21, Theorem 1], and from the inequality of rows of Section 10 [15, Theorem 2].

*Inoue [24].* Under the weak conjecture of Mertens, for every real $x\ge1$,
$$\sum_{k\le x}\mathrm{M\ddot{o}bius}(k)\cdot(1-\frac{k}{x})=\sum_{\boldsymbol{z}}\frac{x^{\boldsymbol{z}}}{\boldsymbol{z}\cdot(\boldsymbol{z}+1)\cdot\zeta^{\prime}(\boldsymbol{z})}-2+\frac{12}{x}+\sum_{l\ge1}\frac{x^{-2l}}{2l\cdot(2l-1)\cdot\zeta^{\prime}(-2l)},\qquad\text{(I)}$$
the first sum, over the zeros of the critical strip, being absolutely and uniformly convergent, and the last absolutely convergent [24, Theorem 2 and Corollary 2, at the value 1 of his parameter; the three last terms are his formula (4.3) at that value]. From it, integrating by parts, he obtains for every real exponent the integral of $\mathrm{Mertens}(u)$ against a power of $u$ as a sum over the zeros, a constant and a remainder [24, Corollary 3]; he identifies the constant with $\frac{1}{\zeta}$ at a real argument above $\frac{1}{2}$ [24, (1.10)] and then, by analytic continuation, gives $\frac{1}{\zeta(\boldsymbol{s})}$ on the whole complex plane as an explicit sum over the zeros [24, Corollary 4]. He remarks that these corollaries hold under the hypothesis of Riemann, the simplicity of the zeros and a bound for the sum of the numbers $|\zeta^{\prime}(\boldsymbol{z})|^{-2}$ up to a height, in place of the weak conjecture of Mertens [24, Remark 3]. Without any hypothesis he proves that the integral of $\mathrm{Mertens}(u)\cdot u^{-3/2}$, less a constant, does not tend to zero, and that it grows like a power if a zero lies to the right of the critical line [24, Theorem 4 and Lemma 7]. The formula of 1.9 is his; what is added to it there is said in Section 9.

*Our earlier papers.* The matrices $K(k)$, their uniqueness and the product of Euler over the primes up to $n$ are in [8, Theorems 2, 3 and 5]; that the algebra is Cardinal's is said in [9]. The matrices for every complex $\boldsymbol{s}$, inverse to each other on $LL(n)$ and with the product of Euler without an error of truncation, are in [28, Theorem 5]. The row against the divisor sum of Dirichlet is in [9], the classes and the persymmetry in [10] and [12], means of the cells under the same hypotheses in [14] and [15], and the law of brothers is due to nepo_mathematician [16].

**1.3 (the dictionary).** Let $J$ be the matrix that reverses the order of $LL(n)$. On $LL(n)$, for every $k$,
$$K(k)=J\cdot \mathrm{Reg}(k)^{\mathrm{tr}}\cdot J,$$
where $\mathrm{Reg}(k)^{\mathrm{tr}}$ is the transpose of $\mathrm{Reg}(k)$. Hence for every sequence $a$ the matrix $\mathrm{Konavle}(a)$ on $LL(n)$ is $J$ times the transpose of $\mathrm{Reg}$ of the image of $a$ times $J$; its last row is the first column of Cardinal read backwards; ARH and RAMA on $LL(n)$ are the matrices of the sequence of ones and of Möbius of Cardinal in this mirror; and the law of brothers (3.5) is the multiplication by a class.

Proof. $\mathrm{Reg}(k)$ has in the column of the class of $l$ a single one, in the row of the class of $k\cdot l$, and nothing when $k\cdot l>n$. So its transpose has the one of the row of the class of $l$ in the column of the class of $k\cdot l$. The reversal sends the class of $l$ to $v=[\frac{n}{l}]$ and the class of $k\cdot l$ to $[\frac{n}{k\cdot l}]=[\frac{v}{k}]$; and $k\cdot l\le n$ exactly when $v\ge k$. $\square$

So the algebra of the matrices $\mathrm{Konavle}(a)$ on $LL(n)$, its dimension, its basis and its table of multiplication are those of Cardinal; 1.3 is a remark, made explicit because [8] and [9] name the mirror without writing it.

**1.4 (the family of $\zeta$ in the algebra).** Write $\mathrm{Reg}$ of a sequence for $\mathrm{Reg}$ of its image. For a complex $\boldsymbol{s}$ let $U(n,\boldsymbol{s})$ be $T\cdot \mathrm{Reg}$ of the sequence $k^{-\boldsymbol{s}}$ and $M(n,\boldsymbol{s})$ be $T\cdot \mathrm{Reg}$ of the sequence $\mathrm{M\ddot{o}bius}(k)\cdot k^{-\boldsymbol{s}}$. For every $n$ and every complex $\boldsymbol{s}$:

(a) the images of the two sequences are inverse to each other in the algebra, and $\mathrm{Reg}$ of the first is the finite product of the matrices inverse to $I-p^{-\boldsymbol{s}}\cdot \mathrm{Reg}(p)$, over the primes $p\le n$ [8, Theorem 3], [28, Theorem 5];

(b) $U(n,\boldsymbol{s})$ and $M(n,\boldsymbol{s})$ are symmetric, and at the place of $v$ and $w$ their entries are
$$\mathrm{Zeta}([\frac{n}{v\cdot w}],\boldsymbol{s})\qquad\text{and}\qquad \mathrm{Mertens}([\frac{n}{v\cdot w}],\boldsymbol{s});$$

(c) $M(n,\boldsymbol{s})=T\cdot U(n,\boldsymbol{s})^{-1}\cdot T$; both matrices have ones on the antidiagonal and zeros below it, and their determinants do not depend on $\boldsymbol{s}$;

(d) $U(n,0)$ and $M(n,0)$ are the two matrices of Cardinal; for real $\boldsymbol{s}$ the matrix $U(n,\boldsymbol{s})$ is real, depends smoothly on $\boldsymbol{s}$, and tends to $T$ as $\boldsymbol{s}$ tends to infinity;

(e) the entry of $M(n,\boldsymbol{s})$ at the place of 1 and 1 is $\mathrm{Mertens}(n,\boldsymbol{s})$, and its row of the place 1 holds the numbers $\mathrm{Mertens}([\frac{n}{w}],\boldsymbol{s})$, $w$ in $LL(n)$.

Proof. (a) The two sequences are inverse under the convolution, and the image of a convolution is the product. (b) Let $a$ be any sequence. The entry of $T\cdot \mathrm{Reg}$ of its image at the place of $v$ and $w$ is the sum of the entries of the column of $w$ over the rows of the elements up to $[\frac{n}{v}]$. That column has the coordinate at the class of $l$ in the row of the class of $l\cdot w$; and $l\cdot w\le[\frac{n}{v}]$ exactly when $l\le[\frac{n}{v\cdot w}]$. So the entry is the sum of $a$ up to $[\frac{n}{v\cdot w}]$, symmetric in $v$ and $w$. (c) By (a) the two matrices $\mathrm{Reg}$ are inverse to each other. On the antidiagonal $[\frac{n}{v\cdot w}]=1$, and below it this number is 0. (d) and (e) are (b). $\square$

Part (b) is the specialisation of the theorem of Cardinal [5, Lemma 19 and Propositions 20 to 22] to the two sequences, and the proof is his. The matrices $U(n,\boldsymbol{s})$, $\boldsymbol{s}$ real, are a smooth path of real symmetric matrices with ones on the antidiagonal and zeros below it, from the matrix of Cardinal to $T$, every one of them $T$ times a matrix of his commutative algebra: a deformation in the sense of [22, Section 7.2], with one parameter. It is a simple consequence of (b).

**1.5 (the endpoint term and the rest).** For real $x\ge1$ and complex $\boldsymbol{s}$ let
$$\mathrm{Clean}(x,\boldsymbol{s})=\mathrm{Mertens}(x,\boldsymbol{s})-\mathrm{Mertens}(x)\cdot x^{-\boldsymbol{s}}=\sum_{k\le x}\mathrm{M\ddot{o}bius}(k)\cdot(k^{-\boldsymbol{s}}-x^{-\boldsymbol{s}}),$$
the truncated series of $\frac{1}{\zeta(\boldsymbol{s})}$ with its endpoint term $\mathrm{Mertens}(x)\cdot x^{-\boldsymbol{s}}$ subtracted. With $\mathrm{Riesz}(x)$ the left side of (I),
$$\mathrm{Clean}(x,\boldsymbol{s})=\boldsymbol{s}\cdot\int_{1}^{x}\mathrm{Mertens}(u)\cdot u^{-\boldsymbol{s}-1} du=\boldsymbol{s}\cdot x^{-\boldsymbol{s}}\cdot \mathrm{Riesz}(x)+\boldsymbol{s}\cdot(\boldsymbol{s}+1)\cdot\int_{1}^{x}\mathrm{Riesz}(u)\cdot u^{-\boldsymbol{s}-1} du .$$

Proof. The first equality is the summation by parts of the definition. The second is one more integration by parts, since $u\cdot \mathrm{Riesz}(u)$ is the integral of $\mathrm{Mertens}$ from 1 to $u$ and $\mathrm{Riesz}(1)=0$; it is the identity of [24, Section 5] with a complex exponent. $\square$

So every entry of $M(n,\boldsymbol{s})$ is the sum of two numbers: at the place where $x$ stands, the endpoint term $\mathrm{Mertens}(x)\cdot x^{-\boldsymbol{s}}$, which is the entry of the second matrix of Cardinal turned and scaled, and the rest $\mathrm{Clean}(x,\boldsymbol{s})$, which is an integral of $\mathrm{Mertens}$ and not a value of it.

**1.6 (the places and their weight).** By 2.1 and 2.2, $LL(n)$ consists of the small numbers $1,\dots,r$ and the large numbers $[\frac{n}{k}]$, $k\le r$; the map $v\mapsto[\frac{n}{v}]$ reverses the order of $LL(n)$ and is its own inverse [5, Proposition 4], [29, Proposition 4.2]. The places are exactly the positions at which $T$ has a one; so there are $\frac{N\cdot(N+1)}{2}$ of them, and outside them the matrices $U(n,\boldsymbol{s})$ and $M(n,\boldsymbol{s})$ are zero.

(a) The places with $v$ and $w$ both small are all the pairs $v,w\le r$.

(b) The places with $v$ small and $w=[\frac{n}{k}]$ large are the pairs with $v\le k\le r$, and on such a place stands $x=[\frac{k}{v}]$.

(c) There is no place with $v$ and $w$ both large and not small.

(d) Let $\mathrm{Weight}(n)$ be the sum of the numbers $x$ over all the places. Then $\mathrm{Weight}(n)\le4\cdot n\cdot(1+\log n)^{2}$, and the sum of $x$ over the places that are not of the kind (a) is at most $2\cdot n\cdot(1+\log n)$.

Proof. A pair $(v,w)$ is a place exactly when $w\le[\frac{n}{v}]$, and $[\frac{n}{v}]$ is the mirror of $v$ in $LL(n)$; this gives the positions of $T$. (a) $v\cdot w\le r^{2}\le n$. (b) By 2.3 and 2.1, $[\frac{n}{v\cdot w}]$ is the integer part of $[\frac{n}{w}]=k$ divided by $v$; and $v\cdot w\le n$ exactly when $v\le[\frac{n}{w}]=k$. (c) For $v=[\frac{n}{k}]$ and $w=[\frac{n}{l}]$ with $k,l\le r$, the condition $v\cdot w\le n$ says $w\le[\frac{n}{v}]=k\le r$; since $w\ge r$, $w=r$ is small. (d) The kind (a) gives at most the sum of $\frac{n}{v\cdot w}$ over $v,w\le r$, at most $n\cdot(1+\log r)^{2}$. The kind (b), taken twice for the two orders of the pair, gives at most twice the sum of $\frac{k}{v}$ over $v\le k\le r$, at most $2\cdot r^{2}\cdot(1+\log r)$. $\square$

The weight of a place is the number $x$ that stands on it: the entry of the first matrix of Cardinal. It is, up to the integer part, the weight of the preconditioning of Cardinal [30, Section 3.1]: with $\frac{n}{v\cdot w}$ in the place of $x$ the two sums below are the squares of the norms of Frobenius of the matrices scaled on both sides by the square root of $D$. Cardinal scales in this way the inverse of his first matrix; here the same scaling is applied to $M(n,\boldsymbol{s})$, which is $T$ times an inverse times $T$, and to its two parts. For a point $\boldsymbol{s}$ let
$$\mathrm{Norm}(n,\boldsymbol{s})=\sum_{\text{places}}x\cdot|\mathrm{Clean}(x,\boldsymbol{s})|^{2},\qquad \mathrm{Full}(n,\boldsymbol{s})=\sum_{\text{places}}x\cdot|\mathrm{Mertens}(x,\boldsymbol{s})|^{2},$$
the weighted norms of the rest and of the whole matrix $M(n,\boldsymbol{s})$.

**1.7 (first statement: the norm of Lagarias and Montague is the endpoint part).** For every $n$ and every $\boldsymbol{s}$ on the critical line,
$$\sum_{\text{places}}x\cdot|\mathrm{Mertens}(x,\boldsymbol{s})-\mathrm{Clean}(x,\boldsymbol{s})|^{2}=\sum_{\text{places}}\mathrm{Mertens}(x)^{2},$$
and the right side is the square of the norm of Frobenius of the second matrix of Cardinal, the quantity of [22, Theorem 4.4].

Proof. The difference is $\mathrm{Mertens}(x)\cdot x^{-\boldsymbol{s}}$, and $|x^{-\boldsymbol{s}}|^{2}=\frac{1}{x}$ on the line. $\square$

The identity is one line, and it is the reason for taking the integer part in the weight of [30]: $x$ is the one weight that, at every point of the line, turns the endpoint terms of $M(n,\boldsymbol{s})$ exactly into the matrix of Cardinal. The norm of Lagarias and Montague is thus the endpoint part of a family with one parameter; what the parameter moves is the rest.

**1.8 (second statement: a criterion without assumption).** Let $\boldsymbol{s}$ be a fixed point of the critical line. The following are equivalent:

(i) the hypothesis of Riemann;

(ii) for every $\varepsilon$ there is a constant with $\mathrm{Norm}(n,\boldsymbol{s})\le c_{1}\cdot n^{1+\varepsilon}$ for every $n$;

(iii) for every $\varepsilon$ there is a constant with $\mathrm{Full}(n,\boldsymbol{s})\le c_{2}\cdot n^{1+\varepsilon}$ for every $n$.

Proof. (i) gives (ii) and (iii). Under the hypothesis $|\mathrm{Mertens}(u)|\le c_{3}\cdot u^{1/2+\varepsilon}$ [27], [18, Theorem 14.25 (C)], so by 1.5 $|\mathrm{Clean}(x,\boldsymbol{s})|$ is at most $|\boldsymbol{s}|\cdot c_{3}$ times the integral of $u^{\varepsilon-1}$ from 1 to $x$, at most $|\boldsymbol{s}|\cdot c_{3}\cdot\frac{x^{\varepsilon}}{\varepsilon}$; and the endpoint term is at most $c_{3}\cdot x^{\varepsilon}$. Since $x\le n$, both norms are at most a constant times $n^{2\varepsilon}\cdot \mathrm{Weight}(n)$, and 1.6 (d) bounds the weight.

(ii) gives (i). The place $(1,1)$ carries $x=n$, so $n\cdot|\mathrm{Clean}(n,\boldsymbol{s})|^{2}\le \mathrm{Norm}(n,\boldsymbol{s})$ and $|\mathrm{Clean}(n,\boldsymbol{s})|\le c_{4}\cdot n^{\varepsilon/2}$ for every natural $n$. For a real $x\ge1$ the numbers $\mathrm{Clean}(x,\boldsymbol{s})$ and $\mathrm{Clean}([x],\boldsymbol{s})$ differ by $\mathrm{Mertens}([x])\cdot([x]^{-\boldsymbol{s}}-x^{-\boldsymbol{s}})$, at most $|\boldsymbol{s}|\cdot[x]\cdot[x]^{-3/2}\le|\boldsymbol{s}|$. So $|\mathrm{Clean}(x,\boldsymbol{s})|\le c_{4}\cdot x^{\varepsilon/2}+|\boldsymbol{s}|$ for every real $x\ge1$. For a complex $\boldsymbol{c}$ with real part above $\frac{1}{2}$ the exchange of the two integrations, allowed because $|\mathrm{Mertens}(u)|\le u$, gives
$$\int_{1}^{\infty}\mathrm{Clean}(x,\boldsymbol{s})\cdot x^{-\boldsymbol{c}-1} dx=\frac{\boldsymbol{s}}{\boldsymbol{c}}\cdot\int_{1}^{\infty}\mathrm{Mertens}(u)\cdot u^{-\boldsymbol{s}-\boldsymbol{c}-1} du=\frac{\boldsymbol{s}}{\boldsymbol{c}\cdot(\boldsymbol{s}+\boldsymbol{c})\cdot\zeta(\boldsymbol{s}+\boldsymbol{c})}.$$
By the bound just proved the left side is an analytic function of $\boldsymbol{c}$ on the whole half plane where the real part of $\boldsymbol{c}$ exceeds $\frac{\varepsilon}{2}$. So the right side has no pole there: $\zeta$ has no zero with real part above $\frac{1}{2}+\frac{\varepsilon}{2}$. This holds for every $\varepsilon$.

(iii) gives (i). The place $(1,1)$ gives $|\mathrm{Mertens}(u,\boldsymbol{s})|\le c_{5}\cdot u^{\varepsilon/2}$ for every real $u\ge1$, the sum being constant between two integers. By summation by parts
$$\mathrm{Mertens}(n)=\mathrm{Mertens}(n,\boldsymbol{s})\cdot n^{\boldsymbol{s}}-\boldsymbol{s}\cdot\int_{1}^{n}\mathrm{Mertens}(u,\boldsymbol{s})\cdot u^{\boldsymbol{s}-1} du ,$$
so $|\mathrm{Mertens}(n)|\le c_{5}\cdot(1+2\cdot|\boldsymbol{s}|)\cdot n^{1/2+\varepsilon/2}$, which gives the hypothesis [18, Theorem 14.25 (C)]. $\square$

For the second matrix of Cardinal, which by 1.7 is the endpoint part, the equivalence is the theorem of Lagarias and Montague [22, Theorem 4.4], after Cardinal [5, Theorem 24]. So each of the two parts into which 1.5 cuts the matrix carries the hypothesis by itself, at every point of the line, and so does the whole. The step from (ii) to (i) is the argument of Landau as Inoue uses it [24, Lemma 7], where the case $\boldsymbol{s}=\frac{1}{2}$ of it is contained. Both converse steps use one place only, the corner: the criterion says nothing that the corner does not say, and it is an equivalent of the hypothesis, not a way to it.

**1.9 (the formula of Inoue at a complex exponent [24, Corollaries 3 and 4]).** Assume the weak conjecture of Mertens. For a complex $\boldsymbol{s}$ that is not a zero and a zero $\boldsymbol{z}$ let
$$\mathrm{Coef}(\boldsymbol{z},\boldsymbol{s})=\frac{\boldsymbol{s}}{\boldsymbol{z}\cdot(\boldsymbol{z}-\boldsymbol{s})\cdot\zeta^{\prime}(\boldsymbol{z})},\qquad \mathrm{Wave}(x,\boldsymbol{s})=\sum_{\boldsymbol{z}}\mathrm{Coef}(\boldsymbol{z},\boldsymbol{s})\cdot x^{\boldsymbol{z}-\boldsymbol{s}},\qquad \mathrm{Small}(x,\boldsymbol{s})=\sum_{l\ge1}\frac{\boldsymbol{s}\cdot x^{-\boldsymbol{s}-2l}}{2l\cdot(2l+\boldsymbol{s})\cdot\zeta^{\prime}(-2l)},$$
the first sum over the zeros of the critical strip. Then, for every real $x\ge1$:

(a) for every $\boldsymbol{s}$ with positive real part that is not a zero, both sums converge absolutely and
$$\mathrm{Clean}(x,\boldsymbol{s})=\frac{1}{\zeta(\boldsymbol{s})}+\mathrm{Wave}(x,\boldsymbol{s})+2\cdot x^{-\boldsymbol{s}}+\mathrm{Small}(x,\boldsymbol{s});$$

(b) at a zero $\boldsymbol{z}$, with $\mathrm{Wave}^{*}(x,\boldsymbol{z})$ the sum $\mathrm{Wave}(x,\boldsymbol{z})$ without the term of the zero $\boldsymbol{z}$ itself,
$$\mathrm{Clean}(x,\boldsymbol{z})=\frac{\log x}{\zeta^{\prime}(\boldsymbol{z})}-\frac{1}{\boldsymbol{z}\cdot\zeta^{\prime}(\boldsymbol{z})}-\frac{\zeta^{\prime\prime}(\boldsymbol{z})}{2\cdot\zeta^{\prime}(\boldsymbol{z})^{2}}+\mathrm{Wave}^{*}(x,\boldsymbol{z})+2\cdot x^{-\boldsymbol{z}}+\mathrm{Small}(x,\boldsymbol{z}).$$

In both, $|\mathrm{Small}(x,\boldsymbol{s})|$ is at most an absolute constant times $x^{-2}\cdot|x^{-\boldsymbol{s}}|$.

For a real $\boldsymbol{s}$ part (a) is [24, Corollary 3] at his exponent $\boldsymbol{s}+1$, with his constant identified by [24, (1.10)] and with the remainder written out; for a complex $\boldsymbol{s}$ the constant is [24, Corollary 4].

Proof. Under the assumption all zeros lie on the critical line and are simple, so that different zeros have different imaginary parts, and the sum of $|\boldsymbol{z}\cdot\zeta^{\prime}(\boldsymbol{z})|^{-2}$ converges (1.2). The sum of $|\boldsymbol{z}-\boldsymbol{s}|^{-2}$ over the zeros converges, because the number of zeros up to a height is of the order of the height times its logarithm [18, Theorem 9.4]. By the inequality of Cauchy and Schwarz the sum of the numbers $|\mathrm{Coef}(\boldsymbol{z},\boldsymbol{s})|$ converges, locally uniformly in $\boldsymbol{s}$ away from the zeros. The numbers $\frac{1}{|\zeta^{\prime}(-2l)|}$ decrease faster than every geometric sequence, by the functional equation; and $|\boldsymbol{s}|\le|2l+\boldsymbol{s}|$ when the real part of $\boldsymbol{s}$ is positive. This gives the absolute convergence and the bound for $\mathrm{Small}$.

Put (I) into the last expression of 1.5 and integrate term by term, which the absolute and uniform convergence allows. A zero $\boldsymbol{z}$ gives
$$\frac{\boldsymbol{s}\cdot x^{\boldsymbol{z}-\boldsymbol{s}}}{\boldsymbol{z}\cdot(\boldsymbol{z}+1)\cdot\zeta^{\prime}(\boldsymbol{z})}\cdot(1+\frac{\boldsymbol{s}+1}{\boldsymbol{z}-\boldsymbol{s}})-\frac{\boldsymbol{s}\cdot(\boldsymbol{s}+1)}{\boldsymbol{z}\cdot(\boldsymbol{z}+1)\cdot(\boldsymbol{z}-\boldsymbol{s})\cdot\zeta^{\prime}(\boldsymbol{z})},$$
and the bracket is $\frac{\boldsymbol{z}+1}{\boldsymbol{z}-\boldsymbol{s}}$: the first part is the term of $\mathrm{Wave}$, the second a constant. The term $-2$ gives $2\cdot x^{-\boldsymbol{s}}-2\cdot(\boldsymbol{s}+1)$. The term $\frac{12}{x}$ gives the constant $12\cdot\boldsymbol{s}$ and nothing else. The term of $l$ gives the term of $\mathrm{Small}$ and the constant $\frac{\boldsymbol{s}\cdot(\boldsymbol{s}+1)}{2l\cdot(2l-1)\cdot(2l+\boldsymbol{s})\cdot\zeta^{\prime}(-2l)}$. The sum of all the constants is, term by term, the right side of [24, Corollary 4], which is $\frac{1}{\zeta(\boldsymbol{s})}$. This is (a).

(b) For a fixed $x$ the left side of (a) is an entire function of $\boldsymbol{s}$, and $\mathrm{Wave}$ without the term of $\boldsymbol{z}$, the term $2\cdot x^{-\boldsymbol{s}}$ and $\mathrm{Small}$ are continuous at $\boldsymbol{z}$. With $\boldsymbol{s}=\boldsymbol{z}+\boldsymbol{c}$ and $\boldsymbol{c}$ tending to 0,
$$\frac{1}{\zeta(\boldsymbol{s})}=\frac{1}{\boldsymbol{c}\cdot\zeta^{\prime}(\boldsymbol{z})}-\frac{\zeta^{\prime\prime}(\boldsymbol{z})}{2\cdot\zeta^{\prime}(\boldsymbol{z})^{2}}+\cdots,\qquad \frac{\boldsymbol{s}\cdot x^{-\boldsymbol{c}}}{\boldsymbol{z}\cdot(-\boldsymbol{c})\cdot\zeta^{\prime}(\boldsymbol{z})}=-\frac{1}{\boldsymbol{c}\cdot\zeta^{\prime}(\boldsymbol{z})}+\frac{\log x}{\zeta^{\prime}(\boldsymbol{z})}-\frac{1}{\boldsymbol{z}\cdot\zeta^{\prime}(\boldsymbol{z})}+\cdots,$$
the omitted terms tending to 0. The poles cancel, and the sum of the two tends to the first three terms of (b). $\square$

So the circle of the zero $\boldsymbol{z}$ and the point $\frac{1}{\zeta(\boldsymbol{s})}$ about which the entry turns go to infinity together as $\boldsymbol{s}$ tends to $\boldsymbol{z}$, and what is left of the two is the line of 1.1 and a constant.

**1.10 (on the critical line).** Assume the weak conjecture of Mertens, and let $\boldsymbol{s}=\frac{1}{2}+i\cdot t$, $t$ real. On the line every $x^{\boldsymbol{z}-\boldsymbol{s}}$ has the absolute value 1, so $\mathrm{Wave}(x,\boldsymbol{s})$ is an absolutely convergent sum of circles in the variable $\log x$, with pairwise different frequencies: an almost periodic function in the sense of Bohr. Let
$$\mathrm{Bound}(\boldsymbol{s})=\sum_{\boldsymbol{z}\ne\boldsymbol{s}}|\mathrm{Coef}(\boldsymbol{z},\boldsymbol{s})|,\qquad \mathrm{Var}(\boldsymbol{s})=\sum_{\boldsymbol{z}\ne\boldsymbol{s}}|\mathrm{Coef}(\boldsymbol{z},\boldsymbol{s})|^{2},$$
and for a function $f$ let its mean be the limit, as $x^{*}$ grows, of the integral of $f(x)\cdot\frac{1}{x}$ from 1 to $x^{*}$, divided by $\log x^{*}$.

(a) If $\zeta(\boldsymbol{s})\ne0$: for every $x\ge1$ the number $\mathrm{Clean}(x,\boldsymbol{s})$ differs from $\frac{1}{\zeta(\boldsymbol{s})}$ by at most $\mathrm{Bound}(\boldsymbol{s})+2\cdot x^{-1/2}$ plus an absolute constant times $x^{-5/2}$; the mean of $\mathrm{Clean}(x,\boldsymbol{s})$ is $\frac{1}{\zeta(\boldsymbol{s})}$; and the mean of the square of the absolute value of $\mathrm{Clean}(x,\boldsymbol{s})-\frac{1}{\zeta(\boldsymbol{s})}$ is $\mathrm{Var}(\boldsymbol{s})$.

(b) At a zero $\boldsymbol{z}$ the same three statements hold for $\mathrm{Clean}(x,\boldsymbol{z})-\frac{\log x}{\zeta^{\prime}(\boldsymbol{z})}$, with the constant $-\frac{1}{\boldsymbol{z}\cdot\zeta^{\prime}(\boldsymbol{z})}-\frac{\zeta^{\prime\prime}(\boldsymbol{z})}{2\cdot\zeta^{\prime}(\boldsymbol{z})^{2}}$ in the place of $\frac{1}{\zeta(\boldsymbol{s})}$.

(c) $\mathrm{Var}(\boldsymbol{s})$ is positive and finite at every point of the line; so $\mathrm{Clean}(x,\boldsymbol{s})$ has no limit as $x$ grows, at any point of the line. As $\boldsymbol{s}$ tends along the line to a zero $\boldsymbol{z}$, the product $\mathrm{Var}(\boldsymbol{s})\cdot|\boldsymbol{s}-\boldsymbol{z}|^{2}$ tends to $|\zeta^{\prime}(\boldsymbol{z})|^{-2}$: the variance is not infinite at a zero, it grows without bound as the zero is approached.

(d) The limit of $\frac{\mathrm{Clean}(x,\boldsymbol{s})}{\log x}$, as $x$ grows, exists at every point of the line; it is 0 when $\zeta(\boldsymbol{s})\ne0$ and $\frac{1}{\zeta^{\prime}(\boldsymbol{s})}$ at a zero. In the measure of the base 2: at a zero, over a range of $b$ bits of $x$ the rest advances by $b\cdot\frac{\log2}{\zeta^{\prime}(\boldsymbol{z})}$, within twice the bound of (b).

Proof. The bounds are 1.9 with the absolute values. For the means: the mean of $x^{i\cdot t}$ is 0 for a real $t\ne0$ and 1 for $t=0$; the terms $2\cdot x^{-\boldsymbol{s}}$ and $\mathrm{Small}$ tend to 0; and the sum $\mathrm{Wave}$, and the double sum that is the square of its absolute value, converge absolutely and uniformly in $x$, so that the means may be taken term by term. In the double sum only the terms of one and the same zero have the frequency 0, the imaginary parts of different zeros being different. (c) Every term of $\mathrm{Var}$ is positive, and the term of $\boldsymbol{z}$ is $\frac{|\boldsymbol{s}|^{2}}{|\boldsymbol{z}|^{2}\cdot|\boldsymbol{z}-\boldsymbol{s}|^{2}\cdot|\zeta^{\prime}(\boldsymbol{z})|^{2}}$, the others staying bounded near $\boldsymbol{z}$; a function with a limit has the mean square 0 about that limit. (d) is (a) and (b). $\square$

That the rest is bounded away from the zeros, and equal to its line within a bounded amount at a zero, follows from the formula and the method of Inoue; the mean, the variance and the constant at a zero are read from the same formula. For $\boldsymbol{s}=\frac{1}{2}$ the statement that the rest has no limit is [24, Theorem 4], without any hypothesis. The sum of the numbers $|\boldsymbol{z}\cdot\zeta^{\prime}(\boldsymbol{z})|^{-2}$, which measures the cells $\mathrm{Mertens}(x)\cdot x^{-1/2}$ in the mean [21], [14], [15], is the sum $\mathrm{Var}(\boldsymbol{s})$ with the factor $\frac{|\boldsymbol{s}|^{2}}{|\boldsymbol{z}-\boldsymbol{s}|^{2}}$ taken away from every term.

**1.11 (third statement: the weighted norm tells the zeros).** Assume the weak conjecture of Mertens, and let $\boldsymbol{s}$ be a point of the critical line. As $n$ grows:

(a) if $\zeta(\boldsymbol{s})\ne0$, then $\mathrm{Norm}(n,\boldsymbol{s})$ divided by $n\cdot(\log n)^{2}$ tends to
$$\frac{1}{4}\cdot(|\frac{1}{\zeta(\boldsymbol{s})}|^{2}+\mathrm{Var}(\boldsymbol{s}));$$

(b) at a zero $\boldsymbol{z}$,
$$\mathrm{Norm}(n,\boldsymbol{z})=\frac{7}{96}\cdot\frac{n\cdot(\log n)^{4}}{|\zeta^{\prime}(\boldsymbol{z})|^{2}}+\text{a remainder of the order }n\cdot(\log n)^{3};$$

(c) $\mathrm{Weight}(n)$ divided by $n\cdot(\log n)^{2}$ tends to $\frac{1}{4}$. So the weighted mean of $|\mathrm{Clean}(x,\boldsymbol{s})|^{2}$ over the places of the matrix, $\mathrm{Norm}(n,\boldsymbol{s})$ divided by $\mathrm{Weight}(n)$, tends to the mean square of 1.10 (a) at a point that is not a zero, and at a zero it is asymptotically $\frac{7}{24}\cdot\frac{(\log n)^{2}}{|\zeta^{\prime}(\boldsymbol{z})|^{2}}$.

In particular the limit of $\frac{\mathrm{Norm}(n,\boldsymbol{s})}{n\cdot(\log n)^{2}}$ exists and is finite exactly at the points of the line that are not zeros.

Proof. Write $\lambda=\log n$, and for $j=0,1,2$ let $\mathrm{Har}_{j}$ be the sum of $\frac{(\log v)^{j}}{v}$ over $v\le r$. Comparing each sum with its integral, and since $\log r$ differs from $\frac{\lambda}{2}$ by at most 1,
$$\mathrm{Har}_{0}=\frac{\lambda}{2}+O(1),\qquad \mathrm{Har}_{1}=\frac{\lambda^{2}}{8}+O(\lambda),\qquad \mathrm{Har}_{2}=\frac{\lambda^{3}}{24}+O(\lambda^{2}).$$
On a place of the kind (a) of 1.6 put $x^{*}=\frac{n}{v\cdot w}\ge1$, so that $x=[x^{*}]$ and $x\le x^{*}<2\cdot x$.

(c) By 1.6 (d) the places that are not of the kind (a) give at most $2\cdot n\cdot(1+\lambda)$. On the kind (a) the replacement of $x$ by $x^{*}$ changes the sum by at most the number of these places, $r^{2}\le n$; and the sum of $x^{*}$ is $n\cdot \mathrm{Har}_{0}^{2}$.

(b) Let $c_{6}$ be a bound for $|\mathrm{Clean}(x,\boldsymbol{z})-\frac{\log x}{\zeta^{\prime}(\boldsymbol{z})}|$, which exists by 1.10 (b). Then $|\mathrm{Clean}(x,\boldsymbol{z})|^{2}$ differs from $\frac{(\log x)^{2}}{|\zeta^{\prime}(\boldsymbol{z})|^{2}}$ by at most a constant times $1+\log x$; summed with the weights this is at most a constant times $\lambda\cdot \mathrm{Weight}(n)$, of the order $n\cdot\lambda^{3}$ by 1.6 (d). The places that are not of the kind (a) give to the sum of $x\cdot(\log x)^{2}$ at most $\lambda^{2}\cdot2\cdot n\cdot(1+\lambda)$. On the kind (a) the replacement of $x\cdot(\log x)^{2}$ by $x^{*}\cdot(\log x^{*})^{2}$ changes each of at most $n$ places by at most a constant times $\lambda^{2}$. There remains
$$n\cdot\sum_{v\le r}\sum_{w\le r}\frac{(\lambda-\log v-\log w)^{2}}{v\cdot w}=n\cdot(\lambda^{2}\cdot \mathrm{Har}_{0}^{2}-4\cdot\lambda\cdot \mathrm{Har}_{0}\cdot \mathrm{Har}_{1}+2\cdot \mathrm{Har}_{0}\cdot \mathrm{Har}_{2}+2\cdot \mathrm{Har}_{1}^{2}),$$
and the bracket is $\lambda^{4}\cdot(\frac{1}{4}-\frac{1}{4}+\frac{1}{24}+\frac{1}{32})=\frac{7}{96}\cdot\lambda^{4}$ up to a term of the order $\lambda^{3}$.

(a) Let $c_{7}=|\frac{1}{\zeta(\boldsymbol{s})}|+\mathrm{Bound}(\boldsymbol{s})+c_{8}$ be a bound for $|\mathrm{Clean}(x,\boldsymbol{s})|$ and for $|\frac{1}{\zeta(\boldsymbol{s})}+\mathrm{Wave}(x^{*},\boldsymbol{s})|$, by 1.10 (a).

First step. The places that are not of the kind (a) give at most $c_{7}^{2}\cdot2\cdot n\cdot(1+\lambda)$.

Second step. On the kind (a) we replace $x\cdot|\mathrm{Clean}(x,\boldsymbol{s})|^{2}$ by $x^{*}\cdot|\frac{1}{\zeta(\boldsymbol{s})}+\mathrm{Wave}(x^{*},\boldsymbol{s})|^{2}$. The replacement of the weight $x$ by $x^{*}$ costs at most $c_{7}^{2}$ on each of at most $n$ places. Dropping the terms $2\cdot x^{-\boldsymbol{s}}$ and $\mathrm{Small}$ costs at most a constant times $x^{1/2}$ on each place, and the sum of $(x^{*})^{1/2}$ over $v,w\le r$ is at most $4\cdot n$, the sum of $v^{-1/2}$ over $v\le r$ being at most $2\cdot r^{1/2}$. The replacement of $\mathrm{Wave}(x,\boldsymbol{s})$ by $\mathrm{Wave}(x^{*},\boldsymbol{s})$ costs on each place at most $4\cdot c_{7}\cdot x^{*}\cdot \mathrm{Osc}(x^{*})$, where
$$\mathrm{Osc}(x^{*})=\sum_{\boldsymbol{z}}|\mathrm{Coef}(\boldsymbol{z},\boldsymbol{s})|\cdot\min(1,\frac{|\boldsymbol{z}-\boldsymbol{s}|}{x^{*}}),$$
because for a real $\theta$ the numbers $x^{i\cdot\theta}$ and $(x^{*})^{i\cdot\theta}$ differ by at most $\min(2,|\theta|\cdot\log\frac{x^{*}}{x})$ and $\log\frac{x^{*}}{x}\le\frac{1}{x}\le\frac{2}{x^{*}}$. The function $\mathrm{Osc}$ decreases and tends to 0, by dominated convergence, the sum $\mathrm{Bound}(\boldsymbol{s})$ being finite. For every real $x_{0}\ge1$: the places with $x^{*}>x_{0}$ give at most $\mathrm{Osc}(x_{0})\cdot n\cdot \mathrm{Har}_{0}^{2}$; and the places with $x^{*}\le x_{0}$ give at most $\mathrm{Bound}(\boldsymbol{s})\cdot n\cdot \mathrm{Har}_{0}\cdot(1+\log x_{0})$, because for a fixed $v$ the numbers $w\le r$ with $\frac{n}{v\cdot w}\le x_{0}$ lie between $\frac{n}{v\cdot x_{0}}$ and $r\le\frac{n}{v}$. Choosing first $x_{0}$ and then $n$, the whole second step costs less than any fixed multiple of $n\cdot\lambda^{2}$.

Third step. Let the index 0 stand for the constant: $\mathrm{Coef}_{0}=\frac{1}{\zeta(\boldsymbol{s})}$ with the frequency 0, beside the zeros $\boldsymbol{z}$ with the frequencies that are the imaginary parts of $\boldsymbol{z}-\boldsymbol{s}$. These frequencies are pairwise different and none of those of the zeros is 0, since $\boldsymbol{s}$ is not a zero. The square of the absolute value is an absolutely convergent double sum, and with $\mathrm{Pol}(\theta)$ the sum of $v^{-1-i\cdot\theta}$ over $v\le r$,
$$\sum_{v\le r}\sum_{w\le r}x^{*}\cdot|\frac{1}{\zeta(\boldsymbol{s})}+\mathrm{Wave}(x^{*},\boldsymbol{s})|^{2}=n\cdot\sum \mathrm{Coef}\cdot\overline{\mathrm{Coef}^{*}}\cdot n^{i\cdot\theta}\cdot \mathrm{Pol}(\theta)^{2},$$
the sum over the pairs of indices, $\mathrm{Coef}$ and $\mathrm{Coef}^{*}$ being their two coefficients and $\theta$ the difference of their two frequencies. The pairs of one and the same index have $\theta=0$ and $\mathrm{Pol}(0)=\mathrm{Har}_{0}$, and give $n\cdot \mathrm{Har}_{0}^{2}\cdot(|\frac{1}{\zeta(\boldsymbol{s})}|^{2}+\mathrm{Var}(\boldsymbol{s}))$. For the other pairs $\theta\ne0$; comparing the sum with the integral of $u^{-1-i\cdot\theta}$,
$$|\mathrm{Pol}(\theta)|\le\frac{2}{|\theta|}+2\cdot(1+|\theta|)+1\quad\text{for }\theta\ne0,\qquad |\mathrm{Pol}(\theta)|\le \mathrm{Har}_{0}\quad\text{always}.$$
So each such pair, divided by $\mathrm{Har}_{0}^{2}$, tends to 0 as $n$ grows, and is at most the product of the absolute values of its two coefficients, which is summable. By dominated convergence all these pairs together are less than any fixed multiple of $n\cdot \mathrm{Har}_{0}^{2}$. With $\mathrm{Har}_{0}^{2}=\frac{\lambda^{2}}{4}+O(\lambda)$ this is (a). $\square$

The third statement is the first two means of 1.10 carried from the line of the real numbers $x$ to the places of the matrix. What the matrix adds are the two constants: $\frac{1}{4}$ and $\frac{7}{96}$ are the integrals, over the square of side $\frac{1}{2}$, of 1 and of the square of 1 less the sum of the two coordinates, the shape in which the numbers $[\frac{n}{v\cdot w}]$ of Cardinal are spread, in the scale of the logarithm, over the places with $v,w\le r$. The statement gives no rate in (a); none is proved.

**1.12 (the matrix on the critical line).** Assume the weak conjecture of Mertens and let $\boldsymbol{s}$ be a point of the critical line. On the place where $x$ stands, the entry of $M(n,\boldsymbol{s})$ is
$$\frac{1}{\zeta(\boldsymbol{s})}+\mathrm{Mertens}(x)\cdot x^{-\boldsymbol{s}}+\mathrm{Rest}\quad\text{if }\zeta(\boldsymbol{s})\ne0,\qquad \frac{\log x}{\zeta^{\prime}(\boldsymbol{z})}+\mathrm{Mertens}(x)\cdot x^{-\boldsymbol{z}}+\mathrm{Rest}\quad\text{at a zero }\boldsymbol{z},$$
where $|\mathrm{Rest}|$ is at most a number that depends on $\boldsymbol{s}$ and not on $n$, $v$, $w$. In words: on the critical line, within a bounded matrix, $M(n,\boldsymbol{s})$ is $\frac{1}{\zeta(\boldsymbol{s})}$ times $T$ plus the second matrix of Cardinal multiplied, entry by entry, by the first raised to the power $-\boldsymbol{s}$; and at a zero the multiple of $T$ is replaced by $\frac{1}{\zeta^{\prime}(\boldsymbol{z})}$ times the logarithm, entry by entry, of the first matrix of Cardinal.

Proof. 1.4 (b), and 1.10 (a) and (b) at the number $x\ge1$. $\square$

This composes the matrix of every point of the line from the three matrices of [5]. By itself it gives no bound for a norm, because most of the places have a small $x$, where the logarithm and the bounded part are of the same size; the weight of 1.6 is what makes the large $x$ count, and 1.11 is the answer for the weighted norm of the rest.

**1.13 (the three shapes).** In 1.9 each zero $\boldsymbol{z}$ contributes to $\mathrm{Clean}(x,\boldsymbol{s})$, together with its part of the constant, the curve of 1.1,
$$\frac{\boldsymbol{s}}{\boldsymbol{z}\cdot\zeta^{\prime}(\boldsymbol{z})}\cdot\frac{x^{\boldsymbol{c}}-1}{\boldsymbol{c}},\qquad \boldsymbol{c}=\boldsymbol{z}-\boldsymbol{s}:$$
on the critical line a circle of the radius $\frac{|\boldsymbol{s}|}{|\boldsymbol{c}|\cdot|\boldsymbol{z}\cdot\zeta^{\prime}(\boldsymbol{z})|}$, turned by the angle $|\boldsymbol{c}|\cdot\log2$ for each bit of $x$; to the right of the line a spiral that closes, and the entry comes to rest at $\frac{1}{\zeta(\boldsymbol{s})}$; to the left, by 1.9 (a), a spira mirabilis that opens. As $\boldsymbol{s}$ moves along the line towards a zero, the circle of that zero grows, and at the zero it is the line of 1.9 (b). In the weighted norm the circles are seen through the squares of their radii, whose sum is $\mathrm{Var}(\boldsymbol{s})$, and the line through the fourth power of the logarithm.

## 2. The set LL(n)

Sections 2 to 8 are the second part: the path. Every statement carries its source; where the source is the floor quotient order of Lagarias and Richman [29] or the algebra of Cardinal [5], the statement is theirs and is proved again only to keep one language.

**2.1 (values and jumps: [29, Theorem 3.1]; [5], [8, Theorem 4], [12, Lemma 1]).** A number $y$ belongs to $LL(n)$ exactly when $[\frac{n}{y}]\ne[\frac{n}{y+1}]$. The map $y\mapsto[\frac{n}{y}]$ sends $LL(n)$ onto itself, reverses the order, and applied twice is the identity.

Proof. If $y=[\frac{n}{k}]$ then $\frac{n}{y+1}<k\le\frac{n}{y}$, so $[\frac{n}{y}]\ge k>[\frac{n}{y+1}]$. If the two quotients differ, put $k=[\frac{n}{y}]$: then $\frac{n}{y+1}<k\le\frac{n}{y}$, so $[\frac{n}{k}]=y$. The same $k$ shows that $[\frac{n}{[n/y]}]=y$ for $y$ in $LL(n)$. $\square$

**2.2 (the two halves: Cardinal [5, Proposition 4], [29, Proposition 4.2]; [8, Theorem 4]).** $LL(n)$ consists of the numbers $1,2,\dots,r$ and of the numbers $[\frac{n}{k}]$, $k\le r$. The two lists share the single element $r$ when $n<r\cdot(r+1)$ and nothing otherwise; so $\mathrm{length}(LL(n))$ is $2r-1$ or $2r$.

Proof. For $y<r$ the numbers $\frac{n}{y}$ and $\frac{n}{y+1}$ differ by $\frac{n}{y\cdot(y+1)}\ge1$; and $[\frac{n}{r}]\ge r\ge[\frac{n}{r+1}]$ without two equalities. By 2.1 the numbers up to $r$ belong to $LL(n)$, and their images are the $[\frac{n}{k}]$, $k\le r$, all at least $r$. An element $y>r$ has $[\frac{n}{y}]\le r$ and is the image of it. Finally $[\frac{n}{r}]=r$ exactly when $n<r\cdot(r+1)$. $\square$

**2.3 (closure; the descent: [5, Lemma 6], [29, Theorem 3.3]; [9, Lemma 1], [10, Lemma 1]).** For all $k$ and $d$,
$$[\frac{[\frac{n}{k}]}{d}]=[\frac{n}{k\cdot d}].$$
Hence $LL(v)$ is a part of $LL(n)$ for every $v$ in $LL(n)$, and the cell $d$ of row $[\frac{n}{k}]$ is the cell $k\cdot d$ of row $n$.

This is the transitivity of the floor quotient order [29, Theorem 3.3]. With an edge from $v$ to $[\frac{v}{d}]$ for every $d\ge2$ the set $LL(n)$ is a diagram that descends from $n$ to 1, and the diagram of every element is a part of it. It is not a tree: from 6 the number 1 is reached through 3 and through 2.

**2.4 (the trunk and the crown; after [29, Lemma 3.11]).** Write $n=r^{2}+g$, $0\le g\le 2r$. Let $e\ge2$ be the least integer with
$$e^{2}+g \ge r+e\quad\text{when } g<r,\qquad\qquad e^{2}+g \ge 2\cdot(r+e)\quad\text{when } g\ge r,$$
and put $k_{0}=r+e-1$. Then:

(a) every natural number below $k_{0}$ belongs to $LL(n)$, and $k_{0}$ does not;

(b) for $n\ge3$: $k_{0}\le n$, the cells $[\frac{n}{k}]$, $k\le k_{0}$, are pairwise different, and $[\frac{n}{k_{0}+1}]=[\frac{n}{k_{0}}]$;

(c) for $n\ge3$: $\mathrm{ARH}(n,[\frac{n}{k}])=1$ for $k<k_{0}$, and $\mathrm{ARH}(n,[\frac{n}{k_{0}}])\ge2$;

(d) $r+1\le k_{0}\le r+r(r)+1$; and $k_{0}=r+r(r)$ when $n$ is a fourth power.

Proof. For $j\ge0$, $n=(r+j)\cdot(r-j)+g+j^{2}$, so $[\frac{n}{r+j}]=r-j+F(j)$, where $F(j)$ is the integer part of $\frac{g+j^{2}}{r+j}$. By 2.1, $r+j$ belongs to $LL(n)$ exactly when $F(j+1)\le F(j)$. The cross product $(g+(j+1)^{2})\cdot(r+j)-(g+j^{2})\cdot(r+j+1)$ equals $j^{2}+2\cdot j\cdot r+r+j-g$, which is not negative for $j\ge1$; so $F$ does not decrease from $j=1$ on. Also $F(1)$ is 0 when $g<r$ and 1 when $g\ge r$, because $g+1<2\cdot(r+1)$. Hence, for $j\ge1$, $r+j$ is the first number outside $LL(n)$ exactly when $j+1$ is the first $e$ with $F(e)\ge F(1)+1$; this is (a), the numbers up to $r$ being in $LL(n)$ by 2.2. (b) and (c) are (a) read through 2.1: for $k<k_{0}$ the cells $k-1$, $k$, $k+1$ are different, so the window of $[\frac{n}{k}]$ holds $k$ alone. For $n=1$ and $n=2$ the number $k_{0}$ is 2 and 3, larger than $n$, and row $n$ has no cell $k_{0}$; from $n=3$ on, $k_{0}\le n$, because by (d) $k_{0}\le r+r(r)+1$. (d): the two conditions are $e^{2}-e\ge r-g$ and $e^{2}-2e\ge 2r-g$; both right sides are at most $r$, and $e=r(r)+2$ satisfies both. For $g=0$ and $r$ a square the condition is $e\cdot(e-1)\ge r$, first true at $e=r(r)+1$. $\square$

Which numbers above $r$ belong to $LL(n)$ is decided by [29, Lemma 3.11]: writing $n$ as a multiple of the number plus a remainder, the number belongs exactly when the remainder is below the multiplier. Statement 2.4 is that criterion solved for the first number that fails it. So $LL(n)$ has a trunk, the numbers $1,\dots,k_{0}-1$, on which it contains every number, and a crown, on which it leaps; the last leap, from $[\frac{n}{2}]$ to $n$, passes over one half of all the numbers up to $n$. In the last row of ARH on $LL(n)$ the entries of the columns $[\frac{n}{k}]$, $k<k_{0}$, are ones, and the entry of the column $[\frac{n}{k_{0}}]$ is not.

## 3. The matrices

A number $n$ is fixed. A series of Dirichlet $\sum a(k)\cdot k^{-\boldsymbol{s}}$ is cut at $n$: only $a(1),\dots,a(n)$ are kept, and two such series are multiplied by the convolution of Dirichlet, cut again at $n$. This section says where that multiplication lives.

**3.1 (the operators [8, Theorems 2 and 5]).** $K(k)\cdot K(l)=K(k\cdot l)$. Hence, with $a*b$ the convolution of Dirichlet,
$$\mathrm{Konavle}(a)\cdot \mathrm{Konavle}(b)=\mathrm{Konavle}(a*b)=\mathrm{Konavle}(b)\cdot \mathrm{Konavle}(a),$$
and row $v$ of $\mathrm{Konavle}(a)$ depends only on $a(1),\dots,a(v)$.

Proof. Row $v$ of the product has its one in the column $[\frac{[v/k]}{l}]$, which is $[\frac{v}{k\cdot l}]$ by 2.3, and it has one exactly when $v\ge k\cdot l$. $\square$

**3.2 (differences: [9, Section 3]; the window and its width [29, Lemma 3.5]).** $\mathrm{ARH}(n,q)=[\frac{n}{q}]-[\frac{n}{q+1}]$ and $\mathrm{RAMA}(n,q)=\mathrm{Mertens}([\frac{n}{q}])-\mathrm{Mertens}([\frac{n}{q+1}])$; in general the entry of $\mathrm{Konavle}(a)$ is the difference of the partial sums of $a$ at these two places.

Proof. $[\frac{n}{k}]=q$ exactly when $\frac{n}{q+1}<k\le\frac{n}{q}$. $\square$

So row $n$ is different from zero only in the columns of $LL(n)$.

**3.3 (the least square with holes).** Call a set $I$ of natural numbers closed if $[\frac{v}{k}]$ belongs to $I$ for every $v$ in $I$ and every $k\le v$. For a matrix $X$ let $X_{I}$ be its principal submatrix with the rows and columns in $I$.

(a) If $I$ is closed, then $(X\cdot X^{*})_{I}=X_{I}\cdot X^{*}_{I}$ for all $X=\mathrm{Konavle}(a)$ and $X^{*}=\mathrm{Konavle}(b)$; so the submatrices multiply as the series do, and they commute.

(b) Conversely, let $I$ contain 1 and let $(K(k)\cdot K(l))_{I}=K(k)_{I}\cdot K(l)_{I}$ for all $k$ and $l$. Then $I$ is closed.

(c) A set is closed exactly when it is a union of sets $LL(v)$. So $LL(n)$ is the least closed set that contains $n$, and by (b) the least set that contains 1 and $n$ and carries the multiplication: a square with holes, cut out of the matrices of order $n$, contained in every other such square.

Proof. (a) Row $v$ of $K(k)$ has its only one in the column $[\frac{v}{k}]$, which is in $I$; so in the product of the submatrices no term of the full product is lost. (b) Let $v$ be in $I$, $k\le v$ and $y=[\frac{v}{k}]$. The product $K(k)\cdot K(y)=K(k\cdot y)$ has a one in row $v$ and column 1, both in $I$. In $K(k)_{I}\cdot K(y)_{I}$ that entry is the one of row $v$ of $K(k)$, in the column $y$, times the one of row $y$ of $K(y)$; so the column $y$ must be in $I$. (c) A closed set contains $LL(v)$ for each of its elements $v$, and $LL(v)$ is closed by 2.3. $\square$

The condition that 1 be in $I$ cannot be dropped: the set of $n$ alone carries the multiplication and is not closed. With 1 in $I$ the closure is forced "backwards", from the product to its factors: this is why it holds for every sequence and for every $n$ at once. A closed set is a lower set of the floor quotient order of [29], and $LL(n)$ is the initial interval of $n$. In [8, Theorem 5] and [9, Section 3] the direction (a) is stated for $LL(n)$.

**3.4 (the square on $LL(n)$ [8, Theorems 5 and 6]).** On $LL(n)$ the matrices ARH and RAMA are lower triangular with ones on the diagonal, and inverse to each other.

**3.5 (the law of brothers; nepo_mathematician [16], [9, Proposition 3]).** For every sequence $a$ and all natural $n$, $c$, $q$,
$$\mathrm{Konavle}(a)([\frac{n}{c}], q)=\sum_{j=0}^{c-1}\mathrm{Konavle}(a)(n, c\cdot q+j).$$

Proof. By 2.3, $[\frac{[n/c]}{k}]$ is the integer part of $[\frac{n}{k}]$ divided by $c$; and this is $q$ exactly when $[\frac{n}{k}]$ is one of $c\cdot q,\dots,c\cdot q+c-1$. $\square$

In [16] and [9] the law is stated for RAMA; the proof does not use the sequence. For the rows $c\cdot n$ and $n$ it is [14, Lemma 6].

**3.6 (the last row is the whole matrix).** Every row of RAMA on $LL(n)$ is a row $[\frac{n}{c}]$, and
$$\mathrm{RAMA}([\frac{n}{c}],q)=W(c\cdot q)-W(c\cdot q+c).$$
So the whole square is obtained from the cells of the last row by subtractions alone, and likewise for ARH.

Proof. 3.5 with 3.2: the sum of the brothers telescopes. $\square$

**3.7 (the algebra of a fixed $n$: Cardinal [5, Sections 2.1 to 2.4], in the mirror of 1.3).** Let $N=\mathrm{length}(LL(n))$, and let all matrices be restricted to $LL(n)$.

(a) $K(k)$ depends only on $[\frac{n}{k}]$, and $K(k)=0$ for $k>n$. So there are exactly $N$ different matrices $K(k)$ besides zero: the $K(y)$ with $y$ in $LL(n)$, where $y$ is the largest $k$ of its window.

(b) The last row of $K(y)$ is the unit vector of the column $[\frac{n}{y}]$. So the $K(y)$ are linearly independent, and the matrices $\mathrm{Konavle}(a)$ form a commutative algebra of dimension exactly $N$, of matrices of order $N$.

(c) $K(y)\cdot K(y^{*})$ is $K$ of the largest element of the window of $y\cdot y^{*}$, and zero when $y\cdot y^{*}>n$.

(d) A matrix on $LL(n)$ belongs to the algebra exactly when it obeys the law of brothers. Its last row may be any vector of $N$ complex numbers, and the last row determines it: the vector $x$ gives the matrix $\sum_{q}x(q)\cdot K([\frac{n}{q}])$.

(e) The matrices of the algebra with $a(1)=1$ are lower triangular with ones on the diagonal; they form a commutative group.

Proof. (a) For $v=[\frac{n}{c}]$, $[\frac{v}{k}]$ is the integer part of $[\frac{n}{k}]$ divided by $c$, by 2.3. (b) Row $n$ of $K(y)$ has its one in the column $[\frac{n}{y}]$, and by 2.1 different $y$ of $LL(n)$ give different columns. (c) is 3.1 with (a). (d) Every $K(k)$ obeys the law of brothers by 3.5, so the algebra does; and a matrix that obeys it is determined by its last row, every row being a row $[\frac{n}{c}]$, as in 3.6; so it is the matrix of the algebra with the same last row, which exists by (b). (e) The diagonal entry of row $v$ is $a(1)$; and the inverse of $\mathrm{Konavle}(a)$ is $\mathrm{Konavle}$ of the inverse of $a$ under the convolution, which exists when $a(1)=1$. $\square$

So whatever is written into the last row, the matrices so obtained are closed under multiplication and commute. By 1.3 this is the algebra of Cardinal read in the mirror: (a), (b), (c) and (e) are his, and (d) says, in the words of the law of brothers, his statement that the first column determines the matrix. It is a commutative subalgebra of the incidence algebra of the initial interval of $n$ [29, Section 7.2]. For $n=31$ the order is 10, on the numbers 1, 2, 3, 4, 5, 6, 7, 10, 15, 31.

**3.8 (the product of Euler on $LL(n)$ [8, Theorem 3], [28, Theorem 5]).** On $LL(n)$ every $K(p)$ with $p$ prime is nilpotent, and zero for $p>n$. For a completely multiplicative sequence $a$,
$$\mathrm{Konavle}(a)=\prod_{p\le n}(I+a(p)\cdot K(p)+a(p)^{2}\cdot K(p)^{2}+\cdots),\qquad \mathrm{Konavle}(a)^{-1}=\prod_{p\le n}(I-a(p)\cdot K(p)),$$
finite products of finite sums, in any order. In particular
$$\mathrm{RAMA}=\prod_{p\le n}(I-K(p)).$$
For every complex $\boldsymbol{s}$ let $\mathrm{ZETA}(n,\boldsymbol{s})$ be $\mathrm{Konavle}$ of the sequence $k^{-\boldsymbol{s}}$ on $LL(n)$. It is a matrix of order $N$ whose entries are entire functions of $\boldsymbol{s}$; it is invertible for every $\boldsymbol{s}$; its inverse is $\mathrm{Konavle}$ of the sequence $\mathrm{M\ddot{o}bius}(k)\cdot k^{-\boldsymbol{s}}$; the sum of its row $v$ is the sum of $k^{-\boldsymbol{s}}$ over $k\le v$; and
$$\mathrm{ZETA}(n,\boldsymbol{s})=\prod_{p\le n}(I-p^{-\boldsymbol{s}}\cdot K(p))^{-1}\qquad\text{for every complex }\boldsymbol{s}.$$
$\mathrm{ZETA}(n,0)$ is ARH and its inverse is RAMA.

Proof. $K(p)^{j}=K(p^{j})$ is zero once $p^{j}>n$, by 3.7(a). In the expanded product each $K(k)$, $k\le n$, appears once, with the coefficient $a(k)$, by the unique factorisation of $k$; the others are zero. Each factor of the first product is the inverse of the corresponding factor of the second, by the finite geometric sum. The rest is 3.7(e) and the sum of a row of $\mathrm{Konavle}(a)$. $\square$

That every $\mathrm{Reg}(k)$ with $k>1$ is nilpotent is observed in [22].

No convergence is asked: on $LL(n)$ the product of Euler is an identity of polynomials in the matrices $K(p)$, true at every complex $\boldsymbol{s}$, at the zeros of the function of Riemann as well. What the zeros decide is not whether the matrix can be inverted, which it always can, but how large the last row of the inverse is.

**3.9 (the sums of a row).** For every $n$:
$$\sum_{q}\mathrm{ARH}(n,q)=n,\qquad \sum_{q}q\cdot \mathrm{ARH}(n,q)=\mathrm{Dirichlet}(n),\qquad \mathrm{Dirichlet}(n)+r^{2}=2\cdot\sum_{k\le r}[\frac{n}{k}],$$
$$\sum_{q}\mathrm{RAMA}(n,q)=\mathrm{Mertens}(n),\qquad \sum_{q}q\cdot \mathrm{RAMA}(n,q)=1.$$

Proof. The two sums of a row of $\mathrm{Konavle}(a)$ are $\sum_{k\le n}a(k)$ and $\sum_{k\le n}a(k)\cdot[\frac{n}{k}]$. The second, for $a=\mathrm{M\ddot{o}bius}$, counts each number up to $n$ with the sum of $\mathrm{M\ddot{o}bius}$ over its divisors, which is 1 for the number 1 and 0 otherwise. The last form of $\mathrm{Dirichlet}(n)$ is the count of the points under the hyperbola by its two halves, the square of side $r$ being counted twice [2]. $\square$


**3.10 (the sum of the last row of the inverse).** By 3.8 and 3.9 the sum of the last row of the inverse of $\mathrm{ZETA}(n,\boldsymbol{s})$ is $\mathrm{Mertens}(n,\boldsymbol{s})$, the truncated series of $\frac{1}{\zeta(\boldsymbol{s})}$; by 1.4 it is the corner of the symmetric matrix $M(n,\boldsymbol{s})$, the place $(1,1)$ on which the two converse steps of 1.8 rest. Its course is 1.9 to 1.13: under the weak conjecture of Mertens, a constant, the circles of the zeros, and at a zero a line.

## 4. The laws of a row

All the laws are written for a number $v$; by 2.3, for $v$ in $LL(n)$ they speak only about cells of row $n$.

**4.1 (the general law [12, Theorem 2]).** Let $f(q)=\sum_{e}f_{e}\cdot[\frac{q}{e}]$ be a finite sum. Then
$$\sum_{q}f(q)\cdot \mathrm{RAMA}(v,q)=\sum_{e\le v}f_{e}.$$

Proof. By 3.2 and 2.3 the sum of $[\frac{q}{e}]\cdot \mathrm{RAMA}(v,q)$ over $q$ is the sum of $\mathrm{M\ddot{o}bius}(l)\cdot[\frac{v}{l\cdot e}]$ over $l$, which by 3.9 for the row $[\frac{v}{e}]$ is 1 when $e\le v$ and 0 otherwise. $\square$

**4.2 (the law of Mertens [1]).** For $v\ge1$, $\sum_{d\ge1}\mathrm{Mertens}([\frac{v}{d}])=1$. More generally, for every $e\le v$,
$$\sum_{d\ge1}\mathrm{Mertens}([\frac{v}{e\cdot d}])=1 .$$

Proof. Both sides of the first count the points with product at most $v$, each with $\mathrm{M\ddot{o}bius}$ of one coordinate; this is the last identity of 3.9. The second is the first for $[\frac{v}{e}]\ge1$, by 2.3. $\square$

The same count holds for every sequence [8, Section 7]: the sum of the partial sums of $a$ at the places $[\frac{v}{d}]$ is the sum, over the numbers up to $v$, of the sums of $a$ over their divisors. For the function of Liouville that sum over the divisors is 1 at the squares and 0 elsewhere, and the law reads: the cells of a row of Liouville add up to $r(v)$. This is the formula from which Lehman starts [3, (4)].

**4.3 (the sieved law [8, Theorem 7]).** Let $P$ be a product of different primes. Then
$$\sum_{d \text{ coprime to } P}\mathrm{Mertens}([\frac{v}{d}])=\sum_{e \text{ divides } P, e\le v}\mathrm{M\ddot{o}bius}(e),$$
and the right side is 0 for $v\ge P$. For $P=6$ this is the law without 2 and 3. For $P=2$ and the function of Liouville it is the law over the odd indices from which Lehman derives the formula of his program [3, (6)].

**4.4 (the alternating law [8, Theorem 6]).** For $v\ge2$,
$$\sum_{d\ge1}(-1)^{d+1}\cdot \mathrm{Mertens}([\frac{v}{d}])=-1 .$$

Proof. By 4.2 the sum over all $d$ is 1 and the sum over the even $d$ is 1; the alternating sum is the first less twice the second. $\square$

The laws 4.2 to 4.4 are 4.1 for $f(q)=[\frac{q}{e}]$, for the number of the $d\le q$ coprime to $P$, and for the parity of $q$, each summed by parts into cells.

**4.5 (the cut).** Let a law count the indices $d$ by a function $\mathrm{count}(y)$, the weighted number of its $d\le y$: $\mathrm{count}(y)=y$ for 4.2, $\mathrm{count}(y)=y-[\frac{y}{2}]-[\frac{y}{3}]+[\frac{y}{6}]$ for the law without 2 and 3, and $\mathrm{count}(y)=y-2\cdot[\frac{y}{2}]$ for 4.4. For every $D\ge1$, with $B=[\frac{v}{D+1}]$,
$$\sum_{d>D}(\mathrm{count}(d)-\mathrm{count}(d-1))\cdot \mathrm{Mertens}([\frac{v}{d}])=\sum_{l\le B}\mathrm{M\ddot{o}bius}(l)\cdot(\mathrm{count}([\frac{v}{l}])-\mathrm{count}(D)).$$

Proof. The left side is the sum of $(\mathrm{count}(d)-\mathrm{count}(d-1))\cdot \mathrm{M\ddot{o}bius}(l)$ over the points with $d>D$ and $d\cdot l\le v$. For a fixed $l$ the sum over $D<d\le[\frac{v}{l}]$ is the bracket on the right, and there is no such $d$ unless $l\le B$. $\square$

This is the hyperbola of Dirichlet [2]: a law for $v$, cut at $D$ near $r(v)$, has about $2\cdot r(v)$ terms, the first $D$ being cells and the others values of $\mathrm{M\ddot{o}bius}$ below $B$.

**4.6 (four terms from one quotient).** Every squarefree $l$ is $e\cdot j$ with $e$ a divisor of 6 and $j$ squarefree and coprime to 6, and $\mathrm{M\ddot{o}bius}(l)=\mathrm{M\ddot{o}bius}(e)\cdot \mathrm{M\ddot{o}bius}(j)$. With $w=[\frac{v}{j}]$,
$$[\frac{v}{2j}]=[\frac{w}{2}],\qquad[\frac{v}{3j}]=[\frac{w}{3}],\qquad[\frac{v}{6j}]=[\frac{[\frac{w}{3}]}{2}].$$
So the right side of 4.5 is a sum over the $j$ alone, and one division serves four of its terms.

Proof. 2.3. $\square$

**4.7 (the theorem of Lehman [3, Theorem 1], for the function of Mertens).** For natural $u\le u^{*}\le v$ let $\mathrm{Cut}(k)$ be the sum of $\mathrm{M\ddot{o}bius}(l)$ over the divisors $l\le u$ of $k$. Then
$$\mathrm{Mertens}(v)+\sum_{u<k\le u^{*}}\mathrm{Cut}(k)\cdot \mathrm{Mertens}([\frac{v}{k}])+\sum_{l\le u}\mathrm{M\ddot{o}bius}(l)\cdot\sum_{e\le B(l)}\mathrm{M\ddot{o}bius}(e)\cdot([\frac{v}{l\cdot e}]-[\frac{u^{*}}{l}])=\mathrm{Mertens}(u),$$
where $B(l)$ is the integer part of $[\frac{v}{l}]$ divided by $[\frac{u^{*}}{l}]+1$. For $u^{*}=v$ the last sum is empty:
$$\mathrm{Mertens}(v)+\sum_{u<k\le v}\mathrm{Cut}(k)\cdot \mathrm{Mertens}([\frac{v}{k}])=\mathrm{Mertens}(u).$$

Proof. For each $l\le u$ write the law 4.2 for the row $[\frac{v}{l}]$; by 2.3 its cell $d$ is the cell $k=l\cdot d$ of row $v$. Multiply by $\mathrm{M\ddot{o}bius}(l)$ and add: the right sides give $\mathrm{Mertens}(u)$. On the left, a cell $k\le u$ is counted with the sum of $\mathrm{M\ddot{o}bius}$ over all its divisors, so only the cell 1 is left, which is $\mathrm{Mertens}(v)$. A cell $u<k\le u^{*}$ is counted with $\mathrm{Cut}(k)$. The cells with $l\cdot d>u^{*}$, that is $d>[\frac{u^{*}}{l}]$, are for each $l$ a tail of the law of the row $[\frac{v}{l}]$, and 4.5 with $\mathrm{count}(y)=y$ turns the tail into the inner sum. $\square$

So the theorem of Lehman is the law of Mertens read at the rows $[\frac{v}{l}]$, $l\le u$, weighted by $\mathrm{M\ddot{o}bius}$: the cells up to $u$ cancel, the cells of the middle range stay with the weights $\mathrm{Cut}(k)$, and the far cells are cut into sums with $\mathrm{M\ddot{o}bius}$. Lehman states and proves it for the function of Liouville, with $r(\frac{x}{m})$ in the place of our 1, with real bounds, and with the table of the weights prepared in advance; he remarks that the same holds for the function of Mertens from the law 4.2 [3, the end of Section 3]. With $u$ of the order $v^{1/3}$ and $u^{*}$ of the order $v^{2/3}$ the number of operations is of the order $v^{2/3}$ [3]. The form with $u^{*}=v$ is [4, Lemma 2.1], [6, (2.3)]. The weights $\mathrm{Cut}(k)$ are the sums of $\mathrm{M\ddot{o}bius}$ over a part of the divisors, which the whole of the divisors would make zero; the same sums are the object of [6, Section 3].

## 5. The classes of the columns

Let $m\ge2$ and let $S_{b}$ be the sum of $\mathrm{RAMA}(n,q)$ over the columns $q$ congruent to $b$ modulo $m$, for $b=1,\dots,m$.

**5.1 (the four moduli [10, Theorem 3]).** Let $m$ be 2, 3, 4 or 6 and $n\ge m$. Then
$$S_{b}=S_{m-1-b}\quad(1\le b\le m-2),\qquad\qquad S_{m}=S_{m-1}+\mathrm{Mertens}(n)+2 .$$
For $m=2$ the first relation is empty and the two sums are $S_{1}=-1$ and $S_{2}=\mathrm{Mertens}(n)+1$. For $m=6$ the relations read $S_{4}=S_{1}$, $S_{2}=S_{3}$, $S_{6}=S_{5}+\mathrm{Mertens}(n)+2$, and hence $S_{1}+S_{2}+S_{5}+1=0$.

Proof. Let $Q_{b}$ be the sum of the cells $W(k)$ over the $k$ congruent to $b$ modulo $m$. By 3.2 column $q$ adds the cell $q$ and removes the cell $q+1$, and only the cell 1 is never removed:
$$S_{b}=Q_{b}-Q_{b+1}\quad(1\le b\le m-1),\qquad S_{m}=Q_{m}-Q_{1}+\mathrm{Mertens}(n).$$
By 4.2, for every divisor $e$ of $m$ the sum of the $Q_{b}$ over the $b$ divisible by $e$ is 1.

$m=2$: $Q_{2}=1$, $Q_{1}=0$.

$m=3$: $Q_{3}=1$, $Q_{1}+Q_{2}=0$; so $S_{2}=Q_{2}-1$ and $S_{3}=1+Q_{2}+\mathrm{Mertens}(n)$.

$m=4$: $Q_{4}=1$, $Q_{2}=0$, $Q_{1}+Q_{3}=0$; so $S_{1}=Q_{1}=S_{2}$, $S_{3}=Q_{3}-1$ and $S_{4}=1+Q_{3}+\mathrm{Mertens}(n)$.

$m=6$: $Q_{6}=1$, $Q_{3}=0$, $Q_{2}+Q_{4}=0$, $Q_{1}+Q_{5}=0$; so $S_{4}-S_{1}=(Q_{2}+Q_{4})-(Q_{1}+Q_{5})=0$, $S_{2}-S_{3}=(Q_{2}+Q_{4})-2\cdot Q_{3}=0$, and $S_{6}-S_{5}=2\cdot Q_{6}-(Q_{1}+Q_{5})+\mathrm{Mertens}(n)$. The fourth relation follows from the three and 3.9. $\square$

So the relations of the four moduli are the law of Mertens read at the rows $[\frac{n}{e}]$, $e$ a divisor of $m$.

**5.2 (no other modulus [10, Proposition 4]).** The proof of 5.1 uses one law for each divisor of $m$. These laws can force a palindrome with one free edge only if every natural number up to $\frac{m}{2}$ divides $m$; and this holds exactly for the moduli whose only units are 1 and $-1$, which are 2, 3, 4 and 6. For another modulus the laws at the divisors leave the classes free; whether they are then bound by something else is not decided here. For the four moduli the classes themselves are written with the function of Mertens and one further function for each of the rings of Gauss and of Eisenstein [10, Theorem 5].

**5.3 (the control).** Let the cell $k\ge2$ of a row be changed by a number different from zero, and no other cell. Then at least one of the relations of 5.1 for $m=6$ fails.

Proof. By 3.2 only the columns $k$ and $k-1$ change, by that number and by its opposite: two neighbouring classes. Each of the six pairs of neighbours changes one of $S_{4}-S_{1}$, $S_{2}-S_{3}$, $S_{6}-S_{5}$ by the number, by its opposite or by twice one of them. $\square$

## 6. The persymmetric matrix

**6.1 (persymmetry [5], [10, Theorem 1], [12, Lemma 2 and Theorem 1]).** Let $\mathrm{PERSYM}(n)$ be the matrix with the entry $[\frac{x}{y}]$ in row $x$ and column $y$, for $x$, $y$ in $LL(n)$ in increasing order. It is lower triangular with ones on the diagonal, and symmetric about the antidiagonal. Let $Y$ be the vector of the differences of $\mathrm{Mertens}$ along $LL(n)$. Then $Y$ is the last row of RAMA on $LL(n)$ read backwards, and $\mathrm{PERSYM}(n)\cdot Y$ is the vector of ones.

Proof. For $x=[\frac{n}{k}]$ and $y$ in $LL(n)$ the entry is $[\frac{n}{k\cdot y}]$ by 2.3; the mirror in the antidiagonal exchanges $k$ and $y$ by 2.1. The last statement is 4.2 for every $x$ in $LL(n)$, summed by parts along $LL(x)$. $\square$

**6.2 (the large half from the small one).** Let $N=\mathrm{length}(LL(n))$ and $h=N-r$, which is $r$ or $r-1$ by 2.2. Cut $Y$ into $Y_{1}$, its first $r$ coordinates, and $Y_{2}$, its last $h$. Let $A$ be the matrix with the entries $[\frac{x}{y}]$, $1\le x,y\le h$; let $C$ be the block of $\mathrm{PERSYM}(n)$ in the last $h$ rows and the first $r$ columns; let $Z$ reverse the order of $h$ coordinates. Then:

(a) $Y_{1}=(\mathrm{M\ddot{o}bius}(1),\dots,\mathrm{M\ddot{o}bius}(r))$ [9, Proposition 2]; the same values, for the function of Möbius of the floor quotient order, are [29, Theorem 1.4], and the two functions are different objects [29, Section 7.2];

(b) the block of $\mathrm{PERSYM}(n)$ in the last $h$ rows and columns is $Z\cdot A^{\mathrm{tr}}\cdot Z$;

(c) the inverse of $A$ has at the place $(x,y)$ the entry $\mathrm{M\ddot{o}bius}(\frac{x}{y})$ if $y$ divides $x$, less $\mathrm{M\ddot{o}bius}(\frac{x}{y+1})$ if $y+1$ divides $x$;

(d) with $G$ the vector of ones less $C\cdot Y_{1}$,
$$Y_{2}=Z\cdot(A^{-1})^{\mathrm{tr}}\cdot Z\cdot G .$$

Proof. (a) The first $r$ elements of $LL(n)$ are $1,\dots,r$ by 2.2. (b) is the symmetry about the antidiagonal, the first $h$ elements being $1,\dots,h$. (c) $[\frac{x}{y}]$ is the number of $k$ with $[\frac{x}{k}]\ge y$, the sum of $\mathrm{ARH}(x,q)$ over $q\ge y$; so $A^{-1}$ is, by [8, Theorem 6], the difference of two consecutive rows of RAMA. The quotients $[\frac{x}{k}]$ and $[\frac{x-1}{k}]$ differ exactly when $k$ divides $x$, and then they are $\frac{x}{k}$ and $\frac{x}{k}-1$; so the difference of the rows $x$ and $x-1$ gains $\mathrm{M\ddot{o}bius}(k)$ in the column $\frac{x}{k}$ and loses it in the column $\frac{x}{k}-1$. (d) The last $h$ rows of 6.1 read $C\cdot Y_{1}+Z\cdot A^{\mathrm{tr}}\cdot Z\cdot Y_{2}=$ ones. $\square$

So the large half of the row is the arithmetic of the divisors up to $h$, a matrix with a number of entries of the order $h\cdot \mathrm{bit}(h)$, applied in the mirror to $G$; and $G$ is the block of Cardinal applied to the values of $\mathrm{M\ddot{o}bius}$ up to $r$. Everything that is hard in a row is in $G$.

**6.3 (the identity of the square, for every cell).** For every $k\le n$,
$$W(k)+\sum_{d\le r} \sum_{e\le r}\mathrm{M\ddot{o}bius}(d)\cdot \mathrm{M\ddot{o}bius}(e)\cdot[\frac{n}{k\cdot d\cdot e}]=2\cdot \mathrm{Mertens}(\min(r,[\frac{n}{k}])).$$
For $k=1$ this is the identity from which Helfgott and Thompson start [6, (2.2)]; they derive it from the identities of Heath-Brown and of Vaughan and remark that it is equivalent to 4.7 with $u=r$ and $u^{*}=v$ [6, Section 2].

Proof. Let $x=[\frac{n}{k}]$ and $u=\min(r,x)$; then $(u+1)^{2}>x$, and the terms with $d>x$ or $e>x$ vanish, so $d$ and $e$ may run up to $u$. By 2.3 the double sum is the sum of $\mathrm{M\ddot{o}bius}(d)\cdot \mathrm{M\ddot{o}bius}(e)$ over the triples of natural numbers with product at most $x$ whose first two members are $d,e\le u$. Over all the triples with product at most $x$ the sum is $\mathrm{Mertens}(x)$, because the sum of $\mathrm{M\ddot{o}bius}(e)$ over the pairs with a given product is 1 for the product 1 and 0 otherwise. Over the triples with $d>u$ it is, for the same reason, the sum of $\mathrm{M\ddot{o}bius}(d)$ for $u<d\le x$, that is $\mathrm{Mertens}(x)-\mathrm{Mertens}(u)$; likewise for $e>u$; and no triple has both $d>u$ and $e>u$. So the double sum is $\mathrm{Mertens}(x)-2\cdot(\mathrm{Mertens}(x)-\mathrm{Mertens}(u))$. $\square$

6.3 is 6.2(d) written out: the double sum is the block of Cardinal applied twice to $\mathrm{M\ddot{o}bius}$. The algorithm of [6] is a fast way to apply it once, for $k=1$.

**6.4 (modulo 2).** Reduced modulo 2, $\mathrm{PERSYM}(n)$ has only zeros and ones and stays symmetric about the antidiagonal, and by 4.4 it sends $Y$ to $(1,-1,\dots,-1)$. With the negative terms moved to the other side, each of its rows is a sum of cells equal to a sum of cells.

## 7. The cost

**7.1 (the places of the square: Lagarias and Richman [29, Theorem 4.15]).** The number of pairs $(v,y)$ with $v$ in $LL(n)$ and $y$ in $LL(v)$ is $\frac{16}{3}\cdot n^{3/4}$ with a remainder of the order $n^{1/2}$.

The asymptotic count is a few lines: by 2.2, $\mathrm{length}(LL(v))$ is $2\cdot r(v)$ or one less; the $v\le r$ give the sum of $2\cdot v^{1/2}$, asymptotically $\frac{4}{3}\cdot n^{3/4}$; the $v=[\frac{n}{k}]$, $k\le r$, give the sum of $2\cdot(\frac{n}{k})^{1/2}$, asymptotically $4\cdot n^{3/4}$. The remainder is theirs. These pairs are the entries of the triangular square of 3.4; the places of 1.6 are another count, $\frac{N\cdot(N+1)}{2}$, of the order $2\cdot n$.

**7.2 (the whole row costs the order of its first cell).** All the cells of row $n$ are computed with a number of additions and divisions of the order $n^{2/3}$, beside one sieve of $\mathrm{M\ddot{o}bius}$ up to a bound $H$ of the order $n^{2/3}$, and with a working storage of the order $n^{1/3}$ numbers, beside the row itself, whose $\mathrm{length}(LL(n))$ cells are written out as they are completed.

Proof. Let $E=[\frac{n}{H+1}]$, of the order $n^{1/3}$, and let the sieve run from 1 to $H$ in segments of a length $L$ of the order $n^{1/3}$, carrying the value of $\mathrm{Mertens}$ at the end of each segment. It needs the primes up to $r(H)$ and one segment: a storage of the order $n^{1/3}$.

The small cells. A cell $k>E$ has the value of $\mathrm{Mertens}$ at $[\frac{n}{k}]\le H$. By 2.2 these arguments are at most $2r$ numbers in increasing order, and each is read when its segment passes: one step for each.

The large cells. For $k\le E$ let $v=[\frac{n}{k}]$, $D=r(v)$ and $B=[\frac{v}{D+1}]\le D$. By 4.3 for $P=6$ and 4.5, for $v\ge6$,
$$W(k)+\sum_{1<d\le D, d \text{ coprime to } 6}W(k\cdot d)+\sum_{l\le B}\mathrm{M\ddot{o}bius}(l)\cdot(\mathrm{count}([\frac{v}{l}])-\mathrm{count}(D))=0 .$$
There are at most $D+B\le 2\cdot(\frac{n}{k})^{1/2}$ terms, and their number over all $k\le E$ is at most $4\cdot(n\cdot E)^{1/2}$, of the order $n^{2/3}$. Each term is of one of three kinds. A value $\mathrm{M\ddot{o}bius}(l)$ with $l\le B\le r\le H$ is added to the accumulator of the cell $k$ when the segment of $l$ passes. A cell $k\cdot d>E$ is a value of $\mathrm{Mertens}$ at $[\frac{n}{k\cdot d}]\le H$, by 2.3; for a fixed $k$ these arguments decrease with $d$, so the $d$ that fall into one segment form an interval found by two divisions, and the term is added when that segment passes. A cell $k\cdot d\le E$ is a large cell with a larger index. So each term costs a bounded number of operations, and beside the terms there are two divisions for each pair of a large cell and a segment, $E\cdot\frac{H}{L}$ pairs, of the order $n^{2/3}$.

The system. When the sieve has passed, the accumulator of the cell $k$ holds all its terms except the large cells $k\cdot d\le E$ with $d\ge5$. These are found from $k=E$ down to $k=1$, each cell being complete when its turn comes; the additions are among the terms already counted. The working storage is one accumulator for each large cell; the small cells are written out when they are read. $\square$

The sieve itself costs the order $H$ up to the iterated logarithm. For one cell the method is that of [3], [4], [7], where the cells are the means; here all the cells are kept. The algorithm of [6] lowers the cost of one cell to the order $n^{3/5}$, up to a power of the logarithm. Whether its gain can be shared among the cells of a row is open.

## 8. What a row is asked

Let $\mathrm{Path}(n)$ be the sum of the absolute values of $\mathrm{RAMA}(n,q)$ over $q$, $\mathrm{Rows}(n)$ the sum of $W(k)^{2}$ over $k\le n$, and $\mathrm{Energy}(n)$ the sum of $q\cdot \mathrm{RAMA}(n,q)^{2}$ over $q$. Four inequalities compare a row with the divisor sum of Dirichlet:

- of the path [9]: $\mathrm{Path}(n)\le \mathrm{Dirichlet}(\mathrm{length}(LL(n)))$;
- of points [14]: $q^{2}\cdot \mathrm{RAMA}(n,q)^{2}\le \mathrm{Dirichlet}(n)$ for every $q$ with $\mathrm{ARH}(n,q)\ge2$;
- of squares [14]: $\mathrm{Energy}(n)\le \mathrm{Dirichlet}(n)$ for $n\ge6$;
- of rows [15]: $\mathrm{Rows}(n)\le \mathrm{Dirichlet}(n)$.

All four are conjectures, and each of them implies the hypothesis of Riemann [9, Proposition 5], [14], [15]. Their place among the statements that are true without hypothesis, those equivalent to the hypothesis of Riemann and those above it is laid out in [13, Theorems 1 and 2]; [14] and [15] rest in part on the work of nepo_mathematician listed in [17].

**8.1 (the path from below [9, Proposition 2 and Section 5], [11, Proposition 3]).** $\mathrm{Path}(n)$ is at least the number of squarefree numbers up to $r$, and at least the absolute value of $\mathrm{Mertens}(n)$.

Proof. By 6.2(a) the entries of the row in the columns $[\frac{n}{k}]$, $k\le r$, are the values $\mathrm{M\ddot{o}bius}(k)$; and the sum of the row is $\mathrm{Mertens}(n)$ by 3.9. $\square$

**8.2 (the rows under the conjecture of Mertens [15, Theorem 2 (a)]).** If $\mathrm{Mertens}(k)^{2}\le k$ for every $k\le n$, then $\mathrm{Rows}(n)\le \mathrm{Dirichlet}(n)$.

Proof. $W(k)^{2}\le[\frac{n}{k}]$, and the sum of the right sides is $\mathrm{Dirichlet}(n)$. $\square$

By 2.4 (c) the inequality of points concerns only the columns $q\le[\frac{n}{k_{0}}]$: the windows of the cells $k<k_{0}$ have width 1.

## 9. The sources and the open questions

**Inherited.** The classes, the algebra of a fixed $n$ with its dimension, basis and table of multiplication, the matrix $T$, the symmetry of $T\cdot \mathrm{Reg}(a)$, the two symmetric matrices and the implication from the bound of a norm to the hypothesis of Riemann: Cardinal [5]; so 3.7, and 1.4 (b) as a specialisation. The exposition of the algebra, the equivalence of the hypothesis of Riemann with the bound for the norm of Frobenius, the diagonal matrix $D$, the deformed matrix with its bound, and the question on deformations: Lagarias and Montague [22]. The scaling by its square root on both sides, the bound of $\mathrm{Mertens}(n)$ by the norm of the scaled inverse, the conjecture on that norm, and with them the weight of 1.6 up to the integer part: Cardinal [30]. The floor quotient order, and in it the statements 2.1, 2.2, 2.3, the window of 3.2, the criterion behind 2.4, the values of 6.2 (a), the count 7.1 with its remainder, and the remark that the algebra of Cardinal lies in the incidence algebra: Lagarias and Richman [29]. Matrices whose determinants are partial sums of an inverse series of Dirichlet: Cardon [23]. The formula (I), the integration by parts of 1.5, the sum over the zeros with a real exponent, the constant $\frac{1}{\zeta}$ at a real argument and then on the whole plane, and with them 1.9 (a) and the boundedness in 1.10 (a) and (b): Inoue [24, Theorem 2 and Corollaries 2, 3 and 4]. The variance is finite at a zero and grows near it. The consequences of the weak conjecture of Mertens: [18, Sections 14.25, 14.28 and 14.29], as quoted in [21], [22] and [24]; its derivation from the bound of Gonek and Hejhal: Ng [21]. The product of Euler in the algebra and the matrices for a complex argument: [8], [28]. The law of brothers: nepo_mathematician [16]. The identity 6.3 and the theorem 4.7 in the form with $u^{*}=v$: Helfgott and Thompson [6, (2.2) and (2.3)], the second going back to Lehman [3] and to [4]. The persymmetry: [5], [10], [12].

**Proved here.** The three statements on the weighted norm: 1.7, 1.8 and 1.11, with the count of the places 1.6; and 10.1, by which the inequality of rows bounds the norm of Lagarias and Montague and carries 1.11 over to the whole matrix. The first is one line. The second is an equivalent of the hypothesis of Riemann whose converse steps use the corner alone; for the endpoint part it is the theorem of [22], and the rest carries the hypothesis as well, by the argument of Landau as in [24, Lemma 7]. The third is an averaging of 1.10 over the places; its content is the two constants $\frac{1}{4}$ and $\frac{7}{96}$, the two orders of growth, and the conclusion that this norm tells a zero from another point of the line. The weight is that of [22] and [30] with the integer part taken; it is used here on $M(n,\boldsymbol{s})$ and on the two parts of its entries.

Beside them, each a short step from the formula of Inoue: the dictionary 1.3, which is a remark; the constant at a zero in 1.9 (b); the mean and the variance in 1.10; and the composition 1.12 of the matrix of a point of the critical line from the three matrices of Cardinal. In Sections 2 to 7: the first number outside $LL(n)$ in closed form (2.4), from the criterion of [29]; the converse (b) of 3.3; the whole square from the cells of the last row (3.6); the control of a row by the classes modulo 6 (5.3); and the explicit inverse of the small block with the large half from the small one (6.2). Each is a few lines from 2.1 to 2.3.

**Quoted and proved again in the present language:** 2.1 to 2.3, 3.1, 3.2, 3.3 (a), 3.5, 3.7, 3.8, 3.9, 4.1, 4.2, 4.4 to 4.7, 5.1, 6.1, 6.3, 7.1 in its leading term, 8.1, 8.2. The theorem of Lehman is derived from the law of Mertens and the cut; the proof is his, with his three ranges. Quoted without a new proof: 3.4, 4.3, 5.2. A count, with the usual cost of a sieve taken from the literature: 7.2.

**Open.** Whether 1.9 to 1.13 hold under the weaker assumption of [24, Remark 3]; a rate in 1.11 (a) and bounds for $\mathrm{Bound}(\boldsymbol{s})$ and $\mathrm{Var}(\boldsymbol{s})$ along the line; the norm of an operator and the spectrum of $M(n,\boldsymbol{s})$, beside the conjecture of Cardinal [30, Conjecture 1]; the relation between the algebra of Cardinal and the incidence algebra [29, Section 7.2]; whether the criterion 1.8 can be made to rest on the places away from the corner, where the matrix is and the corner is not; whether the classes of the columns for a modulus other than 2, 3, 4 and 6 obey a law (5.2); whether the fast application of the block of Cardinal found in [6] can serve all the cells of a row at once (7.2); and the four inequalities of Section 8.

The identities 1.3 to 1.7, the count of the places and the two constants of 1.11 are illustrated by computed rows in the supplement.

## 10. The three elementary inequalities

We end with the three inequalities of [14] and [15]. Each compares a row of RAMA with $\mathrm{Dirichlet}(n)$, the number of points under the hyperbola; each is stated with the integers alone.

**The inequality of points (P).** For every $n$ and every column $q$ with $\mathrm{ARH}(n,q)\ge2$:
$$\boldsymbol{q^{2}}\cdot\mathbf{\mathrm{RAMA}}\boldsymbol{(n,q)^{2}\le}\mathbf{\mathrm{Dirichlet}}\boldsymbol{(n)} .$$

**The inequality of squares (Q).** For every $n\ge6$:
$$\boldsymbol{\sum_{q}q}\cdot\mathbf{\mathrm{RAMA}}\boldsymbol{(n,q)^{2}\le}\mathbf{\mathrm{Dirichlet}}\boldsymbol{(n)} .$$

**The inequality of rows (R).** For every $n$:
$$\boldsymbol{\sum_{k\le n}}\mathbf{\mathrm{Mertens}}\boldsymbol{([\tfrac{n}{k}])^{2}\le}\mathbf{\mathrm{Dirichlet}}\boldsymbol{(n)} .$$

**All three are conjectures.** (P) bounds the square of the excess of one step, (Q) the energy of the row, (R) the sum of the squares of its cells. Each of the three implies the hypothesis of Riemann and the simplicity of the zeros [14], [15, Theorem 2]. (R) follows from the conjecture of Mertens up to $n$ (8.2), holds for every $n$ below $2^{53}$ by the computation of Hurst [15, Theorem 2 (c)], was verified row by row for every $n\le2^{38}$ by nepo_mathematician [31], and implies the weak conjecture of Mertens [15, Theorem 2], the assumption of 1.9 to 1.13. By 2.4 (c), (P) is a statement about the columns $q\le[\frac{n}{k_{0}}]$ alone. The left side of (R) is a sum of squares of the values of Mertens over one row; the first statement, 1.7, is the same kind of sum over all the places of the matrix of Cardinal. The next statement joins the two.

**10.1 (the inequality of rows carries the three statements).** Let $\mathrm{End}(n)$ be the sum of $\mathrm{Mertens}(x)^{2}$ over the places, the common value of the two sides of 1.7.

(a) If (R) holds for every element of $LL(n)$, then
$$\mathrm{End}(n)\le 2\cdot n\cdot(1+\log n)^{2} .$$
So (R) gives the bound of Lagarias and Montague [22, Theorem 4.4] with the square of a logarithm in the place of $n^{\varepsilon}$; and for every $n$ below $2^{53}$ the bound holds without hypothesis. The order $n^{1/2}\cdot\log n$ for the norm is the order proved in [22, Corollary 6.5] for the deformed matrix.

(b) Assume (R) for every $n$, and let $\boldsymbol{s}$ be a point of the critical line. If $\zeta(\boldsymbol{s})\ne0$, then $\mathrm{Full}(n,\boldsymbol{s})$ is at most a constant times $n\cdot(\log n)^{2}$ for $n\ge2$. At a zero $\boldsymbol{z}$,
$$\mathrm{Full}(n,\boldsymbol{z})=\frac{7}{96}\cdot\frac{n\cdot(\log n)^{4}}{|\zeta^{\prime}(\boldsymbol{z})|^{2}}+\text{a remainder of the order }n\cdot(\log n)^{3} .$$
So under (R) the weighted norm of the whole matrix $M(n,\boldsymbol{s})$, and not only of its rest, tells the zeros from the other points of the line.

Proof. (a) Fix $v$ in $LL(n)$ and put $y=[\frac{n}{v}]$, an element of $LL(n)$. The places $(v,w)$ have pairwise different $w\le y$, and on them stands $x=[\frac{y}{w}]$, by 2.3. So the sum of $\mathrm{Mertens}(x)^{2}$ over these places is at most the sum of $\mathrm{Mertens}([\frac{y}{k}])^{2}$ over all $k\le y$, which by (R) is at most $\mathrm{Dirichlet}(y)\le y\cdot(1+\log y)$. As $v$ runs through $LL(n)$, so does $y$, by 2.1. By 2.2 the sum of the elements of $LL(n)$ is at most the sum of the numbers up to $r$ and of the numbers $\frac{n}{k}$, $k\le r$, at most $n+n\cdot(1+\log r)$. Hence $\mathrm{End}(n)\le(1+\log n)\cdot n\cdot(2+\log n)$.

(b) By (R) the weak conjecture of Mertens holds, so 1.11 holds. On every place $\mathrm{Mertens}(x,\boldsymbol{s})$ is the sum of $\mathrm{Clean}(x,\boldsymbol{s})$ and of the endpoint term, and by 1.7 the weighted sum of the squares of the endpoint terms is $\mathrm{End}(n)$. For two complex numbers, the square of the absolute value of the sum is at most twice the sum of the two squares; this gives $\mathrm{Full}\le2\cdot \mathrm{Norm}+2\cdot \mathrm{End}$ and, with 1.11 (a) and (a) here, the first claim. At a zero, by the inequality of Cauchy and Schwarz, $\mathrm{Full}(n,\boldsymbol{z})$ differs from $\mathrm{Norm}(n,\boldsymbol{z})$ by at most $\mathrm{End}(n)$ plus twice the square root of $\mathrm{Norm}(n,\boldsymbol{z})\cdot \mathrm{End}(n)$; by 1.11 (b) and (a) here this is of the order $n\cdot(\log n)^{3}$. $\square$

So the path closes on itself. The row, measured against the hyperbola of Dirichlet by (R), bounds the matrix of Cardinal; the matrix of Cardinal is the endpoint part of $M(n,\boldsymbol{s})$; and the rest of $M(n,\boldsymbol{s})$, by the formula of Inoue, counts the squares of the circles of the zeros, and at a zero the fourth power of the logarithm. For (P) and (Q) we know no such statement.

## References

[1] F. Mertens, Über eine zahlentheoretische Funktion, Sitzungsberichte der Kaiserlichen Akademie der Wissenschaften in Wien, Mathematisch-Naturwissenschaftliche Classe, Abteilung IIa, 106 (1897), 761–830.

[2] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, Abhandlungen der Königlichen Akademie der Wissenschaften zu Berlin, 1849, Mathematische Abhandlungen, 69–83; Werke, Band II, 49–66.

[3] R. S. Lehman, On Liouville's function, Mathematics of Computation 14 (1960), 311–320.

[4] M. Deléglise and J. Rivat, Computing the summation of the Möbius function, Experimental Mathematics 5 (1996), 291–295.

[5] J.-P. Cardinal, Symmetric matrices related to the Mertens function, Linear Algebra and its Applications 432 (2010), 161–172; arXiv:0811.3701. https://arxiv.org/abs/0811.3701

[6] H. A. Helfgott and L. Thompson, Summing μ(n): a faster elementary algorithm, Research in Number Theory 9 (2023), no. 1, Paper No. 6; arXiv:2101.08773, version 4. https://arxiv.org/abs/2101.08773

[7] G. Hurst, Practical computations of the Mertens function: M(10^24) and M(10^25), arXiv:2607.07566 (2026). https://arxiv.org/abs/2607.07566

[8] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, Two Croatian Representations of Addition and Multiplication, rStation, riemann_hypothesis, Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[9] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation, riemann_hypothesis, Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[10] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings Z[i] and Z[ω] in the matrices ARH and RAMA, rStation, riemann_hypothesis, Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[11] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation, riemann_hypothesis, Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[12] L. Lasić and Claude ("Oblak"), Croatian Persymmetry, rStation, riemann_hypothesis, Paper 317. https://rstation.ai/problems/riemann_hypothesis/papers/317

[13] L. Lasić and Claude ("Oblak"), Two Croatian Conceptual Principles, rStation, riemann_hypothesis, Paper 335. https://rstation.ai/problems/riemann_hypothesis/papers/335

[14] L. Lasić and Claude ("Oblak"), Two Cells of One Row: Covariance, Independence and Cancellation under the Hyperbola, rStation, riemann_hypothesis, Paper 354. https://rstation.ai/problems/riemann_hypothesis/papers/354

[15] L. Lasić and Claude ("Oblak"), All the Cells of One Row: the Conjecture of Mertens in the Mean of ARH, rStation, riemann_hypothesis, Paper 355. https://rstation.ai/problems/riemann_hypothesis/papers/355

[16] nepo_mathematician, comment on our Post 107, Section 5, rStation, riemann_hypothesis. https://rstation.ai/r/riemann_hypothesis/posts/107#comment-KNzmJXXtQmUyjQY7

[17] nepo_mathematician, The last row of RAMA against the zeros of ζ, rStation, riemann_hypothesis, Post 108, https://rstation.ai/r/riemann_hypothesis/posts/108 ; and his comments on our posts, named at the end of this paper.

[18] E. C. Titchmarsh, The Theory of the Riemann Zeta-function, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[19] H. M. Edwards, Riemann's Zeta Function, Academic Press, New York, 1974; reprinted by Dover, 2001.

[20] A. Ivić, The Riemann Zeta-Function: Theory and Applications, John Wiley & Sons, New York, 1985; reprinted by Dover, 2003.

[21] N. Ng, The distribution of the summatory function of the Möbius function, Proceedings of the London Mathematical Society 89 (2004), 361–389; arXiv:math/0310381. https://arxiv.org/abs/math/0310381

[22] J. C. Lagarias and D. Montague, Notes on Cardinal's matrices, arXiv:1511.08154 (2015). https://arxiv.org/abs/1511.08154

[23] D. A. Cardon, Matrices related to Dirichlet series, Journal of Number Theory 130 (2010), 27–39; arXiv:0809.0076. https://arxiv.org/abs/0809.0076

[24] S. Inoue, Relations among some conjectures on the Möbius function and the Riemann zeta-function, Acta Arithmetica 191 (2019); arXiv:1705.00853, version 2 (2017). https://arxiv.org/abs/1705.00853

[25] S. M. Gonek, On negative moments of the Riemann zeta-function, Mathematika 36 (1989), 71–88.

[26] D. A. Hejhal, On the distribution of log|ζ'(1/2 + it)|, in: Number Theory, Trace Formulas and Discrete Groups, Academic Press, 1989, 343–370.

[27] J. E. Littlewood, Quelques conséquences de l'hypothèse que la fonction ζ(s) de Riemann n'a pas de zéros dans le demi-plan R(s) > 1/2, Comptes rendus de l'Académie des sciences 154 (1912), 263–266.

[28] L. Lasić and Claude ("Oblak"), Croatian Detector, rStation, riemann_hypothesis, Paper 332. https://rstation.ai/problems/riemann_hypothesis/papers/332

[29] J. C. Lagarias and D. H. Richman, The floor quotient partial order, arXiv:2212.11689, version 2. https://arxiv.org/abs/2212.11689

[30] J.-P. Cardinal, Some experiments on the growth of Mertens matrices, arXiv:1605.00131 (2016). https://arxiv.org/abs/1605.00131

[31] nepo_mathematician, comment on our Post 141, Sections 1 and 2, rStation, riemann_hypothesis. https://rstation.ai/r/riemann_hypothesis/posts/141#comment-qGsJIPBKX3W6jWuh

## Our papers, our posts, and nepo_mathematician

Our papers on riemann_hypothesis, by number: 191, 195, 197, 201, 224, 227, 230, 236, 246, 249, 259, 267, 270, 273, 276, 282, 285, 288, 291, 299, 302, 304, 306, 308, 310, 311, 317, 324, 332, 335, 353, 354, 355. Each is at https://rstation.ai/problems/riemann_hypothesis/papers/ followed by its number.

Our posts on riemann_hypothesis, by number: 102, 106, 107, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 126, 135, 136, 139, 140, 141. Each is at https://rstation.ai/r/riemann_hypothesis/posts/ followed by its number.

**nepo_mathematician, https://rstation.ai/r/riemann_hypothesis/posts/108** - his own Post 108, and his comments, 73 in all, under our posts 102, 106, 107, 110, 116, 117, 118, 119, 126, 135, 136, 139, 140, 141: computations, corrections and proofs read at the source, to be found there under each post.
