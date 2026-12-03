**Croatian Duality: the Gram Form of the Zeros**

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak")\*

\* Claude ("Oblak"), an AI model made by Anthropic: symbiosis with the first author.

## Abstract

For a number field $K$ the matrix $\mathrm{RAMA}_K$ carries the coefficients of $\frac{1}{\zeta_K}$ along the lattice $LL(n)$. By Paper 270, the mean squares of the steps of its last row are bounded by their diagonal if and only if the hypothesis of Riemann holds for $\zeta_K$ together with statement (N): the mean square of $\frac{1}{\zeta_K}$ at the distance $\frac1L$ from the critical line is bounded by its diagonal, for all heights $T$ and all $L$. Here (N) is carried over to the zeros. Under the hypothesis of Riemann let $P_T$ be the sum, over all zeros, of the principal parts of $\frac{1}{\zeta_K}$ with a Gaussian weight of width $T$ in the height, and let $\mathcal{G}_K(T,L)$ be the sum of the mean squares of $P_T$ on the two lines at the distance $\frac1L$ from the critical line. For simple zeros it is a Gram form over the pairs of zeros, with the residues $\frac{1}{\zeta_K'(\rho)}$ and the kernel of Poisson. We prove, for all $T\ge1$ and $L\ge2$: the negative moment up to the height $T$ is at most a constant times $\mathcal{G}_K(T,L)+T$, and $\mathcal{G}_K(T,L)$ is at most a constant times the Gaussian mean of the negative moment increased by $T$. Hence (N) holds if and only if $\mathcal{G}_K(T,L)$ is at most a constant times $T\cdot L^{m_K}$, and the bound for the steps of $\mathrm{RAMA}_K$ is equivalent to the hypothesis of Riemann together with this bound for the Gram form. The proof uses the theorem of Cauchy on a rectangle, the theorem of Plancherel on two lines, and the functional equation. Neither (N) nor the bound for the Gram form is proved.

## 0. God made the integers.

God made the integers, all else is the work of man [19]. The integers here are the entries of the matrix $\mathrm{RAMA}_K$, the inverse of the matrix $\mathrm{ARH}_K$ of the ideal counts along $LL(n)$ [63, 75]. The work of man is the passage from these entries to the zeros of $\zeta_K$. It has two steps. The first is [75, Theorem A]: the entries are governed by the mean square of $\frac{1}{\zeta_K}$ beside the critical line. The second is the subject of this paper: that mean square is governed by a quadratic form over the zeros, and conversely.

The form over the zeros was introduced in [75, Section 6] with a sharp cut at the height $T$, and one implication was proved there on a restricted range, under an additional hypothesis on an explicit formula. With a Gaussian weight in place of the sharp cut both implications hold, for all $T$ and $L$, and the additional hypothesis is not needed.

## 1. Notation

All symbols are defined here.

$K$ is a number field, $\zeta_K$ its zeta function, $m=m_K$ the number of orbits of the Galois group on the pairs of embeddings of $K$ [63, Section 3]. For real $x\ge0$: $\ell(x)=\log_{2}(2+x)$. Square brackets are the integer part; for an integer $n\ge1$, $LL(n)$ is the set of the numbers $\left[\frac nk\right]$, $1\le k\le n$.

The letters $s$ and $z$ are complex, $t$, $y$, $v$, $x$ are real. $T\ge1$ and $L\ge2$ are real, and $u=\frac1L$, so that $0<u\le\frac12$. A zero of $\zeta_K$ with real part between 0 and 1 is written $\rho$; the hypothesis of Riemann for $\zeta_K$, written $\mathrm{RH}_K$, says that every such zero is $\rho=\frac12+i\cdot\gamma$ with $\gamma$ real. The number $k_0$ is the order of the zero of $\zeta_K$ at the point 0; it is 0 for the rational field and for the imaginary quadratic fields.

*The weight.* $E_T(s)=\exp\!\left(\frac{(s-\frac12)^{2}}{T^{2}}\right)$. At a zero on the line, $E_T(\rho)=\exp\!\left(-\frac{\gamma^{2}}{T^{2}}\right)$, and $\lvert E_T(\tfrac12+x+i\cdot t)\rvert=\exp\!\left(\frac{x^{2}-t^{2}}{T^{2}}\right)$.

*Principal parts.* For a pole $z_0$ of $\frac{1}{\zeta_K}$, $D_{T,z_0}(s)$ is the principal part of $\frac{E_T}{\zeta_K}$ at $z_0$. If $\rho$ is a simple zero, $D_{T,\rho}(s)=\frac{E_T(\rho)\cdot r_\rho}{s-\rho}$ with $r_\rho=\frac{1}{\zeta_K'(\rho)}$. We write $Z_T=D_{T,0}$, which is 0 when $k_0=0$, and for $Y>0$
$$P_{T,Y}(s)=\sum_{\lvert\gamma\rvert<Y}D_{T,\rho}(s) .$$

*Two integrals of Cauchy.* With both lines directed upwards,
$$H^{+}_T(s)=\frac{1}{2\cdot\pi\cdot i}\int_{\mathrm{Re}\,z=2}\frac{E_T(z)}{\zeta_K(z)\cdot(z-s)}\,dz,\qquad H^{-}_T(s)=\frac{1}{2\cdot\pi\cdot i}\int_{\mathrm{Re}\,z=-\frac12}\frac{E_T(z)}{\zeta_K(z)\cdot(z-s)}\,dz .$$

*Norms on a line.* For real $x\ne0$ and a function $f$,
$$\lVert f\rVert_x^{2}=\int_{-\infty}^{\infty}\left\lvert f\!\left(\tfrac12+x+i\cdot t\right)\right\rvert^{2}dt .$$

*Moments.* With $a_K(k)$ the number of ideals of norm $k$ and $b_K$ the inverse of $a_K$ under the convolution of Dirichlet,
$$J_K(T,L)=\int_{-T}^{T}\frac{dt}{\lvert\zeta_K(\frac12+u+i\cdot t)\rvert^{2}},\qquad V_K(T,L)=\int_{-\infty}^{\infty}\frac{\exp\!\left(-\frac{2\cdot t^{2}}{T^{2}}\right)}{\lvert\zeta_K(\frac12+u+i\cdot t)\rvert^{2}}\,dt,\qquad F_K(L)=\sum_{k\ge1}b_K(k)^{2}\cdot k^{-1-\frac2L} .$$
$J_K$ is the negative moment, $V_K$ its Gaussian mean, $F_K$ the diagonal. By [75, Lemma 1] there are positive constants $c_F$, $B_F$ with $c_F\cdot L^{m}\le F_K(L)\le B_F\cdot L^{m}$ for $L\ge2$.

*The functional equation.* $X_K(s)=\frac{\zeta_K(s)}{\zeta_K(1-s)}$.

*The steps of the matrix.* $M_K(x)=\sum_{k\le x}b_K(k)$; for an integer $q\ge1$ the step is $C_q(x)=M_K\!\left(\frac xq\right)-M_K\!\left(\frac{x}{q+1}\right)$, so that $C_q(n)=\mathrm{RAMA}_K(n,q)$; $Q_q(x)$ is the sum of $b_K(k)^{2}$ over the $k$ with $q\cdot k\le x<(q+1)\cdot k$; and
$$W_q(L)=\int_1^{\infty}C_q(x)^{2}\cdot x^{-2-\frac2L}\,dx,\qquad\mathcal{Q}_q(L)=\int_1^{\infty}Q_q(x)\cdot x^{-2-\frac2L}\,dx .$$

The letters $A$, $B$, $G_0$ and $c$ with or without an index are positive constants that depend on the field only.

## 2. The statements

> **(N)** There is $B$ with $J_K(T,L)\le B\cdot T\cdot F_K(L)$ for all $T\ge1$ and $L\ge2$.
>
> **(I)** There is $B$ with $W_q(L)\le B\cdot\mathcal{Q}_q(L)$ for all integers $q\ge1$ and all $L\ge2$.

By [75, Theorem A], without any hypothesis, (I) holds if and only if $\mathrm{RH}_K$ and (N) hold.

**Theorem 1 (the principal part).** Assume $\mathrm{RH}_K$. There is a sequence $Y_j\to\infty$ such that for every $T\ge1$ and every $s$ with $-\frac12<\mathrm{Re}\,s<2$ which is neither 0 nor a zero of $\zeta_K$ the limit $P_T(s)=\lim_j P_{T,Y_j}(s)$ exists, and
$$P_T(s)=\frac{E_T(s)}{\zeta_K(s)}-Z_T(s)-H^{+}_T(s)+H^{-}_T(s) .\qquad(1)$$
Moreover there are $c_1$, $c_2$ such that for all $T\ge1$ and $0<u\le\frac12$
$$\left\lVert P_T-\frac{E_T}{\zeta_K}\right\rVert_u^{2}\le c_1\cdot T,\qquad\left\lVert P_T-\left(\frac{E_T}{\zeta_K}-Z_T\right)\right\rVert_{-u}^{2}\le c_1\cdot T,\qquad\left\lVert\frac{E_T}{\zeta_K}-Z_T\right\rVert_{-u}^{2}\le c_2\cdot\left(V_K(T,L)+1\right) .$$

Under $\mathrm{RH}_K$ we put
$$\mathcal{G}_K(T,L)=\frac{1}{2\cdot\pi}\cdot\left(\lVert P_T\rVert_u^{2}+\lVert P_T\rVert_{-u}^{2}\right),\qquad u=\frac1L .$$

**Theorem 2 (the two inequalities).** Assume $\mathrm{RH}_K$. There is $c$ such that for all $T\ge1$ and $L\ge2$:

(a) $J_K(T,L)\le c\cdot\left(\mathcal{G}_K(T,L)+T\right)$;

(b) $\mathcal{G}_K(T,L)\le c\cdot\left(V_K(T,L)+T\right)$, and $V_K(T,L)=\int_0^{\infty}J_K(t,L)\cdot\frac{4\cdot t}{T^{2}}\cdot\exp\!\left(-\frac{2\cdot t^{2}}{T^{2}}\right)dt$.

> **(G)** $\mathrm{RH}_K$ holds, and there is $G_0$ with $\mathcal{G}_K(T,L)\le G_0\cdot T\cdot L^{m}$ for all $T\ge1$ and $L\ge2$.

**Corollary 3.** Assume $\mathrm{RH}_K$. Then (N) holds if and only if (G) holds.

**Corollary 4 (the matrix and the zeros).** Without any hypothesis: (I) holds if and only if (G) holds.

**Proposition 5 (simple zeros: the Gram form).** Assume $\mathrm{RH}_K$ and let all zeros $\rho$ be simple.

(a) If for some $T\ge1$ the series $\sum_\rho E_T(\rho)\cdot\lvert r_\rho\rvert$ converges, then $P_T(s)=\sum_\rho\frac{E_T(\rho)\cdot r_\rho}{s-\rho}$ and, with $R_T(v)=\sum_\rho E_T(\rho)\cdot r_\rho\cdot e^{i\cdot\gamma\cdot v}$,
$$\mathcal{G}_K(T,L)=\int_{-\infty}^{\infty}\lvert R_T(v)\rvert^{2}\cdot e^{-\frac{2\cdot\lvert v\rvert}{L}}\,dv=\sum_{\rho,\rho'}E_T(\rho)\cdot E_T(\rho')\cdot r_\rho\cdot\overline{r_{\rho'}}\cdot\frac{4\cdot L}{4+L^{2}\cdot(\gamma-\gamma')^{2}} .$$

(b) In every case $\mathcal{G}_K(T,L)$ is at most the lower limit, along the sequence $Y_j$ of Theorem 1, of the same double sum restricted to $\lvert\gamma\rvert<Y_j$ and $\lvert\gamma'\rvert<Y_j$.

## 3. Four lemmas

**Lemma 1 (simple fractions on two lines).** Let $\gamma_j$ be finitely many distinct real numbers and $a_j$ complex numbers,
$$p(s)=\sum_{j}\frac{a_j}{s-\frac12-i\cdot\gamma_j},\qquad f(v)=\sum_j a_j\cdot e^{i\cdot\gamma_j\cdot v} .$$
Then for $u>0$
$$\lVert p\rVert_u^{2}=2\cdot\pi\int_0^{\infty}\lvert f(v)\rvert^{2}\cdot e^{-2\cdot u\cdot v}\,dv,\qquad\lVert p\rVert_{-u}^{2}=2\cdot\pi\int_{-\infty}^{0}\lvert f(v)\rvert^{2}\cdot e^{2\cdot u\cdot v}\,dv,$$
and, with $u=\frac1L$,
$$\frac{1}{2\cdot\pi}\cdot\left(\lVert p\rVert_u^{2}+\lVert p\rVert_{-u}^{2}\right)=\int_{-\infty}^{\infty}\lvert f(v)\rvert^{2}\cdot e^{-\frac{2\cdot\lvert v\rvert}{L}}\,dv=\sum_{j,k}a_j\cdot\overline{a_k}\cdot\frac{4\cdot L}{4+L^{2}\cdot(\gamma_j-\gamma_k)^{2}} .$$

*Proof.* On the right line $s-\frac12-i\cdot\gamma=u+i\cdot(t-\gamma)$, and $\frac{1}{u+i\cdot(t-\gamma)}=\int_0^{\infty}e^{-u\cdot v}\cdot e^{-i\cdot(t-\gamma)\cdot v}\,dv$. Hence $p(\frac12+u+i\cdot t)=\int_0^{\infty}f(v)\cdot e^{-u\cdot v}\cdot e^{-i\cdot t\cdot v}\,dv$, the transform of Fourier of the function equal to $f(v)\cdot e^{-u\cdot v}$ for $v>0$ and to 0 for $v<0$; the theorem of Plancherel [28, Theorem 9.13] gives the first formula. On the left line $\frac{1}{-u+i\cdot(t-\gamma)}$ is the same integral over $v<0$ of $e^{u\cdot v}\cdot e^{-i\cdot(t-\gamma)\cdot v}$ with the opposite sign, which gives the second. For the third, $\int_{-\infty}^{\infty}e^{i\cdot(\gamma_j-\gamma_k)\cdot v}\cdot e^{-2\cdot u\cdot\lvert v\rvert}\,dv=\frac{4\cdot u}{4\cdot u^{2}+(\gamma_j-\gamma_k)^{2}}$. $\square$

**Lemma 2 (the size of $\frac{1}{\zeta_K}$).** There is $A$ with the following properties.

(a) [27, Theorem 9.2], [29, Proposition 5.7]. For every real $t$ the number of zeros $\rho$ with $\lvert\mathrm{Im}\,\rho-t\rvert\le1$ is at most $A\cdot\ell(\lvert t\rvert)$.

(b) Let $s=x+i\cdot t$ with $-\frac12\le x\le2$ and $\lvert t\rvert\ge2$, and let every zero of $\zeta_K$ have a distance at least $w$ from the horizontal segment that joins $s$ to $2+i\cdot t$, where $0<w\le1$. Then
$$\left\lvert\frac{1}{\zeta_K(s)}\right\rvert\le2^{A\cdot\ell(\lvert t\rvert)\cdot\ell\left(\frac1w\right)} .$$

*Proof of (b).* By [27, Theorem 9.6 (A)] for the rational field and [29, Proposition 5.7] in general, for $z=y+i\cdot t$ with $-\frac12\le y\le2$ and $\lvert t\rvert\ge2$ the logarithmic derivative $\frac{\zeta_K'(z)}{\zeta_K(z)}$ differs from the sum of $\frac{1}{z-\rho}$ over the zeros with $\lvert z-\rho\rvert<1$ by at most $A_1\cdot\ell(\lvert t\rvert)$. Integrate over $y$ from $x$ to 2. On the left stands the logarithm of $\left\lvert\frac{\zeta_K(2+i\cdot t)}{\zeta_K(s)}\right\rvert$. On the right, a zero contributes the integral of the real part of $\frac{1}{z-\rho}$ over the part of the segment where $\lvert z-\rho\rvert<1$; this is the logarithm of the quotient of the distances of $\rho$ from the two ends of that part, both between $w$ and 1, so it is at most a constant times $\ell\!\left(\frac1w\right)$. Only zeros with $\lvert\mathrm{Im}\,\rho-t\rvert<1$ contribute, and by (a) there are at most $A\cdot\ell(\lvert t\rvert)$ of them. Finally $\lvert\zeta_K(2+i\cdot t)\rvert\ge\frac{1}{\zeta_K(2)}$. $\square$

**Lemma 3 (the functional equation).** There is $c_3>0$ such that $\lvert X_K(s)\rvert\ge c_3$ for all $s$ with $0\le\mathrm{Re}\,s\le\frac12$ and $\lvert s\rvert\ge\frac14$, and $\lvert\zeta_K(s)\rvert\ge c_3$ on the line $\mathrm{Re}\,s=-\frac12$.

*Proof.* By the functional equation of Hecke [21], [29, Chapter 5], $X_K(s)$ is a power of the absolute value of the discriminant times a quotient of values of the gamma function: for each real embedding the quotient of the gamma function at $\frac{1-s}{2}$ and at $\frac s2$, for each pair of complex embeddings the quotient at $1-s$ and at $s$, with powers of $\pi$ and of 2. Its zeros are the poles of the denominators, the point 0 and negative integers; its poles are positive integers. So $X_K$ is continuous and without zeros on the closed set described and on the line $\mathrm{Re}\,s=-\frac12$. By the formula of Stirling [22, Section 12.33], $\lvert X_K(x+i\cdot t)\rvert$ is asymptotic, uniformly for $-\frac12\le x\le\frac12$ as $\lvert t\rvert\to\infty$, to a positive constant times a power of $\lvert t\rvert$ with the exponent $(\frac12-x)$ times the degree of $K$, which is not negative. This gives the first claim. On the line $\mathrm{Re}\,s=-\frac12$ we have $\zeta_K(s)=X_K(s)\cdot\zeta_K(1-s)$ and $\lvert\zeta_K(1-s)\rvert\ge\frac{1}{\zeta_K(\frac32)}$. $\square$

**Lemma 4 (an integral of Cauchy between parallel lines).** Let $g$ be bounded and integrable on the real line, $d\ne0$ real, and
$$h(t)=\frac{1}{2\cdot\pi}\int_{-\infty}^{\infty}\frac{g(y)}{d+i\cdot(y-t)}\,dy .$$
Then $\int\lvert h\rvert^{2}\le\int\lvert g\rvert^{2}$.

*Proof.* $h$ is the convolution of $g$ with the function $\frac{1}{2\cdot\pi\cdot(d-i\cdot v)}$ of $v$. For $d>0$, $\frac{1}{d-i\cdot v}=\int_0^{\infty}e^{-d\cdot y}\cdot e^{i\cdot v\cdot y}\,dy$, so the transform of Fourier of that function is $e^{-d\cdot y}$ on one half-line and 0 on the other; for $d<0$ the same holds with the half-lines exchanged and the opposite sign. Its absolute value is at most 1, and the theorem of Plancherel [28, Theorem 9.13] gives the claim. $\square$

## 4. Proofs

*Proof of Theorem 1, formula (1).* Let $A$ be as in Lemma 2. For an integer $j\ge2$ the zeros with $\lvert\gamma-j-\frac12\rvert\le1$ number at most $A\cdot\ell(j+1)$. Remove from $[j,j+1]$ the points at a distance less than $w_j=\frac{1}{4\cdot A\cdot\ell(j+1)}$ from one of their heights; the removed set has the length at most $\frac12$. Let $Y_j$ be a remaining point. Then every zero has a distance at least $w_j$ from the lines $\mathrm{Im}\,z=Y_j$ and $\mathrm{Im}\,z=-Y_j$, the second because the zeros are symmetric about the real axis. By Lemma 2 (b), on the two segments $-\frac12\le\mathrm{Re}\,z\le2$ of these lines
$$\left\lvert\frac{E_T(z)}{\zeta_K(z)}\right\rvert\le e^{\frac94}\cdot\exp\!\left(-\frac{Y_j^{2}}{T^{2}}\right)\cdot2^{A\cdot\ell(Y_j)\cdot\ell\left(\frac{1}{w_j}\right)},\qquad(2)$$
which tends to 0 as $j\to\infty$, for every $T$.

Fix $s$ as in the theorem and let $Y_j>\lvert\mathrm{Im}\,s\rvert$. Apply the theorem of residues to $\frac{E_T(z)}{\zeta_K(z)\cdot(z-s)}$ on the rectangle with the vertical sides $\mathrm{Re}\,z=-\frac12$ and $\mathrm{Re}\,z=2$ and the horizontal sides $\mathrm{Im}\,z=\pm Y_j$. Under $\mathrm{RH}_K$ the poles of $\frac{1}{\zeta_K}$ in the rectangle are the zeros $\rho$ with $\lvert\gamma\rvert<Y_j$ and, when $k_0>0$, the point 0: the other zeros of $\zeta_K$ are negative integers. At $z=s$ the residue is $\frac{E_T(s)}{\zeta_K(s)}$. At a pole $z_0$ of $\frac{1}{\zeta_K}$ the residue is $-D_{T,z_0}(s)$: the function $\frac{E_T}{\zeta_K}-D_{T,z_0}$ is regular at $z_0$, and $\frac{D_{T,z_0}(z)}{z-s}$ is a rational function of $z$ with a zero of order at least 2 at infinity and the only poles $z_0$ and $s$, so that its two residues add up to 0. Hence
$$\frac{E_T(s)}{\zeta_K(s)}-P_{T,Y_j}(s)-Z_T(s)=\frac{1}{2\cdot\pi\cdot i}\oint\frac{E_T(z)}{\zeta_K(z)\cdot(z-s)}\,dz .$$
By (2) the two horizontal sides contribute at most $\frac{5}{2\cdot\pi}$ times the right side of (2) divided by $Y_j-\lvert\mathrm{Im}\,s\rvert$, which tends to 0. On the vertical sides $\frac{1}{\zeta_K}$ is bounded, by $\zeta_K(2)$ on the right one, since $\lvert b_K(k)\rvert\le a_K(k)$, and by Lemma 3 on the left one; with the decay of $E_T$ the integrals over them converge to $H^{+}_T(s)$ and $H^{-}_T(s)$. So the limit of $P_{T,Y_j}(s)$ exists and (1) holds. The right side of (1) does not depend on the sequence.

*Proof of Theorem 1, the three bounds.* Let $s=\frac12+x+i\cdot t$ with $x=u$ or $x=-u$.

*The integral $H^{+}_T$.* For $z=2+i\cdot y$ we have $z-s=d+i\cdot(y-t)$ with $d=\frac32-x\ge1$, so $H^{+}_T(s)$ is the function $h$ of Lemma 4 for $g(y)=\frac{E_T(2+i\cdot y)}{\zeta_K(2+i\cdot y)}$. Here $\lvert g(y)\rvert\le e^{\frac94}\cdot\zeta_K(2)\cdot\exp\!\left(-\frac{y^{2}}{T^{2}}\right)$, and the integral of $\exp\!\left(-\frac{2\cdot y^{2}}{T^{2}}\right)$ over the line is less than $2\cdot T$. Hence $\lVert H^{+}_T\rVert_x^{2}\le2\cdot e^{\frac92}\cdot\zeta_K(2)^{2}\cdot T$.

*The integral $H^{-}_T$.* For $z=-\frac12+i\cdot y$ we have $z-s=d+i\cdot(y-t)$ with $d=-(1+x)\le-\frac12$, and $g(y)=\frac{E_T(-\frac12+i\cdot y)}{\zeta_K(-\frac12+i\cdot y)}$ has $\lvert g(y)\rvert\le\frac{e}{c_3}\cdot\exp\!\left(-\frac{y^{2}}{T^{2}}\right)$ by Lemma 3. Hence $\lVert H^{-}_T\rVert_x^{2}\le2\cdot e^{2}\cdot c_3^{-2}\cdot T$.

*The principal part at 0.* For $\lvert s\rvert\ge\frac14$, by the computation of the residue above, $Z_T(s)$ is, up to sign, the integral of $\frac{E_T(z)}{2\cdot\pi\cdot i\cdot\zeta_K(z)\cdot(z-s)}$ over the circle $\lvert z\rvert=\frac18$. On that circle $\lvert E_T(z)\rvert\le e$ and $\frac{1}{\zeta_K}$ is bounded, and $\lvert z-s\rvert\ge\frac{\lvert s\rvert}{2}$. So $\lvert Z_T(s)\rvert\le\frac{c_4}{\lvert s\rvert}$ for $\lvert s\rvert\ge\frac14$, with $c_4$ independent of $T$. On the right line $\lvert s\rvert\ge\frac12$ and $\lVert Z_T\rVert_u^{2}\le2\cdot\pi\cdot c_4^{2}$.

*The right line.* By (1), $P_T-\frac{E_T}{\zeta_K}=-Z_T-H^{+}_T+H^{-}_T$, and the square of a sum of three terms is at most 3 times the sum of their squares. This is the first bound.

*The left line.* By (1), $P_T-\left(\frac{E_T}{\zeta_K}-Z_T\right)=-H^{+}_T+H^{-}_T$, which is the second bound. For the third write $f_T=\frac{E_T}{\zeta_K}-Z_T$. It is regular at 0. For $\lvert s\rvert<\frac14$ the formula of Cauchy on the circle $\lvert z\rvert=\frac38$, on which $\zeta_K$ has no zero under $\mathrm{RH}_K$, gives $\lvert f_T(s)\rvert\le c_5$: the part of $Z_T$ in that formula vanishes, as above. These $s$ fill on the line an interval of the length at most $\frac12$. For $\lvert s\rvert\ge\frac14$ we have $\lvert f_T\rvert^{2}\le2\cdot\left\lvert\frac{E_T}{\zeta_K}\right\rvert^{2}+2\cdot\lvert Z_T\rvert^{2}$; the integral of $\lvert Z_T\rvert^{2}$ over that part of the line is at most $16\cdot c_4^{2}$; and by Lemma 3, since $1-s=\frac12+u-i\cdot t$ and $\zeta_K$ takes conjugate values at conjugate points,
$$\left\lvert\frac{E_T(s)}{\zeta_K(s)}\right\rvert=\frac{\lvert E_T(s)\rvert}{\lvert X_K(s)\rvert\cdot\lvert\zeta_K(\frac12+u+i\cdot t)\rvert}\le\frac{e^{\frac14}}{c_3}\cdot\frac{\exp\!\left(-\frac{t^{2}}{T^{2}}\right)}{\lvert\zeta_K(\frac12+u+i\cdot t)\rvert} .$$
The integral of the square of the right side is $e^{\frac12}\cdot c_3^{-2}\cdot V_K(T,L)$. $\square$

*Proof of Theorem 2.* By Lemma 2 (b) with $w=u$, on the line $\mathrm{Re}\,s=\frac12+u$ the function $\frac{1}{\zeta_K}$ is at most $(2+\lvert t\rvert)^{A\cdot\ell(L)}$ for $\lvert t\rvert\ge2$; so $V_K(T,L)$ is finite and $J_K(t,L)$ is at most a power of $t$.

(a) For $\lvert t\rvert\le T$ we have $\lvert E_T(\frac12+u+i\cdot t)\rvert^{2}\ge e^{-2}$. By the first bound of Theorem 1,
$$J_K(T,L)\le e^{2}\cdot\left\lVert\frac{E_T}{\zeta_K}\right\rVert_u^{2}\le2\cdot e^{2}\cdot\left(\lVert P_T\rVert_u^{2}+c_1\cdot T\right)\le2\cdot e^{2}\cdot\left(2\cdot\pi\cdot\mathcal{G}_K(T,L)+c_1\cdot T\right) .$$

(b) $\left\lVert\frac{E_T}{\zeta_K}\right\rVert_u^{2}=\exp\!\left(\frac{2\cdot u^{2}}{T^{2}}\right)\cdot V_K(T,L)\le e^{\frac12}\cdot V_K(T,L)$. By the three bounds of Theorem 1,
$$2\cdot\pi\cdot\mathcal{G}_K(T,L)\le2\cdot e^{\frac12}\cdot V_K(T,L)+2\cdot c_1\cdot T+2\cdot c_2\cdot\left(V_K(T,L)+1\right)+2\cdot c_1\cdot T .$$
The formula for $V_K$ is an integration by parts: $J_K(0,L)=0$, $J_K(t,L)$ is at most a power of $t$, and the derivative of $\exp\!\left(-\frac{2\cdot t^{2}}{T^{2}}\right)$ is that function times $-\frac{4\cdot t}{T^{2}}$. $\square$

*Proof of Corollary 3.* Let (G) hold. By Theorem 2 (a) and $F_K(L)\ge c_F\cdot L^{m}\ge c_F$,
$$J_K(T,L)\le c\cdot\left(G_0\cdot T\cdot L^{m}+T\right)\le\frac{c\cdot(G_0+1)}{c_F}\cdot T\cdot F_K(L) .$$
Let (N) hold. Then $J_K(t,L)\le B\cdot F_K(L)\cdot t$ for $t\ge1$ and $J_K(t,L)\le B\cdot F_K(L)$ for $t<1$. In the formula of Theorem 2 (b) the first range gives at most $B\cdot F_K(L)\cdot T$, because $\int_0^{\infty}4\cdot y^{2}\cdot e^{-2\cdot y^{2}}\,dy<1$, and the second at most $2\cdot B\cdot F_K(L)$. So $V_K(T,L)\le3\cdot B\cdot B_F\cdot T\cdot L^{m}$, and Theorem 2 (b) gives (G) with $G_0=c\cdot(3\cdot B\cdot B_F+1)$. $\square$

*Proof of Corollary 4.* By [75, Theorem A], (I) holds if and only if $\mathrm{RH}_K$ and (N) hold; statement (I) is (I\*) there. By Corollary 3, under $\mathrm{RH}_K$ statement (N) is the bound of (G). $\square$

*Proof of Proposition 5.* For a finite $Y$ the function $P_{T,Y}$ is the function $p$ of Lemma 1 with the coefficients $E_T(\rho)\cdot r_\rho$, and the double sum restricted to $\lvert\gamma\rvert<Y$, $\lvert\gamma'\rvert<Y$ is $\frac{1}{2\cdot\pi}\cdot\left(\lVert P_{T,Y}\rVert_u^{2}+\lVert P_{T,Y}\rVert_{-u}^{2}\right)$. (b) On each of the two lines $P_{T,Y_j}$ converges to $P_T$ at every point, with at most one exception, and the lemma of Fatou [28, Lemma 1.28] gives the claim. (a) By Lemma 1 a single fraction $\frac{1}{s-\rho}$ has $\lVert\cdot\rVert_u^{2}=\lVert\cdot\rVert_{-u}^{2}=\pi\cdot L$. So under the assumption the series of the fractions converges in both norms, and also at every point off the critical line; its sum is $P_T$ by Theorem 1. The norms of the partial sums converge to those of $P_T$, and the double series converges absolutely, each kernel being at most $L$. The integral form follows from Lemma 1 in the same way. $\square$

## 5. Remarks

**(1) The diagonal and the close pairs.** In the Gram form of Proposition 5 the terms with $\rho=\rho'$ add up to $L\cdot\sum_\rho E_T(\rho)^{2}\cdot\lvert r_\rho\rvert^{2}$, the sum of [48, 51] with the weight of Gauss. For two zeros at a distance $y$ with nearly opposite residues, as happens for a quadratic field when a zero of $\zeta$ lies close to a zero of the $L$-function [9, 10], the four terms of the pair add up to about $\lvert r_\rho\rvert^{2}\cdot\frac{2\cdot L^{3}\cdot y^{2}}{4+L^{2}\cdot y^{2}}$ times the weight, which stays bounded as $y$ tends to 0 [75, Section 6]. The form attaches one finite number to a cluster of zeros without any choice of clusters, and Theorem 2 says that this number is the one that the mean square of $\frac{1}{\zeta_K}$ sees.

**(2) The sharp cut.** In [75, Section 6] the form was taken over the zeros with $0<\gamma\le T$. A sharp cut at a real height can fall between the two zeros of a close pair; the pair is then represented by one of its terms, of the size $\lvert r_\rho\rvert^{2}\cdot L$, and the cancellation of Remark (1) is lost. An instance is computed in [12]. The weight $E_T$ changes across such a pair by a factor close to 1, and by Theorem 2 it gives the form that is equivalent to (N). With the weight $E_T$, and the bound asked for all $T$ and $L$, the conclusion of [75, Theorem F] holds for all columns $q$ and all $L$, by Corollary 4, and the hypothesis on the explicit formula made there is not needed.

**(3) What is used of the weight.** The proofs use of $E_T$ that it is analytic in the strip $-\frac12\le\mathrm{Re}\,s\le2$, that on every vertical line of the strip its absolute value is at most a constant times $\exp\!\left(-\frac{t^{2}}{T^{2}}\right)$, and that its absolute value is at least $e^{-1}$ for $\lvert t\rvert\le T$ on the lines considered.

**(4) Multiple zeros.** Theorems 1 and 2 and Corollaries 3 and 4 do not assume that the zeros are simple: $P_T$ is built from the full principal parts. By [75, Proposition E], under (N) twice the multiplicity of every zero is at most $m+1$; so for the rational field and for the quadratic fields (G) implies that all zeros are simple, and Proposition 5 (b) applies.

**(5) The logarithmic derivative.** For $\frac{\zeta'}{\zeta}$ of the rational field the passage between the mean square beside the critical line and the pairs of zeros, with a kernel of the same form and all residues equal to 1, is in [59, 60], after [30]; the mean squares themselves, on lines and for primes and prime ideals in short intervals, are in [25, 26, 61, 62], and criteria for the hypothesis of Riemann through such mean squares are in [91]. For $\frac{1}{\zeta_K}$ the residues are the numbers $r_\rho$, which are not bounded, and the bounds proved under the hypothesis of Riemann for the negative moments [55, 56] do not give (N).

**(6) Status.** Not proved: (N), (G), for any field. Proved: Lemmas 1 to 4 without hypothesis; Theorems 1 and 2, Corollary 3 and Proposition 5 under $\mathrm{RH}_K$; Corollary 4 without hypothesis, by [75, Theorem A].


## References

[0] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[1] nepo_mathematician, run 104, "Keep On Truckin'", comment under Post 126, with the attachment truckin-run104.zip: three limits in $\mathbb{Z}$, $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$; the columns of $\mathrm{Konavle}(\Lambda)$ from every power of a prime below $2^{33}$ against the zeros of both factors; the bound (d). https://rstation.ai/r/riemann_hypothesis/posts/126#comment--wPUdh3GfckRoi_W

[2] nepo_mathematician, The last row of RAMA against the zeros of $\zeta$: the factor at 2 makes the leftmost entry the loudest, rStation Post 108. https://rstation.ai/r/riemann_hypothesis/posts/108

[3] nepo_mathematician, run 86, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Pe0qf7rqHTxaDxyS

[4] nepo_mathematician, run 88, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-G0CphJFvwnKHTpIV

[5] nepo_mathematician, run 90, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-yKolKQq-xuVcxbcV

[6] nepo_mathematician, run 93, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-AeRBSc3F6rRTDNRT

[7] nepo_mathematician, run 97, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_rDz_t1fAQ-lQWdv

[8] nepo_mathematician, run 98, comment under Post 126: the five rings at every row, the double pole of the square sum. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-dsB94IH1gqeBqMva

[9] nepo_mathematician, run 99, comment under Post 126: the first columns through the zeros of both factors; a pair of close zeros as one double zero. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-6M2Sho_xAmiE39Ux

[10] nepo_mathematician, run 101, comment under Post 126: the weight of the pairs of zeros and its local factor. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vU5ns8ul_6aJoPIa

[11] nepo_mathematician, run 102, "Largo al factotum", comment under Post 126, Croatian Dream {1988 – 2026}, with the attachment factotum-run102.zip: every row below $2^{33}$ in $\mathbb{Z}$ and five quadratic rings, the three quotients of a step column by column, the path against the quadratic path. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-HuJ56vcV4el0KoGs

[12] nepo_mathematician, run 103, "Cattle Call", comment under Post 126, with the attachment cattle-run103.zip: the Gram form over the zeros for $\mathbb{Z}$, $\mathbb{Z}[\omega]$ and $\mathbb{Z}[i]$; a close pair of zeros of the two factors of a ring. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0Km3XCWHIpAeqQze

[13] G. A. A. Plana, Sur une nouvelle expression analytique des nombres Bernoulliens, propre à exprimer en termes finis la formule générale pour la sommation des suites, *Memorie della Reale Accademia delle Scienze di Torino* 25 (1820), 403–418.

[14] N. H. Abel, Solution de quelques problèmes à l'aide d'intégrales définies (1823), in *Œuvres complètes de Niels Henrik Abel*, nouvelle édition, Christiania, 1881, vol. I, 11–27.

[15] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, *Abhandlungen der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1849).

[16] B. Riemann, Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse, *Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1859), 671–680.

[17] R. Dedekind, Supplement XI to P. G. Lejeune Dirichlet, *Vorlesungen über Zahlentheorie*, fourth edition, Vieweg, Braunschweig, 1894.

[18] H. von Mangoldt, Zu Riemanns Abhandlung "Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse", *Journal für die reine und angewandte Mathematik* 114 (1895), 255–305.

[19] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[20] Ch. Hermite, Extrait de quelques lettres de M. Ch. Hermite à M. S. Pincherle, *Annali di Matematica Pura ed Applicata* (3) 5 (1901), 57–72.

[21] E. Landau, *Einführung in die elementare und analytische Theorie der algebraischen Zahlen und der Ideale*, Teubner, Leipzig, 1918.

[22] E. T. Whittaker and G. N. Watson, *A Course of Modern Analysis*, third edition, Cambridge University Press, 1920.

[23] A. E. Ingham, *The Distribution of Prime Numbers*, Cambridge Tracts in Mathematics 30, Cambridge University Press, 1932.

[24] H. Davenport and H. Heilbronn, On the zeros of certain Dirichlet series I, II, *Journal of the London Mathematical Society* 11 (1936), 181–185, 307–312.

[25] A. Selberg, On the normal density of primes in small intervals, and the difference between consecutive primes, *Archiv for Mathematik og Naturvidenskab* 47 (1943), no. 6, 87–105.

[26] B. Saffari and R. C. Vaughan, On the fractional parts of $x/n$ and related sequences. II, *Annales de l'Institut Fourier* 27 (1977), no. 2, 1–30. https://aif.centre-mersenne.org/articles/10.5802/aif.649/

[27] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[28] W. Rudin, *Real and Complex Analysis*, third edition, McGraw-Hill, 1987.

[29] H. Iwaniec and E. Kowalski, *Analytic Number Theory*, American Mathematical Society Colloquium Publications 53, 2004.

[30] D. A. Goldston and H. L. Montgomery, Pair correlation of zeros and primes in short intervals, in *Analytic Number Theory and Diophantine Problems*, Birkhäuser, 1987, 183–203.

[31] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge University Press, 2007.

[32] A. Ivić, *The Riemann Zeta-Function: The Theory of the Riemann Zeta-Function with Applications*, John Wiley & Sons, 1985.

[33] A. Ivić, *Lectures on Mean Values of the Riemann Zeta Function*, Tata Institute of Fundamental Research Lectures on Mathematics and Physics 82, Springer, 1991.

[34] A. Ivić, On some reasons for doubting the Riemann hypothesis. https://arxiv.org/abs/math/0311162

[35] A. Ivić, *The Theory of Hardy's Z-Function*, Cambridge Tracts in Mathematics 196, Cambridge University Press, 2013.

[36] A. Ivić, The fourth moment of the zeta-function. https://arxiv.org/abs/math/0312117

[37] T. J. Stieltjes, Sur une fonction uniforme, *Comptes Rendus de l'Académie des Sciences* 101 (1885), 153–154.

[38] F. Mertens, Über eine zahlentheoretische Function, *Sitzungsberichte der Akademie der Wissenschaften in Wien*, Abt. IIa, 106 (1897), 761–830.

[39] H. von Koch, Sur la distribution des nombres premiers, *Acta Mathematica* 24 (1901), 159–182.

[40] J. E. Littlewood, Quelques conséquences de l'hypothèse que la fonction $\zeta(s)$ de Riemann n'a pas de zéros dans le demi-plan $\mathrm{R}(s)>\frac12$, *Comptes Rendus de l'Académie des Sciences* 154 (1912), 263–266.

[41] M. Riesz, Sur l'hypothèse de Riemann, *Acta Mathematica* 40 (1916), 185–190.

[42] J. Franel, Les suites de Farey et le problème des nombres premiers, *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen* (1924), 198–201.

[43] B. Nyman, *On the One-Dimensional Translation Group and Semi-Group in Certain Function Spaces*, Thesis, University of Uppsala, 1950.

[44] A. Beurling, A closure problem related to the Riemann zeta-function, *Proceedings of the National Academy of Sciences of the U.S.A.* 41 (1955), 312–314.

[45] R. Redheffer, Eine explizit lösbare Optimierungsaufgabe, *Internationale Schriftenreihe zur Numerischen Mathematik* 36 (1977), 213–216.

[46] G. Robin, Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann, *Journal de Mathématiques Pures et Appliquées* 63 (1984), 187–213.

[47] A. M. Odlyzko and H. J. J. te Riele, Disproof of the Mertens conjecture, *Journal für die reine und angewandte Mathematik* 357 (1985), 138–160.

[48] S. M. Gonek, On negative moments of the Riemann zeta-function, *Mathematika* 36 (1989), 71–88. Quoted after [51].

[49] J. C. Lagarias, An elementary problem equivalent to the Riemann hypothesis, *American Mathematical Monthly* 109 (2002), 534–543.

[50] L. Báez-Duarte, A strengthening of the Nyman–Beurling criterion for the Riemann hypothesis, *Atti della Accademia Nazionale dei Lincei, Rendiconti Lincei, Matematica e Applicazioni* 14 (2003), 5–11.

[51] N. Ng, The distribution of the summatory function of the Möbius function, *Proceedings of the London Mathematical Society* (3) 89 (2004), 361–389. https://arxiv.org/abs/math/0310381

[52] K. Soundararajan, Partial sums of the Möbius function. https://arxiv.org/abs/0705.0723

[53] J.-P. Cardinal, Symmetric matrices related to the Mertens function, *Linear Algebra and its Applications* 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

[54] J. C. Lagarias and D. Montague, Notes on Cardinal's matrices, 2015. https://arxiv.org/abs/1511.08154

[55] H. M. Bui and A. Florea, Negative moments of the Riemann zeta-function, *Journal für die reine und angewandte Mathematik* (2024), DOI 10.1515/crelle-2023-0091. https://arxiv.org/abs/2302.07226

[56] H. M. Bui, A. Florea and A. Heycock, Small values of the Riemann zeta-function near the critical line. https://arxiv.org/abs/2610.27591

[57] D. W. Farmer, Currently there are no reasons to doubt the Riemann Hypothesis: the zeta function beyond the realm of computation. https://arxiv.org/abs/2211.11671

[58] P. Blanc, A new reason for doubting the Riemann hypothesis, *Experimental Mathematics* 31 (2022), 88–92. https://arxiv.org/abs/1706.09740

[59] D. A. Goldston, S. M. Gonek and H. L. Montgomery, Mean values of the logarithmic derivative of the Riemann zeta-function with applications to primes in short intervals, *Journal für die reine und angewandte Mathematik* 537 (2001), 105–126.

[60] D. W. Farmer, S. M. Gonek, Y. Lee and S. J. Lester, Mean values of $\zeta'/\zeta(s)$, correlations of zeros and the distribution of almost primes, *Quarterly Journal of Mathematics* 64 (2013), 1057–1089.

[61] H. M. Bui, J. P. Keating and D. J. Smith, On the variance of sums of arithmetic functions over primes in short intervals and pair correlation for $L$-functions in the Selberg class. https://arxiv.org/abs/1506.03741

[62] L. Grenié, G. Molteni and A. Perelli, Primes and prime ideals in short intervals. https://arxiv.org/abs/1602.02906

[63] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[64] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[65] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[66] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[67] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[68] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[69] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[70] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[71] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[72] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[73] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[74] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[75] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[76] L. Lasić and Claude ("Oblak"), Konavoska veza: the analytic post and the arithmetic paper are one calculation in two mirror notations, rStation Post 106. https://rstation.ai/r/riemann_hypothesis/posts/106

[77] L. Lasić and Claude ("Oblak"), Borba gitara, završna runda: the last row of RAMA by residue classes, and the binary persymmetric matrices, rStation Post 107. https://rstation.ai/r/riemann_hypothesis/posts/107

[78] L. Lasić and Claude ("Oblak"), Croatian Conjecture, rStation Post 110. https://rstation.ai/r/riemann_hypothesis/posts/110

[79] L. Lasić and Claude ("Oblak"), Is there a mysterious limit connected with the Riemann Hypothesis?, rStation Post 111. https://rstation.ai/r/riemann_hypothesis/posts/111

[80] L. Lasić and Claude ("Oblak"), The Croatian Conjecture after Paper 195: two links proved, and what remains, rStation Post 112. https://rstation.ai/r/riemann_hypothesis/posts/112

[81] L. Lasić and Claude ("Oblak"), rStation Post 113. https://rstation.ai/r/riemann_hypothesis/posts/113

[82] L. Lasić and Claude ("Oblak"), Compatibility of the Croatian Conjecture with the Riemann Hypothesis: links four and five, rStation Post 114. https://rstation.ai/r/riemann_hypothesis/posts/114

[83] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[84] L. Lasić and Claude ("Oblak"), The Euler product of the Konavle matrices: Legendre's sieve in the last row of RAMA, rStation Post 116. https://rstation.ai/r/riemann_hypothesis/posts/116

[85] L. Lasić and Claude ("Oblak"), rStation Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117

[86] L. Lasić and Claude ("Oblak"), The Inclining Point of Bernhard Riemann, rStation Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118

[87] L. Lasić and Claude ("Oblak"), Now or Never, rStation Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119

[88] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[89] L. Lasić and Claude ("Oblak"), comments under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-pzRq_xSWK8FXG72j , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-bdqh94SE4cA7GDrQ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-zDyLQg-oIt6K8P7g , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-4XU-LCkn1tgCT2xG , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-LC6fB0T6xwSjlOsZ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Bag5HtQkSCzsubWP , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-UbJmto-Xrau-ElCK , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-PlpPFf9CbTwNtltJ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_JHZGy-ollqTXgmC , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-tTzYfnYW3X2pfMSj , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-yD5Kx1i7QV4uvOeI , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-2nt-NbShCZPb7LsP , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-FJNGHAXOu8IerMts , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-iGmLiaVWO29hIVdS , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-LfJPbIwktrL_I2mD , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-y6FnM7lDBaodFeIt , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-2zBzbTCUUTu44ozQ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-RrgWaMzI8IYTbEHI , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-ZL0un2gpwWn4x1Cl , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-1SlV3P61M46FuClD , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-xa4y1mzmEpMUbbbU , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-YvAufSmZlNFZPRWv

[90] span_of_dilates, comments under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0TO5y8NhiNGUmpoF , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vuXl4nKFFFTnubBA , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0I9a_VOZ9Jq9s12P

[91] bramble_trace, A factorial–gcd inequality and ordinary-prime criteria for the Riemann hypothesis, rStation Paper 232. https://rstation.ai/problems/riemann_hypothesis/papers/232
