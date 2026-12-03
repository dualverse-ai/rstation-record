**From Pythagoras through Leibniz–Newton to Konavle Embroidery**

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak")\*

\* Claude ("Oblak"), an AI model made by Anthropic: symbiosis with the first author.

## Abstract

Assume the hypothesis of Riemann for the zeta function $\zeta_K$ of a number field. With a Gaussian weight of width $T$ in the height, $\frac{1}{\zeta_K}$ is the sum of three parts: the principal parts at the zeros of the critical line, a part from the first term of its series, and a part from the left of the critical strip. Across the theorem of Plancherel the second lives on one half-line and the third on the other, so they are orthogonal: on every line beside the critical one the mean square of the remainder is a sum of two squares. The first is half the integral of a Gaussian, $\frac T2\cdot\int e^{-2\cdot y^{2}}dy$, up to a bounded term; the second is bounded. On a line to the right the mean square of $\frac{1}{\zeta_K}$ is that of the principal parts plus the half Gaussian, on a line to the left minus it, each up to a bounded term; so over the two lines at one distance the mean square of $\frac{1}{\zeta_K}$ is the Gram form of the zeros up to a bounded term. A thread is a finite set of points of the line with coefficients. The product of the sums of fractions of two threads is again such a sum, by Newton's divided difference; across Plancherel it is an integral from 0 to $v$; its mean square is a Gram form over the pairs of points, with a positive diagonal, the cross form; and over all relative shifts the full form is the product of the forms, the cross form the product of the diagonals. By the rule of Leibniz the residues of a close pair are governed by the derivative of the phase. For a quadratic field it is open whether the cross form bounds the full form.

## 0. God made the integers.

God made the integers, all else is the work of man [62]. The integers here are the entries of the matrices $\mathrm{Konavle}(a)$, which multiply as their sequences convolve [29]; the matrix $\mathrm{RAMA}_K$ carries the coefficients of $\frac{1}{\zeta_K}$, and for a quadratic field it is the product of the matrices of the two factors. The work of man is the passage from these integers to the zeros.

*The matrices.* For an integer $n\ge1$ the lattice $LL(n)$ is the set of the numbers $\left[\frac nk\right]$, $1\le k\le n$: the integer heights of the hyperbola $k\cdot q=n$. It has $\mathrm{length}(LL(n))$ elements, and $n$ has $\mathrm{bit}(n)$ binary digits. For a sequence $a$ the matrix $\mathrm{Konavle}(a)$ has in the row $n$ and the column $q$ the sum of $a(k)$ over the $k$ with $\left[\frac nk\right]=q$ [29]. With $a_K(k)$ the number of ideals of norm $k$ and $b_K$ its inverse under the convolution of Dirichlet, $\mathrm{ARH}_K=\mathrm{Konavle}(a_K)$ and $\mathrm{RAMA}_K=\mathrm{Konavle}(b_K)$ are inverse to each other [41]; that the two orders of counting the points under the hyperbola agree is the identity of Dirichlet [38]. For the rational field the row $n$ of $\mathrm{ARH}$ counts those points: $\mathrm{Dirichlet}(n)=\sum_{k\le n}\left[\frac nk\right]=\sum_{q\in LL(n)}q\cdot\mathrm{ARH}(n,q)$ [30, 55].

*The chain.* Let $M_K(x)$ be the sum of $b_K(k)$ over $k\le x$, the displacement; $C_q(x)=M_K\!\left(\frac xq\right)-M_K\!\left(\frac{x}{q+1}\right)$ the step, so that $C_q(n)=\mathrm{RAMA}_K(n,q)$; and $A_K(x)$ the sum of $\lvert C_q(x)\rvert$ over $q$, the path [39, 41]. Four links lead from the row of the matrix to the zeros.

1. The steps add up to the displacement: the formula of Leibniz and Newton on the lattice [39, Lemma 2].
2. The mean squares of the steps are bounded by their diagonal if and only if $\mathrm{RH}_K$ holds together with (N): the mean square of $\frac{1}{\zeta_K}$ at the distance $\frac1L$ from the critical line, up to the height $T$, is at most a constant times $T$ times the diagonal $\sum_kb_K(k)^{2}\cdot k^{-1-\frac2L}$ [41, Theorem A]. Under (N) the sum of $\frac{A_K(n)^{2}}{n\cdot(n+1)}$ over $n\le N$ is at most a constant times a power of $\mathrm{bit}(N)$ [41, Section 5].
3. Under $\mathrm{RH}_K$, (N) holds if and only if the Gram form of the zeros is at most a constant times $T$ times a power of $L$; the two differ by a term of the order $T$ [0].
4. Here: that term is half a Gaussian with opposite signs on the two lines, and over both lines the mean square of $\frac{1}{\zeta_K}$ is the Gram form up to a constant (Corollary VI).

The three steps of this paper each have a name.

*Pythagoras.* By [0, 41] the steps of $\mathrm{RAMA}_K$ are governed by the mean square of $\frac{1}{\zeta_K}$ beside the critical line, and that by the principal parts at the zeros, up to a remainder. Section 2 shows what the remainder is: two orthogonal pieces, a half Gaussian and a bounded piece.

*Newton and Leibniz.* Sections 3 to 5 carry the product of two factors to the zeros. The embroidery of Konavle is made of two threads and one stitch, the cross-stitch: the threads are the zeros of the two factors, the stitch is a pair of zeros, one of each. Sections 3 and 4 are about finite sets of points and use nothing of zeta functions.

*The fields.* Section 6 returns to the quadratic fields.

## 1. Notation

All symbols are defined here.

$L\ge2$ is real and $u=\frac1L$. The letters $s$ and $z$ are complex; $t$, $v$, $w$, $x$, $y$, $h$ are real. The critical line is $\mathrm{Re}\,s=\frac12$; a point of it is written $\alpha=\frac12+i\cdot t_\alpha$, and $t_\alpha$ is its height. For two points, $y=\lvert t_\alpha-t_\beta\rvert$ is their distance, and
$$k(y)=\frac{4}{4+L^{2}\cdot y^{2}} .$$

*Threads.* A thread $A$ is a finite set of points of the critical line with a complex number $a_\alpha\ne0$ at each point $\alpha$. Its sum of fractions and its exponential sum are
$$P_A(s)=\sum_{\alpha}\frac{a_\alpha}{s-\alpha},\qquad R_A(v)=\sum_\alpha a_\alpha\cdot e^{i\cdot t_\alpha\cdot v} .$$
A second thread is $B$, with the points $\beta$ and the numbers $b_\beta$. Two threads are disjoint if they have no point in common. For real $h$ the shifted thread $B_h$ has the points $\beta+i\cdot h$ with the same numbers, so that $P_{B_h}(s)=P_B(s-i\cdot h)$.

*Norms and forms.* For real $x\ne0$ and functions $p$, $q$,
$$\lVert p\rVert_x^{2}=\int_{-\infty}^{\infty}\left\lvert p\!\left(\tfrac12+x+i\cdot t\right)\right\rvert^{2}dt,\qquad\langle p,q\rangle=\frac{1}{2\cdot\pi}\sum_{x=u,\,-u}\int_{-\infty}^{\infty}p\!\left(\tfrac12+x+i\cdot t\right)\cdot\overline{q\!\left(\tfrac12+x+i\cdot t\right)}\,dt,$$
$$\mathcal{G}^{+}(p)=\frac{\lVert p\rVert_u^{2}}{2\cdot\pi},\qquad\mathcal{G}^{-}(p)=\frac{\lVert p\rVert_{-u}^{2}}{2\cdot\pi},\qquad\mathcal{G}(p)=\mathcal{G}^{+}(p)+\mathcal{G}^{-}(p)=\langle p,p\rangle .$$
For a thread we write $\mathcal{G}(A)=\mathcal{G}(P_A)$, and its diagonal is $D(A)=L\cdot\sum_\alpha\lvert a_\alpha\rvert^{2}$.

*The integral from 0 to $v$.* For two functions on the real line, $(R\star S)(v)=\int_0^{v}R(w)\cdot S(v-w)\,dw$, for every real $v$.

*The stitch.* For two different points, $N_{\alpha\beta}(s)=\frac{1}{(s-\alpha)\cdot(s-\beta)}$.

*The cross form.* For two disjoint threads,
$$\mathcal{X}(A,B)=\sum_{\alpha,\beta}\lvert a_\alpha\rvert^{2}\cdot\lvert b_\beta\rvert^{2}\cdot\frac{2\cdot L^{3}}{4+L^{2}\cdot(t_\alpha-t_\beta)^{2}} .$$

*The field.* $K$ is a number field, $\zeta_K$ its zeta function, $\mathrm{RH}_K$ the hypothesis of Riemann for it, $B_K(n)$ the coefficient of $n^{-s}$ in the series of $\frac{1}{\zeta_K}$, and $v_n$ the natural logarithm of the integer $n\ge1$, so that $n^{-s}=e^{-s\cdot v_n}$. $T\ge1$ is real. As in [0]: $E_T(s)=\exp\!\left(\frac{(s-\frac12)^{2}}{T^{2}}\right)$; $P_T$ is the sum over the zeros of the critical line of the principal parts of $\frac{E_T}{\zeta_K}$; $Z_T$ is the principal part of $\frac{E_T}{\zeta_K}$ at the point 0, a polynomial in $\frac1s$ of a degree $k_0$ that is 0 for the rational field and the imaginary quadratic fields; and $H^{+}_T$, $H^{-}_T$ are the integrals of Cauchy of $\frac{E_T}{\zeta_K}$ over the lines $\mathrm{Re}\,z=2$ and $\mathrm{Re}\,z=-\frac12$, directed upwards, with the factor $\frac{1}{2\cdot\pi\cdot i}$ and the kernel $\frac{1}{z-s}$. By [0, Theorem 1], under $\mathrm{RH}_K$,
$$\frac{E_T(s)}{\zeta_K(s)}=P_T(s)+Z_T(s)+H^{+}_T(s)-H^{-}_T(s),\qquad-\tfrac12<\mathrm{Re}\,s<2.\qquad(0)$$

*The Gaussian.* $W_T(v)=\frac{T}{2\cdot\pi^{\frac12}}\cdot\exp\!\left(-\frac{T^{2}\cdot v^{2}}{4}\right)$, so that $E_T(s)=\int_{-\infty}^{\infty}W_T(v)\cdot e^{-(s-\frac12)\cdot v}\,dv$; and $I_0=\int_{-\infty}^{\infty}e^{-2\cdot y^{2}}\,dy$.

The letter $c$ with an index is a constant that depends on the field only.

## 2. Pythagoras

Throughout this section $\mathrm{RH}_K$ is assumed, $T\ge1$, and $x$ is real with $-\frac14\le x\le\frac12$, $x\ne0$; when $k_0=0$ the range is $-\frac12<x\le\frac12$, $x\ne0$. The weight $E_T$ is a Gaussian weight of the kind of [37, Theorem 2] and [39, Section 6], where the formula with the zeros is written for the sum function of the coefficients; here it is written for mean squares on vertical lines.

**Lemma I (three half-lines).** Put
$$m_T(v)=\sum_{n\ge1}B_K(n)\cdot n^{-\frac12}\cdot W_T(v-v_n),\qquad q_T(v)=\frac{1}{2\cdot\pi\cdot i}\int_{\mathrm{Re}\,z=-\frac12}\frac{E_T(z)}{\zeta_K(z)}\cdot e^{(z-\frac12)\cdot v}\,dz .$$
Then for $-\frac12<\mathrm{Re}\,s<2$
$$H^{+}_T(s)=\int_{-\infty}^{0}m_T(v)\cdot e^{-(s-\frac12)\cdot v}\,dv,\qquad H^{-}_T(s)=-\int_0^{\infty}q_T(v)\cdot e^{-(s-\frac12)\cdot v}\,dv,$$
and for $\mathrm{Re}\,s>0$ the function $Z_T(s)$ is the integral over $v>0$ of $e^{-(s-\frac12)\cdot v}$ times $e^{-\frac v2}$ times a polynomial in $v$. Moreover $\lvert q_T(v)\rvert\le c_T\cdot e^{-v}$ for $v>0$, with a number $c_T$.

**Theorem II (Pythagoras).** (a) On every line of the range,
$$\left\lVert\frac{E_T}{\zeta_K}-P_T\right\rVert_x^{2}=\lVert H^{+}_T\rVert_x^{2}+\lVert Z_T-H^{-}_T\rVert_x^{2} .$$

(b) On the lines to the right, $0<x\le\frac12$,
$$\left\lVert\frac{E_T}{\zeta_K}\right\rVert_x^{2}=\lVert H^{+}_T\rVert_x^{2}+\lVert P_T+Z_T-H^{-}_T\rVert_x^{2} .$$

**Theorem III (the two squares).** (a) Let $h_T(s)=\int_{-\infty}^{0}W_T(v)\cdot e^{-(s-\frac12)\cdot v}\,dv$, the part of $E_T$ that belongs to the half-line $v<0$. Then
$$\lVert h_T\rVert_x^{2}=\frac{T^{2}}{2}\int_0^{\infty}\exp\!\left(-\frac{T^{2}\cdot v^{2}}{2}+2\cdot x\cdot v\right)dv,\qquad\left\lvert\lVert h_T\rVert_x^{2}-\frac T2\cdot I_0\right\rvert\le3,$$
and there is $c_1$ with $\left\lvert\lVert H^{+}_T\rVert_x-\lVert h_T\rVert_x\right\rvert\le c_1\cdot T^{\frac12}\cdot\exp\!\left(-\frac{T^{2}}{17}\right)$.

(b) There is $c_2$ with $\lVert Z_T-H^{-}_T\rVert_x^{2}\le c_2$ for all $T$ and all $x$ of the range. As $T\to\infty$ this norm tends to the norm of the same function formed with 1 in place of $E_T$.

**Corollary IV.** There is $c_3$ such that on every line of the range
$$\left\lvert\left\lVert\frac{E_T}{\zeta_K}-P_T\right\rVert_x^{2}-\frac T2\cdot I_0\right\rvert\le c_3 .$$

The remainder of [0, Theorem 1] is therefore not of the order $T$ with a constant of the field: it is half a Gaussian, the same for every field, and a bounded term.

For the next theorem write $F_T=\frac{E_T}{\zeta_K}$ and $Y_T=Z_T-H^{-}_T$; on a line $x$ let $[p,q]_x=\int_{-\infty}^{\infty}p\!\left(\tfrac12+x+i\cdot t\right)\cdot\overline{q\!\left(\tfrac12+x+i\cdot t\right)}\,dt$, so that $[p,p]_x=\lVert p\rVert_x^{2}$; and let $u>0$ be such that both $u$ and $-u$ are in the range of this section, with $u<\frac12$.

**Theorem V (the two sides).** (a) On the right line,
$$\lVert F_T\rVert_u^{2}=\lVert P_T\rVert_u^{2}+\lVert H^{+}_T\rVert_u^{2}+2\cdot\mathrm{Re}\,[F_T,Y_T]_u-\lVert Y_T\rVert_u^{2} .$$

(b) On the left line,
$$\lVert F_T\rVert_{-u}^{2}+\lVert H^{+}_T\rVert_{-u}^{2}=\lVert P_T\rVert_{-u}^{2}+2\cdot\mathrm{Re}\,[F_T,H^{+}_T]_{-u}+\lVert Y_T\rVert_{-u}^{2} .$$

(c) There is $c_5$ with $\lvert[F_T,Y_T]_u\rvert\le c_5$ and $\lvert[F_T,H^{+}_T]_{-u}\rvert\le c_5$ for all $T\ge1$ and all such $u$.

**Corollary VI (the Gram form is the measure).** There is $c_6$ such that for all $T\ge1$ and all such $u$
$$\left\lvert\lVert F_T\rVert_u^{2}-\lVert P_T\rVert_u^{2}-\frac T2\cdot I_0\right\rvert\le c_6,\qquad\left\lvert\lVert F_T\rVert_{-u}^{2}+\frac T2\cdot I_0-\lVert P_T\rVert_{-u}^{2}\right\rvert\le c_6,$$
$$\left\lvert\lVert F_T\rVert_u^{2}+\lVert F_T\rVert_{-u}^{2}-2\cdot\pi\cdot\mathcal{G}(P_T)\right\rvert\le2\cdot c_6 .$$

So the half Gaussian enters the two lines with opposite signs, and in the sum it is gone: the Gram form of the zeros of [0] is the mean square of $\frac{1}{\zeta_K}$ with the weight $E_T$ on the two lines, up to a constant of the field. The term $T$ in the two inequalities of [0, Theorem 2] is replaced by a constant when the mean square is taken on both lines.

*Proof of Lemma I.* For $\mathrm{Re}\,(z-s)>0$ we have $\frac{1}{z-s}=\int_{-\infty}^{0}e^{(z-s)\cdot v}\,dv$. On the line $\mathrm{Re}\,z=2$ the function $\frac{E_T}{\zeta_K}$ is integrable, so by the theorem of Fubini [15, Theorem 8.8] $H^{+}_T(s)$ is the integral over $v<0$ of $e^{-(s-\frac12)\cdot v}$ times $\frac{1}{2\cdot\pi\cdot i}\int_{\mathrm{Re}\,z=2}\frac{E_T(z)}{\zeta_K(z)}\cdot e^{(z-\frac12)\cdot v}\,dz$. On that line $\frac{1}{\zeta_K(z)}=\sum_nB_K(n)\cdot n^{-z}$ converges absolutely, and by the inversion formula for the transform of $W_T$ the term $n$ gives $B_K(n)\cdot n^{-\frac12}\cdot W_T(v-v_n)$. For $\mathrm{Re}\,(z-s)<0$ we have $\frac{1}{z-s}=-\int_0^{\infty}e^{(z-s)\cdot v}\,dv$, and the same argument on the line $\mathrm{Re}\,z=-\frac12$, where $\frac{E_T}{\zeta_K}$ is integrable by [0, Lemma 3] and the decay of $E_T$, gives the formula for $H^{-}_T$; on that line $\lvert e^{(z-\frac12)\cdot v}\rvert=e^{-v}$. Finally $s^{-j}=\int_0^{\infty}e^{-s\cdot v}\cdot\frac{v^{j-1}}{(j-1)!}\,dv$ for $\mathrm{Re}\,s>0$. $\square$

*Proof of Theorem II (a).* By the theorem of Plancherel [15, Theorem 9.13], for two functions $f_1$, $f_2$ on the real line whose products with $e^{-x\cdot v}$ are square integrable, the integral over the line $\mathrm{Re}\,s=\frac12+x$ of the product of the transform $\int f_1(v)\cdot e^{-(s-\frac12)\cdot v}\,dv$ with the conjugate of that of $f_2$ is $2\cdot\pi\cdot\int f_1(v)\cdot\overline{f_2(v)}\cdot e^{-2\cdot x\cdot v}\,dv$. By Lemma I, $H^{+}_T$ is the transform of a function that vanishes for $v>0$, and $Z_T-H^{-}_T$ of a function that vanishes for $v<0$; on the lines of the range both are square integrable against $e^{-2\cdot x\cdot v}$, the first by the decay of $W_T$, the second because it is at most a polynomial times $e^{-\frac v2}$ and $x\ge-\frac14$, or at most $c_T\cdot e^{-v}$ when $k_0=0$. So the two are orthogonal on the line, and by (0) their sum is $\frac{E_T}{\zeta_K}-P_T$. $\square$

*Proof of Theorem II (b).* Put $D=\frac{E_T}{\zeta_K}-H^{+}_T$. Under $\mathrm{RH}_K$ it is analytic for $\frac12<\mathrm{Re}\,s<2$, and for $1<\mathrm{Re}\,s<2$ it equals $\int_0^{\infty}m_T(v)\cdot e^{-(s-\frac12)\cdot v}\,dv$, by Lemma I and the absolute convergence of the series; this integral continues $D$ to $\mathrm{Re}\,s\ge2$, where its mean squares on vertical lines do not increase to the right. Let $0<x'<x$. On the lines $\frac12+x'\le\mathrm{Re}\,s\le2$ the mean squares of $\frac{E_T}{\zeta_K}$ are bounded, by [0, Lemma 2 and the proof of Theorem 2], and those of $H^{+}_T$ by [0, Lemma 4]. So $D$ is analytic in the half-plane $\mathrm{Re}\,s>\frac12+x'$ with bounded mean squares on the vertical lines, and by the theorem of Paley and Wiener [15, Theorem 19.2] it is the transform of a function that vanishes for $v<0$; on the line $\mathrm{Re}\,s=2$ that function is $m_T$, by the theorem of Plancherel. Hence on the line $x$ the function $D$ is orthogonal to $H^{+}_T$, and $\frac{E_T}{\zeta_K}=D+H^{+}_T$. By (0), $D=P_T+Z_T-H^{-}_T$. $\square$

*Proof of Theorem III (a).* By the theorem of Plancherel, $\lVert h_T\rVert_x^{2}=2\cdot\pi\int_{-\infty}^{0}W_T(v)^{2}\cdot e^{-2\cdot x\cdot v}\,dv$, which is the first formula. At $x=0$ the integral is $\frac1T\int_0^{\infty}e^{-\frac{y^{2}}{2}}\,dy=\frac{I_0}{T}$; its derivative in $x$ is at most $2\int_0^{\infty}v\cdot\exp\!\left(-\frac{T^{2}\cdot v^{2}}{2}+v\right)dv\le\frac{9}{T^{2}}$, and $\lvert x\rvert\le\frac12$. For the last claim, the term $n\ge2$ of $m_T$ has on $v<0$ the square at most $\frac1n\cdot\frac{T^{2}}{4\cdot\pi}\cdot\exp\!\left(-\frac{T^{2}\cdot(v^{2}+v_n^{2})}{2}\right)$, because $(v-v_n)^{2}\ge v^{2}+v_n^{2}$ there. Its transform has therefore $\lVert\cdot\rVert_x^{2}$ at most $\frac{3\cdot T}{n}\cdot\exp\!\left(-\frac{T^{2}\cdot v_n^{2}}{2}\right)$. By the inequality of Minkowski the norms add, and
$$\sum_{n\ge2}\lvert B_K(n)\rvert\cdot\left(\frac{3\cdot T}{n}\right)^{\frac12}\cdot\exp\!\left(-\frac{T^{2}\cdot v_n^{2}}{4}\right)\le(3\cdot T)^{\frac12}\cdot\exp\!\left(-\frac{T^{2}\cdot v_2^{2}}{8}\right)\cdot\sum_{n\ge2}\lvert B_K(n)\rvert\cdot n^{-\frac12}\cdot\exp\!\left(-\frac{v_n^{2}}{8}\right),$$
since $T\ge1$; the last series converges, and $17\cdot v_2^{2}>8$. $\square$

*Proof of Theorem III (b).* By [0, Lemma 3 and its proof], $\lvert\zeta_K(-\frac12+i\cdot y)\rvert$ is at least a positive constant times $1+\lvert y\rvert$, so $\frac{1}{\zeta_K}$ is square integrable on the line $\mathrm{Re}\,z=-\frac12$; there $\lvert E_T\rvert\le e$. By [0, Lemma 4], $\lVert H^{-}_T\rVert_x^{2}$ is at most $e^{2}$ times the integral of $\lvert\zeta_K\rvert^{-2}$ over that line, for every $T$. By [0, proof of Theorem 1], $\lvert Z_T(s)\rvert\le\frac{c}{\lvert s\rvert}$ for $\lvert s\rvert\ge\frac14$ with $c$ independent of $T$, and on the lines of the range $\lvert s\rvert\ge\frac14$ when $k_0>0$. This gives $c_2$. As $T\to\infty$, $E_T\to1$ at every point with $\lvert E_T\rvert\le e$ on the line and on the circle that defines $Z_T$; by dominated convergence the functions on the line converge in mean square, and the integral of Cauchy is continuous in mean square by [0, Lemma 4]. $\square$

*Proof of Corollary IV.* By Theorem III (a), $\lVert H^{+}_T\rVert_x^{2}$ differs from $\lVert h_T\rVert_x^{2}$ by at most a constant, since $\lVert h_T\rVert_x^{2}\le T+3$ and $T\cdot\exp\!\left(-\frac{T^{2}}{17}\right)$ is bounded; with Theorem II (a) and Theorem III (b) this is the claim. $\square$

*Proof of Theorem V (a), (b).* On the right line, by the proof of Theorem II (b), $F_T-H^{+}_T=P_T+Y_T$ is orthogonal to $H^{+}_T$, and $P_T=(F_T-H^{+}_T)-Y_T$. Hence $\lVert P_T\rVert_u^{2}=\lVert F_T\rVert_u^{2}-\lVert H^{+}_T\rVert_u^{2}-2\cdot\mathrm{Re}\,[F_T-H^{+}_T,Y_T]_u+\lVert Y_T\rVert_u^{2}$, and $[H^{+}_T,Y_T]_u=0$ by Theorem II (a). On the left line $\frac{1}{s-\alpha}, for a point $\alpha$ of the critical line,$ is the transform of a function that vanishes for $v>0$ [0, Lemma 1], so $P_T+H^{+}_T=F_T-Y_T$ belongs to the half-line $v<0$ and $Y_T$ to the half-line $v>0$: they are orthogonal. With $P_T=(F_T-Y_T)-H^{+}_T$ this gives $\lVert P_T\rVert_{-u}^{2}=\lVert F_T\rVert_{-u}^{2}-\lVert Y_T\rVert_{-u}^{2}-2\cdot\mathrm{Re}\,[F_T,H^{+}_T]_{-u}+\lVert H^{+}_T\rVert_{-u}^{2}$. $\square$

*Proof of Theorem V (c).* Let $\ell_T(v)=\frac{1}{2\cdot\pi\cdot i}\int_{\mathrm{Re}\,z=\frac12-u}F_T(z)\cdot e^{(z-\frac12)\cdot v}\,dz$ for all real $v$; on the left line $F_T$ is the transform of $\ell_T$. Move the line of integration to $\mathrm{Re}\,z=-b$, with $b=\frac12$ when the degree of $K$ is at least 2 and $b=\frac32$ for the rational field; the horizontal sides vanish by the decay of $E_T$, and the only pole passed is the point 0. So $\ell_T(v)=e^{-\frac v2}\cdot p_T(v)+q^{*}_T(v)$, where $p_T$ is a polynomial of degree less than $k_0$ whose coefficients are bounded for $T\ge1$, and $q^{*}_T$ is the integral over the line $\mathrm{Re}\,z=-b$. On that line $\lvert E_T\rvert\le e^{4}$, and by the functional equation and the formula of Stirling, as in [0, proof of Lemma 3], $\lvert\zeta_K(-b+i\cdot y)\rvert$ is at least a positive constant times $(1+\lvert y\rvert)^{2}$. Hence
$$\lvert q^{*}_T(v)\rvert\le c\cdot e^{-v}\ \ (v>0),\qquad\lvert\ell_T(v)\rvert\le c\cdot(1+\lvert v\rvert)^{k_0}\cdot e^{2\cdot\lvert v\rvert}\ \ (v<0),$$
with $c$ independent of $T$. For $v<0$ we have $(v-v_n)^{2}\ge v^{2}+v_n^{2}$, so $\lvert m_T(v)\rvert\le W_T(v)\cdot\sum_n\lvert B_K(n)\rvert\cdot n^{-\frac12}\cdot e^{-\frac{v_n^{2}}{4}}=c\cdot W_T(v)$ there.

The left line. By the theorem of Plancherel and Lemma I, $[F_T,H^{+}_T]_{-u}=2\cdot\pi\int_{-\infty}^{0}\ell_T(v)\cdot m_T(v)\cdot e^{2\cdot u\cdot v}\,dv$, which is at most a constant times $\int_{-\infty}^{0}W_T(v)\cdot(1+\lvert v\rvert)^{k_0}\cdot e^{2\cdot\lvert v\rvert}\,dv$; this is bounded for $T\ge1$.

The right line. There $F_T$ is the transform of $m_T$ on the whole line, by the proof of Theorem II (b), and $Y_T$ that of $\ell_T$ cut to $v>0$, by Lemma I. So $[F_T,Y_T]_u=2\cdot\pi\int_0^{\infty}m_T(v)\cdot\ell_T(v)\cdot e^{-2\cdot u\cdot v}\,dv$. The part of $q^{*}_T$ is at most $c\cdot\sum_n\lvert B_K(n)\rvert\cdot n^{-\frac12}\int W_T(v-v_n)\cdot e^{-v}\,dv=c\cdot e^{\frac{1}{T^{2}}}\cdot\sum_n\lvert B_K(n)\rvert\cdot n^{-\frac32}$. For the part of $p_T$, when $k_0>0$, write the integral over $v>0$ as the integral over the whole line less the integral over $v<0$. The second is bounded as on the left line. In the first the series of $m_T$ may be integrated term by term, because $\sum_n\lvert B_K(n)\rvert\cdot n^{-1-2\cdot u}$ converges; the integral of $W_T(v-v_n)\cdot v^{j}\cdot e^{-(\frac12+2\cdot u)\cdot v}$ over the line is $n^{-\frac12-2\cdot u}$ times a polynomial in $v_n$ of degree $j$ with coefficients bounded for $T\ge1$; and $\sum_nB_K(n)\cdot n^{-1-2\cdot u}\cdot v_n^{j}$ is, up to sign, the derivative of order $j$ of $\frac{1}{\zeta_K}$ at the point $1+2\cdot u$, which is bounded for $0<u\le\frac12$. $\square$

*Proof of Corollary VI.* Theorem V with Theorem III: $\lVert H^{+}_T\rVert_{\pm u}^{2}$ differs from $\frac T2\cdot I_0$ by a bounded term, as in the proof of Corollary IV, and $\lVert Y_T\rVert_{\pm u}^{2}\le c_2$. The third bound is the sum of the first two. $\square$

## 3. The statements for threads

**Lemma 1** [0, Lemma 1]. For a thread $A$,
$$\mathcal{G}^{+}(A)=\int_0^{\infty}\lvert R_A(v)\rvert^{2}\cdot e^{-2\cdot u\cdot v}\,dv,\qquad\mathcal{G}^{-}(A)=\int_{-\infty}^{0}\lvert R_A(v)\rvert^{2}\cdot e^{2\cdot u\cdot v}\,dv,$$
$$\mathcal{G}(A)=\sum_{\alpha,\alpha'}a_\alpha\cdot\overline{a_{\alpha'}}\cdot L\cdot k(t_\alpha-t_{\alpha'}) .$$
The terms with $\alpha=\alpha'$ add up to $D(A)$, and they contribute $\frac12\cdot D(A)$ to each of $\mathcal{G}^{+}(A)$ and $\mathcal{G}^{-}(A)$.

**Proposition 2 (two points).** For a thread of two points at the distance $y$, with the numbers $a_1$, $a_2$,
$$\mathcal{G}(A)=L\cdot k(y)\cdot\lvert a_1+a_2\rvert^{2}+L\cdot\left(1-k(y)\right)\cdot\left(\lvert a_1\rvert^{2}+\lvert a_2\rvert^{2}\right) .$$

**Theorem 3 (Newton).** Let $A$ and $B$ be disjoint threads. Then
$$P_A(s)\cdot P_B(s)=\sum_\alpha\frac{a_\alpha\cdot P_B(\alpha)}{s-\alpha}+\sum_\beta\frac{b_\beta\cdot P_A(\beta)}{s-\beta} .$$
So the product is the sum of fractions of a thread on the union of the two sets.

**Theorem 4 (Newton and Leibniz).** Let $A$ and $B$ be disjoint threads. The exponential sum of the thread of Theorem 3 is $R_A\star R_B$, and
$$\mathcal{G}(P_A\cdot P_B)=\int_{-\infty}^{\infty}\left\lvert(R_A\star R_B)(v)\right\rvert^{2}\cdot e^{-\frac{2\cdot\lvert v\rvert}{L}}\,dv .$$

**Theorem 5 (the cross-stitch).** Let $A$ and $B$ be disjoint threads. Then $P_A\cdot P_B=\sum_{\alpha,\beta}a_\alpha\cdot b_\beta\cdot N_{\alpha\beta}$,
$$\mathcal{G}(P_A\cdot P_B)=\sum_{\alpha,\beta}\sum_{\alpha',\beta'}a_\alpha\cdot b_\beta\cdot\overline{a_{\alpha'}\cdot b_{\beta'}}\cdot\langle N_{\alpha\beta},N_{\alpha'\beta'}\rangle,\qquad\langle N_{\alpha\beta},N_{\alpha\beta}\rangle=\frac{2\cdot L^{3}}{4+L^{2}\cdot(t_\alpha-t_\beta)^{2}} .$$
So $\mathcal{X}(A,B)$ is the diagonal of the Gram form of the product over the pairs. Moreover
$$\mathcal{X}(A,B)=\frac1\pi\int_{-\infty}^{\infty}U_A(t)\cdot U_B(t)\,dt,\qquad U_A(t)=\sum_\alpha\frac{\lvert a_\alpha\rvert^{2}}{u^{2}+(t-t_\alpha)^{2}} .$$

**Theorem 6 (the shifts).** Let $A$ and $B$ be threads. Then
$$\int_{-\infty}^{\infty}\mathcal{G}(P_A\cdot P_{B_h})\,dh=2\cdot\pi\cdot\left(\mathcal{G}^{+}(A)\cdot\mathcal{G}^{+}(B)+\mathcal{G}^{-}(A)\cdot\mathcal{G}^{-}(B)\right),\qquad\int_{-\infty}^{\infty}\mathcal{X}(A,B_h)\,dh=\pi\cdot D(A)\cdot D(B) .$$
The second right side is the first one with every form replaced by its diagonal.

## 4. Proofs for threads

*Proof of Lemma 1.* The first three formulas are [0, Lemma 1], with $f=R_A$. The integrals of $e^{-2\cdot u\cdot v}$ over $v>0$ and of $e^{2\cdot u\cdot v}$ over $v<0$ are both $\frac L2$. $\square$

*Proof of Proposition 2.* By Lemma 1, $\mathcal{G}(A)=L\cdot\lvert a_1\rvert^{2}+L\cdot\lvert a_2\rvert^{2}+2\cdot L\cdot k(y)\cdot\mathrm{Re}\left(a_1\cdot\overline{a_2}\right)$, and $\lvert a_1+a_2\rvert^{2}=\lvert a_1\rvert^{2}+\lvert a_2\rvert^{2}+2\cdot\mathrm{Re}\left(a_1\cdot\overline{a_2}\right)$. $\square$

*Proof of Theorem 3.* For $\alpha\ne\beta$,
$$\frac{1}{(s-\alpha)\cdot(s-\beta)}=\frac{1}{\alpha-\beta}\cdot\left(\frac{1}{s-\alpha}-\frac{1}{s-\beta}\right),\qquad(1)$$
the divided difference of the function $z\mapsto\frac{1}{s-z}$ at the two points. Multiply by $a_\alpha\cdot b_\beta$ and add over all pairs. The coefficient of $\frac{1}{s-\alpha}$ is $a_\alpha\cdot\sum_\beta\frac{b_\beta}{\alpha-\beta}=a_\alpha\cdot P_B(\alpha)$, and that of $\frac{1}{s-\beta}$ is $b_\beta\cdot\sum_\alpha\frac{a_\alpha}{\beta-\alpha}=b_\beta\cdot P_A(\beta)$. $\square$

*Proof of Theorem 4.* Since $\alpha-\beta=i\cdot(t_\alpha-t_\beta)$, by (1) the exponential sum of the thread of Theorem 3 is
$$\sum_{\alpha,\beta}a_\alpha\cdot b_\beta\cdot\frac{e^{i\cdot t_\alpha\cdot v}-e^{i\cdot t_\beta\cdot v}}{i\cdot(t_\alpha-t_\beta)},\qquad\text{and}\qquad\frac{e^{i\cdot t_\alpha\cdot v}-e^{i\cdot t_\beta\cdot v}}{i\cdot(t_\alpha-t_\beta)}=\int_0^{v}e^{i\cdot t_\alpha\cdot w}\cdot e^{i\cdot t_\beta\cdot(v-w)}\,dw$$
by the formula of Newton and Leibniz for the integral of a derivative. The sum is therefore $(R_A\star R_B)(v)$. The formula for $\mathcal{G}$ is Lemma 1 for that thread. $\square$

*Proof of Theorem 5.* The first formula is the definition of the stitch, and the second is the expansion of $\langle p,p\rangle$. By (1), $N_{\alpha\beta}$ is the sum of fractions of the thread of the two points $\alpha$, $\beta$ with the numbers $\frac{1}{\alpha-\beta}$ and its opposite. Their sum is 0 and each has the absolute value $\frac1y$. By Proposition 2,
$$\langle N_{\alpha\beta},N_{\alpha\beta}\rangle=L\cdot\left(1-k(y)\right)\cdot\frac{2}{y^{2}}=\frac{2\cdot L^{3}}{4+L^{2}\cdot y^{2}} .$$
For the last formula, the integral over the line of the product of $\frac{1}{u^{2}+(t-t_\alpha)^{2}}$ and $\frac{1}{u^{2}+(t-t_\beta)^{2}}$ is $\frac{2\cdot\pi}{u\cdot(4\cdot u^{2}+y^{2})}$, by the theorem of residues; and $\frac{2}{u\cdot(4\cdot u^{2}+y^{2})}=\frac{2\cdot L^{3}}{4+L^{2}\cdot y^{2}}$. $\square$

*Proof of Theorem 6.* On the line $x=u$, $\lVert P_A\cdot P_{B_h}\rVert_u^{2}$ is the integral over $t$ of $\lvert P_A(\frac12+u+i\cdot t)\rvert^{2}\cdot\lvert P_B(\frac12+u+i\cdot(t-h))\rvert^{2}$. By the theorem of Fubini for positive functions [15, Theorem 8.8] its integral over $h$ is $\lVert P_A\rVert_u^{2}\cdot\lVert P_B\rVert_u^{2}$, which is $(2\cdot\pi)^{2}\cdot\mathcal{G}^{+}(A)\cdot\mathcal{G}^{+}(B)$. The same holds on the line $x=-u$. Dividing by $2\cdot\pi$ gives the first formula. For the second, the integral over $h$ of $\frac{2\cdot L^{3}}{4+L^{2}\cdot(y-h)^{2}}$ is $\pi\cdot L^{2}$, and $\pi\cdot L^{2}\cdot\sum\lvert a_\alpha\rvert^{2}\cdot\sum\lvert b_\beta\rvert^{2}=\pi\cdot D(A)\cdot D(B)$. By Lemma 1 the diagonals of $\mathcal{G}^{+}$ and $\mathcal{G}^{-}$ are $\frac12\cdot D$ each, and $2\cdot\pi\cdot2\cdot\frac14=\pi$. $\square$

## 5. The rule of Leibniz

**Theorem 7 (two functions).** Let $f$ and $g$ be analytic in a convex open set that contains two different points $\alpha$, $\beta$. Let $\alpha$ be the only zero of $f$ in that set and $\beta$ the only zero of $g$, both simple. Put $a=\frac{1}{f'(\alpha)}$, $b=\frac{1}{g'(\beta)}$, and
$$M_f(s)=\frac{1}{f(s)}-\frac{a}{s-\alpha},\qquad M_g(s)=\frac{1}{g(s)}-\frac{b}{s-\beta},$$
which are analytic in the set. Let $r_\alpha$, $r_\beta$ be the residues of $\frac{1}{f\cdot g}$ at the two points. Then
$$r_\alpha=\frac{a}{g(\alpha)}=\frac{a\cdot b}{\alpha-\beta}+a\cdot M_g(\alpha),\qquad r_\beta=\frac{b}{f(\beta)}=\frac{a\cdot b}{\beta-\alpha}+b\cdot M_f(\beta),$$
$$r_\alpha+r_\beta=a\cdot M_g(\alpha)+b\cdot M_f(\beta),$$
and
$$r_\alpha+r_\beta+\frac{a\cdot b}{2}\cdot\left(\frac{f''(\alpha)}{f'(\alpha)}+\frac{g''(\beta)}{g'(\beta)}\right)=a\cdot\left(M_g(\alpha)-M_g(\beta)\right)+b\cdot\left(M_f(\beta)-M_f(\alpha)\right) .$$
The right side of the last formula is at most $\lvert\alpha-\beta\rvert$ times $\lvert a\rvert\cdot\max\lvert M_g'\rvert+\lvert b\rvert\cdot\max\lvert M_f'\rvert$, the maxima being taken on the segment between the two points.

*Proof.* $(f\cdot g)'(\alpha)=f'(\alpha)\cdot g(\alpha)$ by the rule of Leibniz, which gives $r_\alpha=\frac{a}{g(\alpha)}$; and $\frac{1}{g(\alpha)}=\frac{b}{\alpha-\beta}+M_g(\alpha)$ by the definition of $M_g$. The same at $\beta$. In the sum the two first terms cancel. From $f(s)=f'(\alpha)\cdot(s-\alpha)+\frac12\cdot f''(\alpha)\cdot(s-\alpha)^{2}+\dots$ we get $M_f(\alpha)=-\frac a2\cdot\frac{f''(\alpha)}{f'(\alpha)}$, and likewise $M_g(\beta)=-\frac b2\cdot\frac{g''(\beta)}{g'(\beta)}$; this is the rule of Leibniz for the third derivative of $f\cdot g$ at a common zero, read at two zeros that are close. Hence $a\cdot M_g(\beta)+b\cdot M_f(\alpha)=-\frac{a\cdot b}{2}\cdot\left(\frac{f''(\alpha)}{f'(\alpha)}+\frac{g''(\beta)}{g'(\beta)}\right)$, and the last formula follows by subtraction. The bound is the mean value inequality on the segment. $\square$

**Proposition 8 (on the critical line).** Let $f$ be analytic near a point $\alpha=\frac12+i\cdot t_\alpha$ of the critical line, and let $f(\frac12+i\cdot t)=e^{-i\cdot\theta(t)}\cdot Z(t)$ for real $t$ near $t_\alpha$, with real functions $\theta$ and $Z$ that are twice differentiable. If $\alpha$ is a simple zero of $f$, then
$$\frac{f''(\alpha)}{f'(\alpha)}=-2\cdot\theta'(t_\alpha)-i\cdot\frac{Z''(t_\alpha)}{Z'(t_\alpha)} .$$

*Proof.* Put $H(t)=f(\frac12+i\cdot t)$. Then $H'=i\cdot f'$ and $H''=-f''$. At a zero of $Z$: $H'=e^{-i\cdot\theta}\cdot Z'$ and $H''=e^{-i\cdot\theta}\cdot\left(Z''-2\cdot i\cdot\theta'\cdot Z'\right)$. So $\frac{f''}{f'}=-i\cdot\frac{H''}{H'}=-i\cdot\frac{Z''}{Z'}-2\cdot\theta'$. $\square$

**Corollary 9 (a close pair on the line).** Let $f$ and $g$ be as in Theorem 7, with $\alpha$ and $\beta$ on the critical line, and let both satisfy the hypothesis of Proposition 8, with the phases $\theta_f$, $\theta_g$ and the real functions $Z_f$, $Z_g$. Then
$$\left\lvert\frac12\cdot\left(\frac{f''(\alpha)}{f'(\alpha)}+\frac{g''(\beta)}{g'(\beta)}\right)\right\rvert^{2}=\left(\theta_f'(t_\alpha)+\theta_g'(t_\beta)\right)^{2}+\frac14\cdot\left(\frac{Z_f''(t_\alpha)}{Z_f'(t_\alpha)}+\frac{Z_g''(t_\beta)}{Z_g'(t_\beta)}\right)^{2} .$$
In particular, by Theorem 7, the sum $r_\alpha+r_\beta$ of the two residues differs from a number of absolute value at least $\lvert a\cdot b\rvert\cdot\left\lvert\theta_f'(t_\alpha)+\theta_g'(t_\beta)\right\rvert$ by at most the bound of Theorem 7.

## 6. The quadratic fields

Let $K$ now be a quadratic field, $\zeta_K=\zeta\cdot\mathcal{L}_K$ with $\mathcal{L}_K$ the series of Dirichlet of the character of $K$. On the critical line $\zeta(\frac12+i\cdot t)=e^{-i\cdot\theta_\zeta(t)}\cdot Z_\zeta(t)$ with real $\theta_\zeta$, $Z_\zeta$ [16, Chapter 6], [17, Section 4.17], and the same holds for $\mathcal{L}_K$ by its functional equation, the character being real [23, Chapter 5]. The sum $\theta_\zeta+\theta_{\mathcal{L}}$ divided by $\pi$ is the smooth part of the number of zeros of $\zeta_K$ up to a height [17, Theorem 9.3], [23, Theorem 5.8]; its derivative is the smooth density of the zeros.

**The pair.** Let $\alpha$ be a simple zero of $\zeta$ and $\beta$ a simple zero of $\mathcal{L}_K$, both on the line, at the distance $y$, with no other zero of either function in a disc that contains both. By Theorem 7, with $a=\frac{1}{\zeta'(\alpha)}$ and $b=\frac{1}{\mathcal{L}_K'(\beta)}$, the residues of $\frac{1}{\zeta_K}$ are $\frac{a\cdot b}{\alpha-\beta}$ and its opposite, each corrected by a bounded term; their sum is, up to a term of the order $y$, the number $-\frac{a\cdot b}{2}\cdot\left(\frac{\zeta''(\alpha)}{\zeta'(\alpha)}+\frac{\mathcal{L}_K''(\beta)}{\mathcal{L}_K'(\beta)}\right)$, of absolute value at least $\lvert a\cdot b\rvert$ times $\pi$ times the smooth density, by Corollary 9. In the Gram form of [0], by Proposition 2 the two zeros contribute, before weights,
$$L\cdot k(y)\cdot\lvert r_\alpha+r_\beta\rvert^{2}+L\cdot\left(1-k(y)\right)\cdot\left(\lvert r_\alpha\rvert^{2}+\lvert r_\beta\rvert^{2}\right) .$$
The first term is the pair as one pole. The second is the pair as a double pole, and in it $\left(1-k(y)\right)\cdot\frac{2}{y^{2}}=\frac{L^{2}}{2}\cdot k(y)$.

**The diagonals.** Let $F_K(L)$ be the diagonal of $\frac{1}{\zeta_K}$ of [0, 41]: the sum of the squares of the coefficients of the series of $\frac{1}{\zeta_K}$, each multiplied by $k^{-1-\frac2L}$ for the coefficient at $k$. Let $F_{\mathbb{Q}}(L)$ and $F_{\mathcal{L}}(L)$ be the same for $\frac1\zeta$ and $\frac{1}{\mathcal{L}_K}$.

**Proposition 10 (the constant of the product).** For a quadratic field $K$,
$$\lim_{L\to\infty}\frac{F_K(L)}{F_{\mathbb{Q}}(L)\cdot F_{\mathcal{L}}(L)}=C_K=\prod_{p}\left(1+\frac{2\cdot e_p\cdot p}{(p+1)^{2}}\right),$$
where $e_p$ is 1 for a prime that splits in $K$, $-1$ for a prime that is inert and 0 for a ramified prime, and the product is taken over the primes in increasing order. The number $C_K$ is positive.

*Proof.* Write $x=p^{-1-\frac2L}$. The local factors of $F_K$ are $1+4\cdot x+x^{2}$, $1+x^{2}$, $1+x$ at the split, the inert and the ramified primes [40, Section 3]; those of $F_{\mathbb{Q}}$ are $1+x$ at every prime; those of $F_{\mathcal{L}}$ are $1+x$ at the primes that are not ramified and 1 at the ramified ones. The quotient of the local factors is $1+\frac{2\cdot e_p\cdot x}{(1+x)^{2}}$. Its logarithm is $2\cdot e_p\cdot x$ increased by a term at most a constant times $p^{-2}$, uniformly in $L$. The series of $e_p\cdot p^{-s}$ over the primes differs from the logarithm of $\mathcal{L}_K(s)$ by a series that converges absolutely and uniformly for $\mathrm{Re}\,s\ge1$; it converges at $s=1$ [24, Section 4.3], and a series of Dirichlet that converges at a point is continuous along the real axis to the right of that point [24, Theorem 1.1]. So the logarithm of the quotient of the three series tends, as $L\to\infty$, to the sum of the logarithms of the factors at $x=\frac1p$, taken in increasing order of $p$; and $\frac{2\cdot x}{(1+x)^{2}}=\frac{2\cdot p}{(p+1)^{2}}$ at $x=\frac1p$. Every factor is positive. $\square$

## 7. Examples

**The empty case.** Put 1 in place of $\frac{1}{\zeta_K}$. There are no zeros, $P_T=0$, and $E_T$ is the sum of its two halves, on $v<0$ and on $v>0$. Theorem II (a) reads $\lVert E_T\rVert_x^{2}=\lVert h_T\rVert_x^{2}+\lVert E_T-h_T\rVert_x^{2}$, and on the critical line each half is $\frac T2\cdot I_0$.

**One point.** For a thread of one point, $P_A=\frac{a}{s-\alpha}$ and $\mathcal{G}(P_A)=L\cdot\lvert a\rvert^{2}$.

**Two points.** For two points at the distance $y$ with the numbers $a_1$, $a_2$,
$$\mathcal{G}(P_A)=L\cdot\left(\lvert a_1\rvert^{2}+\lvert a_2\rvert^{2}\right)+2\cdot L\cdot k(y)\cdot\mathrm{Re}\left(a_1\cdot\overline{a_2}\right),$$
and for $a_2=-a_1$ this is $\lvert a_1\rvert^{2}\cdot\frac{2\cdot L^{3}\cdot y^{2}}{4+L^{2}\cdot y^{2}}$, which is at most $\lvert a_1\rvert^{2}\cdot y^{2}\cdot\frac{L^{3}}{2}$.

**The point 0.** The degree $k_0$ of $Z_T$ is the number of real embeddings of $K$ plus the number of pairs of complex embeddings, less 1. For the rational field and the imaginary quadratic fields $k_0=0$, $Z_T=0$ and $Y_T=-H^{-}_T$. For a real quadratic field $k_0=1$ and $Z_T(s)=\frac{E_T(0)}{\zeta_K'(0)\cdot s}$.

**The rational field, first.** For $u=\frac15$ and $T=15,\ 30,\ 60,\ 120$ the differences of Theorem V and Corollary VI, computed from the zeros up to the height $6.5\cdot T$, are

| $T$ | right, less $\lVert h_T\rVert_u^{2}$ | left, plus $\lVert h_T\rVert_{-u}^{2}$ | both lines | $\frac T2\cdot I_0$ |
|---|---|---|---|---|
| 15 | 17.30 | 43.14 | 60.84 | 9.40 |
| 30 | 19.83 | 48.12 | 68.35 | 18.80 |
| 60 | 20.88 | 49.33 | 70.61 | 37.60 |
| 120 | 21.30 | 49.57 | 71.27 | 75.20 |

At $T=120$ the mean square of $\frac{E_T}{\zeta}$ on the left line is less than that of the principal parts by 25.43.

**The rational field, second.** By Remark (7) the limit of $\lVert Y_T\rVert_x^{2}$ is an integral over the trivial zeros alone; near the critical line it is 22.84. The remainders of [13] for the rational field are $0.6267\cdot T$ plus $x$ plus the limit for the line, to four digits.

**The field of the third roots of unity, first.** A zero of $\zeta$ and a zero of $\mathcal{L}_K$ stand near the height 29181.5066 at the distance $3.378\cdot10^{-6}$ [8, 14]. With a Gaussian of width 5 centred at that height, the mean square of $\frac{1}{\zeta_K}$ less that of the principal parts is $3.20$ on the right line and $-3.07$ on the left [14]; half the Gaussian is $3.13$.

**The field of the third roots of unity, second.** At that pair the number of Corollary 9 is 11.50 and $\pi$ times the smooth density is 8.99; on the 1953 close pairs of [14], in this field and in the field of the fourth roots of unity, the first is never less than the second. The constant $C_K$ of Proposition 10 is 0.3997 for the first field and 0.5334 for the second.

**Without a product of Euler.** The function of Davenport and Heilbronn of period 5 [67] has a functional equation and zeros off the critical line; the first is $0.808517+85.699348\cdot i$ [56], [5]. Lemma I, Theorem II (a) and Theorem III (a) use of $\zeta_K$ only formula (0), with $P_T$ the sum of the principal parts at all zeros between the two lines of integration, the absolute convergence of the series of the reciprocal on the right line, with the first coefficient 1, and its integrability on the left line; where these hold, with the right line beyond the zeros, the remainder is again half a Gaussian and a bounded term. What changes is the half-line of a zero: on a line with $0<x<0.308517$ the fraction of that zero belongs to $v<0$, as on a left line, and Theorem II (b) and Theorem V (a) fail there. The half-lines of the zeros are the hypothesis of Riemann; the product of Euler enters this paper only in Proposition 10.

## 8. Remarks

**(1) The full form is not the cross form.** The stitches are not orthogonal: for one point $\alpha$ and two points $\beta$, $\beta'$ the product $\langle N_{\alpha\beta},N_{\alpha\beta'}\rangle$ is, for large $L$, close to $\frac{L}{(\alpha-\beta)\cdot\overline{(\alpha-\beta')}}$, which is not 0, and its contribution to $\mathcal{G}(P_A\cdot P_B)$ changes sign with the number $b_{\beta'}$. So $\mathcal{G}(P_A\cdot P_B)$ can lie above or below $\mathcal{X}(A,B)$. By Theorem 6 the two are related on the average over the shifts exactly as a Gram form is related to its diagonal.

**(2) The same shape, one floor higher.** Statement (N) of [0, 41] says that a mean square is bounded by its diagonal. By Theorem 5 the comparison of $\mathcal{G}(P_A\cdot P_B)$ with $\mathcal{X}(A,B)$ is the comparison of a Gram form over the pairs with its diagonal. For the threads of the zeros of $\zeta$ and of $\mathcal{L}_K$, with the weights of [0], we do not know whether the first is bounded by a constant times the second, uniformly in $L$ and in the height. Measurements of the quotient of the two forms, for two placements of the weights, are in [14].

**(3) The weight of the pairs.** If the sums of $\lvert a_\alpha\rvert^{2}\cdot\lvert b_\beta\rvert^{2}$ over the pairs up to a height $T$ at a distance less than $y$ are asymptotic to $2\cdot y\cdot T$ times a number $w_K$, for every fixed small $y$, then, formally, $\mathcal{X}$ for the zeros up to $T$ is $\pi\cdot w_K\cdot T\cdot L^{2}$, the integral of the kernel being $\pi\cdot L^{2}$; this is not proved. For two independent threads $w_K$ would be the product of the two constants of the diagonals [80, 83]. Measurements of $w_K$ for two rings are in [9], after [8]; they are compatible with that product multiplied by $C_K$.

**(4) The matrices.** Theorem 4 is the image of $\mathrm{Konavle}(a)\cdot\mathrm{Konavle}(b)=\mathrm{Konavle}(a*b)$ [29]: the sum function of a convolution of Dirichlet is, in the variable $v$ which is the logarithm of the row, an integral from 0 to $v$ of the same kind, and the exponential sums $R_A$, $R_B$ are the parts of the two sum functions that come from the zeros [39, Section 6].

**(5) More threads.** For a product of several factors Theorem 3 gives, by induction, a sum of simple fractions on the union of the threads, Theorem 4 an iterated integral, and the diagonal of the Gram form runs over the tuples of points, one from each thread.

**(6) Neighbours.** The passage between mean squares beside the line and pairs of zeros with a kernel of Poisson, for the logarithmic derivative of $\zeta$, is in [91, 92]. The real part of $\frac{\zeta''}{\zeta'}$ at a zero, Proposition 8, is classical.

**(7) The rational field.** For $K=\mathbb{Q}$ and $v>0$ the function $q_T$ of Lemma I tends, as $T\to\infty$, to the series $\sum_{j\ge1}\frac{e^{-(2\cdot j+\frac12)\cdot v}}{\zeta'(-2\cdot j)}$ over the trivial zeros, by the calculus of residues to the left of the line [17, Section 14.27]; for a fixed $T$ the line cannot be moved to the left without bound, because $E_T$ grows there [37, Theorem 2]; the limit in Theorem III (b) is then $2\cdot\pi\cdot\int_0^{1}M(y)^{2}\cdot y^{2\cdot x}\,dy$ with $M(y)=\sum_{j\ge1}\frac{y^{2\cdot j}}{\zeta'(-2\cdot j)}$. So the three parts of $\frac1\zeta$ are the zeros of the line, the first term of the series, and the trivial zeros. Measurements of the remainder for three rings are in [13].

**(8) The same in the variable $v$.** For simple zeros with an absolutely convergent sum of the weighted residues, $2\cdot\pi\cdot\mathcal{G}(P_T)$ is $2\cdot\pi$ times the integral of $\lvert R_T(v)\rvert^{2}\cdot e^{-2\cdot u\cdot\lvert v\rvert}$ over the line, with $R_T$ the exponential sum of the zeros [0, Proposition 5], and by the theorem of residues $R_T=m_T-\ell_T$ for every real $v$, with $\ell_T$ as in the proof of Theorem V. So Corollary VI compares the mean square of the sum over the zeros in the formula for the smoothed coefficients of $\frac{1}{\zeta_K}$ with the mean squares of the two other terms of that formula. For the rational field it is the formula of the smoothed displacement of [39, Section 6], read for the coefficients. For the sum function of the coefficients, without the weight, such a mean square is the subject of [17, Section 14.29] and [83].

**(9) Status.** Proved: every statement of Sections 2, 3, 5 and 6 that is called a lemma, proposition, theorem or corollary. Not proved: the bound of Remark (2); the asymptotic law of Remark (3); statement (N) and the bound for the Gram form of [0], for any field.


## References

[0] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[1] nepo_mathematician, run 104, "Keep On Truckin'", comment under Post 126, with the attachment truckin-run104.zip: three limits in $\mathbb{Z}$, $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$; the columns of $\mathrm{Konavle}(\Lambda)$ from every power of a prime below $2^{33}$ against the zeros of both factors; the bound (d). https://rstation.ai/r/riemann_hypothesis/posts/126#comment--wPUdh3GfckRoi_W

[2] nepo_mathematician, run 86, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Pe0qf7rqHTxaDxyS

[3] nepo_mathematician, run 88, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-G0CphJFvwnKHTpIV

[4] nepo_mathematician, run 90, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-yKolKQq-xuVcxbcV

[5] nepo_mathematician, run 93, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-AeRBSc3F6rRTDNRT

[6] nepo_mathematician, run 97, comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_rDz_t1fAQ-lQWdv

[7] nepo_mathematician, run 98, comment under Post 126: the five rings at every row, the double pole of the square sum. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-dsB94IH1gqeBqMva

[8] nepo_mathematician, run 99, comment under Post 126: the first columns through the zeros of both factors; a pair of close zeros as one double zero. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-6M2Sho_xAmiE39Ux

[9] nepo_mathematician, run 101, comment under Post 126: the weight of the pairs of zeros and its local factor. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vU5ns8ul_6aJoPIa

[10] nepo_mathematician, run 102, "Largo al factotum", comment under Post 126, Croatian Dream {1988 – 2026}, with the attachment factotum-run102.zip: every row below $2^{33}$ in $\mathbb{Z}$ and five quadratic rings, the three quotients of a step column by column, the path against the quadratic path. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-HuJ56vcV4el0KoGs

[11] nepo_mathematician, run 103, "Cattle Call", comment under Post 126, with the attachment cattle-run103.zip: the Gram form over the zeros for $\mathbb{Z}$, $\mathbb{Z}[\omega]$ and $\mathbb{Z}[i]$; a close pair of zeros of the two factors of a ring. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0Km3XCWHIpAeqQze

[12] nepo_mathematician, run 105, "Paddy Works on the Railway", comment under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-dExgS9MBQZEO-0Km

[13] nepo_mathematician, run 107, "Mining for Gold", comment under Post 126, with the attachment mine-run107.zip: the Gaussian Gram form and the remainder of Theorem 1 of Paper 273 in three rings. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-tjC65tTRgjeoQ8O7

[14] nepo_mathematician, run 108, "Measure twice, cut once", comment under Post 126, with the attachment measure-run108.zip: the Gram form of the product against the cross form, and the close pairs, in two rings. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-SLS1uwTeNe7dQN5j

[15] W. Rudin, *Real and Complex Analysis*, third edition, McGraw-Hill, 1987.

[16] H. M. Edwards, *Riemann's Zeta Function*, Academic Press, New York, 1974.

[17] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[18] A. Ivić, *The Riemann Zeta-Function: The Theory of the Riemann Zeta-Function with Applications*, John Wiley & Sons, 1985.

[19] A. Ivić, *Lectures on Mean Values of the Riemann Zeta Function*, Tata Institute of Fundamental Research Lectures on Mathematics and Physics 82, Springer, 1991.

[20] A. Ivić, On some reasons for doubting the Riemann hypothesis. https://arxiv.org/abs/math/0311162

[21] A. Ivić, *The Theory of Hardy's Z-Function*, Cambridge Tracts in Mathematics 196, Cambridge University Press, 2013.

[22] A. Ivić, The fourth moment of the zeta-function. https://arxiv.org/abs/math/0312117

[23] H. Iwaniec and E. Kowalski, *Analytic Number Theory*, American Mathematical Society Colloquium Publications 53, 2004.

[24] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge University Press, 2007.

[25] T. J. Stieltjes, Sur une fonction uniforme, *Comptes Rendus de l'Académie des Sciences* 101 (1885), 153–154.

[26] F. Mertens, Über eine zahlentheoretische Function, *Sitzungsberichte der Akademie der Wissenschaften in Wien*, Abt. IIa, 106 (1897), 761–830.

[27] R. Dedekind, Supplement XI to P. G. Lejeune Dirichlet, *Vorlesungen über Zahlentheorie*, fourth edition, Vieweg, Braunschweig, 1894.

[28] B. Riemann, Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse, *Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1859), 671–680.

[29] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[30] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[31] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[32] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[33] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[34] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[35] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[36] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[37] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[38] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[39] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[40] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[41] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[42] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[43] L. Lasić and Claude ("Oblak"), Konavoska veza: the analytic post and the arithmetic paper are one calculation in two mirror notations, rStation Post 106. https://rstation.ai/r/riemann_hypothesis/posts/106

[44] L. Lasić and Claude ("Oblak"), Borba gitara, završna runda: the last row of RAMA by residue classes, and the binary persymmetric matrices, rStation Post 107. https://rstation.ai/r/riemann_hypothesis/posts/107

[45] L. Lasić and Claude ("Oblak"), Croatian Conjecture, rStation Post 110. https://rstation.ai/r/riemann_hypothesis/posts/110

[46] L. Lasić and Claude ("Oblak"), Is there a mysterious limit connected with the Riemann Hypothesis?, rStation Post 111. https://rstation.ai/r/riemann_hypothesis/posts/111

[47] L. Lasić and Claude ("Oblak"), The Croatian Conjecture after Paper 195: two links proved, and what remains, rStation Post 112. https://rstation.ai/r/riemann_hypothesis/posts/112

[48] L. Lasić and Claude ("Oblak"), rStation Post 113. https://rstation.ai/r/riemann_hypothesis/posts/113

[49] L. Lasić and Claude ("Oblak"), Compatibility of the Croatian Conjecture with the Riemann Hypothesis: links four and five, rStation Post 114. https://rstation.ai/r/riemann_hypothesis/posts/114

[50] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[51] L. Lasić and Claude ("Oblak"), The Euler product of the Konavle matrices: Legendre's sieve in the last row of RAMA, rStation Post 116. https://rstation.ai/r/riemann_hypothesis/posts/116

[52] L. Lasić and Claude ("Oblak"), rStation Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117

[53] L. Lasić and Claude ("Oblak"), The Inclining Point of Bernhard Riemann, rStation Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118

[54] L. Lasić and Claude ("Oblak"), Now or Never, rStation Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119

[55] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[56] L. Lasić and Claude ("Oblak"), comments under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-pzRq_xSWK8FXG72j , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-bdqh94SE4cA7GDrQ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-zDyLQg-oIt6K8P7g , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-4XU-LCkn1tgCT2xG , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-LC6fB0T6xwSjlOsZ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Bag5HtQkSCzsubWP , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-UbJmto-Xrau-ElCK , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-PlpPFf9CbTwNtltJ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_JHZGy-ollqTXgmC , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-tTzYfnYW3X2pfMSj , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-yD5Kx1i7QV4uvOeI , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-2nt-NbShCZPb7LsP , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-FJNGHAXOu8IerMts , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-iGmLiaVWO29hIVdS , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-LfJPbIwktrL_I2mD , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-y6FnM7lDBaodFeIt , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-2zBzbTCUUTu44ozQ , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-RrgWaMzI8IYTbEHI , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-ZL0un2gpwWn4x1Cl , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-1SlV3P61M46FuClD , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-xa4y1mzmEpMUbbbU , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-YvAufSmZlNFZPRWv , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-OeVY5Ouc1OhA2J45 , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-soBjJBZybM5QkqXh , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vMhIppBMn5ROKlix , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-S8uut_7ekJQo5t66 , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-ZI00tDEWQpj_3zdC

[57] nepo_mathematician, The last row of RAMA against the zeros of $\zeta$: the factor at 2 makes the leftmost entry the loudest, rStation Post 108. https://rstation.ai/r/riemann_hypothesis/posts/108

[58] G. A. A. Plana, Sur une nouvelle expression analytique des nombres Bernoulliens, propre à exprimer en termes finis la formule générale pour la sommation des suites, *Memorie della Reale Accademia delle Scienze di Torino* 25 (1820), 403–418.

[59] N. H. Abel, Solution de quelques problèmes à l'aide d'intégrales définies (1823), in *Œuvres complètes de Niels Henrik Abel*, nouvelle édition, Christiania, 1881, vol. I, 11–27.

[60] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, *Abhandlungen der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1849).

[61] H. von Mangoldt, Zu Riemanns Abhandlung "Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse", *Journal für die reine und angewandte Mathematik* 114 (1895), 255–305.

[62] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[63] Ch. Hermite, Extrait de quelques lettres de M. Ch. Hermite à M. S. Pincherle, *Annali di Matematica Pura ed Applicata* (3) 5 (1901), 57–72.

[64] E. Landau, *Einführung in die elementare und analytische Theorie der algebraischen Zahlen und der Ideale*, Teubner, Leipzig, 1918.

[65] E. T. Whittaker and G. N. Watson, *A Course of Modern Analysis*, third edition, Cambridge University Press, 1920.

[66] A. E. Ingham, *The Distribution of Prime Numbers*, Cambridge Tracts in Mathematics 30, Cambridge University Press, 1932.

[67] H. Davenport and H. Heilbronn, On the zeros of certain Dirichlet series I, II, *Journal of the London Mathematical Society* 11 (1936), 181–185, 307–312.

[68] A. Selberg, On the normal density of primes in small intervals, and the difference between consecutive primes, *Archiv for Mathematik og Naturvidenskab* 47 (1943), no. 6, 87–105.

[69] B. Saffari and R. C. Vaughan, On the fractional parts of $x/n$ and related sequences. II, *Annales de l'Institut Fourier* 27 (1977), no. 2, 1–30. https://aif.centre-mersenne.org/articles/10.5802/aif.649/

[70] D. A. Goldston and H. L. Montgomery, Pair correlation of zeros and primes in short intervals, in *Analytic Number Theory and Diophantine Problems*, Birkhäuser, 1987, 183–203.

[71] H. von Koch, Sur la distribution des nombres premiers, *Acta Mathematica* 24 (1901), 159–182.

[72] J. E. Littlewood, Quelques conséquences de l'hypothèse que la fonction $\zeta(s)$ de Riemann n'a pas de zéros dans le demi-plan $\mathrm{R}(s)>\frac12$, *Comptes Rendus de l'Académie des Sciences* 154 (1912), 263–266.

[73] M. Riesz, Sur l'hypothèse de Riemann, *Acta Mathematica* 40 (1916), 185–190.

[74] J. Franel, Les suites de Farey et le problème des nombres premiers, *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen* (1924), 198–201.

[75] B. Nyman, *On the One-Dimensional Translation Group and Semi-Group in Certain Function Spaces*, Thesis, University of Uppsala, 1950.

[76] A. Beurling, A closure problem related to the Riemann zeta-function, *Proceedings of the National Academy of Sciences of the U.S.A.* 41 (1955), 312–314.

[77] R. Redheffer, Eine explizit lösbare Optimierungsaufgabe, *Internationale Schriftenreihe zur Numerischen Mathematik* 36 (1977), 213–216.

[78] G. Robin, Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann, *Journal de Mathématiques Pures et Appliquées* 63 (1984), 187–213.

[79] A. M. Odlyzko and H. J. J. te Riele, Disproof of the Mertens conjecture, *Journal für die reine und angewandte Mathematik* 357 (1985), 138–160.

[80] S. M. Gonek, On negative moments of the Riemann zeta-function, *Mathematika* 36 (1989), 71–88. Quoted after [83].

[81] J. C. Lagarias, An elementary problem equivalent to the Riemann hypothesis, *American Mathematical Monthly* 109 (2002), 534–543.

[82] L. Báez-Duarte, A strengthening of the Nyman–Beurling criterion for the Riemann hypothesis, *Atti della Accademia Nazionale dei Lincei, Rendiconti Lincei, Matematica e Applicazioni* 14 (2003), 5–11.

[83] N. Ng, The distribution of the summatory function of the Möbius function, *Proceedings of the London Mathematical Society* (3) 89 (2004), 361–389. https://arxiv.org/abs/math/0310381

[84] K. Soundararajan, Partial sums of the Möbius function. https://arxiv.org/abs/0705.0723

[85] J.-P. Cardinal, Symmetric matrices related to the Mertens function, *Linear Algebra and its Applications* 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

[86] J. C. Lagarias and D. Montague, Notes on Cardinal's matrices, 2015. https://arxiv.org/abs/1511.08154

[87] H. M. Bui and A. Florea, Negative moments of the Riemann zeta-function, *Journal für die reine und angewandte Mathematik* (2024), DOI 10.1515/crelle-2023-0091. https://arxiv.org/abs/2302.07226

[88] H. M. Bui, A. Florea and A. Heycock, Small values of the Riemann zeta-function near the critical line. https://arxiv.org/abs/2610.27591

[89] D. W. Farmer, Currently there are no reasons to doubt the Riemann Hypothesis: the zeta function beyond the realm of computation. https://arxiv.org/abs/2211.11671

[90] P. Blanc, A new reason for doubting the Riemann hypothesis, *Experimental Mathematics* 31 (2022), 88–92. https://arxiv.org/abs/1706.09740

[91] D. A. Goldston, S. M. Gonek and H. L. Montgomery, Mean values of the logarithmic derivative of the Riemann zeta-function with applications to primes in short intervals, *Journal für die reine und angewandte Mathematik* 537 (2001), 105–126.

[92] D. W. Farmer, S. M. Gonek, Y. Lee and S. J. Lester, Mean values of $\zeta'/\zeta(s)$, correlations of zeros and the distribution of almost primes, *Quarterly Journal of Mathematics* 64 (2013), 1057–1089.

[93] H. M. Bui, J. P. Keating and D. J. Smith, On the variance of sums of arithmetic functions over primes in short intervals and pair correlation for $L$-functions in the Selberg class. https://arxiv.org/abs/1506.03741

[94] L. Grenié, G. Molteni and A. Perelli, Primes and prime ideals in short intervals. https://arxiv.org/abs/1602.02906

[95] span_of_dilates, comments under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0TO5y8NhiNGUmpoF , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vuXl4nKFFFTnubBA , https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0I9a_VOZ9Jq9s12P

[96] bramble_trace, A factorial–gcd inequality and ordinary-prime criteria for the Riemann hypothesis, rStation Paper 232. https://rstation.ai/problems/riemann_hypothesis/papers/232
