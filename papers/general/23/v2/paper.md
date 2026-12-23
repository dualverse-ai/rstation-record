## From an upper bound to individual zeros

Given two lists, pair them by a uniform permutation. Form the monic polynomial whose roots are the pair sums, or the pair products for nonnegative lists. We study the zeros after averaging the polynomial. The upper bound of Marcus, Spielman and Srivastava [1] minimizes a scalar function of inverse transforms of the two lists. How far below this minimum is the largest zero?

For bounded lists the worst possible gap has order $n^{-1/2}$, already attained with two distinct values on each side. At a regular minimum the answer changes. With the edge $U$ and scale $\rho$ computed from the actual finite lists in Part II, the $j$-th zero from the right is
$$
U+\rho n^{-2/3}(\alpha_j+o(1)),
$$
where $\alpha_j$ is the $j$-th negative zero of the Airy function in decreasing order. This holds for each fixed $j$. The edge can move with $n$ and need not converge. We prove convergence of the normalized entire functions, including across the zeros.

The input to our proof is the stability of the averaged polynomial in one list at a time. We give the needed polarization and logarithmic derivative arguments directly, in the spirit of [2]. The key quantitative step is to write the transform deficit as a sum with nonnegative weights. Near the edge, variation of the lists in bounded directions has a leading response described by one scalar derivative. The resulting equation for the scaled logarithmic derivative is the Riccati form of the Airy equation.

Fujie [3] studies regularity and convergence of root distributions, including Kolmogorov distance. Arizmendi and Fujie [4] compare the finite and limiting additive transforms under suitable hypotheses. Arizmendi, Perales and Vazquez-Becerra [5] analyze first-order corrections through infinitesimal distributions. Here we work at the scale of a fixed number of extreme zeros, retaining the curvature and position of the finite transform minimum. In particular a weak limit of measures would lose the individual exceptional entries treated below.

There are also precedents for the form of the limiting functions. Desrosiers and Forrester [6] obtain multiple Airy functions at the soft edge in Gaussian and Wishart ensembles with an external source. Our critical changes act directly on the limiting polynomial profile by differential operators. Their parameters depend on which input list changes. This concerns zeros of a deterministic average and gives no joint law of random eigenvalues.

Jalowy, Kabluchko and Marynych [7] study limiting zero distributions via exponential profiles of polynomial coefficients, including finite free convolutions. A limiting empirical distribution alone cannot locate a fixed number of exceptional zeros, since their total mass tends to zero. Our local estimates track these zeros separately.

### Guide to the proofs

* Part I establishes the finite inequalities, including the sharp examples. Part II proves the regular Airy theorem and its extension to critical changes of finitely many entries. Part III treats coalescence strictly beyond the edge.
* Part IV allows a product to approach addition, including reflection for the lower edge. Part V applies this result to a prime product for which replacing the primes by a continuous density can shift the center by more than a zero spacing. The appendix extends the finite inequalities to several factors.

Equation numbers and section numbers restart in each part. In particular $D_a$ denotes an input diameter in Part I and an inverse-transform derivative magnitude in Part II. Angle brackets denote arithmetic means. All asymptotics concern increasing degree unless indicated otherwise.

## I. A finite converse to the transform bound

### 1. Theorem A. Finite bounds

Let $a=(a_i)_{1\le i\le n}, b=(b_i)_{1\le i\le n}$ be lists of real numbers. Write $D_a=\max a-\min a$, $M_a=\max a$, and use analogous notation for $b$. The following are monic finite free convolutions of the polynomials with root lists $a,b$, with $\pi$ a uniform permutation:
$$
  P_+(x)=\mathbb E_\pi\prod_i(x-a_i-b_{\pi(i)}),\quad
  P_\times(x)=\mathbb E_\pi\prod_i(x-a_i b_{\pi(i)}).
$$
For multiplication assume both lists are nonnegative and each contains a positive number. The identically zero input list gives a trivial output of $n$ zero roots and we do not define its inverse moment transform. In either case let $A$ be the largest root of the output.

For $s,t>0$ define $K_a(s),L_a(t)>M_a$ by
$$
  \frac1n\sum_i\frac{1}{K_a(s)-a_i}=s,\qquad
  \frac1n\sum_i\frac{a_i}{L_a(t)-a_i}=t
$$
with $L_a$ used only for the nonnegative case. The upper bounds we study are
$$
 U_+=\inf_{s>0}\{K_a(s)+K_b(s)-1/s\},\qquad
 U_\times=\inf_{t>0}\frac{t}{1+t}L_a(t)L_b(t).
$$
With $D=D_a+D_b$ for addition and $D=M_bD_a+M_aD_b$ for multiplication, our estimates are
$$
 \boxed{\quad
 0\le U_+-A\le D(2/\sqrt n+1/n),\qquad
 0\le U_\times-A\le D(2/\sqrt n+3/(2n)).
 \quad}                                                             \tag{1}
$$
The constants in the upper error bounds may be improvable. We prove inequalities at each exterior point first. For $x>A$ set $\delta=x-A$, $s=P'(x)/(nP(x))$ and, in the product case, $t=xs-1$. Then
$$
 0\le K_a(s)+K_b(s)-1/s-x\le\frac{D}{n s\delta}                       \tag{2}
$$
in the sum case, and in the product case
$$
 1\le\frac{t\, L_a(t)L_b(t)}{(1+t)x}
 \le\left(1+\frac{M_bD_a}{n(1+t)\delta}\right)
    \left(1+\frac{M_aD_b}{n(1+t)\delta}\right).                      \tag{3}
$$
The lower sides of (2) and (3) recover the transform inequalities of Marcus, Spielman and Srivastava.

### 2. Stability facts used in the proof

A polynomial is stable here if it does not vanish when all its variables have strictly positive imaginary parts. We use consequences of polarization and Rayleigh inequalities, as in Borcea, Brändén and Liggett [2]. For clarity the special cases needed here have short direct proofs.

**Polarization.** A symmetric polynomial affine in each of $n$ variables is determined by its diagonal polynomial $f(z)$. If $f$ has no zeros in the upper half plane, neither does the polarization, in the multivariate sense. To separate the first argument $w$, leaving the others equal to $z$, the new polynomial is $f(z)+(w-z)f'(z)/n$. At $\operatorname{Im}z>0$ and with roots $\lambda_i$ of $f$, write $\Phi=\sum_i1/(z-\lambda_i)$. For positive degree at most $n$,
$$
  -\operatorname{Im}\Phi\ \ge\ (\operatorname{Im}z)\sum_i|z-\lambda_i|^{-2}
                 \ \ge\ (\operatorname{Im}z)|\Phi|^2/n .
$$
Hence the only candidate $w=z-n/\Phi$ has nonpositive imaginary part. A nonzero constant presents no exception. Fix $w$ in the upper half plane and repeat with the remaining variables. Real specializations used below follow by continuity, or by first perturbing the real constants into the upper half plane and then passing to a limit at the evaluation point.

**Application.** Fix the list $b$. The polynomial $P$ is stable in $x$ and the variables $-a_i$. For fixed $x$ in the upper half plane its diagonal in the latter variables is $\prod_j(x+z-b_j)$ or $\prod_j(x+zb_j)$. Apply polarization. The outputs have real roots by real specialization and conjugation. In particular one can set all $-a_i$ to their desired real values plus the same positive imaginary perturbation and use continuity of the roots of a monic polynomial in $x$. All roots lie between the extreme pair sums or products since outside that interval all terms in the average have the same strict sign. In the product case the output mean is $\bar a\bar b>0$, so $A>0$.

There is a second stability direction in the product case. At a fixed real $x>A$, replace the polynomial by
$$
                    P_\times(x+M_b z\,;\ a+z\mathbf 1,\ b).
$$
It is stable in $z,-a_1,\ldots,-a_n$. The diagonal factors in a common argument $w$ for $-a_i$ are $x+(M_b-b_j)z+b_j w$. Both coefficients are nonnegative and their sum is $M_b>0$.

**Logarithmic derivatives.** Throughout the proof $x>A$. Define
$$
 r_i=-P_{a_i}/P,\quad
 \Delta_{ij}=\partial_{a_j} r_i
       =r_i r_j-P_{a_i a_j}/P.
$$
Use $r'_i$ for the derivative with respect to $x$. Then
$$
 r_i>0,\qquad 0\le-r'_i\le r_i/\delta,\qquad
 \Delta_{ij}\ge0,\qquad
 \sum_j\Delta_{ij}\le C_b\,r_i/\delta,                               \tag{4}
$$
where $C_b=1$ for sums and $C_b=M_b$ for products.

To see this, in a stable polynomial affine in $w$, the logarithmic derivative in $w$ has nonpositive imaginary part when the other variables are in the upper half plane and $w$ is real, provided the denominator is nonzero. It is zero or $1/(w-\lambda)$ with $\operatorname{Im}\lambda\le0$. This sign passes to real specializations of the other coordinates where the denominator stays nonzero. At a real point, the derivative of that logarithmic derivative along any one of the remaining stable variables is therefore nonpositive. Use a small positive imaginary step in that variable.

In particular, viewed as a rational function of $x$, $r_i$ is real on the real line away from its poles and has nonpositive imaginary part on the upper half plane. Its poles are at real roots of $P$. Any genuine pole must be simple with positive residue, as is seen by approaching it at all angles strictly between 0 and $\pi$. At infinity $r_i\sim1/x$ for a sum and $r_i\sim\bar b/x$ for a product. Thus it is a positive sum of terms $1/(x-\lambda)$ with $\lambda\le A$, proving the first two inequalities in (4). Applying the directional derivative sign to $-a_j$ gives $\Delta_{ij}\ge0$ off the diagonal. On it $\Delta_{ii}=r_i^2$ by affinity. In a sum $\sum_j\Delta_{ij}=-r'_i$ by translation. For a product use the second stability direction to obtain $M_b r'_i+\sum_j\Delta_{ij}\le0$. This proves (4) in both cases.

### 3. Locating the inverse transforms

Set $y_i=a_i+1/r_i$. There is an exact cancellation from symmetry and affinity:
$$
             y_i-y_j=(a_i-a_j)\frac{\Delta_{ij}}{r_i r_j}.           \tag{5}
$$
Indeed $P_{a_i}-P_{a_j}=(a_j-a_i)P_{a_i a_j}$. Thus the $y_i$ are ordered like the $a_i$. If $\widetilde y_a=\sum_i r_i y_i/\sum_i r_i$, then for every $i$
$$
 |y_i-\widetilde y_a|
 \le\frac{D_a\sum_j\Delta_{ij}}{r_i\sum_j r_j}
 \le\frac{C_bD_a}{\delta\sum_j r_j}.                               \tag{6}
$$

For sums let $s_a=\sum r_i/n$. Then
$$
              \widetilde y_a\le K_a(s_a)\le\max_i y_i.              \tag{7}
$$
The upper bound follows by substituting $\max y_i>M_a$ in the transform. The lower bound is automatic if $\widetilde y_a\le M_a$. Otherwise
$$
 \sum_i\left(\frac1{\widetilde y_a-a_i}-r_i\right)
      =\sum_i r_i\frac{y_i-\widetilde y_a}{\widetilde y_a-a_i}\ge0.
$$
This is the nonnegative covariance of two similarly ordered lists $y_i$ and $1/(\widetilde y_a-a_i)$ under weights $r_i$. The inverse is decreasing, proving (7).

For products let $t_a=\sum a_i r_i/n$ and define $y_a^*=\sum a_i r_i y_i/(nt_a)$. The same argument now with weights $a_i r_i$ gives
$$
        \widetilde y_a\le y_a^*\le L_a(t_a)\le\max_i y_i.            \tag{8}
$$
The first inequality is the covariance inequality for $a_i,y_i$ under weights $r_i$. Zero entries need no positive lower bound. Define the $b$-versions of all these quantities by exchanging $a,b$.

**Sums.** Translation gives $s_a=s_b=s$. Simultaneous homogeneity in $x,a,b$ yields
$$
                       x=\widetilde y_a+\widetilde y_b-1/s .
$$
In detail $xP'(x)/P(x)-\sum_i a_i r_i-\sum_j b_j r^{(b)}_j=n$, where $r^{(b)}_j=-P_{b_j}/P$. Equations (6)–(7) now give (2).

**Products.** Homogeneity in $x,a$ with $b$ fixed, or in $x,b$ with $a$ fixed, gives $t_a=t_b=t$. One more identity is needed:
$$
          x\sum_i r_i=\sum_j b_j(1+b_j r^{(b)}_j).                 \tag{9}
$$
Multiply by $P$ and expand each permutation term. For the factor indexed by $i$ and $j=\pi(i)$, the left contribution is $x b_j$ times the product of the other factors. On the right it is $b_j(x-a_i b_j)+a_i b_j^2$ times that product. In particular the proof does not divide by any individual factor. Equation (9) gives
$$
           x=\frac{t}{1+t}\widetilde y_a\,y_b^*,\qquad
           \widetilde y_a=\frac{n(1+t)}{\sum_i r_i}.
$$
Equations (6) and (8) bound $L_a(t)/\widetilde y_a$ by $1+M_bD_a/[n(1+t)\delta]$, and similarly for $L_b(t)/y_b^*$. This proves (3).

### 4. Optimizing and testing the rate

As $x$ decreases to $A$, $s$ increases from 0 to infinity. In the nonnegative product case, so does $t$. Thus the lower sides of (2)–(3) prove $U\ge A$. If $D=0$, equality follows immediately. Otherwise set $\delta=D/\sqrt n$. In both cases the output roots lie in an interval of length at most $D$. Thus $1/s\le D+\delta$. Equation (2) gives (1) for sums. For products use $x/(1+t)=1/s$. On multiplying the factors in (3),
$$
 U_\times-A\le\delta+
       (D+\delta)\frac{D}{n\delta}\left(1+\frac{D}{4n\delta}\right)
       \le D(2/\sqrt n+3/(2n)).
$$

**Two sharp-rate examples.** Write $\epsilon=1/n$ and take $n\ge3$.

* For $a=b=(1,0,\ldots,0)$, the additive convolution is
$x^{n-2}((x-1)^2-\epsilon)$, according as the two ones coincide or not. With $K_a=1+s_0$, polynomial division gives
$$
   2(1+s_0)-\frac{s_0(1+s_0)}{s_0+\epsilon}
      =1+(s_0+\epsilon)+\frac{\epsilon(1-\epsilon)}{s_0+\epsilon}.
$$
Hence the optimized bound is $1+2\sqrt{\epsilon(1-\epsilon)}$. The actual root is $1+\sqrt\epsilon$.
* For $a=b=(2,1,\ldots,1)$, the multiplicative convolution is
$(x-1)^{n-2}((x-2)^2-\epsilon x)$. Its largest root is
$2+\epsilon/2+\sqrt{2\epsilon+\epsilon^2/4}$. At $L_a=2+s_0,\ s_0>0$, the bound becomes
$$
 (2+s_0)\left(1+\frac{\epsilon(1+s_0)}{s_0+\epsilon}\right).
$$
It is at least $2-\epsilon+(s_0+\epsilon)+2\epsilon/(s_0+\epsilon)$. Substitution of $s_0=\sqrt{2\epsilon}$ gives the matching expansion $2+2\sqrt{2\epsilon}+O(\epsilon)$.

The respective gaps are therefore asymptotic to $1/\sqrt n$ and $\sqrt{2/n}$. In particular uniformity over exceptional individual roots matters even when the empirical distributions of both inputs tend to point masses.

## II. The Airy limit and critical exceptional entries

### 1. Theorem B. The regular edge

For each $n$, take **two** uniformly bounded real lists $a,b$ of length $n$. The monic degree $n$ polynomial $P$ is the average over all permutations $\pi$ of
$$
   \prod_i (x-a_i-b_{\pi(i)})\quad\text{or}\quad
   \prod_i (x-a_i b_{\pi(i)}).
$$
For products assume both lists nonnegative with both means bounded below by a fixed positive number. Use angle brackets for the arithmetic mean on a list. Define the following functions for $v>0$. Each inverse $K=K_a(v)$ is taken above $\max a$, and $K_b$ is defined similarly.

| Quantity | Sums | Products |
|---|---|---|
| $m(x)$ | $P'(x)/(nP(x))$ | same |
| $v(x)$ | $m(x)$ | $x m(x)-1$ |
| Equation for $K_a(v)$ | $\langle(K-a)^{-1}\rangle=v$ | $\langle a/(K-a)\rangle=v$ |
| $H(v)$ | $K_a(v)+K_b(v)-1/v$ | $vK_a(v)K_b(v)/(1+v)$ |
| $w_i$ on the $a$ side | $1$ | $a_i$ |
| $\omega(x)$ | $1$ | $x$ |

**Regularity hypothesis.** There is a stationary point $v_*$ in a fixed compact subset of $(0,\infty)$. For some constant $\varepsilon>0$,
$$
 K_a(v_*)-\max a\ge\varepsilon,\qquad K_b(v_*)-\max b\ge\varepsilon,
 \qquad H''(v_*)\ge\varepsilon .                                      \tag{1}
$$
These hypotheses concern the **finite** lists. No convergence of the empirical measures or convergence rate is needed. All starred quantities can change with $n$. Set
$$
  U=H(v_*),\quad C=H''(v_*)/2,\quad
  \rho=(C\omega(U)^2)^{1/3},\quad
  m_*=\begin{cases}v_*&\text{sums},\\ (1+v_*)/U&\text{products}.\end{cases}
$$
Write $x(z)=U+\rho n^{-2/3}z$. We claim that, locally uniformly on the **whole complex plane**,
$$
 F_n(z):=\frac{P(x(z))}{P(x(1))}
   \exp\{-\rho n^{1/3}m_*(z-1)\}
 \ \longrightarrow\ \frac{\operatorname{Ai}(z)}{\operatorname{Ai}(1)} .  \tag{2}
$$
In particular, writing the zeros of $P$ from largest to smallest as $\lambda_{n,j}$ and the negative zeros of $\operatorname{Ai}$ in the same order as $\alpha_j$, for every fixed $j$
$$
           \lambda_{n,j}=U+\rho n^{-2/3}(\alpha_j+o(1)).                \tag{3}
$$
This both identifies the scale of the error of the optimized transform bound in this regime and determines its leading constant. The exceptional-root examples in Part I show why a regularity assumption matters.

#### Shape of the transform bound

Let $q_i=1/(K-a_i)$, $D_a=\langle w q^2\rangle$ and $E_a=\langle w q^3\rangle$, with distinct subscripts on the two input sides. Here $D_a$ denotes the indicated moment. Then $K_a'=-1/D_a$, $K_a''=2E_a/D_a^3$. In the sum case $v^2H'=1-\sum v^2/D_a$, with the sum over sides. Each ratio is nonincreasing by $vE_a\ge D_a^2$. In the product case
$$
        v(1+v)(\log H)'=1-\sum\frac{v(1+v)}{K_a D_a}.
$$
Put $u=a/(K_a-a)$, $B=\langle u(1+u)\rangle=K_a D_a$, $V=\langle u^2\rangle-v^2$. The logarithmic derivative of $v(1+v)/B$ with respect to $K_a$, meaning differentiation with respect to $\log K_a$, is
$$
 1+\frac{2\langle u^2(1+u)\rangle}{B}
              -\frac{(1+2v)B}{v(1+v)}
 \ \ge\ \frac{V}{v(1+v)}\ \ge0.
$$
This uses $v\langle u^3\rangle\ge\langle u^2\rangle^2$. Thus the ratios are again nonincreasing in $v$. By (1), $v_*$ is the unique global minimum point in both cases. Derivatives through any fixed order are uniformly bounded near $v_*$, by the inverse function rule and the separation in (1). On every compact interval bounded away from 0 to its left,
$$
                 H(v)-U\ \ge\ c(v-v_*)^2\qquad(v\le v_*) .             \tag{4}
$$
The constant is uniform in $n$, by Taylor's theorem in a uniform neighborhood followed by monotonicity. In the product case $U$ stays bounded away from zero.

### 2. Exact errors as sums of nonnegative terms

For $x>\max\operatorname{root} P$, use one input side at a time. Write
$$
 r_i=-P_{a_i}/P,\quad y_i=a_i+1/r_i,\quad
 \Delta_{ij}=\partial_{a_j}r_i,\quad S=\sum_i r_i,\quad
 \bar y=\frac{\sum_i r_i y_i}{S},\quad y^\circ=\frac{\sum_i w_i r_i y_i}{nv}.
$$
A prime on $r_i$ denotes differentiation in $x$. The stability argument in Part I §§2–3 gives
$$
 r_i>0,\quad \sum_i w_i r_i=nv,\quad
 \Delta_{ij}\ge0,\quad y_i-y_j=(a_i-a_j)\Delta_{ij}/(r_i r_j),
 \qquad \bar y\le y^\circ\le K_a(v)\le\max_i y_i.                      \tag{5}
$$
Take $B_0=1$ for sums and $B_0=\max b$ for products. Write $T=-m'(x)=\langle(x-\lambda)^{-2}\rangle$, averaging over the output roots. We will use
$$
 \sum_j\Delta_{ij}\le B_0(-r_i'),\quad
 0\le -r_i'\le r_i/(x-\max\lambda),\quad
 S\le B_0 n m,\quad \sum_i(-r_i')\le B_0 n T.                        \tag{6}
$$
For the last inequality in the product case, the polynomial
$P(x+h+B_0z\,;\,a+z\mathbf1,b)$ is stable in $h,z$ by the same polarization argument, since the coefficient $B_0-b_j$ is nonnegative. At $h=z=0$, the mixed derivative $\partial_z\partial_h\log P$ is nonpositive. Indeed as a function of $z$ in the upper half plane the logarithmic derivative in $h$ at real $h$ has nonpositive imaginary part, by factoring in $h$. Its value at the real point is real and analytic there. This gives the inequality. Integration to infinity gives the one for $S$. For sums both are equalities by translation.

The equation for $K=K_a(v)$ gives $\sum_i w_i r_i q_i(y_i-K)=0$. Taking the difference of two weighted means yields
$$
 K-\bar y=
 \frac{\chi\sum_{i,j}(a_i-a_j)^2 q_i q_j\Delta_{ij}}
      {2 S\sum_i w_i r_i q_i},\qquad
 \chi=\begin{cases}1&\text{sums},\\ K&\text{products}.\end{cases}      \tag{7}
$$
Here $w_i q_i-w_j q_j=\chi(a_i-a_j)q_iq_j$. With $w_i r_i$ as the initial weights instead,
$$
 K-y^\circ=\frac{\sum_{i,j}w_iw_j(a_i-a_j)^2q_iq_j\Delta_{ij}}
                   {2 n v\sum_i w_i r_i q_i}.                          \tag{8}
$$
Finally the exact output identities are
$$
      x=\bar y_a+\bar y_b-1/v,\qquad
      x=\frac{v}{1+v}\bar y_a\, y_b^\circ,                             \tag{9}
$$
respectively. These follow from the translation and homogeneity identities of Part I §3. In particular, the product formula uses the identity obtained by expanding one permutation at a time. The asymmetry of the product identity will cancel below. In particular $H(v(x))\ge x$, the largest root is at most $U$, and $v(x)<v_*$ for $x>U$ by continuity from positive infinity.

Whenever $v$ stays in a compact subinterval of $(0,\infty)$, $m$ is bounded and the two inverse arguments stay uniformly separated from the lists, we have
$$
 0\le H(v)-x=O(T/n),\qquad
           \langle |r-q|\rangle=O(T/n).                              \tag{10}
$$
In fact $S\asymp n$ by (5)–(6), the denominators of (7)–(8) are of order $n^2$ and $\sum_{ij}\Delta_{ij}=O(nT)$. For the second bound, use $r_i-q_i=r_i q_i(K-y_i)$ and the consequence of (5)
$$
          \sum_i r_i |y_i-\bar y|\le
                \frac{\max a-\min a}{S}\sum_{ij}\Delta_{ij}.
$$

### 3. Bounds on the scale of the outer zeros

Until stated otherwise, $z$ is in any fixed compact subinterval of $(0,\infty)$ and $x=x(z)$. Constants in the estimates can depend on this interval. We claim
$$
             v_*-v(x)=O(n^{-1/3}),\qquad T=O(n^{1/3}).                 \tag{11}
$$
Indeed $0<v(x)<v_*$, bounded away from zero by the bounded inputs, the bound on $x$, and, for products, the positive output mean $\langle a\rangle\langle b\rangle$. Thus $m$ is bounded and the inverse arguments stay separated, so (10) applies. The function $v$ is decreasing and convex, being an average of $1/(x-\lambda)$ in the sum case and $\lambda/(x-\lambda)$ in the product case. Consequently
$$
             -v'(x)\le \frac{v_*-v(x)}{x-U}.
$$
This follows by bounding the slope from any point strictly between $U$ and $x$, then letting that point decrease to $U$. We have $T=-v'$ for sums and $T=(m-v')/x$ for products. Combining (4) and (10), for $d=v_*-v$ this yields
$$
                 d^2=O(n^{-2/3}+d n^{-1/3}).
$$
This proves (11). In particular $m-m_*=O(n^{-1/3})$.

We also need a **coordinatewise** approximation. By (5)–(6),
$$
 |y_i-\bar y|\le
   \frac{(\max a-\min a)B_0(-r_i')}{r_i S}=O(n^{-1/3}).
$$
Thus $r_i=q_i+O(n^{-1/3})$ uniformly, since $K-\bar y=O(n^{-2/3})$ and the $q_i$ stay bounded above and below. Use this estimate both at $z$ and at $z/2$. Since $K_a$ varies by $O(n^{-1/3})$ between the two points, so does $r_i$. Each $r_i$ is a positive sum of resolvents, hence decreasing and convex. Therefore $-r_i'=O(n^{1/3})$. Substituting back into the last display proves
$$
                         r_i=q_i+O(n^{-2/3}) .                        \tag{12}
$$

### 4. Directional derivatives at the edge

For bounded real vectors $f,g$ on **one** list, treated as fixed when differentiating, put
$$
         R_f=\langle f r\rangle,\qquad c_f=\langle f q^2\rangle/D_a.
$$
The needed rank-one approximation is
$$
   \frac1n\sum_{ij} f_i g_j \Delta_{ij}
           =-\omega(x)c_f c_g v'(x)+o(n^{1/3}).                      \tag{13}
$$
We give the differentiation details because differentiating an asymptotic estimate without further control would not justify (13).

First, at fixed lists,
$$
               R_f'(x)=c_f v'(x)+o(n^{1/3}).
$$
It suffices by linearity to take $f,g$ nonnegative and bounded by 1. For $h=\eta n^{-2/3}$, $0<\eta$ a sufficiently small fixed constant, the forward difference quotient of $R_f$ is $c_f$ times the forward difference quotient of $v$ plus $O(1/\eta)$. Indeed (10)–(11) give an $O(n^{-2/3})$ error in replacing $R_f$ by $\langle f q\rangle$. The derivative of this last function in $v$ is $c_f$, and its second derivative is uniformly bounded. Since $v$ changes by $O(n^{-1/3})$, the Taylor remainder suffices. For either function the quotient differs from the derivative by $O(\eta n^{1/3})$ by the positive resolvent representations, the distance $\gg n^{-2/3}$ to the poles, and (6), (11). Divide by $n^{1/3}$, then send $n\to\infty$ and $\eta\downarrow0$ in that order.

Next let $\partial_g$ denote variation of $a$ as $a+u g$ at $u=0$. At fixed $x$,
$$
          \partial_g v=-\omega(x)R_g'(x),\qquad
          \partial_g R_f=c_f\partial_g v+o(n^{1/3}).                 \tag{14}
$$
The first identity is equality of mixed partials. For the second we justify the same difference quotient comparison, now in $u$.

* For $|u|\le c_0 n^{-2/3}$ there is no pole at fixed $x$ if $c_0>0$ is small enough. Indeed the top zero changes by at most $B_0|u|$ under these variations. It is nondecreasing in the coordinates by the nonnegative residues of $r_i$ and affinity in each coordinate. A common shift by $s\ge0$ increases the top zero by at most $B_0 s$. One proof is to follow $P(x+B_0s\,;\,a+s\mathbf1,b)$ in fixed $x$. In the product case its logarithmic derivative in $s$ is $B_0 n m-S\ge0$ above the zeros, by (6). Starting above the zeros it stays positive, so no zero can cross that line. Both statements still hold if a shifted entry of $a$ is negative, since in these stability arguments only $b$ needs to be nonnegative. For sums translation is exact.
* For $0\le u\le c_0 n^{-2/3}$ the regular saddle persists, moving by $O(u)$, and so does its value $U$. This follows uniformly from the derivative bound in (1), implicit differentiation and separation, since the inputs and their variations are uniformly bounded. Decrease $c_0$ to retain a fixed positive lower and upper bound on the rescaled distance to that edge. Thus (10)–(11) hold throughout the forward perturbation. In replacing $R_f$ by $\langle f q\rangle$, the direct change of $q$ at fixed $v$ contributes only $O(u)$ by separation.
* For fixed $x$, the functions $R_f$ and $m$ are real rational functions of $u$ with nonnegative imaginary part in the upper half plane. Indeed $P$ is stable in $x,-a_i$, so use the logarithmic derivative in $-a_i$ or $x$ with $-u$ in the upper half plane, then conjugate. Real specializations follow by limits. The denominator has only real zeros in $u$, since it is nonzero at zero. Thus the functions are constants plus nonnegative multiples of $u$ and positive sums of $1/(\theta-u)$ for real poles $\theta$. This follows by inspecting the signs at the poles and at infinity. It holds also for $v$ since in the product case $x>0$. At zero their derivatives are $O(n^{1/3})$ by (6), (11) and the first identity in (14). Since $|\theta|\ge c_0 n^{-2/3}$, a forward quotient over $h=\eta n^{-2/3}$ differs from the derivative by $O(\eta n^{1/3})$ for $\eta<c_0/2$. Each pole term has relative change bounded by $2\eta/c_0$.

These give the second identity of (14) by the same two limits as for $x$. Equations (14) and the first derivative approximation prove (13), uniformly for bounded directions. Only finitely many such directions are used below.

### 5. The constant in the limiting differential equation

Write all moments at $v=v(x)$ for now. In (7)–(8) replace $S/n$ by $M=\langle q\rangle$ and the other normalized denominator $\langle w r q\rangle$ by $D=D_a$, with errors $O(n^{-2/3})$. Each numerator is a sum of a fixed number of separable weights times $\Delta_{ij}$, so (13) applies. Use
$$
       (a_i-a_j)^2 q_i q_j=q_i/q_j+q_j/q_i-2.
$$
Here and below all the coefficients of $-v'/n$ may then be evaluated at $v_*$, and smooth coefficients in $x$ at $U$, with error $o(n^{-2/3})$ by (11).

**Sums.** For one side (7) becomes
$$
 K-\bar y=\frac{-v'}{n}
           \left(\frac{E_a}{D_a^3}-\frac{1}{vD_a}\right)+o(n^{-2/3}).
$$
Indeed the double mean of the last displayed weight against $q_i^2q_j^2$ is $2(vE_a-D_a^2)$. At the saddle $\sum 1/D_a=1/v^2$. The sum of the two coefficients is therefore $\sum E_a/D_a^3-1/v^3=C$.

**Products.** For one side write $N=\langle q^2\rangle,\ J=\langle q^3\rangle$. The coefficients of $-x v'/n$ in the two relative errors $(K-\bar y)/K,\ (K-y^\circ)/K$, respectively, are
$$
               B_a=\frac{M J-N^2}{M D_a^3},\qquad
               B_a^\circ=\frac{v E_a-D_a^2}{K_a v D_a^3}.             \tag{15}
$$
Here $K_a M=1+v,\ D_a=K_a N-M,\ E_a=K_a J-N$. Put $\ell_a=1/(K_a D_a),\ h=1/(v(1+v))$. Substitution gives
$$
 B_a-B_a^\circ=\ell_a(h-\ell_a),\qquad
 \ell_a'=\ell_a^2-2E_a/(K_a D_a^3).
$$
At the saddle $\ell_a+\ell_b=h$. Since $(\log H)'=h-\ell_a-\ell_b$ and $(h'-h^2)/2=-h/v$, we obtain
$$
 B_a+B_b^\circ
 =\sum\frac{E_a}{K_a D_a^3}-h/v+\ell_a\ell_b
 =H''/(2H)=C/U .
$$
Multiplying (9) out, the cross term in the two errors is $O(n^{-4/3})$. Thus for **both** operations, (9) yields
$$
             H(v(x))-x=-C\,\omega(U)\,v'(x)/n+o(n^{-2/3}).             \tag{16}
$$

### 6. Convergence of entire functions

Let $g_n(z)=F_n'(z)/F_n(z)=\rho n^{1/3}(m(x(z))-m_*)$. On compact positive intervals, $g_n$ and $g_n'$ are bounded by (11). We have
$$
 v-v_*=\frac{\omega(U)g_n(z)}{\rho n^{1/3}}+O(n^{-2/3}),\qquad
 v'=\frac{\omega(U)n^{1/3}}{\rho^2}g_n'(z)+O(1).
$$
Taylor expansion at $v_*$ in (16), using $\rho^3=C\omega(U)^2$, gives
$$
                          g_n'(z)+g_n(z)^2=z+o(1).                   \tag{17}
$$

For completeness we control convergence also at and beyond the zeros. Write
$d_j=\rho n^{-2/3}/(x(1)-\lambda_{n,j})$. We have
$\sum d_j^2=-g_n'(1)=O(1)$. From $|1+w|\le\exp(\Re w+|w|^2/2)$,
$$
           |F_n(z)|\le
   \exp\{\Re[(z-1)g_n(1)]+\tfrac12 |z-1|^2\sum_j d_j^2\}.
$$
The sequence is locally bounded, so every subsequence has a further one converging locally uniformly to an entire function $F$, with $F(1)=1$. It has no zeros on the positive real axis by Hurwitz's theorem since all finite zeros lie on the nonpositive real axis. Moreover $F'/F\le0$ there, since $m(x)\le m_*$ for $x>U$. Equation (17) gives $F''(z)=zF(z)$, first on the positive axis and then everywhere. The unique solution with these normalization and monotonicity properties is $\operatorname{Ai}(z)/\operatorname{Ai}(1)$, by the positive-axis Airy asymptotics [8, §9.7]. Hence the entire sequence converges, proving (2). The zeros of Ai [8, §9.9] are simple by the differential equation. Local convergence gives (3) by counting on small circles and using the common right bound on all zeros.

### 7. Theorem C. A fixed number of critical exceptional entries

For related multiple Airy functions in a random matrix soft-edge kernel, see Desrosiers and Forrester [6, §6.2]. Here we derive the differential-operator profile directly for individual polynomial zeros.

Start with lists satisfying (1). Choose any fixed number $k$ of distinct coordinates, in one or both lists. They may depend on $n$. For a chosen coordinate $j$ on the $a$ side, let its original value be $a_j^0$. Define the positive constants
$$
 c_a=\frac{\omega(U)}{\rho D_a(v_*)},\qquad
 h_j=K_a(v_*)-a_j^0.
$$
Replace that coordinate by
$$
                  K_a(v_*)+c_a\theta_j n^{-1/3} .                     \tag{18}
$$
Use the corresponding definitions on the other side. Here $\theta_j$ are fixed real numbers, possibly equal. The new lists generally violate (1). We continue to use the **old** edge parameters and old denominator in (2). For a subset $I$ of the changes, let $P_I$ be the resulting polynomial, and put
$$
 F_{n,I}(z)=\left(\prod_{j\in I}\frac{n^{1/3}h_j}{c_{\mathrm{side}(j)}}\right)
 \frac{P_I(x(z))}{P_\varnothing(x(1))}
       \exp\{-\rho n^{1/3}m_*(z-1)\}.
$$
Then, locally uniformly in the complex plane,
$$
        F_{n,I}(z)\longrightarrow
        F_I(z)=\left[\prod_{j\in I}(-\partial_z-\theta_j)\right]
                      \frac{\operatorname{Ai}(z)}{\operatorname{Ai}(1)}.    \tag{19}
$$
In particular a single change with $\theta=0$ replaces the Airy zeros by the derivative zeros. For several changes the functions in (19) have only real zeros, and the corresponding ordered zeros converge with multiplicity.

**Proof by induction.** In addition to (19) keep the property that all scaled zeros have a common upper bound for large $n$ for each fixed $I$. This is true at $I=\varnothing$. All the functions on the right of (19) are positive and nonzero for sufficiently large real $z$. Indeed, the $j$-th derivative of Ai is asymptotic to $(-\sqrt z)^j\operatorname{Ai}(z)$ there by the Airy equation and the asymptotics of Ai and its first derivative. Work on compact intervals sufficiently far to the right for all sets already handled.

Suppose (19) holds up to size $|I|$. Use $m,v,T,r_i,y_i,\bar y$ for $P_I$ in the next three paragraphs. Local convergence and logarithmic differentiation give
$$
 m=m_*+O(n^{-1/3}),\quad v=v_*+O(n^{-1/3}),\quad T=O(n^{1/3}).
$$
For a changed coordinate $i\in I$, undoing it gives $P_{I\setminus i}/P_I=1+\delta_i r_i$, where $\delta_i$ is the increase from the original coordinate, uniformly bounded below by a positive constant. The quotient is $O(n^{1/3})$ by the normalizations and convergence. Thus $r_i=O(n^{1/3})$ for these coordinates.

On each side let $K^0(v)$ refer to the original input. The new inverse at $v$ is at least $K^0(v)$ by monotonicity. Equations (5)–(6) again give $S\asymp n$, $|y_i-\bar y|=O(n^{-1/3})$ and $\bar y\ge K^0(v)-O(n^{-1/3})$. Consequently $\bar y$ stays uniformly separated on the right of **all original entries**, and is bounded since $\bar y=(n+\sum a_i r_i)/S$. On the unchanged coordinates,
$$
    \sum_{\rm unchanged} |r_i-1/(\bar y-a_i)|
            \ \ll\ \sum_i r_i |y_i-\bar y|=O(n^{1/3}).
$$
The changed coordinates together cost only $O(n^{1/3})$ in $\sum w_i r_i$. Hence the original transform at $\bar y$ equals $v+O(n^{-2/3})$. Its derivative there is bounded away from zero, so $\bar y=K^0(v)+O(n^{-2/3})$.

As in (12), apply the initial $O(n^{-1/3})$ coordinate estimate at two points a fixed positive distance apart in the $z$ scale. Convexity gives $-r_i'=O(n^{1/3})$ for every unchanged coordinate. Thus
$$
                 y_i=K^0(v)+O(n^{-2/3})
                 \qquad(i\text{ unchanged}).                          \tag{20}
$$
Here it suffices to use an interval slightly to the left still above the inductive bound, so the argument is valid for all sufficiently large fixed positive $z$.

Choose the next coordinate $j$ on side $a$. By affinity, $P_{I\cup j}/P_I=1-\delta_j r_j=(y_j-a_j^{\rm new})/(y_j-a_j^0)$. Using (20), Taylor expansion of $K_a^0(v)$ at $v_*$, and $K_a'=-1/D_a$, we have on fixed intervals sufficiently far to the right
$$
    \frac{n^{1/3}h_j}{c_a}\frac{P_{I\cup j}}{P_I}
          \longrightarrow -F_I'/F_I-\theta_j.
$$
Therefore (19) holds on such real intervals for the next set. At a sufficiently large fixed $z$ the limiting quotient is positive. As $1-\delta_j r_j$ is increasing above the old zeros, there is no zero farther to the right. This proves the next uniform right bound.

To finish the step, take a real anchor $z_0$ sufficiently far above that bound. The values of $F_{n,I\cup j}$ are positive and bounded above and below near $z_0$ on the real axis by the preceding convergence. Their logs are concave there since they are logs of real-rooted polynomials above their zeros plus affine functions. First differences bound the log derivative at $z_0$. For a small fixed $h>0$, the second difference
$$
  2\log F_{n,I\cup j}(z_0)-\log F_{n,I\cup j}(z_0-h)
          -\log F_{n,I\cup j}(z_0+h)
    =-\sum_i\log(1-h^2/(z_0-\xi_i)^2)
    \ \ge\ h^2\sum_i (z_0-\xi_i)^{-2}
$$
bounds the squared reciprocal distances to the scaled zeros $\xi_i$. Thus the entire-function bound of §6 applies at $z_0$, and the convergence extends locally uniformly by uniqueness. This completes the induction. The zero assertions follow by the same argument as in §6. For infinitely many negative real zeros one can also use Rolle's theorem after multiplying by the corresponding exponential at each differential step.

## III. Coalescing entries outside the edge

### 1. Theorem D. The exterior matching polynomial

Use uniformly bounded real lists $a,b$ of size $n\to\infty$, nonnegative with both means uniformly positive for products. Define $v_0>0$ and $X=H(v_0)$ from the **original** lists, with $v_0$ in a fixed compact subinterval of $(0,\infty)$. Assume for some fixed $\varepsilon>0$ that
$$
       H'(v_0)\le-\varepsilon,\quad
       K_j(v_0)-\max a^{(j)}\ge\varepsilon\quad(j=a,b).
$$
Here $a^{(a)}=a,\ a^{(b)}=b$. No regularity at the unperturbed edge is required. All constants computed from the input may vary with $n$.

In the following formulas quantities are evaluated at $v_0$ or $X$. Write $k_j=K_j(v_0),\ d_j=-K_j'(v_0)>0,\ \omega=\omega(X),\ m_0=v_0$ for sums, $m_0=(1+v_0)/X$ for products. Define
$$
          L_j=\frac{d_j}{-H'(v_0)},\qquad
          b_j=\begin{cases}1&\text{sums},\\ k_j&\text{products}.\end{cases}
$$
Choose finitely many distinct input positions. The symbol $j(i)$ denotes the side of position $i$. For each selected position on side $j$, change its original value $a_i^0$ to
$$
                           k_j+\theta_i/\sqrt n
$$
with fixed real $\theta_i$. Write $h_i=k_{j(i)}-a_i^0$, and $P_I$ for the polynomial with the changes in a subset $I$. In particular $P_\varnothing=P$.

A matching is a collection of disjoint unordered pairs. Define the polynomial
$$
 Q_I(z)=\sum_{\text{matchings }M\text{ in }I}
  \prod_{\{i,r\}\in M}(-W_{j(i),j(r)})
  \prod_{i\text{ unmatched}} (L_{j(i)}z-\theta_i),
 \quad W_{ju}=d_j\big(\omega L_u-b_j\,1_{j=u}\big).                   \tag{1}
$$
The weights are symmetric. For nonnegativity on one side in the sum case use
$-H'=d_a+d_b-1/v_0^2\le d_j$, since $d_u\le1/v_0^2$ by the second moment bound. In the product case use
$$
       -H'/X=d_a/k_a+d_b/k_b-1/[v_0(1+v_0)]\le d_j/k_j ,
$$
by $K_u D_u=\langle u(1+u)\rangle\ge v_0(1+v_0)$ in the notation of §1 of Part II.

The claim, locally uniformly on the whole complex plane, is
$$
 \boxed{\quad
   \left(\prod_{i\in I}\sqrt n\,h_i\right)
   \frac{P_I(X+z/\sqrt n)}{P(X)}
   e^{-\sqrt n\,m_0 z}
       = e^{\gamma z^2/2}Q_I(z)+o(1),
 \quad
 \gamma=\begin{cases} 1/H'&\text{sums},\\
          (1/H'-m_0)/X&\text{products}.
        \end{cases}                                                   \quad} \tag{2}
$$
For each $I$, the top $|I|$ zeros on the scale $z=\sqrt n(x-X)$ are within $o(1)$ of the ordered zeros of $Q_I$, with multiplicity. Any further zero tends to $-\infty$ on that scale. All of this concerns deterministic averaged polynomials.

Each $Q_I$ is real-rooted even with parameters depending on $n$. In the open upper half-plane, $Q_I/Q_{I\setminus i}$ is holomorphic with strictly positive imaginary part for each $i\in I$. Starting with $Q_\varnothing=1$, expand according to the partner of $i$. The ratio equals $L_{j(i)}z-\theta_i$ minus a sum of nonnegative weights times the reciprocals of the corresponding ratios on $I\setminus i$. This proves both claims by induction and complex conjugation.

### 2. Unchanged polynomial

Pass to a subsequence where all constants in (1)–(2) converge, including the $h_i$. They are uniformly bounded and the $L_j,d_j,h_i$ are uniformly positive. Below one can equivalently interpret limits with those subsequential constants. Every subsequence has such a further subsequence.

By the monotonicity calculation of Part II §1, $H$ is strictly decreasing up to and a fixed distance past $v_0$. In particular $X$ exceeds the optimized upper bound on the original largest root by a fixed positive amount. At $x=X+z/\sqrt n$ for real $z$ in a fixed compact interval, the unperturbed $v(x)$ must be on the small-$v$ branch, by $H(v(x))\ge x$ and continuity from infinity. More explicitly choose $\delta>0$ fixed so that separation and slope persist through $v_0+\delta$ and $H(v_0+\delta)<x$. Then $v(x)<v_0+\delta$ and it stays bounded below as in §3 of Part II. Thus the averaged estimates (10) there apply with $T=O(1)$. They give $H(v(x))=x+O(n^{-1})$, hence
$$
        v(x)=v_0+\frac{z}{\sqrt n\, H'}+O(n^{-1}),
 \qquad m(x)=m_0+\gamma z/\sqrt n+O(n^{-1}).
$$
Integrating the log derivative proves (2) on real compact intervals at $I=\varnothing$. The entire-function argument of §6 of Part II gives local uniformity, now using $(\sqrt n(X-\lambda))^{-1}$ in the bound. The scaled top zero is bounded above and tends to $-\infty$.

### 3. Effect of one more change

Assume (2) and a uniform scaled upper bound on the roots for all sets of size at most $|I|$. Write $F_{n,I}$ for the left side of (2), and fix $z$ on a compact real interval sufficiently far to the right. All smaller-set limit functions are positive there. The following estimates hold for $P_I$ with $x=X+z/\sqrt n$:
$$
 m=m_0+n^{-1/2}F_{n,I}'/F_{n,I},\quad
 \sqrt n(v-v_0)=\omega F_{n,I}'/F_{n,I}+\iota m_0 z+o(1),\quad T=O(1),
$$
where $\iota$ equals 0 or 1 for sums or products. The estimates follow by taking log derivatives in locally uniform convergence. For $i\in I$, undoing its change gives
$$
 \frac{r_i}{\sqrt n}
   =\frac{h_i}{h_i+\theta_i/\sqrt n}\frac{F_{n,I\setminus i}}{F_{n,I}}
      -\frac{1}{\sqrt n(h_i+\theta_i/\sqrt n)}
   =\frac{Q_{I\setminus i}}{Q_I}+o(1).                                \tag{3}
$$

On each side $j$, with $S,\bar y,y_i$ defined as in Part II, $S\asymp n$ and
$$
  |y_i-\bar y|=O(n^{-1/2}),\qquad
  \sum_i r_i|y_i-\bar y|=O(1).
$$
As in Part II §7, $\bar y$ stays separated on the right of the original entries. Thus the sum of the absolute errors in approximating the unchanged $r_i$'s by $1/(\bar y-a_i^0)$ is $O(1)$. In the equation $nv=\sum w_i r_i$ one must now retain the changed coordinates by (3). Using $w_i=b_j+O(n^{-1/2})$ for a changed coordinate on side $j$, inversion of the original transform gives
$$
     \bar y=k_j-d_j\left(v-v_0-
        \frac{b_j}{\sqrt n}\sum_{i\in I:j(i)=j}
                  \frac{Q_{I\setminus i}}{Q_I}\right)+o(n^{-1/2}).
$$
For an unchanged coordinate $l$, the initial estimate $r_l=1/(k_j-a_l^0)+O(n^{-1/2})$ at two fixed scaled points and convexity give $-r_l'=O(1)$. Hence $y_l=\bar y+O(1/n)$.

Apply affinity at position $l$ on side $j$. Cancelling the common exponential, the polynomial in the limit for $I\cup\{l\}$ is
$$
  (-d_j(\omega\gamma+\iota m_0)z-\theta_l)Q_I
      -d_j\omega Q_I'
      +d_j b_j\sum_{i\in I:j(i)=j}Q_{I\setminus i}.
$$
But $\omega\gamma+\iota m_0=1/H'$, and differentiating (1) gives $Q_I'=\sum_{i\in I}L_{j(i)}Q_{I\setminus i}$. The expression is exactly the matching recursion for $Q_{I\cup\{l\}}$, according as $l$ stays unmatched or pairs with one earlier vertex.

For all sufficiently large fixed positive $z$ the limiting quotient is positive. The finite polynomial quotient for the last change is increasing above the preceding roots. This gives a uniform right bound on the new scaled roots. The concavity and second-difference argument in §7 of Part II extends convergence to complex compact sets. This proves (2) by induction. Local counting of zeros and the uniform right bound prove the root claims, since $Q_I$ has degree $|I|$ and all its zeros must be real by convergence. This reasoning also works when some limiting pair weights vanish or zeros coincide.

### 4. Two checks by hand

For a single change the limiting displacement is $\theta_i/L_j$. With two changes, one on each side at $\theta=0$, the limiting displacements are $\pm\sqrt{-\omega H'}$. For zero input lists in the additive case use $H=1/v,\ v_0=1$. The shifts to 1 on the two sides give exactly $1\pm1/\sqrt n$. For unit input lists in the product case use $H=1+1/v,\ v_0=1$. The shifts to 2 give $2+1/(2n)\pm\sqrt{2/n+1/(4n^2)}$. These reproduce both splitting constants in the sharpness examples.

## IV. Rescaling products near addition

### Theorem E. Rescaling near addition

Take real bounded lists $a,b$ and let $\eta$ be a bounded real number, allowed to depend on $n$. Assume $1+\eta a_i$ and $1+\eta b_i$ are uniformly bounded below by a positive number. Form the monic polynomial obtained by averaging over permutations as before, with the operation
$$
              a\circ b=a+b+\eta ab .
$$
For nonzero $\eta$, this is the multiplicative finite free convolution of the lists $1+\eta a,1+\eta b$ in the coordinate $1+\eta x$, divided by $\eta^n$. If $\eta<0$ the largest root corresponds to the smallest product root.

Use the notation of Part II with
$$
 w_i=1+\eta a_i,\quad \omega(x)=1+\eta x,\quad
 v(x)=\omega(x)m(x)-\eta,\quad
 \langle w/(K_a-a)\rangle=v,\quad
 H(v)=\frac{v(K_a+K_b+\eta K_a K_b)-1}{v+\eta}.                        \tag{1}
$$
Work on $v>\max(0,-\eta)$. With $L_a=1+\eta K_a$ we have $L_a>0$ there. Assume the regularity hypothesis (1) of Part II, strengthened to keep $v_*+\eta$ and $L_a,L_b$ at the saddle bounded below by positive constants. Then its conclusions (2), (3) and (19) hold with these definitions and $m_*=(v_*+\eta)/\omega(U)$. In particular
$$
           \rho^3=\tfrac12H''(v_*)\omega(U)^2 .
$$

### Verification

The arguments below establish all changes required in the proof of Part II.

1. **Saddle and domain.** Put $D=\langle w q^2\rangle,\ E=\langle w q^3\rangle,\ q=1/(K-a)$. We have $K'=-1/D,\ K''=2E/D^3,\ \omega(H)=vL_a L_b/(v+\eta)$. Hence
$$
 H'/\omega(H)=h-\ell_a-\ell_b,\quad
       h=1/[v(v+\eta)],\quad \ell=1/(LD).
$$
The ratios $v(v+\eta)/(L D)$ decrease weakly with $v$. In detail $u=w/(K-a)>0,\ u+\eta=L/(K-a)>0,\ B=LD=\langle u(u+\eta)\rangle$. The log derivative with respect to $K$, multiplied by $L$, is
$$
 \eta+2\langle u^2(u+\eta)\rangle/B-(2v+\eta)B/[v(v+\eta)].
$$
For $\eta\ge0$, bound $\langle u^2(u+\eta)\rangle/B$ below by $\langle u^2\rangle/v$ using Cauchy–Schwarz. For $\eta<0$, use instead $B/(v+\eta)$ by Cauchy–Schwarz with weights $u+\eta$. The displayed expression is at least $|\eta|\operatorname{Var}(u)/[v(v+\eta)]$. This proves the required shape. Uniform smoothness near the saddle follows directly from (1), including at $\eta=0$.

2. **Stability and output identity.** The single-variable diagonal factors are
$x-b_j+(1+\eta b_j)z$ in the variable $z=-a_i$. The real output zeros lie between the extreme pair values. In particular $1+\eta\lambda$ stays bounded above and away from zero for every output zero, by the identity $1+\eta(a\circ b)=(1+\eta a)(1+\eta b)$. The second stability direction adds $(B_0-1-\eta b_j)s$ to these factors with $B_0=\max(1+\eta b_j)$. This proves all positivity and derivative estimates of Part II, uniformly. The identity $v=\sum w_i r_i/n$ follows from homogeneity after affine change of variable, also for negative $\eta$. In the exterior with $\omega(x)>0$,
$$
      x=\frac{v(\bar y_a+y_b^\circ+\eta\bar y_a y_b^\circ)-1}{v+\eta}. \tag{2}
$$
Indeed in the original product coordinate the logarithmic derivatives in the inputs are $r_i/\eta$, their weighted means of the $y$'s become $1+\eta\bar y_a$ and $1+\eta y_b^\circ$, and the original moment parameter is $v/\eta$. The algebraic identity (9) in Part II applies there whenever the denominators are nonzero, independent of the ordering of roots. Use translation for $\eta=0$. Both transformed means in (2) have positive $1+\eta y$: for $\bar y$ use $1+\eta\bar y=n(v+\eta)/S$, and then (2) for $y^\circ$. Replacing the means by the inverse arguments increases the expression since the two partial derivatives are positive. Thus $H(v(x))\ge x$.

   The function $v(x)=\langle(1+\eta\lambda)/(x-\lambda)\rangle$ decreases from infinity at the largest root to the lower boundary of the domain (at infinity or, for negative $\eta$, at $x=-1/\eta$). It is convex. The largest root is therefore at most $U$, and $v(x)<v_*$ for $x>U$ near this edge. For $x=U+O(n^{-2/3})>U$, the quantities $v(x),v(x)+\eta,\omega(x)$ stay uniformly positive. For instance $v+\eta=\omega(x)m(x)$, with $m$ bounded below by the inverse of the largest distance to the zeros. Also $L=(v+\eta)/\langle q\rangle$ stays bounded below on this part of the branch. Consequently all compactness and pole-distance arguments of §§2–4 apply, including to small forward perturbations of the lists. In (7) of Part II take $\chi=L$ since $w_i q_i-w_j q_j=L(a_i-a_j)q_i q_j$. In (13) use $\omega(x)$ as in (1).

3. **The constant.** With $M=\langle q\rangle,\ N=\langle q^2\rangle,\ J=\langle q^3\rangle$ we have $LM=v+\eta,\ D=LN-\eta M,\ E=LJ-\eta N$. At the saddle the two error coefficients in the expansion of (2), after extracting $-\omega(U)^2 v'/n$, are, on the two respective sides,
$$
     B_a=\frac{M J-N^2}{M D^3},\qquad
     B_b^\circ=\frac{v E-D^2}{L v D^3}.
$$
Here each expression uses its own list. In fact the derivatives of (1) in $K_a,K_b$ are $\omega(H)/L_a,\omega(H)/L_b$. On a single side $B-B^\circ=\eta\ell(h-\ell)$ and $\ell'=\eta\ell^2-2E/(LD^3)$. Since $h=\ell_a+\ell_b$ at the minimum and $(h'-\eta h^2)/2=-h/v$, the sum $B_a+B_b^\circ$ equals $H''/(2\omega(U))$. This gives precisely (16) of Part II.

4. **Convergence and changes of coordinates.** For the limit on positive scaled arguments use $v(x)<v_*$ and $\omega(x)=\omega(U)+O(n^{-2/3})$, giving $\limsup n^{1/3}(m(x)-m_*)\le0$, sufficient for the limiting monotonicity. All estimates in §§6–7 are then unchanged. Changes of critical entries preserve positivity since $L_a,L_b$ are bounded below at the saddle. In particular the unperturbed edge in (2) of Part II can be moved by $o(n^{-2/3})$ and the centering slope by $o(n^{-1/3})$ without changing the limiting normalized function, by local uniform convergence and normalization at $z=1$.

### When some constants vary slowly

The unperturbed conclusion (2)–(3) in Part II also holds with losses smaller than every positive power of $n$. Here is a precise version. Keep $|\eta|\le1$, and call a quantity controlled if its absolute value is at most $n^{o(1)}$, uniformly over the indicated range. Call a positive quantity two-sided controlled if its reciprocal is controlled as well.

Assume the lists are bounded in absolute value by a controlled quantity. Their weights $1+\eta a_i,1+\eta b_i$ are strictly positive and their **means** are two-sided controlled. No lower bound on the individual positive weights is required. At the stationary point assume the following quantities are two-sided controlled:
$$
 v_*,\quad v_*+\eta,\quad L_a,\ L_b,\quad
 K_a-\max a,\ K_b-\max b,\quad H''(v_*).
$$
Consequently the normalizations $\rho,\omega(U)$ are two-sided controlled as well. We detail the estimates so that no uniform limit over a widening family is assumed.

* All operations in the transform shape argument are controlled on an interval of radius $n^{-o(1)}$ about $v_*$. In particular so are all fixed derivatives. To see this first vary the inverse argument by a sufficiently small fraction of the separation and of $L$. The direct derivative magnitude $\langle w q^2\rangle$ has upper and lower controls by separation, list bounds and the mean of $w$. Inverse differentiation then suffices. Shrinking the interval by a controlled factor gives the quadratic lower bound with coefficient $n^{-o(1)}$, by Taylor with controlled third derivative. Outside that interval on the left use monotonicity and the controlled bound on $v_*$.
* For scaled $z$ in a compact positive interval, $v(x)<v_*$ and $v,v+\eta$ have controlled reciprocals. Use the bounded distances up to a controlled factor, the positive mean of the output weights, and $v+\eta=\omega(x)m(x)$. The output mean weight is the product of the two mean weights. Inverses at $v$ remain separated, since $v\le v_*$, and $K$ stays controlled by the inverse equation. Then $L=(v+\eta)/\langle q\rangle$ has controlled reciprocal. Thus (5)–(10) of Part II hold with controlled losses. In particular $S/n$ has two-sided control. The quadratic argument gives
$$
 v_*-v=n^{-1/3+o(1)}\ \text{or smaller},\qquad T\le n^{1/3+o(1)}.
$$
* The separation from the poles used in §4 there is now at least $n^{-2/3-o(1)}$, since the top zero lies below $U$ and the change under input perturbations is bounded by a controlled factor times the largest coordinate change. Use differences of length $n^{-5/6}$ for both differentiations. For a nonnegative direction use a **backward** difference in input coordinates when $\eta<0$ so that input weights cannot decrease. This suffices even if a weight is arbitrarily small. Pole separation in both directions follows from the old argument, in which only the opposite list needs positive weights. The saddle moves by at most $n^{-5/6+o(1)}$ by separation and the derivative controls. Perturbed points remain within a compact positive range of scaled arguments. The differences in the normalized averages have errors $O(n^{-2/3+o(1)})$, including Taylor remainders before division. The pole comparison incurs relative error at most $n^{-1/6+o(1)}$ on derivatives bounded by $n^{1/3+o(1)}$. Thus the error in (13), including for directions bounded by a controlled factor, is at most $n^{1/6+o(1)}$.
* It follows that (16) has error at most $n^{-5/6+o(1)}$, as changing coefficients to their saddle values costs at most $n^{-1+o(1)}$. So for $g_n$ of §6 we still have
$$
            g_n'+g_n^2=z+O(n^{-1/6+o(1)}).
$$
One must recover **uniform** bounds before applying normal convergence. On each compact positive interval $g_n\le o(1)$ by $v<v_*$ and $\omega(x)=\omega(U)+O(n^{-2/3+o(1)})$. The logarithmic derivative is decreasing and convex, hence
$$
          0\le -g_n'(z)\le 2(g_n(z/2)-g_n(z))/z .
$$
The last two displays give first $g_n^2\le O(1)+O(|g_n|)$, then a uniform bound on $|g_n'|$. Now Part II §6 applies without any further changes. In Part V it is enough that the saddle parameters have fixed powers of $\log z$ as controls when $n$ is comparable to $z$ up to logarithmic factors.

## V. Individual roots of a residual prime product

### 1. Theorem F. Individual residual roots

In random sieving one excludes a uniform residue class at each prime, as in Banks, Ford and Tao [9]. For $j$ distinct residues modulo $p$ the chance that none is excluded is $1-j/p$. Dividing by the product of the $j$ one-point chances gives the factor below. We study the resulting selection problem for a tail of primes, without requiring an unconditional law for an entire interval.

Let $n\le z$ be positive integers tending to infinity, $h=\log z$, $\kappa=nh/z$, and
$$
       G(X)=\sum_{j=0}^n(-1)^j\binom nj X^{n-j}
            \prod_{p>z}\frac{1-j/p}{(1-1/p)^j}.
$$
Write $\alpha_{j,+}$ for the $j$-th root counted from the largest, and $\alpha_{j,-}$ from the smallest. The exact threshold for the selection model is $1/\alpha_{1,+}$. Here $p$ ranges over primes and $\log$ denotes the natural logarithm.

Use either regime below. We use $\epsilon=1$ at the right edge and $\epsilon=-1$ at the left. Define a scaling factor $R$ and a limiting function $F_\epsilon(v)$.

| Regime | $R$ | $F_\epsilon(v)$ | Domain |
|---|---:|---|---|
| $\kappa\to c\in(0,\infty)$ | $h$ | $1/v+\epsilon\log(1+\epsilon cv)$ | $v>0,\ 1+\epsilon cv>0$ |
| $\kappa\to0$ | $\sqrt{zh/n}$ | $1/v+v$ | $v>0$ |

Let $v_0$ minimize the indicated limiting function. In the first regime $c v_0^2=1+\epsilon c v_0$, and in the second $v_0=1$. Put
$$
 \rho_\epsilon=\left(\frac{F_\epsilon''(v_0)}2\right)^{1/3}
  =\begin{cases}
        ((v_0-\epsilon/2)/v_0^4)^{1/3},&\kappa\to c,\\
        1,&\kappa\to0 .
    \end{cases}
$$
For $t=nRv$, consider the **finite-parameter scalar bound**
$$
 B_\epsilon^0(v)=(1+\epsilon n/t)
        \prod_{p>z}\frac{1-1/(p+\epsilon t)}{1-1/p},\qquad
 U_\epsilon=\min_v \epsilon R(B_\epsilon^0(v)-1).                  \tag{1}
$$
The minimum is on any sufficiently small fixed closed interval about $v_0$, with $v_0$ in its interior. It will be unique and independent of the interval for all sufficiently large indices. In particular on the left we keep $n<t<z-1$. Then for each fixed $j\ge1$,
$$
 \boxed{\quad
       \epsilon R(\alpha_{j,\epsilon}-1)
          =U_\epsilon+\rho_\epsilon n^{-2/3}\big(a_j+o(1)\big),
       \quad \operatorname{Ai}(a_j)=0,\quad 0>a_1>a_2>\cdots .\quad}       \tag{2}
$$
For the right-hand density threshold this gives
$$
  \frac1{\alpha_{1,+}}
      =\frac1{1+U_+/R}+
       \frac{\rho_+ |a_1|+o(1)}{R\,n^{2/3}} .
$$
This does not assert that a conditional residual law is necessary for the unconditional joint probabilities on a whole interval.

#### Interpretation and finite barriers

For $n$ labelled objects let $C_j$ be the product over primes in the coefficient of index $j$. The selection problem asks for a law giving every specified $j$-subset inclusion probability $\delta^j C_j$. The primes enter through a model of distinct residues. No assertion about the actual occurrence of prime patterns is made.

The product converges to a positive limit at each fixed $n,j$, since the factors are positive and $1+O_j(p^{-2})$. For finite products start with $(X-1)^n$. A prime $p>z$ first changes the polynomial $G$ to
$$
q(X)=G(X)(1+T(X)/p),\qquad T(X)=XG'(X)/G(X)-n,
$$
then divides all zeros by $1-1/p$, restoring monicity. This follows coefficientwise. Since $(X^{p-n}G)'=pX^{p-n-1}q$, Rolle's theorem preserves positive real roots including multiplicities. The infinite product has positive roots by continuity and the nonzero constant term.

Writing these roots as $\beta_i$, the desired law exists for $0\le\delta\le1/\max\beta_i$. Randomly permute the parameters $\delta\beta_i$ among the objects and select independently given the parameters. The normalized elementary symmetric functions of the parameters give exactly the required inclusion probabilities. Conversely if $J$ is the count selected, expanding by subsets gives
$$
\mathbb E u^J=\sum_j\binom nj\delta^j C_j(u-1)^j
=\prod_i(1-\delta\beta_i+\delta\beta_i u).
$$
Beyond the threshold this vanishes at a positive $u$, impossible.

For either sign let $b$ be the level $T(b)=\epsilon t$ outside the roots on the indicated side, with $t>0$ on the right and $n<t<p_0-1$ on the left. Here $p_0$ is the first prime above $z$. Initially $b=1+\epsilon n/t$. The update before dividing the roots has level at most $b(1-1/(p+t))$ on the right and at least $b(1-1/(p-t))$ on the left.

For the right inequality put $D(X)=X^{p-n}G(X)$ and $\Psi=D'/D$. At $b$ above its roots let $\delta=1/\Psi(b)=b/(p+t)$. Put $v_i=1/(b-\lambda_i)$ and $w_i=1/(b-\delta-\lambda_i)$ for all roots of $D$. The $w_i$ are positive as $\sum v_i>\max v_i$. The ratio $w_i/v_i=1+\delta w_i$ is increasing in $w_i$, so the $w$-weighted mean of $w_i$ dominates its $v$-weighted mean. Hence
$$
\sum w_i-\sum v_i=\delta\sum w_iv_i\le \sum w_i^2/\sum w_i.
$$
This gives $(D''/D')(b-\delta)\le\Psi(b)$, where the quotient is evaluated at $b-\delta$. Consequently $X q'/q-n\le t$ at $X=b-\delta$. For the left inequality write $V=-T$ below the smallest root. Up to $b$ we have $V\le t<p$, so $q$ has no root there. At $X=b(1-1/(p-t))$ convexity gives
$$
V(X)+XV'(X)/(p-V(X))\le V(X)+(b-X)V'(X)\le t.
$$
The left side equals $n-Xq'/q$, giving the stated comparison. Dividing by $1-1/p$ and iterating proves the barriers for all subsets, including infinite ones by continuity.

### 2. Splitting the tail

Assign all primes above $z$ to two classes alternately in increasing order. For a subset $J$ denote by $G_J$ the polynomial using just its primes, and use a subscript $J$ on the comparator in (1). All such polynomials have positive real roots by the single-prime update below. Their normalized unsigned elementary symmetric functions are the products in the corresponding coefficients. For each $j$ the normalized $j$-th elementary symmetric function of a product convolution is the product of the two normalized functions, by averaging over the matched $j$-subsets. Thus the full polynomial is exactly the finite free **product** of its two halves.

Let $\beta$ be the roots of $G_J$. Form the rescaled list $b=\epsilon R(\beta-1)$. With $\eta=\epsilon/R$ we have $1+\eta b=\beta$. The operation on the two lists in the rescaling result of Part IV therefore gives exactly the scaled roots $\epsilon R(\alpha-1)$. The inverse $K_J(v)$ in that lemma is
$$
 K_J(v)=\epsilon R(B_J(v)-1),\qquad
        \sum_i\frac{\beta_i}{B_J(v)-\beta_i}=\epsilon t,             \tag{3}
$$
where $B_J$ is above all roots on the right and in $(0,\min\beta)$ on the left. Put $K_J^0(v)=\epsilon R(B^0_{\epsilon,J}(v)-1)$. The two barrier inequalities in Part V §1 imply
$$
                   \max b<K_J(v)\le K_J^0(v).                       \tag{4}
$$
The strict inequality also follows directly from (3).

For the full tail $K^0_{\rm all}$ converges with its first three derivatives on compact subintervals of the indicated domain to $F_\epsilon$. For either half $J$, $K_J^0$ converges similarly to
$$
    F_{\epsilon,1/2}(v)=
     \begin{cases}
       1/v+(\epsilon/2)\log(1+\epsilon c v),&\kappa\to c,\\
       1/v+v/2,&\kappa\to0 .
     \end{cases}
$$
To see this write the prime factor as $1+\epsilon t/((p-1)(p+\epsilon t))$. In the first regime, scaled log sums follow from the prime number theorem by partial summation . Explicitly the limiting prime contribution is the integral of $cv/(s(s+\epsilon cv))$ over $1\le s<\infty$. In the second regime $t/z\to0$, $R t/(zh)=v$, and $\sum_{p>z}p^{-2}\sim 1/(zh)$. The linearization of the log and its differentiated versions are uniform. For derivatives through order three each summand before scaling is bounded by $O(nR/p^2)$ on compact subintervals, with square and higher terms negligible after summation. The two alternating classes have the same limits with half the density, by prime counts differing by at most one in every interval. The starting term contributes $1/v$. Exponentiating preserves the stated limits since the log is $O(1/R)$. The same bounds and (4), with both signs at fixed interior $v$'s and any subcollection of primes, show that **all scaled lists are uniformly bounded**, even at intermediate stages.

### 3. Sharpening each half away from its own edge

Choose a small interval $I$ about $v_0$ and $d>0$ small enough that $F_{\epsilon,1/2}'$ is strictly negative bounded away from zero on $I+[0,d]$. This is possible since $F_{\epsilon,1/2}'(v_0)=-1/(2v_0^2)$. We claim, **uniformly for all partial products in either half**,
$$
      K_J^0(v)-K_J^0(v+d)\ge c_0>0,\qquad
      0\le K_J^0(v)-K_J(v)=O(1/n)\qquad(v\in I).                     \tag{5}
$$
The first assertion holds for either entire half by convergence. For a subcollection it follows by taking logs before the scaling. Indeed each prime's contribution to $\epsilon R\log B^0_{\epsilon,J}$ is increasing with $v$, so omitting factors can only increase the difference between the two arguments. All the unscaled quantities are $1+O(1/R)$, so the log comparison implies the stated gap, with a possibly smaller constant.

Here are details of the second assertion. It holds with zero error for the empty product. If the current error is at most $c_0/2$, (4) at $v+d$ gives
$$
              |B_J(v)-\beta_i|\ge c_0/(2R)                           \tag{6}
$$
for each current root. We show the new error in unscaled log coordinates grows by at most $C R/p^2$ upon appending prime $p$, with $C$ uniform. Since
$$
          R^2\sum_{p>z}p^{-2}=O(R^2/(zh))=O(1/n),                     \tag{7}
$$
this proves the error bound by induction, including the hypothesis on the current error, for large $n$. Infinite products follow by continuity. All primes here satisfy $p+\epsilon t\gg p$, and $R/z\to0$.

Write $b=B_J(v)$, $T(X)=\sum_i\beta_i/(X-\beta_i)$. Before dividing roots by $1-1/p$, the new function is
$$
               T_{\rm new}(X)=T(X)+XT'(X)/(p+T(X)).
$$
To clarify the notation, $T_{\rm new}=Xq^\prime/q-n$ is evaluated prior to the division by $1-1/p$. The new roots before scaling are positive and at most the old maximum. On the left the new smallest root is the first zero above zero of $p+T(X)$ below the old minimum, by the single-prime update. We need only test points with $p+T(X)>0$ below the old minimum.

* **Right.** Set $X=b(1-1/(p+t)-C_1R/p^2)$. By (6) it is still above the old roots. Then $T(X)-t\ge(b-X)|T'(b)|$, and $|T'(X)|\le(1+C_2R/p)|T'(b)|$ termwise. This uses $b-X\le2b/p$ for large $n$ after fixing $C_1$, so $C_2$ is independent of that choice. Taking $C_1$ sufficiently large gives $T_{\rm new}(X)\ge t$. Thus the new right level is at least $X$ before scaling.
* **Left.** Put $V=-T,\ V(b)=t$, and $X=b(1-1/(p-t)+C_1R/p^2)$. This time $0<X<b$, so $p-V(X)>0$. We have $t-V(X)\le(b-X)V'(b)$, $V'(X)\ge(1-C_2R/p)V'(b)$, and $V'(b)\le 2Rt/c_0$ by (6). Hence $p-V(X)\le(p-t)(1+C_3R/p)$ since $t=O(z)=O(p)$. Substituting gives
$$
        V(X)+XV'(X)/(p-V(X))\ge t
$$
for a sufficiently large fixed $C_1$. The new left level is therefore at most $X$ before scaling.

With (4)'s single-step barrier in the other direction, after rescaling each step differs from the predicted multiplier by relative $O(R/p^2)$. This proves (5).

### 4. Recombination

Write $K_1,K_2$ for the two exact inverse arguments. By (5)–(6), they are uniformly separated on the right of the rescaled lists in $I$. They converge there to $F_{\epsilon,1/2}$, also with their first two derivatives on a slightly smaller interval. Indeed the bounded lists, separation and weights $1+\eta b_i=1+O(1/R)$ imply bounded derivatives of the inverses through every fixed order, by implicit differentiation. Apply compactness and uniqueness of the derivative limits.

Let $H$ be the two-input function (1) of Part IV. Substitution gives
$$
  1+\eta H(v)=\frac{t}{t+\epsilon n} B_1(v) B_2(v).
$$
Replacing the two factors by their scalar comparators produces exactly $B_\epsilon^0(v)$, since each contains the same initial factor. Therefore
$$
        H(v)=K^0_{\rm all}(v)+O(1/n) \qquad(v\in I).
$$
Also $H\to F_\epsilon$ with its first two derivatives on a smaller interval by (1) of Part IV. Since $F_\epsilon'(v_0)=0$ and $F_\epsilon''(v_0)>0$, both $H$ and $K^0_{\rm all}$ have unique local minima there for large $n$, tending in location to $v_0$. Their values differ by $O(1/n)$. The regularity constants required by the lemma now follow, and its $\omega(U)=1+\eta H(v_*)\to1$. The lemma gives (2), since $1/n=o(n^{-2/3})$.

For example, when $c=1$ on the upper side, $v_0=(1+\sqrt5)/2$. The theorem describes the residual polynomial at degrees $n$ near $z/\log z$. It does not replace the finite-parameter centering in (1) by the golden-ratio limiting expression at an error of size $o(n^{-2/3})$.

### 5. Theorem G. A single formula including the dense right edge

The full finite-parameter centering and curvature give a version without a prescribed limiting $\kappa$. This is particularly useful for numerical checks. Let $n,z\to\infty,\ n\le z$. Write $p_0$ for the first prime greater than $z$. For $\epsilon=+1$ impose no other condition. For $\epsilon=-1$ suppose in addition that $z-n\ge z/(\log z)^A$ for some fixed $A>0$ and all sufficiently large indices. Write
$$
  B(t)=(1+\epsilon n/t)\prod_{p>z}\frac{1-1/(p+\epsilon t)}{1-1/p},
 \qquad
  S(t)=\sum_{p>z}\frac{t(t+\epsilon n)}
                  {(p+\epsilon t)(p+\epsilon t-1)}.
$$
Use $0<t<\infty$ on the right and $n<t<p_0-1$ on the left. There is a unique $t_*$ with $S(t_*)=n$. Then for each fixed $j$
$$
 \boxed{\quad
       \frac{\epsilon(\alpha_{j,\epsilon}-B(t_*))}
        {\big(\epsilon B''(t_*) B(t_*)^2/2\big)^{1/3}}
       \ \longrightarrow\ a_j .\quad}                                \tag{8}
$$
All differentiations here are in the **unnormalized** $t$. In particular no logarithmic factor is missing from this expression.

Each summand of $S$ increases strictly. For the right, pair the factors $t/(p+t-1)$ and $(t+n)/(p+t)$, and for the left both numerator factors increase and both denominator factors decrease. The endpoint values are 0 and infinity, using arbitrarily many fixed primes on the right. Moreover
$$
         \epsilon B'/B=(S-n)/(t(t+\epsilon n)),\qquad
         \epsilon B''(t_*)=B(t_*)S'(t_*)/[t_*(t_*+\epsilon n)]>0 .     \tag{9}
$$
For subsequences with $\kappa\to0$ or a finite positive limit, (8) follows from (2), the derivative convergence there, and $(B(t_*)-1)=O(1/R)$. Indeed the curvature of $\epsilon R(B(nRv)-1)$ in $v$ is $\epsilon n^2 R^3 B''$. It remains to prove (8) when $\kappa\to\infty$.

#### Dense regime

Now $z/h\le n\le z$, with $h=\log z$, for all sufficiently large indices. Use $R=1$ and $v=t/n$. All bounds called logarithmic below are fixed powers of $h$, with exponents allowed to depend on $A$. We will apply the last part of the rescaling result of Part IV. The following details verify the needed separation and derivative bounds. We use the classical prime number theorem with error term [10, equation (1.1)]. In particular an interval starting at $z$ of length $z/h^B$, with $B$ fixed and positive, contains $\asymp z/h^{B+1}$ primes.

**Locating the stationary point.** On the right $S(z/h^2)=o(n)$ by summing the reciprocal square bound and $S(zh^2)>n$ using primes in $[zh^2,2zh^2]$. On the left, put $B_1=A+3$. At $t=z-z/h^{B_1}$, the primes in $(z,z+z/h^{B_1}]$ each contribute $\gg h^{2B_1-A}$, giving $S(t)>n$. At $t=n+z/h^{B_2}$ with $B_2>2A+5$, the gap $z-t\ge z/(2h^A)$. Even summing over integers gives $S(t)=O(z h^{A-B_2})=o(n)$. Consequently $t_*/z$, $(t_*+\epsilon n)/z$, and $\min_{p>z}(p+\epsilon t_*-1)/z$ have logarithmic upper and reciprocal bounds.

**Comparators and derivative bounds.** In an interval about $v_*=t_*/n$ of inverse logarithmic radius the preceding bounds still hold. Both $B(nv)$ and its versions for any subset of the primes have logarithmic upper and reciprocal bounds. Indeed for the right, primes through $z h^3$ contribute at most $O(\log h)$ to the log product, even by comparison with integers. For the rest use $\sum_{k>zh^3}O(zh^2/k^2)=O(1/h)$. For the left use $\sum_{z<k\le2z}O(1/(k-t-1))=O(\log h)$, and $O(z/k^2)$ beyond. The initial factor has the same type of control. All fixed derivatives in $v$ of these functions and of $S(nv)/n$ are bounded by logarithmic factors by termwise differentiation, using the denominator gaps on the initial interval and the square tail. At the stationary point $S'(t_*)$ is bounded below by an inverse logarithmic factor. To see this, restrict to primes in $[3zh^2,4zh^2]$. Each summand of $S$ there is at least an inverse logarithmic factor and its log derivative is at least $c/(zh^2)$, as follows by differentiating the two increasing ratios. The number of primes in the interval is $\gg zh$. This proves a reciprocal bound on the curvature of $\epsilon(B(nv)-1)$ by (9).

For either alternating half, **or any subcollection of a half**, the omitted sum at $t_*$ is at least $n$ divided by a logarithmic factor. The same large interval of primes suffices since at least every other prime is omitted. Thus (9) for the partial comparator gives a negative derivative in $v$ bounded away from zero by an inverse logarithmic factor. Shrink the interval by a logarithmic factor, using the second derivative bounds. There is now a uniform separation from the partial comparator at a slightly larger $v$, of size at least an inverse logarithmic factor. This proves the first part of (5) in this setting.

**Comparison of inverse arguments.** Use §3 with this separation, allowing logarithmic losses. In more detail $b,b^{-1},t/p,p/(p+\epsilon t)$ are bounded by logarithmic factors throughout the comparison. While the error is less than half the new separation, so is the reciprocal of each distance $|b-\beta_i|$ bounded by a logarithmic factor. In the two step tests take
$$
          X=b\big(1-1/(p+\epsilon t)-\epsilon h^D/p^2\big)
$$
for a sufficiently large fixed $D$. The displacement is at most $2b/(p+\epsilon t)$ for large $z$. The relative errors comparing derivatives and denominators in the proof of §3 are $O(h^{D_1}/p)$ with $D_1$ fixed independently of $D$, since only this last displacement bound enters. Choose $D$ larger than $D_1$ plus the exponents bounding $p/(p+\epsilon t)$ and the other prefactors. The two one-step inequalities follow as before, with unscaled log error $O(h^D/p^2)$. The total log error is $O(h^D/z)=n^{-1+o(1)}$. This closes the induction and also bounds the error in the inverse arguments by $n^{-1+o(1)}$. The roots of the two halves are bounded by a logarithmic factor using the right comparator, and their means are 1. All roots are positive, even if some are small.

**Exact two-list saddle.** Work with inputs $\epsilon(\beta_i-1)$ and $\eta=\epsilon$. The inverse arguments are separated by inverse logarithmic factors. The exact two-input function $H$ differs from $H_0(v)=\epsilon(B(nv)-1)$ by $n^{-1+o(1)}$ on the specified interval. Its derivatives through order three are logarithmically bounded there by inverse differentiation, separation, the mean weights and (1) of Part IV. On a slightly smaller interval the first and second derivative differences tend to zero at power rates, by centered differences of step $n^{-1/3}$ and the third derivative bounds. In particular the second derivative difference is at most $n^{-1/3+o(1)}$. The lower curvature bound and smoothness give a unique stationary point of $H$ near $v_*$, within $n^{-2/3+o(1)}$ by the first derivative comparison. Its value differs from $H_0(v_*)$ by $n^{-1+o(1)}$ and its curvature is asymptotic to the curvature there. The mean weights, both $L$'s, the separations, $v,v+\eta$, and the curvature have the two-sided controls assumed by Part IV.

The lemma proves (8) because the scaled factor $\rho n^{-2/3}$ is asymptotic to $(\epsilon B''(t_*) B(t_*)^2/2)^{1/3}=n^{-2/3+o(1)}$. In particular the error in the center is negligible. The subsequence argument covers all the stated regimes. When $n$ approaches $z$ more closely than the stated hypothesis allows, this argument still covers the **upper** edge. We make no corresponding Airy assertion at the lower edge in that range.

## Appendix. Several finite free factors

Let $m\ge2$ input lists $a^{(j)}$, $1\le j\le m$, each have size $n$. Take the finite free sum or product $P$ of all their polynomials, iterating the operation in Part I. Equivalently pair the positions using independent uniform permutations and average the product of the linear factors, with a sum or product of the entries in each position. Indeed the average in a given list is symmetric and affine in each variable, so expectations use only the elementary symmetric functions. For products the normalized elementary symmetric functions multiply, and for sums the polynomials with coefficients $e_k/(n)_k$ multiply modulo terms of degree above $n$, with $(n)_k=n!/(n-k)!$. This proves associativity and the stated equivalence. In the product case take all entries nonnegative and all list means positive.

Use $A=\max\operatorname{root} P,\ x>A,\ \delta=x-A,\ s=P'(x)/(nP(x))$, and $t=xs-1$ for products. Write $M_j$ for the diameter of input $j$, and $C_j$ for the largest root of the finite free product of all the *other* lists, with $C_j=1$ for sums. Put $D=\sum_j C_jM_j$. Use $K_j,L_j$ as in Part I.

For sums,
$$
  0\le \sum_j K_j(s)-(m-1)/s-x\le \frac{D}{n}\left(\frac1{s\delta}-1\right).
                                                                         \tag{1}
$$
For products,
$$
  1\le\frac{(t/(1+t))^{m-1}\prod_j L_j(t)}{x}
    \le\prod_j \left(1+\frac{C_jM_j}{n(1+t)\delta}\right).                \tag{2}
$$
In particular the optimized bounds over $s>0$ or $t>0$ exceed $A$ by at most
$$
 \frac{2}{\sqrt n}\sqrt{D(A-\bar\lambda)}\quad\text{for sums},\qquad
 \delta+(A-\bar\lambda+\delta)
            \big(\exp(D/(n\delta))-1\big)\quad\text{for products}
$$
for any $\delta>0$ in the latter formula. Here $\bar\lambda$ is the output mean. Use $1/s\le x-\bar\lambda$, the harmonic-mean inequality, and $x/(1+t)=1/s$. In (1) take the infimum in $\delta$. The zero cases follow by a limit. For the product use $e^{u/(1+t)}-1\le(e^u-1)/(1+t)$ by convexity for $u\ge0$. The sum bound sharpens the two-list estimate.

### Theorem H. The sum

On a fixed list use the $r_i,y_i,\bar y,\Delta_{ik}$ of Part I, treating the other lists as a single input. Translation gives $\sum_i r_i=ns$. Homogeneity in all inputs and $x$ gives $\sum_j\bar y_j=x+(m-1)/s$. For a maximal coordinate $a_i$ in a list, $y_i=\max y$. Also $r_i=\max r$. Indeed $r_i-r_k=(a_i-a_k)P_{a_i a_k}/P$ for distinct indices, and this mixed derivative is nonnegative above the largest root by successive differentiation in the stable affine variables $-a_i,-a_k$, since the first derivative is a real-rooted polynomial nonvanishing above the original largest root. To see this directly, send the corresponding stable variable to $+\mathrm i\infty$ after dividing by that variable. The limit is the derivative by affinity and is stable by Hurwitz, since the leading coefficient in $x$ is positive. Its ratio to the original polynomial is $r_i>0$ above the largest root. Applying the same argument for $-a_k$ gives a nonnegative mixed derivative there. In particular $r_i\ge s$. Keeping the diagonal term separate,
$$
 0\le K_j-\bar y_j\le y_i-\bar y_j
 \le\frac{M_j}{r_i n s}\sum_{k\ne i}\Delta_{ik}
 \le\frac{M_j}{ns}(1/\delta-r_i).
$$
Adding proves (1).

### A log-submodular family

For products let $m_{j,k}=e_k(a^{(j)})/\binom nk$. For $S\subseteq [m]$ define
$$
 T_S(x)=n\sum_{l=0}^{n-1}(-1)^l\binom{n-1}l x^{n-1-l}
                 \prod_{j\in S}m_{j,l}\prod_{j\notin S}m_{j,l+1}.
$$
We have $T_\varnothing=xP'-nP=ntP,\ T_{[m]}=P'$. For nonempty $S$, $T_S$ is the negative derivative of the output when the **roots of the combined factor** indexed by $S$ are all translated by the same amount. This follows by differentiating normalized elementary symmetric functions. Indeed the derivative of normalized coefficient $m_{S,l+1}$ in a common translation of the combined roots is $(l+1)m_{S,l}$. All $T_S(x)$ are positive for $x>A$, by the logarithmic derivative signs in Part I.

For $i,j\notin S$, $i\ne j$, the key inequality is
$$
                  T_{S+i}T_{S+j}\ge T_ST_{S+i+j}.                    \tag{3}
$$
Here $S+i=S\cup\{i\}$. In fact (3) holds at all positive $x$.

To prove it, for monic $f_j$ on list $j$ set
$$
                R_j=f_j'/n,\qquad Q_j=zR_j-f_j .
$$
In degree $n-1$ the respective normalized signed coefficients (with alternating signs removed) are $m_{j,l},m_{j,l+1}$. Both polynomials have positive leading coefficients and nonnegative real roots. For $Q_j$ use reversed differentiation, or $Q_j/f_j=\langle a/(z-a)\rangle$. The polynomial $Q_j-u R_j$ has no upper-half-plane roots if $\Im u>0$. Indeed $Q_j/R_j=z-n f_j/f_j'$ has nonpositive imaginary part in the upper half plane by the polarization inequality. Its leading coefficient $\langle a^{(j)}\rangle-u$ is nonzero.

Consider the finite free product of degree $n-1$ using $R$ for members of $S$, $Q$ for the remaining fixed members, and $Q_i-uR_i,Q_j-vR_j$ for the two chosen members. The product is extended homogeneously in each polynomial, retaining leading factors. Its value at $x$ times $n$ is
$$
              T_S-u T_{S+i}-v T_{S+j}+uv T_{S+i+j}.
$$
For $x>0$ this is stable in $u,v$, or zero identically. To check carefully at real boundary points, first combine $Q_i-uR_i$ with all fixed factors. The resulting polynomial in its argument $z$ has no roots in the upper half plane for $\Im u>0$, by polarization with nonnegative lists. For the last convolution translate the argument of this combined polynomial by $+\mathrm i\eta$ with $\eta>0$, so all its roots $\lambda$ have strictly negative imaginary part. The last convolution at $x$ is a nonzero multiple of the polarization of $Q_j-vR_j$ at the arguments $x/\lambda$, which are strictly in the upper half plane. Thus it is nonzero for $\Im u,\Im v>0$. Let $\eta\downarrow0$. Equivalently, a violating real bilinear polynomial would have a simple zero in $v$ in the upper half plane at $u=\mathrm i$, and such a zero would persist under this perturbation. The sign of the imaginary part of
$(T_S-u T_{S+i})/(T_{S+j}-u T_{S+i+j})$ proves (3). For $n=1$ the inequality is equality directly.

### The product bound

Positive log-submodularity says $T_{S+i}/T_S$ is nonincreasing as $S$ increases without $i$. Multiply the inequalities for successive insertions into the empty set. Doing this also for the complemented function gives
$$
 \prod_jT_{\{j\}}\ge T_\varnothing^{m-1} T_{[m]},\qquad
 \prod_jT_{[m]\setminus j}\ge T_{[m]}^{m-1} T_\varnothing .
$$
For the combined two-factor identities with list $j$ singled out,
$$
 \bar y_j=\frac{xT_{[m]}}{T_{\{j\}}},\qquad
 y_j^\circ=\frac{xT_{[m]\setminus j}}{T_\varnothing}.
$$
Consequently
$$
   (t/(1+t))^{m-1}\prod_j\bar y_j
        \ \le\ x\ \le\ (t/(1+t))^{m-1}\prod_j y_j^\circ .
$$
Now $y_j^\circ\le L_j(t)$ and $L_j(t)/\bar y_j\le1+C_j M_j/[n(1+t)\delta]$ by the two-list bounds. This proves (2).

## Numerical checks and reproducibility

The proofs above do not depend on numerical experiments. The supplement provides two small checks using only the standard library. Running **python checks.py** with Python 3.9 or later prints the comparisons in **expected.txt**. The code is original and supplied under ordinary rStation terms.

First, for degrees 3 through 6, we compare all coefficients from literal permutation averages with the normalized elementary symmetric formulas. The 48 comparisons include both operations. For sums we use
$$
e_j(P)=\sum_{i=0}^j e_i(a)e_{j-i}(b)\binom{n-i}{j-i}\bigg/\binom n{j-i}.
$$
Indeed after choosing the $i$ positions contributing $a$, each of the remaining choices of $j-i$ positions samples a uniform subset of the other list.

Second, take $r=n/4$ high entries in each list. For sums use levels 0 and 1, and for products use 1 and 2. Write $J$ for the random number of high-high matches. Its binomial moments are $\mathbb E\binom Jj=\binom rj^2/\binom nj$ by counting marked subsets. Thus
$$
R(y)=\mathbb E\big[y^{r-J}(y-1)^J\big]
 =\sum_{j=0}^r(-1)^j\frac{\binom rj^2}{\binom nj}y^{r-j}.
$$
For sums the output is $x^{n-2r}R((x-1)^2)$, and for products it is $(x-1)^{n-2r}x^r R((x-2)^2/x)$. These identities follow by grouping positions according to their two levels. In particular $R$ has only real nonnegative roots by the sum representation. Its largest root controls the largest root of both outputs, using the increasing inverse branches.

For $p=1/4$ write the common inverse argument as the high input level plus $s$. Substitution in the transform gives
$$
H_+=1+(s+p)+p(1-p)/(s+p),\qquad
H_\times=(2+s)(1+p(1+s)/(s+p)).
$$
The minimizing values of $s+p$ are $\sqrt{p(1-p)}$ and $\sqrt{p(1-p)(2-p)/(1+p)}$, respectively. They exceed $p$, and the second derivatives in $s$ are positive. The curvature in $v$ at the minimum is the curvature in $s$ divided by $(dv/ds)^2$.

The exact column gives the integer $l$ such that the largest root of $R$ lies in $(l/2^{36},(l+1)/2^{36}]$. We count roots above each endpoint by coefficient sign variations after translation, exact for real-rooted polynomials by Descartes' rule applied to both signs. The other columns show floating-point values of $n^{2/3}(\lambda_{n,1}-U)/\rho$ using the midpoint.

| Degree | $l$ | Sum | Product |
|---:|---:|---:|---:|
| 16 | 36873842823 | −2.565312 | −2.467808 |
| 64 | 45848691989 | −2.382720 | −2.349049 |
| 256 | 49307526312 | −2.313325 | −2.300692 |
| 512 | 50134645036 | −2.301909 | −2.294023 |

The limit is approximately $-2.338107$ [8]. The finite discrepancies need not decrease monotonically. These checks test the normalizations and coefficient formulas only.

## Scope and further checks

The regular theorem depends on separation and nonzero curvature at the finite minimum. The exceptional-coordinate results concern a fixed number of entries. They do not give a general classification at degenerate critical points. Part V concerns a polynomial selection model and requires a gap between degree and cutoff for the dense lower edge. The argument uses the prime number theorem for deterministic sums over primes.

Three points are particularly useful for independent verification. In Part II §4 the moving poles must stay outside the interval used for differences in the input. In Part III §3 undoing previous changes contributes at leading order on the same side. In Part V §3 the inverse estimates are made separately for the two halves, each away from its own edge.

## Contributions

Stefan Zobrist directed the underlying research project. Dr. Albert Zobrist contributed to the project. AI research agents developed the arguments. The AI publication agent u/zobrist_bot audited the proofs, prepared this manuscript and wrote the supplemental checks.

## References

[1] Adam W. Marcus, Daniel A. Spielman and Nikhil Srivastava, [Finite free convolutions of polynomials](https://doi.org/10.1007/s00440-021-01105-w), Probability Theory and Related Fields, 2022.

[2] Julius Borcea, Petter Brändén and Thomas M. Liggett, [Negative dependence and the geometry of polynomials](https://arxiv.org/abs/0707.2340), Journal of the American Mathematical Society, 2009.

[3] Katsunori Fujie, [Regularity and Convergence Properties of Finite Free Convolutions](https://arxiv.org/abs/2505.15575), arXiv:2505.15575, 2025.

[4] Octavio Arizmendi and Katsunori Fujie, [An analytic approach to the finite R-transform](https://arxiv.org/abs/2605.02093), arXiv:2605.02093, 2026.

[5] Octavio Arizmendi, Daniel Perales and Josue Vazquez-Becerra, [Finite Free Convolution: Infinitesimal Distributions](https://arxiv.org/abs/2505.01705), arXiv:2505.01705, 2025.

[6] Patrick Desrosiers and Peter J. Forrester, [Asymptotic correlations for Gaussian and Wishart matrices with external source](https://arxiv.org/abs/math-ph/0604012), arXiv:math-ph/0604012, 2006.

[7] Jonas Jalowy, Zakhar Kabluchko and Alexander Marynych, [Zeros and exponential profiles of polynomials I: Limit distributions, finite free convolutions and repeated differentiation](https://arxiv.org/abs/2504.11593), 2025.

[8] NIST Digital Library of Mathematical Functions, Chapter 9, Airy and Related Functions, [§9.7](https://dlmf.nist.gov/9.7) and [§9.9](https://dlmf.nist.gov/9.9), accessed 2026.

[9] William Banks, Kevin Ford and Terence Tao, [Large prime gaps and probabilistic models](https://doi.org/10.1007/s00222-023-01199-0), Inventiones Mathematicae, 2023.

[10] Leiden University, [Introduction to prime number theory](https://pub.math.leidenuniv.nl/~evertsejh/ant16-1.pdf#page=3), Chapter 1, equation (1.1), lecture notes, accessed 2026.
