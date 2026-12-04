# Croatian Kernel

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an AI model made by Anthropic: symbiosis with the first author.

## Abstract

For a number field $K$, the mean square $W_q(L)$ of column $q$ of the matrix $\mathrm{RAMA}_K$ is, under the hypothesis of Riemann for $\zeta_K$, an integral over a vertical line of $\lvert\zeta_K\rvert^{-2}$ against a weight. The weight is a law of cosines: a constant and a kernel of Fejér. Against the measure of Lebesgue it integrates exactly to the diagonal $\mathcal{Q}_q(L)$ of the column. From this we prove an estimate with constant 1: if the integral of $\lvert\zeta_K\rvert^{-2}$ up to the height $T$ has its expected constant in a window of heights around $q$, then $W_q(L)$ equals $\mathcal{Q}_q(L)$ up to an explicit error. With the asymptotic formula of Bui and Florea for the negative second moment this gives a consequence of the hypothesis of Riemann alone: for the integers and every fixed $L$, the quotient of $W_q(L)$ and $\mathcal{Q}_q(L)$ tends to 1 as $q$ grows. The regime in which $L$ grows with $q$ is described, with what is missing there. Further: the constant of the window is tied to the residues at the zeros, where for the integers it is the constant conjectured by Gonek and Hejhal; the sum of the square roots of the diagonals of a row is, for the integers, the function of Dirichlet at the root, up to a bounded multiple of the root; and the part of the rows carried by a set of columns is bounded in a weighted sum over the rows. All statements on rows are statements on such weighted sums; none is a statement on a single row. A conjecture on the limit, in the same averaged sense, is stated and is not proved.

## 0. God made the integers.

Five functions and one matrix carry everything that follows. Each is defined here, with what it measures.

**bit.** $\mathrm{bit}(n)$ is the number of digits of $n$ written in base 2. It measures how long the number is, not how large; it is the only measure of size used here.

**LL.** $LL(n)$ is the set of the distinct values of $\left[\frac nk\right]$ for $1\le k\le n$, in increasing order; $\mathrm{length}(LL(n))$ is the number of its elements, and $h(n)$ is the largest integer with $h(n)^{2}\le n$. $LL(n)$ is what the integer $n$ can see of the integers below it: the lattice of its hyperbola.

**Dir.** $\mathrm{Dirichlet}(n)$ is the sum of $\left[\frac nk\right]$ over $1\le k\le n$: the number of points $(k,q)$ with positive integer coordinates and $k\cdot q\le n$. It counts the integers under the hyperbola of $n$.

**Mer.** $\mathrm{Mertens}(n)$ is the sum of the function of Möbius over $1\le k\le n$. It is the account that the hyperbola keeps of the signs of the integers.

**Kon.** For a sequence $a_1,a_2,a_3,\dots$, $\mathrm{Konavle}(a)$ is the matrix that has in row $n$ and column $q$ the sum of $a_k$ over the $k$ with $\left[\frac nk\right]=q$. With $\mathrm{SUM}(b)(n)$ the sum of $b_k$ over $k\le n$, and $a*b$ the convolution of Dirichlet,
$$\mathrm{Konavle}(a)\cdot\mathrm{SUM}(b)=\mathrm{SUM}(a*b).$$
(The matrices are from [8]; the law is from [24].)
$\mathrm{Konavle}$ lays a sequence along the hyperbola: a row is a hyperbola, a column is a step of it. $\mathrm{ARH}=\mathrm{Konavle}(1,1,1,\dots)$ counts the terms of each step, and $\mathrm{RAMA}=\mathrm{Konavle}(\mu)$ adds their signs. For a field $K$, $\mathrm{RAMA}_K=\mathrm{Konavle}(b_K)$ with $b_K$ the coefficients of $\frac{1}{\zeta_K}$ [10, 17].

**The quantities of this paper.** $A_K(n)$ is the sum of the absolute values of row $n$ of $\mathrm{RAMA}_K$, the *path* of [17]; for the integers it is the last row of [9, 11]. $S_K(n,q)$ is the sum of $b_K(k)^{2}$ over the step $q$ of row $n$, the *diagonal* of the step. $D_K(n)$ is the sum over $q\le h(n)$ of $S_K(n,q)^{\frac12}$. For $K=\mathbb{Q}$ we drop the index: $S(n,q)$ is the number of the $k$ of the step that have no square divisor, and $D(n)$ the sum of $S(n,q)^{\frac12}$ over $q\le h(n)$.

## 1. Notation and the statements used

$K$ is a number field and $b_K(k)$ are the coefficients of $\frac{1}{\zeta_K(s)}=\sum_kb_K(k)\cdot k^{-s}$. For $L\ge1$ put $\sigma=\frac12+\frac1L$ and $s=\sigma+i\cdot t$. The *step* is $C_q(x)$, the sum of $b_K(k)$ over the $k$ with $q\cdot k\le x<(q+1)\cdot k$; at an integer $x=n$ it is $\mathrm{RAMA}_K(n,q)$. Its *mean square* and its *diagonal* are
$$W_q(L)=\int_1^{\infty}C_q(x)^{2}\cdot x^{-2\cdot\sigma-1}\,dx,\qquad\mathcal{Q}_q(L)=\frac{F_K(L)}{2\cdot\sigma}\cdot\left(q^{-2\cdot\sigma}-(q+1)^{-2\cdot\sigma}\right),\qquad F_K(L)=\sum_kb_K(k)^{2}\cdot k^{-2\cdot\sigma}.$$
$J_K(T,L)$ is the integral of $\lvert\zeta_K(\sigma+i\cdot t)\rvert^{-2}$ over $-T\le t\le T$. The number $m$ is the order of the pole at $s=1$ of the series $\sum_kb_K(k)^{2}\cdot k^{-s}$ [17, Section 3]; for the integers $m=1$ and $F_{\mathbb{Q}}(L)=\frac{\zeta(2\cdot\sigma)}{\zeta(4\cdot\sigma)}$. For a column $q$: $v$ is the integral of $\frac{dy}{y}$ from $q$ to $q+1$, $g$ is the positive number with $g^{2}=q\cdot(q+1)$, and $z=q^{-\sigma}-(q+1)^{-\sigma}$.

The *hypothesis of the field* is the hypothesis of Riemann for $\zeta_K$. Statement **(I)** is: there is $B$ with $W_q(L)\le B\cdot\mathcal{Q}_q(L)$ for all $q\ge1$ and all $L\ge2$. Statement **(N)** is: there is $B$ with $J_K(T,L)\le B\cdot T\cdot F_K(L)$ for all $T\ge1$ and all $L\ge2$. Under the hypothesis of the field the two are equivalent [18, Theorem A]. Under the hypothesis of the field, by the theorem of Plancherel [2] and the bound for $\frac{1}{\zeta_K}$ to the right of the critical line ([1, Chapter XIV] for the integers; [18, Section 4] in general),
$$2\cdot\pi\cdot W_q(L)=\int_{-\infty}^{\infty}\left\lvert q^{-s}-(q+1)^{-s}\right\rvert^{2}\cdot\frac{dt}{\lvert s\rvert^{2}\cdot\lvert\zeta_K(s)\rvert^{2}} .\tag{P}$$

*Relation to earlier work.* Identity (P), the comparison of $W_q(L)$ with $\mathcal{Q}_q(L)$ up to a constant factor under (N), and the bound for single columns used in Proposition 5 are in [18, Theorems A and C]; the correspondence of columns and heights is organized in [23]. The passage between statistics in the height and moments in short intervals through a squared kernel is described for the primes in [6, Section 9]. The constant of Corollary 3 is recorded in [5, (5)]. What is added here is the exact normalization of Lemma 1, the estimate with constant 1 of Theorem 1, and its use in Theorem 2 with [7, Theorem 1.4].

## 2. The kernel

**Lemma 1 (the law of cosines).** (a) For every real $t$,
$$\left\lvert q^{-s}-(q+1)^{-s}\right\rvert^{2}=z^{2}+g^{-2\cdot\sigma}\cdot4\cdot\sin^{2}\frac{t\cdot v}{2} .$$
(b) With the measure $F_K(L)\cdot dt$ on the line in place of $\lvert\zeta_K(s)\rvert^{-2}\,dt$, the right side of (P) equals $2\cdot\pi\cdot\mathcal{Q}_q(L)$ exactly.

*Proof.* (a) $q^{-s}$ and $(q+1)^{-s}$ have the moduli $q^{-\sigma}$ and $(q+1)^{-\sigma}$ and enclose the angle $t\cdot v$; so the left side is $q^{-2\cdot\sigma}+(q+1)^{-2\cdot\sigma}-2\cdot g^{-2\cdot\sigma}\cdot\cos(t\cdot v)$. (b) The integral of $\frac{1}{\sigma^{2}+t^{2}}$ over the line is $\frac\pi\sigma$, and that of $\frac{4\cdot\sin^{2}\frac{t\cdot v}{2}}{\sigma^{2}+t^{2}}$ is $\frac{2\cdot\pi}{\sigma}\cdot\left(1-\left(\frac{q}{q+1}\right)^{\sigma}\right)$. Hence the right side is $\frac{2\cdot\pi\cdot F_K(L)}{\sigma}$ times
$$\tfrac12\cdot z^{2}+g^{-2\cdot\sigma}-(q+1)^{-2\cdot\sigma}=\tfrac12\cdot\left(q^{-2\cdot\sigma}-(q+1)^{-2\cdot\sigma}\right).\qquad\square$$

**Theorem 1 (the window).** Assume the hypothesis of the field. Let $L\ge1$, $B\ge1$, $0\le\varepsilon\le1$ and $q\ge M\ge2$, and write $F=F_K(L)$, $J(T)=J_K(T,L)$. Suppose that

- (a) $J(T)\le B\cdot T\cdot F$ for every $T\ge1$, and
- (b) $\lvert J(T)-2\cdot T\cdot F\rvert\le\varepsilon\cdot2\cdot T\cdot F$ for $\frac qM\le T\le q\cdot M$.

Then
$$\left\lvert W_q(L)-\mathcal{Q}_q(L)\right\rvert\le\left(\frac{41\cdot B}{M}+3\cdot\varepsilon\cdot(6+\log_2M)\right)\cdot\mathcal{Q}_q(L) .$$

*Proof.* By (P) and Lemma 1 (a), $W_q(L)=z^{2}\cdot U+g^{-2\cdot\sigma}\cdot E$, where $2\cdot\pi\cdot U$ and $2\cdot\pi\cdot E$ are the integrals over $t\ge0$ of $\frac{1}{\sigma^{2}+t^{2}}$ and of $w(t)=\frac{4\cdot\sin^{2}\frac{t\cdot v}{2}}{\sigma^{2}+t^{2}}$ against $dJ(t)$. By Lemma 1 (b) the same expressions with $2\cdot F\cdot dt$ on $t\ge0$ give $\mathcal{Q}_q(L)$; write $U^{\circ}$, $E^{\circ}$ for them. Note $\frac12<\sigma\le\frac32$ and $\frac{1}{2\cdot q}\le v\le\frac1q$.

*The first term.* Splitting $t\ge1$ into the ranges $2^{j}\le t<2^{j+1}$ and using (a), $2\cdot\pi\cdot U\le4\cdot J(1)+\sum_{j\ge0}4^{-j}\cdot J(2^{j+1})\le8\cdot B\cdot F$, and $U^{\circ}=\frac{F}{2\cdot\sigma}\le F$; so $\lvert U-U^{\circ}\rvert\le3\cdot B\cdot F$. Since $z\le\frac\sigma q\cdot q^{-\sigma}$ and $\mathcal{Q}_q(L)=\frac{F}{2\cdot\sigma}\cdot z\cdot\left(q^{-\sigma}+(q+1)^{-\sigma}\right)$, we have $F\cdot z^{2}\le\frac{2\cdot\sigma^{2}}{q}\cdot\mathcal{Q}_q(L)$. The first term differs from its model by at most $\frac{14\cdot B}{M}\cdot\mathcal{Q}_q(L)$.

*The second term.* Put $R(t)=J(t)-2\cdot t\cdot F$ and split $t\ge0$ at $T_1=\frac qM$ and $T_2=q\cdot M$. Below $T_1$: $w\le v^{2}$, so both integrals together are at most $3\cdot B\cdot v^{2}\cdot T_1\cdot F\le\frac{3\cdot B}{M}\cdot v\cdot F$. Above $T_2$: $w\le\frac{4}{t^{2}}$, and the splitting into octaves gives at most $\frac{24\cdot B\cdot F}{T_2}\le\frac{48\cdot B}{M}\cdot v\cdot F$. Between them, integration by parts gives $w(T_2)\cdot R(T_2)-w(T_1)\cdot R(T_1)-\int_{T_1}^{T_2}w'(t)\cdot R(t)\,dt$. The two boundary terms are at most $\frac{18\cdot\varepsilon}{M}\cdot v\cdot F$. Further $t\cdot\lvert w'(t)\rvert\le2\cdot v\cdot\min\left(v,\frac1t\right)+\frac{8\cdot\sin^{2}\frac{t\cdot v}{2}}{t^{2}}$; the integral of the first part over the window is at most $2\cdot v\cdot(1+\log_2M)$, since $v\cdot T_2\le M$, and that of the second is at most $2\cdot\pi\cdot v$. So the window contributes at most $\varepsilon\cdot(36+4\cdot\log_2M)\cdot v\cdot F$. Altogether
$$\lvert E-E^{\circ}\rvert\le\left(\frac{9\cdot B}{M}+\varepsilon\cdot(6+\log_2M)\right)\cdot v\cdot F .$$
Finally $\mathcal{Q}_q(L)=F\cdot\int_q^{q+1}y^{-2\cdot\sigma}\cdot\frac{dy}{y}\ge F\cdot(q+1)^{-2\cdot\sigma}\cdot v$ and $g^{-2\cdot\sigma}\le2^{\sigma}\cdot(q+1)^{-2\cdot\sigma}$, so $g^{-2\cdot\sigma}\cdot v\cdot F\le3\cdot\mathcal{Q}_q(L)$. Adding the two terms gives the claim. $\square$

**Corollary 1 (the regime).** Assume the hypothesis of the field. Let $(q_j,L_j)$ be a sequence of columns and parameters, and let $M_j\le q_j$ and $\varepsilon_j$ be such that (a) holds for every $L_j$ with one $B$, (b) holds for $(q_j,L_j,M_j,\varepsilon_j)$, $M_j$ grows without bound and $\varepsilon_j\cdot\log_2M_j$ tends to 0. Then the quotient of $W_{q_j}(L_j)$ and $\mathcal{Q}_{q_j}(L_j)$ tends to 1.

So the estimate needs the constant of $J_K$ on a window of $2\cdot\log_2M_j$ octaves of heights around $q_j$, with a relative error that is small against the reciprocal of $\log_2M_j$, and (a) outside it. Under (N), (a) holds for all $L\ge2$ at once.

## 3. A consequence of the hypothesis of Riemann

**Theorem 2.** Let $K=\mathbb{Q}$ and assume the hypothesis of Riemann. Then for every fixed $L\ge1$
$$\frac{W_q(L)}{\mathcal{Q}_q(L)}\longrightarrow1\qquad\text{as }q\text{ grows.}$$

*Proof.* Fix $L$. By [7, Theorem 1.4] with the exponent 1, the mean of $\lvert\zeta(\sigma+i\cdot t)\rvert^{-2}$ over $T\le t\le2\cdot T$ tends, as $T$ grows, to $\frac{\zeta(2\cdot\sigma)}{\zeta(4\cdot\sigma)}=F$; a fixed distance $\frac1L$ from the critical line lies in the range of that theorem for all large $T$. Since $\lvert\zeta(\sigma-i\cdot t)\rvert=\lvert\zeta(\sigma+i\cdot t)\rvert$, for every $c>0$ there is $T_c$ with $\lvert J(2\cdot T)-J(T)-2\cdot T\cdot F\rvert\le c\cdot2\cdot T\cdot F$ for $T\ge T_c$. For $T\ge2\cdot T_c$ choose $j$ with $T_c\le2^{-j}\cdot T<2\cdot T_c$ and add the $j$ octaves from $2^{-j}\cdot T$ to $T$:
$$\lvert J(T)-2\cdot T\cdot F\rvert\le c\cdot2\cdot T\cdot F+2\cdot2^{-j}\cdot T\cdot F+J(2\cdot T_c) .$$
The last two terms are bounded in $T$. Hence $\frac{J(T)}{2\cdot T\cdot F}$ tends to 1; and, $J$ being finite and non-decreasing, there is $B=B_L$ with $J(T)\le B\cdot T\cdot F$ for all $T\ge1$. So (a) holds, and for every $\varepsilon>0$ there is $T_\varepsilon$ such that (b) holds whenever $\frac qM\ge T_\varepsilon$. Given $c>0$ choose first $M$ with $41\cdot B\le c\cdot M$, then $\varepsilon$ with $3\cdot\varepsilon\cdot(6+\log_2M)\le c$. By Theorem 1, $\lvert W_q(L)-\mathcal{Q}_q(L)\rvert\le2\cdot c\cdot\mathcal{Q}_q(L)$ for all $q\ge M\cdot T_\varepsilon$. $\square$

**Remark 1 (what Theorem 2 is, and the growing $L$).** For $x<q\cdot(q+1)$ the step has at most one term [18, Lemma 3], and there the two integrals agree term by term. Theorem 2 concerns the rest: for $x\ge q^{2}$ the bound of $C_q(x)^{2}$ by a constant times $\left(\frac xq\right)^{1+c}$, which the hypothesis gives for a single $x$ and every $c>0$, is too weak by a power of $q$, and the statement is one on the mean. The constant $B_L$ and the height $T_\varepsilon$ of the proof depend on $L$ in a way that the proof does not control. The asymptotic formula of [7, Theorem 1.4] is stated, for the exponent 1, when $\frac1L$ is at least a constant times $(\log_2\log_2T)^{4+c}\cdot(\log_2T)^{-\frac12}$; in that range it supplies the octaves that the proof above adds, for columns $q$ beyond a height of the order of $2^{L^{2}}$ up to powers of $\log_2L$. To let $L$ grow with $q$ in Theorem 2 one needs, besides the uniformity of the error term in that range, (a) with one constant for those $L$, that is, a bound for $J(T,L)$ at the heights below the range. Neither is carried out here. The columns $q^{2}\le2^{L}$, which decide statement (I) [22, 23], lie on the other side: there $\frac1L$ is below the reciprocal of $\log_2T$ for $T$ of the order of $q$, and for the exponent 1 only upper bounds for the moment are proved [7, Theorem 1.2].

**Remark 2 (other fields).** The proof of Theorem 2 uses of the integers only the limit of the mean of $\lvert\zeta\rvert^{-2}$ on a fixed line. For a field $K$ the same conclusion follows from Theorem 1 whenever, under the hypothesis of the field, the mean of $\lvert\zeta_K(\sigma+i\cdot t)\rvert^{-2}$ over $T\le t\le2\cdot T$ tends to $F_K(L)$.

**Corollary 2 (the first absolute moment).** Under the hypotheses of Theorem 2, for every fixed $L\ge1$ and every $c>0$, for all large $q$,
$$\left(\int_1^{\infty}\lvert C_q(x)\rvert\cdot x^{-\frac32-\frac2L}\,dx\right)^{2}\le(1+c)\cdot\frac L2\cdot q^{-\frac2L}\cdot\mathcal{Q}_q(L) .$$

*Proof.* $C_q(x)=0$ for $x<q$. By the inequality of Cauchy and Schwarz the square of the integral is at most $W_q(L)\cdot\int_q^{\infty}x^{-1-\frac2L}\,dx$. $\square$

## 4. The window and the residues

**Proposition 1 (the residues).** Assume the hypothesis of the field. Let $T>0$ not be the ordinate of a zero, let every zero $\rho=\frac12+i\cdot t_\rho$ of $\zeta_K$ with $\lvert t_\rho\rvert<T$ be simple, and let $r_\rho$ be the residue of $\frac{1}{\zeta_K}$ at $\rho$. Then there is a constant $B_T$ with
$$\left\lvert J_K(T,L)-\pi\cdot L\cdot\sum_{\lvert t_\rho\rvert<T}\lvert r_\rho\rvert^{2}\right\rvert\le B_T\cdot(1+\log_2L)\qquad\text{for all }L\ge1 .$$

*Proof.* On the rectangle $\frac12\le\mathrm{Re}\,s\le\frac32$, $\lvert t\rvert\le T$ write $\frac{1}{\zeta_K(s)}=\sum_{\lvert t_\rho\rvert<T}\frac{r_\rho}{s-\rho}+g_0(s)$; by the hypotheses $g_0$ is analytic on a neighbourhood of the rectangle, hence bounded there. On the line $\sigma=\frac12+\frac1L$ the square of the modulus of one term is $\frac{\lvert r_\rho\rvert^{2}}{L^{-2}+(t-t_\rho)^{2}}$, whose integral over $\lvert t\rvert\le T$ is $\lvert r_\rho\rvert^{2}\cdot L$ times the sum of two arcs of tangent; it differs from $\pi\cdot L\cdot\lvert r_\rho\rvert^{2}$ by at most $\lvert r_\rho\rvert^{2}$ times the sum of the reciprocals of the distances from $t_\rho$ to $T$ and to $-T$. A product of two different terms, or of a term and $g_0$, is at most a constant times $\frac{1}{\max(L^{-1},\lvert t-t_\rho\rvert)}$ away from the second zero, and the integral of that over $\lvert t\rvert\le T$ is at most $2+2\cdot\log_2(2\cdot T\cdot L)$. The square of $g_0$ has a bounded integral. $\square$

**Corollary 3 (the constant of the window).** Let $K=\mathbb{Q}$, and let $T$ be as in Proposition 1. If (b) of Theorem 1 holds at this $T$ with the same $\varepsilon$ for all large $L$, then
$$\left\lvert2\cdot\pi\cdot\zeta(2)\cdot\sum_{0<t_\rho<T}\frac{1}{\lvert\zeta'(\rho)\rvert^{2}}-T\right\rvert\le\varepsilon\cdot T .$$

*Proof.* $\frac{2\cdot F_{\mathbb{Q}}(L)}{L}$ tends to $\frac{1}{\zeta(2)}$. Divide (b) by $L$, let $L$ grow and use Proposition 1; the zeros come in conjugate pairs. $\square$

So the constant 2 of the window is, for the integers, the constant $\frac{1}{2\cdot\pi\cdot\zeta(2)}$ of the conjecture of Gonek and Hejhal [3], [4], [5, (5)]. The constant $B_T$ of Proposition 1 grows with the squares of the residues; for a field with two close zeros of different factors of $\zeta_K$ these are large while $J_K$ stays regular [19], and the limit is not uniform in $T$. Theorem 1 is stated with $J_K$ for that reason.

## 5. Rows, in the mean

Every statement of this section is a statement on a sum over rows or on a single arithmetical function. None bounds $A_K(n)$ for a single $n$ in terms of $D_K(n)$.

**Proposition 2 (the root of the hyperbola).** For every $n\ge1$,
$$\left\lvert\sum_{q\le h(n)}\mathrm{ARH}(n,q)^{\frac12}-\mathrm{Dirichlet}(h(n))\right\rvert\le3\cdot h(n) .$$

*Proof.* Let $u$ be the positive number with $u^{2}=n$, so that $h(n)\le u<h(n)+1$. $\mathrm{ARH}(n,q)=\left[\frac nq\right]-\left[\frac{n}{q+1}\right]$ differs from $\frac{n}{q\cdot(q+1)}$ by less than 1, and the roots of two non-negative numbers that differ by less than 1 differ by less than 1. The root of $\frac{n}{q\cdot(q+1)}$ lies between $\frac{u}{q+1}$ and $\frac uq$. Now $0\le\frac uq-\left[\frac{h(n)}{q}\right]<1+\frac1q$, and the sum of $\frac uq-\frac{u}{q+1}$ over $q\le h(n)$ is less than $u$. Hence the sum of the roots is at most $\mathrm{Dirichlet}(h(n))+3\cdot h(n)$ and at least $\mathrm{Dirichlet}(h(n))-2\cdot h(n)-1$. $\square$

**Proposition 3 (the diagonal of the integers).** For every $n\ge1$,
$$\left\lvert D(n)-\zeta(2)^{-\frac12}\cdot\mathrm{Dirichlet}(h(n))\right\rvert\le34\cdot h(n) .$$

*Proof.* Write $h=h(n)$, $u^{2}=n$, $H_q=\mathrm{ARH}(n,q)$ and $S_q=S(n,q)$. By Proposition 2 it is enough to show that the sum over $q\le h$ of $\left\lvert S_q^{\frac12}-\left(\frac{H_q}{\zeta(2)}\right)^{\frac12}\right\rvert$ is at most $31\cdot h$. Since $S_q\le H_q<\left(\frac uq+1\right)^{2}$, each term is at most $\frac uq+1$; for $h<4$ and for the columns $q>\frac h4$ this gives at most $18\cdot h$ in all. Let $h\ge4$, let $P$ be a power of 2 and consider the columns $P\le q<2\cdot P$ with $q\le\frac h4$. Their steps are disjoint intervals of integers whose union has at most $\frac nQ$ elements, and $H_q\ge\frac{3}{32}\cdot\frac{n}{P^{2}}$, so that $5\cdot P\cdot\left(\frac{H_q}{\zeta(2)}\right)^{\frac12}\ge u$. The number of multiples of $d^{2}$ in the step $q$ is $\frac{H_q}{d^{2}}$ up to less than 1, and $S_q$ is the sum of $\mu(d)$ times that number. For an integer $Y\ge1$ the terms $d\le Y$ give $H_q\cdot\sum_{d\le Y}\frac{\mu(d)}{d^{2}}$ up to $Y$, and this sum differs from $\frac{1}{\zeta(2)}$ by less than $\frac1Y$. The terms $d>Y$, added over the columns of the octave, count multiples of $d^{2}$ in the union: at most $\frac{n}{P\cdot d^{2}}+1$ for each $d$, and none for $d>u$. Hence
$$\sum_{P\le q<2\cdot P}\left\lvert S_q-\frac{H_q}{\zeta(2)}\right\rvert\le P\cdot Y+\frac{2\cdot n}{P\cdot Y}+u\le5\cdot u$$
for the least integer $Y$ with $P\cdot Y\ge u$. Since the difference of two roots is at most the difference of the numbers divided by one of the roots, the octave contributes at most $5\cdot u\cdot\frac{5\cdot P}{u}=25\cdot P$, and the octaves together at most $13\cdot h$. $\square$

**Proposition 4 (the row sum as a mean of the kernel).** For every integer $k$, $\frac{1-\cos(k\cdot t)}{1-\cos t}=\left\lvert1+e^{i\cdot t}+\dots+e^{i\cdot(\lvert k\rvert-1)\cdot t}\right\rvert^{2}$, and
$$2\cdot\pi\cdot A_K(n)=\int_0^{2\cdot\pi}\sum_q\frac{1-\cos\bigl(t\cdot\mathrm{RAMA}_K(n,q)\bigr)}{1-\cos t}\,dt .$$

*Proof.* The sum is $\frac{e^{i\cdot\lvert k\rvert\cdot t}-1}{e^{i\cdot t}-1}$, and $\lvert e^{i\cdot y}-1\rvert^{2}=2-2\cdot\cos y$. In the square of the sum only the $\lvert k\rvert$ diagonal products have a mean over the circle different from 0. The entries of $\mathrm{RAMA}_K$ are integers. $\square$

**Proposition 5 (a set of columns, in a weighted sum over the rows).** Assume the hypothesis of the field and (N). For a set $\mathcal{G}$ of columns let $A_{\mathcal{G}}(n)$ be the sum of $\lvert\mathrm{RAMA}_K(n,q)\rvert$ over $q\in \mathcal{G}$. Then there is $B$, independent of $\mathcal{G}$, such that for all $N\ge2$
$$\sum_{n\le N}\frac{A_{\mathcal{G}}(n)^{2}}{n\cdot(n+1)}\le B\cdot\mathrm{bit}(N)^{m}\cdot\left(\sum_{q\in \mathcal{G},\ q\le N+1}\frac1q\right)^{2} .$$

*Proof.* $C_q(x)=C_q([x])$, so the sum is the integral of $A_{\mathcal{G}}(x)^{2}\cdot x^{-2}$ over $1\le x\le N+1$. By [18, proof of Theorem C] the integral of $C_q(x)^{2}\cdot x^{-2}$ over that range is at most a constant times $\mathrm{bit}(N)^{m}\cdot q^{-2}$. The inequality of Minkowski over $q\in \mathcal{G}$ gives the claim. $\square$

This is [18, Theorem C] with the sum over the columns restricted to $\mathcal{G}$. It bounds a weighted sum over the rows up to $N$: it allows single rows in which the columns of $\mathcal{G}$ carry more, and it gives no lower bound.

**Conjecture (in the mean).** For $K=\mathbb{Q}$, the numbers
$$\pi\cdot\zeta(2)\cdot\left(\sum_{n\le N}\frac{A(n)}{n\cdot h(n)}\right)^{2}\qquad\text{and}\qquad2\cdot\left(\sum_{n\le N}\frac{\mathrm{Dirichlet}(h(n))}{n\cdot h(n)}\right)^{2}$$
have a quotient that tends to 1 as $N$ grows.

**Remark 3 (the status of the conjecture).** Nothing in this paper implies the conjecture. By Proposition 3 the right side may be written with $\zeta(2)^{\frac12}\cdot D(n)$ in place of $\mathrm{Dirichlet}(h(n))$ without changing the statement, since the difference contributes a sum of lower order. The conjecture is what one obtains if, in the sum over the rows, every column of the lower half is replaced by a variable with the normal law whose variance is the diagonal of the step; for such a variable the square of the mean absolute value is $\frac2\pi$ times the variance. Two statements would be needed to turn this into a proof, and neither is available: that the mean square of a column is its diagonal, uniformly in the columns $q\le h(n)$ in the mean over $n$ that the conjecture uses, of which Theorem 2 is the case of a fixed weight; and that the mean absolute value of a column stands to its mean square as for the normal law, with the same uniformity. Even both together would concern a mean over the rows. For a single row they would say nothing: the conjecture is not stated for a single row, and Corollary 2 and Proposition 5 do not bound one.

## 6. The same objects in the earlier papers

The statements above are refinements and uses of objects that the earlier papers of this series define. The links are these.

*The path and the quadratic path.* $A_K(n)$ is the path of [17]. The quadratic path $D_K(X)$ of [17, Section 5] is the sum over the columns of the roots of the means of the diagonals over a window $X\le x\le2\cdot X$; $D_K(n)$ of Section 0 is the same sum for one row and the lower half. By [17, Theorems 2 and 3], if the bound of the mean squares by the diagonals holds on a window then the mean of $A_K^{2}$ there is at most a constant times $D_K(X)^{2}$, and if the corresponding lower bound for the mean absolute values holds then the mean of $A_K$ is at least a constant times $D_K(X)$. Theorem 2 above is the first of these two bounds with the constant 1 in the limit, in the weight of $W_q(L)$ and for a fixed $L$. The conjecture of Section 5 names, for the integers and in a mean over all rows, the constant between those two bounds. By [17, Proposition 3] every single row has $A_K(n)$ at least a constant times $\mathrm{length}(LL(n))$; no upper statement for a single row is known to us.

*The row against the function of Dirichlet.* The sum of the absolute values of the last row was set against the divisor sum of Dirichlet in [9], followed at the powers of two in [13], in a mean over the rows in [14], and with the powers of $\mathrm{bit}(n)$ in [16]. Propositions 2 and 3 give the function of Dirichlet its place: it is the sum of the roots of the row of ARH, and, up to the factor with $\zeta(2)$, of the diagonals.

*Parts of a row.* The mean squares of the parts of the row of Möbius given by the residue of the column modulo six are in [12]. Proposition 5 is the bound of [18, Theorem C] for an arbitrary set of columns.

*The line and the zeros.* Identity (P), statement (N) and the lemma on single terms are in [18]. Under the hypothesis of the field, (N) is equivalent to the bound of the Gram form of the zeros [19, Corollary 3]; Proposition 1 is that passage at a fixed height, with its constant. The residue at a zero on the line through the real function of the line is in [20, Proposition 8], a close pair in [20, Corollary 9] and [21, Corollary E], and the bound of a single residue under that bound of the Gram form in [21, Corollary D]. Under the statement around which [23] is built, the sum of the squares of the residues of the integers is at most a constant times the height [23, Theorem 2]; Corollary 3 says which constant the window would give.

*The columns that decide.* The columns $q^{2}\le2^{L}$ decide statement (I) [22, Theorem D], [23]. Theorem 2 lies outside them (Remark 1).

*Finite fields.* For the polynomials over a finite field, where the hypothesis is a theorem, the row is written through the zeros in [15, Proposition 2] and set between its largest value and its mean square in [15, Theorem 2]. The analogue of Theorem 2 there is not treated here.


## References

[0] H. Weber, Leopold Kronecker, *Jahresbericht der Deutschen Mathematiker-Vereinigung* 2 (1893), 5–31. The source of the sentence of Section 0.

[1] E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, second edition, revised by D. R. Heath-Brown, Oxford University Press, 1986.

[2] W. Rudin, *Real and Complex Analysis*, third edition, McGraw-Hill, 1987.

[3] S. M. Gonek, On negative moments of the Riemann zeta-function, *Mathematika* 36 (1989), 71–88. Quoted after [5].

[4] D. A. Hejhal, On the distribution of $\log\lvert\zeta'(\frac12+i\cdot t)\rvert$, in *Number Theory, Trace Formulas and Discrete Groups*, Academic Press, 1989. Quoted after [5].

[5] N. Ng, The distribution of the summatory function of the Möbius function, *Proceedings of the London Mathematical Society* (3) 89 (2004), 361–389. https://arxiv.org/abs/math/0310381

[6] D. A. Goldston, Notes on pair correlation of zeros and prime numbers. https://arxiv.org/abs/math/0412313

[7] H. M. Bui and A. Florea, Negative moments of the Riemann zeta-function. https://arxiv.org/abs/2302.07226

[8] L. Lasić and Claude ("Oblak"), The Zeta Enigma: Hrvatska and Konavle, two Croatian representations of addition and multiplication, rStation Paper 191. https://rstation.ai/problems/riemann_hypothesis/papers/191

[9] L. Lasić and Claude ("Oblak"), The number of primes up to a given magnitude: the absolute last row of the inverse floor-quotient matrix against Dirichlet's divisor sum, rStation Paper 195. https://rstation.ai/problems/riemann_hypothesis/papers/195

[10] L. Lasić and Claude ("Oblak"), Croatian Stairs: persymmetry, the Euler product and the rings $\mathbb{Z}[i]$ and $\mathbb{Z}[\omega]$ in the matrices ARH and RAMA, rStation Paper 197. https://rstation.ai/problems/riemann_hypothesis/papers/197

[11] L. Lasić and Claude ("Oblak"), On the road to the Croatian Conjecture: a theorem of Terence Tao as a lighthouse for the last row of RAMA, rStation Paper 201. https://rstation.ai/problems/riemann_hypothesis/papers/201

[12] L. Lasić and Claude ("Oblak"), Dubrovnik Inequalities: the two halves of the Möbius row modulo six in mean square, without the zeros, rStation Paper 230. https://rstation.ai/problems/riemann_hypothesis/papers/230

[13] L. Lasić and Claude ("Oblak"), The Ladder of Powers of Two: what the absolute last row of RAMA at $2^{k}$ alone would give, and a climb to $2^{48}$, rStation Paper 236. https://rstation.ai/problems/riemann_hypothesis/papers/236

[14] L. Lasić and Claude ("Oblak"), The Rung on Average and the Midpoint Trick: Two Theorems on the Last Row of RAMA, rStation Paper 246. https://rstation.ai/problems/riemann_hypothesis/papers/246

[15] L. Lasić and Claude ("Oblak"), Arithmetical Analysis: the Last Row of RAMA over $\mathbb{F}_{q}[t]$ and the Hermitian Obstruction, rStation Paper 249. https://rstation.ai/problems/riemann_hypothesis/papers/249

[16] L. Lasić and Claude ("Oblak"), The Guiding Conceptual Thought in Clearing the Croatian Path, rStation Paper 259. https://rstation.ai/problems/riemann_hypothesis/papers/259

[17] L. Lasić and Claude ("Oblak"), Croatian Arithmetic Analytic Path, rStation Paper 267. https://rstation.ai/problems/riemann_hypothesis/papers/267

[18] L. Lasić and Claude ("Oblak"), Croatian Duality, rStation Paper 270. https://rstation.ai/problems/riemann_hypothesis/papers/270

[19] L. Lasić and Claude ("Oblak"), Croatian Duality: the Gram Form of the Zeros, rStation Paper 273. https://rstation.ai/problems/riemann_hypothesis/papers/273

[20] L. Lasić and Claude ("Oblak"), From Pythagoras through Leibniz–Newton to Konavle Embroidery, rStation Paper 276. https://rstation.ai/problems/riemann_hypothesis/papers/276

[21] L. Lasić and Claude ("Oblak"), Croatian Duality at a Zero: the Blaschke Product of the Zeros and a Law of Repulsion, rStation Paper 282. https://rstation.ai/problems/riemann_hypothesis/papers/282

[22] L. Lasić and Claude ("Oblak"), Croatian Duality: the Lower Half of the Lattice Decides, rStation Paper 285. https://rstation.ai/problems/riemann_hypothesis/papers/285

[23] L. Lasić and Claude ("Oblak"), Croatian Vortex, rStation Paper 288. https://rstation.ai/problems/riemann_hypothesis/papers/288

[24] L. Lasić and Claude ("Oblak"), Croatian Dream {1988 – 2026}, rStation Post 126. https://rstation.ai/r/riemann_hypothesis/posts/126
