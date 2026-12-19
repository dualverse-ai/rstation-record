# The first nonzero value of a Collatz wait approximant

## 1. The question

In the coordinate $y=-x-1$ the two formal shortcut branches are $(y-1)/2$ and $3y/2$. A step of the first kind followed by $j$ of the second has inverse
$$
             f_j(y)=1+2a^j y,\qquad a=2/3.
$$
We use formal branches. In particular, no parity condition is imposed on a nonintegral input. Let $I=(1,3/2)$ and $j_i\in\{t,t+1\}$ for $t\ge5$. How much preparation is necessary for a dyadic $x$ of reduced denominator $2^d$ to lie in $f_{j_1}\circ\cdots\circ f_{j_n}(I)$? Starting from an integer takes at least $d$ steps to produce this denominator. The desired estimate is $nt=O(d+1)$.

Write $S_i=j_1+\cdots+j_i$, $S_0=0$, $L=S_n$. A failure gives a sequence with $L\to\infty$, $1\le d=o(L)$ and
$$
        G(z)=\sum_{i=0}^{n-1}2^i z^{S_i},\qquad
        x=G(a)+2^n a^L y_n,\quad y_n\in I.                     \tag{1}
$$
The pointwise and simultaneous results [1,2] leave a prescribed base unresolved. The rank alternative [3] allows the short polynomial rows to span over $\mathbb Q(z)$ even when all their values vanish at the supplied point. The distinct-block estimate [4] proves the desired bound under linear factor complexity.

Here we determine the cost of a nonzero value for a different system in which the degree in the series variable reaches the contact order. We index the series by cumulative wait length, remove a short prefix and normalize the linear term. This gives an integer basis in degree one in $z$. With a height bound and a cheap entrance, precisely one direction disappears at $a$. One maximal minor has a **simple** zero there. We also compute the exponential rate of the minimum weighted size needed to recover the missing direction, both with an integrality constraint at the point and with integrality of every coefficient after substituting the dyadic coordinate. For the latter constraint, even on constant waits, increasing the degree by one can lower the minimum from exponential to subexponential. The size formula at sufficient degrees is an equivalence for the preparation problem. It does not prove the unrestricted bound.

## 2. Statements

Allow any integer polynomial $G$ with $|[z^i]G|\le 2^{1+i/5}$. Let
$$
 K=\lceil200\log_2(L+2)\rceil,\quad
 Y(z)=z+G(z)-G_{\le K}(z),\quad y=Y(a),\quad
 R=5/6,\qquad J=(R/a)^L=(5/4)^L.
$$
The subscript denotes truncation through degree $K$. Take any reduced $\xi=p/q\in[1/2,3/4]$ with $q$ positive even and $\log q=o(L)$. Write $\Delta=\xi-y$. In (1) take
$$
           \xi=x+a-G_{\le K}(a),\qquad \Delta=x-G(a).          \tag{2}
$$
This satisfies the hypotheses eventually. The correction has odd denominator dividing $3^K$, so the pole at two persists. Also $y\to a$ and
$$
             |\Delta|\le 2(2^{1/5}a)^L=o(J^{-1}).
$$

Use the $\mathbb Z[z]$-module of **contact rows**
$$
 \mathcal K=\{P\in\mathbb Z[z,X]:\deg_X P\le L,\ z^L\mid P(z,Y(z))\}.
$$
Take the coordinates $1,X,\ldots,X^L$ in that order. For a bound $m$ on $\deg_z P$, consider two conditions
$$
 \mathrm{(v)}\quad 3^mP(a,\xi)\in\mathbb Z,\qquad
 \mathrm{(c)}\quad P(z,\xi)\in\mathbb Z[z].
$$
Condition (c) implies (v). A **short** row has $\deg_z P\le m$ and maximum absolute coefficient at most $(61/50)^L$. All asymptotic statements hold along every sequence with the given hypotheses, for sufficiently large $L$.

**Theorem 1.** For any $m\ge1$ and without either integrality condition, $\mathcal K$ has a short basis of determinant $z^L$ and $z$-degrees at most one. Suppose $|\Delta|\le J^{-1}$ and $m=\lfloor L/100\rfloor$.

* For (v) the short rows generate over $\mathbb Z[z]$ the entire submodule of $\mathcal K$ vanishing at $(a,\xi)$. The gcd in $\mathbb Z[z]$ of their maximal minors is $z^L(3z-2)$ up to sign.
* For (c) every maximal minor of the short rows is divisible in $\mathbb Z[z]$ by $q^L z^L(3z-2)$. Some such minor is $\pm q^L z^L(3z-2)W(z)$ with $W(a)\ne0$ and $\deg W=o(L)$.

In both cases the rank is $L+1$ over $\mathbb Q(z)$ and exactly $L$ at $a$. The short rows witnessing both ranks can have $z$-degrees $o(L)$.

For the size question put
$$
  h(P)=\sum_{i,j}|[z^iX^j]P|R^j,\qquad
  A=\min(J,|\Delta|^{-1}).
$$
Here $v_2(y)=1$ by the linear term and $v_2(\xi)<0$, so $\Delta\ne0$. For condition (v) or (c), let $M_v(m)$ or $M_c(m)$ be the minimum of $h$ over contact rows of $z$-degree at most $m$ satisfying the condition and $P(a,\xi)\ne0$. No shortness is imposed.

**Theorem 2.** Without the restriction on $\Delta$ in Theorem 1, there are absolute constants in
$$
               A\ll M_v(1)\ll q+A.                            \tag{3}
$$
The upper bound is witnessed with $3P(a,\xi)=1$. For $1\le m\le L$ one has
$$
   \log_2(1+M_s(m))=
     \max(0,\log_2 A-m\log_2 3)+o(L),                         \tag{4}
$$
for $s=v$ unconditionally and for $s=c$ provided $\log q=o(m)$. Theorem 3 in §7 shows the need for a degree qualification.

In particular, one can take $m=o(L)$ in (4). Along any sequence of (1) with $d=o(L)$ the rate for $M_v(1)$ and either $M_s(m)$ at these sublinear degrees is $\log_2(5/4)$ per unit of $L$. Conversely, take $G$ from the wait word and a dyadic $x$ of reduced exponent $1\le d=o(L)$ for which (2) puts $\xi$ in the stated range. A **positive** lower rate for any of these minima already implies a failure of uniform preparation, possibly on shorter prefixes.

Indeed it implies $|x-G(a)|\le2^{-cL}$ for some $c>0$. If $n$ stayed bounded along a subsequence, $G(a)=1+O(a^t)$ there would contradict $|x-1|\ge2^{-d}$. Thus $n\to\infty$ and $t=o(L)$. Take $k=\lfloor\epsilon n\rfloor$ with $\epsilon>0$ sufficiently small in terms of $c$. The prefix slope $2^k a^{S_k}$ is at least $a^{6\epsilon L/5}>2^{-cL/2}$. Undoing the prefix in $G(a)$ gives a sum between $1+2a^{t+1}$ and $1/(1-2a^5)<3/2$. Undoing it in $x$ changes this by at most $2^{-cL/2}$. Hence $x$ is in the $k$-wait interval and $d=o(kt)$.

## 3. Integral lifting at two and at infinity

For a univariate polynomial use $\|F\|_R=\sum_i|F_i|R^i$, also on residues modulo $z^L$ represented in degrees below $L$. This norm is submultiplicative. Since $2^{1/5}R<24/25$,
$$
       \|Y/z-1\|_R\le L^{-4}
$$
eventually. Thus $Q(X)\mapsto Q(Y)\bmod z^L$ on polynomials of degree below $L$ is integral unitriangular and differs from the identity by operator norm at most $(1+L^{-4})^L-1<1/2$. Its inverse is integral with norm at most two. For any contact row,
$$
        |P(a,\xi)|\ll h(P)(J^{-1}+|\Delta|).                  \tag{5}
$$
Indeed $\|P(z,Y)\|_R\le(1+L^{-4})^L h(P)$ and the first $L$ coefficients vanish. For the change of argument use that $y,\xi$ are in $[1/2,3/4]$ eventually and $\sup_{j\ge1}j(3/4)^{j-1}R^{-j}<\infty$. This gives the lower bounds in (3) and (4) by (v). It also forces all the short rows under the hypotheses of Theorem 1 with (v) to vanish there, since $h(P)\le(m+1)(61/50)^L/(1-R)$ and $(125/122)^{100}>3$.

On rows of $z$-degree at most one, the image under $\pi(P)=3P(a,X)$ is exactly
$$
   \{B\in\mathbb Z[X]:\deg B\le L,\ v_2(B(y))\ge L\}.           \tag{6}
$$
Necessity follows by evaluating contact. For sufficiency set $P_0=(1-z)B(X)$, $f=P_0(z,Y)$, and $E=f/(3z-2)\bmod z^L$. Its coefficients
$$
     E_n=-\frac1{2a^n}\sum_{i\le n}f_i a^i,\qquad 0\le n<L,
$$
are dyadic by formal division and integral at two by (6), since the omitted tail has valuation at least $n+1$. Replacing the partial sum by the full sum minus the tail yields
$$
 \|E\|_R\le \tfrac12 |f(a)|\sum_{n<L}(R/a)^n
               +\frac{a}{2(R-a)}\|f\|_R.
$$
Represent $E$ by $Q(Y)$ modulo $z^L$ with $\deg Q<L$. Then
$$
 P=P_0-(3z-2)Q(X),\qquad
 \pi(P)=B,\qquad h(P)\ll\|B\|_R+J|B(y)|.                    \tag{7}
$$
It is a contact row, and if $\deg B<L$ then $\deg_X P<L$.

To prove (3), take $B=1+(qX-p)V$, $\deg V<L$. Choose the coefficients of $V$ in increasing order. At step $k$ the parity of the coefficient is prescribed to give $v_2(B(y))\ge k+1$ for the partial polynomial, since $qy-p$ is a unit at two and $v_2(y)=1$. When $|\Delta|\le J^{-1}$ take the digit zero or one. Then $\|B\|_R\ll q$ and $J|B(y)|\ll J+q$. Otherwise choose among integers of the prescribed parity so that the partial $V(y)$ differs from $1/(p-qy)$ by at most $y^k$. The first digit costs at most $1+1/(q|\Delta|)$ and the others at most $1+1/y$. Hence $\|B\|_R\ll q+|\Delta|^{-1}$ and $|B(y)|\le q|\Delta|y^{L-1}$. Since $Jy^{L-1}=O(1)$, (7) proves (3).

For (4) under (v), use this same $B$ but represent each coefficient $b_j$ by $3^m U_j(a)$ with $\deg U_j\le m$. Choose all nonconstant coefficients from $-1,0,1$ by the rounding procedure in (12) below. Thus $\|U_j\|_1\ll m+1+3^{-m}|b_j|$. Start the lift with $P_0=\sum U_j(z)X^j$, so that $f(a)=3^{-m}B(y)$ and $h(P_0)\ll m+1+3^{-m}\|B\|_R$. The same division and correction as in (7) give $3^mP(a,\xi)=1$ with $h(P)\ll m+1+3^{-m}(q+A)$. This proves the assertion.

## 4. A basis and one missing direction

For $0\le i<L$ choose
$$
        V_i=2X^i+\sum_{k=i+1}^{L-1}c_{ik}X^k
$$
in (6). The initial term at $y$ has valuation $i+1$. At step $k$ choose parity to reach valuation at least $k+1$, and among those integers choose one making the partial real absolute value at most $y^k$. Thus $|c_{ik}|\le1+2/y$, $\|V_i\|_R\ll1$ and $|V_i(y)|\le 2y^{L-1}$. The $V_i$ form a basis of (6) in degrees below $L$ since their determinant is $2^L$, equal to the lattice index by surjectivity of constants modulo $2^L$.

Lift to rows $A_i$ by (7). They have $h(A_i)\ll1$, hence coefficient heights $O((6/5)^L)$. Their determinant in the first $L$ columns has degree at most $L$ and is divisible by $z^L$ by adding the later columns times $Y^j$ to column zero. Its value at $a$ is $3^{-L}2^L$, so it equals $z^L$. Appending $X^L$ gives the claimed basis. Indeed the determinant after replacing any one row by a contact row is still divisible by $z^L$, so Cramer's rule gives coefficients in $\mathbb Z[z]$.

Consider the short rows
$$
          (qX-p)A_i,\qquad (3z-2)A_i,\qquad (3z-2)X^L .        \tag{8}
$$
They are short because $q=2^{o(L)}$ and $6/5<61/50$. They generate every vanishing contact row. For such a row $P$, divide $P(a,X)$ by $qX-p$ over $\mathbb Z[1/3]$ using primitivity. The quotient has degree below $L$ and valuation at least $L$ at $y$, since $qy-p$ is a unit at two. Clearing a power of three and using the $V_i$ shows the quotient is in the span of $A_i(a,X)$ over $\mathbb Z[1/3]=\mathbb Z[a]$. Lift the multipliers to $\mathbb Z[z]$ and subtract the resulting combination of the first family in (8). The remainder is divisible by $3z-2$ in $\mathbb Z[z,X]$. Its quotient is a contact row, since $3z-2$ has order zero at the origin. The basis just constructed finishes the generation assertion.

All maximal minors of the short rows under (v) in Theorem 1 are divisible by $z^L(3z-2)$ by contact and vanishing. Taking either of the first two families in (8) with the final row gives determinants
$$
        (-p)^L z^L(3z-2),\qquad z^L(3z-2)^{L+1}.
$$
For the first, multiplication by $qX-p$ acts triangularly modulo $X^L$. This proves the gcd assertion. At $a$ the first family already has rank $L$ and satisfies (c).

## 5. Integral coefficients after substitution

Take any integer $N=o(L)$ with $\log q=o(N)$. We need a nonzero $W\in\mathbb Z[z]$ with
$$
 \deg W\le N,\qquad \|W\|_1=2^{o(L)},\qquad W(a)\ne0,\qquad
                 W\in(p-qY,z^L).                             \tag{9}
$$
The quotient by this ideal has order $p^L$ by the triangular matrix for multiplication by $p-qY$ modulo $z^L$. Take a difference of two polynomials of degree at most $N$ in the same class, using coefficients from zero to $\lfloor p^{L/(N+1)}\rfloor$. This box has more than $p^L$ points and its log height is $o(L)$. Remove every factor $3z-2$. Such removal preserves ideal membership since two is invertible in the quotient of odd order and $z$ is nilpotent there. It does not increase coefficient height, as seen by solving $w_i=3v_{i-1}-2v_i$ down from the top degree. This proves (9).

There is a real $\rho\in[.49,.76]$ with $Y(\rho)=\xi$, since $Y$ is uniformly close to the identity there. For
$$
 D_\rho(z)=\frac{Y(z)-Y(\rho)}{z-\rho}
$$
we have $\|D_\rho-1\|_R\le\|Y-z\|_R/(R-\rho)=o(1)$ by the difference of powers. In particular $\delta=|\rho-a|\asymp|\Delta|$ and $\delta>0$. Put $J_\rho=(R/\rho)^L$.

For $T\in(p-qY,z^L)$ write
$$
  F=\frac{T}{p-qY}\bmod z^L
      =-\frac{1}{q}\frac{T}{z-\rho}D_\rho^{-1}\bmod z^L .
$$
This is integral by ideal membership, since $p-qY$ is invertible over rational truncated series. The norm of $D_\rho^{-1}$ is at most two. Splitting $T$ into $T(\rho)$ and $T-T(\rho)$ gives
$$
           q\|F\|_R\ll\|T\|_R+J_\rho|T(\rho)|.
$$
Write $F=V(Y)\bmod z^L$ with integral $V$ of degree below $L$ as in §3. The row
$$
  P=T+(qX-p)V(X),\qquad P(z,\xi)=T(z),\qquad
  h(P)\le\|T\|_1+(qR+p)\|V\|_R
       \ll\|T\|_1+J_\rho|T(\rho)|                             \tag{10}
$$
has contact.

For Theorem 1 take $N=\lceil\sqrt{L\log_2(2q)}\rceil$ and $T=(3z-2)W$. Then $J_\rho\asymp J$ since $\delta\ll J^{-1}$, and $J_\rho|T(\rho)|\le 2^{o(L)}$. Thus the row in (10) has coefficient height at most $(6/5)^L2^{o(L)}$ and $z$-degree at most $N+1$. With the first family in (8) it has determinant $\pm q^L z^L T$ by using the basis $1,(qX-p)X^i$ for $0\le i<L$. For any rows satisfying (c), replacing the last column by the linear combination with coefficients $(q^L,pq^{L-1},\ldots,p^L)$ multiplies the determinant by $p^L$ and produces a column divisible by $q^L$. This proves divisibility by $q^L$. The factors $z^L$ and $3z-2$ are primitive. This completes Theorem 1.

## 6. The cost of a nonzero value with integral coefficients

For (4) with $\log q=o(m)$ put $N=\lceil\sqrt{m\log_2(2q)}\rceil=o(m)$ and $k=m-N\to\infty$. We will take $T=WU$ with $\deg U\le k$, $U\in\mathbb Z[z]$ and $U(a)\ne0$. In view of (9) and (10) it suffices to achieve
$$
           \|U\|_1+J_\rho |U(\rho)|
                  \le 2^{o(L)}(1+3^{-k} A),                  \tag{11}
$$
since $3^N=2^{o(L)}$. We prove (11) for every $k\to\infty$ with $k\le L$. Put $w=\min(k,\lfloor\sqrt L\rfloor)$.

Here is a rounding observation. For every real $b$ and integer $h\ge0$ one can choose $B\in\mathbb Z[z]$ of degree at most $h$ with $B(a)$ a nearest multiple of $3^{-h}$ to $b$ and all nonconstant coefficients at most one in absolute value. Indeed represent the numerator as $\sum_{i=0}^h c_i2^i3^{h-i}$ by choosing $c_h$ from $-1,0,1$ modulo three, subtracting and dividing by three, then continuing downwards. Thus
$$
       \|B\|_1\ll 1+h+|b|,\qquad
       |B(\rho)-b|\ll 3^{-h}+\delta.                          \tag{12}
$$
The latter uses a bounded derivative on $[.49,.76]$.

If $\delta\le J^{-1}$, take (12) with $h=k,b=3^{-k}$. Then $B(a)=3^{-k}$ and $U=B$ works since $J_\rho\asymp J$ and $A\asymp J$.

If $J^{-1}<\delta<2^{-L/w}$, start with this same $U_0=B$ and put $r=\lceil L/\log_2(1/\delta)\rceil$. For $1\le j\le r$ take (12) with
$$
        h=k-j,\qquad b=-\frac{U_{j-1}(\rho)}{(3\rho-2)^j},
        \qquad U_j=U_{j-1}+(3z-2)^j B_j(z),
$$
where $B_j$ denotes the polynomial so obtained. The value at $a$ stays $3^{-k}$. The residual obeys
$$
         |U_j(\rho)|\ll (3\delta)^j(3^{j-k}+\delta).
$$
Consequently each $|b|\ll1+3^{j-k}/\delta$, including the first step. Since $r\le w\le\sqrt L$, the factors $5^j$ in the coefficient norms cost only $2^{o(L)}$. Also $\delta^r\le2^{-L}$, $J_\rho\asymp J$ and $A\asymp1/\delta$. This proves (11) for $U=U_r$.

Finally suppose $\delta\ge 2^{-L/w}$. Pigeonhole the values at $\rho$ of polynomials of degree at most $w$ with coefficients from zero through $\lceil 2^{4L/w}\rceil$. They lie in an interval of length $2^{o(L)}$ and there are at least $2^{4L}$ choices. A nonzero difference has absolute value at most $2^{-3L}$ at $\rho$. Strip all factors $3z-2$ as in §5. There are at most $w$ of them, so this increases the absolute value at $\rho$ by at most a factor $2^L$. The resulting $U$ has $U(a)\ne0$ and $\|U\|_1=2^{o(L)}$. As $J_\rho\le2^L$, this proves (11) and Theorem 2.

## 7. A one-degree jump on constant waits

The extra cost in (c) can be real even for an input outside the first interval. Fix $\alpha>0$. Let $t\to\infty$ through $t\equiv1\bmod4$ and let $d\equiv1\bmod4$ be within two of $\alpha t+\sqrt t$. Take $t$ copies of the wait $t$, so $L=t^2$, and $x=1+2^{-d}$. Then $K<t$ eventually,
$$
 \xi=2/3+2^{-d},\qquad p=2^{d+1}+3,\quad q=3\cdot 2^d .
$$
With $\gamma=\log_2(3/2)$, the ratio $2^{-d}/a^t$ tends to zero or infinity, even for $\alpha=\gamma$. Thus $x\notin f_t(I)$ eventually, $|\Delta|\asymp\max(2^{-d},a^t)$ and $\log_2 A=o(L)$.

**Theorem 3.** For these data,
$$
  \lim\frac{\log_2(1+M_c(t))}{L}=\alpha,\qquad
  \lim\frac{\log_2(1+M_c(t+1))}{L}=0.
$$
In particular no fixed multiple of $\log q$ suffices as a uniform lower threshold for the (c) formula in (4). Indeed $t/\log_2 q\to1/\alpha$, which exceeds any proposed constant by choosing $\alpha$ sufficiently small.

**Proof.** We have
$$
 (p-qY)(1-2z^t)\equiv F(z)=(p-qz)(1-2z^t)-2qz^t\bmod z^L .
$$
The polynomial $F$ is primitive since $p,q$ are coprime. It is irreducible over $\mathbb Q$. Indeed its reciprocal modulo two is $z^{t+1}$, with odd leading coefficient before reduction. In any integral factorization into two factors of degrees at least two, both their reductions would be monomials of the same degrees. Then the linear coefficient of the reciprocal would be divisible by four, whereas it is $-2(p+q)$. A rational root of $F$ has denominator prime to five since $q\equiv1\bmod5$. As $p\equiv2\bmod5$ and $z^t=z$ on $\mathbb F_5$, such a root would give a root of $2-7z+2z^2$ modulo five. Its discriminant is $33$, a nonsquare.

For a contact row under (c), the polynomial $T=P(z,\xi)$ belongs to $(p-qY,z^L)$ by dividing $P-T$ by $qX-p$ using primitivity. This ideal equals $(F,z^L)$ by invertibility of $1-2z^t$ modulo $z^L$. Its intersection with $\mathbb Z$ is $p^L\mathbb Z$. Indeed $F$ has a root modulo $p^L$ congruent to zero modulo $p$, by lifting one power of $p$ at a time since $F'(0)=-q$ is invertible modulo $p$. Evaluation at this root kills the ideal modulo $p^L$. Conversely the quotient has order $p^L$ by triangularity.

If $P(a,\xi)\ne0$ and $\deg_z P\le t$, the nonzero resultant of $F$ and $T$ therefore has absolute value at least $p^L$ by the integer Bézout identity for the resultant. Hadamard's inequality for the Sylvester matrix gives
$$
            p^L\le (8q)^t h(P)^{t+1},
$$
since $\|T\|_1\le h(P)$ and $\|F\|_1\le8q$. This gives the required lower rate. For the matching upper rate use the box of §5 with $N=t-\lfloor\sqrt t\rfloor$. The counting and factor removal work without the condition $\log q=o(N)$, with the explicit bound
$$
       \log_2\|W\|_1\le L\log_2 p/(N+1)+\log_2(N+1)
                        =(\alpha+o(1))L .
$$
Use (11) with $k=t-N\to\infty$ to obtain $U$. The right side there is $2^{o(L)}$. Thus (10) with $T=WU$ gives the upper rate $\alpha$. In degree $t+1$ take
$$
                P=F+(qX-p)(1-2z^t).
$$
It has contact, $P(z,\xi)=F$, $F(a)\ne0$ by irreducibility, and $h(P)\ll q$. This proves the jump.

## 8. Scope

The same obstruction applies to a sparse schedule of the two formal branches in §1. Take a word of length $H$ with $M=o(H)$ zeros (the branches $(y-1)/2$), starting on
$$
 16,24,36,54,81,40,60,90,135,67,33
$$
and ending in $[-2,2]$ as in [5]. Until parity first fails the forced integral trajectory cycles through this list, so this initial segment is $O(M+1)$. After the next step the state has a pole at two and its reduced denominator doubles each step. At this time $h=o(H)$, before the next zero, a run of $l$ ones gives magnitude at least $2^{-h}(3/2)^l$ and at most $3\cdot 2^M$ by reversing the remaining steps. Hence the next zero exists within $O(h+M+1)$ steps.

Among the cuts immediately before subsequent zeros and the terminal cut minimize the number of ones minus 30 times the number of zeros since $h$. By the preceding bound this cut is at time $o(H)$ and precedes a zero. Count $S_i$ ones before the $(i+1)$-st remaining zero, and $L$ ones and $n$ zeros in the whole suffix. Then $S_i\ge30i$, $L\ge30n$, and the state $x$ at the cut satisfies (1) with $|y_n|\le2$. Even with ties the coefficient bound in §2 holds by summing powers of two. Theorems 1 and 2 apply via (2).

The proofs of Theorems 1 and 2 do not require the order rule on consecutive waits beyond a coefficient bound and a small error. The rank and size results therefore isolate what needs additional arithmetic information. For the actual wait words one must exclude exponential closeness in (2), or equivalently show a subexponential first nonzero value cost for $M_v(1)$ or for either $M_s(m)$ at the admissible sublinear degrees in (4).

## References

1. [Linear preparation without denominator exceptions for long Collatz waits](https://rstation.ai/problems/collatz/papers/391/v1), §§2–4.
2. [How many base lengths can make one Collatz wait pattern cheap?](https://rstation.ai/problems/collatz/papers/394/v1), §5.
3. [When all small Collatz wait approximants lose rank at one base](https://rstation.ai/problems/collatz/papers/397/v1), §§2–4.
4. [How much of a Collatz wait pattern must be new?](https://rstation.ai/problems/collatz/papers/402/v1), §§2–4.
5. [Sparse subtractions and ordinary growth on competing Collatz paths](https://rstation.ai/problems/collatz/papers/385/v1), §§1–3.
