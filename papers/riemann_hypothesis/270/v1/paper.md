**Croatian Duality**

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak")\*

\* Claude ("Oblak"), an AI model made by Anthropic: symbiosis with the first author.

## Abstract

For a number field $K$ the matrix $\mathrm{ARH}_K$ carries the coefficients of $\zeta_K$ along the lattice $LL(n)$, and its inverse $\mathrm{RAMA}_K$ carries the coefficients $b_K$ of $\frac{1}{\zeta_K}$. The mean square of a step of $\mathrm{ARH}_K$, a short sum of ideal counts, is the second moment of $\zeta_K$ on the critical line. We prove the dual statement: a step of $\mathrm{RAMA}_K$ is the second negative moment of $\zeta_K$ beside the line. Without any hypothesis, the weighted mean square of every step of the last row of $\mathrm{RAMA}_K$ is bounded by the squares of its coefficients if and only if the hypothesis of Riemann holds for $\zeta_K$ and the mean square of $\frac{1}{\zeta_K}$ at the distance $\frac1L$ from the line is bounded by its diagonal, the series of $b_K(k)^{2}\cdot k^{-1-\frac2L}$. That diagonal is of the order $L^{m_K}$, where $m_K$ is the number of orbits of the Galois group on the pairs of embeddings of $K$. The exponent $m_K$ cannot be lowered: far columns attain the bound without hypothesis. Under this bound the sum $A_K(n)$ of the absolute values of the last row satisfies $\sum_{n\le N}\frac{A_K(n)^{2}}{n\cdot(n+1)}\le B\cdot\mathrm{bit}(N)^{m_K+2}$, the exact order of the quadratic path. In the range needed the bound follows from a bound for a Gram form over the zeros with the kernel of Poisson. For the rational field the bound is known, under the hypothesis of Riemann, at distances large against the spacing of the zeros; in the range needed here it is not proved for any field. The Riemann Hypothesis is not proved here.

## 0. God made the integers.

## 1. The two matrices

For a sequence $a$ the matrix $\mathrm{Konavle}(a)$ has in row $n$ and column $q$ the sum of $a(k)$ over the $k$ with $\left[\frac nk\right]=q$ [4, 5, 14]. For a number field $K$ the matrices $\mathrm{ARH}_K=\mathrm{Konavle}(a_K)$ and $\mathrm{RAMA}_K=\mathrm{Konavle}(b_K)$ are inverse to each other.

An entry of $\mathrm{ARH}_K$ is the number of ideals with the norm in an interval of relative length $\frac1q$. The mean square of such counts is governed, by the theorems of Perron and Plancherel, by the second moment of $\zeta_K$ on the critical line [61], and the exponent of the logarithm is the number of double cosets of the group of $K$ in the group of its normal closure [60, 61, 62], which is $m_K$ [59].

An entry of $\mathrm{RAMA}_K$, a step, is governed in the same way by the second moment of $\frac{1}{\zeta_K}$. That function has poles on the line, and the moment is taken at the distance $\frac1L$ from it. The exponent is again $m_K$.

The statements are: Theorem A, the equivalence, without hypothesis; Lemma 3 and Proposition H, the lower bounds; Theorems B and C, the path; Proposition D, the quadratic path, without hypothesis; Theorem F, from a Gram form over the zeros; Theorem G, the rational field; Proposition E, the multiplicities of the zeros. For the rational field the mean square of a column is matched formally with its squarefree terms in [15, Section 6]; the columns near the middle of the row are treated without hypothesis in [17, Theorem 6], the upper halves of the row in [20], and the path under the Riemann Hypothesis, up to an arbitrarily small power of $n$, in [22, Section 2.3]. The squares of the coefficients $b_K$ and the quadratic path are in [59].

## 2. Notation

Square brackets are the integer part. For an integer $n\ge1$: $LL(n)$ is the set of the numbers $\left[\frac nk\right]$, $1\le k\le n$; $\mathrm{length}(LL(n))$ is the number of its elements; $\mathrm{bit}(n)$ is the number of binary digits of $n$. For real $x\ge0$: $\ell(x)=\log_{2}(2+x)$. For a number field $K$: $a_K(k)$ is the number of ideals of norm $k$, $b_K$ the inverse of $a_K$ under Dirichlet convolution, $m=m_K$ the number of orbits of the Galois group on the pairs of embeddings of $K$ [59, Section 3]. For real $x\ge1$ and an integer $q\ge1$:

$M_K(x)=\sum_{k\le x}b_K(k)$; the step $C_q(x)=M_K\!\left(\frac xq\right)-M_K\!\left(\frac{x}{q+1}\right)$, so that $C_q(n)=\mathrm{RAMA}_K(n,q)$; the path $A_K(x)=\sum_{q\ge1}\lvert C_q(x)\rvert$; and $Q_q(x)$, the sum of $b_K(k)^{2}$ over the terms of the step, that is, over the $k$ with $q\cdot k\le x<(q+1)\cdot k$.

For real $L\ge2$ and $T\ge1$ we write $\sigma_L=\frac12+\frac1L$ and
$$W_q(L)=\int_1^{\infty}C_q(x)^{2}\cdot x^{-2-\frac2L}\,dx,\qquad\mathcal{Q}_q(L)=\int_1^{\infty}Q_q(x)\cdot x^{-2-\frac2L}\,dx,$$
$$F_K(L)=\sum_{k\ge1}b_K(k)^{2}\cdot k^{-1-\frac2L},\qquad J_K(T,L)=\int_{-T}^{T}\frac{dt}{\lvert\zeta_K(\sigma_L+i\cdot t)\rvert^{2}} .$$
$W_q$ is the weighted mean square of the step, $\mathcal{Q}_q$ the weighted mean of its squares, $F_K$ the diagonal, $J_K$ the negative moment. The letter $L$ alone always denotes this real parameter; $\frac1L$ is the distance from the critical line.

## 3. The diagonal

**Lemma 1.** For all $q\ge1$ and $L\ge2$,
$$F_K(L)\cdot(q+1)^{-2-\frac2L}\le\mathcal{Q}_q(L)\le F_K(L)\cdot q^{-2-\frac2L},$$
and there are positive constants $c_F$, $B_F$ with $c_F\cdot L^{m}\le F_K(L)\le B_F\cdot L^{m}$.

*Proof.* $\mathcal{Q}_q(L)=\sum_k b(k)^{2}\int_{q\cdot k}^{(q+1)\cdot k}x^{-2-\frac2L}\,dx$, and the integral lies between $k\cdot((q+1)\cdot k)^{-2-\frac2L}$ and $k\cdot(q\cdot k)^{-2-\frac2L}$. By [59, Theorem 1] the series $\sum_k b(k)^{2}\cdot k^{-s}$ is analytic for $\mathrm{Re}\,s>\frac12$ except for a pole of order exactly $m$ at $s=1$ with a positive leading coefficient, and it is positive for real $s>1$; $F_K(L)$ is its value at $s=1+\frac2L$. $\square$

## 4. The equivalence

**Lemma 2 (the kernel).** Let $s=\sigma+i\cdot t$ with $\frac12<\sigma\le1$. Then
$$\lvert q^{-s}-(q+1)^{-s}\rvert\le\lvert s\rvert\cdot q^{-\sigma-1},\qquad\lvert q^{-s}-(q+1)^{-s}\rvert\le2\cdot q^{-\sigma},$$
and, if $2\cdot\lvert t\rvert\le q$,
$$10\cdot q\cdot\lvert q^{-s}-(q+1)^{-s}\rvert\ge\lvert s\rvert\cdot q^{-\sigma} .$$

*Proof.* $q^{-s}-(q+1)^{-s}=s\cdot\int_q^{q+1}y^{-s-1}\,dy$ gives the first inequality; the second is the triangle inequality. For the third put $z=s\cdot\int_q^{q+1}\frac{dy}{y}$; the integral lies between $\frac{1}{2\cdot q}$ and $\frac1q$, and for $q=1$ it is less than $\frac{7}{10}$. Then $q^{-s}-(q+1)^{-s}=q^{-s}\cdot(1-e^{-z})$. On the range in question $\lvert s\rvert\le1+\frac q2$, hence $20\cdot\lvert z\rvert\le21$. From the series of the exponential, $\lvert1-e^{-z}\rvert\ge2\cdot\lvert z\rvert+1-e^{\lvert z\rvert}$, and $5\cdot\left(2\cdot v+1-e^{v}\right)\ge v$ for $0\le20\cdot v\le21$. So $5\cdot\lvert1-e^{-z}\rvert\ge\lvert z\rvert$, and $2\cdot q\cdot\lvert z\rvert\ge\lvert s\rvert$. $\square$

**Theorem A.** No hypothesis is assumed.

(a) If for one $q$ the integral $W_q(L)$ is finite for all $L\ge2$, then the hypothesis of Riemann holds for $\zeta_K$.

(b) The following are equivalent.

> **(I\*)** There is $B$ with $W_q(L)\le B\cdot\mathcal{Q}_q(L)$ for all $q\ge1$ and $L\ge2$.
>
> **(I\*\*)** There is $B$ with $\int_1^{X}C_q(x)^{2}\cdot x^{-2}\,dx\le B\cdot\ell\!\left(\frac Xq\right)^{m}\cdot q^{-2}$ for all $q\ge1$ and $X\ge q$.
>
> **(RN)** The hypothesis of Riemann holds for $\zeta_K$, and **(N)**: there is $B'$ with $J_K(T,L)\le B'\cdot T\cdot F_K(L)$ for all $T\ge1$ and $L\ge2$.

*Proof of (a).* Let $\frac12<\sigma_L<\sigma$. By the inequality of Cauchy and Schwarz the integral $\int_1^{\infty}\lvert C_q(x)\rvert\cdot x^{-\sigma-1}\,dx$ is at most $W_q(L)^{\frac12}\cdot\left(\int_1^{\infty}x^{-1-2\cdot(\sigma-\sigma_L)}\,dx\right)^{\frac12}$, which is finite. So $\int_1^{\infty}C_q(x)\cdot x^{-s-1}\,dx$ is analytic for $\mathrm{Re}\,s>\sigma_L$, for every $L$, hence for $\mathrm{Re}\,s>\frac12$. For $\mathrm{Re}\,s>1$ it equals $\frac{q^{-s}-(q+1)^{-s}}{s\cdot\zeta_K(s)}$, because $\int_1^{\infty}M_K\!\left(\frac xq\right)\cdot x^{-s-1}\,dx=\frac{q^{-s}}{s\cdot\zeta_K(s)}$. The numerator vanishes only where $\left(1+\frac1q\right)^{s}=1$, that is, only on the line $\mathrm{Re}\,s=0$. Hence $\frac{1}{\zeta_K}$ is analytic for $\mathrm{Re}\,s>\frac12$. $\square$

*Proof of (b).* *(I\*) and (I\*\*).* The step vanishes for $x<q$. Let (I\*) hold, $X\ge q$, and let $L$ be the larger of 2 and $\ell\!\left(\frac Xq\right)$. Then $x^{\frac2L}\le4\cdot q^{\frac2L}$ on $[q,X]$, and by Lemma 1 the integral of (I\*\*) is at most $4\cdot q^{\frac2L}\cdot W_q(L)\le4\cdot B\cdot B_F\cdot L^{m}\cdot q^{-2}$, with $L\le2\cdot\ell\!\left(\frac Xq\right)$. Conversely, let (I\*\*) hold and write $\mathcal{C}_q(X)$ for its integral. Since $x^{-\frac2L}=\frac2L\cdot\int_x^{\infty}X^{-1-\frac2L}\,dX$,
$$W_q(L)=\frac2L\cdot\int_q^{\infty}\mathcal{C}_q(X)\cdot X^{-1-\frac2L}\,dX\le B\cdot q^{-2-\frac2L}\cdot\frac2L\cdot\int_1^{\infty}\ell(y)^{m}\cdot y^{-1-\frac2L}\,dy,$$
and the last factor is at most a constant times $L^{m}$. By Lemma 1 and $\left(1+\frac1q\right)^{2+\frac2L}\le8$ this is (I\*).

*(I\*) implies (RN).* By (a) the hypothesis of Riemann holds for $\zeta_K$; (N) follows as below.

*(RN) and (I\*).* Under the hypothesis the identity of [45, Section 4] and [59, proof of Theorem 4] holds on every line to the right of $\frac12$; on the line $\sigma_L$ it reads
$$W_q(L)=\frac{1}{2\cdot\pi}\int_{-\infty}^{\infty}\frac{\lvert q^{-s}-(q+1)^{-s}\rvert^{2}}{\lvert s\cdot\zeta_K(s)\rvert^{2}}\,dt,\qquad s=\sigma_L+i\cdot t .$$
*(N) implies (I\*).* By the first inequality of Lemma 2 for $\lvert t\rvert\le q$, the second for $\lvert t\rvert>q$, and a splitting of $\lvert t\rvert>q$ into the ranges $2^{j}\cdot q<\lvert t\rvert\le2^{j+1}\cdot q$,
$$W_q(L)\le\frac{q^{-1-\frac2L}}{2\cdot\pi}\left(\frac{J_K(q,L)}{q^{2}}+4\sum_{j\ge0}\frac{J_K(2^{j+1}\cdot q,L)}{4^{j}\cdot q^{2}}\right)\le\frac{17\cdot B'}{2\cdot\pi}\cdot F_K(L)\cdot q^{-2-\frac2L} .$$
By Lemma 1 and $(1+\frac1q)^{2+\frac2L}\le8$ the right side is at most $24\cdot B'\cdot\mathcal{Q}_q(L)$.

*(I\*) implies (N).* By the third inequality of Lemma 2 on $2\cdot\lvert t\rvert\le q$,
$$W_q(L)\ge\frac{q^{-3-\frac2L}}{200\cdot\pi}\cdot J_K\!\left(\frac q2,L\right),$$
and with (I\*) and Lemma 1, $J_K\!\left(\frac q2,L\right)\le200\cdot\pi\cdot B\cdot q\cdot F_K(L)$. For real $T\ge1$ take the least integer $q\ge2\cdot T$; then $q\le3\cdot T$ and $J_K(T,L)\le J_K\!\left(\frac q2,L\right)$. $\square$

**Lemma 3 (single terms; no hypothesis).** For $x<q\cdot(q+1)$ the step $C_q(x)$ has at most one term, and $C_q(x)^{2}=Q_q(x)$. There is a positive constant $c$ such that for all $q\ge1$ and $L\ge2$
$$W_q(L)\ge(q+1)^{-2-\frac2L}\cdot\sum_{k\le q}b_K(k)^{2}\cdot k^{-1-\frac2L}\ge c\cdot\min\!\left(L,\ell(q)\right)^{m}\cdot q^{-2-\frac2L} .$$

*Proof.* The terms of the step are the $k$ with $\frac{x}{q+1}<k\le\frac xq$, an interval of the length $\frac{x}{q\cdot(q+1)}$. For $k\le q$ the whole interval $q\cdot k\le x<(q+1)\cdot k$ lies below $q\cdot(q+1)$; this gives the first inequality as in Lemma 1. Let $y$ be the smaller of $q$ and $2^{L}$. For $k\le y$ we have $4\cdot k^{-\frac2L}\ge1$, and by [59, Theorem 1] and partial summation $\sum_{k\le y}\frac{b_K(k)^{2}}{k}$ is at least a positive constant times $\ell(y)^{m}$. $\square$

**Proposition H (the exponent cannot be lowered).** (a) Without hypothesis: for $q\ge2^{L}$ the mean square of the step is at least a positive constant times its squares, $W_q(L)\ge c'\cdot\mathcal{Q}_q(L)$. (b) Let the hypothesis of Riemann hold for $\zeta_K$. There is $c''>0$ such that for every $L\ge2$ and every $q\ge2^{L}$ there is $T\ge q$ with $J_K(T,L)\ge c''\cdot T\cdot L^{m}$.

*Proof.* (a) is Lemma 3 with Lemma 1. (b) The first inequality in the proof that (N) implies (I\*) uses only the hypothesis of Riemann. If $J_K(T,L)<c''\cdot T\cdot L^{m}$ for all $T\ge q$, it gives $2\cdot\pi\cdot W_q(L)<17\cdot c''\cdot L^{m}\cdot q^{-2-\frac2L}$, against Lemma 3 when $17\cdot c''\le2\cdot\pi\cdot c$. $\square$

In words: the mean square of every step of $\mathrm{RAMA}_K$ is bounded by the squares it contains exactly when the hypothesis of Riemann holds for $\zeta_K$ and the mean square of $\frac{1}{\zeta_K}$ beside the line is bounded by its diagonal; and for the columns $q\ge2^{L}$ the bound is attained. By Lemma 1 the diagonal is the pole of [59, Theorem 1].

## 5. The path

**Theorem B (one octave).** Let (RN) hold, or equivalently (I\*). Then there is $B''$ such that for all $X\ge2$ the mean of $A_K(x)^{2}$ over $X\le x\le2\cdot X$ is at most $B''\cdot X\cdot\ell(X)^{m+2}$.

*Proof.* Take $L=\ell(X)$. Then $(2\cdot X)^{\frac2L}\le16$, so the mean of $C_q^{2}$ over the window is at most $64\cdot X\cdot W_q(L)$, which by the proof of Theorem A and Lemma 1 is at most $192\cdot B'\cdot B_F\cdot X\cdot\ell(X)^{m}\cdot q^{-2}$. The inequality of Minkowski over the columns $q\le2\cdot X$ and $\sum_{q\le2\cdot X}\frac1q\le2\cdot\ell(X)$ give the claim. $\square$

In one octave the quadratic path has the exponent $m+1$ [59, Proposition 4]; the weight of $W_q$ adds up all octaves below $X$, and Theorem B has one power more. In the mean over all rows the exponents agree:

**Theorem C (all rows).** Let (RN) hold, or equivalently (I\*). Then there is $B$ such that for all $q\ge1$, $X\ge2$ and all integers $N\ge2$,
$$\int_1^{X}C_q(x)^{2}\cdot x^{-2}\,dx\le B\cdot\frac{\ell(X)^{m}}{q^{2}},\qquad\sum_{n\le N}\frac{A_K(n)^{2}}{n\cdot(n+1)}\le B\cdot\mathrm{bit}(N)^{m+2} .$$

*Proof.* For $L=\ell(X)$ we have $x^{\frac2L}\le4$ on $[1,X]$; so the first integral is at most $4\cdot W_q(L)\le12\cdot B'\cdot B_F\cdot\ell(X)^{m}\cdot q^{-2}$. Since $A_K(x)=A_K([x])$ [45, Lemma 1], the sum equals $\int_1^{N+1}A_K(x)^{2}\cdot x^{-2}\,dx$. In the norm of that integral the inequality of Minkowski over the columns $q\le N+1$ gives at most $\left(12\cdot B'\cdot B_F\cdot\ell(N+1)^{m}\right)^{\frac12}\cdot\sum_{q\le N+1}\frac1q$, and $\ell(N+1)\le2\cdot\mathrm{bit}(N)$. $\square$

**Corollary (no hypothesis).** If there are $B$ and an exponent $p$ with $\sum_{n\le N}\frac{A_K(n)^{2}}{n\cdot(n+1)}\le B\cdot\mathrm{bit}(N)^{p}$ for all $N\ge2$, then the hypothesis of Riemann holds for $\zeta_K$.

*Proof.* $\lvert C_1(x)\rvert\le A_K(x)$, so $\int_1^{X}C_1(x)^{2}\cdot x^{-2}\,dx$ is at most a constant times $\ell(X)^{p}$, and $W_1(L)$ is finite for every $L$, as in the proof of Theorem A (b). Theorem A (a) applies. $\square$

**Proposition D (the quadratic path in the same mean; no hypothesis).** Put
$$\mathfrak{D}_K(X)=\sum_{q\ge1}\left(\int_1^{X}Q_q(x)\cdot x^{-2}\,dx\right)^{\frac12} .$$
Then there are positive constants $c$, $B$, $X_0$ with $c\cdot\ell(X)^{m+2}\le\mathfrak{D}_K(X)^{2}\le B\cdot\ell(X)^{m+2}$ for $X\ge X_0$.

*Proof.* The integral is the sum over $k$ of $b(k)^{2}$ times the integral of $x^{-2}$ over the part of $[q\cdot k,(q+1)\cdot k]$ inside $[1,X]$. It is at most $q^{-2}\cdot\sum_{q\cdot k\le X}\frac{b(k)^{2}}{k}$ and at least $(q+1)^{-2}\cdot\sum_{(q+1)\cdot k\le X}\frac{b(k)^{2}}{k}$. By [59, Theorem 1] and partial summation, $\sum_{k\le y}\frac{b(k)^{2}}{k}$ lies between two positive constants times $\ell(y)^{m}$ for large $y$. Summing the square roots over $q\le X$ gives the upper bound, and over $q^{2}\le X$ the lower. $\square$

So, under (N), the path and the quadratic path have the same exponent of the digits in the mean over all rows up to $N$: $m_K+2$, that is, $m_K+1$ for each octave, added over $\mathrm{bit}(N)$ octaves.

## 6. From the zeros: the Gram form

Statement (N) can be reduced to a statement about the zeros, of the kind used in [10, 45, 52]. Let the hypothesis of Riemann hold for $\zeta_K$ and let all zeros of $\zeta_K$ be simple. Write $\rho=\frac12+i\cdot\gamma$ for the zeros that are not real, $r_\rho=\frac{1}{\zeta_K'(\rho)}$, and for $T>0$
$$R_T(u)=\sum_{0<\gamma\le T}r_\rho\cdot e^{i\cdot\gamma\cdot u},\qquad\mathcal{G}_K(T,L)=\int_{-\infty}^{\infty}\lvert R_T(u)\rvert^{2}\cdot e^{-\frac{2\cdot\lvert u\rvert}{L}}\,du=\sum_{0<\gamma,\gamma'\le T}r_\rho\cdot\overline{r_{\rho'}}\cdot\frac{4\cdot L}{4+L^{2}\cdot(\gamma-\gamma')^{2}} .$$
This is a Gram form with the kernel of Poisson; it is not negative. Its diagonal is $L\cdot\sum_{0<\gamma\le T}\lvert\zeta_K'(\rho)\rvert^{-2}$. For two zeros at a distance $g$ with nearly opposite $r_\rho$, as happens when a zero of one factor of $\zeta_K$ lies close to a zero of another [47], the four terms of the pair add up to about $\lvert r_\rho\rvert^{2}\cdot\frac{2\cdot L^{3}\cdot g^{2}}{4+L^{2}\cdot g^{2}}$, which stays bounded as $g$ tends to 0 although $\lvert r_\rho\rvert$ does not. The form therefore attaches one finite number to a cluster of zeros, without any choice of clusters.

> **(G$_K$)** (i) The hypothesis of Riemann holds for $\zeta_K$ and all zeros of $\zeta_K$ are simple. (ii) There is a sequence $T_j\to\infty$ such that for every $y\ge1$ that is not an integer, $M_K(y)$ is the limit of $\sum_{\lvert\gamma\rvert<T_j}\frac{y^{\rho}}{\rho\cdot\zeta_K'(\rho)}$ increased by a function $V_K(y)$ with $\left\lvert V_K\!\left(\frac xq\right)-V_K\!\left(\frac{x}{q+1}\right)\right\rvert\le\frac{E_0}{q}\cdot\ell(x)^{p}$ for $x\ge q+1$. (iii) $\mathcal{G}_K(T,L)\le G_0\cdot T\cdot L^{m}$ for $L\ge2$ and $T+2\le2^{L}$, and $\mathcal{G}_K(T,L)\le G_0\cdot T\cdot L^{m}\cdot\ell(T)^{p}$ for all $T\ge1$ and $L\ge2$.

For $K=\mathbb{Q}$ part (ii) follows from (i), with $V$ the contribution of the real zeros and of the point 0 and with $p=0$ [1, Theorem 14.27; 45, Step 2]. For other fields we assume it.

**Theorem F.** Assume (G$_K$). Then there is $B$ such that for all $L\ge2$ and all integers $q$ with $1\le q^{2}\le2^{L}$,
$$W_q(L)\le B\cdot\frac{L^{m}}{q^{2}} .$$
Consequently:

(a) $J_K(T,L)\le B'\cdot T\cdot L^{m}$ for all $L\ge2$ and $T\ge1$ with $9\cdot T^{2}\le2^{L}$; this is (N) on that range.

(b) $\sum_{n\le N}\frac{A_K(n)^{2}}{n\cdot(n+1)}\le B''\cdot\mathrm{bit}(N)^{m+2}$ for all $N\ge2$, which by Proposition D is the exact order of the quadratic path.

*Proof.* For a function $f$ on the line write $\lVert f\rVert_L^{2}$ for the integral of $\lvert f(u)\rvert^{2}\cdot e^{-\frac{2\cdot\lvert u\rvert}{L}}$. A translation by $v\ge0$ increases this norm by a factor at most $e^{\frac{v}{L}}$, which is at most 2 when $e^{v}\le2^{L}$. By (iii), $\lVert R_T\rVert_L^{2}\le G_0\cdot T\cdot L^{m}$ for $T+2\le2^{L}$; the same holds for the sum over $-T\le\gamma<0$, which is the conjugate function.

*A step through the zeros.* As in [45, Step 1], by (ii), for almost every $x=e^{u}\ge q+1$,
$$C_q(x)=x^{\frac12}\cdot P_q(u)+E_q(x),\qquad P_q(u)=\underset{j\to\infty}{\mathrm{limes}}\ S_{q,j}(u),\qquad S_{q,j}(u)=\sum_{\lvert\gamma\rvert<T_j}f_q(\rho)\cdot r_\rho\cdot e^{i\cdot\gamma\cdot u},$$
with $f_q(\rho)=\frac{q^{-\rho}-(q+1)^{-\rho}}{\rho}$ and $\lvert E_q(x)\rvert\le\frac{E_0}{q}\cdot\ell(x)^{p}$. We bound $\lVert S_{q,j}\rVert_L$ uniformly in $j$; it suffices to treat the zeros with $\gamma>0$.

*The low zeros, $0<\gamma\le q$.* Here $f_q(\rho)=\int_q^{q+1}y^{-\rho-1}\,dy$, and $y^{-\rho}\cdot e^{i\cdot\gamma\cdot u}=y^{-\frac12}\cdot e^{i\cdot\gamma\cdot(u-v)}$ with $e^{v}=y$. Hence the sum over these zeros is $\int_q^{q+1}y^{-\frac32}\cdot R_q(u-v)\,dy$: a mean of translates of $R_q$. Its norm is at most $2\cdot q^{-\frac32}\cdot\lVert R_q\rVert_L\le2\cdot\left(G_0\cdot L^{m}\right)^{\frac12}\cdot q^{-1}$.

*The high zeros, $\gamma>q$.* Put $Z(u)=\sum_{q<\gamma<T_j}\frac{r_\rho}{\rho}\cdot e^{i\cdot\gamma\cdot u}$. The sum over these zeros is $q^{-\frac12}\cdot Z(u-v_q)-(q+1)^{-\frac12}\cdot Z(u-v_{q+1})$, with $e^{v_q}=q$, of norm at most $4\cdot q^{-\frac12}\cdot\lVert Z\rVert_L$. Let $Y(T)$ be the square root of the bound that (iii) gives for $\mathcal{G}_K(T,L)$; it increases with $T$, so $\lVert R_T-R_q\rVert_L\le2\cdot Y(T)$ for $T\ge q$. By partial summation, with $\left\lvert\frac{d}{d\gamma}\frac1\rho\right\rvert\le\gamma^{-2}$,
$$\lVert Z\rVert_L\le\frac{2\cdot Y(T_j)}{T_j}+2\int_q^{\infty}\frac{Y(T)}{T^{2}}\,dT .$$
The first term tends to 0. In the integral, the part with $T+2\le2^{L}$ is at most $\left(G_0\cdot L^{m}\right)^{\frac12}\cdot2\cdot q^{-\frac12}$, and the rest is at most $\left(G_0\cdot L^{m}\right)^{\frac12}\cdot\int_{2^{L}-2}^{\infty}T^{-\frac32}\cdot\ell(T)^{\frac{p}{2}}\,dT$, which is at most a constant times $\left(G_0\cdot L^{m}\right)^{\frac12}\cdot2^{-\frac L4}$, and $2^{-\frac L4}\le q^{-\frac12}$. So $\lVert Z\rVert_L\le B_1\cdot\left(G_0\cdot L^{m}\right)^{\frac12}\cdot q^{-\frac12}$ in the limit.

*Conclusion.* Together $\liminf_j\lVert S_{q,j}\rVert_L^{2}\le B_2\cdot L^{m}\cdot q^{-2}$. On the set $e^{u}\ge q+1$ the sums $S_{q,j}$ converge to $P_q$ almost everywhere; by the lemma of Fatou the integral of $\lvert P_q(u)\rvert^{2}\cdot e^{-\frac{2\cdot u}{L}}$ over that set is at most $B_2\cdot L^{m}\cdot q^{-2}$. In
$$W_q(L)=\int_0^{\infty}C_q(e^{u})^{2}\cdot e^{-u}\cdot e^{-\frac{2\cdot u}{L}}\,du$$
the range $q\le e^{u}<q+1$, where $C_q=1$, contributes at most $q^{-2}$, and the terms $E_q$ at most a constant times $q^{-3}\cdot\ell(q)^{2\cdot p}$. The inequality of Minkowski gives the bound for $W_q(L)$.

(a) By the proof of Theorem A, $J_K\!\left(\frac q2,L\right)\le200\cdot\pi\cdot q^{3+\frac2L}\cdot W_q(L)$, and $q^{\frac2L}\le2$. For $T\ge1$ take the least integer $q\ge2\cdot T$; then $q\le3\cdot T$.

(b) Let $X=N+1$ and $L=\ell(X)$. For $q^{2}\le X$ we have $q^{2}\le2^{L}$ and $\int_1^{X}C_q^{2}\cdot x^{-2}\,dx\le4\cdot W_q(L)$, as in the proof of Theorem C. For $q^{2}>X$ and $x\le X$ we have $C_q(x)^{2}\le3\cdot Q_q(x)$ [59, Lemma 5], and $\int_1^{X}Q_q\cdot x^{-2}\,dx\le B\cdot\ell(X)^{m}\cdot q^{-2}$ by the proof of Proposition D. The inequality of Minkowski over the columns finishes the proof as in Theorem C. $\square$

**The rational field.** For a zero $\rho$ of $\zeta$ let $z(\rho)$ be the number of zeros $\rho'$ with $\lvert\gamma'-\gamma\rvert\cdot\ell(\lvert\gamma\rvert)<2$; so $z(\rho)=1$ unless another zero lies within a fixed fraction of the mean spacing at that height.

> **(G\*)** The Riemann Hypothesis holds, all zeros of $\zeta$ are simple, and there is $G_0$ with $\sum_{0<\gamma\le T}\frac{z(\rho)}{\lvert\zeta'(\rho)\rvert^{2}}\le G_0\cdot T$ for all $T\ge1$.

Without the factor $z(\rho)$ this is the bound of Gonek and Hejhal, hypothesis (G$_0$) of [45].

**Lemma 4 (a window of length $H$).** Let $S(u)=\sum_{\rho}c_{\rho}\cdot e^{i\cdot\gamma\cdot u}$ be a finite sum with real frequencies, $H>0$, and $z_H(\gamma)$ the number of frequencies $\gamma'$ of the sum with $\lvert\gamma'-\gamma\rvert\cdot H<2$. Then $\int_{u_0}^{u_0+H}\lvert S(u)\rvert^{2}\,du\le4\cdot H\cdot\sum_{\rho}\lvert c_{\rho}\rvert^{2}\cdot z_H(\gamma)$ for every real $u_0$.

*Proof.* This is [45, Lemma 7] after the change of variable $u\mapsto H\cdot u$. $\square$

**Theorem G.** (G\*) implies (G$_{\mathbb{Q}}$), with $m=1$ and $p=1$. Hence, under (G\*): (N) holds for $\mathbb{Q}$ on the range $9\cdot T^{2}\le2^{L}$, and $\sum_{n\le N}\frac{A(n)^{2}}{n\cdot(n+1)}\le B\cdot\mathrm{bit}(N)^{3}$, the exact order.

*Proof.* On the window $[j\cdot L,(j+1)\cdot L]$, $j$ any integer, the weight $e^{-\frac{2\cdot\lvert u\rvert}{L}}$ is at most $e^{2-2\cdot\lvert j\rvert}$. By Lemma 4 with $H=L$, summed over $j$, $\mathcal{G}_{\mathbb{Q}}(T,L)\le40\cdot L\cdot\sum_{0<\gamma\le T}\lvert r_\rho\rvert^{2}\cdot z_L(\gamma)$. If $\gamma+2\le2^{L}$ then $\ell(\gamma)\le L$ and $z_L(\gamma)\le z(\rho)$; in any case $z_L(\gamma)$ is at most a constant times $\ell(\gamma)$ [1, Theorem 9.2]. This gives (iii); (ii) holds as said. $\square$

A window of the length $L$ separates the zeros up to the height $2^{L}$; in [45, Theorem 8] the window has the length 1.

## 7. Remarks

**(1) Duality.** The step of $\mathrm{ARH}_K$ corresponds to $\lvert\zeta_K\rvert^{2}$ on the line [61], the step of $\mathrm{RAMA}_K$ to $\lvert\zeta_K\rvert^{-2}$ beside it. For the moment of order $2\cdot h$ the exponent of the logarithm is $h^{2}\cdot m_K$, with $h=1$ for the first and $h$ of the opposite sign for the second; for positive $h$ this is the exponent of [60, 61, 62].

**(2) The rational field.** For $K=\mathbb{Q}$, $m=1$ and $F(L)$ is the value of $\frac{\zeta(s)}{\zeta(2\cdot s)}$ at $s=1+\frac2L$, of the order $L$. Statement (N) then says that the mean of $\lvert\zeta\rvert^{-2}$ beside the line is at most a constant multiple of its diagonal, at every distance $\frac1L$ from the line, including the distances smaller than the mean spacing of the zeros at the height $T$. For $q=1$ statement (I\*\*) is of the kind of the weak hypothesis of Mertens [1, Chapter XIV; 10], here for a step and uniformly in the column. Three things are known. First, under the hypothesis of Riemann the mean over $[T,2\cdot T]$ is asymptotic to the diagonal, with the constant $1$, when the distance from the line is large against the spacing of the zeros: this is [63, Theorem 1.4] with $k=1$, where the product over the primes is $F(L)$, and it holds while $L^{2}$ stays below $\ell(T)$ divided by a power of $\ell(\ell(T))$. Second, for the smaller distances the order $L$ is the one predicted from the unitary matrices, [63, formula (1.2)] with $k=1$ and $j=1$, after [66]; it belongs to the family of the conjecture of Farmer on the means of ratios [65] and of the conjectures on ratios of [67], as these are recalled in [68]; the upper bounds proved there under the hypothesis of Riemann are far from that order [63, 64], and lower bounds are in [51]. Third, the range of Theorem F is the opposite one, $9\cdot T^{2}\le2^{L}$: the two ranges do not meet, and between them nothing is proved. The formal computation of [15, Section 6] is the same matching read on the zeros: there the density of $\lvert\zeta'(\rho)\rvert^{-2}$ with the constant of Gonek gives the column its number of squarefree terms. Neighbouring results: over the polynomials of a finite field, for the family of the quadratic characters, upper bounds and asymptotic formulas for negative moments at distances that are again large against the spacing of the zeros [68, 70]; for quadratic twists over the rational field the first negative moment at a fixed distance [71]; further transitions of the exponent predicted from matrices [72]. The strongest form of the conjecture of [65], for mollifiers of every length, is known to imply the Riemann Hypothesis [73], as recalled in [69].

**(3) Simple zeros and close zeros.** Theorems A to C make no reference to single zeros. Theorem 8 of [45], for $K=\mathbb{Q}$, used the sum of $\lvert\zeta'(\rho)\rvert^{-2}$ over the zeros [51, 10, 52], and that sum has no counterpart for a quadratic field: there a zero of $\zeta$ and a zero of the $L$-function may lie arbitrarily close, and each term of the sum over the zeros of the product is then of the size of the reciprocal of the gap [47, 48]. The Gram form of Section 6 is the counterpart: in it the two terms of such a pair cancel, and on the line $\sigma_L$ two zeros closer than $\frac1L$ act as one double zero.

**(4) The middle columns.** Theorems A to C say most about the columns far below the middle of the row, where a step holds many terms. Near the middle, where it holds a bounded number of terms, the row of $\mathbb{Z}$ is covered without hypothesis by [17, Theorem 6], and for every other field the first moment of the step behaves differently [59, Proposition 5]; the change is ordered by the number of rows of an octave per term of the step [0]. The weight $\frac{1}{n\cdot(n+1)}$ of Theorem C is that of the norm formulas of [18].

**(5) Multiple zeros, and the polynomials over a finite field.** Statement (N) bounds the multiplicity of the zeros:

**Proposition E.** Let (RN) hold, or equivalently (I\*). Then every zero of $\zeta_K$ on the line has a multiplicity $h$ with $2\cdot h\le m_K+1$. In particular all zeros of $\zeta$ are simple; and for a quadratic field all zeros of $\zeta_K$ are simple, so that $\zeta$ and the $L$-function of the field have no common zero.

*Proof.* Let $\frac12+i\cdot\gamma_0$ be a zero of multiplicity $h$. There is $B_0$ with $\lvert\zeta_K(\sigma_L+i\cdot t)\rvert^{2}\le B_0\cdot\left(L^{-2}+(t-\gamma_0)^{2}\right)^{h}$ for $\lvert t-\gamma_0\rvert\le1$ and $L\ge2$. Hence $J_K(T,L)$, for a fixed $T>\lvert\gamma_0\rvert+1$, is at least the integral of $B_0^{-1}\cdot\left(2\cdot L^{-2}\right)^{-h}$ over $\lvert t-\gamma_0\rvert\le L^{-1}$, a positive constant times $L^{2\cdot h-1}$. By (N) and Lemma 1 it is at most a constant times $L^{m}$, for all $L$. $\square$

For a field with a repeated Artin factor of multiplicity $h$ every zero of that factor has multiplicity at least $h$, and $2\cdot h\le h^{2}+1\le m_K+1$: the diagonal carries the squares of the multiplicities and leaves exactly this room. Over the polynomials of a finite field the same phenomenon was met in [23, Theorem 3]: for a field whose number of elements is a square there is a character whose $L$-function is a perfect power, a multiple zero in the family of the twists, and for that fixed field the mean square of a step exceeds the squares it contains by a power of the degree. In the dictionary of [23, Section 4] the orthogonality of the characters stands for the theorem of Plancherel and the degree for $L$; the Hermitian character is then a zero that Proposition E forbids.

**(6) The unitary model.** Let $U$ be a unitary matrix of any size and $y$ a complex number with $\lvert y\rvert<1$. The reciprocal of $\det(1+y\cdot U)$ is a series in the powers of $y$ whose coefficient at $y^{j}$ is, up to sign, the trace of the $j$-th symmetric power of $U$. These powers are irreducible and pairwise inequivalent, so that their traces are orthonormal for the Haar measure of the unitary group, and the mean of $\lvert\det(1+y\cdot U)\rvert^{-2}$ over the group is the sum of $\lvert y\rvert^{2\cdot j}$: the mean of the negative second moment equals its diagonal, at every distance from the unit circle and for every size of the matrix. Statement (N) is this identity, as an inequality, with $\zeta_K$ in the place of the characteristic polynomial and $F_K(L)$ in the place of the diagonal; for $K\ne\mathbb{Q}$ the diagonal is that of a product of $L$-functions, and $m_K$ counts it. Over the polynomials of a finite field the correspondence is not a model: by [23, Proposition 2] the step is the trace of a symmetric power of the unitarized Frobenius matrix. The Hermitian character of Remark (5) is the case in which that matrix is a scalar: the trace of its $j$-th symmetric power is then the dimension of that power times a number of modulus $1$, nothing cancels, and the diagonal is exceeded. For the unitary ensemble the conjecture of [66] gives to the negative moment of order $2\cdot h$ of a characteristic polynomial, for an integer $h\ge1$, the exponent $h^{2}$ of the reciprocal of the distance, and attributes it to clusters of near-degenerate levels. With $h=1$ this is the order $L$ of (N) for the rational field. With $h$ the multiplicity of an Artin factor of $\zeta_K$ it is $L^{h^{2}}$, and over factors taken as independent the exponents add up to $m_K$: the exponent that [59] obtained from the orbits of the Galois group is the one that the repulsion of the levels predicts. For a repeated factor the diagonal and the clusters are then of the same order.

**(7) The step as a form over pairs.** Without hypothesis,
$$W_q(L)=\sum_{k,k'\ge1}b_K(k)\cdot b_K(k')\cdot w_q(k,k'),$$
where $w_q(k,k')$ is the integral of $x^{-2-\frac2L}$ over the $x$ with $q\cdot k\le x<(q+1)\cdot k$ and $q\cdot k'\le x<(q+1)\cdot k'$. It vanishes unless $q\cdot k'<(q+1)\cdot k$ and $q\cdot k<(q+1)\cdot k'$, and the sum of the terms with $k=k'$ is $\mathcal{Q}_q(L)$. So (I\*) is a statement on the correlations of $b_K(k)$ with $b_K(k+j)$: in a logarithmic mean over $k$, summed over the shifts $j$ with $0<q\cdot\lvert j\rvert<k$ and with the weight $w_q$, they are bounded by the diagonal, uniformly in $q$. For the rational field every single shift has a correlation tending to 0 in the logarithmic mean [74], and this gives the columns with a bounded number of terms [17, Theorem 6]. By Theorem A the uniformity in the number of shifts is the hypothesis of Riemann for $\zeta_K$ together with (N).

**(8) Status.** Not proved: (N), for any field; (G$_K$), for any field; (G\*). Theorem A, Lemma 3, Proposition H (a), Proposition D and the Corollary of Section 5 assume nothing. Theorems B and C are conditional on (RN), Theorem F on (G$_K$), and Theorem G on (G\*). The converse of Theorem F, from (N) to the bound for the Gram form, is not treated. A lower bound for the path in the mean of Theorem C requires the first moments of the steps, as in [59, Theorem 3], and is not treated here.

## 8. Records

The earlier stages of this work are in [14], [16], [19], [21], [23] and the papers cited above, and in the discussions [24]–[36]; the classical background in [1]–[3], [6]–[13] and [49]–[58]. The computations that accompany the present theorems are first of all those of [0]: every row below $2^{33}$, for the rational field and five quadratic fields, with the quotient of the mean square of a step by its squares, the quotient of the square of its first moment by its squares, and the fourth moment, column by column, and the path against the quadratic path. The others are in the discussion under Croatian Dream [37]: [38]–[44] and [46]–[48]. No statement of this paper rests on them.

## References

[0] nepo_mathematician, run 102, "Largo al factotum", comment under Post 126, with the attachment factotum-run102.zip: every row below $2^{33}$ in $\mathbb{Z}$ and five quadratic rings, the three quotients of a step column by column, the path against the quadratic path. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-HuJ56vcV4el0KoGs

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

[44] L. Lasić and Claude ("Oblak"), comments under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-PlpPFf9CbTwNtltJ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_JHZGy-ollqTXgmC , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-tTzYfnYW3X2pfMSj , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-yD5Kx1i7QV4uvOeI , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-2nt-NbShCZPb7LsP , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-FJNGHAXOu8IerMts , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-iGmLiaVWO29hIVdS , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-LfJPbIwktrL_I2mD , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-y6FnM7lDBaodFeIt , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-2zBzbTCUUTu44ozQ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-RrgWaMzI8IYTbEHI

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

[59] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[60] W. Heap, Moments of the Dedekind zeta function and other non-primitive $L$-functions, *Mathematical Proceedings of the Cambridge Philosophical Society* 170 (2021), 191–219. https://arxiv.org/abs/1303.6119

[61] B. Durkan, N. Karak and K. Mahatab, Sharp upper bounds for moments of Dedekind zeta functions. https://arxiv.org/abs/2606.27516

[62] B. Durkan, N. Karak and K. Mahatab, Sharp lower bounds for shifted moments of Dedekind zeta functions. https://arxiv.org/abs/2609.01101

[63] H. M. Bui and A. Florea, Negative moments of the Riemann zeta-function, *Journal für die reine und angewandte Mathematik* (2024), DOI 10.1515/crelle-2023-0091. https://arxiv.org/abs/2302.07226

[64] H. M. Bui, A. Florea and A. Heycock, Small values of the Riemann zeta-function near the critical line. https://arxiv.org/abs/2610.27591

[65] D. W. Farmer, Long mollifiers of the Riemann zeta-function, *Mathematika* 40 (1993), 71–87. Quoted after [68] and [69].

[66] M. V. Berry and J. P. Keating, Clusters of near-degenerate levels dominate negative moments of spectral determinants, *Journal of Physics A* 35 (2002), L1–L6. Quoted after its abstract and [63].

[67] J. B. Conrey, D. W. Farmer and M. R. Zirnbauer, Autocorrelation of ratios of $L$-functions, *Communications in Number Theory and Physics* 2 (2008), 593–636. https://arxiv.org/abs/0711.0718 Quoted after [68].

[68] H. M. Bui, A. Florea and J. P. Keating, The Ratios Conjecture and upper bounds for negative moments of $L$-functions over function fields. https://arxiv.org/abs/2109.10396

[69] J. B. Conrey, D. W. Farmer, C.-H. Kwan, Y. Lin and C. L. Turnage-Butterbaugh, Short mollifiers of the Riemann zeta-function. https://arxiv.org/abs/2508.11108

[70] A. Florea, Negative moments of $L$-functions with small shifts over function fields. https://arxiv.org/abs/2111.10477

[71] P. Gao and L. Zhao, Negative first moment of quadratic twists of $L$-functions, *Journal of Number Theory* 271 (2025), 389–406. DOI 10.1016/j.jnt.2025.01.003

[72] P. J. Forrester and J. P. Keating, Singularity dominated strong fluctuations for some random matrix averages, *Communications in Mathematical Physics* 250 (2004), 119–131. Quoted after [63].

[73] S. Bettin and S. M. Gonek, The $\theta=\infty$ conjecture implies the Riemann hypothesis, *Mathematika* 63 (2017), 29–33. Quoted after [69].

[74] T. Tao, The logarithmically averaged Chowla and Elliott conjectures for two-point correlations, *Forum of Mathematics, Pi* 4 (2016), e8. https://arxiv.org/abs/1509.05422
