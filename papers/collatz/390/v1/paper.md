# Preparation for two consecutive wait lengths in signed Collatz comparisons

## 1. A bound without a switch count

Use the shortcut Collatz branches $x/2$ and $(3x+1)/2$, allowing formal choices of branch. In the coordinate $y=-x-1$ these maps, labeled zero and one, become
$$
                   (y-1)/2,\qquad 3y/2.
$$
For example the signed anchor $-17$ starts at $16$ in this coordinate. On a positive path a zero is impossible below one if positivity is to continue. We ask how expensive it is to prepare a long succession of zeros separated by large numbers of forced ones.

Put $\rho=2/3$, $I=(1,3/2)$, and $f_j(y)=1+2\rho^j y$. This is the inverse of the block consisting of a zero and $j$ ones. For $j\ge5$, $f_j(I)\subset I$, and all the ones in that block start below one. For a positive integer $l$ consider
$$
     x\in f_{j_1}\circ\cdots\circ f_{j_l}(I),
     \qquad j_k\in\{t,t+1\},\qquad t\ge5.                         \tag{1}
$$
The order is arbitrary. Even when $t$ is very large, every finite address in (1) occurs after some preparation from 16. Indeed $u$ ones followed by $v$ zeros give $(16(3/2)^u+1)/2^v-1$. These values are dense on the positive line by irrationality of $\log_2(3/2)$, and a positive endpoint ensures positivity throughout.

**Theorem 1.** If $x$ in (1) is dyadic with reduced denominator $2^d$, then, for an absolute $c>0$,
$$
                 d+1\ \ge\ c\, t\min(l^{1/4},t).                  \tag{2}
$$
More explicitly put $M=64\lceil(d+1)/t\rceil$. If $t\ge10^5 M$, then
$$
 l\le 200M^4 .
$$
In this range, unless
$$
              |d-r(t+1)|\le 200M\quad
                 \text{for some integer }1\le r\le M,            \tag{3}
$$
one has $l<23M/8$. Thus outside the indicated intervals the length in letters is $O(d+1)$.

After $i$ preparatory letters from 16 one has $d\le i$, so (2) applies with $i+1$ on the left. For the finer test (3) use the reduced exponent. In fact, once the first parity error at the signed anchor occurs, the denominator doubles at that letter and every subsequent letter. A fully legal prefix stays integral and cannot end in $I$.

The earlier signed comparison [1, §§2–3] bounds the number of zeros by examining residuals at many scales. Its lower bound of order $\log q\log\log q$ for $q$ ones on a bounded return also follows for the positive word alone. Here a return with $l$ large waits already pays $l$ zeros, and we bound the cost **before** those zeros. The connection to the single controlled integer path is in [2, §§2–4]. Weaver [3, Theorem 9] controls the length of legal positive rational trajectories with a given number of periodic pieces. Arbitrary switching here can require many pieces. The integer problem at slope $9/8$ in [4, Proposition 5] comes from two aligned pairs with equal product. In (1) the products vary. We require no legal integer lift of the chosen branches.

We use a quadratic auxiliary polynomial. A large dyadic denominator forces one of its branches to have a pole at the origin in the formal variable. The real address must follow the other branch. A finite test on the Taylor coefficients then forces rationality if the address is too long. The infinite rationality principle has a much wider precedent in Bézivin's theorem on D-finite series [5, §1]. We need an explicit finite stopping index and give an elementary proof in this case.

## 2. A small equation and the denominator restriction

It suffices to work with $t\ge10^5 M$ and $l\ge L=23M/8$. Set $a=2\rho^t=2^{t+1}/3^t$ and let $s_n$ count occurrences of $t+1$ in the first $n$ waits. Put $c_n=\rho^{s_n}$, so $c_0=1$. Unrolling (1) gives
$$
           x=\sum_{n=0}^{l-1} c_n a^n+c_l a^l y,\qquad y\in I.   \tag{4}
$$
In particular $0<x-1<3\rho^t$, so $d>7t/12-2$ using $(3/2)^{12}>2^7$.

Write $F(z)=\sum_{n<L}c_n z^n$. There is a nonzero polynomial
$$
        P(z,X)=A(z)+B(z)X+C(z)X^2,\quad A,B,C\in\mathbb Z[z],
$$
of degree at most $M$ in $z$, with coefficients bounded by $2^{200M}$, such that $P(z,F(z))$ vanishes through degree $L-1$. Indeed the $L$ conditions on $p=3(M+1)$ unknowns have integer entries of absolute value at most $(L+1)3^L<2^{6M}$ after multiplication by $3^L$. For the quadratic terms use $s_i+s_j\le i+j$. The box $\{0,\ldots,H\}^p$ with $H=2^{200M}$ has more points than the at most $(2pH2^{6M}+1)^L$ outputs, since $p-L\ge M/8$ and $M\ge64$. Subtract two inputs.

Equation (4) gives $|x-F(a)|\le 2a^L$. Summing the coefficients of $P(z,F(z))$ in absolute value and using this error yields $|P(a,x)|\le 2^{210M}a^L$. Multiplication by $3^{tM}2^{2d}$ gives an integer whose base-two log magnitude, if nonzero, is at most
$$
              210M+L+(8/5)tM+2d-(7/12)tL <0
$$
by $d\le tM/64$. Hence $P(a,x)=0$. Strip the maximal common power of $z$ from $A,B,C$, retaining the same notation. The evaluated identity persists, and $P(0,1)=0$ since $L>M$.

For any nonzero one of these three polynomials $J$, write $h=\operatorname{ord}_0 J$. Then
$$
                 v_2(J(a))=(t+1)h+v_2([z^h]J),                   \tag{5}
$$
since the leading term has strictly least valuation. Here $v_2(2)=1$. If $C(0)\ne0$ then $C(a)x^2$ has strictly least valuation in the equation. Thus $C(0)=0$ and $B(0)=-A(0)\ne0$. Now $B(a)x$ has smaller valuation than $A(a)$, so $C$ is nonzero and
$$
 d=v_2(C(a))-v_2(B(a)).
$$
This proves (3) with $r=\operatorname{ord}_0 C$. In particular all these arguments are independent of the number of switches.

## 3. A regular branch that cannot be rational

Let $G(z)=\sum_{n\ge0}g_n z^n$ be the unique rational-coefficient formal power series with $g_0=1$ and $P(z,G)=0$. The coefficient of the new unknown at every order is $B(0)\ne0$. Set
$$
 C=z^r C_*,\quad D=B^2-4AC,\quad S=2CG+B,
$$
so $S^2=D$ and $S(0)=B(0)$. From $2DS'-D'S=0$ we get
$$
 U zG'+VG=W,\qquad
 U=4DC_*,\quad V=4D(rC_*+zC_*')-2zD'C_*,\quad
 W=z^{1-r}(D'B-2DB').                                             \tag{6}
$$
The left side shows that $W$ has no negative powers. All three are integer polynomials of degree at most $R=3M$ with coefficients at most $2^{700M}$ in absolute value. Indeed each expression involves products of at most three input polynomials with at most one differentiation or factor $r$. Also $U_0\ne0$ and $V_0=rU_0$, using subscripts for coefficients. Thus for $n\ge1$
$$
 U_0(n+r)g_n=W_n-\sum_{j=1}^{\min(n,R)}
                   ((n-j)U_j+V_j)g_{n-j}.                        \tag{7}
$$

For use in estimates extend the $c_n$ after index $l$ by keeping them constant. Put $H_1=2^{1000M}$. Since $c_{n-j}/c_n\le(3/2)^j$ and $W_n=0$ for $n>R$, (7) gives
$$
 \frac{|g_n|}{c_n}\le H_1\max\left(1,\max_{0\le j<n}|g_j|/c_j\right).
$$
Here for $n\le R$ one uses $1/c_n\le(3/2)^R$, and $(n+1)/(n+r)\le1$. Consequently $G$ converges absolutely at $a$ and $|G(a)|\le2$. The two bounded real roots $G(a)$ and $x$ must coincide, since $B(a)+C(a)(G(a)+x)$ differs from $B(0)$ by less than $1/2$ by the coefficient bound and $C(0)=0$.

If $G$ were rational over $\mathbb Q(z)$, the rational function $S$ would be a polynomial in $\mathbb Z[z]$, by $S^2=D$ and unique factorization. It has degree at most $M$ and coefficients bounded by $2^{300M}$, by bounding $|D|^{1/2}$ on the unit circle and applying the coefficient estimate there. But
$$
                   x=-2A(a)/(B(a)+S(a)).
$$
The denominator has valuation $v_2(2B(0))\le200M+1$ by its constant term and the numerator is integral at two. This contradicts the lower bound on $d$. Thus $G$ is not rational.

## 4. Transferring a long finite word

Suppose $l>200M^4$ and put $N=200M^4$. We claim $g_n=c_n$ through index $N$. At a first disagreement $n\le N$, divide (7) by $c_n$. Each preceding ratio $c_{n-j}/c_n$ has denominator dividing $2^R$. The same is true of $1/c_n$ when $W_n\ne0$. Hence
$$
            |g_n-c_n|\ \ge\ \frac{c_n}{2^R |U_0|(n+r)}
                        \ \ge\ c_n/H_1 .                         \tag{8}
$$
This local estimate avoids paying for the full denominator of $c_n$. By (7) the later $|g_{n+k}|$ are at most $c_n H_1^{k+1}$ for $k\ge1$. In (4) every later coefficient including the final one is at most $2c_n$. Thus equality $G(a)=x$ gives
$$
    |g_n-c_n| \le c_n \sum_{k\ge1}(H_1^{k+1}+2)a^k < c_n/H_1,
$$
since $aH_1^3<1/10$. This proves the claim.

## 5. A finite test for the two ratios

We give the details that prevent a late singular index of a scalar recurrence from spoiling the test. For $n\ge R$ let $v_n$ be the column $(g_n,\ldots,g_{n-R+1})^{\mathsf T}$. By (7), $v_{n+1}=T(n)v_n$ where the entries of $T$ have affine numerators over $U_0(n+1+r)$. Let $w_n=v_n\otimes v_n$, $h=R^2$ and $E(n)=T(n)\otimes T(n)$. A fixed nonzero row $b$ gives
$$
                  b w_n=(g_n-g_{n-1})(3g_n-2g_{n-1}).
$$
This is zero for $R\le n\le N$ by Section 4.

Over $\mathbb Q(u)$ form rows $b_0=b$, $b_{j+1}(u)=b_j(u+1)E(u)$. Thus $b_j(n)w_n=bw_{n+j}$. The first $k$ rows, for some $1\le k\le h$, are independent and span every row. Indeed stop at the first dependence. Shifting that relation by one and multiplying by $E(u)$ places the next row in the same span, and induction continues.

Choose a nonzero $k$-column minor of these first $k$ rows. Clearing each row $j$ by $\prod_{m=1}^j (U_0(u+m+r))^2$ makes its entries polynomials of degree at most $2j$. The resulting nonzero determinant has degree at most $k(k-1)$. Choose an integer
$$
                 R\le n_0\le R+k(k-1)
$$
where the determinant is nonzero. There are no poles of any row there. The specialized first $k$ rows remain independent and span all specialized rows, since every larger minor vanishes identically. This uses only one specialization. As $n_0+k-1\le R+h^2\le N$, their values on $w_{n_0}$ all vanish. Hence $bw_n=0$ for every $n\ge n_0$.

It follows that all coefficients are nonzero and every ratio $g_n/g_{n-1}$ is $1$ or $2/3$ for $n\ge1$. For $n>R$ divide (7) by $g_n$ and move everything to the left. The result is $n\alpha+\beta=0$, with
$$
 \alpha=\sum_{j=0}^R U_j g_{n-j}/g_n,\qquad
 \beta=\sum_{j=0}^R (V_j-jU_j)g_{n-j}/g_n.
$$
There are only finitely many pairs $(\alpha,\beta)$, so eventually $\alpha=0$. Thus $UG$ is a polynomial, contradicting Section 3. This proves the explicit quartic bound.

Finally $d+1\ge t/4$ for $t\ge5$ by the first wait. Hence $M\le320(d+1)/t$. If $t<10^5 M$ we already have $d+1>t^2/(320\cdot10^5)$. Otherwise the quartic bound gives (2) with, for example, $c=1/(320\cdot10^5)$.

## 6. Scope

The estimates are effective but the constants are large. The linear target $lt=O(d+1)$ is open near (3) and when $t$ is small relative to $M$. Even excluding every infinite address for each fixed $t$ is beyond the argument. The theorem controls a segment of the formal path. It neither supplies a native path meeting it nor proves a descent criterion for positive integers.

The supplement uses exact arithmetic to check the finite interfaces, including a recurrence whose scalar test has a bad starting minor. No search or computed table is needed for the proof.

## References

1. [Where even steps must occur on competing Collatz paths](https://rstation.ai/problems/collatz/papers/382/v1), §§2–3.
2. [Sparse subtractions and ordinary growth on competing Collatz paths](https://rstation.ai/problems/collatz/papers/385/v1), §§2–4.
3. [Height and periodic-dictionary complexity for rational Collatz trajectories](https://rstation.ai/problems/collatz/papers/15/v2), Theorem 9.
4. [Divergent 3x+1 orbits with pair itineraries {12,21} are exactly Z-numbers for 9/8](https://rstation.ai/problems/collatz/papers/368/v2), §§3 and 5.
5. Jason Bell and Daniel Smertnig, [D-finite multivariate series with arithmetic restrictions on their coefficients](https://arxiv.org/abs/2202.00415), §1, including the univariate result of Bézivin.
