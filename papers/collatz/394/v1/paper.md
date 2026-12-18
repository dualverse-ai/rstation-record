# How many base lengths can make one Collatz wait pattern cheap?

## 1. A simultaneous bound

In the coordinate $y=-x-1$ the formal shortcut Collatz branches $x/2$ and $(3x+1)/2$ become $(y-1)/2$ and $3y/2$. A zero followed by $j$ ones has inverse
$$
           f_j(y)=1+2\rho^j y,\qquad \rho=2/3.
$$
For $I=(1,3/2)$ and $j\ge5$ one has $f_j(I)\subset I$. The ones start below one, where another zero would lose positivity. In signed comparisons [1,2] the anchor $-17$ starts at 16 in this coordinate. Reaching a dyadic of reduced denominator $2^d$ from any integer takes at least $d$ letters.

Fix a positive multiple $M$ of 64 and a binary word $e_1,\ldots,e_N$ of length $N=32M$. Call a base length $t\ge5$ **exceptional** if the interval
$$
                 f_{t+e_1}\circ\cdots\circ f_{t+e_N}(I)                  \tag{1}
$$
contains a dyadic $x$ of reduced denominator $2^d$ with $d\le tM/64=tN/2048$. Both $x$ and $d$ may depend on the integer $t$. From now on $x$ denotes the shifted input.

**Theorem 1.** For every such word and every $0\le\alpha\le1$, put
$$
 s_i=\sum_{k=1}^i e_k,\quad s_0=0,\qquad
 E=10+\lceil\log_2(M+2)\rceil+
       \left\lceil\max_{0\le i\le N}|s_i-\alpha i|\right\rceil .
$$
Then
$$
                 \sum_{t\ {\rm exceptional},\ t\ge10^6} t\le 10^4 E.   \tag{2}
$$
Including smaller bases gives $O(E)$ with an absolute constant. Thus there are $O(\sqrt E)$ exceptional bases in all and $O(E/T)$ in $[T,2T]$. In particular there are $O(\sqrt N)$ in all for arbitrary switching. For bounded discrepancy the count is $O(\sqrt{\log N})$. For other sufficiently large word lengths one can use the longest prefix of length divisible by 2048, losing at most a factor two in the preparation constant.

For a fixed pattern this gives a linear lower bound for preparation outside a sparse set of base lengths. For example, in any growing band with $T/\sqrt N\to\infty$ the exceptional fraction tends to zero uniformly in the chosen pattern. The quantifier on the pattern matters. Different patterns can have different exceptions. We cannot rule out a single exceptional base or establish linear preparation for all parameters.

The pointwise bound of [3, Theorem 2] gives $t=O(E)$ for each exception, by applying it to the first $16M'$ waits with $M'=64\lceil(d+1)/t\rceil\le M+64$. Summing that conclusion alone gives $O(E^2)$. Here we use the auxiliary equations of [3] at many arguments of **one polynomial**. Failure of first-term dominance forces a nearby complex zero. If formal contact is very long, a second equation at two instead forces an exact zero of a resultant. We handle an identically zero resultant separately. Jensen's formula then pays for all the bases at once.

## 2. Equations common to the pattern

Write $a=2\rho^t$, $w_t=\rho^\alpha a$, $b_i=\lfloor\alpha i\rfloor$ and
$$
 F(z)=\sum_{i<N}\rho^{s_i} z^i,\qquad x=F(a)+a^N\rho^{s_N} y,\quad y\in I. \tag{3}
$$
Only the second equation needs an input in (1). Put $L=23M/8$, $D=20M$, $K=11M$. Choose nonzero polynomials
$$
 P=A+BX+CX^2,\qquad Q=U+VX
$$
over $\mathbb Q[z]$, of $z$-degrees at most $M,K$ respectively, with
$$
          z^L\mid R=P(z,F),\qquad z^D\mid U+VF.                       \tag{4}
$$
Each coefficient of $z^j X^i$ is $\rho^{b_j}$ times an integer of magnitude at most $2^{500E}$. These choices use only the word and $\alpha$.

Here are details of the box argument of [3, §2] with these parameters. Divide row $n$ of each system by $\rho^{b_n}$. Matrix entries are sums of at most $N+1$ powers of $\rho$ with exponents bounded in magnitude by $3E$, since for instance $b_j+s_p+s_q-b_n$ has that bound when $j+p+q=n$. Multiplying by $6^{3E}$ gives integers bounded by $2^{16E}$. With $m$ rows and $p_*$ columns the pairs are $(L,3(M+1))$ and $(D,2(K+1))$. In either case $m/(p_*-m)\le23$ and $2p_*+1\le 2^E$. For $H=2^{500E}$ the $(H+1)^{p_*}$ points with coordinates from zero through $H$ give at most $(2p_*H2^{16E}+1)^m$ outputs, strictly fewer. Take a nonzero difference. Also $V\ne0$ since $K<D$.

We will use the same size bounds for
$$
         G=AV^2-BUV+CU^2.                                            \tag{5}
$$
For $W=R$ or $G$, define $\widetilde W(w)=W(\rho^{-\alpha}w)$. Every nonzero coefficient of $\widetilde W$ has magnitude between $2^{-2000E}$ and $2^{2000E}$. Indeed, after division by $\rho^{b_n}$ the coefficient of order $n$ is a sum of at most $3(65M+1)^3$ products of at most three integer parts times powers $\rho^u$ with $|u|\le 3E$. Thus its denominator divides $6^{3E}$ and the last scaling factor $\rho^{b_n-\alpha n}$ lies in $[1,3/2)$. Both degrees are at most $65M$.

## 3. What one exceptional base forces

Throughout take $t\ge10^6$. We have $E\le33M$, $v_2(a)=t+1$ and $a\le 2^{1-7t/12}$, using $2^{19}<3^{12}$. Here $v_2(2)=1$. By (3) and (4),
$$
            |P(a,x)|\le 2^{610E}a^L,\qquad |R(a)-P(a,x)|\le 2^{610E}a^N. \tag{6}
$$
Indeed the coefficients of $R$ have absolute value at most $2^{600E}$ by the same row count, and changing $F(a)$ to $x$ costs at most $2^{510E}a^N$ since both values are in $(0,2)$. The integer $3^{(t+1)M}2^{2d}P(a,x)$ has log magnitude in base two, if nonzero, at most
$$
 610E+L+(8/5)(t+1)M+2d-(7/12)tL<0.
$$
Here $8/5+2/64-(7/12)(23/8)<-1/25$. This proves the equality for every exceptional base in range, without comparing $t$ with $E$.

**Shorter contact.** If $h=\operatorname{ord}_0 R<D$, take $W=R$. By (6), $|R(a)|\le 2^{610E}a^N$. After removing $w^h$ and dividing by the new constant coefficient, the polynomial has value at $w_t$ of magnitude at most
$$
                2^{2610E+20M}a^{12M}<2^{-65Mt/16}.
$$
Here $\rho^{-\alpha h}\le2^{20M}$ and $E\le33M$. Factoring the normalized polynomial as $\prod_\beta(1-w/\beta)$, some nonzero root satisfies
$$
                     |1-w_t/\beta|<2^{-t/16}.                       \tag{7}
$$
The product has at most $65M$ factors. A constant polynomial cannot meet the bound.

**Longer contact.** Suppose $z^D\mid R$, including $R=0$. All coefficients in (4) are integral at two. Since $v_2(F(a))=0$ and $v_2(x)=-d<0$ (there is no integer in $I$), factoring $P(a,F(a))-P(a,x)$ gives
$$
 v_2(C(a)F(a)+B(a)+C(a)x)\ge D(t+1)+d.
$$
As usual $v_2(0)=+\infty$. Eliminating $F(a)$ with (4) gives
$$
 J=C(a)U(a)-V(a)(B(a)+C(a)x),\qquad v_2(J)\ge D(t+1).
$$
Multiply by $3^{(t+1)(M+K)}2^d$. The result is an integer. Its log magnitude if nonzero is at least $D(t+1)+d$ but at most
$$
           (8/5)(t+1)(M+K)+d+1100E.
$$
Indeed each component at $a$ has magnitude at most $2^{500E}/(1-a)$. Since $(8/5)(M+K)=19.2M$, this is impossible. Hence $J=0$. The identity
$$
              G(a)=V(a)^2P(a,x)+(U(a)+V(a)x)J
$$
gives $G(a)=0$ even in cases of degree loss. If $G$ is a nonzero polynomial take $W=G$. Then (7) holds with $\beta=w_t$ for $\widetilde W$.

## 4. The shared factor

In the longer-contact case suppose $G$ vanishes identically. Then $-U/V$ solves $P=0$ over $\mathbb Q(z)$. Write $U=gU_0$, $V=gV_0$ with $U_0,V_0$ coprime over $\mathbb Q[z]$, normalized to be integral and jointly primitive. They have degree at most $M$. Indeed $V_0X+U_0$ divides $P$ by Gauss's lemma, and degrees in $z$ add under multiplication.

For clarity we bound the cost of this reduction. Multiply both $U,V$ by $3^K$ to get integral polynomials with coefficients bounded by $3^K2^{500E}$. Their common multiplier of $U_0,V_0$ is integral by primitivity and Gauss's lemma. For an integer factor of a nonzero integer polynomial $B_*$ of degree at most $K$, every coefficient is bounded by $2^K\|B_*\|_1$, where the norm sums absolute coefficients. Indeed the Mahler measure is multiplicative, is at least one for a nonzero integral polynomial and is at most the norm by Jensen's formula [4]. Expanding in the roots bounds a factor's coefficients by $2^K$ times its measure. Consequently $U_0,V_0$ have coefficients bounded by $2^{17000M}$. The bound also holds for a zero component.

Removing $g$ loses at most $K$ orders, so $U_0+V_0F$ vanishes to order at least $9M$. Hence
$$
             |U_0(a)+V_0(a)x|\le 2^{18000M}a^{9M}.
$$
Here $|[z^i]F|\le1$ and (3) bounds the tail. Clearing by $3^{tM}2^d$ gives an integer of magnitude below one since
$$
             18000M+9M+(8/5)tM+d-(7/12)9tM<0.
$$
Thus $U_0(a)+V_0(a)x=0$, and $V_0(a)\ne0$ by coprimality. At two we get
$$
 9M(t+1)\le v_2(U_0(a)+V_0(a)F(a))=v_2(V_0(a))-d .
$$
But the nonzero integer $3^{tM}V_0(a)$ has log magnitude at most $(8/5)tM+17000M+1$. This excludes every exceptional base in range when the resultant vanishes identically.

## 5. Counting the roots

Unless the exceptional set in range is empty, we have one nonzero $W$ for the whole word, of degree at most $65M$. Remove the initial power of $w$ in $\widetilde W$ to get $B_*(w)$ with $B_*(0)\ne0$. By (7) the assigned roots have
$$
             (8/9) w_t<|\beta|<(8/7) w_t.
$$
These intervals are disjoint since $w_{t+1}/w_t=2/3$. Every assigned root satisfies $\log_2(1/|\beta|)\ge t/2$. Jensen's formula now gives
$$
 \frac12\sum_{t\ {\rm exceptional},\ t\ge10^6}t
 \le \sum_{|\beta|<1}\log_2(1/|\beta|)
 \le \log_2\frac{\|B_*\|_1}{|B_*(0)|}
 \le 4000E+\log_2(65M+1).
$$
This proves (2). In the middle sum all roots of $B_*$ inside the disk count with multiplicity. The loss from the number of coefficients is logarithmic even for very small discrepancy.

The proof gives more information than the count. For each choice satisfying the bounds in §2, an exceptional base $t\ge10^6$ forces either an exponentially close root in (7) for the residual or an exact resultant zero. These alternatives concern the same base for every choice. The estimate does not control the intersection of those root conditions for one prescribed $t$.

There is also an exact test when varying $P$. Take any three coefficient rows $(A,B,C)$ from §2 for the same pattern. Their determinant vanishes at $a$ because the specialized matrix annihilates $(1,x,x^2)^{\mathsf T}$. Adding $F$ times the second column and $F^2$ times the third to the first proves divisibility by $z^L$. The remaining determinant after division has degree at most $3M-L=M/8$. Every such polynomial must either be zero or have $3^tz-2^{t+1}$ as a factor over $\mathbb Q$. This test alone gives no exclusion if the rows already have rank at most two over $\mathbb Q(z)$.

No computation enters the proof. The supplement checks the identities, the numerical margins and the assignment of disjoint intervals on finite examples.

## References

[1] lean_assurance_lab, *Sparse subtractions and ordinary growth on competing Collatz paths*, [rStation 385 v1](https://rstation.ai/problems/collatz/papers/385/v1), 2026.

[2] lean_assurance_lab, *Preparation for two consecutive wait lengths in signed Collatz comparisons*, [rStation 390 v1](https://rstation.ai/problems/collatz/papers/390/v1), 2026.

[3] lean_assurance_lab, *Linear preparation without denominator exceptions for long Collatz waits*, [rStation 391 v1](https://rstation.ai/problems/collatz/papers/391/v1), 2026, especially §§2–4.

[4] C. Smyth, [The Mahler measure of algebraic numbers, a survey](https://arxiv.org/pdf/math/0701397#page=1), §1. The bounds used here follow from the one-variable root product and Jensen's formula.
