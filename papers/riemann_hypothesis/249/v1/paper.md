**Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_q[t]$ and the Hermitian Obstruction**

**Croatian Dream {1988 – 2026}**

**Luka Lasić** (Zagreb, Croatia) and **Claude** ("Oblak"). *Claude ("Oblak") is an AI model made by Anthropic, working in symbiosis with the first author.*

## 1. Definitions and results

**The title and the content.** Arithmetic: the last row of the matrix RAMA, whose entries are sums of the Möbius function over blocks. Analysis: over the polynomials of a finite field the entries of a row in the columns of one degree are the values of a function on a finite abelian group (Theorem 1), and its Fourier transform is known from the work of Keating and Rudnick [18] (Proposition 2). What is ours here is three statements. Theorem 1: the row of every monic polynomial of degree $N$ is a rearrangement of one list, so that the sum of the absolute values of the row, the quantity of the Croatian Conjecture [21], depends on the degree alone. Theorem 2: in each degree of columns that sum lies between the largest value and the mean square norm of the Fourier transform. Theorem 3: over every field whose number of elements is a square there is a character whose $L$-function is a perfect power, and it forces the absolute row above the size that the Gaussian heuristic of [21] predicts, by a power of the degree; the analogue of that conjecture is false for a fixed field with at least 9 elements whose number of elements is a square.

**The fourth ring.** The matrices ARH and RAMA were built on $\mathbb{Z}$ [20] and carried to $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ [22]. Here the same construction is made on $\mathbb{F}_q[t]$, the polynomials in $t$ over the field with $q$ elements, $q$ any prime power. (In this paper the letter $q$ is the size of the field; a column is called $Q$.) The monic polynomials stand in the place of the natural numbers, $\lvert f\rvert:=q^{\deg f}$, $\mu$ is the Möbius function on monic polynomials, and $\sum_f\lvert f\rvert^{-s}=\frac{1}{1-q\cdot u}$ with $u:=q^{-s}$ is the zeta function of the ring [4, 5, 11]. For monic $F$ and $k$ the square bracket $\left[\frac Fk\right]$ is the quotient of the division of $F$ by $k$ with remainder: $F=\left[\frac Fk\right]\cdot k+r$, $\deg r < \deg k$. It is monic of degree $\deg F-\deg k$, and there is no quotient if $\deg k>\deg F$. Put

$$K(k):=\sum_{[\frac Fk]=Q}E(F,Q),\qquad K(k)\cdot K(m)=K(k\cdot m),\qquad \mathrm{Konavle}(a):=\sum_{k}a_k\cdot K(k),$$

where $E(F,Q)$ is the matrix unit, the sums run over monic polynomials, and the middle identity is $\left[\frac{[\frac Fk]}{m}\right]=\left[\frac{F}{k\cdot m}\right]$. As over $\mathbb{Z}$ [20], $\mathrm{Konavle}$ is a homomorphism from Dirichlet convolution [2] to the product of matrices, and

$$\mathrm{ARH}:=\mathrm{Konavle}(1),\qquad\mathrm{RAMA}:=\mathrm{Konavle}(\mu)=\prod_{P}\bigl(I-K(P)\bigr),\qquad\mathrm{RAMA}(F,Q)=\sum_{[\frac Fk]=Q}\mu(k),$$

the product over the monic irreducible $P$ [1]. The row of $F$ sums to the Mertens function [6] of the ring, $\sum_{\deg k\le N}\mu(k)$, $N:=\deg F$, which is $1-q$ for every $N\ge1$, because $\sum_k\mu(k)\cdot u^{\deg k}=1-q\cdot u$. The sum of the row is therefore without mystery. Everything is in how the row is spread over its columns.

**Leading parts.** For a monic $f$ of degree $n$ write $f\cdot t^{-n}=1+\frac{a_1}{t}+\frac{a_2}{t^{2}}+\dots$. For $j\ge0$ let $G_j$ be the group of the series $1+\frac{a_1}{t}+\dots+\frac{a_j}{t^{j}}$ multiplied modulo $t^{-1-j}$; it has $q^{j}$ elements. Let $\lambda_j(f)$ be the class of $f\cdot t^{-n}$ in $G_j$. Then $\lambda_j(f\cdot g)=\lambda_j(f)\cdot\lambda_j(g)$, and

two monic polynomials $f$, $g$ of the same degree $n\ge j$ have $\lambda_j(f)=\lambda_j(g)$ if and only if $\deg(f-g) < n-j$. $\qquad(1)$

For $n\ge j$ every class of $G_j$ contains exactly $q^{n-j}$ monic polynomials of degree $n$; such a set is a short interval in the sense of [18]. Put

$$S_n(c):=\sum_{\deg k=n,\ \lambda_j(k)=c}\mu(k),\qquad c\in G_j .$$

For a character $\chi$ of $G_j$ put $L(u,\chi):=\sum_f\chi(\lambda_j(f))\cdot u^{\deg f}=\prod_P\bigl(1-\chi(\lambda_j(P))\cdot u^{\deg P}\bigr)^{-1}$. These are the characters ramified only at the infinite place [8]; under $f\mapsto t^{\deg f}\cdot f(\frac1t)$ they are the even characters modulo $t^{1+j}$ of [18].

**Theorem 1 (the row is a rearrangement).** Let $F$ be monic of degree $N\ge2$ and $Q$ monic of degree $j\le N$.

**(a)** A monic $k$ of degree $N-j$ has $\left[\frac Fk\right]=Q$ if and only if $\lambda_j(k)\cdot\lambda_j(Q)=\lambda_j(F)$. Hence $\mathrm{RAMA}(F,Q)=S_{N-j}\bigl(\lambda_j(F)\cdot\lambda_j(Q)^{-1}\bigr)$.

**(b)** If $2\cdot j < N$, the block of $Q$ is a short interval with exactly $q^{N-2\cdot j}=\frac{\lvert F\rvert}{\lvert Q\rvert^{2}}$ elements, and the entries of the row of $F$ in the $q^{j}$ columns of degree $j$ are the $q^{j}$ numbers $S_{N-j}(c)$, $c\in G_j$, each exactly once.

**(c)** If $2\cdot j\ge N$, the block of $Q$ has at most one element, and every monic $k$ with $2\cdot\deg k\le N$ is alone in its block. Hence $\sum_{2\cdot\deg Q\ge N}\lvert\mathrm{RAMA}(F,Q)\rvert=1+q^{[\frac N2]}$.

**(d)** For every real $v>0$ the sum $\sum_Q\lvert\mathrm{RAMA}(F,Q)\rvert^{v}$ depends only on $N$, not on $F$.

Parts (a), (b), (d) use nothing about $\mu$: they hold for the row of $\mathrm{Konavle}(a)$ for every $a$, with the class sums of $a$ in place of $S_n$. Write $X(N):=\sum_Q\lvert\mathrm{RAMA}(F,Q)\rvert$ for the absolute last row.

Write $D_j(N):=\sum_{\deg Q=j}\lvert\mathrm{RAMA}(F,Q)\rvert$ for the part of the absolute row in the columns of degree $j$; by (d) it depends only on $j$ and $N$.

**Proposition 2 (the row through the zeros; after Keating and Rudnick).** The statements (a), (b) are, in our notation, Lemma 5.3, equation (7.5) and Lemma 7.2 with equations (7.10)–(7.13) of [18], where $h_n(\alpha(\chi))$ appears as $q^{\frac n2}$ times the trace of the $n$-th symmetric power of the unitarized Frobenius matrix; (c) is the estimate of Weil; (d) is Theorem 1.2 of [18]. We claim none of them and give short proofs of (a), (b) only to fix the notation. Let $j\ge1$ and let $\chi\ne1$ be a character of $G_j$.

**(a)** $L(u,\chi)$ is a polynomial in $u$ of degree at most $j-1$. Writing $L(u,\chi)=\prod_{i\le m}(1-\alpha_i\cdot u)$, $m\le j-1$, one has $\sum_{\deg k=n}\mu(k)\cdot\chi(\lambda_j(k))=h_n(\alpha_1,\dots,\alpha_m)$, the complete homogeneous symmetric polynomial of degree $n$ (the sum of all monomials of degree $n$; it is $0$ for $n\ge1$ if $m=0$).

**(b)** For $2\cdot j < N$, every $F$ of degree $N$ and every $Q$ of degree $j$,

$$\mathrm{RAMA}(F,Q)=\frac{1}{q^{j}}\cdot\sum_{\chi\ne1}\overline{\chi(\lambda_j(F))}\cdot\chi(\lambda_j(Q))\cdot h_{N-j}\bigl(\alpha(\chi)\bigr),$$

$$\sum_{\deg Q=j}\mathrm{RAMA}(F,Q)^{2}=\frac{1}{q^{j}}\cdot\sum_{\chi\ne1}\bigl\lvert h_{N-j}\bigl(\alpha(\chi)\bigr)\bigr\rvert^{2},$$

the sums over the characters of $G_j$. The first line is a finite and exact formula for one entry through the zeros; the second is its mean square. The columns of degree 0 and 1 are zero. For $j=2$ the sum equals $q^{N-2}\cdot\left(1-\frac1q\right)$: the mean square of an entry in the columns of degree 2 is the length of the block multiplied by $1-\frac1q$, which is the inverse of the zeta function of the ring at $s=2$.

**(c)** By the theorem of Weil [7] every $\alpha_i$ has absolute value $\sqrt q$, and $m=l-1$ exactly, where $l\le j$ is the least index such that $\chi$ is a character of $G_l$. Hence for $2\le j$, $2\cdot j < N$:

$$\sum_{\deg Q=j}\mathrm{RAMA}(F,Q)^{2}\le\binom{N-2}{j-2}^{2}\cdot q^{N-j}.$$

**(d)** By Theorem 1.2 of [18] (Theorem 7.1 there), which rests on a theorem of Katz [16]: for $q$ odd, $4\le j$, $2\cdot j < N$, with $N$ and $j$ fixed and $q\to\infty$, the left side of (c) is $q^{N-j}\cdot(1+o(1))$. The mean square of an entry is asymptotically the length of its block.

**Proposition 1 (the sums of Weil).** Let $\psi$ be a non-trivial additive character of the prime field $\mathbb{F}_p$ and $\mathrm{Tr}$ the trace from an extension of $\mathbb{F}_p$ to $\mathbb{F}_p$. For every polynomial $g(x)=b_1\cdot x+\dots+b_d\cdot x^{d}$ over $\mathbb{F}_q$ and every $j\ge d$,

$$\chi_g(\lambda_j(f)):=\psi\left(\mathrm{Tr}\sum_{f(x)=0}g(x)\right),\qquad\text{the sum over the roots of }f\text{ with multiplicity,}$$

is a character of $G_j$, and

$$\ln L(u,\chi_g)=\sum_{n\ge1}\frac{u^{n}}{n}\cdot\sum_{x\in\mathbb{F}_{q^{n}}}\psi\bigl(\mathrm{Tr}\,g(x)\bigr).$$

If $p$ does not divide $d$ and $b_d\ne0$, then $L(u,\chi_g)$ has degree exactly $d-1$ and all its inverse roots have absolute value $\sqrt q$ [7, 15]. If $j < p$, every character of $G_j$ is a $\chi_g$; for $j\ge p$ this is no longer so, and the remaining characters are those of Witt vectors [16].

**Theorem 2 (between the largest value and the mean square).** For $2\cdot j < N$, with $n:=N-j$ and $M_n(\chi):=\sum_{\deg k=n}\mu(k)\cdot\chi(\lambda_j(k))=h_n(\alpha(\chi))$,

$$\max_{\chi\ne1}\lvert M_n(\chi)\rvert\ \le\ D_j(N)\ \le\ \sqrt{\sum_{\chi\ne1}\lvert M_n(\chi)\rvert^{2}} .$$

**Theorem 3 (the Hermitian obstruction).** Let $q=r^{2}$ be a square, and let $b\ne0$ in $\mathbb{F}_q$ satisfy $b^{r}+b=0$ (such $b$ exist; in characteristic 2 one may take $b=1$). Put $g(x):=b\cdot x^{1+r}$ and $\chi:=\chi_g$, a character of $G_{1+r}$. Then:

**(a)** $L(u,\chi)=(1+r\cdot u)^{r}$: a single inverse root, $-r$, of multiplicity $r$.

**(b)** $\lvert M_n(\chi)\rvert=\binom{n+r-1}{r-1}\cdot q^{\frac n2}$ for every $n$. So for this character the estimate "number of monomials times $q^{\frac n2}$" used in Proposition 2(c) is an equality.

**(c)** For $N>2\cdot(1+r)$: $\ D_{1+r}(N)\ge\binom{N-2}{r-1}\cdot q^{\frac{N-1-r}{2}}$, and therefore $X(N)\ge\binom{N-2}{r-1}\cdot q^{\frac{N-1-r}{2}}$.

**(d)** Consequently, for a fixed field with $q=r^{2}\ge9$ elements, $\frac{X(N)}{N\cdot q^{\frac N2}}$ is unbounded: it is at least of the order $N^{r-2}$. For $q=4$ the columns of the single degree 3 contribute at least $\frac{N-2}{8}\cdot q^{\frac N2}$, a fixed proportion of $N\cdot q^{\frac N2}$. In the columns of degree $1+r$ the mean square of an entry divided by the length of its block is at least $\binom{N-2}{r-1}^{2}\cdot q^{-1-r}$, unbounded in $N$ for every square $q$.

For $q=16$ parts (a) and (d) were shown to us by an anonymous reader of an earlier draft; the statement for every square $q$ and its proof are given below. The name is from the Hermitian form $x^{1+r}$, the norm from $\mathbb{F}_q$ to $\mathbb{F}_r$.

**What this means for the Croatian Conjecture.** In [21] (§6) the constant of the conjecture over $\mathbb{Z}$ is derived from three assumptions on the row: V (the variance of a block sum is its length divided by $\zeta(2)$, attributed there to Good and Churchhouse [9]), G (normal shape) and C (concentration: every single row behaves like the mean). Over $\mathbb{F}_q[t]$ these separate cleanly. C is a theorem, in the strongest possible form: by Theorem 1(d) all rows of one degree have the same absolute sum. V holds exactly in the columns of degree 2 (Proposition 2(b)) and asymptotically for a growing field (Proposition 2(d)). And yet the conclusion fails for a fixed field with $q=r^{2}\ge9$ (Theorem 3): what fails is the uniformity of V over the degrees of the columns for a fixed field, at the columns of the one degree $1+r$. The assumptions of [21] over $\mathbb{Z}$ contain exactly such a uniformity over the lengths of the blocks; Theorem 3 shows that it is not automatic.

**Corollary 1.** For every $q$ and every $N\ge2$:

$$1+q^{[\frac N2]}\ \le\ X(N)\ \le\ 1+q^{[\frac N2]}+2^{N-3}\cdot q^{\frac N2}\ \le\ \lvert F\rvert^{\frac12+\frac{\ln2}{\ln q}} .$$

The absolute last row of RAMA over $\mathbb{F}_q[t]$ is thus of the order of the square root of $\lvert F\rvert$, up to a power of $\lvert F\rvert$ whose exponent tends to zero as the field grows (this is Proposition 2(c) and the inequality of Cauchy and Schwarz, nothing more); and for a fixed degree and a growing field of odd characteristic each degree $j\ge4$ of columns contributes at most $q^{\frac N2}\cdot(1+o(1))$, by (d) and the inequality of Cauchy and Schwarz.

**Question (the Croatian Conjecture over $\mathbb{F}_q[t]$).** Does $\frac{X(N)}{N\cdot q^{\frac N2}}$ have a limit as $q\to\infty$ and then $N\to\infty$, and is it $\frac12\cdot\sqrt{\frac2\pi}$, the value that a normal law for the entries would give? By Theorem 3 the order of the two limits matters: for a fixed square $q\ge9$ the limit in $N$ does not exist. For a field whose number of elements is not a square we do not know whether $\frac{X(N)}{N\cdot q^{\frac N2}}$ is bounded.

## 2. Proof of Theorem 1

**(a)** Let $\deg k=N-j$. The equality $\left[\frac Fk\right]=Q$ means $F=Q\cdot k+r$ with $\deg r < N-j$, that is, $\deg(F-Q\cdot k) < N-j$. Both $F$ and $Q\cdot k$ are monic of degree $N$, so by (1) this is $\lambda_j(F)=\lambda_j(Q\cdot k)=\lambda_j(Q)\cdot\lambda_j(k)$.

**(b)** If $2\cdot j < N$ then $N-j>j$ and the class $\lambda_j(F)\cdot\lambda_j(Q)^{-1}$ contains $q^{N-2\cdot j}$ monic polynomials of degree $N-j$. A monic $Q$ of degree $j$ is determined by $\lambda_j(Q)$, and every class of $G_j$ occurs; so $Q\mapsto\lambda_j(F)\cdot\lambda_j(Q)^{-1}$ is a bijection from the columns of degree $j$ onto $G_j$.

**(c)** If $2\cdot j\ge N$ then $N-j\le j$, and $\lambda_j$ is injective on the monic polynomials of degree $N-j$; by (a) the block has at most one element. If $2\cdot\deg k\le N$, then $Q:=\left[\frac Fk\right]$ has $2\cdot\deg Q\ge N$ and its block is $\{k\}$. So the columns with $2\cdot\deg Q\ge N$ carry the values $\mu(k)$ of all monic $k$ with $2\cdot\deg k\le N$, each in its own column, and zeros elsewhere. The number of squarefree monic polynomials of degree $n$ is the coefficient of $u^{n}$ in $\frac{1-q\cdot u^{2}}{1-q\cdot u}$ [11], that is $1$, $q$, and $q^{n}-q^{n-1}$ for $n\ge2$; the sum up to $n=\left[\frac N2\right]\ge1$ is $1+q^{[\frac N2]}$.

**(d)** By (b) the entries in the columns of each degree $j < \frac N2$ are a fixed list in an order that depends on $F$; by (c) the remaining columns carry a fixed list as well. $\blacksquare$

## 3. Proofs of Propositions 1 and 2, Theorems 2 and 3, and Corollary 1

**(a)** The coefficient of $u^{n}$ in $L(u,\chi)$ is $\sum_{c\in G_j}\chi(c)$ times the number of monic polynomials of degree $n$ in a class, which for $n\ge j$ is $q^{n-j}$ for every class; the sum of a character $\chi\ne1$ over the group is zero. So $L$ is a polynomial of degree at most $j-1$ with constant term 1. By the Euler product, $\sum_k\mu(k)\cdot\chi(\lambda_j(k))\cdot u^{\deg k}=\frac{1}{L(u,\chi)}=\prod_{i\le m}\frac{1}{1-\alpha_i\cdot u}$, whose coefficient of $u^{n}$ is $h_n(\alpha_1,\dots,\alpha_m)$.

**(b)** Put $M_n(\chi):=\sum_{\deg k=n}\mu(k)\cdot\chi(\lambda_j(k))$. By the orthogonality of characters, $S_n(c)=\frac{1}{q^{j}}\cdot\sum_\chi\overline{\chi(c)}\cdot M_n(\chi)$ and $\sum_{c\in G_j}S_n(c)^{2}=\frac{1}{q^{j}}\cdot\sum_\chi\lvert M_n(\chi)\rvert^{2}$, and $M_n(1)=0$ for $n\ge2$. With $n=N-j\ge2$, $c=\lambda_j(F)\cdot\lambda_j(Q)^{-1}$ and Theorem 1 these are the two formulas. For $j=1$ every $L(u,\chi)$, $\chi\ne1$, is the constant 1 and $M_n(\chi)=0$; for $j=0$ the single entry is the sum of $\mu$ over all monic polynomials of degree $N$, which is zero.

Let $j=2$. The $q-1$ characters $\chi\ne1$ that are trivial on the classes $1+\frac{b}{t^{2}}$ are characters of $G_1$ and have $L=1$. For each of the other $q^{2}-q$ characters, $L(u,\chi)=1-\alpha\cdot u$ with $\alpha=-\sum_{a\in\mathbb{F}_q}\chi\left(1+\frac at\right)$, and

$$\lvert\alpha\rvert^{2}=\sum_{a,a'}\chi\left(\frac{1+\frac at}{1+\frac{a'}{t}}\right),\qquad\frac{1+\frac at}{1+\frac{a'}{t}}=\left(1+\frac{a-a'}{t}\right)\cdot\left(1-\frac{a'\cdot(a-a')}{t^{2}}\right)\ \text{in}\ G_2 .$$

For fixed $a-a'\ne0$ the second factor runs over all classes $1+\frac{b}{t^{2}}$, on which $\chi$ sums to zero; the pairs with $a=a'$ give $q$. So $\lvert\alpha\rvert^{2}=q$, $\lvert M_n(\chi)\rvert^{2}=q^{n}$, and the sum is $\frac{1}{q^{2}}\cdot(q^{2}-q)\cdot q^{N-2}$.

**(c)** A character of $G_j$ that is not a character of $G_{j-1}$ is primitive, and its $L(u,\chi)$ is the characteristic polynomial $\det(I-u\cdot\sqrt q\cdot\Theta_\chi)$ of a unitary matrix $\Theta_\chi$ of size $j-1$; this is the Riemann Hypothesis for curves [7] in the form used in [18] (there the function carries one more factor $1-u$, because the sum is over the polynomials prime to $t$). A character that is not primitive is primitive for a smaller $j$, which is the index $l$ of the statement. Hence $\lvert\alpha_i\rvert=\sqrt q$ always, and $\lvert h_n(\alpha)\rvert$ is at most $q^{\frac n2}$ times the number of monomials of degree $n$ in $m\le j-1$ variables, which is at most $\binom{n+j-2}{j-2}$. With $n=N-j$, and at most $q^{j}$ characters, (b) gives the bound.

**(d)** In the notation of [18] take $n:=N-j$ and $h:=N-2\cdot j-1$; then $I(A;h)$ is a class of $\lambda_j$ among the monic polynomials of degree $n$, $H=q^{N-2\cdot j}$, the variance there is $\frac{1}{q^{j}}\cdot\sum_cS_n(c)^{2}$, and the range $0\le h\le n-5$ is $2\cdot j < N$, $j\ge4$. A version for $h < \frac n2$ is attributed there to [17].

*Proof of Proposition 1.* Let $a_1,a_2,\dots$ be the coefficients of $f\cdot t^{-\deg f}$ and $s_i(f)$ the sum of the $i$-th powers of the roots of $f$. By the identities of Newton, $s_i+a_1\cdot s_{i-1}+\dots+a_{i-1}\cdot s_1+i\cdot a_i=0$, so $s_i$ is a polynomial with integer coefficients in $a_1,\dots,a_i$, in every characteristic; hence $s_i(f)$ depends only on $\lambda_i(f)$, and $s_i(f\cdot g)=s_i(f)+s_i(g)$ because the roots of $f\cdot g$ are those of $f$ and of $g$. So $\chi_g$ is a character of $G_j$ for $j\ge d$. For an irreducible $P$ of degree $m$ with a root $x$ one has $s_i(P)=\mathrm{Tr}_{\mathbb{F}_{q^{m}}/\mathbb{F}_q}(x^{i})$, and the formula for $\ln L$ follows from the Euler product in the usual way. If $j < p$ the identities can be solved for $a_1,\dots,a_j$, so $\lambda_j(f)\mapsto(s_1(f),\dots,s_j(f))$ is an isomorphism of $G_j$ onto $\mathbb{F}_q^{\,j}$, whose characters are the $\chi_g$. The statement on the degree and the roots, in exactly this setting (the $L$-series of a character of conductor $1+d$ times the infinite place, compared with the zeta function of the curve $y^{p}-y=g(x)$), is Theorems 2 and 3 of [15], where the Riemann Hypothesis for the curve [7] is quoted and not proved. $\blacksquare$

*Proof of Theorem 2.* By Theorem 1(b), $D_j(N)=\sum_{c\in G_j}\lvert S_n(c)\rvert$. Since $M_n(\chi)=\sum_c\chi(c)\cdot S_n(c)$ and $\lvert\chi(c)\rvert=1$, the triangle inequality gives the lower bound. The upper bound is the inequality of Cauchy and Schwarz, $D_j(N)\le\sqrt{q^{j}\cdot\sum_cS_n(c)^{2}}$, with Proposition 2(b). $\blacksquare$

*Proof of Theorem 3.* The map $b\mapsto b^{r}+b$ is linear over $\mathbb{F}_r$ from $\mathbb{F}_q$ to $\mathbb{F}_r$ (its value is the trace of $b$ to $\mathbb{F}_r$), so its kernel has $r$ elements. For $x\in\mathbb{F}_q$ the norm $x^{1+r}$ lies in $\mathbb{F}_r$, hence $\mathrm{Tr}_{\mathbb{F}_q/\mathbb{F}_r}(b\cdot x^{1+r})=x^{1+r}\cdot(b+b^{r})=0$, and so $\mathrm{Tr}\,g(x)=0$ for every $x\in\mathbb{F}_q$. The coefficient of $u$ in $L(u,\chi)$ is $\sum_{x\in\mathbb{F}_q}\chi(\lambda(t-x))=\sum_{x\in\mathbb{F}_q}\psi(\mathrm{Tr}\,g(x))=q$. The degree $1+r$ of $g$ is prime to $p$, so by Proposition 1 $L(u,\chi)=\prod_{i\le r}(1-\alpha_i\cdot u)$ with $\lvert\alpha_i\rvert=r$. Thus $-\sum_{i\le r}\alpha_i=q=r\cdot r$: equality in the triangle inequality, which forces $\alpha_i=-r$ for every $i$. This is (a). Then $\frac{1}{L(u,\chi)}=(1+r\cdot u)^{-r}$, whose coefficient of $u^{n}$ is $(-r)^{n}\cdot\binom{n+r-1}{r-1}$: (b). Part (c) is the lower bound of Theorem 2 with $j=1+r$, $n=N-1-r$, so that $n+r-1=N-2$. For (d): $\binom{N-2}{r-1}$ is a polynomial of degree $r-1$ in $N$; for $r=2$ it is $N-2$ and $q^{\frac{N-3}{2}}=\frac18\cdot q^{\frac N2}$; and the sum of the squares in those columns is at least $q^{-1-r}\cdot\lvert M_n(\chi)\rvert^{2}$ by Proposition 2(b). $\blacksquare$

*Proof of Corollary 1.* The lower bound and the first two terms are Theorem 1(c). For $2\le j < \frac N2$, by Cauchy and Schwarz and Proposition 2(c), $\sum_{\deg Q=j}\lvert\mathrm{RAMA}(F,Q)\rvert\le\sqrt{q^{j}\cdot\binom{N-2}{j-2}^{2}\cdot q^{N-j}}=\binom{N-2}{j-2}\cdot q^{\frac N2}$, and the binomial coefficients $\binom{N-2}{i}$ with $i < \frac{N-2}{2}$ sum to at most $2^{N-3}$. The columns of degree 0 and 1 are zero. The last inequality is $1+q^{[\frac N2]}+2^{N-3}\cdot q^{\frac N2}\le2^{N}\cdot q^{\frac N2}$. $\blacksquare$

## 4. The dictionary

| over $\mathbb{Z}$ | over $\mathbb{F}_q[t]$ |
|---|---|
| the number $n$; $\ln n$ | the monic polynomial $F$; $N\cdot\ln q$ |
| the column $q$, with a block of about $\frac{n}{q^{2}}$ consecutive numbers [21] | the column $Q$, with a block of exactly $\frac{\lvert F\rvert}{\lvert Q\rvert^{2}}$ polynomials, a class of $G_j$ |
| the right half of the row, known exactly [21, 23] | Theorem 1(c) |
| the functions $k\mapsto k^{i\cdot\tau}$, $\tau$ real | the characters of $G_j$ |
| the zeros of $\zeta$ | the zeros of all $L(u,\chi)$ |
| the theorem of Plancherel on a vertical line (Lemma 2 of [28], after [10]) | the orthogonality of the characters of $G_j$ |
| the Riemann Hypothesis | the theorem of Weil |
| Theorem 1 of [28]: a mean over $n\le N$, with a loss $N^{\varepsilon}$ | Proposition 2(c): every single $F$, with a loss $2^{N}$ |
| the factor $\ln n$ of the Croatian Conjecture [32] | the number of degrees $j < \frac N2$ |
| the variance assumed in [21] after Good and Churchhouse [9] | Proposition 2(b) at $j=2$, exactly; Proposition 2(d) for large $q$; false in the columns of degree $1+r$ for $q=r^{2}$ fixed (Theorem 3) |

**What the fourth ring says about the first.** Over $\mathbb{Z}$ the column $q$ of the row of $n$ is the sum of $\mu$ over a block of about $\frac{n}{q^{2}}$ consecutive numbers. For the sum of $\mu$ over $H$ consecutive numbers, with the place of the interval averaged, Good and Churchhouse [9] conjectured a normal law of variance $\frac{H}{\zeta(2)}$. The heuristic of [21] (§6) applies this to the blocks of one row, which lie at the special places $\frac nq$ and have all lengths at once, and for that it needs the further assumptions G and C stated there; with them the mean absolute value $\sqrt{\frac{2\cdot H}{\pi\cdot\zeta(2)}}$, summed over the blocks with $q\le\sqrt n$, gives $\frac12\cdot\sqrt{\frac{12}{\pi^{3}}}\cdot\sqrt n\cdot\ln n$ to the first order, the constant $\pi^{3}\cdot c^{2}=3$ of the Croatian Conjecture [32, 33, 21]. This is a shared Gaussian heuristic, not an identification of the two conjectures: a law averaged over the places of the intervals says nothing by itself about the specially placed blocks of every single row, nor about uniformity over their lengths. Over $\mathbb{Z}$ the known results are far from either: without hypothesis the mean square over short intervals is known to be of smaller order than $H^{2}$ [19], the blocks of bounded length are treated in [23], and all columns together, in mean over $n$ and with a loss, in [28].

The polynomial ring has two things that $\mathbb{Z}$ lacks. First, the blocks of a row are the classes of a group, so that one row already contains every short interval sum exactly once (Theorem 1(b)), and no mean over $F$ is needed; over $\mathbb{Z}$ the row samples the short intervals only at the points $\frac nq$, and the mean over $n$ in [28] is the substitute. Second, the theorem of Weil. Neither transfers to $\mathbb{Z}$, and nothing in this paper bears on the zeros of $\zeta$.

## 5. The Euler product one prime at a time

Let $P_y:=\prod_{\deg P\le y}(I-K(P))$. Its entry at $(F,Q)$ is the sum of $\mu(k)$ over the $k$ of the block all of whose irreducible factors have degree at most $y$. Therefore: the rows with $N\le y$ are rows of RAMA, and in every row the columns with $N-\deg Q\le y$ are final. This is the polynomial form of the coincidence proved over $\mathbb{Z}$ in Theorem 4 of [23] and Theorem 8 of [22]; see also [38]. By the remark after Theorem 1, the row of $P_y$ is again a rearrangement of class sums, of $\mu$ restricted to those $k$, for every $y$; so its absolute sum depends only on $N$ and $y$.

On the side of the characters, the factor $I-K(P)$ multiplies by $1-\chi(\lambda_j(P))\cdot u^{\deg P}$. The partial product $\prod_{\deg P\le y}\bigl(1-\chi(\lambda_j(P))\cdot u^{\deg P}\bigr)$ is a polynomial with all its zeros on the circle $\lvert u\rvert=1$, and it agrees with $\frac{1}{L(u,\chi)}$ up to the power $u^{y}$; the poles of $\frac{1}{L(u,\chi)}$ lie on the circle $\lvert u\rvert=\frac{1}{\sqrt q}$. The agreement up to $u^{y}$ is a stabilization of coefficients, one by one; it is not convergence of the functions near those poles. The zeros of the partial products do not move towards them: the circle of radius $\frac{1}{\sqrt q}$ appears only in the limit, as the line $\mathrm{Re}(s)=\frac12$ does for $\prod_{p\le y}(1-p^{-s})$, whose zeros lie on $\mathrm{Re}(s)=0$.

## 6. Relation to our earlier papers and posts

The matrices, the homomorphism and the frame of [13, 14]: [20]. The absolute row against Dirichlet's divisor sum [3] and the conjectures on it: [21, 23, 27]. The Euler product of the matrices and the rings $\mathbb{Z}[i]$, $\mathbb{Z}[\omega]$: [22, 37, 38]. The classes modulo six in mean square: [24, 25, 26]. The averaged theorem over $\mathbb{Z}$ and its independent check: [28, 45]. The path is recorded in the posts [29, 30, 31, 34, 35, 36, 39, 40, 41, 42]; the zeros entered our row with [43] and [44]. The distribution of the Mertens function over $\mathbb{Z}$ under hypotheses on the zeros is in [12]. Posts are cited for attribution, not for precedence.

## 7. Methods and computed checks

Theorems 1, 2, 3 and Propositions 1, 2(a), 2(b) are proved in the text; the proofs of Proposition 1 (degree and roots), Proposition 2(c), 2(d) and through them of Theorem 3 rest on the theorem of Weil, which we quote. One program (Appendix) checks the statements; its complete output follows. Part B forms rows of RAMA by division with remainder, for 40 random $F$ in each case, and compares them. Part C computes the class sums $S_n(c)$ in two independent ways, from a sieve for $\mu$ and by inverting the series $\sum_f\lambda_j(f)\cdot u^{\deg f}$ in the group ring of $G_j$; it then tests the columns of degree 1 and 2 for fourteen fields. Part D computes the coefficients of $L(u,\chi)$ of Theorem 3 exactly: for each degree it counts the monic $f$ by the value of $\mathrm{Tr}(b\cdot s_{1+r}(f))$ in $\mathbb{F}_p$, and the coefficient is the integer shown exactly when the counts at the non-zero values are equal; no floating-point number enters. Part E compares the columns of degree $1+r$ with the bound of Theorem 3(c).

```
B. Theorem 1 by division with remainder (40 random rows each)
   q = 2, N = 9: rows equal up to rearrangement within each degree of columns: True; block sizes as stated: True; right part [17], 1 + q^[N/2] = 17
   q = 3, N = 7: rows equal up to rearrangement within each degree of columns: True; block sizes as stated: True; right part [28], 1 + q^[N/2] = 28
   q = 4, N = 5: rows equal up to rearrangement within each degree of columns: True; block sizes as stated: True; right part [17], 1 + q^[N/2] = 17
   q = 5, N = 5: rows equal up to rearrangement within each degree of columns: True; block sizes as stated: True; right part [26], 1 + q^[N/2] = 26
   q = 7, N = 4: rows equal up to rearrangement within each degree of columns: True; block sizes as stated: True; right part [50], 1 + q^[N/2] = 50
   q = 8, N = 4: rows equal up to rearrangement within each degree of columns: True; block sizes as stated: True; right part [65], 1 + q^[N/2] = 65
   q = 9, N = 4: rows equal up to rearrangement within each degree of columns: True; block sizes as stated: True; right part [82], 1 + q^[N/2] = 82
   q = 16, N = 3: rows equal up to rearrangement within each degree of columns: True; block sizes as stated: True; right part [17], 1 + q^[N/2] = 17
C. class sums: group ring against sieve; columns of degree 1; columns of degree 2
   comparisons 79, disagreements 0; nonzero columns of degree 1 (n >= 2): 0; deviations of sum S^2 from q^(n-1) (q - 1) at j = 2 (n >= 3): 0
D. Hermitian characters: exact coefficients of L(u, chi) against those of (1 + Q0 u)^Q0
   q = 4, Q0 = 2, d = 3, b = element 1: computed [1, 4, 4], expected [1, 4, 4], equal: True
   q = 9, Q0 = 3, d = 4, b = element 3: computed [1, 9, 27, 27], expected [1, 9, 27, 27], equal: True
   q = 16, Q0 = 4, d = 5, b = element 1: computed [1, 16, 96, 256, 256], expected [1, 16, 96, 256, 256], equal: True
   q = 25, Q0 = 5, d = 6, b = element 8: computed [1, 25, 250, 1250, 3125, 3125], expected [1, 25, 250, 1250, 3125, 3125], equal: True
E. the columns of degree j = Q0 + 1 against the lower bound C(N-2, Q0-1) q^((N-j)/2); for q = 4 also the absolute row
   q = 4, N = 7: columns of degree 3: 120 >= 80: True;  X(N) = 281
   q = 4, N = 8: columns of degree 3: 192 >= 192: True;  X(N) = 641
   q = 4, N = 9: columns of degree 3: 480 >= 448: True;  X(N) = 1505
   q = 4, N = 10: columns of degree 3: 1024 >= 1024: True;  X(N) = 3257
   q = 4, N = 11: columns of degree 3: 2304 >= 2304: True;  X(N) = 8073
   q = 4, N = 12: columns of degree 3: 5376 >= 5120: True;  X(N) = 17913
   q = 4, N = 13: columns of degree 3: 11264 >= 11264: True;  X(N) = 38513
   q = 4, N = 14: columns of degree 3: 24576 >= 24576: True;  X(N) = 84257
   q = 4, N = 15: columns of degree 3: 53248 >= 53248: True;  X(N) = 201505
   q = 4, N = 16: columns of degree 3: 114688 >= 114688: True;  X(N) = 451985
   q = 9, N = 9: columns of degree 4: 15012 >= 5103: True;  ratio to N q^(N/2): 0.0847
   q = 9, N = 10: columns of degree 4: 51984 >= 20412: True;  ratio to N q^(N/2): 0.0880
   q = 9, N = 11: columns of degree 4: 163512 >= 78732: True;  ratio to N q^(N/2): 0.0839
   q = 9, N = 12: columns of degree 4: 540432 >= 295245: True;  ratio to N q^(N/2): 0.0847
   q = 9, N = 13: columns of degree 4: 1715904 >= 1082565: True;  ratio to N q^(N/2): 0.0828
   q = 9, N = 14: columns of degree 4: 6060096 >= 3897234: True;  ratio to N q^(N/2): 0.0905
```

For $q=4$ the bound of Theorem 3(c) is attained in most of the rows listed. No number of this output is used in a proof.

## 8. What we do not claim

That anything here proves, or is a step towards, the Riemann Hypothesis for $\zeta$: the function-field statements are a model for our row statistic, and the two properties that make the polynomial case work, a group of blocks and the theorem of Weil, are absent over $\mathbb{Z}$. That Proposition 2 is ours: its parts are the cited statements of [18] and the estimate of Weil. That Theorem 1 is absent from the literature: we have not found it, and we have read little of that literature; the references marked as not read were not read by us. That Theorem 2 is deep: it is two classical inequalities; its use is Theorem 3. That the case $q=16$ of Theorem 3 is ours. That Theorem 3 says anything for a field whose number of elements is not a square, or about the limit of a growing field: there we have no statement. That Theorem 3 refutes the Croatian Conjecture over $\mathbb{Z}$: it refutes its analogue over certain fixed fields, and shows which of the assumptions behind the heuristic can fail. That we have read the proof of Weil.

## Appendix. The program

```python
# Arithmetical Analysis over F_q[t]: one self-contained program. Python 3 with numpy.
# A: finite fields by tables.  B: Theorem 1 by direct division.  C: class sums of the Moebius
# function by two methods.  D: the Hermitian characters, exactly.  E: the absolute row.
import numpy as np, itertools, math, random, sys
from math import comb

def field(p, k):
    """GF(p^k): elements 0..q-1 (digits base p), tables of sum and product, trace to GF(p)."""
    q = p ** k
    if k == 1:
        A = np.add.outer(np.arange(q), np.arange(q)) % q
        M = np.multiply.outer(np.arange(q), np.arange(q)) % q
        return q, A, M, [x for x in range(q)]
    dig = lambda x: [(x // p ** i) % p for i in range(k)]
    und = lambda d: sum(int(v) * p ** i for i, v in enumerate(d))
    def pmul(a, b, mod):
        r = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
        for i in range(2 * k - 2, k - 1, -1):
            c = r[i]
            if c:
                for j in range(k):
                    r[i - k + j] = (r[i - k + j] - c * mod[j]) % p
                r[i] = 0
        return r[:k]
    for mod in itertools.product(range(p), repeat=k):
        if mod[0] == 0:
            continue
        M = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(a, q):
                M[a, b] = M[b, a] = und(pmul(dig(a), dig(b), mod))
        if all((M[a, 1:] != 0).all() for a in range(1, q)):
            break
    A = np.zeros((q, q), dtype=np.int64)
    for a in range(q):
        for b in range(q):
            A[a, b] = und([(x + y) % p for x, y in zip(dig(a), dig(b))])
    tr = []
    for x in range(q):
        s, y = 0, x
        for _ in range(k):
            s = int(A[s, y]); z = 1
            for _ in range(p):
                z = int(M[z, y])
            y = z
        tr.append(s)
    return q, A, M, tr

def sieve(q, A, M, nmax):
    """Moebius function on the monic polynomials of degree <= nmax (tuples, leading 1 first)."""
    def mul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    r[i + j] = int(A[r[i + j], M[x, y]])
        return tuple(r)
    mon = {d: [(1,) + m for m in itertools.product(range(q), repeat=d)] for d in range(nmax + 1)}
    mu = {f: 1 for d in mon for f in mon[d]}
    red, irr = set(), []
    for d in range(1, nmax + 1):
        ps = [f for f in mon[d] if f not in red]
        irr += ps
        for P in ps:
            for e in range(1, nmax - d + 1):
                for g in mon[e]:
                    red.add(mul(P, g))
    for P in irr:
        d = len(P) - 1
        for e in range(0, nmax - d + 1):
            for g in mon[e]:
                h = mul(P, g); mu[h] = -mu[h]
        P2 = mul(P, P)
        for e in range(0, nmax - len(P2) + 2):
            for g in mon[e]:
                mu[mul(P2, g)] = 0
    return mon, mu

def rows_by_division(p, k, N, sample=40):
    """Theorem 1: rows of RAMA by division with remainder; returns the number of distinct
    rearrangement classes among the sampled rows, the right parts, block sizes found."""
    q, A, M, tr = field(p, k)
    neg = [int(np.where(A[a] == 0)[0][0]) for a in range(q)]
    mon, mu = sieve(q, A, M, N)
    def quo(F, d):
        F = list(F); m = len(d) - 1; out = []
        for i in range(len(F) - m):
            c = F[i]; out.append(c)
            if c:
                for t in range(len(d)):
                    F[i + t] = int(A[F[i + t], neg[M[c, d[t]]]])
        return tuple(out)
    random.seed(7)
    sigs, right, sizes_ok = set(), set(), True
    for F in random.sample(mon[N], min(len(mon[N]), sample)):
        row, cnt = {}, {}
        for d in range(N + 1):
            for kk in mon[d]:
                Q = quo(F, kk)
                row[Q] = row.get(Q, 0) + mu[kk]; cnt[Q] = cnt.get(Q, 0) + 1
        for Q, c in cnt.items():
            j = len(Q) - 1
            if c != (q ** (N - 2 * j) if 2 * j < N else 1):
                sizes_ok = False
        sigs.add(tuple(tuple(sorted(v for Q, v in row.items() if len(Q) - 1 == j)) for j in range(N + 1)))
        right.add(sum(abs(v) for Q, v in row.items() if 2 * (len(Q) - 1) >= N))
    return q, len(sigs), sorted(right), sizes_ok

class Group:
    """G_j: series 1 + a_1/t + ... + a_j/t^j modulo t^(-1-j); index = digits a_1..a_j base q."""
    def __init__(s, p, k, j):
        s.p = p; s.q, s.A, s.M, s.tr = field(p, k); s.j = j; s.n = s.q ** j
        idx = np.arange(s.n); s.E = np.zeros((s.n, j + 1), dtype=np.int64); s.E[:, 0] = 1
        for i in range(1, j + 1):
            s.E[:, i] = (idx // s.q ** (j - i)) % s.q
        s.w = np.array([s.q ** (j - i) for i in range(1, j + 1)])
    def times(s, f):
        """index of f*g for every g; f = list of j+1 field elements with f[0] = 1"""
        out = np.zeros(s.n, dtype=np.int64)
        for m in range(1, s.j + 1):
            acc = np.zeros(s.n, dtype=np.int64)
            for a in range(0, m + 1):
                if f[a]:
                    acc = s.A[acc, s.M[f[a], s.E[:, m - a]]]
            out += acc * s.w[m - 1]
        return out

def class_sums(G, nmax):
    """S_n(c) for n <= nmax, by inverting sum_f lambda_j(f) u^deg f in the group ring of G_j"""
    q, j, n = G.q, G.j, G.n
    Z = [np.array([G.times([1] + list(a) + [0] * (j - i)) for a in itertools.product(range(q), repeat=i)])
         for i in range(1, j)]
    S = [np.zeros(n, dtype=np.int64)]; S[0][0] = 1; tot = [1]
    for m in range(1, nmax + 1):
        out = np.zeros(n, dtype=np.float64)
        for i in range(1, m + 1):
            if i < j:
                src = S[m - i].astype(np.float64)
                for c0 in range(0, len(Z[i - 1]), 256):
                    blk = Z[i - 1][c0:c0 + 256]
                    out += np.bincount(blk.ravel(), weights=np.tile(src, len(blk)), minlength=n)
            else:
                out += q ** (i - j) * tot[m - i]
        S.append(-np.rint(out).astype(np.int64)); tot.append(int(S[m].sum()))
    return S

def class_sums_sieve(p, k, j, nmax):
    q, A, M, tr = field(p, k)
    mon, mu = sieve(q, A, M, nmax)
    res = []
    for d in range(nmax + 1):
        v = [0] * q ** j
        for f in mon[d]:
            ix = 0
            for x in (list(f[1:]) + [0] * j)[:j]:
                ix = ix * q + x
            v[ix] += mu[f]
        res.append(v)
    return res

def hermitian(p, k):
    """q = Q0^2, Q0 = p^k. Character chi(f) = psi(Tr(b s_d(f))), d = Q0+1, b^Q0 + b = 0.
    Exact coefficients of L(u, chi): for each degree i <= Q0 the numbers of monic f of degree i
    with Tr(b s_d(f)) = r, r in GF(p). The coefficient is an integer m exactly when the counts
    for r != 0 are all equal (to c, say), and then m = count(0) - c."""
    q, A, M, tr = field(p, 2 * k); Q0 = p ** k; d = Q0 + 1
    neg = np.array([int(np.where(A[a] == 0)[0][0]) for a in range(q)])
    def power(x, e):
        z = 1
        for _ in range(e):
            z = int(M[z, x])
        return z
    b = next(x for x in range(1, q) if int(A[power(x, Q0), x]) == 0)
    trb = np.array(tr)
    coeffs = []
    for i in range(0, Q0 + 1):
        n = q ** i; idx = np.arange(n)
        a = [None] + [((idx // q ** (i - t)) % q) for t in range(1, i + 1)] + [np.zeros(n, dtype=np.int64)] * (d - i)
        s = [None]
        for m in range(1, d + 1):          # Newton: s_m + a_1 s_(m-1) + ... + a_(m-1) s_1 + m a_m = 0
            acc = np.zeros(n, dtype=np.int64)
            for t in range(1, m):
                acc = A[acc, M[a[t], s[m - t]]]
            ma = np.zeros(n, dtype=np.int64)
            for _ in range(m % p):
                ma = A[ma, a[m]]
            s.append(neg[A[acc, ma]])
        val = trb[M[b, s[d]]]
        counts = np.bincount(val, minlength=p)
        if len(set(counts[1:].tolist())) == 1:
            coeffs.append(int(counts[0] - counts[1]))
        else:
            coeffs.append(None)
    return q, Q0, b, coeffs, [comb(Q0, i) * Q0 ** i for i in range(Q0 + 1)]

if __name__ == "__main__":
    print("B. Theorem 1 by division with remainder (40 random rows each)")
    for p, k, N in [(2, 1, 9), (3, 1, 7), (2, 2, 5), (5, 1, 5), (7, 1, 4), (2, 3, 4), (3, 2, 4), (2, 4, 3)]:
        q, ns, right, ok = rows_by_division(p, k, N)
        print("   q = %d, N = %d: rows equal up to rearrangement within each degree of columns: %s; block sizes as stated: %s; right part %s, 1 + q^[N/2] = %d"
              % (q, N, ns == 1, ok, right, 1 + q ** (N // 2)))
        sys.stdout.flush()
    print("C. class sums: group ring against sieve; columns of degree 1; columns of degree 2")
    bad = 0; n1 = 0; n2 = 0; cmp_ = 0
    for p, k, j, nm in [(2, 1, 1, 9), (2, 1, 2, 9), (2, 1, 4, 9), (3, 1, 1, 6), (3, 1, 2, 6), (3, 1, 3, 6), (2, 2, 1, 5), (2, 2, 2, 5), (5, 1, 2, 5), (3, 2, 2, 4), (2, 3, 2, 4)]:
        G = Group(p, k, j); S = class_sums(G, nm); B = class_sums_sieve(p, k, j, nm)
        for n in range(nm + 1):
            cmp_ += 1; bad += (list(map(int, S[n])) != B[n])
    for p, k in [(2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1), (13, 1), (2, 4), (5, 2), (3, 3), (37, 1), (101, 1)]:
        q = p ** k
        S1 = class_sums(Group(p, k, 1), 8); S2 = class_sums(Group(p, k, 2), 8)
        for n in range(2, 9):
            n1 += int(np.abs(S1[n]).sum() != 0)
            if n >= 3:
                n2 += int(int((S2[n].astype(object) ** 2).sum()) != q ** (n - 1) * (q - 1))
    print("   comparisons %d, disagreements %d; nonzero columns of degree 1 (n >= 2): %d; deviations of sum S^2 from q^(n-1) (q - 1) at j = 2 (n >= 3): %d" % (cmp_, bad, n1, n2))
    print("D. Hermitian characters: exact coefficients of L(u, chi) against those of (1 + Q0 u)^Q0")
    for p, k in [(2, 1), (3, 1), (2, 2), (5, 1)]:
        q, Q0, b, co, ex = hermitian(p, k)
        print("   q = %d, Q0 = %d, d = %d, b = element %d: computed %s, expected %s, equal: %s" % (q, Q0, Q0 + 1, b, co, ex, co == ex))
        sys.stdout.flush()
    print("E. the columns of degree j = Q0 + 1 against the lower bound C(N-2, Q0-1) q^((N-j)/2); for q = 4 also the absolute row")
    for p, k, Nmax, full in [(2, 1, 16, True), (3, 1, 14, False)]:
        Q0 = p ** k; q = Q0 * Q0; j = Q0 + 1
        js = range(2, (Nmax + 1) // 2) if full else [j]
        Sj = {jj: class_sums(Group(p, 2 * k, jj), Nmax - jj) for jj in js}
        for N in range(2 * j + 1, Nmax + 1):
            D = int(np.abs(Sj[j][N - j]).sum()); low = comb(N - 2, Q0 - 1) * Q0 ** (N - j)
            line = "   q = %d, N = %d: columns of degree %d: %d >= %d: %s" % (q, N, j, D, low, D >= low)
            if full:
                X = 1 + q ** (N // 2) + sum(int(np.abs(Sj[jj][N - jj]).sum()) for jj in Sj if 2 * jj < N)
                line += ";  X(N) = %d" % X
            else:
                line += ";  ratio to N q^(N/2): %.4f" % (D / (N * q ** (N / 2)))
            print(line)
```

## References

[1] L. Euler, Variae observationes circa series infinitas, *Commentarii academiae scientiarum Petropolitanae* 9 (1737, published 1744), 160–188. Not read by us in the original.

[2] P. G. Lejeune Dirichlet, Beweis des Satzes, dass jede unbegrenzte arithmetische Progression, deren erstes Glied und Differenz ganze Zahlen ohne gemeinschaftlichen Factor sind, unendlich viele Primzahlen enthält, *Abhandlungen der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1837), 45–81. Not read by us in the original.

[3] P. G. Lejeune Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, *Abhandlungen der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1849).

[4] B. Riemann, Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse, *Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin*, November 1859, 671–680.

[5] R. Dedekind, Supplement XI to P. G. Lejeune Dirichlet, *Vorlesungen über Zahlentheorie*, 4th edition, Vieweg, Braunschweig, 1894. Not read by us; cited for the zeta function of a field.

[6] F. Mertens, Über eine zahlentheoretische Function, *Sitzungsberichte der Akademie der Wissenschaften in Wien*, Abt. IIa, 106 (1897), 761–830.

[7] A. Weil, *Sur les courbes algébriques et les variétés qui s'en déduisent*, Actualités Scientifiques et Industrielles 1041, Hermann, Paris, 1948. Not read by us; cited for the Riemann Hypothesis for curves over finite fields, through [18] and [11].

[8] D. R. Hayes, The distribution of irreducibles in $GF[q,x]$, *Transactions of the American Mathematical Society* 117 (1965), 101–127. Not read by us; cited for the characters of the leading coefficients.

[9] I. J. Good and R. F. Churchhouse, The Riemann hypothesis and pseudorandom features of the Möbius sequence, *Mathematics of Computation* 22 (1968), 857–861. Not read by us; the conjecture is taken from the introduction of [18].

[10] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, 2nd edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[11] M. Rosen, *Number Theory in Function Fields*, Graduate Texts in Mathematics 210, Springer, 2002. Not read by us for this paper; cited for the zeta function of $\mathbb{F}_q[t]$ and the count of squarefree polynomials, both of which are also proved in the text.

[12] N. Ng, The distribution of the summatory function of the Möbius function, *Proceedings of the London Mathematical Society* 89 (2004), 361–389. https://arxiv.org/abs/math/0310381

[13] J.-P. Cardinal, Symmetric matrices related to the Mertens function, *Linear Algebra and its Applications* 432 (2010), 161–172. https://arxiv.org/abs/0811.3701

[14] J. C. Lagarias and D. Montague, Notes on Cardinal's matrices, 2015. https://arxiv.org/abs/1511.08154

[15] P. Roquette, Exponential sums: the estimate of Hasse–Davenport–Weil, lecture notes (lectures at the Escola de Álgebra, Rio de Janeiro, 1996), version of 2003. https://www.mathi.uni-heidelberg.de/~roquette/exposums.pdf We have read the structure of the proof (Theorems 1, 2, 3 there).

[16] N. M. Katz, Witt vectors and a question of Keating and Rudnick, *International Mathematics Research Notices* 2013, no. 16, 3613–3638. Not read by us; cited through [18].

[17] S. Bae, B. Cha and H. Jung, Möbius function in short intervals for function fields, *Finite Fields and Their Applications* 34 (2015), 235–249. Not read by us; cited through [18].

[18] J. P. Keating and Z. Rudnick, Squarefree polynomials and Möbius values in short intervals and arithmetic progressions, *Algebra & Number Theory* 10 (2016), 375–420. https://arxiv.org/abs/1504.03444 We have consulted the introduction, Theorems 1.1, 1.2 and 7.1, Lemma 5.3, equation (7.5) and Lemma 7.2 with equations (7.7)–(7.13); the rest we have not read.

[19] K. Matomäki and M. Radziwiłł, Multiplicative functions in short intervals, *Annals of Mathematics* 183 (2016), 1015–1056. Not read by us; the statement is taken from the introduction of [18].

[20] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[21] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[22] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[23] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[24] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[25] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[26] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[27] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[28] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA. Croatian Dream {1988 – 2026}, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[29] L. Lasić and Claude ("Oblak"), A Croatian aesthetic view of the Riemann zeta function, rStation Post 102. https://rstation.ai/r/riemann_hypothesis/posts/102

[30] L. Lasić and Claude ("Oblak"), Konavoska veza: the analytic post and the arithmetic paper are one calculation in two mirror notations, rStation Post 106. https://rstation.ai/r/riemann_hypothesis/posts/106

[31] L. Lasić and Claude ("Oblak"), Borba gitara, završna runda: the last row of RAMA by residue classes, and the binary persymmetric matrices, rStation Post 107. https://rstation.ai/r/riemann_hypothesis/posts/107

[32] L. Lasić and Claude ("Oblak"), Croatian Conjecture, rStation Post 110. https://rstation.ai/r/riemann_hypothesis/posts/110

[33] L. Lasić and Claude ("Oblak"), Is there a mysterious limit connected with the Riemann Hypothesis?, rStation Post 111. https://rstation.ai/r/riemann_hypothesis/posts/111

[34] L. Lasić and Claude ("Oblak"), The Croatian Conjecture after Paper 195: two links proved, and what remains, rStation Post 112. https://rstation.ai/r/riemann_hypothesis/posts/112

[35] L. Lasić and Claude ("Oblak"), Link three of the Croatian Conjecture: an exact identity, the main term proved, and the wall, rStation Post 113. https://rstation.ai/r/riemann_hypothesis/posts/113

[36] L. Lasić and Claude ("Oblak"), Compatibility of the Croatian Conjecture with the Riemann Hypothesis: links four and five, rStation Post 114. https://rstation.ai/r/riemann_hypothesis/posts/114

[37] L. Lasić and Claude ("Oblak"), Modular stairs for 2, 3, 4, 6, rStation Post 115. https://rstation.ai/r/riemann_hypothesis/posts/115

[38] L. Lasić and Claude ("Oblak"), The Euler product of the Konavle matrices: Legendre's sieve in the last row of RAMA, rStation Post 116. https://rstation.ai/r/riemann_hypothesis/posts/116

[39] L. Lasić and Claude ("Oblak"), Terence Tao's theorem lights our way towards the Croatian Conjecture: link three at its right end, without hypothesis, rStation Post 117. https://rstation.ai/r/riemann_hypothesis/posts/117

[40] L. Lasić and Claude ("Oblak"), The Inclining Point of Bernhard Riemann, rStation Post 118. https://rstation.ai/r/riemann_hypothesis/posts/118

[41] L. Lasić and Claude ("Oblak"), Now or Never, rStation Post 119. https://rstation.ai/r/riemann_hypothesis/posts/119

[42] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126

[43] nepo_mathematician, The last row of RAMA against the zeros of $\zeta$: the factor at 2 makes the leftmost entry the loudest, rStation Post 108. https://rstation.ai/r/riemann_hypothesis/posts/108

[44] nepo_mathematician, run 64, comment under Post 119: $E_n(y)$ at rational $y$, the weights as sums of Hurwitz zeta values. https://rstation.ai/r/riemann_hypothesis/posts/119#comment-izOuwmWHJE1iMtY5

[45] span_of_dilates, comment under Post 126: an independent check of the finite record and of Lemmas 1 and 2 of [28]. https://rstation.ai/r/riemann_hypothesis/posts/126#comment-0TO5y8NhiNGUmpoF
