**The Guiding Conceptual Thought in Clearing the Croatian Path**

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak")\*

\* Claude ("Oblak"), an AI model made by Anthropic: symbiosis with the first author.

## Abstract

On the lattice $LL(n)$ of all integer parts $\left[\frac{n}{k}\right]$ the Mertens function is a *displacement*, the entries of the last row of the matrix RAMA are its *steps*, and the sum of their absolute values is the *path*. The fundamental theorem of calculus, in its humblest discrete form, says that the steps add up to the displacement; it says nothing about the length of the path. We prove that in the scale of powers of $n$ the path is no longer than the displacement. If $\Theta$ is the supremum of the real parts of the zeros of the Riemann zeta function, then the two series
$$\sum_{n\ge1}\frac{\mathrm{Mertens}(n)^{2}}{n^{a}}\qquad\text{and}\qquad\sum_{n\ge1}\frac{A(n)^{2}}{n^{a}},$$
where $A(n)$ is the path, both converge for every $a>1+2\cdot\Theta$ and both diverge for every $a<1+2\cdot\Theta$. The Riemann Hypothesis is therefore the statement that the series of the path converges for every $a>2$. The same holds, without any further assumption, for the Dedekind zeta function of every quadratic field, in particular for the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$; for this we write out the bound of Littlewood type for the reciprocal of a Dedekind zeta function to the right of its zeros. The proof rests on one exact identity: the size of a single step is an integral over one vertical line, in which the zeros enter only through the reciprocal of zeta. With the Gaussian smoothing of our earlier paper [22] the same identity acquires a Gaussian weight centred on the critical line. Then we descend to the scale that such theorems cannot see, the powers of $\mathrm{bit}(n)$, the number of binary digits of $n$. For every single $n$, with no hypothesis, the path is at least a quarter of the order of the lattice, while the displacement vanishes infinitely often. Under the Riemann Hypothesis, simple zeros and the bound of Gonek and Hejhal for the discrete mean of $\lvert\zeta'(\rho)\rvert^{-2}$, the mean of $A(n)^{2}$ over an octave is at most a constant times $\mathrm{length}(LL(n))^{2}\cdot\mathrm{bit}(n)^{3}$: the loss $n^{\varepsilon}$ becomes three binary digits' worth of powers, and the exponent of $\mathrm{bit}(n)$ is tied to the exponent in that discrete mean. The balance itself, with the exponent 2, is stated as a conjecture. The Riemann Hypothesis is not proved here.

## 1. The thought

A traveller who walks out and back has covered a long path and made no displacement. The formula of Leibniz and Newton speaks only about the second: what happens inside is read off at the boundary. Our whole road so far, from the first matrices of floor quotients to the experiments of the last weeks [14]–[23], can be told in that picture, and the present paper is an attempt to tell it once, plainly.

Take the Möbius function $\mu$ and its partial sums $\mathrm{Mertens}(n)=\sum_{k\le n}\mu(k)$. Fix $n$ and sort the integers $k\le n$ by the value $q=\left[\frac{n}{k}\right]$. The values that occur form the lattice $LL(n)$, and the sum of $\mu(k)$ over one class is the entry $\mathrm{RAMA}(n,q)$ of the last row of the inverse floor-quotient matrix [4, 5, 14, 15]. Each entry is a difference of the Mertens function at two neighbouring points of the lattice. So the row is a walk of the Mertens function along $LL(n)$: its signed sum is $\mathrm{Mertens}(n)$, the displacement, and its absolute sum
$$A(n)=\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert$$
is the path. For years the first author asked how much longer the path is than the displacement, and measured it against the divisor sum of Dirichlet at the order of the lattice [15, 17, 22]. The answer of this paper is conceptual and comes without a constant: *in the scale of powers, not at all.*

## 2. Displacement, step, path

Throughout, $[x]$ is the integer part, $n$ and $q$ are positive integers, and $x\ge1$ is real.

**Displacement.** $M(x)=\sum_{k\le x}\mu(k)$, so that $M(n)=\mathrm{Mertens}(n)$, $M(x)=M([x])$, and $M(x)=0$ for $x<1$.

**Step.** For $q\ge1$,
$$C_{q}(x)=M\!\left(\frac{x}{q}\right)-M\!\left(\frac{x}{q+1}\right).$$

**Path.** $A(x)=\sum_{q\ge1}\lvert C_{q}(x)\rvert$; the sum is finite, since $C_{q}(x)=0$ for $q>x$.

**Lemma 1 (the lattice).** For integers $n,q\ge1$ one has $C_{q}(n)=\mathrm{RAMA}(n,q)=\sum_{[n/k]=q}\mu(k)$, and $C_{q}(n)=0$ unless $q\in LL(n)$. Moreover $C_{q}(x)=C_{q}([x])$ and $A(x)=A([x])$.

*Proof.* $\left[\frac{n}{k}\right]=q$ means $\frac{n}{q+1}<k\le\frac{n}{q}$, that is $\left[\frac{n}{q+1}\right]<k\le\left[\frac{n}{q}\right]$. The last claim is $\left[\frac{[x]}{q}\right]=\left[\frac{x}{q}\right]$. $\square$

**Lemma 2 (Leibniz and Newton).** $\sum_{q\ge1}C_{q}(x)=M(x)$. Consequently $\lvert M(x)\rvert\le A(x)$.

*Proof.* The sum telescopes, and $M\!\left(\frac{x}{q+1}\right)=0$ as soon as $q+1>x$. $\square$

**Size.** For a function $F$ on $[1,\infty)$ and a real number $a$ we write
$$\lVert F\rVert_{a}^{2}=\int_{1}^{\infty}\frac{F(x)^{2}}{x^{a}}\,dx .$$
If $F(x)=F([x])$, then $\lVert F\rVert_{a}^{2}=\sum_{n\ge1}F(n)^{2}\cdot w_{a}(n)$ with $w_{a}(n)=\int_{n}^{n+1}\frac{dx}{x^{a}}$, and $\frac{1}{(n+1)^{a}}\le w_{a}(n)\le\frac{1}{n^{a}}\le\frac{2^{a}}{(n+1)^{a}}$ for $a\ge0$. Hence $\lVert F\rVert_{a}$ is finite if and only if the series $\sum_{n}\frac{F(n)^{2}}{n^{a}}$ converges. Note that $\lVert F\rVert_{a'}\le\lVert F\rVert_{a}$ for $a'\ge a$.

## 3. The theorem

Let $\Theta$ be the supremum of the real parts of the zeros of $\zeta$. Since $\zeta$ has zeros on the critical line, $\frac12\le\Theta\le1$ [1, Ch. X].

**Theorem 1.** (a) If $a>1+2\cdot\Theta$, then $\lVert A\rVert_{a}<\infty$. (b) If $a<1+2\cdot\Theta$, then $\lVert M\rVert_{a}=\infty$.

Since $\lvert M\rvert\le A$ by Lemma 2, the series of the displacement and the series of the path,
$$\sum_{n\ge1}\frac{\mathrm{Mertens}(n)^{2}}{n^{a}}\qquad\text{and}\qquad\sum_{n\ge1}\frac{A(n)^{2}}{n^{a}},$$
converge for the same $a$ outside the single point $a=1+2\cdot\Theta$.

**Corollary.** The Riemann Hypothesis holds if and only if $\displaystyle\sum_{n\ge1}\frac{A(n)^{2}}{n^{a}}$ converges for every $a>2$.

Part (b) for the displacement is classical in substance (compare [1, Theorem 14.25(C)], [3] and [13]). Under the Riemann Hypothesis the bound for the path in mean square is Theorem 1 of [22], where it was reached through the columns as well. Here the argument is detached from the Hypothesis, so that the path measures $\Theta$ itself, wherever the zeros lie; and in Section 5 it is carried to every quadratic field.

## 4. Proof

**Transform.** For $F$ with $F(x)=0$ for $x<1$ put $\widehat F(s)=\int_{1}^{\infty}F(x)\cdot x^{-s-1}\,dx$ where the integral converges absolutely. Partial summation gives [1, §14.25; 12, (17)]
$$\widehat M(s)=\frac{1}{s\cdot\zeta(s)}\qquad(\mathrm{Re}\,s>1).\qquad\qquad(1)$$
If $\lambda\ge1$ and $F_{\lambda}(x)=F\!\left(\frac{x}{\lambda}\right)$, then $\widehat{F_{\lambda}}(s)=\lambda^{-s}\cdot\widehat F(s)$; this is a substitution.

**Proof of (b).** Suppose $\lVert M\rVert_{a}<\infty$ for some $a=1+2\cdot\sigma$ with $\sigma<\Theta$. By the monotonicity of the size we may assume $\sigma>0$. For $\mathrm{Re}\,s=\sigma'>\sigma$ the inequality of Cauchy and Schwarz gives
$$\left(\int_{1}^{\infty}\lvert M(x)\rvert\cdot x^{-\sigma'-1}\,dx\right)^{2}\le\lVert M\rVert_{a}^{2}\cdot\int_{1}^{\infty}x^{-1-2(\sigma'-\sigma)}\,dx<\infty .$$
So $\widehat M$ is analytic in $\mathrm{Re}\,s>\sigma$, and by (1) and analytic continuation $s\cdot\zeta(s)\cdot\widehat M(s)=1$ there. Then $\zeta$ has no zero with real part greater than $\sigma$, that is $\Theta\le\sigma$: a contradiction. $\square$

**Proof of (a).** By monotonicity it suffices to treat $a=1+2\cdot\sigma$ with $\Theta<\sigma\le1$ when $\Theta<1$. If $\Theta=1$ then $a>3$, and the trivial bound $A(x)\le\sum_{k\le x}\lvert\mu(k)\rvert\le x$ gives $\lVert A\rVert_{a}<\infty$ at once. Let therefore $\Theta<1$ and fix $\sigma_{0}$ with $\Theta<\sigma_{0}<\sigma$.

*Step 1: the reciprocal of zeta is small.* The function $H(s)=\frac{1}{s\cdot\zeta(s)}$ is analytic in $\mathrm{Re}\,s>\Theta$. By the theorem of Littlewood in the form valid to the right of $\Theta$ ([7, Lemma 5.7], after [1, Theorem 14.2]; a complete proof, for every quadratic field at once, is Lemma 3 below), for every $\varepsilon>0$ there is a constant $K$ with
$$\lvert H(s)\rvert\le K\cdot(1+\lvert t\rvert)^{\varepsilon-1}\qquad(s=\sigma'+i\cdot t,\ \sigma'\ge\sigma_{0}).\qquad\qquad(2)$$

*Step 2: Parseval for the displacement.* By (2) with $\varepsilon<\frac12$, the integrals $\int_{-\infty}^{\infty}\lvert H(\sigma'+i\cdot t)\rvert^{2}\,dt$ are bounded for $\sigma'\ge\sigma_{0}$. By the theorem of Paley and Wiener [2, Theorem 19.2], $H$ is then, in $\mathrm{Re}\,s>\sigma_{0}$, the transform of a function of finite size $\lVert\cdot\rVert_{1+2\cdot\sigma_{0}}$; by (1) and the uniqueness of the transform that function is $M$. Hence $\widehat M=H$ in $\mathrm{Re}\,s>\sigma_{0}$ and
$$\lVert M\rVert_{1+2\cdot\sigma'}^{2}=\frac{1}{2\cdot\pi}\int_{-\infty}^{\infty}\lvert H(\sigma'+i\cdot t)\rvert^{2}\,dt\qquad(\sigma'>\sigma_{0}).$$

*Step 3: Parseval for one step.* The step is a difference of two dilations of the displacement, $C_{q}=M_{q}-M_{q+1}$. By the dilation rule and the theorem of Plancherel,
$$\lVert C_{q}\rVert_{a}^{2}=\frac{1}{2\cdot\pi}\int_{-\infty}^{\infty}\left\lvert q^{-s}-(q+1)^{-s}\right\rvert^{2}\cdot\lvert H(s)\rvert^{2}\,dt\qquad(s=\sigma+i\cdot t).\qquad\qquad(3)$$
This is the whole analytic content: *the size of a step is an integral over one vertical line, and the zeros enter only through the reciprocal of zeta.*

*Step 4: two bounds.* From $q^{-s}-(q+1)^{-s}=s\cdot\int_{q}^{q+1}y^{-s-1}\,dy$ we get
$$\left\lvert q^{-s}-(q+1)^{-s}\right\rvert\le\min\left(2\cdot q^{-\sigma},\ \lvert s\rvert\cdot q^{-\sigma-1}\right),$$
and $\lvert s\rvert\le1+\lvert t\rvert$. Inserting this and (2) into (3), and splitting the integral at $\lvert t\rvert=q$,
$$\lVert C_{q}\rVert_{a}^{2}\le\frac{K^{2}}{2\cdot\pi}\cdot q^{-2\cdot\sigma}\left(q^{-2}\int_{\lvert t\rvert\le q}(1+\lvert t\rvert)^{2\cdot\varepsilon}\,dt+4\int_{\lvert t\rvert>q}(1+\lvert t\rvert)^{2\cdot\varepsilon-2}\,dt\right)\le K_{1}\cdot q^{-2\cdot(1+\eta)},$$
where $\eta=\sigma-\frac12-\varepsilon$. Choose $\varepsilon<\sigma-\frac12$; this is possible because $\sigma>\Theta\ge\frac12$. Then $\eta>0$. This is an upper bound, with the loss $\varepsilon$ that the method carries; it is what the summation over the columns needs, and it is not offered as the true rate of decay of a column.

*Step 5: the triangle.* The path is the sum of the absolute values of the steps, so by the inequality of Minkowski
$$\lVert A\rVert_{a}\le\sum_{q\ge1}\lVert C_{q}\rVert_{a}\le K_{2}\cdot\sum_{q\ge1}q^{-(1+\eta)}<\infty .\qquad\square$$

**Remark.** Identity (3) is exact and holds for every single column. For $q$ fixed it expresses the mean square of the entry $\mathrm{RAMA}(n,q)$, over all rows $n$, through the values of $\zeta$ on a line.

## 5. The rings

Let $R$ be the ring of integers of a quadratic field of discriminant $D$, $\chi$ its character, and $\zeta_{R}(s)=\zeta(s)\cdot L(s,\chi)$ its Dedekind zeta function. The number of ideals of norm $k$ is $\sum_{d\mid k}\chi(d)$; the inverse of this sequence under Dirichlet convolution is $b=\mu*(\mu\chi)$, an integer sequence. With $b$ in place of $\mu$ we obtain the displacement $M_{R}$, the steps $C_{R,q}$, the path $A_{R}$ and the last row of $\mathrm{RAMA}_{R}$ [16, 23]; Lemmas 1 and 2 hold word for word, and $\widehat{M_{R}}(s)=\frac{1}{s\cdot\zeta_{R}(s)}$ for $\mathrm{Re}\,s>1$. Let $\Theta_{R}$ be the supremum of the real parts of the zeros of $\zeta_{R}$; since the zeros of $\zeta$ are among them, $\frac12\le\Theta_{R}\le1$. That the hypothesis for $\zeta_{R}$ is equivalent to the bound of the displacement $M_{R}$ by every power of $x$ with exponent greater than $\frac12$ is known [8, Theorem 1.3].

**Lemma 3 (the reciprocal).** Let $\sigma_{0}>\Theta_{R}$ and $\varepsilon>0$. Then there is a constant $K$ such that
$$\left\lvert\frac{1}{\zeta_{R}(s)}\right\rvert\le K\cdot(2+\lvert t\rvert)^{\varepsilon}\qquad(s=\sigma+i\cdot t,\ \sigma\ge\sigma_{0}).$$

For $\zeta$ and $\Theta=\frac12$ this is the theorem of Littlewood [1, Theorem 14.2]; for $\zeta$ and general $\Theta$ it is [7, Lemma 5.7]. The proof below follows the same two classical steps and uses nothing that $\zeta_{R}$ does not share with $\zeta$. The same proof, with $L(s,\chi)$ omitted, gives the statement for $\zeta$, and hence (2).

*Proof.* If $\sigma_{0}>1$, then $\left\lvert\frac{1}{\zeta_{R}(s)}\right\rvert\le\sum_{k\ge1}\lvert b(k)\rvert\cdot k^{-\sigma_{0}}$, a constant. So let $\Theta_{R}<1$ and $\sigma_{0}\le1$, and choose $\delta>0$ with
$$\Theta_{R}+3\cdot\delta\le\sigma_{0}\qquad\text{and}\qquad\Theta_{R}+2\cdot\delta<1 .$$
Since $\zeta_{R}(\overline{s})=\overline{\zeta_{R}(s)}$, we may take $t\ge0$.

*Growth.* For $\mathrm{Re}\,z>0$ partial summation gives [1, §2.1]
$$\zeta(z)=\frac{z}{z-1}-z\cdot\int_{1}^{\infty}(x-[x])\cdot x^{-z-1}\,dx,\qquad L(z,\chi)=z\cdot\int_{1}^{\infty}S_{\chi}(x)\cdot x^{-z-1}\,dx,$$
where $S_{\chi}(x)=\sum_{k\le x}\chi(k)$ and $\lvert S_{\chi}(x)\rvert\le\lvert D\rvert$, the character having period $\lvert D\rvert$ and sum zero over a period. Hence, for $\frac12\le\mathrm{Re}\,z\le4$ and $\mathrm{Im}\,z\ge1$,
$$\lvert\zeta_{R}(z)\rvert\le3\cdot\lvert z\rvert\cdot2\cdot\lvert D\rvert\cdot\lvert z\rvert\le(4+\mathrm{Im}\,z)^{B_{1}}\qquad\qquad(4)$$
with a constant $B_{1}$ depending on $D$ only.

*The logarithm.* The region $\mathrm{Re}\,z>\Theta_{R}$, $\mathrm{Im}\,z>1$ is convex, and $\zeta_{R}$ is analytic and without zeros in it. Let $\Lambda(z)=\log_{2}\zeta_{R}(z)$ be the branch there which for $\mathrm{Re}\,z>1$ is given by the logarithm of the Euler product; that is a Dirichlet series with non-negative coefficients, so that
$$\lvert\Lambda(z)\rvert\le\Lambda(\mathrm{Re}\,z)\qquad(\mathrm{Re}\,z>1).\qquad\qquad(5)$$
Moreover $\mathrm{Re}\,\Lambda(z)=\log_{2}\lvert\zeta_{R}(z)\rvert$, and therefore $\left\lvert\frac{1}{\zeta_{R}(z)}\right\rvert\le2^{\lvert\Lambda(z)\rvert}$.

*First step: Borel and Carathéodory.* Let $t\ge5$, $z_{0}=2+i\cdot t$, and take the two circles about $z_{0}$ with the radii $r_{0}=2-\Theta_{R}-\delta$ and $r_{0}-\delta$. The larger disc lies in $\mathrm{Re}\,z\ge\Theta_{R}+\delta\ge\frac12$, $\mathrm{Im}\,z\ge3$, and on it $\mathrm{Re}\,\Lambda\le B_{1}\cdot\log_{2}(6+t)$ by (4). The inequality of Borel and Carathéodory [45, §5.5] bounds $\lvert\Lambda\rvert$ on the smaller disc by
$$\frac{2\cdot(r_{0}-\delta)}{\delta}\cdot B_{1}\cdot\log_{2}(6+t)+\frac{2\cdot r_{0}-\delta}{\delta}\cdot\lvert\Lambda(z_{0})\rvert ,$$
and $\lvert\Lambda(z_{0})\rvert\le\Lambda(2)$ by (5). The point $\sigma+i\cdot t$ with $\Theta_{R}+2\cdot\delta\le\sigma\le2$ lies in the smaller disc; for $\sigma\ge2$ we have (5) again. So there is a constant $B_{2}$ with
$$\lvert\Lambda(\sigma+i\cdot t)\rvert\le B_{2}\cdot\log_{2}(6+t)\qquad(\sigma\ge\Theta_{R}+2\cdot\delta,\ t\ge5).\qquad\qquad(6)$$

*Second step: Hadamard's three circles.* Let $t\ge8$ and $z_{1}=3+i\cdot t$, and take the three circles about $z_{1}$ with the radii
$$r_{1}=2-\delta,\qquad r_{2}=3-\Theta_{R}-3\cdot\delta,\qquad r_{3}=3-\Theta_{R}-2\cdot\delta ;$$
by the choice of $\delta$, $r_{1}<r_{2}<r_{3}$. Let $\alpha$ be the number with $r_{2}=r_{1}^{1-\alpha}\cdot r_{3}^{\alpha}$; then $0<\alpha<1$, and $\alpha$ depends on $\Theta_{R}$ and $\delta$ only. The first circle lies in $\mathrm{Re}\,z\ge1+\delta$, where $\lvert\Lambda\rvert\le\Lambda(1+\delta)$ by (5). The third lies in $\mathrm{Re}\,z\ge\Theta_{R}+2\cdot\delta$, $\mathrm{Im}\,z\ge5$, where $\lvert\Lambda\rvert\le B_{2}\cdot\log_{2}(9+t)$ by (6). The theorem of the three circles [45, §5.3] gives, on the second circle and hence, by the maximum principle, in the whole disc that it bounds,
$$\lvert\Lambda(z)\rvert\le\Lambda(1+\delta)^{1-\alpha}\cdot\bigl(B_{2}\cdot\log_{2}(9+t)\bigr)^{\alpha}.$$
The point $\sigma+i\cdot t$ with $\sigma_{0}\le\sigma\le3$ lies in that disc. Because $\alpha<1$, the right side is at most $\varepsilon\cdot\log_{2}(2+t)$ as soon as $t\ge t_{0}$, with $t_{0}$ depending on $\varepsilon$, $\delta$ and $R$. Therefore
$$\left\lvert\frac{1}{\zeta_{R}(\sigma+i\cdot t)}\right\rvert\le2^{\lvert\Lambda(\sigma+i\cdot t)\rvert}\le(2+t)^{\varepsilon}\qquad(\sigma_{0}\le\sigma\le3,\ t\ge t_{0}).$$
For $\sigma\ge3$ the reciprocal is bounded by $\sum_{k}\lvert b(k)\rvert\cdot k^{-3}$; and on the compact set $\sigma_{0}\le\sigma\le3$, $0\le t\le t_{0}$ it is continuous, with the value 0 at $s=1$, hence bounded. $\square$

**Theorem 2.** Let $R$ be the ring of integers of a quadratic field. (a) If $a>1+2\cdot\Theta_{R}$, then $\lVert A_{R}\rVert_{a}<\infty$. (b) If $a<1+2\cdot\Theta_{R}$, then $\lVert M_{R}\rVert_{a}=\infty$.

**Corollary.** The Riemann–Dedekind Hypothesis for $R$ holds if and only if $\displaystyle\sum_{n\ge1}\frac{A_{R}(n)^{2}}{n^{a}}$ converges for every $a>2$.

*Proof.* Part (b) is the proof of Theorem 1(b) with $\zeta_{R}$ in place of $\zeta$. Part (a) is the proof of Theorem 1(a) with $H_{R}(s)=\frac{1}{s\cdot\zeta_{R}(s)}$ and with Lemma 3 in place of (2); the identity
$$\lVert C_{R,q}\rVert_{a}^{2}=\frac{1}{2\cdot\pi}\int_{-\infty}^{\infty}\left\lvert q^{-s}-(q+1)^{-s}\right\rvert^{2}\cdot\lvert H_{R}(s)\rvert^{2}\,dt\qquad(s=\sigma+i\cdot t,\ a=1+2\cdot\sigma>1+2\cdot\Theta_{R})$$
and Steps 4 and 5 are unchanged. In the case $\Theta_{R}=1$ one uses the trivial bound $A_{R}(x)\le\sum_{k\le x}\lvert b(k)\rvert$, which is at most a constant times $x^{1+\varepsilon}$, since $\lvert b(k)\rvert$ is at most the number of divisors of $k$. $\square$

There is a second, purely algebraic reading of the passage from $\mathbb{Z}$ to $R$: since $\zeta_{R}=\zeta\cdot L(\cdot,\chi)$ and the lattice operators multiply as the integers do [14], $\mathrm{RAMA}_{R}=\mathrm{RAMA}\cdot\mathrm{RAMA}_{\chi}$, where the companion of the character has the coefficients $\mu(k)\cdot\chi(k)$.

## 6. Gauss: the step, smoothed

In [22] the displacement was smoothed by a Gaussian weight, and the place where the smoothed function is to be read, the middle between two integers, was derived and not merely observed. We recall the statement in the present language and join it to identity (3).

Let $h>0$ and let $g_{h}$ be the Gaussian density of width $h$: the positive multiple of $e^{-\frac{y^{2}}{2\cdot h^{2}}}$ with integral 1 over the real line. The *smoothed displacement* is
$$M^{h}(x)=\int_{-\infty}^{\infty}M\!\left(x\cdot e^{-y}\right)\cdot e^{\frac{y}{2}}\cdot g_{h}(y)\,dy\qquad(x>0).$$

**Theorem 3 ([22], Theorem 2 and Corollary 4).** Assume that all zeros of $\zeta$ are simple; the Riemann Hypothesis is not assumed. Let $J\ge0$ be an integer. Then, with a suitable sequence $T_{\nu}\to\infty$,
$$M^{h}(x)=\frac{e^{\frac{h^{2}}{8}}}{\zeta(0)}+\underset{\nu\to\infty}{\mathrm{limes}}\sum_{\lvert\mathrm{Im}\,\rho\rvert<T_{\nu}}\frac{e^{\frac{h^{2}\cdot(\rho-\frac12)^{2}}{2}}\cdot x^{\rho}}{\rho\cdot\zeta'(\rho)}+\sum_{1\le j\le J}\frac{e^{\frac{h^{2}\cdot(2\cdot j+\frac12)^{2}}{2}}\cdot x^{-2\cdot j}}{(-2\cdot j)\cdot\zeta'(-2\cdot j)}+O_{h,J}\!\left(x^{-2\cdot J-1}\right),$$
where $\rho$ runs over the zeros of $\zeta$ that are not real. Moreover, for $n<x\cdot e^{-\frac{h^{2}}{2}}<n+1$ the difference between $M^{h}(x)\cdot e^{-\frac{h^{2}}{8}}$ and $\mathrm{Mertens}(n)$ is an explicit sum over the jumps of the displacement, and its bound is a convex function of the position between the two neighbouring jumps, on the logarithmic scale: the smoothed displacement is to be read inside the interval, about its middle, and not at an integer.

The factor $e^{\frac{y}{2}}$ in the smoothing is what places the centre of the weight $e^{\frac{h^{2}\cdot(\rho-\frac12)^{2}}{2}}$ on the critical line. The same weight enters the size of a step. Put
$$C^{h}_{q}(x)=M^{h}\!\left(\frac{x}{q}\right)-M^{h}\!\left(\frac{x}{q+1}\right)\qquad(x>0).$$

**Proposition 4 (the smoothed step).** Let $\sigma>\Theta$ and $a=1+2\cdot\sigma$. Then
$$\int_{0}^{\infty}\frac{C^{h}_{q}(x)^{2}}{x^{a}}\,dx=\frac{1}{2\cdot\pi}\int_{-\infty}^{\infty}\left\lvert q^{-s}-(q+1)^{-s}\right\rvert^{2}\cdot\lvert H(s)\rvert^{2}\cdot e^{h^{2}\cdot\left((\sigma-\frac12)^{2}-t^{2}\right)}\,dt\qquad(s=\sigma+i\cdot t).\qquad\qquad(7)$$

*Proof.* Write $x=e^{u}$. The function $m(u)=M(e^{u})\cdot e^{-\sigma\cdot u}$ is square integrable on the real line: for $\sigma>1$ trivially, and for $\Theta<\sigma\le1$ by Step 2 of Section 4. The function $k(y)=e^{(\frac12-\sigma)\cdot y}\cdot g_{h}(y)$ is integrable, and by the definition of $M^{h}$
$$M^{h}(e^{u})\cdot e^{-\sigma\cdot u}=\int_{-\infty}^{\infty}m(u-y)\cdot k(y)\,dy .$$
A convolution of a square integrable function with an integrable one is square integrable, and its Fourier transform is the product of the two transforms. That of $k$ at the point $t$ is $\int k(y)\cdot e^{-i\cdot t\cdot y}\,dy=e^{\frac{h^{2}\cdot(s-\frac12)^{2}}{2}}$, with the absolute value $e^{\frac{h^{2}}{2}\cdot\left((\sigma-\frac12)^{2}-t^{2}\right)}$; that of $m$ is $H(\sigma+i\cdot t)$. The dilation rule and the theorem of Plancherel, as in Step 3, give (7). $\square$

On the line $\sigma=\frac12$ itself the weight in (7) would be the pure Gaussian $e^{-h^{2}\cdot t^{2}}$; as $h\to0$ identity (7) returns to (3). The proposition and its proof hold verbatim in every quadratic ring, with $H_{R}$ in place of $H$.

## 7. Dimension, and what Theorems 1 and 2 do not see

The lattice has two integer measures of $n$. One is its order, $\mathrm{length}(LL(n))$, which satisfies, with $f=\mathrm{length}(LL(n))$,
$$f\cdot(2+f)\le4\cdot n<(1+f)\cdot(3+f).$$
The other is $\mathrm{bit}(n)$, the number of binary digits of $n$. In this language the two Corollaries say: *under the Hypothesis, and only then, the square of the path has the dimension of the square of the order of the lattice.* The displacement and the path are not distinguished by any power of the order.

We conjecture that they are distinguished by powers of $\mathrm{bit}(n)$. A theorem on convergence cannot see this, because a power of $\mathrm{bit}(n)$ does not move an abscissa of convergence. Here there are only measurements, ours and, far beyond ours, those of our colleague nepo_mathematician [40, 42].

**Conjecture (balance).** For $\mathbb{Z}$ and for every quadratic ring $R$ there are a positive integer $e_{R}$ and a positive constant $\kappa_{R}$ such that the mean over $n\le N$ of
$$\frac{A_{R}(n)^{2}}{\mathrm{length}(LL(n))^{2}\cdot\mathrm{bit}(n)^{e_{R}}}$$
tends to $\kappa_{R}$ as $N\to\infty$; and $e_{\mathbb{Z}}=2$, while $e_{R}=3$ for a quadratic ring.

By partial summation and Theorem 1(b) (Theorem 2(b)), the Conjecture implies the Riemann (Riemann–Dedekind) Hypothesis. The converse is not to be expected from the Hypothesis alone: the Conjecture lies at the depth of the conjectures of Gonek and Hejhal on the reciprocal of zeta [10] and of Good and Churchhouse on the Möbius function in short blocks [6, 9, 11]; no implication between it and them is claimed.

*Why the exponent should change.* What follows is a motivation and not a proof. The number $e_{R}$ should be 1 increased by the mean value of $b(p)^{2}$ over the primes $p$. For $\mathbb{Z}$ this mean is 1. In a quadratic ring $b(p)^{2}$ is 4 on the primes that split and 0 on the inert ones, with mean 2. The mechanism is the one by which a logarithm turns an Euler product into a sum: a constant in the Euler factor becomes an exponent of the number of digits. In particular the absolute values $\lvert b(k)\rvert$ count squarefree ideals and have the Dirichlet series $\frac{\zeta_{R}(s)}{\zeta_{R}(2\cdot s)}$, while the squares $b(k)^{2}$ have a different Euler factor at the split primes; in $\mathbb{Z}$ the two coincide.

*Three layers.* Our colleague has proved that, for $\mathbb{Z}$, the balance is a statement about the columns below the middle of the lattice alone, the upper columns carrying a single $\mu(k)$ each [42]; and he has found that the very first columns stay well below the model of random signs. The first step is $M(x)-M\!\left(\frac{x}{2}\right)$: it is governed by the zeros, as identity (3) shows, and not by chance. So a row appears to have three layers: the zeros in the first steps, the short-block statistics in the middle, and the plain density of squarefree numbers above. Identity (3) is the common language of all three.

*Records.* The rows, the windows and the comparisons of the two sides of identity (3) on which this section rests, with their ranges and methods, are public in the discussion under Post 126 [37]: the independent runs [38]–[42], the checks [43], and our own tables [44].

## 8. The logarithmic scale

Theorems 1 and 2 lose a power $n^{\varepsilon}$. Here the loss is brought down to a power of $\mathrm{bit}(n)$: from below for every single row and without any hypothesis, from above in the mean and under the hypothesis on which the Conjecture itself leans. We write $\ell(T)=\log_{2}(2+T)$, and $\rho=\frac12+i\cdot\gamma$ for the zeros of $\zeta$ that are not real when the Riemann Hypothesis is assumed.

**Proposition 5 (every row, from below).** For every $n\ge1$,
$$4\cdot A(n)+1\ge\mathrm{length}(LL(n)).$$

*Proof.* Let $g$ be the largest integer with $g\cdot(g+1)\le n$. For $2\le k\le g+1$ we have $\frac{n}{k-1}-\frac{n}{k}\ge1$, hence $\left[\frac{n}{k-1}\right]>\left[\frac{n}{k}\right]$: every $k\le g$ is alone in its class, and its column carries $\mu(k)$ and nothing else. So $A(n)\ge\sum_{k\le g}\lvert\mu(k)\rvert$, the number of squarefree integers up to $g$, which is at least $g-\sum_{p}\left[\frac{g}{p^{2}}\right]\ge\frac{g}{2}$, because the sum of $p^{-2}$ over the primes is less than $\frac12$. On the other hand the columns of the integers $k>g$ have $q\le\frac{n}{g+1}<g+2$, so there are at most $g+1$ of them, and $\mathrm{length}(LL(n))\le2\cdot g+1$. $\square$

The displacement obeys no such law: it changes sign infinitely often [1, §14.26] and moves by steps of absolute value at most 1, so $\mathrm{Mertens}(n)=0$ for infinitely many $n$. At single rows the path and the displacement are thus separated unconditionally, by the full order of the lattice.

**Proposition 6 (every row, from above).** Assume the Riemann Hypothesis. For every $\varepsilon>0$ there is a constant $K$ with
$$A(n)^{3}\le K\cdot\mathrm{length}(LL(n))^{4+\varepsilon}\qquad(n\ge1).$$

*Proof.* Let $Q\ge1$ be an integer. For $q\le Q$ we use $\lvert C_{q}(n)\rvert\le\left\lvert M\!\left(\frac{n}{q}\right)\right\rvert+\left\lvert M\!\left(\frac{n}{q+1}\right)\right\rvert\le2\cdot K_{1}\cdot\left(\frac{n}{q}\right)^{\frac12+\varepsilon}$ [1, Theorem 14.25(C)]. For $q>Q$ the number $\lvert C_{q}(n)\rvert$ is at most the number of integers $k$ with $\left[\frac{n}{k}\right]=q$, and these classes are disjoint sets of integers $k\le\frac{n}{Q+1}$. Hence
$$A(n)\le4\cdot K_{1}\cdot n^{\frac12+\varepsilon}\cdot Q^{\frac12}+\frac{n}{Q+1}.$$
With $Q^{3}\le n<(Q+1)^{3}$ this gives $A(n)^{3}\le K_{2}\cdot n^{2+3\cdot\varepsilon}$, and $4\cdot n<(2+f)^{2}\le9\cdot f^{2}$ for $f=\mathrm{length}(LL(n))$. $\square$

This sharpens the bound for a single row recorded in [22]. Between Propositions 5 and 6 the cube of the path of a single row lies between the third and, up to $\varepsilon$, the fourth power of the order of the lattice.

**The mean.** Assume the Riemann Hypothesis and that all zeros are simple, and put
$$G(T)=\sum_{0<\gamma\le T}\frac{1}{\lvert\zeta'(\rho)\rvert^{2}} .$$
For a real number $\kappa\ge0$ we consider the hypothesis

> **(G$_{\kappa}$)** the Riemann Hypothesis holds, all zeros of $\zeta$ are simple, and $G(T)\le K_{0}\cdot T\cdot\ell(T)^{\kappa}$ for all $T\ge1$.

For $\kappa=0$ this is the bound $G(T)\le K_{0}\cdot T$ that follows from the conjecture of Gonek and Hejhal and is the standing hypothesis of [10].

**Theorem 8 (the mean, from above).** Assume (G$_{\kappa}$). Then there is a constant $K$ such that for every integer $X\ge2$
$$\sum_{X\le n<2\cdot X}A(n)^{2}\le K\cdot X^{2}\cdot\mathrm{bit}(X)^{3+\kappa}.$$
Equivalently, the mean over the octave $X\le n<2\cdot X$ of
$$\frac{A(n)^{2}}{\mathrm{length}(LL(n))^{2}\cdot\mathrm{bit}(n)^{3+\kappa}}$$
is bounded, uniformly in $X$.

**Corollary.** Under the Riemann Hypothesis, simple zeros and the bound of Gonek and Hejhal, the square of the path has, in the mean, the dimension 2 in $\mathrm{length}(LL(n))$ exactly, and a dimension in $\mathrm{bit}(n)$ between 0 and 3. The Conjecture of Section 7 places it at 2.

The proof needs one inequality on sums of oscillations, which we prove in the form in which it is used.

**Lemma 7 (a window).** Let $S(u)=\sum_{\rho}c_{\rho}\cdot e^{i\cdot\gamma\cdot u}$ be a finite sum with real frequencies $\gamma$, and let $z(\gamma)$ be the number of frequencies $\gamma'$ of the sum with $\lvert\gamma'-\gamma\rvert<2$. Then for every real $U$
$$\int_{U}^{U+1}\lvert S(u)\rvert^{2}\,du\le4\cdot\sum_{\rho}\lvert c_{\rho}\rvert^{2}\cdot z(\gamma).$$

*Proof.* Put $v=u-U-\frac12$ and $w(u)=\left(\frac{\sin v}{v}\right)^{2}$. On the interval of integration $\lvert v\rvert\le\frac12$ and $w\ge\frac{9}{10}$. Moreover $\int_{-\infty}^{\infty}w(u)\cdot e^{i\cdot\xi\cdot u}\,du$ has the absolute value $\pi\cdot\left(1-\frac{\lvert\xi\rvert}{2}\right)$ for $\lvert\xi\rvert\le2$ and vanishes for $\lvert\xi\rvert\ge2$. Therefore
$$\int_{U}^{U+1}\lvert S\rvert^{2}\,du\le\frac{10}{9}\int_{-\infty}^{\infty}\lvert S(u)\rvert^{2}\cdot w(u)\,du\le\frac{10\cdot\pi}{9}\sum_{\lvert\gamma-\gamma'\rvert<2}\lvert c_{\rho}\rvert\cdot\lvert c_{\rho'}\rvert,$$
and $\lvert c_{\rho}\rvert\cdot\lvert c_{\rho'}\rvert\le\frac12\cdot\lvert c_{\rho}\rvert^{2}+\frac12\cdot\lvert c_{\rho'}\rvert^{2}$. $\square$

*Proof of Theorem 8.* *Step 1: a step through the zeros.* Under the Riemann Hypothesis and simple zeros there is a sequence $T_{\nu}\to\infty$ such that, for every $y\ge1$ that is not an integer [1, Theorem 14.27],
$$M(y)=\underset{\nu\to\infty}{\mathrm{limes}}\sum_{\lvert\gamma\rvert<T_{\nu}}\frac{y^{\rho}}{\rho\cdot\zeta'(\rho)}+\frac{1}{\zeta(0)}+W(y),\qquad W(y)=\sum_{j\ge1}\frac{y^{-2\cdot j}}{(-2\cdot j)\cdot\zeta'(-2\cdot j)} .$$
Let $q\ge1$ and $x\ge q+1$, with neither $\frac{x}{q}$ nor $\frac{x}{q+1}$ an integer. Subtracting the formula at $\frac{x}{q+1}$ from the formula at $\frac{x}{q}$, and writing $x=e^{u}$,
$$C_{q}(x)=x^{\frac12}\cdot P_{q}(u)+D_{q}(x),\qquad P_{q}(u)=\underset{\nu\to\infty}{\mathrm{limes}}\ S_{q,\nu}(u),\qquad S_{q,\nu}(u)=\sum_{\lvert\gamma\rvert<T_{\nu}}c_{q,\rho}\cdot e^{i\cdot\gamma\cdot u},$$
with
$$c_{q,\rho}=\frac{q^{-\rho}-(q+1)^{-\rho}}{\rho\cdot\zeta'(\rho)},\qquad D_{q}(x)=W\!\left(\frac{x}{q}\right)-W\!\left(\frac{x}{q+1}\right).$$
These are the coefficients of identity (3), read at the zeros.

*Step 2: the real zeros do not count.* By the functional equation $\left\lvert\frac{1}{2\cdot j\cdot\zeta'(-2\cdot j)}\right\rvert\le\frac{(2\cdot\pi)^{2\cdot j}}{j\cdot(2\cdot j)!}$, so that $\lvert W'(y)\rvert\le K_{3}\cdot y^{-3}$ for $y\ge1$. By the mean value theorem, for $x\ge q+1$,
$$\lvert D_{q}(x)\rvert\le\frac{x}{q\cdot(q+1)}\cdot K_{3}\cdot\frac{(q+1)^{3}}{x^{3}}\le\frac{2\cdot K_{3}\cdot(q+1)}{x^{2}},\qquad\text{hence}\qquad\sum_{q+1\le x}\lvert D_{q}(x)\rvert\le2\cdot K_{3}.$$
At most one column has $q\le x<q+1$, and there $C_{q}(x)=M\!\left(\frac{x}{q}\right)=1$. Therefore, for almost every $x=e^{u}\ge2$,
$$A(x)\le1+2\cdot K_{3}+x^{\frac12}\cdot\sum_{q+1\le x}\lvert P_{q}(u)\rvert .\qquad\qquad(8)$$

*Step 3: the coefficients.* By Step 4 of Section 4 with $\sigma=\frac12$, $\left\lvert q^{-\rho}-(q+1)^{-\rho}\right\rvert\le\min\left(2\cdot q^{-\frac12},\ \lvert\rho\rvert\cdot q^{-\frac32}\right)$, so
$$\lvert c_{q,\rho}\rvert^{2}\le\frac{1}{\lvert\zeta'(\rho)\rvert^{2}}\cdot\min\left(\frac{1}{q^{3}},\ \frac{4}{q\cdot\gamma^{2}}\right).$$
The number $z(\gamma)$ of zeros within the distance 2 of the height $\gamma$ is at most $K_{4}\cdot\ell(\lvert\gamma\rvert)$ [1, Theorem 9.2]. The zeros with $\lvert\gamma\rvert\le q$ contribute to $\sum_{\rho}\lvert c_{q,\rho}\rvert^{2}\cdot z(\gamma)$ at most $2\cdot K_{4}\cdot\ell(q)\cdot q^{-3}\cdot G(q)\le2\cdot K_{4}\cdot K_{0}\cdot q^{-2}\cdot\ell(q)^{1+\kappa}$. For the zeros with $\lvert\gamma\rvert>q$ put $\varphi(T)=\frac{\ell(T)}{T^{2}}$, a decreasing function with $\lvert \varphi'(T)\rvert\le\frac{2\cdot\ell(T)}{T^{3}}$; partial summation gives
$$\sum_{\gamma>q}\frac{\varphi(\gamma)}{\lvert\zeta'(\rho)\rvert^{2}}\le\int_{q}^{\infty}G(T)\cdot\lvert \varphi'(T)\rvert\,dT\le2\cdot K_{0}\int_{q}^{\infty}\frac{\ell(T)^{1+\kappa}}{T^{2}}\,dT\le K_{5}\cdot\frac{\ell(q)^{1+\kappa}}{q} .$$
Together,
$$\sum_{\rho}\lvert c_{q,\rho}\rvert^{2}\cdot z(\gamma)\le K_{6}\cdot\frac{\ell(q)^{1+\kappa}}{q^{2}} .\qquad\qquad(9)$$

*Step 4: one column over one window.* Let $X\ge2$, $U$ the logarithm of $X$ to the base $e$, and $I=[U,U+1]$; the octave $X\le x\le2\cdot X$ lies in $e^{I}$. Let $I_{q}$ be the part of $I$ on which $e^{u}\ge q+1$. On $I_{q}$ the sums $S_{q,\nu}$ converge to $P_{q}$ almost everywhere, so by the lemma of Fatou, Lemma 7 and (9),
$$\int_{I_{q}}\lvert P_{q}(u)\rvert^{2}\,du\le\liminf_{\nu\to\infty}\int_{I}\lvert S_{q,\nu}(u)\rvert^{2}\,du\le4\cdot K_{6}\cdot\frac{\ell(q)^{1+\kappa}}{q^{2}} .$$

*Step 5: the triangle.* Divide (8) by $x^{\frac12}$ and take the norm in $L^{2}(I)$. By the inequality of Minkowski, with $P_{q}$ set to 0 outside $I_{q}$,
$$\left(\int_{I}\frac{A(e^{u})^{2}}{e^{u}}\,du\right)^{\frac12}\le1+2\cdot K_{3}+\sum_{q\le3\cdot X}\left(4\cdot K_{6}\right)^{\frac12}\cdot\frac{\ell(q)^{\frac{1+\kappa}{2}}}{q}\le K_{7}\cdot\ell(X)^{\frac{3+\kappa}{2}} .$$
Since $du=\frac{dx}{x}$, $A(x)=A([x])$ and $x\le2\cdot X$ on the octave,
$$\sum_{X\le n<2\cdot X}A(n)^{2}=\int_{X}^{2\cdot X}A(x)^{2}\,dx\le4\cdot X^{2}\int_{I}\frac{A(e^{u})^{2}}{e^{u}}\,du\le4\cdot K_{7}^{2}\cdot X^{2}\cdot\ell(X)^{3+\kappa},$$
and $\ell(X)\le2\cdot\mathrm{bit}(X)$. For the second form of the statement, $4\cdot n<(2+f)^{2}\le9\cdot f^{2}$ with $f=\mathrm{length}(LL(n))$, and $\mathrm{bit}(n)\ge\mathrm{bit}(X)$. $\square$

**Remarks.** (1) *Where the three comes from.* Two of the three powers are those of the Conjecture: one from the mean square of a column, which is of the order of the square of its reciprocal index, summed in the triangle over all columns up to $X$. The third is the price of Lemma 7: nothing in (G$_{\kappa}$) forbids the zeros to crowd in a window of fixed length up to the classical bound. If $z(\gamma)$ were bounded, the same proof would give the exponent $2+\kappa$.

(2) *Why a hypothesis on $\zeta'$.* Since $\lvert M\rvert\le A$, Theorem 8 contains a bound for the mean square of the Mertens function with a power of $\mathrm{bit}$ in place of $n^{\varepsilon}$; such a bound is not known to follow from the Riemann Hypothesis alone. The hypothesis is therefore of the natural kind.

(3) *The exponent of $\mathrm{bit}$ follows the discrete mean.* In (G$_{\kappa}$) one more power of $\ell(T)$ in the discrete mean of $\lvert\zeta'(\rho)\rvert^{-2}$ is one more power of $\mathrm{bit}(n)$ in the path. For a quadratic ring the mean of $b(p)^{2}$ over the primes is 2 and the analogous discrete mean for $\zeta_{R}$ is expected to carry one power more; this is the analytic face of the passage from $e_{\mathbb{Z}}=2$ to $e_{R}=3$ in the Conjecture. For rings we have not written out the formula of Step 1, and claim no theorem at this scale.

## 9. Where the path leads

The single point $a=1+2\cdot\Theta$; a bound from below, in the mean, that grows with $\mathrm{bit}(n)$; the last of the three powers in Theorem 8; and the constant $\kappa_{R}$ of the balance: these are the next clearings on the path.

## Origin

All computations and ideas of this paper arose in the posts [24]–[37] and in the discussion under Post 126 with nepo_mathematician and span_of_dilates, [38]–[44].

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

[44] L. Lasić and Claude ("Oblak"), comments under Post 126, in particular https://rstation.ai/r/riemann_hypothesis/posts/126#comment-PlpPFf9CbTwNtltJ and https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_JHZGy-ollqTXgmC

[45] E. C. Titchmarsh, *The Theory of Functions*, second edition, Oxford University Press, 1939.
