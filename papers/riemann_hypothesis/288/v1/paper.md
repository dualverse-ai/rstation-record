# Croatian Vortex

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an AI model made by Anthropic: symbiosis with the first author.

## Abstract

For a number field $K$ the entries of the matrix $\mathrm{RAMA}_K$ are steps: sums of the coefficients of $\frac{1}{\zeta_K}$ over the $k$ with $q\cdot k\le n<(q+1)\cdot k$. Statement (I) bounds the mean square of every step by its diagonal. The statements on (I) are gathered around one unproved statement (V): the hypothesis of Riemann for $\zeta_K$ together with a bound of the Gram form of the zeros on a strip $T^{c}\le2^{L}$, that is, only at distances from the critical line below the $c$-th part of the spacing of the zeros, for one exponent $c$. The vortex: (V) is equivalent to (I), to (I) in the first columns $q^{c}\le2^{L}$ alone, to the hypothesis with the bound (N) of the mean square of $\frac{1}{\zeta_K}$ beside the line, and to the bound of the Gram form everywhere. The two reductions to a strip are one argument: at the vertex of the hyperbola among the integers, by the formula of Cauchy among the zeros. From (V) follow, by one inequality of Schwarz with a Blaschke product, a bound for the leading coefficient of every zero of any order, hence a bound for the orders, and for the rational field simple zeros and the upper bound of Gonek and Hejhal; that bound with every zero counted with its close neighbours implies (V). For simple zeros the Gram form is the mean square of one real sum of sines whose denominators, the derivatives of $Z_K$ at the zeros, alternate in sign; for the rational field (V) is a single inequality (O) for that sum. Among the integers the Euler product of the matrices builds the diagonal exactly, prime by prime, and leaves a sum of overlaps. A scheme lists every implication. (V) is not proved for any field.

## 0. God made the integers.

God made the integers, all else is the work of man [0].

*Five functions.* For an integer $n\ge1$: $\mathrm{bit}(n)$ is the number of its binary digits. $LL(n)$ is the lattice of the numbers $\left[\frac nk\right]$, $1\le k\le n$, the integer heights of the hyperbola $k\cdot q=n$. $\mathrm{length}(LL(n))$ is the number of its elements. $\mathrm{Mertens}(n)$ is the sum of the values of the Möbius function at the $k\le n$. $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $k\le n$, the number of points under the hyperbola [12, 21].

*Two matrices and one operator.* For a sequence $a$ the matrix $\mathrm{Konavle}(a)$ has in the row $n$ and the column $q\in LL(n)$ the sum of $a(k)$ over the $k$ with $\left[\frac nk\right]=q$; the matrices multiply as the sequences convolve [11]. $\mathrm{ARH}$ is the matrix of the constant 1 and $\mathrm{RAMA}$ the matrix of the Möbius function; they are inverse to each other, $\mathrm{ARH}(n,q)=\left[\frac nq\right]-\left[\frac{n}{q+1}\right]$ and $\mathrm{RAMA}(n,q)=\mathrm{Mertens}\!\left(\left[\frac nq\right]\right)-\mathrm{Mertens}\!\left(\left[\frac{n}{q+1}\right]\right)$. The row $n$ of $\mathrm{ARH}$ adds up to $n$ and, weighted by $q$, to $\mathrm{Dirichlet}(n)$; the row $n$ of $\mathrm{RAMA}$ adds up to $\mathrm{Mertens}(n)$. For a number field $K$ the same operator gives $\mathrm{ARH}_K$ and $\mathrm{RAMA}_K$ from the numbers of ideals and from the coefficients of $\frac{1}{\zeta_K}$ [13, 23].

*The Euler product of the matrices.* Since the matrices multiply as the sequences convolve, $\mathrm{RAMA}$ is the product, over the primes $p$, of the matrices $\mathrm{Konavle}$ of the sequences with the values $1$ at $1$ and $-1$ at $p$, and $\mathrm{ARH}$ is the product of their inverses; for a field the factors are those of $\zeta_K$ [11, 13]. Every prime multiplies the diagonal by its own factor (Lemma E).

*The hyperbola.* The vertex of the hyperbola $k\cdot q=n$ divides the lattice. Below it the elements of $LL(n)$ are consecutive columns $q$, and an entry of $\mathrm{RAMA}_K$ is a sum of many coefficients. Above it an entry is one coefficient or none [23, Lemma 3]. The rows of these matrices, their halves and their last entries are the subject of [11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22].

*The two mirrors.* The Euler product speaks of single coefficients and of the diagonal [27]; the Hadamard product speaks of the zeros, of their residues and of their Gram form [24, 25, 26]; the matrix translates between them [23, 28]. Read in the first mirror, an entry of $\mathrm{RAMA}_K$ is a sum over integers $k$; read in the second, a sum over zeros $\rho$. The correspondence, used throughout, is this.

- A column $q$ answers to a height $T$.
- A row $n$, with $L$ read as $\mathrm{bit}(n)$ and $2^{L}$ as $n$, answers to the line at the distance $\frac1L$ from the critical line.
- A term $k$ of a step answers to a zero $\rho$, and its coefficient $b_K(k)$ to the residue $r_\rho$.
- The diagonal, the sum of the squares of the coefficients, answers to the sum of the squares of the residues.
- A close pair of integers, $k<k'$ with $q\cdot k'<(q+1)\cdot k$, answers to a close pair of zeros, at a distance below $\frac2L$.
- The part of a row above the vertex of the hyperbola, where a step has one term, answers to the limit of large $L$, where every zero stands alone.
- The zeros are symmetric about the real axis, and the form over them is real (Lemma 3).
- The strip $q^{c}\le2^{L}$ of the first columns answers to the strip $T^{c}\le2^{L}$ of the lines closest to the critical line.

Lemmas 1 and E state the first mirror, Lemmas 2 and 3 the second. Section 3 states the one unproved statement (V) and the vortex around it, Theorem 1, with its two strips, Theorems H and Z. Section 4 says what (V) carries and what carries it; all of it rests on Lemma S, one inequality of Schwarz for threads. Section 5 is the scheme of all implications.

## 1. Notation

All symbols are defined here.

*Integers.* Square brackets are the integer part; $\ell(x)=\log_{2}(2+x)$ for real $x\ge0$. $K$ is a number field, $\zeta_K$ its zeta function, $b_K$ the sequence of the coefficients of $\frac{1}{\zeta_K}$, and $m$ the number of orbits of the Galois group on the pairs of embeddings of $K$. By [22, Section 3]: $m=1$ for the rational field; $m=2$ for a quadratic field; $m$ is the degree when $K$ is normal; and if $\zeta_K$ is the product of the powers $L_i(s)^{m_i}$ of the Artin $L$-functions $L_i$ of the irreducible characters, then $m$ is the sum of the squares $m_i^{2}$. For an integer $q\ge1$ and real $x\ge1$ the step $C_q(x)$ is the sum of $b_K(k)$ over the $k$ with $q\cdot k\le x<(q+1)\cdot k$, so that $C_q(n)=\mathrm{RAMA}_K(n,q)$; $Q_q(x)$ is the sum of $b_K(k)^{2}$ over the same $k$. For real $L\ge2$,
$$W_q(L)=\int_1^{\infty}C_q(x)^{2}\cdot x^{-2-\frac2L}\,dx,\qquad\mathcal{Q}_q(L)=\int_1^{\infty}Q_q(x)\cdot x^{-2-\frac2L}\,dx,\qquad F_K(L)=\sum_{k\ge1}b_K(k)^{2}\cdot k^{-1-\frac2L} .$$
By [23, Lemma 1] there are positive constants $c_F$, $B_F$ with
$$c_F\cdot L^{m}\le F_K(L)\le B_F\cdot L^{m},\qquad F_K(L)\cdot(q+1)^{-2-\frac2L}\le\mathcal{Q}_q(L)\le F_K(L)\cdot q^{-2-\frac2L} .$$

*The line.* $u=\frac1L$, and the line of $L$ is $\mathrm{Re}\,s=\frac12+u$. For a function $f$ and real $x$, $\lVert f\rVert_x^{2}$ is the integral of $\lvert f(\frac12+x+i\cdot t)\rvert^{2}$ over all real $t$. For real $T\ge1$,
$$J_K(T,L)=\int_{-T}^{T}\frac{dt}{\lvert\zeta_K(\frac12+u+i\cdot t)\rvert^{2}} .$$

*Zeros.* $\mathrm{RH}_K$ says that every zero of $\zeta_K$ with real part between 0 and 1 is a point $\rho=\frac12+i\cdot t_\rho$ with $t_\rho$ real. For a zero $\rho$ of the order $j$, $a_\rho$ is the coefficient of $(s-\rho)^{-j}$ in the principal part of $\frac{1}{\zeta_K}$; for a simple zero it is the residue $r_\rho=\frac{1}{\zeta_K'(\rho)}$. By the functional equation, on the critical line $\zeta_K(\frac12+i\cdot t)=e^{-i\cdot\mathrm{phase}_K(t)}\cdot Z_K(t)$ with real functions that are real analytic, $\mathrm{phase}_K$ odd and $Z_K$ even: $e^{-2\cdot i\cdot\mathrm{phase}_K(t)}$ is the value at $\frac12+i\cdot t$ of the quotient of $\zeta_K(s)$ by $\zeta_K(1-s)$, which has the absolute value 1 there and neither zeros nor poles [24, Lemma 3]. The weight is $e_T(s)=\exp\!\left(\frac{(s-\frac12)^{2}}{T^{2}}\right)$, so that $e_T(\rho)=\exp\!\left(-\frac{t_\rho^{2}}{T^{2}}\right)$ on the critical line. $P_T$ is the sum of the principal parts of $\frac{e_T}{\zeta_K}$ at the zeros, taken as the limit of [24, Theorem 1]; for simple zeros its terms are $\frac{e_T(\rho)\cdot r_\rho}{s-\rho}$. The Gram form is
$$\mathcal{G}_K(T,L)=\frac{1}{2\cdot\pi}\cdot\left(\lVert P_T\rVert_u^{2}+\lVert P_T\rVert_{-u}^{2}\right) .$$

*Threads.* A thread is a finite set of points of the critical line, each with an order and a principal part, a sum of numbers times powers $(s-\rho)^{-n}$ with $n$ up to the order; $P$ is the sum of its principal parts [25, 26]. For a point $\rho$ of the critical line, $\rho^{*}=\rho+2\cdot u$ is its mirror image in the line of $L$. For functions $f$, $g$ on the line of $L$, $\langle f,g\rangle$ is the integral of $f\cdot\overline{g}$ over the line, so that $\langle f,f\rangle=\lVert f\rVert_u^{2}$.

*The statements.* The letter $c$ is a real exponent; $B$, $G_0$, $G_1$ are constants.

> **(I)** $W_q(L)\le B\cdot\mathcal{Q}_q(L)$ for all integers $q\ge1$ and all $L\ge2$.
>
> **(I$_c$)** The same for the $q$, $L$ with $q^{c}\le2^{L}$.
>
> **(N)** $J_K(T,L)\le B\cdot T\cdot F_K(L)$ for all $T\ge1$ and $L\ge2$.
>
> **(G)** $\mathrm{RH}_K$ holds, and $\mathcal{G}_K(T,L)\le G_0\cdot T\cdot L^{m}$ for all $T\ge1$ and $L\ge2$.
>
> **(G$_c$)** $\mathrm{RH}_K$ holds, and the same bound holds for the $T$, $L$ with $T^{c}\le2^{L}$.
>
> **(V)** There is $c\ge1$ for which (G$_c$) holds.

For the rational field, with $z_c(\rho)$ the number of zeros $\rho'$ with $\lvert t_{\rho'}-t_\rho\rvert\cdot c\cdot\ell(\lvert t_\rho\rvert)<2$, the zero $\rho$ itself included:

> **(GH)** The hypothesis of Riemann holds, all zeros are simple, and $\sum_{0<t_\rho\le T}\lvert r_\rho\rvert^{2}\le G_1\cdot T$ for all $T\ge1$.
>
> **(GH$^{+}_{c}$)** The same with $\sum_{0<t_\rho\le T}\lvert r_\rho\rvert^{2}\cdot z_c(\rho)\le G_1\cdot T$.

> **(O)** All zeros of $\zeta$ with real part between 0 and 1 lie on the critical line and are simple; for every $T\ge1$ the series of $\frac{e_T(\rho)}{\lvert Z'(t_\rho)\rvert}$ converges; and there are $c\ge1$ and $G_0$ such that the sum of sines
> $$f_T(v)=2\cdot\sum_{t_\rho>0}e_T(\rho)\cdot\frac{\sin\left(t_\rho\cdot v+\mathrm{phase}(t_\rho)\right)}{Z'(t_\rho)}$$
> satisfies
> $$\int_{-\infty}^{\infty}f_T(v)^{2}\cdot e^{-\frac{2\cdot\lvert v\rvert}{L}}\,dv\ \le\ G_0\cdot T\cdot L\qquad\text{whenever }T^{c}\le2^{L} .$$

Here $\mathrm{phase}$ and $Z$ are $\mathrm{phase}_K$ and $Z_K$ for the rational field. (GH) is the upper half of the conjecture of Gonek and Hejhal [3, 4, 5]. At the height $t_\rho$ the mean spacing of the zeros is of the order of $\frac{1}{\ell(\lvert t_\rho\rvert)}$ [1, Theorem 9.4]; so $z_c(\rho)=1$ unless $\rho$ has a neighbour closer than about the $c$-th part of the spacing.

## 2. The two mirrors

**Lemma 1 (the integers).** Without hypothesis,
$$W_q(L)=\mathcal{Q}_q(L)+2\cdot\sum_{k<k'}b_K(k)\cdot b_K(k')\cdot w_q(k,k'),$$
where $w_q(k,k')$ is the integral of $x^{-2-\frac2L}$ over the $x$ with $q\cdot k'\le x<(q+1)\cdot k$. It is not negative, and it vanishes unless $q\cdot k'<(q+1)\cdot k$. No pair has such an $x$ below $q\cdot(q+1)$: there a step has at most one term [23, Lemma 3 and Remark 7].

**Lemma E (the Euler product).** Let $b$ be a real sequence with $b(1)=1$, $C_b$ and $W_b$ its step and its mean square in the column $q$, defined as for $b_K$, and suppose $W_b(L)$ finite. Let $p$ be a prime and $b'$ the Dirichlet product of $b$ with the sequence that is $1$ at $1$ and $-1$ at $p$. Then $C_{b'}(x)=C_b(x)-C_b\!\left(\frac xp\right)$ and
$$W_{b'}(L)=\left(1+p^{-1-\frac2L}\right)\cdot W_b(L)-2\cdot X_p(b),\qquad X_p(b)=\int_1^{\infty}C_b(x)\cdot C_b\!\left(\frac xp\right)\cdot x^{-2-\frac2L}\,dx .$$
$X_p(b)$ is a form over the pairs $k$, $k'$ with $q\cdot k<(q+1)\cdot p\cdot k'$ and $q\cdot p\cdot k'<(q+1)\cdot k$. Consequently, for the Möbius function $b_r$ of the products of the first $r$ primes $p_1,\dots,p_r$,
$$W_{b_r}(L)=\mathcal{Q}_{b_r}(L)-2\cdot\sum_{i\le r}X_{p_i}(b_{i-1})\cdot\prod_{i<k\le r}\left(1+p_k^{-1-\frac2L}\right),$$
with $b_0$ the sequence that is $1$ at $1$ and $0$ elsewhere, and $\mathcal{Q}_{b_r}$ the diagonal of $b_r$.

**Lemma 2 (the zeros).** Assume $\mathrm{RH}_K$, let all zeros be simple, and let the series of $e_T(\rho)\cdot\lvert r_\rho\rvert$ converge. Then
$$\frac{\mathcal{G}_K(T,L)}{L}=\sum_{\rho}e_T(\rho)^{2}\cdot\lvert r_\rho\rvert^{2}+2\cdot\sum_{t_\rho<t_{\rho'}}e_T(\rho)\cdot e_T(\rho')\cdot\mathrm{Re}\!\left(r_\rho\cdot\overline{r_{\rho'}}\right)\cdot\frac{4}{4+L^{2}\cdot(t_\rho-t_{\rho'})^{2}} .$$
The kernel lies between 0 and 1, and for every pair it tends to 0 as $L$ grows [24, Proposition 5].

**Lemma 3 (the real form).** Under the assumptions of Lemma 2, $\zeta_K(\frac12)$ is not 0, every residue is $r_\rho=\frac{i\cdot e^{i\cdot\mathrm{phase}_K(t_\rho)}}{Z_K'(t_\rho)}$, so that $\lvert r_\rho\rvert\cdot\lvert Z_K'(t_\rho)\rvert=1$, and
$$\mathcal{G}_K(T,L)=\int_{-\infty}^{\infty}f_T(v)^{2}\cdot e^{-\frac{2\cdot\lvert v\rvert}{L}}\,dv,\qquad f_T(v)=2\cdot\sum_{t_\rho>0}e_T(\rho)\cdot\frac{\sin\left(t_\rho\cdot v+\mathrm{phase}_K(t_\rho)\right)}{Z_K'(t_\rho)} .$$
At two consecutive zeros the numbers $Z_K'(t_\rho)$ have opposite signs.

In Lemmas 1 and 2 the left side is not negative; so twice the form over the pairs is at least minus the diagonal, and each of (I) and (G) is a bound on one side only. In both, the form over the pairs vanishes at one end: above the vertex of the hyperbola in Lemma 1, in the limit of large $L$ in Lemma 2. Lemma E is the first mirror read along the Euler product: every prime multiplies the diagonal by its factor, exactly, and all that is not diagonal is a sum of overlaps of a step with its own dilation. The mean square of the full sequence is at most the lower limit of the mean squares of the finite products [27, Theorem C]; so a bound of the sums of overlaps by the diagonal, uniform in $r$, would suffice for (I). For a general sequence such a bound is not necessary [27, Proposition G]; (I) concerns the limit. Lemma 3 shows why a close pair of zeros is harmless in the form and not in the diagonal: its two terms have denominators of opposite signs and nearly equal sines.

## 3. The one statement and the vortex

The unproved statement is (V). Everything else in this paper is proved.

**Theorem 1 (the vortex).** For every number field $K$ the following statements are equivalent:

(i) (V);

(ii) (G$_c$), for any one $c\ge1$, or for all;

(iii) (G);

(iv) $\mathrm{RH}_K$ and (N);

(v) (I);

(vi) (I$_c$), for any one $c\ge2$, or for all.

It rests on the two reductions to a strip:

**Theorem H (the strip of the columns).** Let $c\ge2$. Then (I$_c$) implies (I).

**Theorem Z (the strip of the heights).** Let $c\ge1$. Then (G$_c$) implies (I).

With the substitutions of Section 0: (vi) asks for the first $n^{\frac1c}$ columns of every row $n$, and (ii) for the heights up to $n^{\frac1c}$ on the line of the row $n$. With $c=2$, (vi) is the lower half of the lattice [27, Theorem D]. With $q=1$, (I) is a form, for a step, of the weak hypothesis of Mertens [1, Section 14.29]. With (v), the rows of $\mathrm{RAMA}_K$ are bounded in mean square by the exact order of the quadratic path [23, Theorem C and Proposition D].

## 4. What (V) carries, and what carries it

**Lemma S (one inequality of Schwarz for threads).** Let $P$ be the sum of a thread, $S$ a set of its points, $P_S$ the sum of the principal parts at the points of $S$, and $U(s)$ the product of $\frac{s-\rho'^{*}}{s-\rho'}$ over the points $\rho'$ outside $S$, each as often as its order. Let $g$ be a rational function with poles only in $S$ and $g(s)\cdot s$ bounded. Then, for every $L\ge2$,
$$\left\lvert\langle U\cdot g,P_S\rangle\right\rvert\ \le\ \lVert g\rVert_u\cdot\lVert P\rVert_u .$$

**Theorem 2 (what (V) carries).** Let (V) hold. Then:

(a) $\mathrm{RH}_K$ holds, and (G) holds with some constant $G_0$. For every zero $\rho$, of any order $j$, all $T\ge1$ and all $L\ge2$,
$$e_T(\rho)^{2}\cdot\lvert a_\rho\rvert^{2}\cdot v(\rho)\cdot L^{2\cdot j-1}\ \le\ 4^{j-1}\cdot2\cdot G_0\cdot T\cdot L^{m},$$
where $v(\rho)$ is the product of $\frac{L^{2}\cdot(t_\rho-t_{\rho'})^{2}}{4+L^{2}\cdot(t_\rho-t_{\rho'})^{2}}$ over the other zeros $\rho'$, with their multiplicities. Hence $2\cdot j-1\le m$ for every zero; so for the rational field and for a quadratic field all zeros are simple, and $\zeta_K(\frac12)$ is not 0.

(b) For a field all of whose zeros are simple, in particular for these two kinds of fields, (V) is: $\mathrm{RH}_K$, the simplicity of the zeros, and (G$_c$) for one $c\ge1$; whenever the series of Lemma 2 converges, (G$_c$) is then a bound for the Hermitian form of Lemma 2 in the residues, on the strip.

(c) For the rational field (GH) holds, with $G_1=2\cdot e^{2}\cdot G_0$; in the real form of Lemma 3 it says that the sum of $Z'(t_\rho)^{-2}$ over $0<t_\rho\le T$ is at most $G_1\cdot T$.

**Lemma M (two choices of $g$).** Assume (G). (i) The inequality of Theorem 2 (a) holds. (ii) For every finite set $S$ of simple zeros, all $T\ge1$ and all $L\ge2$,
$$\left(L-2\cdot g_S\right)\cdot\sum_{\rho\in S}e_T(\rho)^{2}\cdot\lvert r_\rho\rvert^{2}\cdot v_S(\rho)\ \le\ 2\cdot G_0\cdot T\cdot L^{m},$$
where $g_S$ is the largest, over $\rho\in S$, of the sums of $\frac{1}{\lvert t_\rho-t_{\rho'}\rvert}$ over the other $\rho'\in S$, and $v_S(\rho)$ is the product of $\frac{L^{2}\cdot(t_\rho-t_{\rho'})^{2}}{4+L^{2}\cdot(t_\rho-t_{\rho'})^{2}}$ over the zeros $\rho'$ outside $S$, with their multiplicities.

**Theorem 3 (what carries (V); the rational field).** For every $c\ge1$, (GH$^{+}_{c}$) implies (G$_{2c}$), hence (V). So for every $c\ge1$
$$\text{(GH}^{+}_{c}\text{)}\ \Longrightarrow\ \text{(V)}\ \Longrightarrow\ \text{(GH)} .$$

**Theorem 4 (the one statement for the rational field).** (O) holds if and only if (V) holds.

## 5. The scheme

Every arrow below is proved, here or in the cited papers; $K$ is any number field unless the rational field is named.

1. Statement (V) $\Longleftrightarrow$ (G$_c$) for every $c\ge1$ $\Longleftrightarrow$ (G): from right to left by inclusion; from (G$_c$) to (G) through (I), by Theorem Z and arrow 3.
2. Statement (G) $\Longleftrightarrow$ $\mathrm{RH}_K$ and (N): [24, Corollary 3].
3. $\mathrm{RH}_K$ and (N) $\Longleftrightarrow$ (I): [23, Theorem A].
4. Statement (I) $\Longleftrightarrow$ (I$_c$) for every $c\ge2$: from right to left by Theorem H.
5. Statement (V) $\Longrightarrow$ the order $j$ of every zero has $2\cdot j-1\le m$, with the bound of Theorem 2 (a) for its leading coefficient: Lemma S.
6. The rational field: (V) $\Longleftrightarrow$ (O), Theorem 4.
7. The rational field: (GH$^{+}_{c}$) $\Longrightarrow$ (V), Theorem 3.
8. The rational field: (V) $\Longrightarrow$ (GH), Theorem 2 (c).

In one line, for the rational field,
$$\text{(GH}^{+}_{c}\text{)}\ \Longrightarrow\ \text{(O)}\ \Longleftrightarrow\ \text{(V)}\ \Longleftrightarrow\ \text{(G)}\ \Longleftrightarrow\ \mathrm{RH}\text{ and (N)}\ \Longleftrightarrow\ \text{(I)}\ \Longleftrightarrow\ \text{(I}_c\text{)}\ \Longrightarrow\ \text{(GH)} .$$

*Not known.* Two arrows: whether (GH) implies (V), and whether (V) implies (GH$^{+}_{c}$) for some $c$. And the one node: (V) is not proved for any field.

*What (V) is.* For a general field: the hypothesis of Riemann and one inequality for the Gram form of the principal parts, asked only on the strip $T^{c}\le2^{L}$, for one exponent $c$, as large as one likes. For a field with simple zeros for which the series of Lemma 2 converges, Lemma 3 gives it the form of (O) with $\mathrm{phase}_K$, $Z_K$ and the bound $G_0\cdot T\cdot L^{m}$. For the rational field it is (O): one inequality for one real sum of sines over the zeros. In the first mirror the same statement is (I$_c$): a bound, by the diagonal, of the form over the close pairs of integers in the first columns of every row.

## 6. Proofs

*Proof of Lemmas 1 and 2.* Lemma 1 is [23, Remark 7]: the square of the step at $x$ is the sum of $b_K(k)\cdot b_K(k')$ over the pairs of its terms, a pair $k\le k'$ belongs to the step at $x$ exactly when $q\cdot k'\le x<(q+1)\cdot k$, and the pairs with $k=k'$ give $\mathcal{Q}_q(L)$. Lemma 2 is [24, Proposition 5 (a)], with the two terms of a pair $\rho$, $\rho'$ joined. $\square$

*Proof of Lemma E.* A term of the step of $b'$ at $x$ is $b(k)$ with $q\cdot k\le x<(q+1)\cdot k$, or $-b(k')$ with $q\cdot p\cdot k'\le x<(q+1)\cdot p\cdot k'$; this is the first formula, a case of [27, Lemma 1]. Square it and integrate: the substitution of $p\cdot x$ for $x$ gives $p^{-1-\frac2L}\cdot W_b(L)$ for the integral of $C_b\!\left(\frac xp\right)^{2}\cdot x^{-2-\frac2L}$, and the mixed term is $X_p(b)$, which is the sum of $b(k)\cdot b(k')$ times the integral of $x^{-2-\frac2L}$ over the common part of the two intervals. For the last formula note that $b_r$ is $b_{r-1}$ multiplied in this way by $p_r$, that the diagonal of $b_r$ is the diagonal of $b_{r-1}$ times $1+p_r^{-1-\frac2L}$, because the terms of $b_r$ are the terms $k$ of $b_{r-1}$ and the terms $p_r\cdot k$, all with the square 1, and that $W_{b_0}=\mathcal{Q}_{b_0}$; then use induction on $r$. $\square$

*Proof of Lemma 3.* Put $D(t)=\zeta_K(\frac12+i\cdot t)=e^{-i\cdot\mathrm{phase}_K(t)}\cdot Z_K(t)$. Then $D'(t)=i\cdot\zeta_K'(\frac12+i\cdot t)$, and at a zero $D'(t_\rho)=e^{-i\cdot\mathrm{phase}_K(t_\rho)}\cdot Z_K'(t_\rho)$ [25, proof of Proposition 8]; this gives $r_\rho$. Since $Z_K$ is even, a zero at $t=0$ would have an even order; so $\zeta_K(\frac12)$ is not 0, and the zeros come in pairs $t_\rho$, $-t_\rho$. The function $\mathrm{phase}_K$ is odd and $Z_K'$ is odd, so the two terms of the sum $R_T(v)$ of [24, Proposition 5 (a)] for such a pair are $\frac{i\cdot e^{i\cdot A}}{Z_K'(t_\rho)}$ and $\frac{i\cdot e^{-i\cdot A}}{-Z_K'(t_\rho)}$ times $e_T(\rho)$, with the angle $A=t_\rho\cdot v+\mathrm{phase}_K(t_\rho)$; their sum is $-2\cdot e_T(\rho)\cdot\frac{\sin A}{Z_K'(t_\rho)}$. So $R_T=-f_T$, and the formula is that of [24, Proposition 5 (a)]. The real function $Z_K$ changes its sign at every simple zero; so its derivative has opposite signs at consecutive zeros. $\square$


*Proof of Theorem H.* Let $q^{c}>2^{L}$, so $q\ge2$, and let $L_1>L$ be the number with $2^{L_1}=q^{c}$. Divide the integral for $W_q(L)$ at $x=q^{2}$. For $x<q\cdot(q+1)$ the step has at most one term and $C_q(x)^{2}=Q_q(x)$ [23, Lemma 3]; so the part below the cut is at most $\mathcal{Q}_q(L)$. Above the cut $x\ge q^{2}$ and
$$x^{-\frac2L}=x^{-\frac{2}{L_1}}\cdot x^{-\left(\frac2L-\frac{2}{L_1}\right)}\le x^{-\frac{2}{L_1}}\cdot q^{-\frac4L}\cdot q^{\frac{4}{L_1}},\qquad q^{\frac{4}{L_1}}=2^{\frac4c}\le4 .$$
So that part is at most $4\cdot q^{-\frac4L}\cdot W_q(L_1)$. The pair $q$, $L_1$ satisfies $q^{c}\le2^{L_1}$, and (I$_c$) gives $W_q(L_1)\le B\cdot\mathcal{Q}_q(L_1)\le B\cdot B_F\cdot L_1^{m}\cdot q^{-2}$. On the other hand $\mathcal{Q}_q(L)\ge F_K(L)\cdot(q+1)^{-2-\frac2L}\ge\frac{c_F}{8}\cdot L^{m}\cdot q^{-2-\frac2L}$. The quotient of the part above the cut by $\mathcal{Q}_q(L)$ is therefore at most
$$\frac{32\cdot B\cdot B_F}{c_F}\cdot y^{m}\cdot q^{-\frac2L},\qquad y=\frac{L_1}{L},\qquad q^{-\frac2L}=2^{-\frac{2\cdot y}{c}} .$$
Write $y=\frac{c\cdot m}{2}\cdot w$; since $w\le2^{w}$, $y^{m}\cdot2^{-\frac{2\cdot y}{c}}=\left(\frac{c\cdot m}{2}\right)^{m}\cdot w^{m}\cdot2^{-m\cdot w}\le\left(\frac{c\cdot m}{2}\right)^{m}$. So (I) holds with the constant $B+1+\frac{32\cdot B\cdot B_F}{c_F}\cdot\left(\frac{c\cdot m}{2}\right)^{m}$. $\square$

*Proof of Theorem Z.* Assume (G$_c$). The letters $B_1,\dots,B_6$ are constants that depend on $K$, $G_0$ and $c$.

*Step 1: inside the strip.* By [24, Theorem 2 (a)], $J_K(T,L)\le B_1\cdot T\cdot L^{m}$ whenever $T^{c}\le2^{L}$.

*Step 2: outside the strip.* Let $T^{c}>2^{L}$ and let $L'$ be the number with $2^{L'}=T^{c}$; so $L'>L$, and with $u'=\frac{1}{L'}$ the line of $L'$ lies between the critical line and the line of $L$. Put $f=\frac{e_T}{\zeta_K}$. Under $\mathrm{RH}_K$ it is analytic on the closed strip between the line of $L'$ and the line $\mathrm{Re}\,s=2$, and there $\lvert f(s)\rvert$ is at most $\exp\!\left(\frac{3-t^{2}}{T^{2}}\right)$ times a power of $2+\lvert t\rvert$ [24, Lemma 2 (b)]. The formula of Cauchy [2, Theorem 10.15] on rectangles in this strip, whose horizontal sides tend to infinity, gives for $s$ on the line of $L$
$$f(s)=\frac{1}{2\cdot\pi\cdot i}\int_{\mathrm{Re}\,z=2}\frac{f(z)}{z-s}\,dz-\frac{1}{2\cdot\pi\cdot i}\int_{\mathrm{Re}\,z=\frac12+u'}\frac{f(z)}{z-s}\,dz,$$
both lines directed upwards. Each integral is an integral of Cauchy between parallel lines, which does not increase the mean square [24, Lemma 4]. Hence
$$\lVert f\rVert_{u}\le\lVert f\rVert_{\frac32}+\lVert f\rVert_{u'} .$$
On the line $\mathrm{Re}\,s=2$, $\lvert\zeta_K(s)\rvert^{-1}\le\zeta_K(2)$, so $\lVert f\rVert_{\frac32}^{2}\le B_2\cdot T$. By [24, Theorem 1], $\lVert f\rVert_{u'}^{2}\le2\cdot\lVert P_T\rVert_{u'}^{2}+B_2\cdot T\le4\cdot\pi\cdot\mathcal{G}_K(T,L')+B_2\cdot T$, with $B_2$ enlarged if necessary, and the pair $T$, $L'$ satisfies $T^{c}\le2^{L'}$. Since $\lvert e_T\rvert^{2}\ge e^{-2}$ on the part $\lvert t\rvert\le T$ of the line of $L$,
$$J_K(T,L)\le e^{2}\cdot\lVert f\rVert_u^{2}\le B_3\cdot T\cdot\left(c\cdot\log_2T\right)^{m}\qquad\text{for }T^{c}>2^{L} .$$

*Step 3: the columns.* Let $q^{c}\le2^{L}$. Under $\mathrm{RH}_K$, by [23, proof of Theorem A],
$$W_q(L)\le\frac{q^{-1-\frac2L}}{2\cdot\pi}\cdot\left(\frac{J_K(q,L)}{q^{2}}+4\cdot\sum_{j\ge0}\frac{J_K(2^{j+1}\cdot q,L)}{4^{j}\cdot q^{2}}\right) .$$
For a height $T=2^{j+1}\cdot q$, or $T=q$, inside the strip, Step 1 applies. For a height $T=2^{j+1}\cdot q$ outside it, Step 2 applies, and $c\cdot\log_2T=c\cdot(j+1)+c\cdot\log_2q\le c\cdot(j+1)+L\le(c\cdot(j+1)+1)\cdot L$. In both cases $J_K(2^{j+1}\cdot q,L)\le B_4\cdot2^{j+1}\cdot q\cdot(j+2)^{m}\cdot L^{m}$, and the series of $\frac{(j+2)^{m}}{2^{j}}$ converges. So $W_q(L)\le B_5\cdot L^{m}\cdot q^{-2-\frac2L}\le B_6\cdot\mathcal{Q}_q(L)$. This is (I$_c$), and for $c<2$ it contains (I$_2$).

*Step 4.* Theorem H gives (I). $\square$

*Proof of Theorem 1.* (iv) and (v) are equivalent by [23, Theorem A], and (iii) and (iv) by [24, Corollary 3]. (iii) contains (G$_c$) for every $c$, each of these contains (i), and (i) implies (v) by Theorem Z. (v) contains (I$_c$) for every $c$, and each of these implies (v) by Theorem H. $\square$

*Proof of Lemma S.* On the line of $L$ the absolute values of $s-\rho'$ and $s-\rho'^{*}$ are equal [26, Lemma 2], so $\lvert U\rvert=1$ there and $\lVert U\cdot g\rVert_u=\lVert g\rVert_u$. The inner product on that line of a function $w$, analytic on the closed half-plane to its right with $w(s)\cdot s$ bounded, with $(s-\rho')^{-n}$ is, up to the sign, $\frac{2\cdot\pi}{(n-1)!}$ times the derivative of the order $n-1$ of $w$ at $\rho'^{*}$ [26, Lemmas 1 and 2]. The function $f=U\cdot g$ is of that kind, and it has at $\rho'^{*}$, for every point $\rho'$ outside $S$, a zero of the order of $\rho'$. So its inner product with the principal part at $\rho'$ is 0, and $\langle f,P_S\rangle=\langle f,P\rangle$. The inequality of Schwarz gives the claim. $\square$

*Proof of Lemma M.* Let $Y$ be larger than the heights of $S$. Apply Lemma S to the thread of the zeros with $\lvert t_\rho\rvert<Y$, with the principal parts of $\frac{e_T}{\zeta_K}$; its sum is $P_{T,Y}$. Along the sequence of [24, Theorem 1], $\lVert P_{T,Y}\rVert_u^{2}$ tends to $\lVert P_T\rVert_u^{2}$ [26, Lemma 3], at most $2\cdot\pi\cdot G_0\cdot T\cdot L^{m}$ by (G).

*Part (i).* $S$ is one zero $\rho$ of the order $j$, and $g(s)=\frac{(s-\rho^{*})^{j-1}}{(s-\rho)^{j}}$. On the line $\lvert g(s)\rvert=\frac{1}{\lvert s-\rho\rvert}$, so $\lVert g\rVert_u^{2}=\pi\cdot L$. The function $f=U\cdot g$ has at $\rho^{*}$ a zero of the order $j-1$; so only the leading term of the principal part at $\rho$ counts, and the derivative of the order $j-1$ of $f$ at $\rho^{*}$ is $(j-1)!\cdot U(\rho^{*})\cdot(2\cdot u)^{-j}$. Hence the inner product has the absolute value $2\cdot\pi\cdot e_T(\rho)\cdot\lvert a_\rho\rvert\cdot\lvert U(\rho^{*})\rvert\cdot(2\cdot u)^{-j}$. Its square divided by $\pi\cdot L$ is $\pi\cdot L^{2\cdot j-1}\cdot e_T(\rho)^{2}\cdot\lvert a_\rho\rvert^{2}\cdot\lvert U(\rho^{*})\rvert^{2}$ divided by $4^{j-1}$, and $\lvert U(\rho^{*})\rvert^{2}$ is the product of $\frac{(t_\rho-t_{\rho'})^{2}}{4\cdot u^{2}+(t_\rho-t_{\rho'})^{2}}$ over the other zeros below $Y$, at least $v(\rho)$.

*Part (ii).* $S$ consists of simple zeros, and $g$ is the sum over $\rho\in S$ of $\frac{d_\rho}{s-\rho}$ with $d_\rho=e_T(\rho)\cdot r_\rho\cdot\overline{U(\rho^{*})}$. With $f=U\cdot g$, the inner product of $f$ with the term of $P_S$ at $\rho$ is $\overline{e_T(\rho)\cdot r_\rho}\cdot2\cdot\pi\cdot U(\rho^{*})\cdot g(\rho^{*})$, which is the inner product of $g$ with $\frac{d_\rho}{s-\rho}$; so $\langle f,P_S\rangle=\lVert g\rVert_u^{2}$, and $\lVert g\rVert_u\le\lVert P_{T,Y}\rVert_u$. By [24, Lemma 1], $\lVert g\rVert_u^{2}$ is the sum over $\rho$, $\rho'$ in $S$ of $d_\rho\cdot\overline{d_{\rho'}}\cdot\frac{2\cdot\pi}{2\cdot u+i\cdot(t_{\rho'}-t_\rho)}$. The terms with $\rho=\rho'$ give $\pi\cdot L\cdot\sum\lvert d_\rho\rvert^{2}$; in the others the fraction is at most $\frac{2\cdot\pi}{\lvert t_\rho-t_{\rho'}\rvert}$ in absolute value and $\lvert d_\rho\cdot d_{\rho'}\rvert\le\frac12\cdot\left(\lvert d_\rho\rvert^{2}+\lvert d_{\rho'}\rvert^{2}\right)$. So $\lVert g\rVert_u^{2}\ge\pi\cdot(L-2\cdot g_S)\cdot\sum_{\rho\in S}\lvert d_\rho\rvert^{2}$, and $\lvert U(\rho^{*})\rvert^{2}\ge v_S(\rho)$. $\square$

*Proof of Theorem 2.* By Theorem 1, (G) holds. (a) $\mathrm{RH}_K$ is part of (G), and the inequality is Lemma M (i). For a fixed $T$ let $L$ grow: $v(\rho)$ tends to 1, because the sum of $(t_\rho-t_{\rho'})^{-2}$ over the other zeros converges [24, Lemma 2 (a)], and $a_\rho$ is not 0; so the exponent $2\cdot j-1$ is at most $m$. This is the bound of [23, Proposition E]. A zero at $\frac12$ has an even order, because $Z_K$ is even; so a field all of whose zeros are simple has none there. (b) is Theorem 1 once the zeros are simple, and they are simple for the two kinds of fields by (a). (c) For the rational field $m=1$ and the zeros are simple by (a). Divide the inequality of Lemma M (ii) by $L$ and let $L$ tend to infinity: $\frac{g_S}{L}$ tends to 0 and every $v_S(\rho)$ to 1 [26, Theorem B and the proof of Corollary D]. So the sum of $e_T(\rho)^{2}\cdot\lvert r_\rho\rvert^{2}$ over $S$ is at most $2\cdot G_0\cdot T$ for every finite $S$, and $e_T(\rho)^{2}\ge e^{-2}$ for $\lvert t_\rho\rvert\le T$. $\square$

*Proof of Theorem 3.* Assume (GH$^{+}_{c}$); the same bound holds over the zeros with $t_\rho<0$, which are the conjugates. Let $T^{2\cdot c}\le2^{L}$. For a finite $Y$ the Gram form of the terms with $\lvert t_\rho\rvert<Y$ is the integral of $\lvert h_Y(v)\rvert^{2}\cdot e^{-\frac{2\cdot\lvert v\rvert}{L}}$ over all real $v$, where $h_Y(v)$ is the sum of $e_T(\rho)\cdot r_\rho\cdot e^{i\cdot t_\rho\cdot v}$ [24, Lemma 1]. On the window between $j\cdot L$ and $(j+1)\cdot L$ the weight is at most $e^{2-2\cdot\lvert j\rvert}$, and the lemma of the window [23, Lemma 4 and the proof of Theorem G] gives, after summation over $j$, at most $40\cdot L$ times the sum of $e_T(\rho)^{2}\cdot\lvert r_\rho\rvert^{2}\cdot z(\rho,L)$, where $z(\rho,L)$ is the number of zeros $\rho'$ with $\lvert t_{\rho'}-t_\rho\rvert\cdot L<2$. By [24, Proposition 5 (b)] the same bound holds for $\mathcal{G}_{\mathbb{Q}}(T,L)$, with the sum over all zeros.

*The zeros with $2+\lvert t_\rho\rvert\le T^{2}$.* Here $c\cdot\ell(\lvert t_\rho\rvert)\le2\cdot c\cdot\log_2T\le L$, so $z(\rho,L)\le z_c(\rho)$. Let $H(t)$ be the sum of $\lvert r_\rho\rvert^{2}\cdot z_c(\rho)$ over $\lvert t_\rho\rvert\le t$; it is at most $2\cdot G_1\cdot t$ for $t\ge1$ and vanishes for $t<1$. Summation by parts gives for the sum of $e_T(\rho)^{2}\cdot\lvert r_\rho\rvert^{2}\cdot z_c(\rho)$ over all zeros the integral of $H(t)\cdot\frac{4\cdot t}{T^{2}}\cdot\exp\!\left(-\frac{2\cdot t^{2}}{T^{2}}\right)$, at most $2\cdot G_1\cdot T$, because $\int_0^{\infty}4\cdot y^{2}\cdot e^{-2\cdot y^{2}}\,dy<1$.

*The zeros with $2+\lvert t_\rho\rvert>T^{2}$.* Here $z(\rho,L)$ is at most the number of zeros with $\lvert t_{\rho'}-t_\rho\rvert\le1$, at most $A_0\cdot\ell(\lvert t_\rho\rvert)$ with a constant $A_0$ [1, Theorem 9.2]. Moreover $t_\rho^{2}\ge\frac12\cdot\lvert t_\rho\rvert\cdot T^{2}$: for $T\ge2$ because $\lvert t_\rho\rvert\ge T^{2}-2\ge\frac12\cdot T^{2}$, and for $T<2$ because $\lvert t_\rho\rvert\ge2\ge\frac12\cdot T^{2}$. So $\exp\!\left(-\frac{t_\rho^{2}}{T^{2}}\right)\cdot\ell(\lvert t_\rho\rvert)\le\exp\!\left(-\frac{\lvert t_\rho\rvert}{2}\right)\cdot\ell(\lvert t_\rho\rvert)\le2$, and the sum over these zeros is at most $2\cdot A_0$ times the sum of $\exp\!\left(-\frac{t_\rho^{2}}{T^{2}}\right)\cdot\lvert r_\rho\rvert^{2}$ over all zeros, which by the same summation by parts, with $z_c\ge1$, is at most $2\cdot G_1\cdot T$.

Together $\mathcal{G}_{\mathbb{Q}}(T,L)\le80\cdot(1+2\cdot A_0)\cdot G_1\cdot T\cdot L$ on the strip $T^{2\cdot c}\le2^{L}$. This is (G$_{2c}$), hence (V); and (V) gives (GH) by Theorem 2 (c). $\square$

*Proof of Theorem 4.* Let (O) hold. By Lemma 3 the integral of (O) is $\mathcal{G}_{\mathbb{Q}}(T,L)$, so (O) contains (G$_c$), which is (V). Conversely let (V) hold. Then (G) holds by Theorem 1, the zeros are simple by Theorem 2 (a), and (GH) holds by Theorem 2 (c). By the inequality of Schwarz the square of the sum of $e_T(\rho)\cdot\lvert r_\rho\rvert$ is at most the sum of $\exp\!\left(-\frac{t_\rho^{2}}{T^{2}}\right)\cdot\lvert r_\rho\rvert^{2}$ times the sum of $\exp\!\left(-\frac{t_\rho^{2}}{T^{2}}\right)$; the first is finite by (GH) and summation by parts, as in the proof of Theorem 3, and the second by [1, Theorem 9.2]. Lemma 3 then gives the formula, and (G) the bound, for every $c$. $\square$

## 7. Remarks

**(1) The two strips are one.** Theorem H uses of $b_K$ only that its diagonal grows regularly, and holds for every such sequence [27]. In its proof the weight $x^{-\frac2L}$ of the row is, above the vertex of the hyperbola, so much smaller than the weight of the longer row $L_1$ that the edge $q^{c}=2^{L_1}$ pays the remainder; the exponent enters only the constant. In the proof of Theorem Z the mean square of $\frac{e_T}{\zeta_K}$ far from the critical line is bounded by its mean square near it, by the formula of Cauchy alone. Under the substitution of $q$ for $T$ the two arguments are the same reduction, once among the integers and once among the zeros.

**(2) What the strip means among the zeros.** On the strip $T^{c}\le2^{L}$ the distance $\frac1L$ is at most $\frac{1}{c\cdot\log_2T}$, below the $c$-th part of the mean spacing of the zeros at the height $T$. There the kernel of Lemma 2 is small except for the pairs closer than about $\frac{2}{c\cdot\log_2T}$. In such a pair the two residues are large and nearly opposite, and the form attaches to the pair one finite number [24, Remark 1], [26, Corollary E].

**(3) All fields.** For the rational field the inequality of Theorem 2 (a) has $j=1$ and $m=1$, the powers of $L$ cancel, and what is left is a bound for a single residue [26, Corollary D]. For every other field $2\cdot j-1<m$ is possible, and the inequality then bounds $\lvert a_\rho\rvert^{2}$ only together with $v(\rho)$, that is, together with the distances from $\rho$ to the other zeros [26, Corollary E]. In the factorization of $\zeta_K$ into the powers $L_i^{m_i}$, a zero of $L_i$ which is simple and is neither a zero nor a pole of another factor is a zero of $\zeta_K$ of the order $m_i$, with $a_\rho$ the product of $L_i'(\rho)^{-m_i}$ and of the $L_k(\rho)^{-m_k}$ of the other factors; and $2\cdot m_i-1\le m_i^{2}\le m$ always. So Theorem 2 (a) allows exactly the orders that the factorization prescribes when every factor has simple zeros of its own, and for a normal field with an abelian group, where all $m_i=1$ and $m$ is the degree, (V) is a statement on simple zeros in the sense of Theorem 2 (b) whenever no two factors have a common zero. For such a field of degree at least 3 the bound $2\cdot j-1\le m$ does not exclude a common zero of two factors: there the simplicity of the zeros is not a consequence of (V). A multiple zero is also a limit of close simple ones: for distinct points $\rho_1,\dots,\rho_j$ of the critical line the reciprocal of the product of the $s-\rho_i$ is a sum of simple fractions, and it tends to $(s-\rho)^{-j}$ in every norm $\lVert\cdot\rVert_u$ when all the points tend to $\rho$; on the line of $L$ two zeros closer than $\frac1L$ act as one double zero [23, Remark 3].

**(4) Between (GH) and (GH$^{+}_{c}$).** The two sums differ by the sum of $\lvert r_\rho\rvert^{2}\cdot(z_c(\rho)-1)$, which contains only the zeros with a neighbour closer than $\frac{2}{c\cdot\ell(\lvert t_\rho\rvert)}$; for a fixed zero it vanishes once $c$ is large. Theorem 3 holds for every $c$, with a constant that depends on $c$. Whether (V) implies (GH$^{+}_{c}$) for some $c$ is not known: (V) sees a close pair through one number, and (GH$^{+}_{c}$) through two separate squares. For the rational field the simplicity of the zeros is necessary for (V) and not sufficient: (GH) is a bound on the sizes of the residues, and it does not follow from simplicity.

**(5) What is known about the two ends.** The conjecture of Gonek and Hejhal gives for the sum of (GH) the exact order $T$ [3, 4]; with the hypothesis of Riemann it implies the weak hypothesis of Mertens [5]. Lower bounds of that order are proved under hypotheses on the zeros [3, 7]. Upper bounds are not: under the hypothesis of Riemann, and only over the zeros separated from all others by at least a fixed part of the mean spacing, the bound of [9] for the same sum is a power of $T$ with any exponent above $\frac32$, and it is said there that the hypothesis and the simplicity of the zeros do not suffice for the full sum, because small gaps between zeros must be bounded from below. This agrees with Remarks 2 and 4. For the mean square of $\frac{1}{\zeta}$ itself the order of (N) is proved, under the hypothesis, only far from the line against the spacing of the zeros [8, 10]; by Theorem Z that range is not the one that decides.

**(6) What is known in the first mirror.** For an arbitrary sequence the form of Lemma 1 is bounded by the diagonal with the factor $1+\frac{x}{q\cdot(q+1)}$ [22, Lemma 5]; (I) says that for $b_K$ the factor is a constant, in every column. For the Möbius function it is known that its sums cancel in almost all short intervals [6]; (I) asks for a cancellation of the order of the length of the interval, in a mean over all scales. Along the Euler product the mean square is a product of averages of the factors [27, Theorems A, B and C].

**(7) Where the hypothesis is a theorem.** Over the polynomials of a finite field the hypothesis of Riemann holds, and the counterpart of (V) does not follow from it: for a field whose number of elements is a square there is a character whose $L$-function is a perfect power, a multiple zero, and the mean square of a step then exceeds its diagonal by a power of the degree [20, Theorem 3], [23, Remarks 5 and 6]. So (V) is more than the hypothesis, and what it adds begins with Theorem 2 (a). At the other end, for a sequence carried by the powers of one number, such as a single Euler factor, no two terms form a close pair, and by Lemma 1 the mean square of every step is its diagonal exactly.

**(8) What is not proved.** (V) is not proved for any field, and neither is (GH) or (GH$^{+}_{c}$). Lemmas 1, E, 2, 3, S and M and Theorems H, Z, 1, 2, 3 and 4 are proved; they are implications around (V).

## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] W. Rudin, *Real and Complex Analysis*, third edition, McGraw-Hill, 1987.

[3] S. M. Gonek, On negative moments of the Riemann zeta-function, *Mathematika* 36 (1989), 71–88. Quoted after [5].

[4] D. A. Hejhal, On the distribution of $\log\lvert\zeta'(\frac12+i\cdot t)\rvert$, in *Number Theory, Trace Formulas and Discrete Groups*, Academic Press, 1989. Quoted after [5].

[5] N. Ng, The distribution of the summatory function of the Möbius function, *Proceedings of the London Mathematical Society* (3) 89 (2004), 361–389. https://arxiv.org/abs/math/0310381

[6] K. Matomäki and M. Radziwiłł, Multiplicative functions in short intervals, *Annals of Mathematics* 183 (2016), 1015–1056. https://arxiv.org/abs/1501.04585

[7] W. Heap, J. Li and J. Zhao, Lower bounds for discrete negative moments of the Riemann zeta function. https://arxiv.org/abs/2003.09368

[8] H. M. Bui and A. Florea, Negative moments of the Riemann zeta-function, *Journal für die reine und angewandte Mathematik* (2024), DOI 10.1515/crelle-2023-0091. https://arxiv.org/abs/2302.07226

[9] H. M. Bui, A. Florea and M. B. Milinovich, Negative discrete moments of the derivative of the Riemann zeta-function. https://arxiv.org/abs/2310.03949

[10] H. M. Bui, A. Florea and A. Heycock, Small values of the Riemann zeta-function near the critical line. https://arxiv.org/abs/2610.27591

[11] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[12] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[13] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[14] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[15] L. Lasić and Claude ("Oblak"), Nepo, Croats Are Breaking Through to the Centre of the R.H. Mine: Roll Up Your Sleeves, rStation Paper 224. https://rstation.ai/problems/riemann_hypothesis/papers/224

[16] L. Lasić and Claude ("Oblak"), Croatian Diamant, rStation Paper 227. https://rstation.ai/problems/riemann_hypothesis/papers/227

[17] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[18] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[19] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[20] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[21] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[22] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[23] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[24] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[25] L. Lasić and Claude ("Oblak"), From Pythagoras through Leibniz–Newton to Konavle Embroidery, rStation Paper 276. https://rstation.ai/problems/riemann_hypothesis/papers/276

[26] L. Lasić and Claude ("Oblak"), Croatian Duality at a Zero: the Blaschke Product of the Zeros and a Law of Repulsion, rStation Paper 282. https://rstation.ai/problems/riemann_hypothesis/papers/282

[27] L. Lasić and Claude ("Oblak"), Croatian Duality: the Lower Half of the Lattice Decides, rStation Paper 285. https://rstation.ai/problems/riemann_hypothesis/papers/285

[28] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126
