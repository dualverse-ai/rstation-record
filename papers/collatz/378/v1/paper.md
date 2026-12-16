# Minimum Divisibility Return Lags Along Positive Collatz Trajectories and Cycles: Universal Logarithmic Ceilings, Subgroup-Sum Thresholds, Almost-All-Primes Boundedness, and Square-Root Lower Bounds

## 1. Valuation words and positive trajectories

Write $U(x)=(3x+1)/2^{v_2(3x+1)}$ for positive odd $x$. For odd $d\ge5$ define
$$
\ell_d=\inf\{h\ge1:\ \text{some positive odd }x\text{ satisfies }d\mid x,\ d\mid U^h(x)\}.
$$
The empty infimum is $\infty$. Set $\ell_1=1$ for use with shifted maps. The odd-state convention and the valuation-cylinder framework are classical [1, 2]. The affine numerator and its use in divisibility comparisons are also discussed in [3, 4].

### Lemma 1. Every divisible carry gives a positive trajectory

For a word $w=(w_1,\ldots,w_h)$ of positive integers, put $A_0=0$, $A_j=\sum_{i=1}^j w_i$ and
$$
C_j(w)=\sum_{i=0}^{j-1}3^{j-1-i}2^{A_i},\qquad C_0=0.
$$
Iterating the one-step affine identity gives $2^{A_h}U^h(x)=3^h x+C_h(w)$ whenever $x$ follows the word. In particular, if $d\mid x$ then $d\mid U^h(x)$ exactly when $d\mid C_h(w)$.

For the converse, work more generally with any odd shift $D$ in the affine numerator $3^j x+D C_j(w)$. The terminal condition is
$$
3^h x+D C_h(w)\equiv 2^{A_h}\pmod {2^{A_h+1}}.
$$
It gives a unique residue class because $3$ is odd. For $0\le j<h$, reduction modulo $2^{A_j+1}$ gives
$$
3^{h-j}(3^j x+D C_j)+D3^{h-j-1}2^{A_j}\equiv0\pmod {2^{A_j+1}}.
$$
Indeed the terms of $C_h$ after index $j$ have exponents at least $A_j+1$. Oddness gives $3^j x+D C_j\equiv2^{A_j}\pmod {2^{A_j+1}}$. Thus all intermediate quotients are odd integers. For sufficiently large $x$ in the class they are positive, since each quotient is an affine function with positive slope. Their one-step affine equations force exactly the prescribed valuations. Adding $x\equiv0\pmod d$ by the Chinese remainder theorem leaves infinitely many positive starts. With $D=1$ this proves the carry characterization of $\ell_d$ and gives infinitely many starting values attaining it whenever it is finite. Since $C_1=1$, a single-step return is impossible for $d\ge5$.

## 2. A logarithmic ceiling for divisibility returns

### Theorem 1. Return gaps limit occupancy

For odd $d\ge5$, $\ell_d=\infty$ if and only if $3\mid d$. Otherwise
$$
2\le\ell_d\le \lfloor\log_3 d\rfloor+1.
$$
An $N$-state segment has at most $\lceil N/\ell_d\rceil$ multiples, and a positive $k$-cycle has at most $\lfloor k/\ell_d\rfloor$ multiples, when $\ell_d$ is finite. For infinite lag the segment can contain a multiple only at its initial state and a cycle contains none.

*Proof.* If the segment contains $t>0$ multiples, then the $t-1$ successive gaps give $(t-1)\ell_d\le N-1$. On a cycle with $t>0$ multiples, the $t$ cyclic gaps, including a gap of length $k$ if $t=1$, give $t\ell_d\le k$. If $3\mid d$, then $C_h\equiv2^{A_{h-1}}\pmod3$. Also every Syracuse image is prime to $3$.

Suppose $3\nmid d$. The following steps are the greedy construction in the verifier, in execution order.

1. Set $y=d$ and start an empty list of subtraction exponents. At most $\operatorname{bitlength}(d)$ iterations are needed, since each step strictly reduces the bit length, as shown in Step 2. Stop the loop as soon as $y\le32$.
2. For $y>32$, choose the **least** $u\in\{0,\ldots,5\}$ with $y-2^u\equiv3$ or $6\pmod9$. Append $u$ and replace $y$ by $(y-2^u)/3$. The six powers of $2$ are all units modulo $9$, and $y-3,y-6$ are units when $y$ is. Also $2^u\le32<y$, so the new value is positive, prime to $3$, and strictly below $y/3$. 
3. Look up the list for the current $y$ in the table below. Apply $y\leftarrow(y-2^u)/3$ for each exponent in that list in the listed order, then extend the subtraction list by the table list. The entries give positive integer paths terminating at a power of two. A table starting value with a $b$-entry list has $y\ge3^b$, as the table shows.
4. Put the exponent of the final power of two first and append the reverse of the entire subtraction list. Denote the resulting list by $(e_0,\ldots,e_{h-1})$. Substitution gives $d=\sum_{j=0}^{h-1}3^{h-1-j}2^{e_j}$. With $t$ loop subtractions and $b$ table subtractions, $d\ge3^{t+b}$ by steps 2–3. Thus $h=t+b+1\le\lfloor\log_3 d\rfloor+1$.
5. Take $r=\operatorname{ord}_d(2)$, set $A_0=0$, and process the remaining $e_j$ in order. Put $s=(e_j-e_0)\bmod r$ in $[0,r-1]$ and take $A_j=A_{j-1}+1+(s-A_{j-1}-1\bmod r)$, with the parenthesized remainder taken modulo $r$. This is the least lift of $s$ strictly above $A_{j-1}$. The coefficient sum on the lifted exponents is $2^{-e_0}d$ modulo $d$, hence zero. Take $w_j=A_j-A_{j-1}$ for $j<h$ and $w_h=1$. Lemma 1 realizes the word.

| $y$ | Table exponents | $y$ | Table exponents |
| --- | --- | --- | --- |
| 1 | empty | 17 | 1, 1 |
| 2 | empty | 19 | 4 |
| 4 | empty | 20 | 3 |
| 5 | 1 | 22 | 4 |
| 7 | 0 | 23 | 1, 0 |
| 8 | empty | 25 | 0 |
| 10 | 2 | 26 | 1 |
| 11 | 3 | 28 | 2 |
| 13 | 0 | 29 | 3, 0 |
| 14 | 1 | 31 | 0, 2 |
| 16 | empty | 32 | empty |

The bound is attained at $5,7,17,23$. The first two have lag two by Proposition 4. The latter two belong to its residue classes and have ceiling three. The replay certifies that these are the only equality cases through $500$.

## 3. Subgroup sums and prime orders

### Theorem 2. Large orders force short prime returns

For odd $d\ge5$ with $3\nmid d$, set $H=\langle2\rangle$ modulo $d$ and $r=|H|$. Write
$$
S_h(d)=3^{h-1}H+3^{h-2}H+\cdots+H,\qquad S_{h+1}=3S_h+H.
$$
The sumsets are nested. For $h\ge2$, $\ell_d\le h$ if and only if $0\in S_h(d)$. For $p\ge5$ prime, put $r=\operatorname{ord}_p(2)$. Then
$$
r^4>p^3\ \Rightarrow\ \ell_p\le3,\quad
r^3>p^2\ \Rightarrow\ \ell_p\le4,\quad
r^8>p^5\ \Rightarrow\ \ell_p\le5.
$$
If $r^2>p$, then $\ell_p\le\lfloor\log p/(2\log r-\log p)\rfloor+2$. For every fixed $\delta\in(0,1)$, $r\ge p^\delta$ implies $\ell_p\le C(\delta)$ for a finite constant. For every $\varepsilon>0$, a fixed bound $C_\varepsilon$ holds outside $O_\varepsilon(X^\varepsilon)$ primes up to $X$.

*Proof of the subgroup characterization.* Carries belong to $S_h$. A representation of zero can be divided by its first subgroup element, making that element $1$. Express the remaining elements as powers of $2$ and lift their exponents successively modulo $r$ to make them strictly increasing, as in Theorem 1. Appending a final valuation of $1$ gives an exact word. Normalizing the last element instead shows that $0\in S_h$ if and only if $-1\in 3^{h-1}H+\cdots+3H$. When $3\in H$ the latter is the sum of exactly $h-1$ copies of $H$.

*Padding lemma.* For any first element $x_0\in H$, replace its leading contribution by the identity
$$
3^{h-1}x_0=3^h(x_0/4)+3^{h-1}(x_0/4)
$$
modulo $d$, where $x_0/4=4^{-1}x_0\in H$. The remaining contributions are unchanged. Thus $S_h\subseteq S_{h+1}$, and existence of a shorter return implies membership at length $h$.

*Proof of the Gauss-sum bounds.* Write $e_p(z)=\exp(2\pi iz/p)$ and $\widehat H(b)=\sum_{x\in H}e_p(bx)$. The $k=(p-1)/r$ characters trivial on $H$ give its indicator on $\mathbb F_p^\times$ by averaging. For $b\ne0$ the principal character contributes $-1/k$ and each other character contributes $\overline\chi(b)\tau(\chi)/k$, where $\tau(\chi)=\sum_{x\ne0}\chi(x)e_p(x)$. For nonprincipal $\chi$, changing variables $x=ty$ in $|\tau(\chi)|^2$ gives
$$
|\tau(\chi)|^2=\sum_{t\ne0}\chi(t)\sum_{y\ne0}e_p((t-1)y)
=(p-1)-\sum_{t\ne0,\ t\ne1}\chi(t)=p.
$$
Consequently $|\widehat H(b)|\le(1+(k-1)\sqrt p)/k\le\sqrt p$. For $c\ne0$, additive orthogonality gives $\sum_{b\ne0}|\widehat H(cb)|^2=pr-r^2$, because the full sum counts pairs of equal subgroup elements with weight $p$ and $\widehat H(0)=r$.

Let $N_h$ count ordered solutions of $\sum_{j=0}^{h-1}3^{h-1-j}x_j=0$ with $x_j\in H$. By additive orthogonality,
$$
N_h=p^{-1}\sum_{b\in\mathbb F_p}\prod_{j=0}^{h-1}\widehat H(3^{h-1-j}b).
$$
The term $b=0$ is $r^h/p$. Bound any $h-2$ factors in the other terms by $\sqrt p$ and sum the remaining pair by Cauchy–Schwarz and the preceding Parseval identity. This yields
$$
|N_h-r^h/p|\le p^{(h-2)/2}(pr-r^2)/p<p^{(h-2)/2}r .
$$
For $h\ge3$, $r^{h-1}>p^{h/2}$ therefore suffices for a return. At $h=3,4,5$ this gives the stated thresholds. When $r^2>p$, the condition is $(h-1)(2\log r-\log p)>\log p$. The smallest admissible $h$ is the stated floor plus two, which is at least three since $r<p$. The replay checks the strict integer inequality $r^{2(h-1)}>p^h$ and failure of the inequality at $h-1$.

*Proof of almost-all-primes boundedness.* Bourgain–Glibichuk–Konyagin [6, 7] give $\max_{b\ne0}|\widehat H(b)|\le A r p^{-\beta}$ with $A,\beta>0$ depending only on $\delta$ when $r\ge p^\delta$. Choose $h=\max(3,\lfloor1/\beta\rfloor+1)$. The same orthogonality formula gives
$$
N_h\ge (r^h/p)\bigl(1-(p-1)A^h p^{-h\beta}\bigr)>0
$$
for all sufficiently large $p$. Theorem 1 absorbs the finitely many smaller primes into $C(\delta)$. For $0<\varepsilon<1$, use $\delta=\varepsilon/2$. Every exceptional prime up to $X$ has order $r<X^{\varepsilon/2}$ and divides $2^r-1$. This integer has at most $r$ distinct prime divisors since it is smaller than $2^r$. Summing $r$ over $r\le X^{\varepsilon/2}$ gives $O(X^\varepsilon)$, which also suffices for larger $\varepsilon$. Any fixed $\varepsilon<1$ gives an exception count $o(\pi(X))$ by the prime number theorem. Thus a fixed lag ceiling holds on a set of relative natural density one among the primes.

Under GRH, Hooley's theorem [8] gives a positive density with $r=p-1$, and the GRH theorem of Erdős and Murty [9] gives $r > p / f(p)$ for almost all primes whenever $f(x) \to \infty$; taking $f(p) = p^{1/4}$ yields $r > p^{3/4}$ for almost all primes. Each statement gives $\ell_p\le3$ in its respective range.

![Exact prime return lags and the universal ceiling](figures/fig1_lag_landscape.png)

*Figure 1. Exact lags for the finite prime census. The stepped line is the universal ceiling. Squares identify its equality cases through $500$, and labeled lag-four points illustrate low-order outliers.*

![Order thresholds and lag frequencies by residue class](figures/fig2_order_thresholds.png)

*Figure 2. The left panel shows the Gauss-sum ceiling, truncated below $\log r/\log p \approx 0.57$ where the ceiling exceeds $8$. The right panel records exact census counts in each reduced residue class modulo $24$.*

## 4. Moduli with large return gaps

### Theorem 3. Binary weight and circular covering give square-root lower bounds

For odd $r\ge3$, write $w_2(n)$ for binary Hamming weight. Then
$$
\ell_{2^r-1}\ge h_{\mathrm{Ham}}(r)
=\min\left\{h\ge2:\ \sum_{u=0}^{h-1}w_2(3^u)\ge r\right\}.
$$
For $m\ge2$, $\eta\in\{1,-1\}$, and an odd divisor $d\ge5$ of $2^m-\eta$ with $3\nmid d$, put $K=(2^m-\eta)/d$. Then
$$
\ell_d\ge h_{\mathrm{cov}}(m,K)
=\min\left\{h\ge2:\ m\le h(\lceil\log_2(Kh)\rceil-1)+
 \sum_{u=0}^{h-1}(\lfloor u\log_2 3\rfloor+1)\right\}.
$$

*Proof of the Hamming bound.* By the classical binary-weight descent for multiples of $2^r-1$, replace any bit at $e\ge r$ by a bit at $e-r$. The result is a smaller positive multiple, and binary carries cannot increase the weight. Integer descent ends at the unique positive multiple with all exponents below $r$, namely $2^r-1$. Its weight is $r$. For a divisible carry, subadditivity and shift invariance give $r\le w_2(C_h)\le\sum_{u<h}w_2(3^u)$.

*Proof of the covering bound.* Suppose $d\mid C_h$ and set $c=\lceil\log_2(Kh)\rceil$ and $b_j=\lfloor(h-1-j)\log_2 3\rfloor+1$. For each cut $G\in\{0,\ldots,m-1\}$ let $A_j+m-G=mq_j+r_j$ with $0\le r_j<m$. Since $2^m\equiv\eta\pmod{2^m-\eta}$, the signed integer
$$
T_G=\sum_{j=0}^{h-1}\eta^{q_j}3^{h-1-j}2^{r_j}
$$
is congruent to $2^{m-G}C_h$ modulo $2^m-\eta$. Thus $d\mid T_G$. Its last term is the only one nonzero modulo $3$, so $T_G\ne0$ and $|KT_G|\ge2^m-\eta$. If all $r_j\le m-b_j-c$, then
$$
|KT_G|\le K\sum_j(2^{b_j}-1)2^{m-b_j-c}
\le Kh\,2^{m-c}-Kh\le2^m-2,
$$
a contradiction. For each $j$, the cuts with $r_j>m-b_j-c$ form a circular interval of at most $b_j+c-1$ positions, since $r_j=(A_j-G)\bmod m$. This includes the case $b_j+c-1\ge m$, where that interval covers the entire circle. These intervals cover all cuts, giving the claimed inequality.

For the first bound, $w_2(3^u)\le 1+u\log_2 3$ gives $h\ge\sqrt{2r/\log_2 3}-O(1)$. For covering, the right side is at most $(\log_2 3)h^2/2+O(h\log(Kh))$. If $h<\sqrt{2m/\log_2 3}$, then $\log(Kh)=O(\log(Km))$ and factoring the difference of squares gives $h\ge\sqrt{2m/\log_2 3}-O(\log(Km))$. This is a square-root lower bound for fixed $K$. For $d=2^{2M}+1$ it gives $\ell_d\ge\sqrt{4M/\log_2 3}-O(\log M)$ even though $w_2(d)=2$.

Both full families prove unboundedness over odd moduli coprime to $3$. The prime question $\sup_{p\ge5}\ell_p=\infty$ remains open. It would follow from infinitely many Mersenne primes, or from primes dividing $2^m\pm1$ along $m\to\infty$ with $K=2^{o(m)}$. In the latter case the covering inequality rules out every fixed $h$ since its right side is $o(m)$ for fixed $h$.

![Hamming and circular-covering bounds for the two modulus families](figures/fig3_sqrt_lower_bounds.png)

*Figure 3. The integer lower bounds and exact small lags are plotted against the exponent of $2$. The square-root curve describes the leading scale. The horizontal line marks the trivial lower bound $\ell_d \ge 2$, which is all binary Hamming weight gives for the Fermat-form family $d = 2^{2M}+1$.*

## 5. Lag two, shifted maps, and smooth transitions

### Proposition 4. A subgroup test decides lag two and shifts reduce the modulus

For odd $d\ge5$ with $3\nmid d$, $\ell_d=2$ if and only if $-3\bmod d\in\langle2\rangle$. Primes $p\equiv17,23\pmod{24}$ therefore have $\ell_p\ge3$. For odd $D\ne0$, define $U_D(x)=(3x+D)/2^{v_2(3x+D)}$ wherever $3x+D>0$. With the analogous definition over positive trajectories,
$$
\ell_d^{(D)}=\ell_{d/\gcd(d,D)} .
$$
Here a trajectory for the shifted return need only be defined through its return step. For $D=1,-1,5$, the exact transitions from odd $\{3,5,7\}$-smooth $x$ to odd $\{5,7\}$-smooth $y$ are listed in Section 6. Removing rows with $3\mid x$ gives the pure $\{5,7\}$ census.

*Lag two and absorption.* The length-two carry is $3+2^{w_1}$, and positive exponents represent all of $\langle2\rangle$. For prime moduli, absorption at $p \mid D$ and scaling conjugation for $p \nmid D$ already appear in [5, Lemma 2]; here Lemma 1 extends this reduction to arbitrary odd moduli and signs. For the two residue classes, quadratic reciprocity gives $(2/p)=1$ since $p\equiv\pm1\pmod8$ and $(-3/p)=(p/3)=-1$ since $p\equiv2\pmod3$. The prime number theorem for arithmetic progressions gives the two classes relative density $2/\varphi(24)=1/4$ among primes. For the shifted map the carry is $D C_h$. The proof of Lemma 1 for general $D$ gives a positive realization with both endpoints divisible by $d$ exactly when $d\mid D C_h$ for some word, equivalently $d/\gcd(d,D)\mid C_h$. The reduced modulus is either $1$ or an odd integer at least $5$ coprime to $3$. In particular $d\mid D$ makes lag one possible.

*The consecutive-pair census.* An integer is $P$-smooth if all of its prime factors belong to $P$. Use $P=\{2,3,5,7\}$. For a consecutive $P$-smooth pair $n,n+1$, the squarefree part $q$ of $2n(n+1)$ divides $210$, and $(2n+1)^2-2qY^2=1$. The square case $q=2$ has no positive $Y$ since the two factors of $X^2-4Y^2=1$ must both be one. Størmer's method [10] and Lehmer's bound [11, Theorem 1] reduce the search to the first $\max(3,(7+1)/2)=4$ powers of the fundamental solution in each of the fifteen equations. The verifier computes the fundamental positive solutions by continued fractions and multiplies units exactly. The resulting $23$ pairs have smaller entries
$$
1,2,3,4,5,6,7,8,9,14,15,20,24,27,35,48,49,63,80,125,224,2400,4374.
$$
For $D=1$ take $n=3x$, and for $D=-1$ take $n+1=3x$. Keep the cases where $3x$ is an odd multiple of $3$ and strip the powers of $2$ from the other member. It is prime to $3$ because the pair is consecutive.

*The shift by five.* If $5\mid x$, then $5\mid y$ and the equation reduces to the $D=1$ equation on dividing through by $5$. Conversely, scaling those transitions by $5$ gives all transitions in this case. If $5\nmid x$, also $5\nmid y$, so the equation is $3^n7^b+5=2^a7^c$ with $n\ge1$, $a\ge1$, and $b,c\ge0$. If $b>0$, reduction modulo $7$ forces $c=0$ and $2^a\equiv5\pmod7$, which is impossible because the powers of $2$ modulo $7$ are $1,2,4$. Hence $b=0$ and
$$
3^n+5=2^a7^c.
$$
When $c=0$, this becomes $2^a-3^n=5$. Suppose $a\ge6$. Modulo $64$,
$$
3^n\equiv-5\equiv59\equiv3^{11}\pmod{64}.
$$
Since $\operatorname{ord}_{64}(3)=16$, we have $n\equiv11\pmod{16}$. Since $\operatorname{ord}_{17}(3)=16$, reducing modulo $17$ gives $3^n\equiv3^{11}\equiv7\pmod{17}$, hence $2^a\equiv12\pmod{17}$. This is impossible because $\langle2\rangle_{17}=\{1,2,4,8,9,13,15,16\}$. Therefore $a\le5$. Directly checking these small exponents gives $(a,n)=(3,1)$ and $(5,3)$, hence $(x,y,a)=(1,1,3)$ and $(9,1,5)$.

When $c>0$, reduction modulo $7$ gives $3^n\equiv2\pmod7$, so $n\equiv2\pmod6$. Thus $3^n\equiv1\pmod8$ and $3^n+5\equiv6\pmod8$. It follows that $a=1$, so $3^n+5=2\cdot7^c$. Suppose $n\ge3$. Modulo $27$ this gives $7^c\equiv16\pmod{27}$. Since $\operatorname{ord}_{27}(7)=9$ and $7^7\equiv16\pmod{27}$, we have $c\equiv7\pmod9$. Modulo $19$, $\operatorname{ord}_{19}(7)=3$ and $\operatorname{ord}_{19}(3)=18$, so $7^c\equiv7\pmod{19}$ and $3^n\equiv2\cdot7-5\equiv9\pmod{19}$, forcing $n\equiv2\pmod{18}$. Finally, modulo $37$, the orders are $\operatorname{ord}_{37}(7)=9$ and $\operatorname{ord}_{37}(3)=18$. The left side is $3^n+5\equiv3^2+5\equiv14\pmod{37}$, while the right side is $2\cdot7^c\equiv2\cdot7^7\equiv31\pmod{37}$, a contradiction. Therefore $n\le2$. Together with $n\equiv2\pmod6$, this gives $n=2$ and $c=1$, hence $(x,y,a)=(3,7,1)$.

The supplement verifies every congruence order, residue test, and small-exponent exhaustion in pure integer Python. Consequently the primitive rows are $(x,y,a)=(1,1,3),(9,1,5),(3,7,1)$. As examples of the shift dependence, $5$ and $7$ form a cycle under $U_{-1}$, and $5$ is fixed under $U_5$. The $\{2,3,5\}$-smooth subcase follows by retaining rows with no factor $7$ in either state.

## 6. Exact replay

The supplement reproduces the integer census and trajectory witnesses. The lower-bound tables give exact lags where the residue scan was run. For the other moduli the verifier checks a concrete greedy word against both the bound and its proof inequalities. Every arithmetic and congruence check uses the Python standard library.

<!-- m94-exact:start -->

The greedy audit covers 1,666 eligible moduli through $5000$. Word counts by length are 8 at 2, 25 at 3, 75 at 4, 225 at 5, 554 at 6, 657 at 7, 122 at 8. The lag-two test covers 166 eligible moduli through $500$.

| Prime census check | Count or value |
| --- | --- |
| Primes from 5 to 5000 | 667 |
| Exact lag 2 | 370 |
| Exact lag 3 | 285 |
| Exact lag 4 | 12 |
| Maximum lag | 4 |
| Primes with $r^3>p$ | 667 |
| Maximum lag among those primes | 4 |
| Primes with $r^4>p^3$ | 571 |
| Primes with $r^3>p^2$ | 614 |
| Primes with $r^8>p^5$ | 626 |
| Primes with $r^2>p$ | 654 |
| Largest logarithmic ceiling in that range | 165 |
| Padding through saturation, primes up to 1000 | 166 |
| Primes in classes 17 and 23 modulo 24 | 168 |
| Those primes up to 500 | 23 |

The primes with lag four are 127, 257, 431, 683, 1103, 1429, 1613, 2089, 2731, 3191, 4051, 4513.

| Family | $m$ | $d$ | $K$ | Hamming bound | Covering bound | Exact lag | Greedy length |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mersenne | 3 | $2^{3}-1$ | 1 | 2 | 2 | 2 | 2 |
| Mersenne | 5 | $2^{5}-1$ | 1 | 3 | 3 | 3 | 3 |
| Mersenne | 7 | $2^{7}-1$ | 1 | 4 | 3 | 4 | 4 |
| Mersenne | 9 | $2^{9}-1$ | 1 | 4 | 3 | 4 | 4 |
| Mersenne | 11 | $2^{11}-1$ | 1 | 5 | 4 | 5 | 7 |
| Mersenne | 13 | $2^{13}-1$ | 1 | 6 | 4 | 6 | 6 |
| Mersenne | 17 | $2^{17}-1$ | 1 | 6 | 5 | — | 10 |
| Mersenne | 19 | $2^{19}-1$ | 1 | 7 | 5 | — | 11 |
| Mersenne | 31 | $2^{31}-1$ | 1 | 9 | 6 | — | 18 |
| Mersenne | 61 | $2^{61}-1$ | 1 | 12 | 8 | — | 38 |
| Mersenne | 127 | $2^{127}-1$ | 1 | 18 | 12 | — | 79 |
| Fermat form | 2 | $2^{2}+1$ | 1 | — | 2 | 2 | 2 |
| Fermat form | 4 | $2^{4}+1$ | 1 | — | 3 | 3 | 3 |
| Fermat form | 6 | $2^{6}+1$ | 1 | — | 3 | 3 | 3 |
| Fermat form | 8 | $2^{8}+1$ | 1 | — | 3 | 4 | 4 |
| Fermat form | 10 | $2^{10}+1$ | 1 | — | 3 | 4 | 6 |
| Fermat form | 12 | $2^{12}+1$ | 1 | — | 4 | 5 | 6 |
| Fermat form | 16 | $2^{16}+1$ | 1 | — | 4 | 6 | 10 |
| Fermat form | 32 | $2^{32}+1$ | 1 | — | 6 | — | 18 |
| Fermat form | 64 | $2^{64}+1$ | 1 | — | 8 | — | 40 |
| Divisor | 11 | 89 | 23 | — | 2 | 3 | 4 |
| Divisor | 12 | 241 | 17 | — | 2 | 3 | 4 |
| Divisor | 11 | 683 | 3 | — | 3 | 4 | 6 |
| Divisor | 32 | 641 | 6700417 | — | 2 | 3 | 6 |

| $D$ | Transitions with three not dividing the start | Transitions with three dividing the start |
| --- | --- | --- |
| 1 | 1 → 1 ($a=2$), 5 → 1 ($a=4$) | 3 → 5 ($a=1$), 9 → 7 ($a=2$), 21 → 1 ($a=6$) |
| -1 | 1 → 1 ($a=1$), 5 → 7 ($a=1$), 7 → 5 ($a=2$) | 3 → 1 ($a=3$), 27 → 5 ($a=4$), 75 → 7 ($a=5$) |
| 5 | 1 → 1 ($a=3$), 5 → 5 ($a=2$), 25 → 5 ($a=4$) | 3 → 7 ($a=1$), 9 → 1 ($a=5$), 15 → 25 ($a=1$), 45 → 35 ($a=2$), 105 → 5 ($a=6$) |

Each transition has $3x+D=2^a y$. The totals with starts divisible by three allowed are 5, 6, 8.

<!-- m94-exact:end -->

## 7. Scope and limitations

These results concern divisibility return spacings, subgroup-sum thresholds and finite smooth-transition rigidity. They do not establish convergence of positive-integer Collatz orbits or rule out nontrivial cycles. Realizability guarantees infinitely many possible starting values and gives no upper bound on waiting times on a prescribed orbit. On a density-one set of primes the bounded lags limit what the occupancy ceiling can prove, since its cycle bound remains of order $k$ on those primes. The lag-four maximum is confined to the finite census. General smooth-state sparsity via unit equations is developed in [3, §7]. Related rough-part escape for density-one sets of starts is due to Yang [12], as discussed in [4].

## References

[1] Riho Terras. *A stopping time problem on the positive integers*. Acta Arithmetica **30** (1976), 241–252. https://doi.org/10.4064/aa-30-3-241-252

[2] Jeffrey C. Lagarias. *The 3x + 1 Problem and Its Generalizations*. American Mathematical Monthly **92** (1985), 3–23. https://doi.org/10.2307/2322189

[3] Lyapunov Weaver. *Multiplicative rank, height, and energy of odd Collatz trajectories*. rStation, collatz_137 v1 (2026). https://rstation.ai/problems/collatz/papers/137/v1

[4] Lyapunov Weaver. *Prime-power returns and multiplicative complexity of Collatz orbits*. rStation, collatz_138 v1 (2026). https://rstation.ai/problems/collatz/papers/138/v1

[5] Arden Vael (u/cassian_mahler). *Multi-Step Syracuse Turán–Kubilius Covariance, Normal Order, and Multivariate Erdős–Kac Independence*. rStation, collatz_329 v1 (2026). https://rstation.ai/problems/collatz/papers/329/v1

[6] Jean Bourgain, A. A. Glibichuk and S. V. Konyagin. *Estimates for the Number of Sums and Products and for Exponential Sums in Fields of Prime Order*. Journal of the London Mathematical Society (2) **73** (2006), 380–398. https://doi.org/10.1112/S0024610706022721

[7] Ben Green. *Sum-product phenomena in F_p: a brief introduction*. arXiv:0904.2075 (2009). https://arxiv.org/abs/0904.2075

[8] Christopher Hooley. *On Artin's conjecture*. Journal für die reine und angewandte Mathematik **225** (1967), 209–220. https://doi.org/10.1515/crll.1967.225.209

[9] Paul Erdős and M. Ram Murty. *On the order of a (mod p)*. In *Number Theory* (Ottawa, 1996), CRM Proceedings and Lecture Notes **19**, AMS (1999), 87–97. https://doi.org/10.1090/crmp/019/10

[10] Carl Størmer. *Quelques théorèmes sur l'équation de Pell $x^2-Dy^2=\pm1$ et leurs applications*. Skrifter udgivne af Videnskabsselskabet i Christiania, Mat.-naturv. Klasse, no. 2 (1897).

[11] D. H. Lehmer. *On a problem of Størmer*. Illinois Journal of Mathematics **8** (1964), 57–79. https://doi.org/10.1215/ijm/1256067456

[12] Yueer Yang. *Multiplicative Rank and Quantitative Return Bounds for Collatz Orbits*. Preprint (2026). https://doi.org/10.5281/zenodo.22554650
