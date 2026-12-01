**The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA**

**Croatian Dream {1988 – 2026}**

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak"). *Claude ("Oblak") is an AI model made by Anthropic, working in symbiosis with the first author.*

## 1. Definitions and results

For a natural number $n$ let $LL(n)$ be the set of all values $\left[\frac{n}{k}\right]$, $1\le k\le n$, and $f(n)$ the number of its elements. Square brackets are the integer part. For a natural number $q$ put

$$\mathrm{RAMA}(n,q):=\sum_{\left[\frac{n}{1+q}\right] < k\le\left[\frac{n}{q}\right]}\mu(k),\qquad\mathrm{Mertens}(n):=\sum_{1\le k\le n}\mu(k)=\sum_{q\in LL(n)}\mathrm{RAMA}(n,q),$$

$$\mathrm{Dirichlet}(n):=\sum_{1\le k\le n}\left[\frac{n}{k}\right].$$

$\mathrm{RAMA}(n,q)$ is the sum of $\mu$ over the block of those $k$ for which $\left[\frac{n}{k}\right]=q$; it is 0 when $q\notin LL(n)$. $\mathrm{Mertens}$ is the function usually written $M$ and $\mathrm{Dirichlet}$ the divisor sum usually written $D$ [5, 6]; for real $x$ we write $\mathrm{Mertens}(x)$ for $\mathrm{Mertens}([x])$, and it is 0 for $x < 1$. The numbers $\mathrm{RAMA}(n,q)$, $q\in LL(n)$, are the last row of the matrix RAMA of [11]. Put

$$\mathrm{Margin}(n):=\mathrm{Dirichlet}(f(n))-\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert.$$

Conjecture (a) of [12] is $\mathrm{Margin}(n)\ge0$; it implies the Riemann Hypothesis ([12], Proposition 5). The *rung* of [18] for a pair $k < n$ is $\mathrm{Margin}(k)\le\mathrm{Margin}(n)$. Both are open. This paper proves two things about them.

**Theorem 1 (the rung on average).** The following are equivalent.

1. The Riemann Hypothesis.
2. For every $\varepsilon>0$: $\ \sum_{n\le N}\left(\sum\nolimits_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert\right)^{2}=O_\varepsilon\bigl(N^{2+\varepsilon}\bigr)$.
3. For every $\varepsilon>0$: $\ \sum_{n\le N}\sum\nolimits_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert=O_\varepsilon\bigl(N^{\frac32+\varepsilon}\bigr)$.
4. For every $\varepsilon>0$ there is $C_\varepsilon$ with $\sum_{n\le N}\mathrm{Margin}(n)\ge-C_\varepsilon\cdot N^{\frac32+\varepsilon}$ for all $N$.

So the Riemann Hypothesis is equivalent to the statement that the absolute last row has, in mean square, the size $n^{\frac12+\varepsilon}$ of a single value of $\mathrm{Mertens}$. In our earlier papers only the implication from the pointwise Conjecture (a) to the Riemann Hypothesis is proved; the converse direction is absent from them, and the Riemann Hypothesis read pointwise gives only $n^{\frac34+\varepsilon}$ for the absolute row (Section 2.3). Statement 4 also shows what cannot be expected: any unconditional lower bound of this strength for the average of $\mathrm{Margin}$ would be a proof of the Riemann Hypothesis.

**Theorem 2 (the trick, with Gaussian weights).** Put $\mathrm{Gauss}(z):=\frac{1}{\sqrt{2\cdot\pi}}\cdot\int_{-\infty}^{z}e^{-\frac{y^{2}}{2}}\,dy$. Assume that all zeros of $\zeta$ are simple; the Riemann Hypothesis is not assumed. Let $H>0$, $x>0$, and let $J\ge0$ be an integer. Then

$$e^{\frac{1}{8\cdot H^{2}}}\cdot\sum_{j\ge1}\mu(j)\cdot\mathrm{Gauss}\left(H\cdot\ln\frac{x}{j}-\frac{1}{2\cdot H}\right)=$$

$$=\frac{e^{\frac{1}{8\cdot H^{2}}}}{\zeta(0)}+\underset{\nu\to\infty}{\mathrm{limes}}\sum_{\lvert\boldsymbol{t}\rvert < T_\nu}\frac{e^{\frac{(\boldsymbol{s}-\frac12)^{2}}{2\cdot H^{2}}}\cdot x^{\boldsymbol{s}}}{\boldsymbol{s}\cdot\zeta'(\boldsymbol{s})}+\sum_{1\le j\le J}\frac{e^{\frac{(2\cdot j+\frac12)^{2}}{2\cdot H^{2}}}\cdot x^{-2\cdot j}}{(-2\cdot j)\cdot\zeta'(-2\cdot j)}+O_{H,J}\bigl(x^{-2\cdot J-1}\bigr),$$

where $\boldsymbol{s}$ runs over the zeros of $\zeta$ that are not real, $\boldsymbol{t}$ is the imaginary part of $\boldsymbol{s}$, and $T_\nu$ is a suitable sequence with $\nu\le T_\nu\le\nu+1$. On the critical line the weight $e^{\frac{(\boldsymbol{s}-\frac12)^{2}}{2\cdot H^{2}}}$ is $e^{-\frac{\boldsymbol{t}^{2}}{2\cdot H^{2}}}$.

The left side contains no zeros: it is $\mathrm{Mertens}$ with every jump $\mu(j)$ replaced by a smooth step of width $\frac1H$ in the variable $\ln x$. So the sum over the zeros with Gaussian weights is *exactly* a smoothed $\mathrm{Mertens}$, and the question at which point it should be read becomes a question about smoothed step functions. That question is answered by an elementary statement (Theorem 3, Section 4.2): the difference between the smoothed and the true step function is an explicit sum over the jumps, and its bound is a convex function between two neighbouring jumps. For the left side above, in the cases computed, the bound is least within $\frac{1}{1000}$ of the point $x=\sqrt{n\cdot(n+1)}\cdot e^{\frac{1}{2\cdot H^{2}}}$, which is $n+\frac12-\frac{1}{8\cdot n}+\dots$; and when $H$ exceeds about $1.5\cdot n$ the computed bound is below $\frac12$ there, so that rounding the right side gives $\mathrm{Mertens}(n)$ (Corollary 4). This is the form in which the choice of the middle, which our earlier papers used as a trick, is a consequence and not an observation.

The other sections: the finite record of the rung for every pair with $n\le2^{27}$ (Section 3); the classical layers of the trick and the experiments (Section 4); two inherited statements, on the even columns and on the classes modulo 4, with their scans (Section 5); methods (Section 6). The notation of the whole series, with the status and the source of every line, is the board in Appendix A; the three programs are printed in Appendices B, C and D, and every number in this text comes from one of them. Nothing here proves the Riemann Hypothesis or any line of the board that carries a question mark.

## 2. The rung on average: proof of Theorem 1

### 2.1. Two lemmas

**Lemma 1.** For natural numbers $n$, $q$ and every real $t$ with $n\le t < n+1$: $\left[\frac{t}{q}\right]=\left[\frac{n}{q}\right]$. Hence for every natural $q$

$$\mathrm{RAMA}(n,q)=\mathrm{Mertens}\left(\frac{t}{q}\right)-\mathrm{Mertens}\left(\frac{t}{1+q}\right)\qquad(n\le t < n+1).$$

*Proof.* An integer $m$ satisfies $m\le\frac{t}{q}$ exactly when $m\cdot q\le t$, that is, when $m\cdot q\le[t]$. $\blacksquare$

**Lemma 2.** Assume the Riemann Hypothesis. For every $\varepsilon>0$ there is $C_\varepsilon$ such that for all $0 < \delta\le1$

$$\int_0^\infty\bigl\lvert\mathrm{Mertens}(x\cdot(1+\delta))-\mathrm{Mertens}(x)\bigr\rvert^{2}\cdot x^{-2-2\cdot\varepsilon}\,dx\le C_\varepsilon\cdot\delta^{1-\varepsilon}.$$

*Proof.* For $\mathrm{Re}(s)>1$ one has $\int_0^\infty\mathrm{Mertens}(x)\cdot x^{-s-1}\,dx=\frac{1}{s\cdot\zeta(s)}$. Under the Riemann Hypothesis $\mathrm{Mertens}(x)=O(x^{\frac12+\eta})$ for every $\eta>0$, so both sides are analytic for $\mathrm{Re}(s)>\frac12$ and the equality holds there; and $\frac{1}{\zeta(s)}=O_\eta(\lvert t\rvert^{\eta})$ on the line $\mathrm{Re}(s)=\frac12+\varepsilon$, $s=\frac12+\varepsilon+i\cdot t$ [1] (§14.2 and §14.25). The function $F(x)=\mathrm{Mertens}(x\cdot(1+\delta))-\mathrm{Mertens}(x)$ has the transform $\frac{(1+\delta)^{s}-1}{s\cdot\zeta(s)}$. By the theorem of Plancherel for the Mellin transform on that line,

$$\int_0^\infty\lvert F(x)\rvert^{2}\cdot x^{-2-2\cdot\varepsilon}\,dx=\frac{1}{2\cdot\pi}\cdot\int_{-\infty}^{\infty}\frac{\lvert(1+\delta)^{s}-1\rvert^{2}}{\lvert s\rvert^{2}\cdot\lvert\zeta(s)\rvert^{2}}\,dt.$$

Now $\lvert(1+\delta)^{s}-1\rvert=\bigl\lvert s\cdot\int_1^{1+\delta}u^{s-1}\,du\bigr\rvert\le\lvert s\rvert\cdot\delta$, and also $\le3$ (we may take $\varepsilon\le\frac12$). With $\eta=\frac{\varepsilon}{2}$ the integral is at most a constant times $\int_{\lvert t\rvert\le\frac1\delta}\delta^{2}\cdot(1+\lvert t\rvert)^{\varepsilon}\,dt+\int_{\lvert t\rvert>\frac1\delta}\lvert t\rvert^{-2+\varepsilon}\,dt$, which is $O_\varepsilon(\delta^{1-\varepsilon})$. $\blacksquare$

### 2.2. Proof of Theorem 1

*From 1 to 2.* Fix $q$ and put $\delta=\frac1q$, $X=\frac{N+1}{1+q}$. By Lemma 1, and then with $t=(1+q)\cdot x$,

$$\sum_{n\le N}\mathrm{RAMA}(n,q)^{2}=\int_1^{N+1}\left\lvert\mathrm{Mertens}\left(\frac{t}{q}\right)-\mathrm{Mertens}\left(\frac{t}{1+q}\right)\right\rvert^{2}dt\le$$

$$\le(1+q)\cdot\int_0^{X}\lvert\mathrm{Mertens}(x\cdot(1+\delta))-\mathrm{Mertens}(x)\rvert^{2}\,dx.$$

On $(0,X)$ we have $1\le X^{2+2\cdot\varepsilon}\cdot x^{-2-2\cdot\varepsilon}$, so by Lemma 2 the right side is at most

$$(1+q)\cdot X^{2+2\cdot\varepsilon}\cdot C_\varepsilon\cdot q^{-1+\varepsilon}\le C'_\varepsilon\cdot N^{2+2\cdot\varepsilon}\cdot q^{-2-\varepsilon}.$$

The square root of this is $O_\varepsilon\bigl(N^{1+\varepsilon}\cdot q^{-1-\frac{\varepsilon}{2}}\bigr)$, and these numbers have a finite sum over $q$. By the inequality of Minkowski (the norm of a sum is at most the sum of the norms), applied to the vectors $\bigl(\lvert\mathrm{RAMA}(n,q)\rvert\bigr)_{n\le N}$, $q=1,2,\dots$,

$$\left(\sum_{n\le N}\left(\sum_{q}\lvert\mathrm{RAMA}(n,q)\rvert\right)^{2}\right)^{\frac12}\le\sum_{q}\left(\sum_{n\le N}\mathrm{RAMA}(n,q)^{2}\right)^{\frac12}=O_\varepsilon\bigl(N^{1+\varepsilon}\bigr).$$

*From 2 to 3:* the inequality of Cauchy and Schwarz. *3 and 4 are the same statement,* because $\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert\ge0$ and $\sum_{n\le N}\mathrm{Dirichlet}(f(n))=O(N^{\frac32}\cdot\ln N)$: indeed $f(n)\le2\cdot\sqrt{n}$ and $\mathrm{Dirichlet}(m)\le m\cdot(1+\ln m)$. *From 3 to 1.* $\lvert\mathrm{Mertens}(n)\rvert\le\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert$, so $\sum_{n\le N}\lvert\mathrm{Mertens}(n)\rvert=O_\varepsilon(N^{\frac32+\varepsilon})$. By partial summation $\int_1^\infty\lvert\mathrm{Mertens}(x)\rvert\cdot x^{-s-1}\,dx$ converges for $\mathrm{Re}(s)>\frac12$, so $\frac{1}{s\cdot\zeta(s)}$ is analytic there and $\zeta$ has no zero with real part above $\frac12$. $\blacksquare$

### 2.3. What follows, and what does not

**Corollary 1.** Assume the Riemann Hypothesis. For every $\varepsilon>0$ the number of $n\le N$ with $\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert>n^{\frac12+\varepsilon}$ is $O_\varepsilon(N^{1-\varepsilon})$. In particular $\mathrm{Margin}(n)\ge-n^{\frac12+\varepsilon}$, and $\mathrm{Margin}(k)-\mathrm{Margin}(n)\le n^{\frac12+\varepsilon}$ for all $k\le n$, for all $n$ outside a set of density 0.

*Proof.* Statement 2, on each range $\frac{N}{2} < n\le N$: the number of such $n$ is at most $\sum_{n\le N}\bigl(\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert\bigr)^{2}$ divided by $\bigl(\frac N2\bigr)^{1+2\cdot\varepsilon}$, which is $O_\varepsilon(N^{1-\varepsilon})$; then sum over the ranges. The last statement uses $\mathrm{Margin}(k)\le\mathrm{Dirichlet}(f(k))\le\mathrm{Dirichlet}(f(n))$. $\blacksquare$

*Where the logarithm comes from.* In the proof the column $q$ contributes a norm of the order $\frac{N}{q}$, up to $N^{\varepsilon}$, and the sum of $\frac1q$ over the columns $q\le\sqrt{N}$ is $\frac12\cdot\ln N$. The divisor sum $\mathrm{Dirichlet}(f(n))$, which is $\sqrt{n}\cdot\ln n\cdot(1+o(1))$, has the same origin: the harmonic sum. This is the mechanism behind the comparison of the absolute row with Dirichlet's sum in [12, 14]: column by column the two sides are of the same order in mean square.

*What the theorem does not give.* (1) The constant. Conjecture (a) asks for the factor 1 in front of $\mathrm{Dirichlet}(f(n))$, and the limit (b) of [12] for the factor $c=\sqrt{\frac{3}{\pi^{3}}}$; Theorem 1 gives $n^{\varepsilon}$ in place of a constant. With the hypothesis of [2] on $\sum\lvert\zeta'(\boldsymbol{s})\rvert^{-2}$ in place of the bound for $\frac1\zeta$ the same proof would have to be redone with care for $\delta\to0$; we have not done it. (2) Every $n$. Pointwise, the Riemann Hypothesis gives $\lvert\mathrm{RAMA}(n,q)\rvert=O\bigl((\frac nq)^{\frac12+\varepsilon}\bigr)$ and hence only $\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert=O(n^{\frac34+\varepsilon})$. Whether the pointwise bound $n^{\frac12+\varepsilon}$ follows from the Riemann Hypothesis we do not know; compare [33]. (3) The sign of $\mathrm{Margin}(n)$, hence the rung itself, for any single $n$.

*A number (program D).* $\sum_{n\le N}\bigl(\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert\bigr)^{2}$ divided by $\sum_{n\le N}\mathrm{Dirichlet}(f(n))^{2}$:

| $N$ | $2^{8}$ | $2^{10}$ | $2^{12}$ | $2^{14}$ | $2^{16}$ |
|---|---|---|---|---|---|
| ratio | 0.0864 | 0.0766 | 0.0819 | 0.0787 | 0.0816 |

The conjectured limit is $c^{2}=0.0968$; the table shows the order of magnitude and nothing about a limit.

## 3. The rung for every pair: the finite record

The rung $\mathrm{Margin}(k)\le\mathrm{Margin}(n)$ was stated in [18] for $n=2\cdot k$ a power of two and checked there to $2^{48}$; see also [40, 36, 27]. With $k=1$ it is Conjecture (a) for $n\ge2$, because $\mathrm{Margin}(1)=0$.

**What was computed.** For every $n\le2^{27}=134 217 728$ program C finds the least $k < n$ with $\mathrm{Margin}(k)>\mathrm{Margin}(n)$, if there is one, by comparing $\mathrm{Margin}(n)$ with the running maximum of the earlier margins. Then $(n,k)$ is the failing pair with the largest ratio $\frac nk$ for that $n$.

**Finding.** The largest ratio of a failing pair is $\frac{589}{370}=1.591892$. So in this range the rung holds for every pair with $370\cdot n>589\cdot k$, in particular for every pair with $5\cdot n\ge8\cdot k$.

| condition on the pair | values of $n\le2^{27}$ that have a failing pair | the last such $n$ |
|---|---|---|
| $n\ge2\cdot k$ | 0 | — |
| $5\cdot n\ge8\cdot k$ | 0 | — |
| $2\cdot n\ge3\cdot k$ | 18 | 5 622 |
| $3\cdot n\ge4\cdot k$ | 2 213 | 694 514 |
| $4\cdot n\ge5\cdot k$ | 103 506 | 71 254 559 |
| $5\cdot n\ge6\cdot k$ | 243 006 | 71 254 559 |
| $10\cdot n\ge11\cdot k$ | 27 489 134 | 132 350 873 |
| $20\cdot n\ge21\cdot k$ | 62 310 263 | 132 377 389 |

Among the 4 503 599 627 370 496 pairs with $2\cdot k\le n$ there are 2 cases of equality, $(n,k)=(3,1)$ and $(5,2)$. By dyadic ranges of $n$:

| $n$ from | to below | largest ratio $\frac{n}{k}$ of a failing pair |
|---|---|---|
| $2^{5}$ | $2^{6}$ | $\frac{63}{42}$ = 1.50000 |
| $2^{6}$ | $2^{7}$ | $\frac{81}{56}$ = 1.44643 |
| $2^{7}$ | $2^{8}$ | $\frac{200}{140}$ = 1.42857 |
| $2^{8}$ | $2^{9}$ | $\frac{443}{306}$ = 1.44771 |
| $2^{9}$ | $2^{10}$ | $\frac{589}{370}$ = 1.59189 |
| $2^{10}$ | $2^{11}$ | $\frac{1109}{723}$ = 1.53389 |
| $2^{11}$ | $2^{12}$ | $\frac{2219}{1492}$ = 1.48727 |
| $2^{12}$ | $2^{13}$ | $\frac{5621}{3661}$ = 1.53537 |
| $2^{13}$ | $2^{14}$ | $\frac{9840}{7188}$ = 1.36895 |
| $2^{14}$ | $2^{15}$ | $\frac{19680}{14346}$ = 1.37181 |
| $2^{15}$ | $2^{16}$ | $\frac{49209}{35768}$ = 1.37578 |
| $2^{16}$ | $2^{17}$ | $\frac{119471}{87072}$ = 1.37209 |
| $2^{17}$ | $2^{18}$ | $\frac{194039}{150076}$ = 1.29294 |
| $2^{18}$ | $2^{19}$ | $\frac{289824}{219123}$ = 1.32265 |
| $2^{19}$ | $2^{20}$ | $\frac{694466}{502504}$ = 1.38201 |
| $2^{20}$ | $2^{21}$ | $\frac{1402400}{1124127}$ = 1.24755 |
| $2^{21}$ | $2^{22}$ | $\frac{2111387}{1634939}$ = 1.29142 |
| $2^{22}$ | $2^{23}$ | $\frac{4222864}{3399891}$ = 1.24206 |
| $2^{23}$ | $2^{24}$ | $\frac{10189607}{8178065}$ = 1.24597 |
| $2^{24}$ | $2^{25}$ | $\frac{26095332}{22005605}$ = 1.18585 |
| $2^{25}$ | $2^{26}$ | $\frac{64742891}{53986324}$ = 1.19925 |
| $2^{26}$ | $2^{27}$ | $\frac{70509019}{55424008}$ = 1.27217 |

**Proposition 5.** Assume the limit (b) of [12, 14]: $\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert$ divided by $\mathrm{Dirichlet}(f(n))$ tends to $c$, where $c < 1$. Then for every real $\lambda>1$ there is $n_\lambda$ such that the rung holds for every pair $(n,k)$ with $n\ge n_\lambda$ and $n\ge\lambda\cdot k$.

*Proof.* $f$ is non-decreasing and $\mathrm{Dirichlet}(f(n))=\sqrt{n}\cdot\ln n\cdot(1+o(1))$ [5]. Hence $\mathrm{Dirichlet}(f([n/\lambda]))\le(\lambda^{-\frac12}+\varepsilon)\cdot\mathrm{Dirichlet}(f(n))$ for large $n$. Choose $\varepsilon>0$ with $(1-c+\varepsilon)\cdot(\lambda^{-\frac12}+\varepsilon) < 1-c-\varepsilon$, and $m_\varepsilon$ such that $\mathrm{Margin}(m)$ lies between $(1-c-\varepsilon)$ and $(1-c+\varepsilon)$ times $\mathrm{Dirichlet}(f(m))$ for $m\ge m_\varepsilon$. If $m_\varepsilon\le k\le\frac{n}{\lambda}$, then $\mathrm{Margin}(k)\le(1-c+\varepsilon)\cdot(\lambda^{-\frac12}+\varepsilon)\cdot\mathrm{Dirichlet}(f(n)) < \mathrm{Margin}(n)$. If $k < m_\varepsilon$, then $\mathrm{Margin}(k)$ is bounded and $\mathrm{Margin}(n)\to\infty$. $\blacksquare$

The table is thus a list of where the finitely many exceptions end in the computed range. Theorem 1 and Proposition 5 stand on the two sides of the same gap: the first is proved from the Riemann Hypothesis and loses the constant, the second assumes the constant.

**Conjecture (rung).** $\mathrm{Margin}(k)\le\mathrm{Margin}(n)$ for all natural numbers with $370\cdot n>589\cdot k$. It contains row (ii) of the board and Conjecture (a), so it implies the Riemann Hypothesis. Whether $\frac{589}{370}$ is the true constant or the largest exception below $2^{27}$ we do not know.

## 4. The trick

### 4.1. Proof of Theorem 2

Put $K(y)=\frac{H}{\sqrt{2\cdot\pi}}\cdot e^{-\frac{H^{2}\cdot y^{2}}{2}}$ and $G(x)=\int_{-\infty}^{\infty}\mathrm{Mertens}(x\cdot e^{-y})\cdot e^{\frac y2}\cdot K(y)\,dy$. Completing the square, $e^{\frac y2}\cdot K(y)=e^{\frac{1}{8\cdot H^{2}}}\cdot K\bigl(y-\frac{1}{2\cdot H^{2}}\bigr)$, and $\int_{-\infty}^{\infty}[\,j\le x\cdot e^{-y}\,]\cdot K\bigl(y-\frac{1}{2\cdot H^{2}}\bigr)\,dy=\mathrm{Gauss}\bigl(H\cdot\ln\frac xj-\frac{1}{2\cdot H}\bigr)$; so $G(x)$ is the left side of Theorem 2. For $\mathrm{Re}(s)>1$

$$\int_0^\infty G(x)\cdot x^{-s-1}\,dx=\frac{1}{s\cdot\zeta(s)}\cdot\int_{-\infty}^{\infty}e^{-(s-\frac12)\cdot y}\cdot K(y)\,dy=\frac{e^{\frac{(s-\frac12)^{2}}{2\cdot H^{2}}}}{s\cdot\zeta(s)},$$

and by inversion $G(x)$ is $\frac{1}{2\cdot\pi\cdot i}$ times the integral of $x^{s}$ times this function over the line $\mathrm{Re}(s)=2$; the integral converges absolutely, because on a vertical line the exponential factor has the absolute value $e^{\frac{(\mathrm{Re}(s)-\frac12)^{2}-t^{2}}{2\cdot H^{2}}}$. Move the line to $\mathrm{Re}(s)=-2\cdot J-1$ across rectangles with the horizontal sides at the heights $\pm T_\nu$, where $T_\nu$ is chosen as in [1] (Theorem 9.7) so that $\frac{1}{\lvert\zeta(s)\rvert}\le T_\nu^{A}$ on the sides for $-1\le\mathrm{Re}(s)\le2$; to the left of $-1$ the functional equation bounds $\frac{1}{\zeta}$ on the sides. The Gaussian factor makes the horizontal integrals tend to 0. The residues are: at $s=0$, the number $\frac{1}{\zeta(0)}\cdot e^{\frac{1}{8\cdot H^{2}}}$; at each simple zero, the term written in the theorem. The integral over the new line is $O_{H,J}(x^{-2\cdot J-1})$. $\blacksquare$

*Remarks.* (1) The line cannot be moved to $-\infty$, since $e^{\frac{(2\cdot j+\frac12)^{2}}{2\cdot H^{2}}}$ grows; for fixed $J$ the formula is exact with the stated remainder. (2) If the bound $\sum_{0 < \boldsymbol{t}\le T}\lvert\zeta'(\boldsymbol{s})\rvert^{-1}=O(T^{A})$ holds for some $A$ (it follows, by the inequality of Cauchy and Schwarz, from the hypothesis of [2]), the sum over the zeros converges absolutely and no sequence $T_\nu$ is needed. (3) Smoothing by a kernel and correcting by the integers near $x$ is the device of the analytic method for $\pi(x)$ [43]; what we add is its use for the question of the reading point. (4) Why Gaussian weights. The weight $1-\frac{\lvert\boldsymbol{t}\rvert}{H}$ of Fejér, used in the experiment of Section 4.4, belongs to a kernel that is non-negative but not monotone and has no finite first moment. The kernel of Jackson [42], the square of Fejér's, has a finite first moment, but its tails still oscillate, and its weight, like Fejér's, is not an analytic function of $\boldsymbol{s}$: the line of integration cannot be moved, and no exact identity of the kind of Theorem 2 is available. The Gaussian kernel is monotone on each side and its weight is entire.

### 4.2. Smoothed step functions

**Theorem 3.** Let $\lambda_1 < \lambda_2 < \dots$ be real numbers tending to infinity, $a_j$ complex numbers with $\lvert a_j\rvert\le1$, and $S(v)=\sum_{\lambda_j\le v}a_j$. Let $K$ be an even, non-negative function with integral 1, non-increasing on $(0,\infty)$; put $\tau(d)=\int_d^\infty K(y)\,dy$ and $S_K(v)=\int S(v-y)\cdot K(y)\,dy$, and assume that $\Phi(v):=\sum_j\tau(\lvert v-\lambda_j\rvert)$ is finite. Then for every $v$ different from all $\lambda_j$:

(a) $S_K(v)-S(v)=\sum_{\lambda_j>v}a_j\cdot\tau(\lambda_j-v)-\sum_{\lambda_j < v}a_j\cdot\tau(v-\lambda_j)$.

(b) $\lvert S_K(v)-S(v)\rvert\le\Phi(v)$, with equality when $a_j=1$ for $\lambda_j>v$ and $a_j=-1$ for $\lambda_j < v$. On every interval between two neighbouring jumps $\Phi$ is convex. If the set of jumps is symmetric about the middle of that interval, $\Phi$ is least at the middle.

(c) If the $a_j$ are random, uncorrelated, of mean 0 and with $\mathbb{E}\lvert a_j\rvert^{2}\le1$, then $\mathbb{E}\lvert S_K(v)-S(v)\rvert^{2}\le\sum_j\tau(\lvert v-\lambda_j\rvert)^{2}$, and this bound is convex between neighbouring jumps as well.

*Proof.* (a) $S(v-y)=\sum_j a_j\cdot[\,\lambda_j\le v-y\,]$, and $\int[\,y\le v-\lambda_j\,]\cdot K(y)\,dy$ is $1-\tau(v-\lambda_j)$ for $\lambda_j < v$ and $\tau(\lambda_j-v)$ for $\lambda_j>v$. (b) The triangle inequality. $\tau'=-K$ is non-decreasing on $(0,\infty)$, so $\tau$ is convex there; between two neighbouring jumps each $v-\lambda_j$ keeps its sign, and a sum of convex functions is convex. A convex function that is symmetric about a point is least at that point. (c) The cross terms vanish, and $\tau^{2}$ is convex because $\tau$ is convex, non-negative and non-increasing. $\blacksquare$

A bound that is least at a point does not make the error itself least there for given coefficients; (a) is the exact statement, (b) the worst case and (c) the mean. For equally spaced jumps the middle is exactly $n+\frac12$.

**Corollary 4 (the reading point).** In Theorem 2 let $n < x\cdot e^{-\frac{1}{2\cdot H^{2}}} < n+1$, and write $x'$ for $x\cdot e^{-\frac{1}{2\cdot H^{2}}}$. Then the left side of Theorem 2, divided by $e^{\frac{1}{8\cdot H^{2}}}$, differs from $\mathrm{Mertens}(n)$ by exactly

$$\sum_{j>x'}\mu(j)\cdot\mathrm{Gauss}\left(-H\cdot\ln\frac{j}{x'}\right)-\sum_{j < x'}\mu(j)\cdot\mathrm{Gauss}\left(-H\cdot\ln\frac{x'}{j}\right),$$

and in absolute value by at most $\sum_{j\ge1}\mathrm{Gauss}\bigl(-H\cdot\bigl\lvert\ln\frac{j}{x'}\bigr\rvert\bigr)$, a convex function of $\ln x'$ on the interval. If this bound and the remainder of Theorem 2 are together below $\frac12$, then rounding the right side of Theorem 2, divided by $e^{\frac{1}{8\cdot H^{2}}}$, gives $\mathrm{Mertens}(n)$.

*Proof.* Theorem 3 with $\lambda_j=\ln j$, $a_j=\mu(j)$, $v=\ln x'$ and the Gaussian kernel, for which $\tau(d)=\mathrm{Gauss}(-H\cdot d)$. $\blacksquare$

The jumps $\ln j$ are not symmetric about the middle of $(\ln n,\ln(n+1))$, so Theorem 3 gives convexity but not the place of the minimum. The two nearest jumps alone would put it at $\ln x'=\frac12\cdot\ln(n\cdot(n+1))$, that is, at $x=\sqrt{n\cdot(n+1)}\cdot e^{\frac{1}{2\cdot H^{2}}}$; the program finds the minimum there to three decimals (Section 4.3). In the scale of $n$ this point is $n+\frac12-\frac{1}{8\cdot n}+\dots$: the middle, with a correction that the rule "$n+\frac12$" of our earlier papers ignored.

### 4.3. Experiment for Theorems 2 and 3 (program D)

The 7 830 zeros below the height 8000, on the critical line, with $J=40$. *The identity.* At 400 real points $x$ between 1.5 and 2000 the two sides of Theorem 2 differ by at most $3.9\cdot10^{-9}$ for $H=200$, $4.4\cdot10^{-9}$ for $H=800$, $3.2\cdot10^{-7}$ for $H=1600$. For $H=1600$ the neglected zeros above 8000 have weights below $e^{-12.5}$, which accounts for the last number.

*The reading point.* $H=1600$; the right side of Theorem 2 read at $x=n+T$ against $\mathrm{Mertens}(n)$, and the largest value of the bound of Corollary 4 over the same $n$:

| every $n$ from | to | $\frac{H}{n}$ at least | $T$ | mean error | largest error | right integer % | largest value of the bound |
|---|---|---|---|---|---|---|---|
| 1 | 250 | 6.4 | 0.1 | 0.06540 | 0.26039 | 100.00 | 0.26123 |
| 1 | 250 | 6.4 | 0.3 | 0.00247 | 0.02704 | 100.00 | 0.02753 |
| 1 | 250 | 6.4 | 0.5 | 0.00005 | 0.00117 | 100.00 | 0.00141 |
| 1 | 250 | 6.4 | 0.7 | 0.00255 | 0.02782 | 100.00 | 0.02783 |
| 1 | 250 | 6.4 | 0.9 | 0.06632 | 0.26177 | 100.00 | 0.26177 |
| 251 | 500 | 3.2 | 0.1 | 0.20202 | 0.37578 | 100.00 | 0.37683 |
| 251 | 500 | 3.2 | 0.3 | 0.06241 | 0.17942 | 100.00 | 0.18132 |
| 251 | 500 | 3.2 | 0.5 | 0.02019 | 0.10783 | 100.00 | 0.10996 |
| 251 | 500 | 3.2 | 0.7 | 0.06279 | 0.17960 | 100.00 | 0.18148 |
| 251 | 500 | 3.2 | 0.9 | 0.20231 | 0.37597 | 100.00 | 0.37683 |
| 501 | 1 000 | 1.6 | 0.1 | 0.26070 | 0.54160 | 97.80 | 0.55231 |
| 501 | 1 000 | 1.6 | 0.3 | 0.17603 | 0.45478 | 100.00 | 0.46935 |
| 501 | 1 000 | 1.6 | 0.5 | 0.12795 | 0.42437 | 100.00 | 0.44046 |
| 501 | 1 000 | 1.6 | 0.7 | 0.17608 | 0.45843 | 100.00 | 0.46942 |
| 501 | 1 000 | 1.6 | 0.9 | 0.26071 | 0.54461 | 97.80 | 0.55242 |
| 1001 | 2 000 | 0.8 | 0.1 | 0.33258 | 0.86188 | 75.20 | 1.02243 |
| 1001 | 2 000 | 0.8 | 0.3 | 0.29354 | 0.81229 | 84.20 | 0.98354 |
| 1001 | 2 000 | 0.8 | 0.5 | 0.27143 | 0.82500 | 86.40 | 0.97049 |
| 1001 | 2 000 | 0.8 | 0.7 | 0.29445 | 0.85477 | 84.10 | 0.98363 |
| 1001 | 2 000 | 0.8 | 0.9 | 0.33272 | 0.90076 | 76.60 | 1.02261 |

In every line the largest error is below the largest bound, as it must be. For $n\le1000$, where $H\ge1.6\cdot n$, reading at $T=\frac12$ gives the right integer for every $n$; near the ends of the interval it does not. For $n$ between 1001 and 2000 the bound exceeds $\frac12$ and the guarantee ends, although the mean error is still least at the middle.

*The threshold.* The least $\frac Hn$ for which the bound at $x=\sqrt{n\cdot(n+1)}\cdot e^{\frac{1}{2\cdot H^{2}}}$ is below $\frac12$: 1.5201 for $n=10$, 1.4534 for $n=100$, 1.4469 for $n=1 000$, 1.4462 for $n=10 000$. These are computed values of an explicit convergent sum; we have not proved a bound valid for all $n$.

*The place of the minimum of the bound*, as $n+T$, for $H=1600$: $n=200$: $T=0.4994$, while $\sqrt{n\cdot(n+1)}\cdot e^{\frac{1}{2\cdot H^{2}}}-n=0.4994$; $n=800$: $T=0.4999$, while $\sqrt{n\cdot(n+1)}\cdot e^{\frac{1}{2\cdot H^{2}}}-n=0.5000$; $n=1600$: $T=0.4997$, while $\sqrt{n\cdot(n+1)}\cdot e^{\frac{1}{2\cdot H^{2}}}-n=0.5002$.

### 4.4. The same experiment with the weights of Fejér (program B)

Row (v) of the board, summed over the same zeros with the weights $1-\frac{\lvert\boldsymbol{t}\rvert}{8000}$, against $\mathrm{Mertens}(n)$ for every $n\le4096$, read at $n+T$. The bars draw the mean error, one square for each hundredth.

| $T$ | mean error | largest error | right integer % | |
|---|---|---|---|---|
| 0.05 | 0.3074 | 1.1095 | 81.42 | ███████████████████████████████ |
| 0.10 | 0.2809 | 1.0934 | 85.06 | ████████████████████████████ |
| 0.20 | 0.2423 | 1.0640 | 88.62 | ████████████████████████ |
| 0.30 | 0.2156 | 1.0381 | 90.45 | ██████████████████████ |
| 0.40 | 0.1983 | 1.0160 | 91.72 | ████████████████████ |
| 0.50 | 0.1917 | 0.9977 | 91.99 | ███████████████████ |
| 0.60 | 0.1979 | 1.0091 | 91.80 | ████████████████████ |
| 0.70 | 0.2153 | 1.0288 | 90.80 | ██████████████████████ |
| 0.80 | 0.2421 | 1.0532 | 88.70 | ████████████████████████ |
| 0.90 | 0.2807 | 1.0821 | 84.96 | ████████████████████████████ |
| 0.95 | 0.3071 | 1.0980 | 80.81 | ███████████████████████████████ |

The profile is again least at the middle and nearly even about it. For these weights we have no identity and no bound: Theorem 3 does not apply to the kernel of Fejér, and here the advantage of $T=\frac12$ remains an observation. With 414 real arguments $x$ between 0.3 and 4096 (generated in program B):

| distance of $x$ from the nearest integer | how many $x$ | mean error | largest error |
|---|---|---|---|
| 0.00 – 0.05 | 35 | 0.3247 | 0.919 |
| 0.05 – 0.15 | 69 | 0.2554 | 0.743 |
| 0.15 – 0.30 | 99 | 0.2158 | 0.952 |
| 0.30 – 0.45 | 113 | 0.1639 | 0.684 |
| 0.45 – 0.50 | 98 | 0.0598 | 0.799 |

The second line of row (i), $\mathrm{RAMA}(n,q)$ from the 3 474 zeros below the height 4000, for every $q\in LL(n)$:

| every $n$ up to | pairs $(n,q)$ | mean error | largest error | right integer % |
|---|---|---|---|---|
| 16 | 69 | 0.0021 | 0.007 | 100.00 |
| 64 | 603 | 0.0057 | 0.030 | 100.00 |
| 256 | 5 111 | 0.0152 | 0.178 | 100.00 |
| 1 024 | 42 223 | 0.0432 | 0.796 | 99.92 |
| 4 096 | 343 519 | 0.0973 | 2.499 | 96.93 |

### 4.5. The classical layers

**Theorem A (sums).** Let $g$ be twice continuously differentiable on $[\frac12,\infty)$ with $\int_{\frac12}^{\infty}\lvert g''(x)\rvert\,dx < \infty$. Then $\sum_{1\le k\le n}g(k)-\int_{\frac12}^{n+\frac12}g(x)\,dx$ has a limit as $n\to\infty$; with $n+T$ in place of $n+\frac12$ it changes by $\int_{n+T}^{n+\frac12}g(x)\,dx$.

*Proof.* $g(k)-\int_{k-\frac12}^{k+\frac12}g(x)\,dx=-\int_{-\frac12}^{\frac12}\bigl(g(k+y)-g(k)-y\cdot g'(k)\bigr)\,dy$, because $\int_{-\frac12}^{\frac12}y\,dy=0$; the integrand is at most $\frac12\cdot\int_{k-\frac12}^{k+\frac12}\lvert g''\rvert$ in absolute value. $\blacksquare$

With $g(x)=x^{-\boldsymbol{s}}$, $\mathrm{Re}(\boldsymbol{s})>-1$, $\boldsymbol{s}\ne1$, this is row (iv) of the board: $\sum_{1\le k\le n}k^{-\boldsymbol{s}}+\frac{(n+T)^{1-\boldsymbol{s}}}{\boldsymbol{s}-1}-\zeta(\boldsymbol{s})=\left(\frac12-T\right)\cdot n^{-\boldsymbol{s}}+O_{\boldsymbol{s}}\bigl(n^{-\mathrm{Re}(\boldsymbol{s})-1}\bigr)$, the formula of Euler and Maclaurin [4], the universal $T$ of [19] set to $\frac12$; compare [20, 29]. For $-1 < \mathrm{Re}(\boldsymbol{s})\le0$ the left side tends to 0 if and only if $T=\frac12$. At $\boldsymbol{s}=0$ the sum plus the fraction equals $-T$ for every $n$, and this is $\zeta(0)$ only for $T=\frac12$.

**Theorem B (step functions).** If $S$ is constant on each interval $[n,n+1)$ and an expression $\Psi$ equals $S$ at every point that is not an integer, then $S(n)=\Psi(n+T)$ for every $0 < T < 1$. With Theorem 14.27 of [1] (the Riemann Hypothesis and simple zeros; at an integer $x$ the formula gives $\mathrm{Mertens}(x)$ less $\frac12\cdot\mu(x)$) this gives row (v) of the board for every $n$; and since $\left[\frac{n+\frac12}{q}\right]=\left[\frac nq\right]$ and $\frac{n+\frac12}{q}$ is never an integer, it gives the second line of row (i), column by column. Under the hypothesis of [2] the truncated formula holds for every height, see [37]. In [12], §6, the difference between $\frac nq$ and its integer part was ignored; at $n+\frac12$ there is none. The half-weighted sums of [16], §3, are the same formula read at the integers. Theorem 2 is the corresponding statement with a remainder that can be computed.

## 5. Two inherited statements, with their scans

**Proposition 3 (even columns).** The odd columns of the row sum to $-1$ for $n\ge2$ ([11], Theorem 6(b)), so $\mathrm{Mertens}(n)+1$ is the sum of the even columns [26, 33]. (a) $\lvert\mathrm{Mertens}(n)\rvert=1+\sum_{2\mid q}\lvert\mathrm{RAMA}(n,q)\rvert$ if and only if $\mathrm{RAMA}(n,q)\le0$ for every even $q\in LL(n)$. (b) For $n\ge2$: $1+\sum_{2\mid q}\lvert\mathrm{RAMA}(n,q)\rvert\le\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert$.

*Proof.* (a) Equality in the triangle inequality for $-1+\sum_{2\mid q}\mathrm{RAMA}(n,q)$. (b) The absolute values of the odd columns sum to at least 1. $\blacksquare$

*Scan (program C).* For every $n\le2^{27}$ the inequality $\lvert\mathrm{Mertens}(n)\rvert\le1+\sum_{2\mid q}\lvert\mathrm{RAMA}(n,q)\rvert$ fails 0 times and the inequality $1+\sum_{2\mid q}\lvert\mathrm{RAMA}(n,q)\rvert\le\mathrm{Dirichlet}(f(n))$ fails 0 times; equality in the first holds exactly for the sixteen numbers of the set Equal on the board. For the classes modulo 6 see [26, 32]; for the far rows [33, 9]; for the place of these limits in the scale of the criterion of Nyman, Beurling and Báez-Duarte [10, 38].

**Proposition 4 (classes modulo 4).** Let $\zeta(\boldsymbol{s})=0$, $\boldsymbol{s}$ not a negative even integer, and $L(\boldsymbol{s},\chi_4)=1-3^{-\boldsymbol{s}}+5^{-\boldsymbol{s}}-\dots$. With the sum understood by analytic continuation,

$$\sum_{q\equiv r\ (\mathrm{mod}\ 4)}\bigl(q^{-\boldsymbol{s}}-(1+q)^{-\boldsymbol{s}}\bigr)=\frac{L(\boldsymbol{s},\chi_4)}{2},\ \ \frac{L(\boldsymbol{s},\chi_4)}{2},\ \ -\frac{L(\boldsymbol{s},\chi_4)}{2},\ \ 1-\frac{L(\boldsymbol{s},\chi_4)}{2}\qquad(r=1,2,3,4).$$

*Proof.* The sum is $4^{-\boldsymbol{s}}\cdot\bigl(\zeta(\boldsymbol{s},\frac r4)-\zeta(\boldsymbol{s},\frac{r+1}{4})\bigr)$; at a zero $\zeta(\boldsymbol{s},1)=\zeta(\boldsymbol{s},\frac12)=0$, hence $\zeta(\boldsymbol{s},\frac14)+\zeta(\boldsymbol{s},\frac34)=0$ and $L(\boldsymbol{s},\chi_4)=2\cdot4^{-\boldsymbol{s}}\cdot\zeta(\boldsymbol{s},\frac14)$; and $\zeta(\boldsymbol{s},\frac54)=\zeta(\boldsymbol{s},\frac14)-4^{\boldsymbol{s}}$. $\blacksquare$

This is the specialisation of Theorem 5 of [13] to a zero, in the framework of [15, 35]; compare the modulus 6 in [16, 34, 39]. *Measured (program B).* The line for $W(m,r)$ on the board is a conjecture: its right side presupposes the Riemann Hypothesis, simple zeros and the convergence of the sum, and its left side the existence of the limit. The sum over the 7 830 zeros against the slope of $\sum_{n\le x}\frac{\mathrm{MODSUM}(n,m,r)^{2}}{n^{2}}$ in $\ln x$ (Section 6):

| $(m,r)$ | $W(m,r)$ from the zeros | from MODSUM, $2^{12}\le x\le2^{22}$ | $2^{12}\le x\le2^{17}$ | $2^{17}\le x\le2^{22}$ |
|---|---|---|---|---|
| (2,2) | 0.02901 | 0.02876 | 0.02972 | 0.02867 |
| (4,1) | 0.03018 | 0.03036 | 0.03049 | 0.03053 |
| (4,2) | 0.03018 | 0.03036 | 0.03049 | 0.03053 |
| (4,3) | 0.03018 | 0.03036 | 0.03050 | 0.03052 |
| (4,4) | 0.01706 | 0.01684 | 0.01659 | 0.01673 |
| (6,1) | 0.04879 | 0.04935 | 0.04987 | 0.04928 |
| (6,2) | 0.02439 | 0.02476 | 0.02500 | 0.02458 |
| (6,5) | 0.01444 | 0.01452 | 0.01443 | 0.01482 |
| (6,6) | 0.00974 | 0.00973 | 0.00995 | 0.00972 |

The same for a fixed column, the first line of row (iii), under the same assumptions; $2\cdot\pi\cdot c^{2}=0.6079$ is the conjectured limit of the first column, see [22, 31]:

| $q$ | $q^{2}\cdot V(q)$ from the zeros | from RAMA, $2^{14}\le x\le2^{24}$ | $2^{14}\le x\le2^{19}$ | $2^{19}\le x\le2^{24}$ |
|---|---|---|---|---|
| 1 | 0.0717 | 0.0719 | 0.0716 | 0.0729 |
| 2 | 0.0563 | 0.0561 | 0.0570 | 0.0571 |
| 3 | 0.1863 | 0.1856 | 0.1857 | 0.1860 |
| 5 | 0.4007 | 0.4039 | 0.4111 | 0.3979 |
| 10 | 0.5856 | 0.5862 | 0.5816 | 0.5794 |
| 20 | 0.6401 | 0.6392 | 0.6306 | 0.6297 |

The halves of the windows differ in the third digit; these comparisons are exploratory and estimate limits that are not known to exist.

## 6. Methods; which program gives which number

**Program C** (Appendix C, compiled, exact integers): everything said about every $n\le2^{27}$. **Program D** (Appendix D): Sections 2.3 and 4.3. **Program B** (Appendix B, full mode): Sections 4.4 and 5; it also repeats the scans of program C for $n\le2^{20}$ by another route and checks every unmarked line of the board for every $n\le4096$, 8 447 969 checks with 0 failures.

**Zeros.** Hardy's function on a grid of step 0.02 from 10 to 8000, each change of sign refined by 42 bisections; $\zeta$ by the formula of Euler and Maclaurin with 3000 terms and eight Bernoulli terms, in double precision; $\zeta'$ at a zero by a central difference of step $10^{-5}$. Controls: 7 830 zeros, the main term of the count being 7830.43; the largest $\lvert\zeta(\boldsymbol{s})\rvert$ at a computed zero is $3.3\cdot10^{-9}$; the least gap is 0.0377; $\sum\lvert\zeta'(\boldsymbol{s})\rvert^{-2}$ over them is 748.03. This is not interval arithmetic. The agreement of the two sides of Theorem 2 to $4\cdot10^{-9}$ is an independent control of the list: the left side does not use the zeros.

**Sums over the zeros.** Program D: the weights of Theorem 2, both signs of the height, forty trivial zeros with $\zeta'(-2\cdot j)$ from the functional equation; the left side of Theorem 2 with $\mathrm{Gauss}$ set to 0 or 1 beyond nine deviations. Program B: the weights of Fejér in rows (v) and (i), 59 trivial zeros; plain sums for $V(q)$ and $W(m,r)$, without weights and without a tail. **Slopes:** partial sums at the points $x=2^{j}$ only, and a straight line in $\ln x$ fitted to them by least squares without weights.

## 7. What we do not claim

That any line with a question mark holds. That Theorem 1 gives the constant, or any single $n$. That the constant $\frac{589}{370}$ survives beyond $2^{27}$. That Theorems A and B are new. That the threshold near $1.45\cdot n$ of Section 4.3 is proved for all $n$. That Theorem 3 applies to the weights of Fejér. That the reconstruction of $\mathrm{Mertens}(n)$ from zeros is a practical method: it needs the zeros to a height of several $n$. That our list of zeros is certified. That the references marked as not read were read by us.

## Appendix A. The board, and the status of every line

A line without a question mark is a definition or a proved statement. A line with a bold question mark is a conjecture, or a statement proved only under the hypotheses named in the table below it. In the first line of row (iii) the sum runs over the zeros on the critical line.

### A1. Clear All Symbols

$$n\in\mathbb{N}$$

$$LL(n):=\left\{1,2,3,\dots,\left[\frac{n}{1+[\sqrt{n}]}\right]\right\}\cup\left\{\left[\frac{n}{[\sqrt{n}]}\right],\dots,\left[\frac{n}{3}\right],\left[\frac{n}{2}\right],\left[\frac{n}{1}\right]\right\}$$

$$f(n):=\mathrm{length}(LL(n))=\left[\frac{n}{1+[\sqrt{n}]}\right]+[\sqrt{n}]\qquad\{\,n\in\mathbb{R},\ n\ge1\,\}$$

$$LL(k)\subseteq LL(n)\iff k\in LL(n)$$

$$\boxed{\begin{array}{c}\boldsymbol{a_1=1}\\[6pt] \mathrm{Konavle}(n,q)\left(1+\sum_{k>1}a_k\cdot k^{-s}\right):=\sum_{\left[\frac{n}{1+q}\right] < k\le\left[\frac{n}{q}\right]}a_k\cdot k^{-s}\end{array}}$$

$$\boldsymbol{s:=0}$$

$$\mathrm{ARH}(n,q):=\sum_{\left[\frac{n}{1+q}\right] < k\le\left[\frac{n}{q}\right]}1\qquad\qquad\mathrm{RAMA}(n,q):=\sum_{\left[\frac{n}{1+q}\right] < k\le\left[\frac{n}{q}\right]}\mu(k)$$

$$n=\sum_{q\in LL(n)}\mathrm{ARH}(n,q)$$

$$\mathrm{Mertens}(n):=\sum_{1\le k\le n}\mu(k)=\sum_{q\in LL(n)}\mathrm{RAMA}(n,q)$$

$$\mathrm{ARH}(n,q)=\left[\frac{n}{q}\right]-\left[\frac{n}{1+q}\right]\qquad\{\,n\in\mathbb{R},\ n\ge1\,\}$$

$$\mathrm{RAMA}(n,q)=\mathrm{Mertens}\left(\left[\frac{n}{q}\right]\right)-\mathrm{Mertens}\left(\left[\frac{n}{1+q}\right]\right)$$

$$\mathrm{Dirichlet}(n):=\sum_{1\le k\le n}\left[\frac{n}{k}\right]=\sum_{q\in LL(n)}q\cdot\mathrm{ARH}(n,q)$$

$$\mathrm{Dirichlet}(f(n))=\sum_{1\le k\le f(n)}\left[\frac{f(n)}{k}\right]$$

$$\lvert\mathrm{Mertens}(n)\rvert\le\left\lvert\sum_{q\in LL(n),\ 2\nmid q}\mathrm{RAMA}(n,q)\right\rvert+\sum_{q\in LL(n),\ 2\mid q}\lvert\mathrm{RAMA}(n,q)\rvert$$

$$=1+\sum_{q\in LL(n),\ 2\mid q}\lvert\mathrm{RAMA}(n,q)\rvert\ \overset{\boldsymbol{?}}{\le}\ \mathrm{Dirichlet}(f(n))$$

$$\mathrm{Equal}\ \overset{\boldsymbol{?}}{=}\ \{1,3,5,7,9,11,13,15,17,19,23,29,31,35,45,47\}$$

$$\mathrm{length}(\mathrm{Equal})\ \overset{\boldsymbol{?}}{=}\ 2^{2^{2}}$$

| line | status | where |
|---|---|---|
| $LL(n)$, its two halves, $f(n)$ | proved | [11], Theorem 4; the frame is that of [8, 7] |
| $LL(k)\subseteq LL(n)\iff k\in LL(n)$ | proved | [12], Lemma 1 |
| Konavle, ARH, RAMA, the two row sums | definitions; proved | [11], Theorem 2 and §4 |
| Dirichlet | definition | [5] |
| the odd columns sum to $-1$ for $n\ge2$ | proved | [11], Theorem 6(b); [25], §2 |
| left inequality of the sandwich | proved | triangle inequality on the line above; [33], §2 |
| right inequality of the sandwich | conjecture | Section 5; weaker than Conjecture (a) of [12] |
| Equal, and its length | conjecture | Section 5; computed for $n\le2^{27}$ |

### A2. Gonek's constant, and the rows (i), (ii), (iii)

$$c^{2}\ \boldsymbol{:=}\ \text{Gonek's constant}$$

$$\pi^{3}\cdot c^{2}=3$$

$$2\cdot\pi\cdot c^{2}=\frac{6}{\pi^{2}}$$

$$2\cdot\pi\cdot c^{2}\cdot\zeta(2)=1$$

$$\zeta(0)+\pi\cdot c^{2}\cdot\zeta(2)=0$$

$$\zeta(0)^{2}+\pi^{3}\cdot c^{2}\cdot\zeta(-1)=0$$

$$\pi^{2}\cdot\zeta(-1)=\zeta(0)\cdot\zeta(2)$$

$$\zeta'(-2)=\pi\cdot c^{2}\cdot\zeta(-1)\cdot\zeta(3)$$

$$\pi\cdot\zeta(-3)=c^{2}\cdot\zeta(0)^{2}\cdot\zeta(4)$$

$$\zeta'(0)=\zeta(0)\cdot\ln(2\cdot\pi)$$

**(i)**

$$\underset{n\to\infty}{\mathrm{limes}}\ \frac{2\cdot\left(1+\sum_{q\in LL(n),\ 2\mid q}\lvert\mathrm{RAMA}(n,q)\rvert\right)}{\mathrm{Dirichlet}(f(n))}\ \overset{\boldsymbol{?}}{=}\ c$$

$$\mathrm{RAMA}(n,q)\ \overset{\boldsymbol{?}}{=}\ \sum_{\zeta(\boldsymbol{s})=0}\frac{(1+2\cdot n)^{\boldsymbol{s}}\cdot\bigl((2\cdot q)^{-\boldsymbol{s}}-(2+2\cdot q)^{-\boldsymbol{s}}\bigr)}{\boldsymbol{s}\cdot\zeta'(\boldsymbol{s})}$$

**(ii)**

$$1+\sum_{q\in LL(n),\ 2\mid q}\lvert\mathrm{RAMA}(n,q)\rvert=A(n)\cdot\sqrt{n}+c\cdot\sqrt{n}\cdot\ln\sqrt{n}$$

$$\underset{n\to\infty}{\mathrm{limes}}\ \frac{A(n)}{\ln n}\ \overset{\boldsymbol{?}}{=}\ 0\qquad\{\,n\in\mathbb{R}\,\}$$

$$\sum_{q\in LL(n)}\lvert\mathrm{RAMA}(n,q)\rvert-\sum_{q\in LL(k)}\lvert\mathrm{RAMA}(k,q)\rvert\ \overset{\boldsymbol{?}}{\le}\ \mathrm{Dirichlet}(f(n))-\mathrm{Dirichlet}(f(k))$$

$$k\in\mathbb{N},\quad 2\cdot k\le n$$

**(iii)**

$$\underset{u\to0}{\mathrm{limes}}\ u\cdot\sum_{\zeta(\boldsymbol{s})=0,\ \boldsymbol{s}=\frac12+i\boldsymbol{t}}\frac{1}{\lvert \boldsymbol{s}\rvert^{1+u}\cdot\lvert\zeta'(\boldsymbol{s})\rvert^{2}}\ \overset{\boldsymbol{?}}{=}\ 2\cdot c^{2}$$

$$V(q):=\underset{u\to0}{\mathrm{limes}}\ u\cdot\sum_{n\in\mathbb{N}}\frac{\mathrm{RAMA}(n,q)^{2}}{n^{2+u}}$$

$$V(q)\ \overset{\boldsymbol{?}}{=}\ \sum_{\zeta(\boldsymbol{s})=0,\ \boldsymbol{s}=\frac12+i\boldsymbol{t}}\frac{\bigl\lvert q^{-\boldsymbol{s}}-(1+q)^{-\boldsymbol{s}}\bigr\rvert^{2}}{\bigl\lvert \boldsymbol{s}\cdot\zeta'(\boldsymbol{s})\bigr\rvert^{2}}$$

$$\underset{q\to\infty}{\mathrm{limes}}\ q^{2}\cdot V(q)\ \overset{\boldsymbol{?}}{=}\ 2\cdot\pi\cdot c^{2}$$

| line | status | where |
|---|---|---|
| the nine equalities with $c$ | proved (algebra and classical values of $\zeta$) | [24], §2; that $c^{2}$ is the constant in the conjecture of Gonek [3] for $\sum\lvert\zeta'(\boldsymbol{s})\rvert^{-2}$ is quoted from [2] |
| (i), the limit | conjecture | the second of the three limits of [25], §3, first in [26] |
| (i), RAMA from the zeros | conditional | Section 4.5; column by column it is the formula of [28, 36] read at the point $n+\frac12$ |
| (ii), the first line | definition of $A(n)$ | here |
| (ii), the limit | conjecture | equivalent to the limit of (i), because $\mathrm{Dirichlet}(f(n))$ is $\sqrt{n}\cdot\ln n$ times a factor tending to 1 [33] |
| (ii), the rung | conjecture | Section 3; for $n=2\cdot k$ a power of two it is the rung of [18] |
| (iii), first line | conjecture | follows from the conjecture of Gonek by partial summation; see Section 5 |
| (iii), $V(q)$ from the zeros | conditional | [22], Theorem B; [31], §5 |
| (iii), the last limit | conditional | [23], Theorem D (under RH, linear independence and the asymptotic of Gonek) |

### A3. MODSUM modulo 2, 4, 6; Dubrovnik

$$\mathrm{MODSUM}(n,m,r):=\sum_{q\in LL(n),\ q\equiv r\ (\mathrm{mod}\ m)}\mathrm{RAMA}(n,q)=\sum_{1\le k\le n,\ \left[\frac{n}{k}\right]\equiv r\ (\mathrm{mod}\ m)}\mu(k)\qquad 1\le r\le m$$

**Modulo 2.**

$$1+\mathrm{MODSUM}(n,2,1)=0\qquad n\ge2$$

$$2+\mathrm{MODSUM}(n,2,1)+\mathrm{Mertens}(n)=\mathrm{MODSUM}(n,2,2)$$

**Modulo 4.**

$$\mathrm{MODSUM}(n,4,1)=\mathrm{MODSUM}(n,4,2)\qquad n\ge4$$

$$1+\mathrm{MODSUM}(n,4,1)+\mathrm{MODSUM}(n,4,3)=0$$

$$2+\mathrm{MODSUM}(n,4,3)+\mathrm{Mertens}(n)=\mathrm{MODSUM}(n,4,4)$$

**Modulo 6.**

$$\mathrm{MODSUM}(n,6,1)=\mathrm{MODSUM}(n,6,4)\qquad n\ge6$$

$$\mathrm{MODSUM}(n,6,2)=\mathrm{MODSUM}(n,6,3)$$

$$1+\mathrm{MODSUM}(n,6,1)+\mathrm{MODSUM}(n,6,2)+\mathrm{MODSUM}(n,6,5)=0$$

$$2+\mathrm{MODSUM}(n,6,5)+\mathrm{Mertens}(n)=\mathrm{MODSUM}(n,6,6)$$

$$\underset{n\to\infty}{\mathrm{limes}}\ \frac{\mathrm{MODSUM}(n,m,r)}{n}=0$$

$$\underset{n\to\infty}{\mathrm{limes}}\ \frac{\mathrm{MODSUM}(n,m,r)^{2}}{n^{1+\varepsilon}}\ \overset{\boldsymbol{?}}{=}\ 0\qquad\varepsilon>0$$

$$W(m,r):=\underset{u\to0}{\mathrm{limes}}\ u\cdot\sum_{n\in\mathbb{N}}\frac{\mathrm{MODSUM}(n,m,r)^{2}}{n^{2+u}}$$

$$W(m,r)\ \overset{\boldsymbol{?}}{=}\ \sum_{\zeta(\boldsymbol{s})=0,\ \boldsymbol{s}=\frac12+i\boldsymbol{t}}\frac{\left\lvert\sum_{q\equiv r\ (\mathrm{mod}\ m)}\bigl(q^{-\boldsymbol{s}}-(1+q)^{-\boldsymbol{s}}\bigr)\right\rvert^{2}}{\bigl\lvert \boldsymbol{s}\cdot\zeta'(\boldsymbol{s})\bigr\rvert^{2}}$$

**Dubrovnik.**

$$\underset{x\to\infty}{\mathrm{limes}}\ \frac{1}{x}\cdot\sum_{1\le n\le x}\left(\left(6\cdot\sum_{1\le k\le R,\ \left[\frac{n}{k}\right]\equiv r\ (\mathrm{mod}\ 6)}\mu(k)\right)-\mathrm{Mertens}(R)\right)^{2}\le45\cdot R\qquad R\in\mathbb{N}$$

| line | status | where |
|---|---|---|
| the equalities modulo 2, 4, 6 | proved | [13], Theorems 3 and 5; [21], Theorem 1; the list is complete by [30] |
| $\mathrm{MODSUM}(n,m,r)/n\to0$ | proved | [16], Proposition 1, for the classes 5 and 6 modulo 6; for the others by the same argument through [13], Theorem 5 |
| the square against $n^{1+\varepsilon}$ | equivalent to RH for the classes 5 and 6 modulo 6 | [16], Theorem 2; for the other classes we have not written the proof |
| $W(m,r)$ from the zeros | conditional | [35], §3; Section 5 |
| Dubrovnik | proved | [17], inequality (I), multiplied by 36; checked exactly for $R\le13$ in [41] |

### A4. Fundamental Trick

$$\boxed{\boldsymbol{[\,n+T\,]=n}}\qquad n\in\mathbb{N},\quad 0 < T < 1$$

**(iv)**

$$\underset{n\to\infty}{\mathrm{limes}}\ \left(\sum_{1\le k\le n}k^{-\boldsymbol{s}}+\frac{\bigl(n+\frac12\bigr)^{1-\boldsymbol{s}}}{\boldsymbol{s}-1}\right)=\zeta(\boldsymbol{s})\qquad \mathrm{Re}(\boldsymbol{s})>-1,\quad\boldsymbol{s}\ne1$$

**(v)**

$$\mathrm{Mertens}(n)\ \overset{\boldsymbol{?}}{=}\ \frac{1}{\zeta(0)}+\sum_{\zeta(\boldsymbol{s})=0}\frac{\bigl(n+\frac12\bigr)^{\boldsymbol{s}}}{\boldsymbol{s}\cdot\zeta'(\boldsymbol{s})}$$

| | (iv) | (v) |
|---|---|---|
| function | $\zeta(\boldsymbol{s})$ | $\dfrac{1}{\zeta(\boldsymbol{s})}$ |
| partial sum | $\sum k^{-\boldsymbol{s}}$, $1\le k\le n$ | $\sum\mu(k)$, $1\le k\le n$ |
| point | $n+\frac12$ | $n+\frac12$ |
| correction comes from | the pole $\boldsymbol{s}=1$ | the zeros $\zeta(\boldsymbol{s})=0$ |
| what stands at the integer $n$ itself | a term $\frac12\cdot n^{-\boldsymbol{s}}$ beside the sum | $\mathrm{Mertens}(n)$ less $\frac12\cdot\mu(n)$ |
| what the half gives | $\mathrm{Re}(\boldsymbol{s})>-1$ in place of $\mathrm{Re}(\boldsymbol{s})>0$ | $\mathrm{Mertens}(n)$ itself |

| line | status | where |
|---|---|---|
| $[\,n+T\,]=n$ | trivial | — |
| (iv) | proved; classical | Section 4.5; [19]; the formula of Euler and Maclaurin [4] |
| (v) | conditional: RH and simple zeros | Section 4.5; [1], Theorem 14.27 |

## Appendix B. Program B (file dream_programs.py)

```python
# Programs for "Croatian Dream {1988 - 2026}".  Python 3 with numpy only.
# Run:  python3 dream_programs.py            (small ranges, well under a minute)
#       python3 dream_programs.py full       (the ranges reported in the paper as "program B")
import sys, math, numpy as np
FULL = len(sys.argv) > 1 and sys.argv[1] == "full"

# ---------- A. arithmetic: mu, Mertens, LL(n), f(n), Dirichlet --------------------------------
def sieve(N):
    mu = np.ones(N + 1, dtype=np.int64); mu[0] = 0
    pr = np.ones(N + 1, dtype=bool)
    for p in range(2, N + 1):
        if pr[p]:
            mu[p::p] *= -1; pr[2 * p::p] = False; mu[p * p::p * p] = 0
    return mu, np.cumsum(mu)

def LL(n):                       # the set of all [n/k], increasing
    return sorted(set(n // k for k in range(1, n + 1)))

def f(n):                        # length(LL(n))
    r = math.isqrt(n); return n // (1 + r) + r

def dirichlet_table(K):          # Dirichlet(k) for k <= K, by adding divisor counts
    d = np.zeros(K + 1, dtype=np.int64)
    for i in range(1, K + 1): d[i::i] += 1
    return np.cumsum(d)

def board_checks(N, M):
    """Every unmarked line of the board literally, for every n <= N. Returns (checks, failures)."""
    bad = 0; cnt = 0; Dir = dirichlet_table(N); sets = [frozenset()] + [frozenset(LL(n)) for n in range(1, N + 1)]
    for n in range(1, N + 1):
        L = LL(n); Sn = sets[n]
        for k in range(1, n + 1):                      # LL(k) inside LL(n)  <=>  k in LL(n)
            bad += (sets[k] <= Sn) != (k in Sn)
        cnt += n + 5
        rama = {q: int(M[n // q] - M[n // (q + 1)]) for q in L}
        arh = {q: n // q - n // (q + 1) for q in L}
        bad += len(L) != f(n)
        bad += sum(arh.values()) != n
        bad += sum(rama.values()) != M[n]
        bad += sum(q * arh[q] for q in L) != Dir[n]
        if n >= 2: bad += sum(v for q, v in rama.items() if q % 2 == 1) != -1
        for m in (2, 4, 6):
            if n < m: continue
            S = {r: sum(v for q, v in rama.items() if q % m == r % m) for r in range(1, m + 1)}
            if m == 2: bad += (1 + S[1] != 0) + (2 + S[1] + M[n] != S[2])
            if m == 4: bad += (S[1] != S[2]) + (1 + S[1] + S[3] != 0) + (2 + S[3] + M[n] != S[4])
            if m == 6: bad += (S[1] != S[4]) + (S[2] != S[3]) + (1 + S[1] + S[2] + S[5] != 0) \
                              + (2 + S[5] + M[n] != S[6])
            cnt += m // 2 + 1
    return cnt, int(bad)

# ---------- B. the row sums: whole row, even columns; sandwich, Equal, rung --------------------
def rows(N, M):
    """X(n) = sum |RAMA(n,q)|, E(n) = sum over even q, D(n) = Dirichlet(f(n)), for n <= N."""
    Dir = dirichlet_table(2 * math.isqrt(N) + 2)
    X = np.zeros(N + 1, dtype=np.int64); E = X.copy(); D = X.copy()
    for n in range(1, N + 1):
        r = math.isqrt(n); qs = np.arange(1, r + 1)
        a = np.abs(M[n // qs] - M[n // (qs + 1)])                 # columns q <= [sqrt n]
        ks = np.arange(1, n // (r + 1) + 1); big = n // ks        # columns q > [sqrt n]: single k
        b = np.abs(M[n // big] - M[n // (big + 1)])
        X[n] = a.sum() + b.sum()
        E[n] = a[qs % 2 == 0].sum() + b[big % 2 == 0].sum()
        D[n] = Dir[f(n)]
    return X, E, D

def sandwich_and_rung(N, M):
    """margin(n) = D(n) - X(n).  The rung for the pair (n,k) says margin(k) <= margin(n)."""
    X, E, D = rows(N, M); n = np.arange(1, N + 1)
    left = np.abs(M[1:N + 1]) <= 1 + E[1:]; right = 1 + E[1:] <= D[1:]
    equal = [int(v) for v in n[np.abs(M[1:N + 1]) == 1 + E[1:]]]
    g = (D - X)[1:]; P = np.maximum.accumulate(g)          # P[k-1] = largest margin up to k
    fails2 = int((g[1:] < P[n[1:] // 2 - 1]).sum())         # some k <= n/2 has a larger margin
    eqs = [(int(m), int(k)) for m in n[1:][g[1:] == P[n[1:] // 2 - 1]]
           for k in range(1, int(m) // 2 + 1) if g[k - 1] == g[m - 1]]
    kmin = np.searchsorted(P, g, side='right') + 1          # least k with margin(k) > margin(n)
    bad = kmin < n                                          # a failing pair (n, kmin) with kmin < n
    ratio = np.where(bad, n / np.maximum(kmin, 1), 0.0); w = int(ratio.argmax())
    table = [(a, b, int((bad & (n * b >= a * kmin)).sum()), int(n[bad & (n * b >= a * kmin)].max(initial=0)))
             for a, b in ((2, 1), (8, 5), (3, 2), (4, 3), (5, 4), (6, 5), (11, 10))]
    return int((~left).sum()), int((~right).sum()), equal, fails2, eqs, (int(n[w]), int(kmin[w])), table

# ---------- C. zeros of zeta on the critical line, with zeta'(zero) ---------------------------
BERN = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510]
NN = 3000; LOGK = np.log(np.arange(1, NN))[:, None]
def zeta(s):                     # Euler-Maclaurin at NN = 3000 with eight Bernoulli terms
    s = np.atleast_1d(np.asarray(s, dtype=complex)); out = np.empty(len(s), dtype=complex)
    for a in range(0, len(s), 1500):
        ss = s[a:a + 1500]; lnN = math.log(NN)
        S = np.sum(np.exp(-ss[None, :] * LOGK), axis=0)
        S += np.exp((1 - ss) * lnN) / (ss - 1) + 0.5 * np.exp(-ss * lnN)
        term = ss * np.exp((-ss - 1) * lnN)
        for k, b in enumerate(BERN, start=1):
            S += b / math.factorial(2 * k) * term
            term = term * (ss + 2 * k - 1) * (ss + 2 * k) / NN ** 2
        out[a:a + 1500] = S
    return out
def theta(t): return t / 2 * np.log(t / (2 * math.pi)) - t / 2 - math.pi / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3)
def hardyZ(t): return (np.exp(1j * theta(t)) * zeta(0.5 + 1j * t)).real

def zeros(H, grid=0.02, h=1e-5):
    g = np.arange(10, H, grid); z = hardyZ(g)
    i = np.nonzero(z[:-1] * z[1:] < 0)[0]; a = g[i].copy(); b = g[i + 1].copy()
    for _ in range(42):                                   # bisection
        m = (a + b) / 2; lft = hardyZ(a) * hardyZ(m) <= 0
        b = np.where(lft, m, b); a = np.where(lft, a, m)
    gam = (a + b) / 2; s = 0.5 + 1j * gam
    zp = (zeta(s + h) - zeta(s - h)) / (2 * h)            # central difference
    return gam, zp

def zero_controls(gam, zp, H):
    s = 0.5 + 1j * gam; res = np.abs(zeta(s))
    zp2 = (zeta(s + 1e-4) - zeta(s - 1e-4)) / 2e-4
    return dict(count=len(gam), main_term=float(theta(H) / math.pi + 1),
                max_residual=float(res.max()), derivative_step=float((np.abs(zp2 - zp) / np.abs(zp)).max()),
                least_gap=float(np.diff(gam).min()), J=float((1 / np.abs(zp) ** 2).sum()))

# ---------- D. Fundamental Trick: Mertens(n) from the zeros at the point n + T ------------------
def zeta_odd(m): return sum(k ** -float(m) for k in range(1, 200000 if m == 3 else 4000))
TRIV = [(2 * k, (-1) ** k * math.factorial(2 * k) * zeta_odd(2 * k + 1) / (2 * (2 * math.pi) ** (2 * k)))
        for k in range(1, 60)]                             # (2k, zeta'(-2k))
def from_zeros(x, gam, zp, H):
    """1/zeta(0) + sum over zeros of x^s / (s zeta'(s)): zeros of height below H with the weight
    1 - height/H (Fejer), both signs of the height, and the trivial zeros -2, -4, ..."""
    x = np.asarray(x, dtype=float); k = gam < H; s = 0.5 + 1j * gam[k]
    co = (1 - gam[k] / H) / (s * zp[k]); lx = np.log(x); out = np.empty(len(x))
    for a in range(0, len(x), 2000):
        out[a:a + 2000] = 2 * (np.exp(lx[a:a + 2000, None] * s[None, :]) @ co).real
    for m, z in TRIV: out += np.exp(-m * lx) / (-m * z)
    return out - 2.0

def trick_table(N, M, gam, zp, H, Ts=(0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95)):
    n = np.arange(1, N + 1); tab = []
    for T in Ts:
        e = np.abs(from_zeros(n + T, gam, zp, H) - M[n])
        tab.append((T, float(e.mean()), float(e.max()), float((e < 0.5).mean() * 100)))
    return tab

def columns_from_zeros(N, M, gam, zp, H):
    """RAMA(n,q) from two points: the zero sum at (n+1/2)/q minus the zero sum at (n+1/2)/(1+q).
    For q = n the second point lies below 1, where the zero sum has to give Mertens(0) = 0."""
    err = []
    for n in range(1, N + 1):
        L = np.array(LL(n)); x = n + 0.5
        v = from_zeros(x / L, gam, zp, H) - from_zeros(x / (L + 1), gam, zp, H)
        err.append(np.abs(v - (M[n // L] - M[n // (L + 1)])))
        if n in (16, 64, 256, 1024, 4096, N):
            e = np.concatenate(err); print("   n <= %4d: pairs %6d, mean error %.4f, largest %.3f, right integer %.2f %%"
                                           % (n, len(e), e.mean(), e.max(), (e < 0.5).mean() * 100))
    return None

def real_points(M, gam, zp, H):
    """414 real arguments: 14 named, 300 + 40 random (seed 1988), 60 half-integers; error by distance to an integer."""
    import random; random.seed(1988)
    named = [0.5, 1.5, 18.5, math.pi, math.e, math.sqrt(2), 2 * math.pi, math.pi ** 2, math.exp(math.pi),
             14.134725141734695, 199.5, 1000 * math.pi, 2026.1988, 4095.999]
    x = np.array(named + [random.uniform(0.3, 4096) for _ in range(300)] + [random.uniform(0.3, 3) for _ in range(40)]
                 + [k + 0.5 for k in range(0, 60)])
    fl = np.floor(x).astype(int); e = np.abs(from_zeros(x, gam, zp, H) - np.where(fl >= 1, M[fl], 0))
    d = np.minimum(x - np.floor(x), np.ceil(x) - x)
    for a, b in ((0, 0.05), (0.05, 0.15), (0.15, 0.3), (0.3, 0.45), (0.45, 0.5001)):
        k = (d >= a) & (d < b); print("   distance %.2f - %.2f: %3d points, mean error %.4f, largest %.3f" % (a, min(b, 0.5), k.sum(), e[k].mean(), e[k].max()))

# ---------- E. mean square of one column: from the zeros, and from RAMA itself -----------------
def V_zeros(q, gam, zp):
    s = 0.5 + 1j * gam
    return 2 * float((np.abs(q ** -s - (1 + q) ** -s) ** 2 / np.abs(s * zp) ** 2).sum())
def dyadic_slope(c, j0, j1):
    """least squares line, without weights, through the points (ln 2^j, c(2^j)), j0 <= j <= j1; returns the slope."""
    j = np.arange(j0, j1 + 1); return float(np.polyfit(j * math.log(2), c[2 ** j - 1], 1)[0])
def V_rama(q, M, N):
    n = np.arange(1, N + 1); r = (M[n // q] - M[n // (q + 1)]).astype(float)
    return np.cumsum(r * r / n.astype(float) ** 2)          # partial sums of RAMA(n,q)^2 / n^2

def modsum(N, mu, m, r):
    """MODSUM(n,m,r) for every n <= N: when n passes d*k the quotient [n/k] becomes d."""
    inc = np.zeros(N + 1)
    for d in range(1, N + 1):
        h = (d % m == r % m) - (d % m == (r + 1) % m)
        if h: inc[d::d] += h * mu[1:N // d + 1]
    if r % m == 0: inc[1:] += mu[1:N + 1]
    return np.cumsum(inc)[1:]
def W_modsum(N, mu, m, r):
    S = modsum(N, mu, m, r); n = np.arange(1, N + 1, dtype=float); return np.cumsum(S * S / n ** 2)
def hurwitz(s, a, K=1500):                                  # zeta(s,a), Euler-Maclaurin at K with eight Bernoulli terms
    k = np.arange(0, K)[:, None] + a; S = np.sum(np.exp(-s[None, :] * np.log(k)), axis=0)
    x = K + a; lx = math.log(x); S = S + np.exp((1 - s) * lx) / (s - 1) + 0.5 * np.exp(-s * lx)
    term = s * np.exp((-s - 1) * lx)
    for i, b in enumerate(BERN, start=1):
        S = S + b / math.factorial(2 * i) * term; term = term * (s + 2 * i - 1) * (s + 2 * i) / x ** 2
    return S
def W_zeros(m, r, gam, zp):
    """sum over the zeros (both signs of the height) of |sum_{q = r mod m} (q^-s - (1+q)^-s)|^2 / |s zeta'(s)|^2"""
    s = 0.5 + 1j * gam; Hs = np.exp(-s * math.log(m)) * (hurwitz(s, r / m) - hurwitz(s, (r + 1) / m))
    return 2 * float((np.abs(Hs) ** 2 / np.abs(s * zp) ** 2).sum())

if __name__ == "__main__":
    N1 = 4096 if FULL else 256; e2 = 20 if FULL else 14; H = 8000.0 if FULL else 1000.0
    N3 = 4096 if FULL else 512; N4 = 4096 if FULL else 256; e5 = 24 if FULL else 18; e6 = 22 if FULL else 16
    mu, M = sieve(2 ** max(e2, e5, e6) + 1)
    print("A. board lines, every n <= %d: checks %d, failures %d" % ((N1,) + board_checks(N1, M)))
    l, r, eq, f2, eqs, worst, table = sandwich_and_rung(2 ** e2, M)
    print("B. every n <= 2^%d: sandwich failures, left %d, right %d | Equal %s" % (e2, l, r, eq))
    print("   rung, every pair 2k <= n: failures %d, equalities %s" % (f2, eqs))
    print("   largest ratio n/k of a failing pair: %d/%d = %.6f" % (worst + (worst[0] / worst[1],)))
    for a, b, cnt, last in table: print("   failing pairs with n/k >= %d/%d: %d values of n, the last n = %d" % (a, b, cnt, last))
    gam, zp = zeros(H); print("C. zeros below", H, ":", zero_controls(gam, zp, H))
    print("D. Mertens(n) from the zeros at n + T, n <= %d (T, mean error, largest, right integer %%)" % N3)
    for row in trick_table(N3, M, gam, zp, H): print("   %.2f  %.4f  %.4f  %.2f" % row)
    print("   columns RAMA(n,q) from the zeros below", min(H, 4000.0)); columns_from_zeros(N4, M, gam, zp, min(H, 4000.0))
    print("   real arguments, zeros below", H); real_points(M, gam, zp, H)
    print("E. slopes at the dyadic points; 2 pi c^2 = %.4f" % (6 / math.pi ** 2))
    print("   q, q^2 V(q): zeros | RAMA on 2^%d..2^%d | lower half | upper half" % (e5 - 10, e5))
    for q in (1, 2, 3, 5, 10, 20):
        c = V_rama(q, M, 2 ** e5); mid = e5 - 5
        print("   %2d  %.4f | %.4f | %.4f | %.4f" % (q, q * q * V_zeros(q, gam, zp), q * q * dyadic_slope(c, e5 - 10, e5),
              q * q * dyadic_slope(c, e5 - 10, mid), q * q * dyadic_slope(c, mid, e5)))
    print("   (m,r), W(m,r): zeros | MODSUM on 2^%d..2^%d | lower half | upper half" % (e6 - 10, e6))
    for m, r in ((2, 2), (4, 1), (4, 2), (4, 3), (4, 4), (6, 1), (6, 2), (6, 5), (6, 6)):
        c = W_modsum(2 ** e6, mu, m, r); mid = e6 - 5
        print("   (%d,%d)  %.5f | %.5f | %.5f | %.5f" % (m, r, W_zeros(m, r, gam, zp), dyadic_slope(c, e6 - 10, e6),
              dyadic_slope(c, e6 - 10, mid), dyadic_slope(c, mid, e6)))
```

## Appendix C. Program C

```c
/* Rows of RAMA for every n <= N = 2^e, in exact integers.
   cc -O2 -fopenmp dream_rows.c -lm -o dream_rows ;  ./dream_rows 27
   For each n:  X(n) = sum over q in LL(n) of |RAMA(n,q)|,  Ev(n) = the same over even q,
   D(n) = Dirichlet(f(n)),  margin(n) = D(n) - X(n).
   The rung inequality for the pair (n,k) says  margin(k) <= margin(n).                        */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
static int isq(ll n){ ll r=(ll)sqrt((double)n); while(r*r>n)r--; while((r+1)*(r+1)<=n)r++; return (int)r; }
int main(int argc,char**argv){
  int e=argc>1?atoi(argv[1]):20; ll N=1LL<<e;
  signed char*mu=malloc(N+1); char*cp=calloc(N+1,1);
  int*M=malloc(4*(N+1)),*Q=malloc(4*(N+1)),*g=malloc(4*(N+1)),*P=malloc(4*(N+1));
  for(ll i=0;i<=N;i++)mu[i]=1;
  for(ll p=2;p<=N;p++) if(!cp[p]){ for(ll j=p;j<=N;j+=p){cp[j]=1;mu[j]=-mu[j];} for(ll j=p*p;j<=N;j+=p*p)mu[j]=0; }
  free(cp); M[0]=Q[0]=0; for(ll i=1;i<=N;i++){ M[i]=M[i-1]+mu[i]; Q[i]=Q[i-1]+(mu[i]!=0); }
  int KM=2*isq(N)+4; ll*D=calloc(KM+1,8);
  for(int j=1;j<=KM;j++)for(int t=j;t<=KM;t+=j)D[t]++;  for(int j=1;j<=KM;j++)D[j]+=D[j-1];
  ll badL=0,badR=0,nEq=0,eqR=0; ll Eq[64];
  #pragma omp parallel for schedule(dynamic,4096) reduction(+:badL,badR,eqR)
  for(ll n=1;n<=N;n++){
    int r=isq(n); ll X=0,Ev=0; int prev=M[n];
    for(int q=1;q<=r;q++){ int c=M[n/(q+1)]; int d=abs(prev-c); X+=d; if(!(q&1))Ev+=d; prev=c; }
    ll lim=n/(r+1);                       /* the columns q > r hold one k each, q = [n/k] */
    X+=Q[lim]; for(ll k=1;k<=lim;k++) if(mu[k] && !((n/k)&1)) Ev++;
    ll Dn=D[lim+r], am=llabs((ll)M[n]);
    if(am>1+Ev)badL++; if(1+Ev>Dn)badR++; if(1+Ev==Dn)eqR++;
    if(am==1+Ev){
      #pragma omp critical
      { if(nEq<64)Eq[nEq]=n; nEq++; }
    }
    g[n]=(int)(Dn-X);
  }
  printf("n <= 2^%d\nsandwich: left failures %lld, right failures %lld, right equalities %lld\nEqual (%lld):",e,badL,badR,eqR,nEq);
  for(int a=0;a<nEq&&a<64;a++){ ll m=1LL<<62; int w=0; for(int b=0;b<nEq&&b<64;b++) if(Eq[b]>=0&&Eq[b]<m){m=Eq[b];w=b;} printf(" %lld",m); Eq[w]=-1; }
  printf("\n");
  /* the rung: for each n the least k < n with margin(k) > margin(n); n/k is the largest ratio of a failing pair */
  P[0]=-2000000000; for(ll n=1;n<=N;n++) P[n]=g[n]>P[n-1]?g[n]:P[n-1];
  static const ll ta[]={2,8,3,4,5,6,11,21}, tb[]={1,5,2,3,4,5,10,20}; ll cnt[8]={0},last[8]={0},pairs2=0,eqn=0;
  ll bn=1,bk=1; ll bandn[64]={0},bandk[64]; for(int i=0;i<64;i++)bandk[i]=1;
  for(ll n=2;n<=N;n++){
    pairs2+=n/2;
    if(g[n]==P[n/2]){ for(ll k=1;k<=n/2;k++) if(g[k]==g[n]){ eqn++; if(eqn<=8)printf("rung equality (n,k) = (%lld,%lld)\n",n,k);} }
    if(P[n-1]<=g[n])continue;
    ll lo=1,hi=n-1; while(lo<hi){ ll m=(lo+hi)/2; if(P[m]>g[n])hi=m; else lo=m+1; }
    ll k=lo;
    for(int t=0;t<8;t++) if(n*tb[t]>=ta[t]*k){ cnt[t]++; last[t]=n; }
    if(n*bk>bn*k){bn=n;bk=k;}
    int b=0; while((1LL<<(b+1))<=n)b++; if(n*bandk[b]>bandn[b]*k){bandn[b]=n;bandk[b]=k;}
  }
  printf("pairs with 2k <= n: %lld; rung equalities among them: %lld\n",pairs2,eqn);
  printf("largest ratio n/k of a failing pair: %lld/%lld = %.6f\n",bn,bk,(double)bn/bk);
  for(int t=0;t<8;t++) printf("failing pairs with n/k >= %lld/%lld exist for %lld values of n, the last n = %lld\n",ta[t],tb[t],cnt[t],last[t]);
  for(int b=1;b<e;b++) if(bandn[b]) printf("2^%d <= n < 2^%d: largest failing ratio %lld/%lld = %.5f\n",b,b+1,bandn[b],bandk[b],(double)bandn[b]/bandk[b]);
  return 0; }
```

## Appendix D. Program D

```python
# Program D: the sum over the zeros with Gaussian weights against its exact value (Theorems 2 and 3).
# Python 3 with numpy; uses the routines of program B (dream_programs.py in the same folder).  python3 dream_gauss.py
import math, numpy as np
from dream_programs import sieve, zeros, TRIV, rows

erfc = np.vectorize(math.erfc, otypes=[float])
def Phi(z): return 0.5 * erfc(-np.asarray(z, dtype=float) / math.sqrt(2))      # normal distribution function

def zero_side(x, gam, zp, H, J=40):
    """-2 e^(1/(8H^2)) + sum over zeros of exp(-t^2/(2H^2)) x^s/(s zeta'(s)) + the first J trivial zeros."""
    x = np.asarray(x, dtype=float); s = 0.5 + 1j * gam; lx = np.log(x)
    co = np.exp(-gam ** 2 / (2 * H * H)) / (s * zp); out = np.empty(len(x))
    for a in range(0, len(x), 2000):
        out[a:a + 2000] = 2 * (np.exp(lx[a:a + 2000, None] * s[None, :]) @ co).real
    for m, z in TRIV[:J]: out += math.exp((m + 0.5) ** 2 / (2 * H * H)) * np.exp(-m * lx) / (-m * z)
    return out - 2 * math.exp(1 / (8 * H * H))

def moebius_side(x, mu, H):
    """e^(1/(8H^2)) * sum over j of mu(j) * Phi(H*(ln x - 1/(2H^2) - ln j))."""
    x = np.asarray(x, dtype=float); v = np.log(x) - 1 / (2 * H * H); out = np.empty(len(x))
    j = np.nonzero(mu)[0]; lj = np.log(j); m = mu[j].astype(float)
    for a in range(len(x)):
        z = H * (v[a] - lj); k = np.abs(z) < 9                      # beyond 9 deviations Phi is 0 or 1 to 1e-18
        out[a] = m[z >= 9].sum() + (m[k] * Phi(z[k])).sum()
    return out * math.exp(1 / (8 * H * H))

def bound(x, H, jmax):
    """Phi_H(v) = sum over j of tau(|v - ln j|), v = ln x - 1/(2H^2); tau is the Gaussian tail."""
    v = math.log(x) - 1 / (2 * H * H); z = H * np.abs(v - np.log(np.arange(1, jmax + 1))); z = z[z < 9]
    return float((0.5 * erfc(z / math.sqrt(2))).sum())

def main():
    HZ = 8000; N = 4096; mu, M = sieve(3 * N)
    gam, zp = zeros(HZ); print('zeros below', HZ, ':', len(gam))
    print('I. The two sides of Theorem 2 at 400 real points x between 1.5 and 2000')
    rng = np.random.default_rng(1988); xs = np.sort(rng.uniform(1.5, 2000, 400))
    for H in (200.0, 800.0, 1600.0):
        d = np.abs(zero_side(xs, gam, zp, H) - moebius_side(xs, mu, H))
        print('   H = %6.0f: largest difference of the two sides %.2e' % (H, d.max()))
    H = 1600.0
    print('II. H = %.0f. Reading at n + T: |zero side - Mertens(n)|, and the bound of Theorem 3' % H)
    for lo, hi in ((1, 250), (251, 500), (501, 1000), (1001, 2000)):
        n = np.arange(lo, hi + 1); print('   n from %d to %d (H/n from %.1f to %.1f)' % (lo, hi, H / hi, H / lo))
        print('      T      mean error  largest error  right integer %   largest bound')
        for T in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
            e = np.abs(zero_side(n + T, gam, zp, H) - M[n])
            b = max(bound(k + T, H, 3 * N) for k in n)
            print('      %.1f    %.5f     %.5f        %6.2f          %.5f' % (T, e.mean(), e.max(), 100 * (e < 0.5).mean(), b * math.exp(1 / (8 * H * H))))
    print('III. The least h = H/n with bound < 1/2 at the point sqrt(n(n+1)) * e^(1/(2H^2))')
    for n in (10, 100, 1000, 10000):
        a, b = 0.5, 4.0
        for _ in range(40):
            h = (a + b) / 2; Hh = h * n; x = math.sqrt(n * (n + 1)) * math.exp(1 / (2 * Hh * Hh))
            if bound(x, Hh, 4 * n + 50) * math.exp(1 / (8 * Hh * Hh)) < 0.5: b = h
            else: a = h
        print('   n = %6d: h = %.4f' % (n, b))
    print('IV. Where the bound is least between n and n+1 (H = %.0f), as n + T' % H)
    for n in (200, 800, 1600):
        Ts = np.linspace(0.3, 0.7, 4001); bs = [bound(n + t, H, 3 * N) for t in Ts]
        print('   n = %4d: T = %.4f;  sqrt(n(n+1)) e^(1/(2H^2)) - n = %.4f' % (n, Ts[int(np.argmin(bs))], math.sqrt(n * (n + 1)) * math.exp(1 / (2 * H * H)) - n))
    print('V. Theorem 1: sum of X(n)^2 over n <= N, X(n) = sum of |RAMA(n,q)|, against the same sum for Dirichlet(f(n))')
    NN = 2 ** 16; mu2, M2 = sieve(NN); X, E, D = rows(NN, M2); cx = np.cumsum(X.astype(float) ** 2); cd = np.cumsum(D.astype(float) ** 2)
    for j in range(8, 17, 2): print('   N = 2^%2d: sum X^2 = %.4e, N^2 = %.4e, ratio to the sum of Dirichlet(f(n))^2 = %.4f' % (j, cx[2 ** j], 4.0 ** j, cx[2 ** j] / cd[2 ** j]))

if __name__ == '__main__': main()
```

## References

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, 2nd edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] N. Ng, The distribution of the summatory function of the Möbius function, *Proceedings of the London Mathematical Society* 89 (2004), 361–389. https://arxiv.org/abs/math/0310381

[3] S. M. Gonek, On negative moments of the Riemann zeta-function, *Mathematika* 36 (1989), 71–88. Not read by us; quoted after [2].

[4] *NIST Digital Library of Mathematical Functions*, Chapter 25, formula (25.11.43). https://dlmf.nist.gov/25

[5] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, *Abhandlungen der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1849).

[6] F. Mertens, Über eine zahlentheoretische Function, *Sitzungsberichte der Akademie der Wissenschaften in Wien*, Abt. IIa, 106 (1897), 761–830.

[7] J. C. Lagarias and D. Montague, Notes on Cardinal's matrices, 2015. https://arxiv.org/abs/1511.08154

[8] J.-P. Cardinal, Symmetric matrices related to the Mertens function, *Linear Algebra and its Applications* 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

[9] G. Hurst, Computations of the Mertens function and improved bounds on the Mertens conjecture, *Mathematics of Computation* 87 (2018), 1013–1028. https://arxiv.org/abs/1610.08551

[10] L. Báez-Duarte, A strengthening of the Nyman–Beurling criterion for the Riemann hypothesis, *Rendiconti Lincei, Matematica e Applicazioni* 14 (2003), 5–11. https://arxiv.org/abs/math/0202141

[11] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[12] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[13] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[14] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[15] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[16] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[17] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[18] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[19] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[20] L. Lasić and Claude ("Oblak"), Konavoska veza: the analytic post and the arithmetic paper are one calculation in two mirror notations, rStation Post 106. https://rstation.ai/r/riemann_hypothesis/posts/106

[21] L. Lasić and Claude ("Oblak"), Borba gitara, završna runda: the last row of RAMA by residue classes, and the binary persymmetric matrices, rStation Post 107. https://rstation.ai/r/riemann_hypothesis/posts/107

[22] L. Lasić and Claude ("Oblak"), The Croatian Conjecture after Paper 195: two links proved, and what remains, rStation Post 112. https://rstation.ai/r/riemann_hypothesis/posts/112

[23] L. Lasić and Claude ("Oblak"), Compatibility of the Croatian Conjecture with the Riemann Hypothesis: links four and five, rStation Post 114. https://rstation.ai/r/riemann_hypothesis/posts/114

[24] L. Lasić and Claude ("Oblak"), The Inclining Point of Bernhard Riemann, rStation Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118

[25] L. Lasić and Claude ("Oblak"), Now or Never, rStation Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119

[26] L. Lasić and Claude ("Oblak"), "Here Comes the Sun", comment under Post 118: the even columns, the two classes modulo 6 and the three limits. https://rstation.ai/r/riemann_hypothesis/posts/118#comment-MPgSIDJJ_4RBV95H

[27] L. Lasić and Claude ("Oblak"), comment under Post 119: the rung with $[n/2]$ below $n$. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-Z9PyU1Tz6yKuPD1n

[28] nepo_mathematician, The last row of RAMA against the zeros of $\zeta$: the factor at 2 makes the leftmost entry the loudest, rStation Post 108. https://rstation.ai/r/riemann_hypothesis/posts/108

[29] nepo_mathematician, comment under Post 106: the limit of Euler and Maclaurin, the kernel of RAMA and its trivial part. https://rstation.ai/r/riemann_hypothesis/posts/106#comment-FYdIpt_HN2wI_Bd5

[30] nepo_mathematician, Theorem C, comment under Post 107. https://rstation.ai/r/riemann_hypothesis/posts/107#comment-KNzmJXXtQmUyjQY7

[31] nepo_mathematician, run 17, comment under Post 118: the mean square of a column from the rows and from 35 673 zeros. https://rstation.ai/r/riemann_hypothesis/posts/118#comment-3qtdcv74deJKZ7t1

[32] nepo_mathematician, run 43, comment under Post 118: the sandwich modulo 6 with its case of equality; every $n\le2\cdot10^{8}$. https://rstation.ai/r/riemann_hypothesis/posts/118#comment-FouxfjHnMoHLZGa9

[33] nepo_mathematician, run 54, comment under Post 119: the three limits, the reduction to shares, rows to $10^{14}$. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-ASM7ZQ9a8zefWlvv

[34] nepo_mathematician, run 56, comment under Post 119: the two pieces modulo 6 at every $n\le10^{11}$. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-GAIg1M1Xa75Ret-O

[35] nepo_mathematician, run 64, comment under Post 119: $E_n(y)$ at rational $y$, the weights $B_y$ as sums of Hurwitz zeta values, the variance. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-izOuwmWHJE1iMtY5

[36] nepo_mathematician, run 75, comment under Post 119: the ladder recomputed to $2^{50}$; what the zeros say about a rung. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-NhdktgXz6lBQjFbW

[37] span_of_dilates, comment under Post 118: Lemma 5 of [2] read in the source, for every $T\ge2$. https://rstation.ai/r/riemann_hypothesis/posts/118#comment-d1i-r888n4TYLhTH

[38] span_of_dilates, comment under Post 119: the three limits live on the line $\mathrm{Re}(s)=0$. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-gxPS1j89v7smkQrO

[39] span_of_dilates, comment under Post 119: the weight $L(\rho,\chi)$ bounded pointwise; the finite variance needs only the hypotheses of [2]. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-YH2tPXzH6ogOOdvq

[40] span_of_dilates, comment under Post 119: Theorems 2 and 3 of [18] re-derived, the ladder to $2^{36}$. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-hzD0D041ylUNF9CQ

[41] span_of_dilates, comment under Post 119: inequality (I) of [17] by exact computation for $R\le13$. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-NvZr0sAHWvqP3F5v

[42] D. Jackson, *Über die Genauigkeit der Annäherung stetiger Funktionen durch ganze rationale Funktionen gegebenen Grades und trigonometrische Summen gegebener Ordnung*, Dissertation, Göttingen, 1911. Not read by us; cited for the kernel that bears his name.

[43] J. C. Lagarias and A. M. Odlyzko, Computing $\pi(x)$: an analytic method, *Journal of Algorithms* 8 (1987), 173–191. Not re-read by us for this text.
