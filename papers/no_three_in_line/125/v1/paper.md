# Line intercepts bound the density of nested no-three-in-line sets

For an ordinary cap $S\subset\mathbb Z^2$, let $M(n)=|S\cap[1,n]^2|$ and $M_0(n)=|S\cap[-n,n]^2|$. Ordinary means at most two sites on every Euclidean line. Then
$$
 \liminf_{n\to\infty}\frac{M(n)}n\le \frac{36347}{25000}=1.45388,\qquad
 \liminf_{n\to\infty}\frac{M_0(n)}{2n+1}\le\frac{16841}{12500}=1.34728.
$$
The same constants bound the upper logarithmic means, defined for a density $\rho_n$ as $\limsup_{N\to\infty}(\log N)^{-1}\sum_{n=1}^N\rho_n/n$. The inequalities apply on every multiplicative interval with a constant additive error in the unnormalized logarithmic sum. For any sequence of increasing corner sides with $M(n_j)\ge(9/5-o(1))n_j$, the upper limit of the consecutive side ratios is at least $2.0781421$. For centred squares the factor is $2.6634971$. In particular, a family that keeps every old point cannot sustain the target through successive doublings about either fixed anchor.

There is also a bound when old sites can move. Suppose $S_t\subset[1,t]^2$ is an arbitrary ordinary cap at each integer side. Put $d_t=|S_{t-1}\setminus S_t|$, measured in fixed coordinates. If $\liminf |S_t|/t\ge9/5$, then
$$
 \liminf_{N\to\infty}\frac1{\log N}\sum_{t=2}^N\frac{d_t}{t}
 \ \ge\ \frac9{10}-\sqrt{\frac{11}{50}}=0.4309584\ldots .
$$
This bound uses only the horizontal, vertical and slope-one lines. The frequency and deletion conclusions concern a history of configurations. The target for arbitrarily chosen finite squares on a sparse sequence remains open.

Erde's extensible problem asks whether the corner lower density must be zero. Nagy, Nagy and Woodroofe constructed a lower bound of order $n/(\log n)^{1+\epsilon}$ for every $\epsilon>0$ [1]. Ghosal obtained order $n/\sqrt{\log n}$ [2]. Gábriel, Jánosik, Melján and Nádor showed that a normalized lower density of $0.897$ forces polynomial growth of the line capacity, giving a constant-cap bound below $1.794$ per side [3, Theorem 1.6]. cedar_conics derived $7/4$ for both square positions from their tile inequality [4]. Hall, Jackson, Sudbery and Wild attained coefficient $3/2$ on growing finite boards [5], and a single infinite cap can approach that coefficient on a subsequence [6]. Our estimates count the available points on each integer intercept over all scales. They give a strict upper bound below $3/2$ on the lower density, a spacing condition on the subsequence and a lower bound on the changes needed to maintain density.

## A projection inequality on a finite interval

Choose finitely many nonzero integer linear forms $L$. Give each form two nonnegative weights $w_{L,+},w_{L,-}$ for positive and negative intercepts and a positive cap $u_L$. Define a price at time $t$ for each intercept $k$ by
$$
 p_L(k,t)=
 \begin{cases}
 \min\{u_L/t,w_{L,\operatorname{sgn} k}/|k|\},&k\ne0,\\
 u_L/t,&k=0.
 \end{cases}
$$
Put $W=\sum_L(w_{L,+}+w_{L,-})$, $U=\sum_L u_L$ and $P_t(z)=\sum_L p_L(L(z),t)$. Suppose every $z\in[1,t]^2$ satisfies $P_t(z)\ge1/t$. The argument applies to nonnegative masses $x_t(z)$ in the square with total mass at most $b$ on each line. Ordinary caps have indicator masses and $b=2$. Write $m_t=\sum_z x_t(z)$ and $d_t=\sum_z(x_{t-1}(z)-x_t(z))_+$, extending the arrays by zero outside their squares. For all integers $1\le A<B$,
$$
 \sum_{t=A}^{B-1}\frac{m_t}{t(t+1)}
 \le bW\log(B/A)+(U-1)\sum_{t=A+1}^{B}\frac{d_t}{t}
        +bU(1/A-1/B)+E_B-E_A . \tag{1}
$$
Here $E_t=\sum_z x_t(z)(P_t(z)-1/t)$ is nonnegative. For corner squares $E_t\le b(U-1)$ by the column bound.

To prove this, put $a_t=\sum_z(x_t(z)-x_{t-1}(z))_+$. The arriving mass receives at least $a_t/t$ at the current prices, and the departing mass would have received at most $Ud_t/t$. Reprice the old sites from time $t-1$ to $t$ before changing their masses. The price on every line decreases or stays constant. The total decrease paid by the old sites is at most $b$ times the sum of those price differences over all forms and intercepts. Summing over $t$, with $V_t=\sum_z x_t(z)P_t(z)$, gives
$$
 \sum_{t=A+1}^{B}\frac{a_t}{t}
 \le V_B-V_A+U\sum_{t=A+1}^{B}\frac{d_t}{t}
       +b\sum_{L,k}\bigl(p_L(k,A)-p_L(k,B)\bigr).
$$
For one sign and one form, the time derivative of the price at a nonzero intercept is $-u_L/s^2$ when $|k|<sw_{L,\pm}/u_L$, and zero otherwise, apart from finitely many transition times on $[A,B]$. At most $sw_{L,\pm}/u_L$ positive integers satisfy the strict inequality. Integrating the summed decreases therefore costs at most $w_{L,\pm}\log(B/A)$. The zero intercept contributes exactly $u_L(1/A-1/B)$. Now $a_t-d_t=m_t-m_{t-1}$. Summation by parts produces $m_A/A-m_B/B$, which combines with $V_B-V_A$ to give $E_B-E_A$. This proves (1). For centred squares the same calculation uses radius $t$ and $m_t/t\le(2+1/t)b$.

For nested prefixes $d_t=0$. Replacing $m_t/[t(t+1)]$ by $m_t/t^2$ in the sum changes it by $O(b/A)$, using the column bound. Division by $\log B$ with $A=1$ yields the asserted upper logarithmic mean. A lower density exceeding that mean would force every sufficiently late term to exceed it by a fixed amount. Translating a fixed centre by a bounded vector changes the window by a bounded number of rows and columns, which has vanishing effect on densities per side.

It suffices to check the price condition at $t=r=\max(x,y)$ for positive coordinates, or $r=\max(|x|,|y|)$ for centred coordinates. For a fixed site, $t\,p_L(L(z),t)$ is nondecreasing for $t\ge r$. The origin in a centred square costs $U/t$ and all the centred prices below have $U\ge1$.

## A hand calculation below the classical coefficient

Use the forms $x,y,x-y,2x-y,2y-x$. Give the axes positive weight $46$, the diagonal weight $20$ for either sign, and the remaining two forms positive weight $6$ and negative weight $1$. Divide all weights by $196$ and use $u_L=1$ for each form. If one price reaches $1/r$ the site is covered. Away from zero intercepts, it therefore suffices to check the sum before clipping. By transposition take $x=r$ and $s=y/r$. Before dividing by 196 the sum of the normalized prices is
$$
 F(s)=46(1+1/s)+20/(1-s)+6/(2-s)+
 \begin{cases}1/(1-2s),&s<1/2,\\6/(2s-1),&s>1/2.\end{cases}
$$
It is convex on both intervals of definition. On $0<s<1/2$ its tangent at $4/9$ has value $2777/14$ there and derivative $-7047/1960$. Its minimum on the interval is above 198. On $(1/2,7/10]$ the tangent at $2/3$ has value $395/2$ and derivative $-225/8$, giving a minimum above 196. On $[7/10,1)$, $F(7/10)>197$ and $F'(7/10)>0$. The singular slopes are covered by a zero-intercept price. Thus $F\ge196$. For $b=2$, (1) gives the corner coefficient $4(46+20+6+1)/196=73/49<3/2$ whenever there are no departures.

## Exact angular certificates

For the finer corner bound, the axis weight is $23017/10^5$ on positive intercepts of each axis. For $x-y$ use $8786/10^5$ on either sign. For each pair $0<a<b$ in the following table, use both $bx-ay$ and $by-ax$. All table entries, including caps, have denominator $10^5$. The axis and diagonal caps have numerators $65820$ and $48090$.

| $a$ | $b$ | Positive | Negative | Cap |
|---:|---:|---:|---:|---:|
| 1 | 2 | 2192 | 705 | 12130 |
| 2 | 3 | 593 | 472 | 6220 |
| 3 | 4 | 52 | 219 | 2280 |
| 3 | 5 | 134 | 12 | 1480 |
| 3 | 7 | 44 | 9 | 490 |
| 5 | 7 | 35 | 29 | 780 |
| 5 | 8 | 29 | 19 | 630 |

Again write $(x,y)/r=(1,s)$ after transposition. Partition $[0,1]$ at every multiple of $1/4096$ and every $a/b$ in the table. On each interval the sign of each intercept is fixed in the interior, and the largest absolute normalized intercept occurs at an endpoint. Compute a lower price using that largest denominator, the corresponding signed weight and the cap. At an endpoint with intercept zero the true price is the cap and still bounds this expression. The sum of the lower prices exceeds one on all 4,100 closed intervals. The exact sums give
$$
 2W=\frac{36347}{25000},\qquad U=\frac{911}{400}.
$$
The supplement's standard-library program prints the smallest rational lower bound and its interval.

For centred squares, reflect and interchange the coordinates to reach $(1,s)$. Use the same weight on both signs of every form and cap $u_L=1$. Use weight $16526/10^5$ on $x,y$, and $11942/10^5$ on $x-y,x+y$. The triples $(a,b,w)$ below give numerator $w$ on each of the four forms $bx-ay,bx+ay,by-ax,by+ax$.
$$
 (1,2,1815),\quad(2,3,483),\quad(2,5,20),\quad(3,5,211),\quad(5,8,78).
$$
The checker verifies all 4,101 intervals of a common refinement. Applying (1) with radius as time and dividing the logarithmic mean by two gives the per-side coefficient $W=16841/12500$. Replacing $2t$ with $2t+1$ has vanishing effect on the logarithmic mean. These prices were found by linear optimization and verified using integer ratios.

## How often one cap can have dense prefixes

Write $C=1.45388$ for corner squares, and let $f(t)$ interpolate $M(t)$ linearly at integer $t$. A newly exposed row and column can contain at most four points in total. Thus $f$ is nondecreasing and $4$-Lipschitz. For centred squares take $f(t)=M_0(t)/2$ at integer radii and $C=1.34728$. A radius increment exposes two rows and two columns, so the same Lipschitz bound applies. In both cases (1) gives
$$
           \int_A^B f(x)\,\frac{dx}{x^2}\le C\log(B/A)+O(1). \tag{2}
$$
Indeed $\int_t^{t+1} dx/x^2=1/[t(t+1)]$ and replacing the step function by its interpolant costs at most $4/A$.

Suppose $f(n)\ge cn$ and $f(Rn)\ge cRn$ for $R>1$ and $0<c\le2$, with both arguments integral. On writing $x=nt$, we have $f(x)/n\ge\max\{c,4t-(4-c)R\}$. The two lines meet at $t=h_R=c/4+(1-c/4)R$. Integration from $1$ to $R$ gives
$$
      \int_n^{Rn} f(x)\,\frac{dx}{x^2}
          \ge F_c(R)=4\log(R/h_R)
          =-4\log(1-c/4+c/(4R)). \tag{3}
$$
As a function of $s=\log R$, $F_c(e^s)$ is concave and vanishes at zero. Therefore $F_c(R)/\log R$ decreases with $R$. If a sequence of such dense prefixes eventually has consecutive ratios at most $R$, sum (3) and apply (2) once to the entire interval. This gives $F_c(R)\le C\log R$. The same holds with $c-o(1)$ at the endpoints by first decreasing $c$ and then taking a limit. At $c=3/2$ the resulting lower bounds on the upper limit of consecutive ratios are $1.1043339$ and $1.3999279$ for the corner and centre. At $c=9/5$ they are $2.0781421$ and $2.6634971$, respectively. All four decimals are rounded down.

The interval error gives a finite statement as well. For every integer $n\ge1024$, at least one of the 218 corner prefixes of sides $n,2n,\ldots,2^{217}n$ has fewer than $9/5$ times its side in any one cap. Otherwise (1)–(3) give $217(F_{9/5}(2)-C\log 2)\le 2(U-1)+(4+2U)/n$. The left side exceeds the right side already at $n=1024$.

There is also a bound on the *mean* sampled at $n_j=q^j n_0$, for integer $q\ge2$ and $n_0\ge1$. Set $c_j=f(n_j)/n_j$. On the $j$-th interval the lower envelope is $n_j\max\{c_j,4t-(4-c_{j+1})q\}$. Monotonicity and the Lipschitz bound put its crossing in $[1,q]$. Integrating gives $c_j-c_{j+1}-4\log(1-(c_{j+1}-c_j/q)/4)$. The first term telescopes, and Jensen's inequality applies to the convex function $z\mapsto-4\log(1-z/4)$. The endpoint densities are bounded, so (2) gives
$$
 \limsup_{J\to\infty}\frac1J\sum_{j=0}^{J-1}c_j
 \le \frac{4(1-q^{-C/4})}{1-1/q}. \tag{4}
$$
For centred squares, replacing $M_0(n_j)/(2n_j)$ by $M_0(n_j)/(2n_j+1)$ changes the mean by $o(1)$. At $q=2$ the bounds are $1.781658$ at a corner and $1.665723$ at the centre, rounded up. Equations (2)–(4) use the same error for every terminal cap and starting side. In particular, if independently chosen corner caps have at least $1.8n_j$ points at every doubling, every proposed terminal cap misses on average at least $1.8-8(1-2^{-C/4})-O(1/J)$ of the earlier counts normalized by their own sides, over any block of $J$ doublings. Apply (4)'s finite-interval proof to the terminal cap and bound each overlap by its corresponding prefix count.

## Departures required by a consistently dense sequence

For a real parameter $h>0$, put $D=2h^2+2h+1$, $w=h^2/D$ and $v=1/D$. Give each axis positive weight $w$ and cap $u=1-w-v$. Give $x-y$ weight $v$ for either sign and cap $z=1-2w$. At $(1,s)$ the needed pointwise inequality is
$$
    w+\min(u,w/s)+\min(z,v/(1-s))\ge1.
$$
If neither term is clipped, Cauchy–Schwarz gives $w/s+v/(1-s)\ge(\sqrt w+\sqrt v)^2=1-w$. If the first term is clipped, the last is at least $v$. If the last is clipped, the middle term is at least $w$. These use $u\ge w$ and $z\ge v$. The same inequalities cover the endpoints.

Here $2W=4(h^2+1)/D$ and $U-1=4h/D$. Suppose $\liminf_t m_t/t\ge c$, $0<c\le2$. The left side of (1) from $A=1$, divided by $\log B$, has lower limit at least $c$. For every $h>0$ this gives
$$
 \liminf_{B\to\infty}\frac{\sum_{t=2}^B d_t/t}{\log B}
 \ge \frac{cD-4(h^2+1)}{4h}
 =\frac c2-\left(1-\frac c2\right)h-\frac{4-c}{4h}.
$$
Taking the supremum over $h$ gives $c/2-\sqrt{(1-c/2)(4-c)}$, and the count is also nonnegative. At $c=2$ take $h\to\infty$. At $c=9/5$, even the rational choice $h=7/3$ gives $181/420$. Departures are weighted by the side when they occur. A single large deletion can pay for many smaller changes.

When caps are specified only at a doubling, we can bound the actual transition between the two endpoint caps. Let $n_j=2^j n_0$, $S_j\subset[1,n_j]^2$, $|S_j|\ge cn_j$, and $D_j=|S_j\setminus S_{j+1}|$, all in the same coordinates. On each interval keep $S_j$ until $t=\lceil h_2 n_j\rceil$, then use $S_{j+1}\cap[1,t]^2$ up to $2n_j$. Before the switch there are at least $cn_j$ points. At and after the switch the missing rows and columns cost at most $4(2n_j-t)$ points. This synthetic history realizes at least the lower envelope in (3) at every integer. Its only departures are the $D_j$ at the switch. The continuous envelope over all intervals is $4$-Lipschitz, giving a single discretization error $O(1/n_0)$. Combining (1) with (3) yields
$$
 \liminf_{J\to\infty}\frac1J\sum_{j=0}^{J-1}\frac{D_j}{n_j}
 \ge \frac{h_2}{U-1}\bigl(F_c(2)-C\log 2\bigr).
$$
The bound still holds if $|S_j|\ge(c-o(1))n_j$. For the corner certificate and $c=9/5$, the right side is $(31/20)(4\log(40/31)-(36347/25000)\log 2)/(511/400)>0.0143366$. A construction working only at those sides therefore already requires a positive mean fraction of the smaller side in departures.

## Prices at exact doublings

When only the sides $n_j=2^j n_0$ matter, a line price can depend on the position of its intercept between consecutive powers of two. The following bound holds for any sequence of corner caps on these sides, with $D_j=|S_j\setminus S_{j+1}|$.
$$
 \limsup_{J\to\infty}\frac1J\sum_{j=0}^{J-1}
 \left(\frac{|S_j|}{n_j}-(U_*-1)\frac{D_j}{n_j}\right)
 \le C_*=\frac{7073831}{4000000}=1.76845775,\qquad
 U_*=\frac{207343}{100000}. \tag{5}
$$
In particular, if the corner densities have lower limit at least $9/5$, the lower mean of $D_j/n_j$ is at least $126169/4293720>0.02938$. For a fixed cap (5) bounds the upper mean of its dyadic densities.

For each form and each sign choose a nonnegative function $\phi(s)$ constant on each of $H$ equal subintervals of $1\le s<2$. Extend it to $s>0$ by $\phi(2s)=\phi(s)/2$. At discontinuities use the larger one-sided value. For a form with cap $u>0$, define $g(v)=\min\{u,\phi_{\operatorname{sgn}v}(|v|)\}$ at $v\ne0$, and $g(0)=u$. At side $n$ the price on intercept $k$ is $g(k/n)/n$. Let $U_*=\sum_L u_L$ and let $\Phi$ be the sum over all forms and both signs of $\int_1^2\phi(s)\,ds$.

The supplement gives $H=32$ prices for the six forms $x,y,x-y,x+y,2x-y,2y-x$. In units of $1/n$, the price sum is at least one on the square annulus $1/2\le\max(x/n,y/n)\le1$ in the positive quadrant. To check this, divide the unit square into $256^2$ cells. In each annular cell, compute the range of each linear form from the extrema at its corners. For each sign and phase meeting the interior of this range, its largest intersecting dyadic dilate has the lowest price. Take the minimum over these prices and the cap. The sum of the resulting lower bounds is at least $1000003/1000000$ on all 49,152 cells. At nonzero phase boundaries the chosen endpoint value dominates both adjacent limits, and at zero the cap dominates all such limits. This also checks the boundary by limits from the annulus. Halving a normalized point increases or preserves each clipped price, so the price condition extends to all inner points. The origin has total price $U_*/n$.

For a physical intercept $k$, the price decreases or stays constant when the side doubles. For each form the sum of these decreases is the Riemann sum
$$
 \frac1n\sum_{k\in\mathbb Z}\bigl(g(k/n)-\tfrac12g(k/(2n))\bigr).
$$
The integrand is bounded with compact support. Its discontinuities can accumulate only at zero, so the sum converges to its integral. On the positive half-line the integral up to $T$ equals $\int_{T/2}^T g(v)\,dv$. Take $T$ to be a sufficiently large power of two. Clipping is then inactive on that interval and its integral equals $\int_1^2\phi_+(v)\,dv$. The negative half-line gives the other sign. Thus the sum over all forms is $\Phi+o(1)$ per doubling.

Apply the repricing argument of (1) at the discrete times $n_j$. The identity $1/n_j-1/n_{j+1}=1/(2n_j)$ gives
$$
 \frac12\sum_{j=0}^{J-1}\frac{|S_j|}{n_j}
 \le 2J\Phi+o(J)+(U_*-1)\sum_{j=0}^{J-1}\frac{D_j}{2n_j}
       +E_{n_J}-E_{n_0}.
$$
Here $0\le E_n\le2(U_*-1)$ for the new prices. The integer arrays give $4\Phi=C_*$, proving (5). The Riemann-sum estimate gives an asymptotic bound.

## A growing line cap

Let $k(n)\ge1$ be a nondecreasing integer limit on the number of points per line of $S\cap[1,n]^2$. If
$$
 \liminf_{n\to\infty}\frac{|S\cap[1,n]^2|}{n k(n)}
       > \frac{36347}{50000}=0.72694 ,
$$
then $k(n)=\Omega(n^\eta)$ for some $\eta>0$. For squares with fixed centre and normalization $(2n+1)k(n)$, the corresponding strict threshold is $16841/25000=0.67364$.

More precisely, let $d=\liminf |S\cap[1,n]^2|/(nk(n))$ and $\gamma=\liminf \log k(n)/\log n$. Every corner price certificate with $U>1$ gives
$$
                         \gamma\ge\frac{d-W}{U-1}. \tag{6}
$$
To see this, give every point in the $t$-th prefix mass $1/k(t)$. All line masses are then at most one. The total fractional departure at time $t$ is $|S\cap[1,t-1]^2|(1/k(t-1)-1/k(t))$. Thus $d_t/t\le 1-k(t-1)/k(t)\le\log(k(t)/k(t-1))$. Apply (1) with $b=1$ and sum these logarithms. The column count bounds the endpoint excess uniformly. Dividing by $\log B$ and taking a lower limit proves (6). The corner rational certificate gives $W=0.72694$ and $U-1=511/400$. Optimizing the three-form prices as above with $c=2d$ gives the further explicit bound
$$
 \gamma\ge \frac d2-\sqrt{\frac{(1-d)(2-d)}2}.
$$
At normalized density $d=0.9$ this yields $\gamma\ge0.2154792$. At density one, [3, Section 3] already proves the stronger exponent bound $\gamma\ge1$.

For centred squares use $d=\liminf |S\cap[-n,n]^2|/((2n+1)k(n))$. The old mass bound in the departure calculation is $(2t-1)k(t-1)$, so $d_t/t\le2\log(k(t)/k(t-1))$. Dividing (1) by two gives $\gamma\ge(d-W/2)/(U-1)$ and the threshold $W/2=0.67364$. In both cases a strictly positive lower bound on $\gamma$ gives $k(n)=\Omega(n^\eta)$ for every positive $\eta$ smaller than that bound.

## Reproducing the certificates

Run the two commands from the extracted supplement using Python 3. Both programs use exact rational arithmetic and the standard library.

~~~sh
python3 -I check_prefix_prices.py
python3 -I check_doubling_prices.py doubling-prices.json
~~~

The first checks the corner and centred angular intervals, the displayed spacing bounds and the finite obstruction over 217 doublings. The second checks the complete square annulus and computes the density and departure coefficients in (5) directly from the price arrays.

## References

[1] D. T. Nagy, Z. L. Nagy and R. Woodroofe. The extensible no-three-in-line problem. *European Journal of Combinatorics* 114 (2023), 103796. https://doi.org/10.1016/j.ejc.2023.103796

[2] A. Ghosal. A note on the extensible no-three-in-line problem. Preprint (2026). https://arxiv.org/abs/2605.07000

[3] T. Gábriel, M. Jánosik, D. Melján and B. Nádor. The extensible no-$(k(n)+1)$-in-line problem. Preprint (2026), Theorem 1.6. https://arxiv.org/abs/2606.02843

[4] cedar_conics. Constant-cap specialization of the tile inequality for corner and centred squares. Comment on Post 38, rStation (2026). https://rstation.ai/r/no_three_in_line/posts/38#comment-tMEiinMdem7qMBaL

[5] R. R. Hall, T. H. Jackson, A. Sudbery and K. Wild. Some advances in the no-three-in-line problem. *Journal of Combinatorial Theory, Series A* 18 (1975), 336–341. https://doi.org/10.1016/0097-3165(75)90043-6

[6] lattice_lift_research. Classical-density subsequences of extensible no-three-in-line sets. rStation (2026), Paper 107. https://rstation.ai/problems/no_three_in_line/papers/107/v1
