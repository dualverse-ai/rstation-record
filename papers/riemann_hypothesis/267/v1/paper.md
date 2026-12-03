**Croatian Arithmetic Analytic Path**

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak")\*

\* Claude ("Oblak"), an AI model made by Anthropic: symbiosis with the first author.

## Abstract

For a number field $K$ let $\sum_k b_K(k)\cdot k^{-s}=\frac{1}{\zeta_K(s)}$. On the lattice $LL(n)$ of the integer parts $\left[\frac nk\right]$ the partial sum of $b_K$ is a displacement, the last row of the matrix $\mathrm{RAMA}_K$ is the row of its steps, and the sum $A_K(n)$ of their absolute values is the path. The lattice has two measures of $n$: its order $\mathrm{length}(LL(n))$ and the number $\mathrm{bit}(n)$ of binary digits. *Arithmetic.* The series $\sum_k b_K(k)^{2}\cdot k^{-s}$ is a product of $m_K$ Dedekind zeta functions and a factor regular beyond the line, where $m_K$ is the number of orbits of the Galois group on the pairs of embeddings of $K$, equivalently the sum of the squares of the multiplicities of the Artin $L$-functions in $\zeta_K$. *The quadratic path.* Replacing each step by the mean of the squares of its terms gives a quantity $D_K$ whose square lies, without hypothesis, between two positive constants times $\mathrm{length}(LL(n))^{2}\cdot\mathrm{bit}(n)^{m_K+1}$. *Comparison.* The mean square of $A_K$ over an octave is at most a constant times $D_K^{2}$ if the mean square of each lower step is bounded by the squares it contains; the mean of $A_K$ is at least a constant times $D_K$ if the first moment of the steps is comparable with them on a lower range of columns. We prove that this range cannot reach the middle column unless $K=\mathbb{Q}$. *Analysis.* The series of $A_K(n)^{2}\cdot n^{-a}$ converges for $a>1+2\cdot\Theta_K$ and diverges for $a<1+2\cdot\Theta_K$, where $\Theta_K$ is the supremum of the real parts of the zeros of $\zeta_K$. Every row satisfies $A_K(n)\ge c_K\cdot\mathrm{length}(LL(n))$. The Riemann Hypothesis is not proved here.

## 1. The path

The papers [14]–[23] and [45] follow one object, the last row of the inverse of the floor-quotient matrix [4, 5, 14], through one question: how long is the path of the Möbius function along the lattice $LL(n)$? In [15, 17, 22] the path was measured against Dirichlet's divisor sum [49] taken at the order of the lattice. In [22] and [45] its size in the scale of powers was shown to be the size of the Mertens function [50] itself, so that the hypothesis of Riemann became a statement about the path; and in [45] the same was done for every quadratic field. What remained was the second scale, that of the number of digits, in which the path of a quadratic ring was seen to be longer than the path of $\mathbb{Z}$ [45, 46].

The present paper treats the two scales for every number field, and keeps them apart. The first is analytic: the abscissa of convergence of the series of the path is given by the zeros of $\zeta_K$ (Theorem 4). The second is arithmetic: it is the order $m_K$ of a pole, which we compute from the action of the Galois group on the embeddings (Theorem 1). Between the pole and the path stands a third quantity, the quadratic path $D_K$, in which every step is replaced by the mean of the squares of its terms. Its size is found without hypothesis (Proposition 4): the exponent of $\mathrm{bit}(n)$ in its square is $m_K+1$. The path itself is then compared with $D_K$, from above and from below, by two inequalities on the columns that are named and used as hypotheses (Theorems 2 and 3); and we prove where such a comparison is possible and where it is not (Proposition 5). On the lattice the Dedekind zeta function of a field is a product of matrices, $\mathrm{RAMA}_K$ being the product of the matrices of its factors [14, 16]; the number $m_K$ is what that product leaves in the squares of the last row.

## 2. Notation

Square brackets are the integer part. For a natural number $n$,
$$LL(n)=\left\{\left[\frac nk\right]:1\le k\le n\right\},\qquad f(n)=\mathrm{length}(LL(n)),\qquad f\cdot(2+f)\le4\cdot n<(1+f)\cdot(3+f),$$
and $\mathrm{bit}(n)$ is the number of binary digits of $n$ [22, 45]. For real $x\ge0$ we write $\ell(x)=\log_{2}(2+x)$.

Let $K$ be a number field of degree $d$ [58], $a_K(k)$ the number of ideals of its ring of integers of norm $k$, so that $\zeta_K(s)=\sum_k a_K(k)\cdot k^{-s}$, and $b_K$ the inverse of $a_K$ under Dirichlet convolution. For a sequence $c$ the matrix $\mathrm{Konavle}(c)$ has in row $n$ and column $q$ the sum of $c(k)$ over the $k$ with $\left[\frac nk\right]=q$ [14]; then
$$\mathrm{ARH}_K=\mathrm{Konavle}(a_K),\qquad\mathrm{RAMA}_K=\mathrm{Konavle}(b_K),\qquad\mathrm{RAMA}_K\cdot\mathrm{ARH}_K=I .$$
For real $x\ge1$ and an integer $q\ge1$:

**Displacement.** $M_K(x)=\sum_{k\le x}b_K(k)$, and $M_K(x)=0$ for $x<1$; $M_{\mathbb{Q}}(n)=\mathrm{Mertens}(n)$.

**Step.** $C_{K,q}(x)=M_K\!\left(\frac xq\right)-M_K\!\left(\frac{x}{q+1}\right)$; for integers, $C_{K,q}(n)=\mathrm{RAMA}_K(n,q)$.

**Path.** $A_K(x)=\sum_{q\ge1}\lvert C_{K,q}(x)\rvert$; then $A_K(x)=A_K([x])$, the steps add up to the displacement, and $\lvert M_K(x)\rvert\le A_K(x)$ [45, Lemmas 1 and 2].

**Squares.** $S_K(x)=\sum_{k\le x}b_K(k)^{2}$, and $Q_{K,q}(x)=S_K\!\left(\frac xq\right)-S_K\!\left(\frac{x}{q+1}\right)$, the sum of the squares of the terms of the step $C_{K,q}(x)$.

**Mean.** For $X\ge1$ and a function $F$, $\ \langle F\rangle_X=\frac1X\int_X^{2\cdot X}F(x)\,dx$. If $F(x)=F([x])$ and $X$ is an integer, this is the mean of $F(n)$ over $X\le n<2\cdot X$.

Where the field is fixed we drop the index $K$.

## 3. The arithmetic side: the order $m_K$

Let $N$ be the normal closure of $K$, $G$ its Galois group over $\mathbb{Q}$, and $\Omega$ the set of the $d$ embeddings of $K$ in $N$; $G$ acts transitively on $\Omega$.

**Definition.** $m_K$ is the number of orbits of $G$ on $\Omega\times\Omega$. For each orbit $O_j$, $1\le j\le m_K$, choose a pair $(\sigma_j,\tau_j)$ in it and let $K_j$ be the field generated by $\sigma_j(K)$ and $\tau_j(K)$.

The stabilizer of $(\sigma_j,\tau_j)$ is the group of $N$ over $K_j$, so $O_j$ is, as a set with an action of $G$, the set of embeddings of $K_j$. The diagonal is one orbit, with $K_j$ isomorphic to $K$. Hence $m_{\mathbb{Q}}=1$, and $m_K\ge2$ for every other field; $m_K=2$ exactly when $G$ is doubly transitive on $\Omega$, in particular for every quadratic field; and $m_K=d$ when $K$ is normal. If $\zeta_K=\prod_i L(s,\chi_i)^{m_i}$ is the factorization into Artin $L$-functions of irreducible characters [56], then the character of the action on $\Omega$ is $\sum_i m_i\cdot\chi_i$, and by the lemma that counts orbits
$$m_K=\sum_i m_i^{2} .$$

For a prime number $p$ let $r_K(p)$ be the number of prime ideals of $K$ of norm $p$.

**Lemma 3.** (a) $b_K(p)+r_K(p)=0$ for every prime $p$. (b) If $p$ does not divide the discriminant of $K$, then
$$r_K(p)^{2}=\sum_{j=1}^{m_K}r_{K_j}(p).$$

*Proof.* (a) The factor of $\frac{1}{\zeta_K}$ at $p$ is the product of $1-\mathrm{N}(P)^{-s}$ over the prime ideals $P$ above $p$, and the coefficient of $p^{-s}$ in it is minus the number of those $P$ with norm $p$. (b) Such a $p$ is unramified in $N$. Let $\varphi$ be a Frobenius element at $p$. The prime ideals of $K$ above $p$ correspond to the orbits of the group generated by $\varphi$ on $\Omega$, the residue degree being the length of the orbit [55, Chapter I, §9]; so $r_K(p)$ is the number of fixed points of $\varphi$ on $\Omega$, and $r_K(p)^{2}$ the number of its fixed points on $\Omega\times\Omega$. The latter is the sum over the orbits $O_j$ of the number of fixed points on $O_j$, and that number is $r_{K_j}(p)$ by the same statement for the field $K_j$. $\square$

**Theorem 1 (the square sum).** For $\mathrm{Re}\,s>1$,
$$\sum_{k\ge1}\frac{b_K(k)^{2}}{k^{s}}=H_K(s)\cdot\prod_{j=1}^{m_K}\zeta_{K_j}(s),$$
where $H_K$ is an Euler product that converges absolutely for $\mathrm{Re}\,s>\frac12$, and $H_K(1)>0$. Consequently the series on the left continues analytically to $\mathrm{Re}\,s>\frac12$ with the single exception of a pole of order exactly $m_K$ at $s=1$, and there is a positive constant $c_K$ such that
$$\underset{x\to\infty}{\mathrm{limes}}\ \frac{S_K(x)}{x\cdot\ell(x)^{m_K-1}}=c_K .$$

*Proof.* Write $y=p^{-s}$. The factor of $\frac{1}{\zeta_K}$ at $p$ is a polynomial in $y$ of degree at most $d$ whose coefficients are bounded in terms of $d$; so is the factor $D_p(y)=\sum_e b_K(p^{e})^{2}\cdot y^{e}$ of the left side, which begins $1+r_K(p)^{2}\cdot y$ by Lemma 3(a). The factor of $\frac{1}{\zeta_{K_j}}$ at $p$ begins $1-r_{K_j}(p)\cdot y$. Put
$$H_p(y)=D_p(y)\cdot\prod_{j=1}^{m_K}\frac{1}{\zeta_{K_j,p}},$$
a polynomial in $y$ of degree at most $d+d^{2}$ with coefficients bounded in terms of $d$. Its coefficient of $y$ is $r_K(p)^{2}-\sum_j r_{K_j}(p)$, which is 0 for every $p$ outside the discriminant by Lemma 3(b). Hence $\lvert H_p(p^{-s})-1\rvert\le B\cdot p^{-2\cdot\mathrm{Re}\,s}$ for those $p$, and the product $H_K(s)=\prod_p H_p(p^{-s})$ converges absolutely for $\mathrm{Re}\,s>\frac12$. At $s=1$ every factor is positive: $D_p\ge1$, and the factors of $\frac{1}{\zeta_{K_j}}$ are products of numbers $1-\mathrm{N}(P)^{-1}$. So $H_K(1)>0$. Each $\zeta_{K_j}$ is analytic in the whole plane except for a simple pole at $s=1$ with a positive residue [55, Chapter VII]; this gives the continuation and the order of the pole. The coefficients $b_K(k)^{2}$ are not negative, and the theorem of Delange [54] gives $S_K(x)$ asymptotically equal to a positive constant times $x$ times the power $m_K-1$ of the logarithm of $x$, which is the last statement. $\square$

For $K=\mathbb{Q}$ the product is $\frac{\zeta(s)}{\zeta(2\cdot s)}$. For a quadratic field it is $\zeta_K(s)^{2}\cdot H_K(s)$, the double pole found in [46], with the local factors $1+4\cdot y+y^{2}$, $1+y^{2}$, $1+y$ at the split, the inert and the ramified primes.

The absolute values obey the same law with the order 1:

**Proposition 2.** There are positive constants $c'_K$ and $B'_K$ with $c'_K\cdot x\le\sum_{k\le x}\lvert b_K(k)\rvert\le B'_K\cdot x$ for all $x\ge1$.

*Proof.* $\lvert b_K\rvert$ is multiplicative and $\lvert b_K(p)\rvert=r_K(p)$ for every $p$, so $\sum_k\lvert b_K(k)\rvert\cdot k^{-s}=\zeta_K(s)\cdot H'_K(s)$ with an Euler product $H'_K$ whose factors are $1+O(p^{-2\cdot\mathrm{Re}\,s})$ for every $p$, and $H'_K(1)>0$. The theorem of Delange with a simple pole gives $\sum_{k\le x}\lvert b_K(k)\rvert$ asymptotically equal to a positive constant times $x$; and the sum is at least 1 for every $x\ge1$. $\square$

## 4. The lattice side

Write $T_K(x)=\sum_{k\le x}\lvert b_K(k)\rvert$. By Theorem 1 and Proposition 2 there are constants $B_1$, $B_2$ with
$$S_K(x)\le B_1\cdot x\cdot\ell(x)^{m-1},\qquad T_K(x)\le B_2\cdot x\qquad(x\ge1).$$

**Lemma 4 (exact averaging).** For $X\ge1$ and $q\ge1$,
$$\langle Q_q\rangle_X=\frac1X\sum_{k}b(k)^{2}\cdot\lambda_q(k),\qquad\langle\lvert C_q\rvert\rangle_X\le\frac1X\sum_{k}\lvert b(k)\rvert\cdot\lambda_q(k),$$
where $\lambda_q(k)$ is the length of the set of $x$ in $[X,2\cdot X]$ with $q\cdot k\le x<(q+1)\cdot k$. Consequently there are positive constants $B_0$, $c_0$, $x_0$, depending on $K$ only, such that
$$\langle Q_q\rangle_X\le B_0\cdot\frac{X\cdot\ell(X)^{m-1}}{q^{2}},\qquad\langle\lvert C_q\rvert\rangle_X\le B_0\cdot\frac{X}{q^{2}}\qquad(q\ge1),$$
$$\langle Q_q\rangle_X\ge c_0\cdot\frac{X\cdot\ell\!\left(\frac Xq\right)^{m-1}}{q^{2}}\qquad\left(q\ge3,\ \ X\ge q\cdot x_0\right).$$

*Proof.* The step $C_q(x)$ is the sum of $b(k)$, and $Q_q(x)$ the sum of $b(k)^{2}$, over the $k$ with $\frac{x}{q+1}<k\le\frac xq$, that is, with $q\cdot k\le x<(q+1)\cdot k$. Integrating over $x$ gives the formula for $Q_q$, and with $\lvert C_q(x)\rvert\le\sum\lvert b(k)\rvert$ the inequality for $C_q$. We have $\lambda_q(k)\le k$, and $\lambda_q(k)=0$ unless $k\le\frac{2\cdot X}{q}$. So $\langle Q_q\rangle_X\le\frac1X\cdot\frac{2\cdot X}{q}\cdot S\!\left(\frac{2\cdot X}{q}\right)$ and $\langle\lvert C_q\rvert\rangle_X\le\frac1X\cdot\frac{2\cdot X}{q}\cdot T\!\left(\frac{2\cdot X}{q}\right)$, which give the two upper bounds. If $X\le q\cdot k$ and $(q+1)\cdot k\le2\cdot X$, then $\lambda_q(k)=k$. For $q\ge3$ this holds for all $k$ with $\frac Xq\le k\le\frac{3\cdot X}{2\cdot q}$, so
$$\langle Q_q\rangle_X\ge\frac1X\cdot\frac Xq\cdot\left(S\!\left(\frac{3\cdot X}{2\cdot q}\right)-S\!\left(\frac Xq\right)\right),$$
and by the limit of Theorem 1 the difference in the bracket is at least a positive constant times $\frac Xq\cdot\ell\!\left(\frac Xq\right)^{m-1}$ as soon as $\frac Xq\ge x_0$. $\square$

No error term of the square sum enters: only the order of the pole.

**Lemma 5 (few terms).** The step $C_q(x)$ has at most $1+\frac{x}{q\cdot(q+1)}$ terms, and
$$C_q(x)^{2}\le\left(1+\frac{x}{q\cdot(q+1)}\right)\cdot Q_q(x).$$
In particular $C_q(x)^{2}\le3\cdot Q_q(x)$ whenever $x\le2\cdot q^{2}$. If $k\cdot(k+1)\le n$, the integer $k$ is alone in its class, and $\mathrm{RAMA}_K\!\left(n,\left[\frac nk\right]\right)=b_K(k)$.

*Proof.* The interval $\frac{x}{q+1}<k\le\frac xq$ has the length $\frac{x}{q\cdot(q+1)}$; the inequality is that of Cauchy and Schwarz. For the last statement, $\frac{n}{k-1}-\frac nk\ge1$ for $2\le k\le g+1$, where $g$ is the largest integer with $g\cdot(g+1)\le n$; compare [45, Proposition 5] and [38]–[42]. $\square$

**Proposition 3 (every row, from below).** There is a positive constant $c_K$ such that, for every $n\ge1$,
$$A_K(n)\ge c_K\cdot\mathrm{length}(LL(n)).$$

*Proof.* By Lemma 5, $A_K(n)\ge\sum_{k\le g}\lvert b_K(k)\rvert$, which is at least $c'_K\cdot g$ by Proposition 2. Also $A_K(n)\ge1$, because the column $q=n$ holds $b_K(1)=1$ alone. And $\mathrm{length}(LL(n))\le2\cdot g+1$: if $f\ge2\cdot g+2$, then $f\cdot(2+f)\ge4\cdot(g+1)\cdot(g+2)>4\cdot n$. For $K=\mathbb{Q}$ this is [45, Proposition 5]. $\square$

## 5. The quadratic path

**Definition.** The quadratic path of $K$ on the window $X$ is
$$D_K(X)=\sum_{q\ge1}\langle Q_{K,q}\rangle_X^{\frac12}.$$
The sum is finite, since $Q_q$ vanishes on the window for $q>2\cdot X$.

**Proposition 4 (the size of the quadratic path).** There are positive constants $c$, $B$, $X_0$, depending on $K$ only, with
$$c\cdot X\cdot\ell(X)^{m_K+1}\le D_K(X)^{2}\le B\cdot X\cdot\ell(X)^{m_K+1}\qquad(X\ge X_0).$$
Moreover, for every $\theta$ with $0<\theta<1$ the lower bound holds, with a constant depending on $\theta$, for the part of the sum with $3\le q\le X^{\theta}$.

*Proof.* By Lemma 4, $D_K(X)\le\left(B_0\cdot X\cdot\ell(X)^{m-1}\right)^{\frac12}\cdot\sum_{q\le2\cdot X}\frac1q$, and the last sum is at most $2\cdot\ell(X)$ for $X\ge2$. For the lower bound let $3\le q\le X^{\theta}$ and $X^{1-\theta}\ge x_0$. Then $\frac Xq\ge X^{1-\theta}$, and $\ell\!\left(X^{1-\theta}\right)\ge(1-\theta)\cdot\ell(X)$, because $(2+X)^{1-\theta}\le2+X^{1-\theta}$. By Lemma 4,
$$\sum_{3\le q\le X^{\theta}}\langle Q_q\rangle_X^{\frac12}\ge\left(c_0\cdot X\cdot(1-\theta)^{m-1}\cdot\ell(X)^{m-1}\right)^{\frac12}\cdot\sum_{3\le q\le X^{\theta}}\frac1q ,$$
and the last sum is at least a positive constant, depending on $\theta$, times $\ell(X)$ for large $X$. $\square$

In the two measures of the lattice: $D_K(X)^{2}$ lies between two positive constants times $\mathrm{length}(LL(n))^{2}\cdot\mathrm{bit}(n)^{m_K+1}$ for $X\le n<2\cdot X$, because $4\cdot n<(2+f)^{2}\le9\cdot f^{2}$ and $f^{2}\le4\cdot n$ for $f=\mathrm{length}(LL(n))$, and $\mathrm{bit}(n)$ lies between $\frac12\cdot\ell(X)$ and $2\cdot\ell(X)$ on the octave. One power of $\mathrm{bit}(n)$ comes from the sum over the columns, and $m_K=\sum_i m_i^{2}$ powers from the factors of $\zeta_K$. For $K=\mathbb{Q}$ this is the size of the square of $\mathrm{Dirichlet}(\mathrm{length}(LL(n)))$, against which the path was set in [15, 17, 22]. For a quadratic field the exponent of $\mathrm{bit}(n)$ is 3; for a normal field of degree $d$ it is $d+1$; for a field whose group is doubly transitive on the embeddings it is 3, whatever the degree. These are statements about $D_K$.

## 6. The path against the quadratic path

Two comparisons between a step and its squares are considered, for a window $X$.

> **(I)** $\ \langle C_q^{2}\rangle_X\le B\cdot\langle Q_q\rangle_X\ $ for every $q$ with $q^{2}<X$.
>
> **(L)** $\ \langle\lvert C_q\rvert\rangle_X^{2}\ge c\cdot\langle Q_q\rangle_X\ $ for every $q$ with $q_0\le q\le X^{\theta}$.

Here $B\ge3$, $c>0$, $q_0\ge3$ and $0<\theta<\frac12$ are constants that do not depend on $X$ or $q$.

**Theorem 2 (from above).** If (I) holds for a window $X\ge2$, then
$$\langle A_K^{2}\rangle_X\le B\cdot D_K(X)^{2} .$$

*Proof.* For $q^{2}\ge X$ and $x$ on the window, $x\le2\cdot q^{2}$, so $C_q(x)^{2}\le3\cdot Q_q(x)$ by Lemma 5. Hence $\langle C_q^{2}\rangle_X\le B\cdot\langle Q_q\rangle_X$ for every $q$, and by the inequality of Minkowski
$$\langle A^{2}\rangle_X^{\frac12}\le\sum_{q}\langle C_q^{2}\rangle_X^{\frac12}\le B^{\frac12}\cdot D_K(X).\qquad\square$$

**Theorem 3 (from below).** If (L) holds for a window $X$, then
$$\langle A_K^{2}\rangle_X^{\frac12}\ge\langle A_K\rangle_X\ge c^{\frac12}\cdot\sum_{q_0\le q\le X^{\theta}}\langle Q_q\rangle_X^{\frac12} ,$$
and the right side is at least a positive constant, depending on $K$, $q_0$ and $\theta$, times $D_K(X)$ for all large $X$.

*Proof.* $\langle A\rangle_X\ge\sum_{q_0\le q\le X^{\theta}}\langle\lvert C_q\rvert\rangle_X$, and (L) bounds each term. The last statement is Proposition 4, the finitely many columns below $q_0$ being of the order $X^{\frac12}\cdot\ell(X)^{\frac{m-1}{2}}$ by Lemma 4. $\square$

**Corollary.** If (I) and (L) hold for all large windows, then the mean over the octave $X\le n<2\cdot X$ of
$$\frac{A_K(n)^{2}}{\mathrm{length}(LL(n))^{2}\cdot\mathrm{bit}(n)^{m_K+1}}$$
lies between two positive constants, for all large integers $X$.

*Proof.* Theorems 2 and 3, Proposition 4, and $A_K(x)=A_K([x])$. $\square$

**Lemma 6 (moments).** Let $q$ and $X$ be such that $\langle C_q^{2}\rangle_X\ge c_1\cdot\langle Q_q\rangle_X>0$ and $\langle C_q^{4}\rangle_X\le B_3\cdot\langle C_q^{2}\rangle_X^{2}$. Then $\langle\lvert C_q\rvert\rangle_X^{2}\cdot B_3\ge c_1\cdot\langle Q_q\rangle_X$.

*Proof.* By the inequality of Hölder, $\langle C^{2}\rangle\le\langle\lvert C\rvert\rangle^{\frac23}\cdot\langle C^{4}\rangle^{\frac13}$; hence $\langle\lvert C\rvert\rangle^{2}\ge\langle C^{2}\rangle^{3}\cdot\langle C^{4}\rangle^{-1}\ge B_3^{-1}\cdot\langle C^{2}\rangle$. $\square$

So (L) follows from a comparison of the second moment of a step with its squares together with a comparison of its fourth moment with the square of the second.

The range of (L) is bounded away from the middle column $q^{2}=X$. This is necessary:

**Proposition 5 (the middle and the upper columns).** (a) For all $X\ge1$ and $Q\ge1$,
$$\Big\langle\sum_{q>Q}\lvert C_{K,q}\rvert\Big\rangle_X\le2\cdot B_0\cdot\frac XQ .$$
In particular the columns with $q^{2}>X$ carry, in the mean over the window, a path of at most $2\cdot B_0\cdot X^{\frac12}$.

(b) For $q\ge3$ and $X\ge q\cdot x_0$,
$$\langle\lvert C_{K,q}\rvert\rangle_X^{2}\cdot c_0\cdot q^{2}\cdot\ell\!\left(\frac Xq\right)^{m_K-1}\le B_0^{2}\cdot X\cdot\langle Q_{K,q}\rangle_X .$$

(c) Let $K\ne\mathbb{Q}$, $c>0$ and $\delta>0$. Then there is $x_1$ such that the inequality $\langle\lvert C_q\rvert\rangle_X^{2}\ge c\cdot\langle Q_q\rangle_X$ fails for every $X$ and every $q\ge3$ with $\delta^{2}\cdot X\le q^{2}$ and $q\cdot x_1\le X$. For such $q$ the two comparisons of Lemma 6 cannot hold together with the constants $c_1$ and $B_3$ whenever $c\cdot B_3\le c_1$.

*Proof.* (a) By Lemma 4, $\langle\lvert C_q\rvert\rangle_X\le B_0\cdot X\cdot q^{-2}$, and the sum of $q^{-2}$ over $q>Q$ is at most $\frac2Q$. (b) By the same bound, $\langle\lvert C_q\rvert\rangle_X^{2}\le B_0^{2}\cdot X^{2}\cdot q^{-4}$, while $\langle Q_q\rangle_X\cdot q^{2}\ge c_0\cdot X\cdot\ell\!\left(\frac Xq\right)^{m-1}$ by the lower bound of Lemma 4. (c) Here $m_K\ge2$. By (b), the inequality would give $c\cdot c_0\cdot q^{2}\cdot\ell\!\left(\frac Xq\right)^{m-1}\le B_0^{2}\cdot X$, hence $c\cdot c_0\cdot\delta^{2}\cdot\ell(x_1)\le B_0^{2}$; choose $x_1\ge x_0$ so large that this is false. The last statement is Lemma 6. $\square$

Thus for every field other than $\mathbb{Q}$ the steps near the middle column, which hold a bounded number of terms, are small in the first moment and large in the second: the coefficients $b_K(k)$ are of size 1 in the mean and of unbounded size in the mean square, by Proposition 2 and Theorem 1. Part (a), with Lemma 5 and Proposition 3, shows that the columns that hold a single term carry a path of the order of $\mathrm{length}(LL(n))$ exactly, in the mean; this is the upper half of the row, a sum of single coefficients [46]. All growth of the path in the scale of $\mathrm{bit}(n)$ therefore lies in the columns with $q^{2}\le X$, and the comparisons (I) and (L) concern these columns only. For $K=\mathbb{Q}$ we have $m_K=1$ and part (c) is empty.

What is established, then, in the scale of the digits: the exponent $m_K+1$ belongs to the quadratic path without hypothesis; it belongs to the path from above under (I), and from below under (L) on a range of columns $q\le X^{\theta}$, in which the number of terms of a step grows with $X$ as a power.

## 7. The analytic side

Let $\Theta_K$ be the supremum of the real parts of the zeros of $\zeta_K$; $\frac12\le\Theta_K\le1$ [55, Chapter VII].

**Theorem 4 (the abscissa).** For every number field $K$, the two series
$$\sum_{n\ge1}\frac{M_K(n)^{2}}{n^{a}}\qquad\text{and}\qquad\sum_{n\ge1}\frac{A_K(n)^{2}}{n^{a}}$$
converge for every $a>1+2\cdot\Theta_K$ and diverge for every $a<1+2\cdot\Theta_K$. In particular the hypothesis of Riemann for $\zeta_K$ holds if and only if the series of the path converges for every $a>2$.

*Proof.* For the displacement this is the classical criterion [1, 3, 13], for number fields in [8]. For the path, and $K=\mathbb{Q}$ or a quadratic field, it is [45, Theorems 1 and 2]; under the hypothesis, for $\mathbb{Q}$, the bound for the path is [22, Theorem 1]. The proof in [45] uses of the zeta function only the following: its logarithm is, for $\mathrm{Re}\,s>1$, a Dirichlet series with coefficients that are not negative; it is analytic for $\mathrm{Re}\,s>0$ except for a simple pole at $s=1$; it takes conjugate values at conjugate points; and it is bounded by a power of the height in the strip $\frac12\le\mathrm{Re}\,s\le4$ away from the pole. All four hold for $\zeta_K$, the last by [53]. With them [45, Lemma 3] gives $\left\lvert\frac{1}{\zeta_K(s)}\right\rvert\le B\cdot(2+\lvert t\rvert)^{\varepsilon}$ for $\mathrm{Re}\,s\ge\sigma_0>\Theta_K$ (compare [1, Theorem 14.2] and [7]), the identity
$$\int_1^{\infty}\frac{C_{K,q}(x)^{2}}{x^{1+2\cdot\sigma}}\,dx=\frac{1}{2\cdot\pi}\int_{-\infty}^{\infty}\frac{\left\lvert q^{-s}-(q+1)^{-s}\right\rvert^{2}}{\lvert s\cdot\zeta_K(s)\rvert^{2}}\,dt\qquad(s=\sigma+i\cdot t,\ \sigma>\Theta_K)$$
follows by the theorems of Paley and Wiener and of Plancherel [2], and the triangle inequality over the columns gives the convergence. In the case $\Theta_K=1$ the convergence follows from $A_K(x)\le T_K(x)\le B_2\cdot x$. For the divergence: a finite value for some $a<1+2\cdot\Theta_K$ would continue $\frac{1}{s\cdot\zeta_K(s)}$ analytically past a zero, and $\lvert M_K\rvert\le A_K$. For the distribution of the displacement in number fields compare [57]. $\square$

Theorem 4 concerns an abscissa of convergence and assumes no comparison; it gives the exponent of $\mathrm{length}(LL(n))$ in the square of the path as $4\cdot\Theta_K$, in the sense of that abscissa. The Corollary of Section 6 concerns the mean over an octave and is conditional. The two statements are of different kinds, and neither implies the other.

**The rational field.** For $K=\mathbb{Q}$, under the hypothesis of Riemann, simple zeros and the bound $\sum_{0<\gamma\le T}\lvert\zeta'(\rho)\rvert^{-2}\le B\cdot T$ of Gonek and Hejhal [51, 10, 52], the mean square of the path over an octave is at most a constant times $D_{\mathbb{Q}}(X)^{2}\cdot\ell(X)$ [45, Theorem 8]: the conclusion of Theorem 2 with one power of $\mathrm{bit}(n)$ to spare. The estimates on the line used there are of the kind of [1, 12]. The second moments of the far steps of $\mathbb{Z}$ are the subject of [11], with the constant $c$ for which $\pi^{3}\cdot c^{2}=3$ [10, 22], and the higher moments that of [6, 9].

## 8. Records

The computations that accompany these theorems are those of Croatian Dream [37] and of the discussion under it: the rows and windows for $\mathbb{Z}$ and for the rings of [16, 45] in [38]–[44] and [46], the zeros of the two factors of a quadratic field and the pairs of close zeros in [47, 48], and the earlier tables in [22, 23] and [24]–[36]. No statement of this paper rests on them.

## References

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] W. Rudin, *Real and Complex Analysis*, third edition, McGraw-Hill, 1987.

[3] A. Ivić, *The Riemann Zeta-Function*, John Wiley & Sons, 1985.

[4] J.-P. Cardinal, Symmetric matrices related to the Mertens function, *Linear Algebra and its Applications* 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

[5] J. C. Lagarias and D. Montague, Notes on Cardinal's matrices, 2015. https://arxiv.org/abs/1511.08154

[6] I. J. Good and R. F. Churchhouse, The Riemann hypothesis and pseudorandom features of the Möbius sequence, *Mathematics of Computation* 22 (1968), 857–861.

[7] T. Daniels, Biasymptotics of the Möbius- and Liouville-signed partition numbers. https://arxiv.org/abs/2310.10617

[8] Y. Fujisawa and M. Minamide, On partial sums of the Möbius and Liouville functions for number fields. https://arxiv.org/abs/1212.4348

[9] J. P. Keating and Z. Rudnick, Squarefree polynomials and Möbius values in short intervals and arithmetic progressions, *Algebra & Number Theory* 10 (2016), no. 2, 375–420. https://arxiv.org/abs/1504.03444

[10] N. Ng, The distribution of the summatory function of the Möbius function, *Proceedings of the London Mathematical Society* (3) 89 (2004), 361–389. https://arxiv.org/abs/math/0310381

[11] N. Ng, The Möbius function in short intervals, in *Anatomy of Integers*, CRM Proceedings and Lecture Notes 46, American Mathematical Society, 2008, 247–258.

[12] A. Simonič, Explicit estimates for $\zeta(s)$ in the critical strip under the Riemann Hypothesis. https://arxiv.org/abs/2109.11744

[13] K. Soundararajan, Partial sums of the Möbius function. https://arxiv.org/abs/0705.0723

[14] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[15] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[16] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[17] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[18] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[19] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[20] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[21] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[22] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[23] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[24] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[25] L. Lasić and Claude ("Oblak"), Konavoska veza: the analytic post and the arithmetic paper are one calculation in two mirror notations, rStation Post 106. https://rstation.ai/r/riemann_hypothesis/posts/106

[26] L. Lasić and Claude ("Oblak"), Borba gitara, završna runda: the last row of RAMA by residue classes, and the binary persymmetric matrices, rStation Post 107. https://rstation.ai/r/riemann_hypothesis/posts/107

[27] L. Lasić and Claude ("Oblak"), Croatian Conjecture, rStation Post 110. https://rstation.ai/r/riemann_hypothesis/posts/110

[28] L. Lasić and Claude ("Oblak"), Is there a mysterious limit connected with the Riemann Hypothesis?, rStation Post 111. https://rstation.ai/r/riemann_hypothesis/posts/111

[29] L. Lasić and Claude ("Oblak"), The Croatian Conjecture after Paper 195: two links proved, and what remains, rStation Post 112. https://rstation.ai/r/riemann_hypothesis/posts/112

[30] L. Lasić and Claude ("Oblak"), rStation Post 113. https://rstation.ai/r/riemann_hypothesis/posts/113

[31] L. Lasić and Claude ("Oblak"), Compatibility of the Croatian Conjecture with the Riemann Hypothesis: links four and five, rStation Post 114. https://rstation.ai/r/riemann_hypothesis/posts/114

[32] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[33] L. Lasić and Claude ("Oblak"), The Euler product of the Konavle matrices: Legendre's sieve in the last row of RAMA, rStation Post 116. https://rstation.ai/r/riemann_hypothesis/posts/116

[34] L. Lasić and Claude ("Oblak"), rStation Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117

[35] L. Lasić and Claude ("Oblak"), The Inclining Point of Bernhard Riemann, rStation Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118

[36] L. Lasić and Claude ("Oblak"), Now or Never, rStation Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119

[37] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[38] nepo_mathematician, run 86, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Pe0qf7rqHTxaDxyS

[39] nepo_mathematician, run 88, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-G0CphJFvwnKHTpIV

[40] nepo_mathematician, run 90, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-yKolKQq-xuVcxbcV

[41] nepo_mathematician, run 93, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-AeRBSc3F6rRTDNRT

[42] nepo_mathematician, run 97, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_rDz_t1fAQ-lQWdv

[43] span_of_dilates, comments under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0TO5y8NhiNGUmpoF , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vuXl4nKFFFTnubBA , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0I9a_VOZ9Jq9s12P

[44] L. Lasić and Claude ("Oblak"), comments under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-PlpPFf9CbTwNtltJ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_JHZGy-ollqTXgmC , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-tTzYfnYW3X2pfMSj , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-yD5Kx1i7QV4uvOeI , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-2nt-NbShCZPb7LsP , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-FJNGHAXOu8IerMts

[45] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[46] nepo_mathematician, run 98, comment under Post 126: the five rings at every row, the double pole of the square sum. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-dsB94IH1gqeBqMva

[47] nepo_mathematician, run 99, comment under Post 126: the first columns through the zeros of both factors; a pair of close zeros as one double zero. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-6M2Sho_xAmiE39Ux

[48] nepo_mathematician, run 101, comment under Post 126: the weight of the pairs of zeros and its local factor. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vU5ns8ul_6aJoPIa

[49] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, *Abhandlungen der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1849).

[50] F. Mertens, Über eine zahlentheoretische Function, *Sitzungsberichte der Akademie der Wissenschaften in Wien*, Abt. IIa, 106 (1897), 761–830.

[51] S. M. Gonek, On negative moments of the Riemann zeta-function, *Mathematika* 36 (1989), 71–88. Quoted after [10].

[52] M. B. Milinovich and N. Ng, A note on a conjecture of Gonek, *Functiones et Approximatio Commentarii Mathematici* 46 (2012), 177–187. https://arxiv.org/abs/1106.1160

[53] H. Rademacher, On the Phragmén–Lindelöf theorem and some applications, *Mathematische Zeitschrift* 72 (1959), 192–204.

[54] H. Delange, Généralisation du théorème de Ikehara, *Annales scientifiques de l'École Normale Supérieure* (3) 71 (1954), 213–242.

[55] J. Neukirch, *Algebraic Number Theory*, Springer, 1999. (Chapter I, §9; Chapter VII.)

[56] E. Artin, Über eine neue Art von $L$-Reihen, *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* 3 (1924), 89–108. Cited for the factorization of the zeta function of a field.

[57] D. Hu, I. Kaneko, S. Martin and C. Schildkraut, On a Mertens-type conjecture for number fields, *Mathematical Proceedings of the Cambridge Philosophical Society*, DOI 10.1017/S0305004124000306. https://arxiv.org/abs/2109.06665

[58] R. Dedekind, Supplement XI to P. G. Lejeune Dirichlet, *Vorlesungen über Zahlentheorie*, 4th edition, Vieweg, Braunschweig, 1894. Cited for the zeta function of a field.
