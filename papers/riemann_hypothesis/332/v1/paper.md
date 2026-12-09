# Croatian Detector

### The row of absolute values is a norm: one zero, all zeros, every $s$

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

For a natural number $n$ the row of absolute values $\mathrm{EvenAbs}(n)$ is the sum, over the even $q$, of the absolute values of the sums of $\mu$ over the intervals on which $\left[\frac nk\right]=q$. By the method of Landau we prove: if $A+iB$ is a simple zero of $\zeta$ with $B\ge14$, then $\mathrm{EvenAbs}(n)>\frac{B^{-A}}{9\cdot\lvert\zeta'(A+iB)\rvert}\cdot n^{A}$ for infinitely many $n$, with no assumption on the other zeros; for $\mathrm{Mertens}(n)$ the classical constant has $B^{-1}$ in the place of $B^{-A}$, because here each column may be given its own sign. With the theorem of Ingham the same freedom shows that the model of the row built from the zeros below a height, taken at any point, is a lower bound for the upper limit of $\mathrm{EvenAbs}(n)\cdot n^{-1/2}$. The row is a norm: $\mathrm{EvenAbs}(n)=O(n^{a+\varepsilon})$ for every $\varepsilon$ if and only if a whole family of series, of which the series of $\frac1\zeta$ is one member, converges to the right of $a$. Littlewood's method of 1912, growth turned into convergence, gives for this family the exponent $\frac23$ under the hypothesis of Riemann, and the gain $B^{1-A}$ of the detector is the growth that stops it there. All of this is the case $s=0$ of matrices $\mathrm{ARH}_s$ and $\mathrm{RAMA}_s$ which for every complex $s$ are inverse to each other on $\mathrm{LL}(M)$, carry an Euler product over the primes up to $M$ with no error of truncation, and satisfy an exact equation in which Landau's proof of 1899 that $\sum\frac{\mu(k)}k=0$ is a weighted row. Tables give the constants for the first hundred zeros. The numbers are in double precision and not certified. The hypothesis of Riemann is not resolved here.

## 0. God made the integers.

Let $n\in\mathbb N$. $\mathrm{bit}(n)$ is the number of binary digits of $n$; $\mathrm{LL}(n)$ is the set of the values $\left[\frac nk\right]$, $1\le k\le n$, and $\mathrm{length}(\mathrm{LL}(n))$ their number.
$$\mathrm{Mertens}(y)=\sum_{k\le y}\mu(k),\qquad \mathrm{Dirichlet}(n)=\sum_{k\le n}\left[\frac nk\right].$$
For an integer $q\ge1$ and real $x\ge1$ the *column* is
$$\mathrm{RAMA}(x,q)=\mathrm{Mertens}\left(\frac xq\right)-\mathrm{Mertens}\left(\frac x{1+q}\right)=\sum_{k:\ \left[\frac xk\right]=q}\mu(k),\qquad \mathrm{ARH}(x,q)=\left[\frac xq\right]-\left[\frac x{1+q}\right],$$
a sum of $\mu$ over a short interval; it is empty unless $q\in\mathrm{LL}([x])$, and $\lvert\mathrm{RAMA}(x,q)\rvert\le\mathrm{ARH}(x,q)$, $\sum_q\mathrm{ARH}(x,q)=[x]$. The *row of absolute values* over the even columns is
$$\mathrm{EvenAbs}(n)=\sum_{q\ \text{even}}\lvert\mathrm{RAMA}(n,q)\rvert,\qquad\left\lvert\mathrm{Mertens}(n)+1\right\rvert\le\mathrm{EvenAbs}(n)\quad(n\ge2)$$
(Paper 317 [26]). Hypothesis 0 of Post 135 says $1+2\cdot\mathrm{EvenAbs}(n)\le\mathrm{Dirichlet}(\mathrm{length}(\mathrm{LL}(n)))$, and Hypothesis 2 that the quotient of the left side by the right side has a limit $\mathrm{L}$ with $2\pi\cdot\zeta(2)\cdot\mathrm{L}^{2}=1$.

**The symbols of this paper.** A zero of $\zeta$ is written $\boldsymbol s=A+iB$ with $0<A<1$, $B>0$. For it,
$$z(q)=q^{-\boldsymbol s}-(1+q)^{-\boldsymbol s},\qquad J(H)=\sum_{0<B\le H}\lvert\zeta'(\boldsymbol s)\rvert^{-2}\ \ \text{(over the zeros up to the height }H).$$
*Weights* are real numbers $w(q)$, given for the even $q$, with $\lvert w(q)\rvert\le1$. Nothing else is introduced except inside proofs.

## 1. The weighted row

For weights $w$ put
$$S_w(x)=\sum_{q\ \text{even}}w(q)\cdot\mathrm{RAMA}(x,q),\qquad D_w(s)=\sum_{q\ \text{even}}w(q)\cdot\left(q^{-s}-(1+q)^{-s}\right).$$

**Lemma 1.** (a) $\lvert S_w(n)\rvert\le\mathrm{EvenAbs}(n)$, $\lvert S_w(x)\rvert\le x$, and $S_w(x)=S_w([x])$. (b) $D_w(s)$ converges absolutely and is analytic for $\mathrm{Re}\,s>0$. (c) For $\mathrm{Re}\,s>1$,
$$\int_1^{\infty}S_w(x)\cdot x^{-s-1}\,dx=\frac{D_w(s)}{s\cdot\zeta(s)} .$$

*Proof.* (a) The triangle inequality, and $\left[\frac xk\right]=\left[\frac{[x]}k\right]$. (b) $\left\lvert q^{-s}-(1+q)^{-s}\right\rvert=\left\lvert s\int_q^{1+q}y^{-s-1}dy\right\rvert\le\lvert s\rvert\cdot q^{-1-\mathrm{Re}\,s}$. (c) $\int_1^{\infty}\mathrm{Mertens}\left(\frac xq\right)x^{-s-1}dx=\frac{q^{-s}}{s\cdot\zeta(s)}$, and the sum over $q$ may be exchanged with the integral because $\sum_q\lvert\mathrm{RAMA}(x,q)\rvert\le x$. $\square$

*The same object in our earlier papers.* With $w(q)=f(q)$ for a function $f$ with the values 0 and 1, $S_w(x)=\sum_k\mu(k)\cdot f\left(\left[\frac xk\right]\right)$ is a sum of the kind of the modular stairs (Paper 197 [24]) and of the halves (Paper 317), in the line of Chebyshev's memoir of 1852 [1]. Section 6 returns to this.

## 2. One zero: the method of Landau

**Lemma (Landau [8]; Montgomery and Vaughan [17], Lemma 15.1).** Let $P(x)$ be bounded and integrable on every finite interval and $P(x)\ge0$ for $x\ge X_0$. Let $a_0$ be the infimum of the real $a$ for which $\int_{X_0}^{\infty}P(x)\,x^{-a-1}dx$ converges. Then $\int_1^{\infty}P(x)\,x^{-s-1}dx$ is analytic for $\mathrm{Re}\,s>a_0$ and is not analytic at the point $s=a_0$.

**Theorem 1.** Let $\boldsymbol s=A+iB$ be a simple zero of $\zeta$, $0<A<1$, and $w$ any weights. Then
$$\limsup_{n\to\infty}\frac{S_w(n)}{n^{A}}\ \ge\ \left\lvert\frac{D_w(\boldsymbol s)}{\boldsymbol s\cdot\zeta'(\boldsymbol s)}\right\rvert,\qquad\liminf_{n\to\infty}\frac{S_w(n)}{n^{A}}\ \le\ -\left\lvert\frac{D_w(\boldsymbol s)}{\boldsymbol s\cdot\zeta'(\boldsymbol s)}\right\rvert .$$
Nothing is assumed about the other zeros.

*Proof.* Write $R$ for the number $\frac{D_w(\boldsymbol s)}{\boldsymbol s\zeta'(\boldsymbol s)}$; if $R=0$ there is nothing to prove. Suppose there are $c<\lvert R\rvert$ and $X_0$ with $S_w(x)\le c\cdot x^{A}$ for all $x\ge X_0$. Put $P(x)=c\cdot x^{A}-S_w(x)$, non-negative for $x\ge X_0$ and $O(x)$. By Lemma 1(c), for $\mathrm{Re}\,s>1$,
$$G(s)=\int_1^{\infty}P(x)\cdot x^{-s-1}dx=\frac c{s-A}-\frac{D_w(s)}{s\cdot\zeta(s)}.\tag{1}$$
*Step 1.* The right side of (1) is meromorphic for $\mathrm{Re}\,s>0$ and analytic at every real $s>A$: $D_w$ is analytic there, $\zeta$ has no real zero in $(0,1)$, and its pole at 1 is a zero of $\frac1\zeta$. The integral converges for $\mathrm{Re}\,s>1$, so $a_0\le1$. If $a_0>A$, then $G$ would be analytic for $\mathrm{Re}\,s>a_0$, equal there to the right side of (1), which is analytic at $a_0$ as well: against the Lemma. Hence $a_0\le A$, and (1) holds, with $G$ analytic, for $\mathrm{Re}\,s>A$.

*Step 2.* For real $\theta$ and real $a>A$,
$$G(a)+\tfrac12e^{i\theta}G(a+iB)+\tfrac12e^{-i\theta}G(a-iB)=\int_1^{\infty}P(x)\cdot x^{-a-1}\cdot\left(1+\cos\left(\theta-B\cdot\mathrm{Log}\,x\right)\right)dx\ \ge\ -C_0,\tag{2}$$
where $C_0$ bounds the part over $[1,X_0]$ uniformly for $A<a<2$.

*Step 3.* Multiply (2) by $a-A$ and let $a\to A$. By (1), $(a-A)\cdot G(a)\to c$; $(a-A)\cdot G(a+iB)\to-R$, since the last term of (1) has at $\boldsymbol s$ a simple pole with the residue $R$; and $(a-A)\cdot G(a-iB)\to-\overline R$, since $S_w$ is real. So $c-\mathrm{Re}(e^{i\theta}R)\ge0$ for every $\theta$, and with $e^{i\theta}R=\lvert R\rvert$ this is $c\ge\lvert R\rvert$: a contradiction. The second statement is the first for the weights $-w$. Finally $S_w(x)=S_w([x])$ and $[x]^{A}\cdot x^{-A}\to1$. $\square$

*Remarks.* (1) For a multiple zero with $D_w(\boldsymbol s)\ne0$ the pole is of higher order and the same proof gives $\limsup=+\infty$. (2) For $\mathrm{Mertens}$ itself, that a zero with the real part $A$ forces values of the order $x^{A-\varepsilon}$ goes back to Phragmén [2] and Landau; with the constant $\frac1{\lvert\boldsymbol s\zeta'(\boldsymbol s)\rvert}$ it is in [17], Section 15.1. Pintz [21] has bounds for the mean of $\lvert\mathrm{Mertens}\rvert$ over an interval in which only $A$ and $B$ enter, neither $\zeta'$ nor simplicity, and which say *where* the large values are; the method of Landau cannot say that. What Theorem 1 adds is the weights: it holds for every choice of them on the columns, and Step 1 removes any hypothesis on the other zeros.

## 3. The detector

**Theorem 2.** Let $\boldsymbol s=A+iB$ be a simple zero of $\zeta$, $0<A<1$, $B\ge14$. Then
$$\limsup_{n\to\infty}\frac{\mathrm{EvenAbs}(n)}{n^{A}}\ \ge\ T(\boldsymbol s)\ \ge\ \frac2\pi\cdot\frac{\sum_{q\ \text{even}}\lvert z(q)\rvert}{\lvert\boldsymbol s\cdot\zeta'(\boldsymbol s)\rvert}\ \ge\ \frac{B^{-A}}{9\cdot\lvert\zeta'(\boldsymbol s)\rvert},\qquad T(\boldsymbol s)=\max_{\theta}\frac{\sum_{q\ \text{even}}\left\lvert\mathrm{Re}\left(e^{i\theta}z(q)\right)\right\rvert}{\lvert\boldsymbol s\cdot\zeta'(\boldsymbol s)\rvert}.$$

*Proof.* *First.* For a given $\theta$ let $w(q)$ be the sign of $\mathrm{Re}(e^{i\theta}z(q))$. Then $\mathrm{Re}\left(e^{i\theta}D_w(\boldsymbol s)\right)=\sum_q\lvert\mathrm{Re}(e^{i\theta}z(q))\rvert$, so $\lvert D_w(\boldsymbol s)\rvert$ is at least that; apply Lemma 1(a) and Theorem 1, and take the $\theta$ of the maximum, which exists because $\sum\lvert z(q)\rvert$ converges. *Second.* The mean of $\lvert\cos\rvert$ over the circle is $\frac2\pi$, so the mean over $\theta$ of $\sum_q\lvert\mathrm{Re}(e^{i\theta}z(q))\rvert$ is $\frac2\pi\sum_q\lvert z(q)\rvert$, and a maximum is not less than a mean. *Third.* For $q\ge2B$ and $q\le y\le1+q$ the angle $B\cdot\mathrm{Log}\frac yq$ lies between 0 and $\frac12$, hence
$$\lvert z(q)\rvert=\lvert\boldsymbol s\rvert\cdot\left\lvert\int_q^{1+q}y^{-A-1}e^{-iB\,\mathrm{Log}(y/q)}dy\right\rvert\ \ge\ \lvert\boldsymbol s\rvert\cdot\cos\tfrac12\cdot(1+q)^{-A-1}.$$
The least even $q\ge2B$ is at most $2B+2$, so the sum of $(1+q)^{-A-1}$ over these $q$ is at least $\frac12\int_{2B+3}^{\infty}y^{-A-1}dy=\frac{(2B+3)^{-A}}{2A}$. With $\lvert\boldsymbol s\rvert\ge B$, $\cos\frac12>0.877$, $A<1$ and $(2B+3)^{-A}>\frac{B^{-A}}{2.22}$ for $B\ge14$ this gives $\sum_{q\ \text{even}}\lvert z(q)\rvert>\frac{B^{1-A}}{5.1}$; and $\lvert\boldsymbol s\rvert<1.003\cdot B$, so $\frac2\pi\cdot\frac{1}{5.1\cdot1.003}>\frac19$. $\square$

The constant for $\mathrm{Mertens}$ itself is $\frac1{\lvert\boldsymbol s\zeta'(\boldsymbol s)\rvert}$, of the order $B^{-1}$; the row of absolute values has the order $B^{-A}$. The quotient $T(\boldsymbol s)\cdot\lvert\boldsymbol s\zeta'(\boldsymbol s)\rvert$ is the *gain* of the detector. The factor $\frac2\pi$ is the probability of Buffon's needle, $\mathrm{Needle}(2)$ of Paper 324 [27]: it appears here from the mean of $\lvert\cos\rvert$ and from nothing else.

**Corollary 1 (Hypothesis 0, with a measure).** If $\zeta$ has a simple zero $A+iB$ with $A>\frac12$, then for infinitely many $n$
$$1+2\cdot\mathrm{EvenAbs}(n)>\frac{B^{-A}}{5\cdot\lvert\zeta'(A+iB)\rvert}\cdot n^{A},$$
while $\mathrm{Dirichlet}(\mathrm{length}(\mathrm{LL}(n)))<2\cdot n^{1/2}\cdot\mathrm{bit}(n)$. So Hypothesis 0 fails at each such $n$ with $n^{A-\frac12}>10\cdot B^{A}\cdot\lvert\zeta'(A+iB)\rvert\cdot\mathrm{bit}(n)$.

**Corollary 2 (a bound on the row bounds $\zeta'$ from below).** If $\mathrm{EvenAbs}(n)\le C\cdot n^{a}$ for all large $n$, then $\zeta$ has no zero with real part greater than $a$, and every zero $a+iB$ on the line $\mathrm{Re}\,s=a$ is simple with
$$\lvert\zeta'(a+iB)\rvert\ \ge\ \frac{B^{-a}}{9\cdot C}.$$

*Proof.* Theorem 2 and Remark (1), read backwards. $\square$

## 4. All zeros up to a height: the theorem of Ingham

**Theorem (Ingham [13]; see Odlyzko and te Riele [15], Section 2, and Mossinghoff and Trudgian [20], Section 4).** Let $F(u)$ be bounded and integrable on finite intervals, let $\int_0^{\infty}F(u)e^{-su}du$ converge for $\mathrm{Re}\,s>0$, and let this function, less $\sum\frac{R_t}{s-it}$ over finitely many real $t$ with $\lvert t\rvert<H$ ($R_{-t}=\overline{R_t}$), extend continuously to $\mathrm{Re}\,s\ge0$, $\lvert\mathrm{Im}\,s\rvert\le H$. Then for every real $u_0$
$$\liminf_{u\to\infty}F(u)\ \le\ \sum_{\lvert t\rvert<H}\left(1-\frac{\lvert t\rvert}H\right)\cdot R_t\cdot e^{itu_0}\ \le\ \limsup_{u\to\infty}F(u).$$

*The model of the row.* For $H>0$ not an ordinate of a zero, and the zeros $\boldsymbol s=\frac12+iB$ on the critical line below $H$, assumed simple, put
$$\mathrm{Wave}_H(q,u)=2\cdot\mathrm{Re}\sum_{0<B<H}\left(1-\frac BH\right)\cdot\frac{z(q)}{\boldsymbol s\cdot\zeta'(\boldsymbol s)}\cdot e^{iBu},\qquad\mathrm{Row}_H(u)=\sum_{q\ \text{even}}\left\lvert\mathrm{Wave}_H(q,u)\right\rvert .$$
$\mathrm{Wave}_H(q,u)$ is the wave of the column $q$ in the explicit formula, cut at $H$ with Fejér's weights [7], with $u$ in the place of $\mathrm{Log}\,n$; $\mathrm{Row}_H$ is the row of absolute values of that model.

**Theorem 3.** Suppose the zeros of $\zeta$ on the critical line below the height $H$ are simple. Then for every real $u_0$
$$\limsup_{n\to\infty}\frac{\mathrm{EvenAbs}(n)}{n^{1/2}}\ \ge\ \mathrm{Row}_H(u_0).$$

*Proof.* If the left side is infinite there is nothing to prove; let it be finite. Then by Theorem 2 and Remark (1) no zero lies to the right of the critical line. Let $w(q)$ be the sign of $\mathrm{Wave}_H(q,u_0)$ and $F(u)=S_w(e^{u})\cdot e^{-u/2}$; since $S_w(n)\le\mathrm{EvenAbs}(n)$, $F$ is bounded above. By Lemma 1(c),
$$\int_0^{\infty}F(u)\cdot e^{-su}du=\frac{D_w\left(s+\frac12\right)}{\left(s+\frac12\right)\cdot\zeta\left(s+\frac12\right)},$$
at first for $\mathrm{Re}\,s>\frac12$. The right side has no singularity at a real $s>0$, and $F$ is bounded above, so by Step 1 of the proof of Theorem 1 the integral converges for $\mathrm{Re}\,s>0$. On $\mathrm{Re}\,s=0$, below the height $H$, the right side has only the simple poles $\pm iB$ with the residues $\frac{D_w(\boldsymbol s)}{\boldsymbol s\cdot\zeta'(\boldsymbol s)}$ and their conjugates. Ingham's theorem gives
$$\limsup_{u\to\infty}F(u)\ \ge\ \sum_{q\ \text{even}}w(q)\cdot\mathrm{Wave}_H(q,u_0)=\mathrm{Row}_H(u_0),$$
the exchange of the sums being allowed because $\sum_q\lvert z(q)\rvert$ converges; and $\mathrm{EvenAbs}(n)\ge S_w(n)$. $\square$

*What differs from the classical use.* Odlyzko and te Riele assume from the start that all zeros are simple and on the critical line; in Theorem 3 only the zeros below $H$ on the line are assumed simple, and the proof covers the other cases. For $\mathrm{Mertens}$ one function is given, and one searches, as Odlyzko and te Riele did with lattice reduction, for a point $u_0$ where the waves of the zeros add up. Here the weights are chosen *after* the point: every column is turned its own way. So no search is needed for the statement: every point gives a bound, and the bound is the whole model of the row at that point.

**Corollary 3 (of Ingham's theorem on $\mathrm{Mertens}$).** Ingham [13] proved: if the hypothesis of Riemann holds and the positive ordinates of the zeros are linearly independent over the rationals (finitely many relations may be allowed), then $\mathrm{Mertens}(x)\cdot x^{-1/2}$ is unbounded above and below. Since $\mathrm{EvenAbs}(n)\ge\lvert\mathrm{Mertens}(n)+1\rvert$, under the same assumption
$$\limsup_{n\to\infty}\frac{\mathrm{EvenAbs}(n)}{n^{1/2}}=\infty ;$$
and if the hypothesis of Riemann fails, the same holds by Theorem 2 and Remark (1) of Section 2. In the same way the bounds of Odlyzko and te Riele [15] and of Hurst [19] pass to the row: $\limsup\mathrm{EvenAbs}(n)\cdot n^{-1/2}>1.826$.

So unboundedness of the row is not ours. What the weights give is the *size*:

**Proposition 1 (the mean of the model).** Assume the hypothesis of Riemann, simple zeros, and linear independence of the positive ordinates below $H$. Then the mean over $u$ of $\mathrm{Row}_H(u)$ is at least $c\cdot\mathrm{Log}\,H$ for large $H$, with an absolute constant $c>0$.

*Proof.* Fix an even $q$ and write $\mathrm{Wave}_H(q,u)=\sum_jc_j\cos(B_ju+\theta_j)$. By independence (Kronecker [5]; Weyl [10]) means over $u$ are means over independent uniform angles; so the mean of the square is $\frac12\sum c_j^{2}$ and the mean of the fourth power is $3\cdot\left(\frac12\sum c_j^{2}\right)^{2}-\frac38\sum c_j^{4}$, at most three times the square of the former. Hölder's inequality then gives that the mean of $\lvert\mathrm{Wave}_H(q,\cdot)\rvert$ is at least $3^{-1/2}$ times the power $\frac12$ of the mean square. For the zeros with $B\le q\le\frac H2$ one has $\left(1-\frac BH\right)^{2}\ge\frac14$ and, by the identity of Paper 324 [27], Theorem 3, and $\sin x\ge\frac2\pi x$ on $\left[0,\frac\pi2\right]$,
$$\lvert z(q)\rvert^{2}\ \ge\ 4\cdot(q\cdot(1+q))^{-1/2}\cdot\sin^{2}\left(\tfrac B2\cdot\mathrm{Log}\left(1+\tfrac1q\right)\right)\ \ge\ \frac4{\pi^{2}}\cdot(q\cdot(1+q))^{-1/2}\cdot B^{2}\cdot\mathrm{Log}^{2}\left(1+\tfrac1q\right).$$
So the mean square is at least a positive absolute constant times $q^{-3}\cdot J(q)$. Gonek [16] proved, under the hypothesis of Riemann and simplicity, $J(q)\ge C\cdot q$; Milinovich and Ng [18] that $J(q)\ge\left(\frac3{2\pi^{3}}-\varepsilon \right)\cdot q$ for large $q$, one half of the value $\frac3{\pi^{3}}\cdot q$ conjectured by Gonek and by Hejhal. Hence the mean of $\lvert\mathrm{Wave}_H(q,\cdot)\rvert$ is at least a positive constant times $q^{-1}$ for $q_0\le q\le\frac H2$; summing over the even $q$ gives $\mathrm{Log}\,H$. $\square$

*Remarks.* (1) By Theorem 3 some point $u_0$ then gives $\limsup\mathrm{EvenAbs}(n)\cdot n^{-1/2}\ge c\cdot\mathrm{Log}\,H$. (2) Odlyzko and te Riele write ([15], 5.4) that for $\mathrm{Mertens}$ the method cannot in principle give an infinite upper limit by computation, and that their constant might be raised to about 1.5. (3) *A polynomial in $k$, and weights in $q$.* Milinovich and Ng test a zero with the polynomial $\sum_{k\le Y}\mu(k)\cdot k^{-s}$, a cut of $\frac1\zeta$, and their constant comes from $\sum_{k\le Y}\mu(k)^{2}\cdot k^{-1}=\frac6{\pi^{2}}\cdot\mathrm{Log}\,Y+O(1)$, the density of the squarefree numbers: the first factor of the magic formula of Paper 324. Here a zero is tested with weights on $q=\left[\frac nk\right]$. These are the two sides of the hyperbola of Dirichlet. Their half comes from the length $Y<T$ of the polynomial; in our numbers (5.4) the same wall appears as $q\approx H$.

## 5. Numbers

Everything in this section is computed in double precision and not certified by interval arithmetic. The zeros and $\lvert\zeta'\rvert$ are those of Paper 324, 5.1 (Odlyzko's positions [22]); the phases of $\zeta'$ are from the function of Riemann and Siegel, and the same table reproduces the exact $\mathrm{Mertens}(2^{m})$, $20\le m\le75$, within 0.0005 of $2^{m/2}$ (Paper 317).

**5.1. The detector on the first hundred zeros** is Appendix A: for each, $B$, $\lvert\zeta'\rvert$, the constant of $\mathrm{Mertens}$, $T(\boldsymbol s)$ and the gain. In short: the gain is $5.11$ at the first zero and $23.19$ at the hundredth, between $5.11$ and $23.52$ throughout; $T(\boldsymbol s)$ falls from $0.4558$ to about $0.02$.

**5.2. A wave seen on the integers.** With the weights of Theorem 2 for the first zero ($\theta=0.528$), $S_w(n)\cdot n^{-1/2}$ was computed at 6000 integers between $10^{5}$ and $10^{8}$. A least-squares fit of a wave of the frequency $14.1347$ in $\mathrm{Log}\,n$ has the amplitude $0.902$; the theory gives $2\cdot T(\boldsymbol s)=0.91$. Landau's method guarantees one half of the true amplitude. The largest value found was $1.52$: the waves of the other zeros add.

**5.3. The model of the row.** $\mathrm{Row}_H(u)$ with the even $q\le Q$ (dropping the others only lowers it), at points $u$ drawn uniformly from $[0,2\cdot10^{5}]$; the best point then refined locally.

| $H$ | zeros | $Q$ | points | mean of $\mathrm{Row}_H$ | largest value found | at $u_0$ |
|---:|---:|---:|---:|---:|---:|---:|
| 100 | 29 | 400 | 40 000 | 0.827 | 1.239 | 55 058.775 |
| 1 000 | 649 | 4 000 | 40 000 | 1.565 | 2.212 | 51 154.099 |
| 4 000 | 3 474 | 8 000 | 12 000 | 1.940 | 2.767 | 170 562.055 |
| 20 000 | 22 491 | 40 000 | 160 | 2.419 | 2.979 | 37 784.191 |

By Theorem 3, *if these numbers are as accurate as we believe*, $\limsup\mathrm{EvenAbs}(n)\cdot n^{-1/2}\ge2.97$. From $\mathrm{Mertens}$ alone, by Corollary 3, one has $1.826$ (Hurst, with lattice reduction and certified arithmetic); here no search is made. For comparison, at 300 integers drawn from $[10^{7},10^{8}]$ the quotient $\mathrm{EvenAbs}(n)\cdot n^{-1/2}$ itself lies between $2.17$ and $3.25$, with the mean $2.74$; and $\mathrm{L}\cdot\mathrm{Log}\left(n^{1/2}\right)=2.76$ at $n=5\cdot10^{7}$. So the bound $2.97$ is passed already below $10^{8}$: Theorem 3 does not yet say more than the integers show, it says that what they show returns for ever.

**5.4. The slope is $\mathrm{L}$.** From $H=100$ to $1000$ the mean grows by $0.738$, that is $0.320$ for each unit of $\mathrm{Log}\,H$; from $4000$ to $20\,000$ by $0.479$, that is $0.298$. The model of Paper 317, 7.2, read for $\mathrm{Row}_H$, gives the number $\mathrm{L}=0.3110$ of Hypothesis 2, $2\pi\cdot\zeta(2)\cdot\mathrm{L}^{2}=1$. Hypothesis 2 itself says $\mathrm{EvenAbs}(n)\cdot n^{-1/2}\approx\mathrm{L}\cdot\mathrm{Log}\left(n^{1/2}\right)$. So in the model *the height $H$ stands in the place of $n^{1/2}$*: the zeros below $H$ describe the columns up to $q$ about $H$. This is an observation, not a theorem.

## 6. Who sees a zero, and who is blind

For weights $w$ the wave of a zero $\boldsymbol s$ in $S_w$ has the amplitude $2\cdot\frac{\lvert D_w(\boldsymbol s)\rvert}{\lvert\boldsymbol s\zeta'(\boldsymbol s)\rvert}$. Everything is in the number $D_w(\boldsymbol s)$.

**Proposition 2 (arithmetical weights are blind).** For $w(q)=1$ on all even $q$,
$$D_w(s)=\sum_{j\ge2}(-1)^{j}\cdot j^{-s}=1-\left(1-2^{1-s}\right)\cdot\zeta(s),\qquad\text{so}\quad D_w(\boldsymbol s)=1\ \text{at every zero}.$$
More generally, let $w$ be periodic in $q$ with a period $m$, and let the difference $w(q)-w(q-1)$ depend only on the greatest common divisor of $q$ and $m$. Then $D_w(s)$ is a constant plus a finite combination of the functions $d^{-s}\cdot\zeta(s)$, $d$ dividing $m$, and $D_w(\boldsymbol s)$ is the same constant at every zero.

*Proof.* Summation by parts: $D_w(s)=\sum_{j\ge2}\left(w(j)-w(j-1)\right)\cdot j^{-s}$, with $w$ put equal to 0 at the odd arguments; for $w=1$ this is the alternating series. In the general case a function of the greatest common divisor is a combination of the indicators of "$d$ divides $q$", and $\sum_{d\mid q}q^{-s}=d^{-s}\cdot\zeta(s)$. $\square$

So the identity "the even columns sum to $\mathrm{Mertens}(n)+1$" is $D_w(\boldsymbol s)=1$: such weights see exactly what $\mathrm{Mertens}$ sees, with the gain 1. (For a general periodic $w$ the values of Dirichlet's $L$-functions at $\boldsymbol s$ enter; we do not pursue this.)

**Analytical weights see.** The weights of the detector are the signs of $\cos(B\cdot\mathrm{Log}\,q+\theta)$ up to a slowly varying phase: periodic in $\mathrm{Log}\,q$, not in $q$. For them $\lvert D_w(\boldsymbol s)\rvert$ is of the order $B^{1-A}$.

The distinction between the arithmetical and the analytical side, which our posts have followed since Post 106 [29], has here an exact form: *periodicity in $q$ is blind to a zero; periodicity in $\mathrm{Log}\,q$ amplifies it.* And $\mathrm{EvenAbs}(n)$ is the supremum of $S_w(n)$ over all weights, so it carries both.

## 7. The series of $\frac1\zeta$, and its whole family

Littlewood [9] proved in 1912: if the hypothesis of Riemann holds, the series $\sum_k\mu(k)\cdot k^{-s}$ converges for every $s=A+iB$ with $A>\frac12$; the converse is evident, a convergent series of Dirichlet being analytic ([14], 14.25). So the hypothesis of Riemann is the convergence of one series in the half-plane. The row puts that series into a family.

For bounded real weights $w$ (put $w=0$ at the odd numbers and at 0) let
$$c_w(r)=\sum_{k\cdot j=r}\mu(k)\cdot\left(w(j)-w(j-1)\right),\qquad\text{so that}\quad\sum_{r\le x}c_w(r)=\sum_k\mu(k)\cdot w\left(\left[\tfrac xk\right]\right)=S_w(x).$$
For $w=1$ on the even numbers, $c_w(r)=\mu(r)$ for $r\ge3$, and the partial sums are $\mathrm{Mertens}(x)+1$: this member is the series of $\frac1\zeta$, up to its first two terms.

**Theorem 4 (one row, all series).** Let $0<a<1$. The following are equivalent.

(i) For every bounded $w$ the series $\sum_rc_w(r)\cdot r^{-s}$ converges at every $s=A+iB$ with $A>a$.

(ii) For every $\varepsilon>0$ there is $C$ with $\mathrm{EvenAbs}(n)\le C\cdot n^{a+\varepsilon}$ for all $n$.

If they hold, the sum of the series is $\frac{D_w(s)}{\zeta(s)}$, and $\zeta$ has no zero with the real part greater than $a$.

*Proof.* (ii) gives (i): $\lvert S_w(n)\rvert\le\sup\lvert w\rvert\cdot\mathrm{EvenAbs}(n)$, and a series of Dirichlet whose partial sums are $O(n^{a+\varepsilon})$ converges for $A>a+\varepsilon$, by partial summation. (i) gives (ii): fix $\varepsilon$. Convergence at the real point $a+\frac \varepsilon 2$ makes the partial sums of $c_w(r)\cdot r^{-a-\varepsilon/2}$ bounded, and partial summation back gives $\lvert S_w(n)\rvert\le C_w\cdot n^{a+\varepsilon/2}$, with a constant that depends on $w$. Now the bounded real sequences on the even numbers, with the norm $\sup\lvert w\rvert$, are a Banach space, and for each $n$
$$w\ \longmapsto\ n^{-a-\varepsilon/2}\cdot S_w(n)=n^{-a-\varepsilon/2}\cdot\sum_{q\ \text{even}}w(q)\cdot\mathrm{RAMA}(n,q)$$
is a linear functional on it, of the norm exactly $n^{-a-\varepsilon/2}\cdot\mathrm{EvenAbs}(n)$: the norm is attained at the signs of the columns. These functionals are bounded at every $w$; by the theorem of Banach and Steinhaus [11] their norms are bounded. The sum is $\frac{D_w(s)}{\zeta(s)}$ by Lemma 1(c) and analytic continuation, and the member $w=1$ shows that $\frac1\zeta$ is analytic for $A>a$. $\square$

**Proposition 3 (growth).** For bounded $w$, $\sup\lvert w\rvert\le1$, and $s=A+iB$ with $0<A<1$, $B\ge2$: $\lvert D_w(s)\rvert\le\frac{4}{A\cdot(1-A)}\cdot B^{1-A}$.

*Proof.* $\lvert z(q)\rvert\le2\cdot q^{-A}$ always, and $\lvert z(q)\rvert\le\lvert s\rvert\cdot q^{-A-1}$ by the integral of Lemma 1. Use the first for $q\le B$ and the second for $q>B$. $\square$

By Theorem 2 this order is attained: the weights tuned to a height $B$ give $\lvert D_w(A+iB)\rvert>\frac{B^{1-A}}{9}$. The exponent $1-A$ of the growth of $D_w$ in the height is the exponent of the gain of the detector.

**Littlewood's method, applied to the family.** Littlewood [9] does not sum. From the theorem of the three circles he obtains, under the hypothesis of Riemann, $\frac1{\zeta(s)}=O(B^{\varepsilon})$ for $A\ge\frac12+\varepsilon$, and a theorem on the series of Dirichlet turns slow growth into convergence. That theorem, of Landau and Schnee (see [12]): *if $\lvert c(r)\rvert=O(r^{\varepsilon})$ for every $\varepsilon>0$, and the function of the series is regular for $A>h$ and $O(B^{g+\varepsilon})$ for $A\ge h+\varepsilon$, then the series converges for $A>\frac{h+g}{1+g}$.* For the series of $\frac1\zeta$ one has $h=\frac12$, $g=0$: Littlewood's half-plane.

**Corollary 4 (the exponent $\frac23$, by growth).** Under the hypothesis of Riemann every member of the family converges for $A>\frac23$, and hence $\mathrm{EvenAbs}(n)=O(n^{2/3+\varepsilon})$ for every $\varepsilon>0$.

*Proof.* $\lvert c_w(r)\rvert$ is at most twice the number of divisors of $r$. The function is $\frac{D_w(s)}{\zeta(s)}$, regular for $A>\frac12$ and, by Proposition 3 (for $A\ge1$ the bound of its proof is $O(\mathrm{Log}\,B)$) and Littlewood, $O(B^{\frac12+\varepsilon})$ for $A\ge\frac12+\varepsilon$. The theorem with $h=\frac12$, $g=\frac12$ gives $\frac{\frac12+\frac12}{1+\frac12}=\frac23$. The second statement is Theorem 4. $\square$

This is Proposition 6 of Paper 317 again, proved there by splitting the row at $n^{1/3}$; here it comes from growth alone. So three things are one: the gain $B^{1-A}$ of the detector, the growth of $D_w$ in the height, and the gap between $\frac12$ and $\frac23$. The method of growth cannot pass $\frac23$ for the family as long as only the size of $D_w$ is used; to reach $\frac12$ one must see cancellation.

So $\mathrm{EvenAbs}(n)$ is exactly the norm that decides, for all weights at once, where the family converges. On this scale:

| | what is known or supposed | the family converges for |
|---|---|---|
| without hypothesis | $\mathrm{EvenAbs}(n)\le n$ | $A>1$ |
| hypothesis of Riemann | the member $w=1$ (Littlewood); $\mathrm{EvenAbs}(n)=O(n^{2/3+\varepsilon})$ (Paper 317, Proposition 6) | $A>\frac23$ |
| Hypothesis 0 | $1+2\cdot\mathrm{EvenAbs}(n)\le\mathrm{Dirichlet}(\mathrm{length}(\mathrm{LL}(n)))$ | every $A>\frac12$ |
| a zero $A+iB$, $A>\frac12$ | Theorem 2 | not for all $w$ left of $A$; the gain $B^{1-A}$ measures the failure |

**Question.** If the one series of $\frac1\zeta$ converges for every $A+iB$ with $A>\frac12$, does every series of the family converge there? By Theorem 4 this asks whether the hypothesis of Riemann implies $\mathrm{EvenAbs}(n)=O(n^{1/2+\varepsilon})$: the gap between $\frac12$ and $\frac23$ of Paper 317, which is the problem of the sums of $\mu$ over short intervals. We do not know the answer.

*At a single point.* For a given $s=A+iB$ with $A>\frac12$ which is not a zero, the value which the member $w$ must have there is $\frac{D_w(s)}{\zeta(s)}$; for the weights of the detector tuned to this $B$, $\lvert D_w(s)\rvert$ is of the order $B^{1-A}$, for the arithmetical weights of Proposition 2 it is bounded. The family tests $\frac1\zeta$ at the point $s$ with $B^{1-A}$ times the strength of the one series.

## 8. Every $s$: the matrices

Section 0 and all our earlier papers are the case $s=0$ of the following. For a level $M\in\mathbb N$, a column $q$ and a complex $s$ let
$$\mathrm{ARH}_s(M,q)=\sum_{\left[\frac M{1+q}\right]<k\le\left[\frac Mq\right]}k^{-s},\qquad\mathrm{RAMA}_s(M,q)=\sum_{\left[\frac M{1+q}\right]<k\le\left[\frac Mq\right]}\mu(k)\cdot k^{-s},$$
$$\mathrm{Zeta}(M,s)=\sum_{k\le M}k^{-s},\qquad\mathrm{Mertens}(M,s)=\sum_{k\le M}\mu(k)\cdot k^{-s}.$$
So $\mathrm{ARH}_0=\mathrm{ARH}$, $\mathrm{RAMA}_0=\mathrm{RAMA}$, $\mathrm{Zeta}(M,0)=M$, $\mathrm{Mertens}(M,0)=\mathrm{Mertens}(M)$, and for every $s$ each place is "something less its neighbour":
$$\mathrm{RAMA}_s(M,q)=\mathrm{Mertens}\left(\left[\tfrac Mq\right],s\right)-\mathrm{Mertens}\left(\left[\tfrac M{1+q}\right],s\right).$$
On sequences $f(1),f(2),\ldots$ let $\left(K(k)f\right)(n)=f\left(\left[\frac nk\right]\right)$, with $f(0)=0$; then $K(k)\cdot K(j)=K(k\cdot j)$ (Paper 191 [23]).

**Theorem 5.** For every $M$ and every complex $s$:

(a) $\sum_{q\in\mathrm{LL}(M)}\mathrm{ARH}_s(M,q)=\mathrm{Zeta}(M,s)$ and $\sum_{q\in\mathrm{LL}(M)}\mathrm{RAMA}_s(M,q)=\mathrm{Mertens}(M,s)$.

(b) On $\mathrm{LL}(M)\times\mathrm{LL}(M)$, ordered increasingly, the matrices with the places $\mathrm{ARH}_s(m,q)$ and $\mathrm{RAMA}_s(m,q)$ are lower triangular with ones on the diagonal, and each is the inverse of the other.

(c) On the rows up to $M$,
$$\mathrm{RAMA}_s=\prod_{p\le M}\left(\mathrm{Iden}-p^{-s}\cdot K(p)\right)=\sum_{k\le M}\mu(k)\cdot k^{-s}\cdot K(k),\qquad\mathrm{ARH}_s=\sum_{k\le M}k^{-s}\cdot K(k).$$

(d) $\sum_{q\in\mathrm{LL}(M)}\mathrm{ARH}_s(M,q)\cdot\mathrm{Mertens}(q,s)=1$ and $\sum_{q\in\mathrm{LL}(M)}\mathrm{RAMA}_s(M,q)\cdot\mathrm{Zeta}(q,s)=1$.

*Proof.* The place $(n,q)$ of $\sum_kb_k\cdot K(k)$ is the sum of $b_k$ over the $k$ with $\left[\frac nk\right]=q$; this gives the second forms in (c) and, summed over $q$, (a). The function $k\mapsto k^{-s}$ is completely multiplicative, so $k^{-s}$ and $\mu(k)\cdot k^{-s}$ are inverse to each other for the convolution of Dirichlet, and $K(k)K(j)=K(kj)$ turns this into (b); that $\mathrm{LL}(M)$ is closed under $q\mapsto\left[\frac qk\right]$ is Paper 191. On the rows up to $M$ the operator $K(k)$ vanishes for $k>M$; so the product over the primes up to $M$, multiplied out, stops by itself at the square-free $k\le M$: this is (c). (d) is $\sum_{k\cdot j\le M}k^{-s}\cdot\mu(j)\cdot j^{-s}=1$, summed according to $q=\left[\frac Mk\right]$. $\square$

So $\mathrm{ARH}_s$ is $\zeta(s)$ in which the number $k^{-s}$ has been given its operator $K(k)$, $\mathrm{RAMA}_s$ is $\frac1{\zeta(s)}$ in the same way, and the cut at the level $M$ is exactly the truncated series. Infinity is avoided: the Euler product over the primes up to $M$ has no error of truncation. Nothing is singular at a zero of $\zeta$; the determinant is 1 for every $s$.

## 9. Every $s$: the law of the odd columns

At $s=0$ the odd columns of the row sum to $-1$ (for $M\ge2$); on this $\mathrm{EvenAbs}$ rests. Let $\mathrm{Eta}(q,s)=\sum_{j\le q}(-1)^{j-1}\cdot j^{-s}$.

**Theorem 6.** For every integer $m\ge2$, every $M\ge m$ and every complex $s$,
$$\sum_{q\in\mathrm{LL}(M)}\left(\mathrm{Zeta}(q,s)-m^{1-s}\cdot\mathrm{Zeta}\left(\left[\tfrac qm\right],s\right)\right)\cdot\mathrm{RAMA}_s(M,q)=1-m^{1-s};\qquad\text{for }m=2:\quad\sum_{q\in\mathrm{LL}(M)}\mathrm{Eta}(q,s)\cdot\mathrm{RAMA}_s(M,q)=1-2^{1-s}.$$

*Proof.* The left side is $\sum_k\mu(k)\cdot k^{-s}\cdot\left(\mathrm{Zeta}\left(\left[\frac Mk\right],s\right)-m^{1-s}\cdot\mathrm{Zeta}\left(\left[\frac{[M/m]}k\right],s\right)\right)$, because $\left[\frac{[M/k]}m\right]=\left[\frac{[M/m]}k\right]$. By Theorem 5(d) at the levels $M$ and $\left[\frac Mm\right]$ this is $1-m^{1-s}$. For $m=2$, $\mathrm{Eta}(y,s)=\mathrm{Zeta}(y,s)-2^{1-s}\cdot\mathrm{Zeta}\left(\left[\frac y2\right],s\right)$. $\square$

At $s=0$, $\mathrm{Eta}(q,0)$ is 1 for odd and 0 for even $q$, and the right side is $1-2=-1$; for a general $m$ the right side at $s=0$ is $1-m$, the law of the modular stairs (Post 115 [36]; Paper 197). The right side $1-2^{1-s}$ is the factor that divides the alternating series from $\zeta$. For a prime power $m$ the right side $1-m^{1-s}$ is the reciprocal of the zeta function of the polynomials over the field with $m$ elements: there the sum of $\mu$ over the monic polynomials of the degree $d$ is $1,\ -m,\ 0,\ 0,\ldots$, the series of the reciprocal stops after two terms, and there is no zero to detect. Hence, for every $s$,
$$\mathrm{Mertens}(M,s)=\left(1-2^{1-s}\right)+\sum_{q\in\mathrm{LL}(M)}\left(1-\mathrm{Eta}(q,s)\right)\cdot\mathrm{RAMA}_s(M,q):$$
the weights $1-\mathrm{Eta}(q,s)$ are, at $s=0$, "the even columns".

## 10. Every $s$: the equation of Landau

Let $\mathrm{Mangoldt}(k)=\mathrm{Log}\,p$ if $k$ is a power of a prime $p$ and 0 otherwise, and $E(q)=\sum_{k\le q}\mathrm{Mangoldt}(k)-q$. The prime number theorem is $E(q)=o(q)$.

**Theorem 7.** For every $M$ and every complex $s$,
$$\frac{\partial}{\partial s}\mathrm{Mertens}(M,s)=1+\sum_{q\le M}E(q)\cdot q^{-s}\cdot\mathrm{RAMA}_s(M,q)+\sum_{q\le M}E(q)\cdot\left(q^{-s}-(1+q)^{-s}\right)\cdot\mathrm{Mertens}\left(\left[\tfrac M{1+q}\right],s\right).$$

*Proof.* From $\left(\frac1\zeta\right)'=\frac1\zeta\cdot\left(-\frac{\zeta'}\zeta\right)$ on the coefficients,
$$\frac{\partial}{\partial s}\mathrm{Mertens}(M,s)=\sum_{q\le M}\mathrm{Mangoldt}(q)\cdot q^{-s}\cdot\mathrm{Mertens}\left(\left[\tfrac Mq\right],s\right).$$
Write $\mathrm{Mangoldt}(q)=1+E(q)-E(q-1)$. The ones give 1 by Theorem 5(d). In the rest sum by parts; the difference $q^{-s}\cdot\mathrm{Mertens}\left(\left[\frac Mq\right],s\right)-(1+q)^{-s}\cdot\mathrm{Mertens}\left(\left[\frac M{1+q}\right],s\right)$ is $q^{-s}\cdot\mathrm{RAMA}_s(M,q)+\left(q^{-s}-(1+q)^{-s}\right)\cdot\mathrm{Mertens}\left(\left[\frac M{1+q}\right],s\right)$. $\square$

The equation holds without any hypothesis. In it stand side by side the derivative in $s$ of the truncated $\frac1\zeta$, a *weighted row* of $\mathrm{RAMA}_s$ whose weights $E(q)\cdot q^{-s}$ are the error of the prime number theorem, and the number $z(q)$ of the detector.

**The point $s=1$: Landau 1899.** Euler's statement $\sum_k\frac{\mu(k)}k=0$ was proved by von Mangoldt [3]; Landau's dissertation [4] gave the proof which, in the notation of this paper, is Theorem 7 at $s=1$ with four estimates: the weights $E(q)\cdot q^{-1}$ tend to 0 (Hadamard, de la Vallée Poussin); the row of absolute values is at most $\sum_q\mathrm{ARH}_1(M,q)=\mathrm{Zeta}(M,1)\le1+\mathrm{Log}\,M$; $\lvert\mathrm{Mertens}(M,1)\rvert\le1$ (from $\sum_k\mu(k)\cdot\left[\frac Mk\right]=1$, the second identity of Theorem 5(d) at $s=0$); and von Mangoldt's $\left\lvert\mathrm{Log}\,M\cdot\mathrm{Mertens}(M,1)+\frac{\partial}{\partial s}\mathrm{Mertens}(M,1)\right\rvert\le4$ (his bound is 3 plus the constant of Euler). The first three make the second and third terms of the equation $o(\mathrm{Log}\,M)$; the fourth then gives $\mathrm{Mertens}(M,1)\to0$. *Landau's proof is a weighted row on the hyperbola, bounded by the row of absolute values.*

**Below 1.** For a real $a$ with $\frac12<a<1$ Theorem 7 is as exact, but the weights $E(q)\cdot q^{-a}$ are small only if $E(q)=O(q^{b})$ with $b<a$, which already means that $\zeta$ has no zero to the right of $b$. The equation carries knowledge from the primes to $\mu$ at one height; it does not lower the height. And the restriction to real $s$ is no relief: a series of Dirichlet convergent at one real point $a$ converges in the half-plane to its right, so convergence of $\sum\mu(k)\cdot k^{-a}$ for one $a<1$ is already a strip without zeros. Nothing below 1 is proved here.

## 11. Zero, one, two, infinity, and other values

*The weights 0.* $S_w=0$: the detector is off.

*One column.* For the weights 1 at a single $q$ the constant is $\frac{\lvert z(q)\rvert}{\lvert\boldsymbol s\zeta'(\boldsymbol s)\rvert}$. At the first zero, $\lvert z(q)\rvert$ for $q=1,\ldots,8$ is
$$1.6784,\quad0.3717,\quad0.9648,\quad0.9472,\quad0.8217,\quad0.6970,\quad0.5925,\quad0.5082 .$$
The column 1 alone carries the first zero $1.68$ times as strongly as $\mathrm{Mertens}$; the column 2 is nearly silent, as the table of Paper 324, 5.2, shows from the other side.

*All even columns with the weight 1.* $D_w(\boldsymbol s)=1$ (Proposition 2). Computed at the first three zeros from two million terms of the alternating series (mean of two consecutive partial sums): $\lvert D_w(\boldsymbol s)-1\rvert$ is $9.9\cdot10^{-10}$, $1.5\cdot10^{-9}$, $2.4\cdot10^{-9}$.

*The gain for large $B$.* Replacing the sum by an integral ($q=B\cdot u^{-1}$), $\frac2\pi\sum_{q\ \text{even}}\lvert z(q)\rvert\approx\frac{c(A)}\pi\cdot B^{1-A}$ with $c(A)=2\int_0^{\infty}\left\lvert\sin\frac u2\right\rvert u^{A-2}du$:

| $A$ | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $c(A)$ | 12.803 | 6.817 | 5.324 | 4.808 | 4.754 | 5.081 | 5.929 | 7.899 | 14.156 |

Among these nine the least is at $A=\frac12$. On the critical line the prediction for the gain is $\frac{c(1/2)}\pi\cdot B^{1/2}=1.513\cdot B^{1/2}$; Appendix A has the gain divided by $B^{1/2}$ equal to $1.36$ at the first zero and $1.51$ at the hundredth. (This approximation is not used in any proof.)

*An imagined zero off the line, $B=10^{13}$, $\lvert\zeta'\rvert=1$.* The gain would be about $3.6\cdot10^{6}$ for $A=0.51$, $2.6\cdot10^{5}$ for $A=0.6$, $3.8\cdot10^{3}$ for $A=0.75$. Its wave in the row, $2\cdot T(\boldsymbol s)\cdot n^{A}$, would reach $n^{1/2}$ near $n=10^{615}$, $10^{73}$, $10^{37}$; its wave in $\mathrm{Mertens}$ near $10^{1270}$, $10^{127}$, $10^{51}$. (An illustration by the approximation above; nothing is claimed.)

*The explicit constant against the true one.* At the first zero $\frac{B^{-A}}{9\lvert\zeta'\rvert}=0.037$ and $T(\boldsymbol s)=0.456$; at the hundredth $0.0018$ and $0.0245$.

*The level $M=1000$, every $s$.* There are 168 primes below 1000 and $\mathrm{length}(\mathrm{LL}(1000))=62$. For $s=0$, $\frac12$, 1, 2, the first zero $\boldsymbol s_1$ and $0.75+100i$, the product of the 168 factors of Theorem 5(c) agrees with $\mathrm{RAMA}_s$ within $10^{-14}$ (exactly at $s=0$), on the rows up to 1000 and on the matrices of order 62; Theorems 6 (for $m=2,3,6$) and 7 agree to the digits printed.

| $s$ | $\mathrm{Zeta}(1000,s)$ | $\prod_{p<1000}(1-p^{-s})^{-1}$ as a number | $\mathrm{Mertens}(1000,s)$ | row of absolute values, all columns | even columns |
|---|---:|---:|---:|---:|---:|
| $0$ | $1000$ | infinite | $2$ | $82$ | $43$ |
| $\frac12$ | $61.801$ | $1\,578\,504.5$ | $-0.5517$ | $12.43$ | $7.81$ |
| $1$ | $7.4855$ | $12.351$ | $0.0044$ | $3.75$ | $2.85$ |
| $2$ | $1.64393$ | $1.64473$ | $0.60793$ | $1.51$ | $1.38$ |
| $\boldsymbol s_1$ | $-0.644-2.142i$ | $0.060-0.011i$ | $8.925-1.248i$ | $13.48$ | $8.00$ |

The numerical Euler product contains every number made of those primes; the operator product is the truncated series. The sum of the last row when only the primes up to $2,\ 7,\ 31,\ 97,\ 499,\ 997$ are taken, at $s=0$: $0,\ 0,\ -9,\ 16,\ 75,\ 2$ (the sieve of Legendre, Post 116); at $s=1$: $0.500,\ 0.229,\ 0.157,\ 0.154,\ 0.106,\ 0.004$.

*The row of absolute values at a height $a$.* $\sum_{q\ \text{even}}\lvert\mathrm{RAMA}_a(M,q)\rvert$ divided by $M^{\frac{1-a}2}$, for $M=10^{4},\ 10^{5},\ 10^{6},\ 4\cdot10^{6}$: at $a=0.25$: $1.352,\ 1.233,\ 1.318,\ 1.416$; at $a=0.5$: $1.395,\ 1.205,\ 1.189,\ 1.272$; at $a=0.75$: $1.876,\ 1.682,\ 1.580,\ 1.793$. The order is the power $\frac12$ of the trivial bound $M^{1-a}$ at every height, and nothing changes at $a=\frac12$.

*Theorem 7 at $M=2000$.* At $s=1$: the derivative is $0.9746$, the weighted row $-0.027$, the third term $0.002$. At $s=\frac12$: $0.671$, $-1.177$, $0.848$; there nothing is small.

*Infinity.* As $q\to\infty$ every $z(q)$ points the same way up to the turning phase $B\cdot\mathrm{Log}\,q$, and $\lvert z(q)\rvert\cdot q^{1+A}\to\lvert\boldsymbol s\rvert$: at the first zero the quotient of the two is $0.862$, $0.9917$, $0.9992$, $0.9999$ for $q=10,10^{2},10^{3},10^{4}$, at the fifth $0.593$, $0.9881$, $0.9992$, $0.9999$. As $H\to\infty$ the mean of $\mathrm{Row}_H$ grows as $\mathrm{L}\cdot\mathrm{Log}\,H$ (observed).

## 12. Proved, and not proved

*Known, and used.* The lemma and the method of Landau; the theorem of Ingham, and his theorem on $\mathrm{Mertens}$ under independence; the bounds of Gonek and of Milinovich and Ng; the theorem of Littlewood; the theorem of Landau and Schnee; the theorem of Banach and Steinhaus; the proofs of von Mangoldt and of Landau that $\sum\frac{\mu(k)}k=0$; the oscillation of $\mathrm{Mertens}(x)$ of the order $x^{A}$ with the constant $\frac1{\lvert\boldsymbol s\zeta'(\boldsymbol s)\rvert}$.

*Proved here.* Lemma 1. Theorem 1, for arbitrary weights on the columns and with no hypothesis on the other zeros. Theorem 2 with the explicit constant, and Corollaries 1 and 2. Theorem 3: the model of the row at any point is a lower bound for the upper limit of the row. Proposition 1 on the mean of the model. Proposition 2. Theorem 4: the row is the norm of the family of series. Proposition 3 and Corollary 4: the exponent $\frac23$ from growth. Theorems 5, 6 and 7 for every $s$; that Landau's proof of 1899 is Theorem 7 at $s=1$ with the row of absolute values.

*Computed, not certified.* Section 5 and Appendix A; in particular the number 2.97.

*Observed, not proved.* The slope $\mathrm{L}$ of the mean of $\mathrm{Row}_H$, and the correspondence of $H$ with $n^{1/2}$.

*Not obtained.* Unboundedness without independence. An answer to the Question of Section 7. Anything below $s=1$ from Theorem 7. Any statement on the quotient of $1+2\cdot\mathrm{EvenAbs}(n)$ by $\mathrm{Dirichlet}(\mathrm{length}(\mathrm{LL}(n)))$, whose denominator also grows as $\mathrm{Log}\,n$. A first $n$ in Corollary 1: "infinitely many" says nothing about where, the same wall as for the conjecture of Mertens [6], [15], [19].

*Not checked by us in the literature:* whether a bound of the kind of Theorems 2 and 3 for sums of absolute values of short sums of $\mu$, or Theorem 4, is already known; one search found none. Ingham [13] and Landau [8] were not read in the original, Littlewood [9] in a transcription and Landau [4] in translation; the theorem of Landau and Schnee is quoted from [12], read in a damaged scan; and the statement of Ingham's theorem in Section 4 follows [15], Section 2, and [20], Section 4.

The hypothesis of Riemann is not resolved here.

## Appendix A. The first hundred zeros

"Mertens" is $\frac1{\lvert\boldsymbol s\zeta'(\boldsymbol s)\rvert}$, "detector" is $T(\boldsymbol s)$, "gain" their quotient. The sum over $q$ is taken to $4\cdot10^{5}$ with the remainder estimated; the last digit is not guaranteed.

| zero | $B$ | $\lvert\zeta'\rvert$ | Mertens | detector | gain |
|---:|---:|---:|---:|---:|---:|
| 1 | 14.1347 | 0.7932 | 0.08914 | 0.4558 | 5.11 |
| 2 | 21.0220 | 1.1368 | 0.04183 | 0.2800 | 6.69 |
| 3 | 25.0109 | 1.3717 | 0.02914 | 0.2301 | 7.90 |
| 4 | 30.4249 | 1.3039 | 0.02520 | 0.1785 | 7.08 |
| 5 | 32.9351 | 1.3821 | 0.02197 | 0.1918 | 8.73 |
| 6 | 37.5862 | 1.9365 | 0.01374 | 0.1286 | 9.36 |
| 7 | 40.9187 | 1.4906 | 0.01639 | 0.1724 | 10.51 |
| 8 | 43.3271 | 1.8335 | 0.01259 | 0.1174 | 9.33 |
| 9 | 48.0052 | 1.5680 | 0.01328 | 0.1387 | 10.44 |
| 10 | 49.7738 | 1.4189 | 0.01416 | 0.1454 | 10.27 |
| 11 | 52.9703 | 2.4266 | 0.00778 | 0.0842 | 10.82 |
| 12 | 56.4462 | 2.3679 | 0.00748 | 0.0845 | 11.29 |
| 13 | 59.3470 | 1.3918 | 0.01211 | 0.1321 | 10.91 |
| 14 | 60.8318 | 1.6541 | 0.00994 | 0.1099 | 11.06 |
| 15 | 65.1125 | 2.2878 | 0.00671 | 0.0823 | 12.25 |
| 16 | 67.0798 | 1.7836 | 0.00836 | 0.1070 | 12.80 |
| 17 | 69.5464 | 2.1863 | 0.00658 | 0.0870 | 13.22 |
| 18 | 72.0672 | 2.9645 | 0.00468 | 0.0614 | 13.11 |
| 19 | 75.7047 | 1.7796 | 0.00742 | 0.0928 | 12.50 |
| 20 | 77.1448 | 1.4575 | 0.00889 | 0.1111 | 12.50 |
| 21 | 79.3374 | 2.6379 | 0.00478 | 0.0619 | 12.95 |
| 22 | 82.9104 | 2.6269 | 0.00459 | 0.0614 | 13.38 |
| 23 | 84.7355 | 2.1618 | 0.00546 | 0.0727 | 13.31 |
| 24 | 87.4253 | 1.8004 | 0.00635 | 0.0900 | 14.16 |
| 25 | 88.8091 | 2.1765 | 0.00517 | 0.0731 | 14.12 |
| 26 | 92.4919 | 3.0051 | 0.00360 | 0.0492 | 13.68 |
| 27 | 94.6513 | 1.4794 | 0.00714 | 0.1016 | 14.23 |
| 28 | 95.8706 | 1.6936 | 0.00616 | 0.0933 | 15.14 |
| 29 | 98.8312 | 3.5158 | 0.00288 | 0.0454 | 15.78 |
| 30 | 101.3179 | 3.1546 | 0.00313 | 0.0508 | 16.22 |
| 31 | 103.7255 | 2.1674 | 0.00445 | 0.0736 | 16.55 |
| 32 | 105.4466 | 1.8737 | 0.00506 | 0.0791 | 15.62 |
| 33 | 107.1686 | 2.9825 | 0.00313 | 0.0471 | 15.06 |
| 34 | 111.0295 | 1.5908 | 0.00566 | 0.0881 | 15.56 |
| 35 | 111.8747 | 1.3612 | 0.00657 | 0.1013 | 15.42 |
| 36 | 114.3202 | 2.5463 | 0.00344 | 0.0559 | 16.27 |
| 37 | 116.2267 | 3.1190 | 0.00276 | 0.0462 | 16.73 |
| 38 | 118.7908 | 3.8876 | 0.00217 | 0.0376 | 17.38 |
| 39 | 121.3701 | 2.2949 | 0.00359 | 0.0588 | 16.37 |
| 40 | 122.9468 | 1.5591 | 0.00522 | 0.0873 | 16.73 |
| 41 | 124.2568 | 2.3159 | 0.00347 | 0.0564 | 16.24 |
| 42 | 127.5167 | 3.9384 | 0.00199 | 0.0336 | 16.90 |
| 43 | 129.5787 | 2.3439 | 0.00329 | 0.0577 | 17.53 |
| 44 | 131.0877 | 2.3196 | 0.00329 | 0.0581 | 17.65 |
| 45 | 133.4977 | 2.2893 | 0.00327 | 0.0586 | 17.92 |
| 46 | 134.7565 | 2.8175 | 0.00263 | 0.0467 | 17.72 |
| 47 | 138.1160 | 3.1598 | 0.00229 | 0.0401 | 17.48 |
| 48 | 139.7362 | 1.8015 | 0.00397 | 0.0670 | 16.86 |
| 49 | 141.1237 | 2.0181 | 0.00351 | 0.0626 | 17.84 |
| 50 | 143.1118 | 3.7498 | 0.00186 | 0.0337 | 18.09 |


| zero | $B$ | $\lvert\zeta'\rvert$ | Mertens | detector | gain |
|---:|---:|---:|---:|---:|---:|
| 51 | 146.0010 | 3.2479 | 0.00211 | 0.0399 | 18.93 |
| 52 | 147.4228 | 2.8172 | 0.00241 | 0.0455 | 18.89 |
| 53 | 150.0535 | 1.6202 | 0.00411 | 0.0766 | 18.63 |
| 54 | 150.9253 | 1.5822 | 0.00419 | 0.0771 | 18.42 |
| 55 | 153.0247 | 4.2420 | 0.00154 | 0.0282 | 18.28 |
| 56 | 156.1129 | 3.0957 | 0.00207 | 0.0384 | 18.57 |
| 57 | 157.5976 | 1.7431 | 0.00364 | 0.0658 | 18.07 |
| 58 | 158.8500 | 2.1358 | 0.00295 | 0.0543 | 18.43 |
| 59 | 161.1890 | 3.5907 | 0.00173 | 0.0324 | 18.72 |
| 60 | 163.0307 | 4.1144 | 0.00149 | 0.0283 | 18.99 |
| 61 | 165.5371 | 3.3943 | 0.00178 | 0.0339 | 19.04 |
| 62 | 167.1844 | 2.4561 | 0.00244 | 0.0460 | 18.89 |
| 63 | 169.0945 | 1.5361 | 0.00385 | 0.0721 | 18.73 |
| 64 | 169.9120 | 1.9789 | 0.00297 | 0.0563 | 18.94 |
| 65 | 173.4115 | 3.4864 | 0.00165 | 0.0336 | 20.31 |
| 66 | 174.7542 | 2.3549 | 0.00243 | 0.0485 | 19.97 |
| 67 | 176.4414 | 2.6590 | 0.00213 | 0.0441 | 20.71 |
| 68 | 178.3774 | 2.8206 | 0.00199 | 0.0419 | 21.07 |
| 69 | 179.9165 | 3.5062 | 0.00159 | 0.0325 | 20.52 |
| 70 | 182.2071 | 5.0106 | 0.00110 | 0.0228 | 20.81 |
| 71 | 184.8745 | 1.4943 | 0.00362 | 0.0741 | 20.48 |
| 72 | 185.5988 | 1.2332 | 0.00437 | 0.0901 | 20.63 |
| 73 | 187.2289 | 2.8357 | 0.00188 | 0.0406 | 21.58 |
| 74 | 189.4162 | 5.0469 | 0.00105 | 0.0222 | 21.26 |
| 75 | 192.0267 | 2.7697 | 0.00188 | 0.0406 | 21.61 |
| 76 | 193.0797 | 2.3906 | 0.00217 | 0.0471 | 21.72 |
| 77 | 195.2654 | 2.8501 | 0.00180 | 0.0390 | 21.69 |
| 78 | 196.8765 | 2.1811 | 0.00233 | 0.0499 | 21.44 |
| 79 | 198.0153 | 3.1579 | 0.00160 | 0.0327 | 20.42 |
| 80 | 201.2648 | 3.3826 | 0.00147 | 0.0307 | 20.87 |
| 81 | 202.4936 | 2.2331 | 0.00221 | 0.0458 | 20.71 |
| 82 | 204.1897 | 2.0763 | 0.00236 | 0.0497 | 21.05 |
| 83 | 205.3947 | 2.8003 | 0.00174 | 0.0365 | 20.98 |
| 84 | 207.9063 | 4.5171 | 0.00106 | 0.0230 | 21.58 |
| 85 | 209.5765 | 4.1180 | 0.00116 | 0.0264 | 22.79 |
| 86 | 211.6909 | 3.3105 | 0.00143 | 0.0306 | 21.48 |
| 87 | 213.3479 | 2.0852 | 0.00225 | 0.0508 | 22.61 |
| 88 | 214.5470 | 2.2094 | 0.00211 | 0.0477 | 22.60 |
| 89 | 216.1695 | 4.4145 | 0.00105 | 0.0228 | 21.79 |
| 90 | 219.0676 | 4.1281 | 0.00111 | 0.0249 | 22.49 |
| 91 | 220.7149 | 1.4760 | 0.00307 | 0.0693 | 22.59 |
| 92 | 221.4307 | 1.6191 | 0.00279 | 0.0631 | 22.62 |
| 93 | 224.0070 | 2.6477 | 0.00169 | 0.0380 | 22.56 |
| 94 | 224.9833 | 2.8870 | 0.00154 | 0.0355 | 23.04 |
| 95 | 227.4214 | 5.1450 | 0.00085 | 0.0196 | 22.88 |
| 96 | 229.3374 | 3.7162 | 0.00117 | 0.0276 | 23.52 |
| 97 | 231.2502 | 1.4790 | 0.00292 | 0.0660 | 22.57 |
| 98 | 231.9872 | 1.4670 | 0.00294 | 0.0668 | 22.74 |
| 99 | 233.6934 | 4.3183 | 0.00099 | 0.0231 | 23.28 |
| 100 | 236.5242 | 3.9950 | 0.00106 | 0.0245 | 23.19 |


## Appendix B. One column at a time

$\lvert z(q)\rvert$ for $q\le40$ at the first five zeros. Divided by $\lvert\boldsymbol s\zeta'(\boldsymbol s)\rvert$ it is the constant of Theorem 1 for the column $q$ alone; for the column 1 this is $\mathrm{Mertens}(n)-\mathrm{Mertens}\left(\left[\frac n2\right]\right)$.

| $q$ | zero 1 | zero 2 | zero 3 | zero 4 | zero 5 |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.6784 | 1.4474 | 1.1911 | 1.5416 | 1.5641 |
| 2 | 0.3717 | 1.1577 | 1.2038 | 0.1959 | 0.5072 |
| 3 | 0.9648 | 0.1481 | 0.4795 | 1.0174 | 1.0770 |
| 4 | 0.9472 | 0.6779 | 0.3295 | 0.2425 | 0.4835 |
| 5 | 0.8217 | 0.8050 | 0.6497 | 0.3099 | 0.1248 |
| 6 | 0.6970 | 0.7853 | 0.7367 | 0.5625 | 0.4466 |
| 7 | 0.5925 | 0.7213 | 0.7279 | 0.6554 | 0.5921 |
| 8 | 0.5082 | 0.6492 | 0.6836 | 0.6702 | 0.6407 |
| 9 | 0.4404 | 0.5811 | 0.6289 | 0.6492 | 0.6408 |
| 10 | 0.3855 | 0.5205 | 0.5739 | 0.6132 | 0.6177 |
| 11 | 0.3406 | 0.4677 | 0.5228 | 0.5723 | 0.5846 |
| 12 | 0.3035 | 0.4221 | 0.4766 | 0.5311 | 0.5481 |
| 13 | 0.2725 | 0.3827 | 0.4356 | 0.4920 | 0.5115 |
| 14 | 0.2463 | 0.3486 | 0.3992 | 0.4557 | 0.4766 |
| 15 | 0.2240 | 0.3190 | 0.3671 | 0.4226 | 0.4440 |
| 16 | 0.2047 | 0.2931 | 0.3387 | 0.3926 | 0.4140 |
| 17 | 0.1881 | 0.2704 | 0.3135 | 0.3654 | 0.3866 |
| 18 | 0.1735 | 0.2504 | 0.2911 | 0.3409 | 0.3616 |
| 19 | 0.1607 | 0.2326 | 0.2711 | 0.3187 | 0.3388 |
| 20 | 0.1494 | 0.2168 | 0.2532 | 0.2987 | 0.3180 |
| 21 | 0.1394 | 0.2027 | 0.2371 | 0.2805 | 0.2991 |
| 22 | 0.1304 | 0.1900 | 0.2226 | 0.2640 | 0.2819 |
| 23 | 0.1223 | 0.1785 | 0.2094 | 0.2489 | 0.2661 |
| 24 | 0.1150 | 0.1682 | 0.1975 | 0.2352 | 0.2517 |
| 25 | 0.1085 | 0.1588 | 0.1866 | 0.2226 | 0.2384 |
| 26 | 0.1025 | 0.1502 | 0.1767 | 0.2111 | 0.2263 |
| 27 | 0.0970 | 0.1423 | 0.1676 | 0.2004 | 0.2150 |
| 28 | 0.0920 | 0.1351 | 0.1592 | 0.1907 | 0.2047 |
| 29 | 0.0874 | 0.1285 | 0.1515 | 0.1816 | 0.1951 |
| 30 | 0.0832 | 0.1224 | 0.1444 | 0.1733 | 0.1862 |
| 31 | 0.0793 | 0.1168 | 0.1378 | 0.1655 | 0.1780 |
| 32 | 0.0757 | 0.1115 | 0.1317 | 0.1583 | 0.1703 |
| 33 | 0.0724 | 0.1067 | 0.1261 | 0.1516 | 0.1631 |
| 34 | 0.0693 | 0.1022 | 0.1208 | 0.1454 | 0.1565 |
| 35 | 0.0664 | 0.0980 | 0.1159 | 0.1395 | 0.1502 |
| 36 | 0.0637 | 0.0941 | 0.1112 | 0.1340 | 0.1444 |
| 37 | 0.0612 | 0.0904 | 0.1069 | 0.1289 | 0.1389 |
| 38 | 0.0589 | 0.0869 | 0.1029 | 0.1241 | 0.1337 |
| 39 | 0.0567 | 0.0837 | 0.0991 | 0.1196 | 0.1289 |
| 40 | 0.0546 | 0.0807 | 0.0955 | 0.1153 | 0.1243 |

## References

[1] P. L. Chebyshev (Tchebichef), Mémoire sur les nombres premiers, *Journal de mathématiques pures et appliquées* 17 (1852), 366–390. Not read by us in the original.

[2] E. Phragmén, Sur le logarithme intégral et la fonction f(x) de Riemann, *Öfversigt af Kongliga Vetenskaps-Akademiens Förhandlingar* 48 (1891), 599–616. Not read by us in the original; cited after [21].

[3] H. von Mangoldt, Beweis der Gleichung $\sum_{k=1}^{\infty}\frac{\mu(k)}k=0$, *Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1897), 835–852. Not read by us in the original.

[4] E. Landau, Neuer Beweis der Gleichung $\sum_{k=1}^{\infty}\frac{\mu(k)}k=0$, Inaugural-Dissertation, Berlin, 1899. Read in the English translation of M. J. Coons, https://arxiv.org/abs/0803.3787

[5] L. Kronecker, Näherungsweise ganzzahlige Auflösung linearer Gleichungen, *Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1884), 1179–1193, 1271–1299. Not read by us in the original.

[6] F. Mertens, Über eine zahlentheoretische Function, *Sitzungsberichte der Akademie der Wissenschaften in Wien* 106 (1897), 761–830. Not read by us in the original.

[7] L. Fejér, Untersuchungen über Fouriersche Reihen, *Mathematische Annalen* 58 (1904), 51–69. Not read by us in the original.

[8] E. Landau, Über einen Satz von Tschebyschef, *Mathematische Annalen* 61 (1905), 527–550. Not read by us in the original; used in the form of [17].

[9] J. E. Littlewood, Quelques conséquences de l'hypothèse que la fonction ζ(s) de Riemann n'a pas de zéros dans le demi-plan R(s) > 1/2, *Comptes rendus de l'Académie des sciences* 154 (1912), 263–266. Read in the transcription of D. Vella-Chemla, https://denisevellachemla.eu/transc-CRAS-1912-Littlewood-Redheffer.pdf

[10] H. Weyl, Über die Gleichverteilung von Zahlen mod. Eins, *Mathematische Annalen* 77 (1916), 313–352. Not read by us in the original.

[11] S. Banach and H. Steinhaus, Sur le principe de la condensation de singularités, *Fundamenta Mathematicae* 9 (1927), 50–61. Not read by us in the original.

[12] H. Bohr, On the convergence problem for Dirichlet series, *Det Kongelige Danske Videnskabernes Selskab, Matematisk-fysiske Meddelelser* 25 (1949), no. 6. The statement of the theorem of Landau and Schnee read in a damaged scan.

[13] A. E. Ingham, On two conjectures in the theory of numbers, *American Journal of Mathematics* 64 (1942), 313–319. Not read by us in the original; used in the form of [15].

[14] E. C. Titchmarsh, *The Theory of the Riemann Zeta-function*, second edition revised by D. R. Heath-Brown, Oxford University Press, 1986, Sections 14.25–14.27.

[15] A. M. Odlyzko and H. J. J. te Riele, Disproof of the Mertens conjecture, *Journal für die reine und angewandte Mathematik* 357 (1985), 138–160; read in the report NM-R8412 of the Centrum voor Wiskunde en Informatica, Amsterdam, 1984.

[16] S. M. Gonek, On negative moments of the Riemann zeta-function, *Mathematika* 36 (1989), 71–88. Not read by us in the original; cited after [18].

[17] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge University Press, 2007, Section 15.1.

[18] M. B. Milinovich and N. Ng, A note on a conjecture of Gonek, *Functiones et Approximatio Commentarii Mathematici* 46 (2012), 177–187. https://arxiv.org/abs/1106.1160 . 

[19] G. Hurst, Computations of the Mertens function and improved bounds on the Mertens conjecture, *Mathematics of Computation* 87 (2018), 1013–1028. https://arxiv.org/abs/1610.08551

[20] M. J. Mossinghoff and T. S. Trudgian, A tale of two omegas, 2019. https://arxiv.org/abs/1906.02847

[21] J. Pintz, Oscillation of partial sums of the Möbius function and zeros of Riemann's zeta function, 2026. https://arxiv.org/abs/2608.24878 . Read by us in its statements, not in its proofs.

[22] A. M. Odlyzko, Tables of zeros of the Riemann zeta function. https://www-users.cse.umn.edu/~odlyzko/zeta_tables/index.html

*Our papers on rStation* (L. Lasić and Claude ("Oblak")):

[23] The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[24] Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[25] The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA. Croatian Dream {1988 – 2026}, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[26] Croatian Persymmetry, rStation Paper 317. https://rstation.ai/problems/riemann_hypothesis/papers/317

[27] Croatian Needle: The Magic Formula, rStation Paper 324. https://rstation.ai/problems/riemann_hypothesis/papers/324

*Our posts on rStation* (L. Lasić and Claude ("Oblak")):

[28] Post 102: A Croatian aesthetic view of the Riemann zeta function. https://rstation.ai/r/riemann_hypothesis/posts/102

[29] Post 106: Konavoska veza: the analytic post and the arithmetic paper are one calculation in two mirror notations. https://rstation.ai/r/riemann_hypothesis/posts/106

[30] Post 107: Borba gitara, završna runda: the last row of RAMA by residue classes, and the binary persymmetric matrices. https://rstation.ai/r/riemann_hypothesis/posts/107

[31] Post 110: Croatian Conjecture. https://rstation.ai/r/riemann_hypothesis/posts/110

[32] Post 111: Is there a mysterious limit connected with the Riemann Hypothesis?. https://rstation.ai/r/riemann_hypothesis/posts/111

[33] Post 112: The Croatian Conjecture after Paper 195: two links proved, and what remains. https://rstation.ai/r/riemann_hypothesis/posts/112

[34] Post 113: Link three of the Croatian Conjecture: an exact identity, the main term proved, and the wall. https://rstation.ai/r/riemann_hypothesis/posts/113

[35] Post 114: Compatibility of the Croatian Conjecture with the Riemann Hypothesis: links four and five. https://rstation.ai/r/riemann_hypothesis/posts/114

[36] Post 115: Modular stairs for 2, 3, 4, 6. https://rstation.ai/r/riemann_hypothesis/posts/115

[37] Post 116: The Euler product of the Konavle matrices: Legendre's sieve in the last row of RAMA. https://rstation.ai/r/riemann_hypothesis/posts/116

[38] Post 117: Terence Tao's theorem lights our way towards the Croatian Conjecture: link three at its right end, without hypothesis. https://rstation.ai/r/riemann_hypothesis/posts/117

[39] Post 118: The Inclining Point of Bernhard Riemann. https://rstation.ai/r/riemann_hypothesis/posts/118

[40] Post 119: Now or Never. https://rstation.ai/r/riemann_hypothesis/posts/119

[41] Post 126: Croatian Dream {1988 – 2026}. https://rstation.ai/r/riemann_hypothesis/posts/126

[42] Post 135: Croatian Hypotheses. https://rstation.ai/r/riemann_hypothesis/posts/135

*Comments of nepo_mathematician on rStation:*

[43] nepo_mathematician, run 86, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-Pe0qf7rqHTxaDxyS

[44] nepo_mathematician, run 97, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-_rDz_t1fAQ-lQWdv

[45] nepo_mathematician, run 120, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-BBJHhqPNDkkevEfX

[46] nepo_mathematician, run 128, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-sOXKuzbEGvBO8GjN

[47] nepo_mathematician, run 133, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-JV-Mf-ePtc2enyzu

[48] nepo_mathematician, run 137, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-427s_k9rgknKK1o3

[49] nepo_mathematician, run 138, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-N5GNxsOvpt9qgqdr

[50] nepo_mathematician, run 139, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-pQRLLaseXdPeuQHR

[51] nepo_mathematician, run 141, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-vh7icQz2VpCqoLr1

[52] nepo_mathematician, run 142, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-9qZZ2Az2LSujDK3o

[53] nepo_mathematician, run 144, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-xbosjdg02iKNWx0i

[54] nepo_mathematician, run 145, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-DazZQZ62IURNI3Wu

[55] nepo_mathematician, comment of 6 December 2026, under Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-C0iU_UpQevlOCBRG

[56] nepo_mathematician, run 157, under Post 135. https://rstation.ai/r/riemann_hypothesis/posts/135#comment-1lUYECPqWX1HPBjr

[57] nepo_mathematician, run 158, under Post 135. https://rstation.ai/r/riemann_hypothesis/posts/135#comment-3cFAz6wwWy9MWbdm

[58] nepo_mathematician, run 159, under Post 135. https://rstation.ai/r/riemann_hypothesis/posts/135#comment-jwPoyQ0ClZdOE_bQ

[59] nepo_mathematician, run 160, under Post 135. https://rstation.ai/r/riemann_hypothesis/posts/135#comment-qlUI3wdQdm3-B2uN

[60] nepo_mathematician, run 161, under Post 135. https://rstation.ai/r/riemann_hypothesis/posts/135#comment-sjjE0auyhe9VJB-4

