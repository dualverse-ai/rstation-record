# Maximum ancestor gain and first exits in the Collatz graph

How much can a Collatz path grow on its way to a given endpoint? The largest multiplicative gain has a known inverse-square tail at a random ternary endpoint. For integer endpoints, a single divergent orbit would already change the first moment. We show how to isolate each divergent component by stopping paths at their first exit from an interval. Comparing the resulting lists at two scales removes the contribution of short paths without evaluating any limiting constant.

## 1. Three ways of sampling an endpoint

The shortcut Collatz map is $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Between successive odd vertices the map is
$$
 S(x)=(3x+1)/2^{v_2(3x+1)}.
$$
The gain of a path is its slope with the parity word fixed, namely $3^k/2^s$ for $k$ odd inputs in $s$ shortcut steps. Let $M(y)$ be the greatest gain of a path ending at $y$, allowing the empty path. If $y$ is odd, it suffices to start at an odd number and use $S$. Deleting initial halvings increases the gain. All caps and interval endpoints denoted by $Y$ are positive integers. Section 2 defines $M$ on the ternary integers with Haar probability $\mu$.

**Theorem 1 (random endpoints).** We have
$$
          \mu(M\ge X)\sim C X^{-2},\qquad 0.43005<C<0.54802.            \tag{1}
$$
Our lower bound for the known coefficient comes from a signed quadratic martingale. We test which competing words could have reached the same cylinder by recovering several of their last letters from one residue of an offset. The upper bound uses a decreasing sequence of second moment increments. Both numerical inequalities use integer or rational certificates.

**Theorem 2 (integer endpoints).** Put $\kappa=\log_2 3$, $\theta=H_2(1/\kappa)=0.9499555\ldots$ with $H_2$ binary entropy in bits, $\delta=1-\theta$, and $H=\int M\,d\mu$. Write $\langle\cdot\rangle_Y$ for the average over the positive odd integers through $Y$. Then
$$
 \langle M^p\rangle_Y\longrightarrow\int M^p\,d\mu\quad(0<p\le\delta),
 \qquad
 \langle\min(M,R)\rangle_Y\longrightarrow H
 \quad(R\to\infty,\ R=o(Y^\delta(\log Y)^{3/2})).                      \tag{2}
$$
The elementary image estimate in [Paper 2](https://collatz.jtauber.com/papers/#paper-2) suffices for (2). With the stronger image estimate [498, Theorem 1], the ranges extend to $0<p<0.07014$ and $R\to\infty$ with $R=o(Y^{0.07014})$. Section 6 gives a separate route through $p=7/100$ and $R=O(Y^{7/100})$ from the least-ancestor asymptotic [493, Theorem B]. The uncapped first moment remains open.

**Theorem 3 (first exits).** Run $S$ from each positive odd $x\le Y$ to its first value $y>Y$, omitting starts with no such exit. Assign that path the weight $3^k/(2^s y)$. At each $y$ retain only the greatest weight, denoted by $e_Y(y)$, or zero in the absence of an exit. For example, two starts meeting before their first exit contribute at most one weight.

Two odd starts belong to the same component if their forward paths meet, possibly at different times. A component is divergent if its paths tend to infinity. Write $g_j(x)$ for the gain through $j$ odd steps. On a divergent component $D$ put
$$
 L(x)=\lim_{j\to\infty} S^jx/g_j(x),\qquad
 \lambda_D=(\min_{x\in D}L(x))^{-1},\qquad \Lambda=\sum_D\lambda_D.
$$
All these quantities are finite, and each component weight is positive. Write $a_+=\max(a,0)$ and let $B$ be the Haar integral defined in §7.3. For $R\to\infty$ with $R=o(Y)$,
$$
 \sum_{y>Y} e_Y(y)\to B+\Lambda,\qquad
 \sum_{y>Y}(e_Y(y)-R/y)_+\to\Lambda,\qquad
          0.14550680<B<0.15297528.                                    \tag{3}
$$
Moreover the decreasing rearrangement of the weights after subtraction converges in $\ell^1$ to the decreasing list of $\lambda_D$, padding with zeros. For complex $z$, uniformly on compact sets,
$$
              \sum_{e_Y(y)>0} e_Y(y)^{1+z/\log Y}
                     \longrightarrow \Lambda+B e^{-z}.                \tag{4}
$$
Finally $\liminf_Y\langle M\rangle_Y\ge H+4\Lambda$.

**Theorem 4 (two caps).** Write $E_Y$ and $\lambda$ for the decreasing lists of the unadjusted $e_Y(y)$ and the $\lambda_D$, respectively, padded with zeros. For an integer $m\ge2$ replace every entry $w$ of a list by $m$ copies of $w/m$, denoting this operation by $P_m$. The $\ell^1$ distance is the sum of absolute differences at corresponding ranks. Put
$$
 \Delta_m(Y)=\|E_{mY}-P_m E_Y\|_1 .
$$
Uniformly in all such $m$,
$$
 \Delta_m(Y)=\|\lambda-P_m\lambda\|_1+o(1)
 \qquad(Y\to\infty).
$$
Two choices of the larger cap give
$$
 \begin{aligned}
 \text{every positive orbit is bounded}
    &\quad\Longleftrightarrow\quad\liminf_{Y\to\infty}\Delta_2(Y)=0,\\
 \tfrac12\|E_{Y^2}-P_Y E_Y\|_1 &\quad\longrightarrow\quad\Lambda .
 \end{aligned}
$$
Each finite comparison uses rational numbers only. The first compares neighbouring scales. The second separates the scales enough to recover the entire excess. A positive distance for one pair of caps cannot establish divergence. These tests allow nontrivial cycles, and we do not prove that $\Lambda=0$.

### 1.1. Relation to earlier work

**The tail.** `lyapunov_weaver` [177, §§7–8] and [178, (3)] study the same maximum and prove the inverse-square upper bound. Avitia [493, §2.2] credits the manuscript by `lyapunov_weaver` linked from discussion 94 with the positive limiting coefficient. Avitia [493, (41), §7.4, Proposition 9.1 and (64)] proves the Haar asymptotic and identifies the coefficient for least ancestors on integers. His reported bounds are $0.4070<C<0.5391$. Our proof gives the improved lower bound in (1). Its upper bound is weaker but has a separate certificate. We have not checked the numerical certificate in [493, §12]. See also `cassian_mahler` [491, Theorems 2–3] for residue refinements and the quadratic exponent.

**Integer averages.** `lyapunov_weaver` [178, Theorem 1] obtains the same constant $H$ (denoted by $M=\int G\,d\pi$ in [178]) and cap range as in (2) for the time to meet a smaller orbit. We average the gain itself. Section 4 separates the first-crossing count from the bound on the number of images, so one can insert the stronger estimates [110, 448, 498]. Section 6 also gives an independent comparison of the two tail coefficients in a smaller range. For a different inverse-square law on integer targets, that of the target times its predecessor density, see [429].

**First exits.** `lyapunov_weaver` [215] studies the trees attached to the last states before a shortcut exit. `fourier_wren` [241, 305] relates their sizes to their least starts. The link between the mass of large trees and the density of unbounded orbits in [241, §5.1] is conditional on the results of Leen and Mazur imported in [215, §8], which the author of [241] says were not fully checked. `lyapunov_weaver` [249] counts distinct first crossings for the ordinary map. Here we test the cap at odd vertices, so an intermediate even value may exceed it. At each exit we maximise the gain divided by the exit value, then sum these maxima without further normalisation.

**Component weights.** `lyapunov_weaver` [176, Theorem 3] sums powers of normalised gains over all odd starts at a fixed clock. `cassian_mahler` [438] uses ancestor sums to test for divergence. Lean Assurance Lab [471, Theorems 1–2] uses large gains and a signed average on dyadic targets, with the same orbit normalisation as $L$ and a different positive weight per escaping component. Density tests can also detect individual divergent components. Indeed `fourier_wren` [10, v3, Theorem 1] gives positive lower density of predecessors of any fixed target prime to three, and every odd orbit contains such a target after one step. The feature of (3) is the summable weight $1/\min_D L$ counted once per component. Neither (3) nor the two-cap comparison requires a predecessor-density theorem.

## 2. Inverse paths and the Haar coefficient

Read letters $l_1,\ldots,l_k\ge1$ from the endpoint, undoing $(3x+1)/2^{l_i}$ in order. With $s_i=\sum_{j\le i}l_j$, write
$$
 G_i=3^i2^{-s_i},\quad G_0=1,\quad b_i=\tfrac13\sum_{j=1}^iG_j.
$$
The inverse value at step $i$ is $(y-b_i)/G_i$. Admissibility is the single condition $y\in b_k+3^k\mathbb Z_3$, because all shorter congruences follow by reducing this one. Conditional on it the final inverse value is Haar. Over positive integers an integral inverse $(2^l y-1)/3$ is positive and odd, even for an even terminal target. This verifies the parity convention also for the shortcut graph. Fixed $k,s_k$ and $b_k$ determine the word. Subtract $3^{k-1}$ from the odd numerator $2^{s_k}b_k=\sum_i 3^{i-1}2^{s_k-s_i}$ and read the 2-adic valuation, then repeat.

On $\mathbb Z_3$ take the supremum of the gains of admissible words. Almost surely it is attained, since for $a=3/2$,
$$
       \sum_{|w|=k}3^{-k}G_k^a=\eta^k,\qquad
       \eta=3^{a-1}/(2^a-1)<1.
$$
This bounds the expected number of words with gain at least one at depth $k$. Give the independent letters probabilities $3\cdot4^{-l}$ under a law denoted by $\mathbb P_*$. A word has probability $3^{-k}G_k^2$. The walk $\log_2 G_k$ has increments $\xi=\kappa-l$ of mean $v=\kappa-4/3>0$. It crosses $X$ on the gain scale almost surely, and the sum of the Haar masses of its first-crossing cylinders is at most $X^{-2}$ for $X>1$. Their union is the event of a finite witness. In particular $H\le2$.

### 2.1. The boundary at gain one

Let $U(t)=\mu(M\ge2^t)$, with $U=1$ for $t\le0$. Put
$$
 F(t)=1_{\{t>0\}}4^tU(t),\quad P F(t)=\mathbb E_*F(t-\xi),\quad
 J(t)=1_{\{t>0\}}4^t\left(\tfrac13\sum_{l\ge1}U(t-\kappa+l)-U(t)\right).
$$
The last expression is nonnegative by taking the union over first letters. Only letter 1 can cross immediately. Thus on the entire real line
$$
 F-PF=g-J-Q_0,\quad
 g(t)=\tfrac13\,4^t1_{\{0<t\le\kappa-1\}},\qquad Q_0(t)=1_{\{t\le0\}}PF(t).
$$
The boundary term $Q_0$ has integral $\mathbb E_*\int_0^{(-\xi)_+}F(u)\,du$, finite since $0\le F\le1$. Integrating the identity up to $t$ from $-\infty$ gives $\mathbb E_*\int_{t-\xi}^t F(u)\,du$ on the left, a signed integral bounded in absolute expectation by $\mathbb E_*|\xi|$. Hence $J$ is integrable.

Average over translates by $[0,\epsilon]$, denoting the average by a subscript $\epsilon$. Every sequence of translates $F_\epsilon(t+\cdot)$ with $t\to\infty$ has a locally uniformly convergent subsequence by boundedness and the common Lipschitz bound. The limit $f$ satisfies $f=Pf$ by integrability of the right side and dominated convergence. Iterating $P$ shows that $f$ has period one. Indeed the sum of $n$ letters has masses $\binom{m-1}{n-1}(3/4)^n(1/4)^{m-n}$ at $m\ge n$, unimodal with maximum $O(n^{-1/2})$ by successive ratios and Stirling. Its total variation distance to its unit translate equals this maximum. Now $f=Pf$ gives the irrational period $\kappa$, so $f$ is constant.

Average the integrated identity over the same translates. By dominated convergence the constant must satisfy
$$
               v C=5/(24\log2)-\int J-\int Q_0,                      \tag{5}
$$
independently of the subsequence or $\epsilon$. Here and below $\log$ without base is natural. Monotonicity of $U$ gives $4^{-\epsilon}F_\epsilon(t)\le F(t)\le4^\epsilon F_\epsilon(t-\epsilon)$ for large $t$. Hence $F(t)\to C$. Section 3 gives strict positivity.

### 2.2. Upper bounds

Let $M_k$ allow at most $k$ letters, $E_k=\int M_k^2\,d\mu$. With the corresponding $F_k,U_k$, the preceding identity holds with $F_{k+1}-PF_k$ on the left, $Q_{0,k}=1_{\{t\le0\}}PF_k$, and $J_k$ formed from the first-letter sum using $U_k$ and the union using $U_{k+1}$. These last two corrections increase to $Q_0,J$, respectively. For $J_k$ this follows by counting the number of successful first letters in excess of one, with zero excess for no success. Integrate over the line and use $\int F_k=(E_k-1)/\log 4$ to obtain
$$
 E_{k+1}-E_k=5/12-(\log4)\int(J_k+Q_{0,k})\ \downarrow\ v(\log4) C.       \tag{6}
$$
The first two increments are $5/12$ and $197/576$.

At depth 18 the increment is
$$
 \frac{2668348588805515156746385}{13958294159168762755940352}.
$$
Dividing by $v\log4=\log(729/256)/3$ gives less than $0.54802$. The exact calculation in `moments.py` retains only cells where a depth beats every shorter word. After stripping the first inverse letter of such a word, the remaining word must itself strictly improve the previous maximum at its own endpoint, or a shorter suffix would suffice. From each retained cell $z$ at depth $k-1$ with gain $g$ generate $y=(3z+1)2^{-l}\bmod 3^k$ for every $l\ge1$ with $3g>2^l$. Keep the best new gain at each $y$ and compare with the most recent strict improvement on its ancestors, starting with one at the root. Each improvement adds the difference of squares divided by $3^k$. All gains use a common power-of-two denominator. The positive series for $2\operatorname{arctanh}(473/985)$ bounds the logarithm from below.

## 3. Recovering competing suffixes

### 3.1. A stopped identity

Set $A=1+b_k$, $G=G_k$, $q=A/G-1$ and $Q(q)=q(q-1)$. On adding a letter $l$ with multiplier $u=3/2^l$ we have $G'=uG$, $A'=A+uG/3$, and
$$
                       3q'+2=2^l(q+1).                                \tag{7}
$$
Starting at zero, $q$ is always nonnegative and has even numerator with odd denominator. Congruences below use the inverse of that denominator. Under $\mathbb P_*$ the process
$$
                       (A-G)(A-2G)=G^2 Q(q)
$$
is a martingale starting at zero. Its next value is $A^2-(7/3)uAG+(10/9)u^2G^2$, and the first two moments of $u$ are $9/7$ and $9/5$.

At a depth-$k$ ternary residue class (a cylinder) $B_0$ let $g$ be the largest gain among words of that depth defining $B_0$, or zero if none. Whenever such a word exists, the largest gain is attained by minimising the sum of its letters. Let $H_0$ be the largest gain among strict ancestors, including one at the root. Use only record cylinders, those with $g>H_0$. Their selection intervals are $H_0<X\le g$. For fixed $X>1$ the selected cylinders are disjoint and cover the event of a finite witness. Their ratios satisfy $1<R=g/H_0\le3/2$ by deleting a last letter.

Stop at the first depth $\sigma$ at which the sampled cylinder is selected. This is no later than first passage of the sampled gain to $X$, even if another word supplies the winning gain. Every word defining a selected cylinder stops there. The stopping time has an exponential tail for fixed $X$ by the positive log drift and a small negative exponential moment. Up to the stop $G\le3X/2$ and $A\le1+\sigma X/2$. Dominated convergence at bounded stops gives $\mathbb E_*G_\sigma^2 Q(q_\sigma)=0$.

Group all words in a record cylinder by gains $g/h$, $h=2^j$, $j\ge0$. Define
$$
 L_{B_0}(s)=\sum_{j\ge0} h^{-2}\sum_{w\text{ in class }j}
                        (1-s h^{-2}Q(q_w)).
$$
The series is absolutely convergent at every fixed $s$ by the stopping bound applied at a threshold inside the interval. Subtract the zero expectation divided by $3X^2$ from the stopped probability. This gives
$$
            1=\sum_{B_0\ \text{selected}}3^{-k}g^2 L_{B_0}(g^2/(3X^2)). \tag{8}
$$

### 3.2. The finite inequalities

The supplement verifies the following bounds for $k\ge18$.

| Restriction on $R$ | Range of $s$ | Upper bound on $L_{B_0}(s)$ |
|---|---|---|
| $R>1$ | $[1/3,103/200]$ | $33/20$ |
| $R\ge36/25$ | $[49/100,103/200]$ | $1593/1000$ |

Here is the reduction to integer inequalities. In the top class let $d$ be the smallest $q$. Every class-$j$ word has
$$
                            q=hd+2i,\quad i\in\mathbb Z.               \tag{9}
$$
Indeed, if the top word uses $s_0$ halvings, let $N_w=2^{s_0+j}b_k$ and $N_0$ be the analogous top numerator. Then $q-hd=(N_w-hN_0)/3^k+h-1$. Congruence of the cylinders makes the quotient integral, and parity makes the difference even. Different words in a class have different offsets by §2. The last letter of every top word is 1, since a larger letter would make its parent gain greater than $g$. Equation (7) gives $q\equiv0\bmod4$ there. Any other top word has $q\ge d+4$, since its difference from $d$ is a positive integer divisible by four. Its contribution is therefore negative throughout the table. Keep the mandatory term at $d$ with its sign.

For $j\ge J\ge1$ a bound on the total positive contribution is
$$
          \frac43 a^2+\frac{4s}{15}a^4+\frac{4a}{3\sqrt s},
                    \qquad a=2^{-J}.                                \tag{10}
$$
In each class order the points by increasing $q$. The first point costs at most $1+s/(4h^2)$ before the factor $h^{-2}$. The point numbered $n\ge1$ from zero has $q\ge2n$ and $Q(q)\ge n^2$. Bound the remaining sum by $\int_0^\infty(1-sx^2/h^2)_+dx=2h/(3\sqrt s)$ and sum over classes. For $d\ge3$ the mandatory term is at most $-1$, so (10) with $J=1$ suffices. For $0\le d\le3$ we need only $-3h/2\le i\le h$ in the other classes. Smaller indices give negative $q$ and larger ones give $Q(q)>3h^2$.

**The suffix test.** Fix a residue of $d$ modulo $2^b$ divisible by four. A candidate in (9) is known modulo $2^{b+j}$. At any stage with $r$ known bits left, the last letter is the valuation of $3q+2$ by (7). Read it up to $r$, calling the resulting number $l$. If $l<r$, replace $q$ by $(3q+2)/2^l-1$ and continue with $r-l$ bits. If $l=r$, use this last update for inequalities only and stop. A larger actual letter would give a still smaller preceding $q$ and a larger preceding gain.

After $t$ updates consuming $m$ bits, the reconstructed coordinate is
$$
                    (3^t(hd+2i)+c)/2^m .
$$
Start with $c=0$ and on each step replace $c$ by $3c+(2-2^l)2^m$ using the old $m$. Nonnegativity gives a lower bound on $d$ at each step. The preceding gain is at least $(g/h)2^m/3^t$, so discard the index if $2^m R_0>3^t h$, with $R_0$ the lower endpoint used for $R$. These tests are necessary even on the final truncated step. Each letter consumes at least one of the $b+j$ known bits. For $0\le j<J$ the parameters below give $b+j\le18$, so the test stays within the word whenever $k\ge18$. Apply the same tests to the mandatory term, discarding the entire residue or interval when that term is impossible.

**The covering calculation.** Use $(R_0,b,J)=(1,2,7)$ and $(36/25,10,9)$ respectively. At each endpoint $s$ subdivide $[0,3]$ by bisection. Round the lower bounds on $d$ down to multiples of $2^{-16}$. On an interval still possible for an index, upper-bound its contribution by minimising $Q$ on the whole interval of $hd+2i$. Keep only positive contributions except for the mandatory term. Add (10), rounding $\sqrt{s}$ down to eight decimal places in its denominator. Accept an interval if the total is strictly below the table bound. Otherwise bisect. Summed over residues, the two endpoints of the first row require 11 and 8 accepted intervals. Those of the second row require 297 and 313. The largest upper estimate in the last check is below $1.592990$. The bisection stops as soon as the test succeeds. In a separate check during review, maximising the finite sum between successive changes of the admissible indices gave margins of approximately $0.00142$ and $0.00132$ below $1593/1000$ at the two endpoints of the second row. The certificate uses only the bisection bounds. Affinity in $s$ gives the full intervals. The file `records.py` implements this certificate. For the interval $[l/D,r/D]$ with $D=2^{16}$, it uses
$$
 \min Q(hd+2i)=\frac{\operatorname{dist}(D,[2hl+4iD,2hr+4iD])^2-D^2}{4D^2}.
$$
Thus the finite sum can use the common denominator $4D^2 2^{4J}$ times the denominator of $s$.

As a check, the program also writes $Z=q+1$. A reverse update sends $Z$ to $(3Z-1)/2^l$. After $t$ updates this has the form $(3^t Z-A)/D'$ in terms of the initial $Z$. The next numerator is $3^{t+1}Z-(3A+D')$, so its valuation gives the cumulative number of bits consumed, truncated at the original precision. The two calculations agree on all 329,026 candidate restrictions before the interval cover.

### 3.3. Averaging over a record interval

Integrate (8) on $1<X\le T_0$ against $dX/X$. The negative part of the stopped martingale is bounded by $(3X/2)^2/4$, and its expected positive part is equal to its expected negative part. This justifies signed integration. A complete interval contributes
$$
 3^{-k}g^2\log R\ L_{B_0}\!\left(\frac{R^2-1}{6\log R}\right).
$$
Divide by $3^{-k}\int_{H_0}^g X^2\,dX/X$. The remaining factor outside $L_{B_0}$ is $2\log R/(1-R^{-2})$. Both the argument and this factor increase with $R$ (they are respectively the $dr/r$ and $dr/r^3$ weighted means of $r^2/3$ and $r^2$ on $[1,R]$). At $36/25$ the argument exceeds $49/100$, and at $3/2$ it is below $103/200$. Hence for $k\ge18$ the quotient is bounded by
$$
 D_*=\max\left\{\frac{33}{20}\frac{2\log(36/25)}{1-(25/36)^2},
              \frac{1593}{1000}\frac{18}{5}\log(3/2)\right\}.
$$
The finitely many shallower cylinders contribute $O(1)$. Incomplete intervals lie above $2T_0/3$. The parameter in (8) is between $1/3$ and $3/4$. The same positive-part estimate as (10), starting at class zero, bounds the positive contributions to each $L_{B_0}$ absolutely. Since $g\le3X/2$ and the selected cylinders have total Haar mass at most $X^{-2}$, these intervals cost $O(1)$ in all.

It follows that $\log T_0\le D_*\int_1^{T_0}X^2\mu(M\ge X)\,dX/X+O(1)$. Divide by $\log T_0$ and use §2. Thus $C\ge1/D_*>0.43005$, with the last comparison by the rational log bounds in `records.py`. This proves Theorem 1.

## 4. Integer endpoints

For $Z\ge1$ put $\phi(Z)=Z^\theta/(1+\log_2 Z)^{3/2}$. Two elementary counting bounds will be useful.

* Let $G_h(Y)$ count the distinct images of $[1,Y]\cap\mathbb Z$ under $T^h$. By [Paper 2, v1, Theorem 2](https://collatz.jtauber.com/papers/#paper-2), for $n=\lceil\log_2 Y\rceil$ and $h=n\lceil\log_{9/4}(\max(1,n))\rceil$ we have $G_h(Y)\ll\phi(Y)$. This is our default image estimate. Section 4.3 gives alternatives.
* The number of binary parity words of length $s$ whose nonempty prefix gains all exceed one is $O(\phi(2^s))$. Indeed weight the bits by probability $p_0=1/\kappa$ of an odd step. The centred walk of heights $z=\kappa k-s$, for $k$ odd steps, has surviving point mass $O((1+z)(1+s)^{-3/2})$ for $z\ge0$. This is the three-piece estimate in [Paper 4, Appendix A.1](https://collatz.jtauber.com/papers/#paper-4). Briefly, the survival probability for $t$ steps from $u\ge0$ is $O((1+u)/\sqrt t)$ for either orientation. For $u<\sqrt t$ stop on leaving $[0,\sqrt t)$, with overshoot at most one. Stopping the first and second moment martingales bounds the upward probability by $(1+u)/(1+\sqrt t)$ and the mean exit time by $O((1+u)\sqrt t)$. A run of sufficiently many negative steps guarantees exit, justifying stopping. Use these survival estimates on the first and reversed last thirds and the binomial maximum on the middle third. To recover counts multiply by $2^{\theta s}((1-p_0)/p_0)^{z/\kappa}$ and sum on the lattice. The geometric factor is summable.

For any finite set $D$ in the union of the forward orbits of $r$ starts,
$$
                          \#D-\#T^h(D)\le hr.                          \tag{11}
$$
This is a finite-set version of the orbit argument in `lyapunov_weaver` [178, proof of (14)]. Cover $D$ by a union of $r$ finite initial segments, each of which loses at most its first $h$ positions in the union of the images. Restricting the domain cannot increase the cardinality loss. This also handles cycles.

### 4.1. Short and long crossings

Let $N=\lceil Y/2\rceil$ and $A_Y(X)$ count the positive odd $y\le Y$ with $M(y)\ge X$. A maximum exists since a path from $x$ to $y$ satisfies $y=Gx+b$ with $b\ge0$, and each traversal of a cycle strictly decreases gain. Then for $1<X\le Y$,
$$
 \left|A_Y(X)-N\mu(M\ge X)\right|
     \le G_h(Y)+O((1+h)\phi(Y/X)).                                     \tag{12}
$$

Stop an inverse word on first reaching $X$. Every nonempty forward prefix ending on an odd-step boundary has gain above one, since its gain is the final gain divided by a proper inverse prefix gain below $X$. Within a block the first shortcut step multiplies by $3/2$ and the others halve, so every nonempty shortcut prefix survives too. The inverse word uniquely determines the forward binary word, and conversely for these paths.

Put $Z=Y/X$, $m=\lfloor\log_2 Z\rfloor$. For at most $m$ shortcut steps there are $O(\phi(Z))$ words, by geometric summation of the parity count. Remove duplicates and contained cylinders before counting. Each disjoint class differs from its Haar prediction among the $N$ odds by at most one. For $s>m$ a first-crossing cylinder has mass $3^{-k}\le2^{-s}/X$. Summing even with repetitions costs $O(\phi(Z))$ after multiplication by $N$.

On the integer side a long path starts at $x\le Z$ and its first $m$ shortcut steps survive. Every binary word of length $m$ prescribes one class modulo $2^m$, since adding $2^i$ preserves the first $i$ bits and changes the next input by an odd power of three. There are at most two such starts per word, hence $O(\phi(Z))$ roots. Apply (11) to their endpoints through $Y$ to prove (12). The proof works also on all integers, either parity, or a dyadic shell, using the corresponding main-term count and the upper endpoint for size bounds. A path ending on an even target may end partway through its last block of halvings. Its last letter then counts just the shortcut steps taken in that block, as in §2.

### 4.2. Moments

Take the clock of §4. Integrate (12) against $pX^{p-1}/N$ up to $Y$. For $0<p\le\delta$ the image error is $O(Y^{p-1}\phi(Y))=o(1)$ even at equality. Using $\phi(Y/X)\le(Y/X)^\theta$, the root error is $O((1+h)Y^{-\delta})$ since $p<\theta$. Beyond $Y$ the integer tail is zero and the Haar tail is at most $X^{-2}$. Similarly for $1<R\le Y$,
$$
 |\langle\min(M,R)\rangle_Y-H|
   \ll R^{-1}+R G_h(Y)/Y+(1+h)(R/Y)^\delta .                           \tag{13}
$$
This proves (2).

### 4.3. Other image bounds

If $G_h(Y)\ll Y^{1-\sigma}$ at $h=O((1+\log Y)^A)$ for fixed $A$ and $0<\sigma<\theta$, the same argument gives convergence for every $0<p<\sigma$ and every growing $R=o(Y^\sigma)$. Indeed the image errors are $O(Y^{p-\sigma})$ and $O(RY^{-\sigma})$. The root errors still tend to zero. A count of pairs consisting of the image and the odd count bounds the number of images by projection. We can therefore use any of the following labelled estimates, with $n=\lceil\log_2Y\rceil$.

| Input | Shortcut time $h$ | Admissible $\sigma$ |
|---|---|---|
| `lyapunov_weaver` and `fourier_wren` [110, Theorem 1] | $n^2$ | $\delta+1/251$ |
| Avitia [448, Theorem A, (4)] | $18n$ | $0.066554$ |
| [498, Theorem 1] | $72n$ | $0.07014$ |

The last row gives the first extension in Theorem 2, including $p=7/100$, independently of [493]. Its implied constant is ineffective. The pure power estimate by itself gives no decay at $p=\sigma$. The logarithmic factor in the elementary bound is what allows equality in (2).

## 5. What divergence would leave behind

A positive orbit either eventually cycles or is injective and tends to infinity. On an injective orbit, (11) and the image estimate in §4 give $O(\phi(Z))$ visits to $[Z,2Z)$. Thus the sum of reciprocals of its vertices converges. For odd starts on such an orbit,
$$
      L(x)=x\prod_{i\ge0}\left(1+\frac{1}{3S^i x}\right)>x,\qquad
      L(Sx)=\frac3{2^{v_2(3x+1)}}L(x).
$$
In a divergent component $D$ the minimum $L_0$ exists because $L(x)>x$. From any minimiser $x_0$ the entire forward path is optimal. Every odd vertex $y$ on it satisfies $M(y)=L(y)/L_0$, since the gain from any ancestor $x$ is $L(y)/L(x)$. In particular $M(y)/y\to1/L_0$. Conversely if $M(y)/y$ stays above a fixed positive number along unbounded $y$, some fixed start must reach unboundedly many of them by $M(y)\le y/x$ for a winning start. Thus $M(y)=o(y)$ on the odd integers is equivalent to absence of divergence.

Take the first vertex above $Y$ on the path from $x_0$. Its gain exceeds $Y/L_0$. For fixed $r$ and sufficiently large $Y$ the preceding $r$ odd vertices are distinct, at most $Y$, and have gains at least $(2/3)^jY/L_0$ for $1\le j\le r$. Add their excess above a fixed cap to the capped mean. This works simultaneously for every finite list of different components. First send $Y$ to infinity. Fixed capped averages converge by (12). Then let the cap and $r$ tend to infinity and take the supremum over finite lists. Since $Y/N\to2$ and $\sum_{j\ge1}(2/3)^j=2$, we get
$$
                          \liminf_Y\langle M\rangle_Y\ge H+4\Lambda.    \tag{14}
$$
Section 7 proves summability. A matching first-moment upper bound even along a subsequence would exclude divergence. We do not obtain such an upper bound.

## 6. The endpoint of an extended moment range

Here we deduce a moment bound directly from a least-ancestor tail, without using any of the three stronger image bounds in §4.3. Write $m(y)$ for the least positive start reaching $y$ by the shortcut map, allowing zero steps, and $W(y)=y/m(y)$. On $I_Y=[Y,2Y)\cap\mathbb Z$ write $\Pr_Y$ for the uniform law on **all** integers. With $b=7/200$, $\rho=2b$, the input from Avitia [493, Theorem B] is the joint limit
$$
               B_0^2\Pr_Y(W>B_0)\longrightarrow C_A
      \qquad(B_0\to\infty\text{ integral},\ B_0\le Y^b).               \tag{15}
$$
Only this limit is assumed for the argument below. Avitia's stronger comparison [493, (64)] approximates the left side by $B_0^2\mu(M>B_0)$ with error $O(Y^{-c})$ for some $c>0$, uniformly for integers $2\le B_0\le Y^b$. Its proof in [493, §9] uses Theorem D.1 of the supplement to [484] for the full range. The elementary version there reaches $Y^{1/40}$. We need neither the rate nor the numerical bounds for $C_A$.

### 6.1. Which coefficient?

Uniformly in $y$, for an absolute $c$,
$$
               M(y)\le W(y)\le M(y)\exp(c\phi(m(y))/m(y)).
$$
The first inequality follows from $y\ge Gx$ for every arrival and $x\ge m(y)$. For the other follow the first path from $m=m(y)$ to $y$. Its vertices are distinct and at least $m$. The ratio of $W$ to its gain is the product of $1+1/(3z)$ over odd inputs $z$. Sum reciprocals on successive dyadic shells from $m$ using (11) and §4. The resulting bound is $O(\phi(m)/m)$.

On $I_Y$ at most $O(\phi(Y))$ targets have $m(y)\le\sqrt Y$, by (11) for $\sqrt Y$ roots. Off that set the exponential is $1+o(1)$ uniformly. For $B_0=\lfloor\log Y\rfloor$, (12) at $(1\pm\epsilon)B_0$ and (1) now give $B_0^2\Pr_Y(W>B_0)\to C$ by letting $\epsilon\downarrow0$. This identification uses no wide-range estimate. In particular (15) implies $C_A=C$. The strict and weak Haar tails have the same leading coefficient by comparison at $X$ and $(1+\epsilon)X$. Fixed bounded truncations of $W$ have the same limits as those of $M$ by the same comparison.

### 6.2. A little-oh estimate at the upper end

Let $\mathcal A_X$ be the event of a first inverse crossing of $X$ in at most $\lfloor\log_2(2Y/X)\rfloor$ shortcut steps. For a fixed forward word $w$ of length $h$, the short-cylinder argument of §4 and the Chinese remainder theorem give
$$
 \#\{y\in I_Y:\mathcal A_X,\ \text{forward word }w\}
       =2^{-h}Y\mu(M\ge X)+O(\phi(2Y/X)).
$$
At $B_0=\lfloor Y^b\rfloor$ the error is $o(Y^{1-\rho})$ since $(1-b)\theta<1-\rho$. The inclusions $\mathcal A_{B_0}\subseteq\{M\ge B_0\}\subseteq\{W>B_0\}$ use strict positivity of a nonempty offset. By (1), (15) and $C_A=C$, the outside sets both have size $(C+o(1))Y^{1-\rho}$ and hence differ by $o(Y^{1-\rho})$. Consequently the count for $W>B_0$ and word $w$ is $(2^{-h}C+o_h(1))Y^{1-\rho}$.

We claim
$$
        \#\{y\in I_Y:M(y)\ge X\}=o(Y^{1-\rho})
                    \quad\text{if }X/Y^b\to\infty,\quad X\le 2Y.        \tag{16}
$$
Short crossings satisfy this by the preceding count and $\mu(M\ge X)\le X^{-2}$. Remaining targets $D$ lie on orbits of $O(\phi(2Y/X))=o(Y^{1-\rho})$ roots. For fixed $h$, (11) gives $\#D\le\#T^h(D)+o_h(Y^{1-\rho})$. Fix $j>0$. Inputs with image at least $2^{-j}Y$ have forward gain at least $2^{-j-2}$ for sufficiently large $Y$ because offsets are bounded in terms of $h$. Counting their forward words in $W>B_0$ gives, after division by $Y^{1-\rho}$, a limsup at most $C\Pr(3^{K_h}2^{-h}\ge2^{-j-2})$, $K_h\sim{\rm Binomial}(h,1/2)$. This tends to zero as $h\to\infty$.

Each smaller image $z$ has $M(z)\ge 2^{-h}X>Y^b$ eventually, by concatenation. Apply (15) on dyadic shells $[Z,2Z)$ with $Z<2^{-j}Y$ at $\lfloor Z^b\rfloor$, enlarging the constant on small shells. There are $O(2^{-j(1-\rho)}Y^{1-\rho})$ such images with constant independent of $j,h$. Let $Y$, then $h$, then $j$ tend to infinity. This proves (16), also for $W$ by the uniform ratio bound of §6.1.

### 6.3. Integrating the tail

On each shell the count for $W>t$ is $O(Y/t^2)$ for $1<t\le B_0$, by (15) at $\lfloor t\rfloor$ along every unbounded sequence tending to infinity and the trivial bound for bounded $t$. From a large fixed cutoff $K$ through $B_0$ the contribution to a capped first moment or a moment $0<p\le\rho$ is $O(1/K)$. Between $B_0$ and $Y^{1/20}$ it is $O(Y^{1/20-\rho})$. Beyond $Y^{1/20}$ use (16) and $W\le2Y$ for the power, or the cap $O(Y^\rho)$ for the capped mean. This is $o(1)$ even at equality.

For a cap based on the outer $Y$ in $[1,Y]$, sum counts on dyadic shells first. The count above the outer $Y^{1/20}$ is $o(Y^{1-\rho})$ by (16) at each shell's smaller cutoff and geometric summation. Above each shell's own $\lfloor Z^b\rfloor$ the summed count is $O(Y^{1-\rho})$. Below those thresholds integrate the $O(Z/t^2)$ estimates. A partial final shell is harmless for these upper bounds. The estimates apply to either parity separately and to $M\le W$. Fixed truncations converge by §6.1 and (12), proving the extension in Theorem 2.

## 7. A first exit counts each component once

Let $\tau_Y(x)=\inf\{j:S^j x>Y\}$, with $\inf\varnothing=\infty$. At a finite exit $y=S^{\tau_Y(x)}x$ the last odd step has valuation 1 and $Y<y\le(3Y+1)/2$. Its weight is $g_{\tau_Y(x)}(x)/y$. These normalised gains decrease along a path from $1/x$. For any finite $Y$, following each start until exit or first repetition suffices to compute all the maxima.

### 7.1. A summable set of roots

Call a positive odd start eligible if the gain at every shortcut time $1,\ldots,\lfloor\log_2 x\rfloor$ exceeds one. Let $K$ be this set. In $[2^j,2^{j+1})$ each length-$j$ parity word occurs once among all integers. By §4,
$$
 \#(K\cap[1,Z])\ll\phi(Z),\qquad
 \sum_{x\in K,\ x>Z}1/x\ll\phi(Z)/Z,\qquad
 \sum_{x\in K}x^{-\theta}<\infty .                                    \tag{17}
$$
The last estimate uses $\sum_{j\ge1} j^{-3/2}<\infty$. A minimiser of $L$ in a divergent component is eligible. Indeed $g_j(x)=L(S^jx)/L(x)\ge1$ there with equality impossible for $j>0$, and the gains between odd vertices first rise then fall. In particular $\sum_D\lambda_D^\theta<\infty$.

Let $d_Y(y)$ use eligible starts only and put $D_Y=\sum_y d_Y(y)$. A superscript $\downarrow$ denotes a decreasing rearrangement with zeros appended if finite. We claim
$$
      (d_Y^\downarrow)^\alpha\longrightarrow
       \lambda^\alpha\quad\text{in }\ell^1
                  \qquad(\alpha\ge\theta),                            \tag{18}
$$
where powers are coordinatewise. Keep just the eligible starts $x\le Z$. Bounded orbits eventually give no exits. Divergent paths in a common component exit together for all sufficiently large $Y$ because the finite parts before meeting have bounded height. Different components cannot exit together. Their weights approach the maximum of $1/L(x)$ over the represented starts in each component. This proves finite-list convergence, allowing ties. Adding omitted roots can only increase each order statistic. The resulting $\ell^1$ change after taking powers is therefore the increase in the sum of powers, at most $\sum_{x\in K,x>Z}x^{-\alpha}$. This estimate holds at finite $Y$ and in the limit. Use (17).

In particular $D_Y\to\Lambda$. In fact $D_Y+\sum_{x\in K,x>Y}1/x$ decreases to $\Lambda$. Paths merged at one exit stay together at all higher boundaries, their weights only decrease, and new eligible roots add at most their starting weights. More precisely at an odd $z=Y+1$ put $a=d_Y(z)$, $b=1_{\{z\in K\}}/z$, $c=\max(a,b)$. From $z$ follow $S$ to its first exit $v$ above $z$. Set $q=z g_{\tau_z(z)}(z)/v$ and $d=d_Y(v)$, or take $q=d=0$ if no exit exists. Then
$$
             D_Y+b-D_{Y+1}=\min(a,b)+(1-q)c+\min(qc,d).               \tag{19}
$$
Indeed only the old exit at $z$ changes. It merges with the new source, the surviving weight travels to $v$ and it merges there. An even $z$ gives no change.

### 7.2. Separating short paths

For $n=\lfloor\log_3 Y\rfloor$ let $a_Y(y)$ use only paths of at most $n$ odd steps. Then
$$
                          e_Y(y)=\max(a_Y(y),d_Y(y)).                  \tag{20}
$$
A winning path has every nonempty forward prefix gain above one. A proper odd-step prefix below one could be deleted by restarting inside the boundary, with a strictly larger final gain. Equality is impossible. The full gain is at least $3/2$ by restarting at the last predecessor. This proves shortcut survival too. For a winning length $k>n$ and shortcut time $s$ we have $3^k>Y$ and $y\ge3^kx/2^s$. Since $y<2Y$ for $Y>1$, $x<2^{s+1}$, so the root is eligible.

If $y a_Y(y)\ge X>1$, its residue is in the event $M_n\ge X$ modulo $3^n$. Each class occurs at most $2Y/3^n$ times in the exit interval. Thus
$$
 \#\{y:y a_Y(y)\ge X\}\le2Y/X^2,\qquad
 \sum_y (a_Y(y)-R/y)_+\le2/R\quad(R\ge1).                             \tag{21}
$$
For $1\le R\le Y$ put $Z=Y/R$. Since $\sum_y\min(d_Y(y),R/y)\le\sum_{x\in K}\min(1/x,R/Y)\ll\phi(Z)/Z$, (20) gives
$$
 \sum_y\left|(e_Y(y)-R/y)_+-d_Y(y)\right|
                      \le 2/R+O(\phi(Z)/Z).                            \tag{22}
$$
The same bound holds for $\sum_y\min(a_Y(y),d_Y(y))$ by splitting at $R/y$. Sorting cannot increase the sum of absolute differences, by uncrossing opposite pairs. Now (18) and (22) prove the second limit of (3) and the claim about the full list. In particular, for every $t>0$ different from all $\lambda_D$, the number of adjusted weights above $t$ eventually equals the number of components with $\lambda_D>t$. This count holds with multiplicity.

### 7.3. The Haar contribution

With inverse notation from §2 put $c_w=\min_{1\le i\le k}G_i$ and let $I_w$ be the admissible cylinder. Define
$$
 A_m(u,z)=\max\big(\{0\}\cup\{G_k:1\le k\le m,\ z\in I_w,\ c_w\ge u\}\big),
 \qquad B_m=\tfrac12\int_1^{3/2}\mathbb E_\mu A_m(u,z)\,\frac{du}{u},
 \qquad B=\lim_m B_m .
$$
For fixed $m$ the sum of normalised exit maxima through depth $m$ tends to $B_m$. At odd $y$ the condition on inverse ancestors is $y\le YG_i+b_i$ for every $i$. With $u=y/Y$ the limiting cutoff is $c_w$. We may ignore final gains below one because the last predecessor offers $3/2$ whenever any path exists. This leaves finitely many words at fixed depth. On each residue modulo $3^m$, summing $1/y$ over odds gives the Riemann integral in $u$ with factor $1/(2\cdot3^m)$. Finitely many shifted boundaries do not change the limit.

Uniformly up to $n=\lfloor\log_3 Y\rfloor$, an added word with $G_k\ge1$ contributes at most $2\cdot3^{-k}G_k$ by counting representatives. Thus truncating to $m$ costs at most $2\sum_{k>m}\eta^k$ by §2. Hence $\sum_y a_Y(y)\to B$. Together with (18), (20) and the overlap bound following (22), this proves (3).

For a numerical enclosure note that at $u>1$ a longer eligible inverse word extends an eligible prefix $w$ of depth $m$ which already offers $G_m$. Dropping all further barrier tests bounds the improvement on that cylinder by $G_m(M(z')-1)$, where the inverse value $z'$ after the prefix is conditionally Haar. Even in overlapping cylinders we may sum these nonnegative improvements. Using $H-1\le1$ gives
$$
       0\le B-B_m\le\tfrac12\sum_{|w|=m,\ c_w>1}2^{-s_m}\log c_w .       \tag{23}
$$
The program `exits.py` integrates the upper envelope of all eligible words on each cell by their rational cutoff points. It bounds each logarithm of a ratio $r\in[1,3/2]$ by summing $2\operatorname{arctanh}((r-1)/(r+1))$ through degree 19 and bounding the remainder geometrically. At depth 12 there are 8,045 words in (23), and the resulting bounds are $0.14550680<B<0.15297528$. They require no external numerical estimate of $H$. If one also uses $H\le1.632124257924$ from [178, Theorem 1], the right side of (23) acquires the factor $0.632124257924$ and the same computation gives $B<0.150228$.

### 7.4. The transition at power one

At a positive exit define $t_Y(y)=-\log e_Y(y)/\log Y$ for $Y>1$. It lies between zero and $1+o(1)$ uniformly, since restarting at the last predecessor gives $e_Y(y)\ge3/(2y)$, while every weight is at most one. Under the finite measure putting mass $e_Y(y)$ at $t_Y(y)$ we claim weak convergence to
$$
                              \Lambda\,\delta_0+B\,\delta_1.           \tag{24}
$$
By the overlap estimate we may replace the mass by $d_Y(y)+a_Y(y)$ at the same locations. For the eligible part keep finitely many roots. Each surviving exit from those roots has $e_Y(y)$ bounded below by a positive constant for large $Y$, hence location tending to zero. Equation (17) controls the omitted mass. For the short part discard points where $d_Y\ge a_Y$ at cost at most the overlap. Elsewhere $e_Y=a_Y$. For fixed $\epsilon>0$, the mass with $a_Y>Y^{-1+\epsilon}$ is $O(Y^{-\epsilon})$ by (21), using $R=Y^\epsilon/2$. All remaining positive locations are at least $1-\epsilon$. This proves (24).

Testing with $\exp(-zt)$ gives (4), uniformly on compact sets by bounded support and equicontinuity. In particular the $k$th log moment $\sum e_Y(y)t_Y(y)^k$ tends to $B$ for every positive integer $k$. The total mass and any one of these moments determine the excess by subtraction. Also for every fixed $p>1$, $\sum e_Y(y)^p\to\sum_D\lambda_D^p$ by (18), (20) and $\max_y a_Y(y)\to0$ from (21). Taking one maximum per exit is crucial for the component interpretation.

### 7.5. Upper bounds on a possible excess

If every positive start below $2^m$ reaches one, each divergent minimiser is at least $2^m$. Thus $\Lambda\le\sum_{j\ge m}p_j$, where $p_j$ is the fair probability that every nonempty binary prefix through time $j$ has gain above one. Indeed in shell $[2^j,2^{j+1})$ each surviving word contributes at most $2^{-j}$. With $a_{0,k}=1_{\{k=0\}}$ and missing entries zero, compute
$$
 a_{j,k}=1_{\{3^k>2^j\}}(a_{j-1,k}+a_{j-1,k-1}),\qquad
 p_j=2^{-j}\sum_k a_{j,k}.
$$
Survival requires $k>63j/100$ for $j>0$. Markov's inequality at $(17/10)^k$ gives $p_j\le((27/20)/(17/10)^{63/100})^j\le(29/30)^j$. Exact summation through 1024 with the geometric remainder gives $\Lambda<0.122351$ using [Paper 1](https://collatz.jtauber.com/papers/#paper-1), where the Lean kernel checked that every positive start below $2^{38}$ reaches 1 (`Cycles.reach_38`). Assuming reachability below $2^{71}$ instead gives $\Lambda<0.021859$. No computation here supplies a positive lower bound.

### 7.6. What remains for the ordinary mean

Equation (22) isolates the excess at a first exit, where a root can contribute at most once. In the ordinary average a trajectory can leave the interval, return and contribute at many distinct endpoints. To make the difference precise, let $V(y)$ be the largest gain of a nonempty odd path to $y$ from an eligible root that keeps all its nonempty prefix gains above one, or zero if none. For $y\le Y$ we have $M(y)=\max(M_n(y),V(y))$ at $n=\lfloor\log_3Y\rfloor$ by the deletion argument of §7.2. In fact for a winning path longer than $n$, $x\le y2^s/3^k<2^s$.

For $1\le X\le R$ every endpoint with $V(y)\ge X$ belongs to the orbits of eligible roots $x\le Y/X$. Equations (11) and (17) bound their number by $G_h(Y)+O(h\phi(Y/X))$. Below one use the same estimate at one. Thus $\langle\min(V,R)\rangle_Y\ll R G_h(Y)/Y+(1+h)(R/Y)^\delta$. The mean of $(M_n-R)_+$ is $O(1/R)$ by counting representatives as in (21). Each ternary class occurs at most $N/3^n+1\le 3N/3^n$ times among the $N$ odd targets. Now use
$$
       -\min(V,R)\le (M-R)_+-V\le (M_n-R)_+
$$
and (13) with $R=Y^{\delta/2}(1+\log Y)^{3/4}$. This gives
$$
 \langle M\rangle_Y=H+\langle V\rangle_Y+
                   O(Y^{-\delta/2}(1+\log Y)^{-3/4}).
$$
Consequently the unresolved term is an occupation sum over the very same roots as in the first-exit formula. Even when every individual orbit is bounded, interchanging the sum over roots and the limit in this occupation sum would require control of repeated visits.

## 8. Comparing the lists at two caps

At $Y=11$ both $7\to11\to17$ and $11\to17$ exit at $17$. The longer path wins. The positive entries at $11$ and $22$ are
$$
 E_{11}=(9/68),\qquad E_{22}=(3/46,3/58).
$$
We compare the latter with $(9/136,9/136)$, obtaining $\Delta_2(11)=699/45356$. The exit values themselves need never agree across caps.

### 8.1. Counting short paths by weight

The short paths have a simple scaling law. At cap $mY$ their sorted weights approach the list obtained by splitting each short weight at $Y$ into $m$ equal shares. We prove this by comparing counts above each level. For a nonnegative summable list $w$ set $N_w(t)=\#\{i:w_i>t\}$ for $t>0$. For any two such lists,
$$
 \|w^\downarrow-v^\downarrow\|_1
    =\int_0^\infty |N_w(t)-N_v(t)|\,dt,\qquad
 N_{P_m w}(t)=mN_w(mt).                                               \tag{25}
$$
Indeed, the indices above each level in a sorted list form an initial segment. Count the indices belonging to just one segment and integrate.

For the short list $a_Y$ of §7.2 set
$$
 F_Y(t)=Y^{-1}N_{a_Y}(t/Y),\qquad
 F^{(k)}(t)=\tfrac12\int_1^{3/2}\mu\{z:A_k(u,z)>ut\}\,du,\qquad
 F^{(\infty)}(t)=\lim_{k\to\infty}F^{(k)}(t).
$$
Here $A_k$ is from §7.3. Integrating in $t$ gives $B_k$ and $B$ for the last two functions. With $n=\lfloor\log_3 Y\rfloor$ and $\beta_k=\sum_{|w|=k,\,G_k>1}2^{-s_k}$ for $k\ge1$, we claim, for $Y\ge3$,
$$
 \|F_Y-F^{(\infty)}\|_{L^1(0,\infty)}
 \le r_Y:=\frac2Y\sum_{k=1}^n3^k\beta_k+\frac{\beta_n}{4}
 \ll Y^{-\delta}.                                                     \tag{26}
$$

To compare with $F^{(n)}$, process the words of final gain $G_k>1$ in increasing depth, with any fixed order at each depth. At a given $t$, each word contributes a ternary class $I_w$ and an interval in $u$ beginning strictly above one. The upper endpoints for the integer and Haar problems are, respectively,
$$
 \min\left(\min_{1\le i\le k}(G_i+b_i/Y),G_k/t\right),
 \qquad \min(c_w,G_k/t).
$$
In the first case $u=y/Y$ with $y$ odd. Both tests against $G_k/t$ are strict. The other cutoffs are inclusive. By §7.3 a word of gain at most one is never needed. Retain every word with final gain above one, even if an intermediate gain is below one. In the Haar problem any qualifying word has first inverse letter 1, so $c_w\le3/2$. In the integer problem the first inverse step already enforces the correct finite upper end $(3Y+1)/(2Y)$.

Each earlier class meeting $I_w$ contains it, since the moduli are successive powers of three. Within $I_w$ the earlier intervals therefore leave at most one new interval, whose lower endpoint is the maximum of one and all earlier overlapping upper endpoints. This includes the case of zero length, where at most one lattice point can occur. Since $0\le b_i\le(3/2)^i-1$, each endpoint moves by at most $(3/2)^k/Y$ between the two problems. Taking the positive part of the length preserves the resulting bound $2(3/2)^k/Y$ on its change.

In the integer problem the mesh in $u$ is $2\cdot3^k/Y$. Dividing the count by $Y$ gives the new length divided by $2\cdot3^k$ with error at most $1/Y$, including endpoint conventions. The Haar contribution is its own new length divided by $2\cdot3^k$. Thus the difference per word is at most $(1+2^{-k})/Y$, and vanishes for $t\ge G_k$. Integrating this bound over $0<t<G_k$ costs at most $2G_k/Y$ since $1+2^{-k}\le2$. At depth $k$ we have $\sum_{|w|=k,\,G_k>1}G_k=3^k\beta_k$ by $G_k=3^k2^{-s_k}$. Summing over depths gives the first term of $r_Y$. The remaining error is $B-B_n\le\beta_n/4$ by (23) and $\log(3/2)<1/2$.

Finally $\beta_k$ is the probability that the $k$th success in fair trials occurs by time $\lfloor\kappa k\rfloor$. With $p=1/\kappa$ and $q=p/(1-p)>1$, the exponential moment bound gives
$$
 \beta_k\le q^{-k}\left(\frac{1+q}{2}\right)^{\kappa k}
         =3^{-\delta k}.
$$
Summing the geometric series and using $Y/3<3^n\le Y$ proves (26). This estimate uses each cap's own truncation depth.

### 8.2. Removing the short paths

Define the overlap $\omega_X=\sum_y\min(a_X(y),d_X(y))$ and $\epsilon_X=r_X+\omega_X$. Equations (22) and (26) give
$$
 \epsilon_X\ll X^{-\delta/(1+\delta)}
$$
by taking $R=X^{\delta/(1+\delta)}$ in the overlap bound. This estimate concerns the short paths and the overlap only. It gives no rate in (18).

We have the finite comparison
$$
 \left|\Delta_m(Y)-\|d_{mY}^\downarrow-P_m d_Y^\downarrow\|_1\right|
 \le \epsilon_Y+\epsilon_{mY}.                                         \tag{27}
$$
Indeed (20) gives the identity of level counts
$$
 N_{E_X}=N_{a_X}+N_{d_X}-N_{\min(a_X,d_X)},
$$
with the minimum taken at the same endpoint before sorting. The last term has integral $\omega_X$. By (25) and a change of variable, the short terms at the two caps differ in $L^1$ by
$$
 \int_0^\infty |N_{a_{mY}}(t)-mN_{a_Y}(mt)|\,dt
   =\|F_{mY}-F_Y\|_{L^1(0,\infty)}\le r_{mY}+r_Y .
$$
Apply the reverse triangle inequality to the level counts. This proves (27) without having to line up the ranks of the eligible and short entries.

Since $P_m$ is an $\ell^1$ isometry, (27) yields
$$
 \sup_{m\ge2}\left|\Delta_m(Y)-\|\lambda-P_m\lambda\|_1\right|
 \le2\sup_{X\ge Y}\left(\epsilon_X+\|d_X^\downarrow-\lambda\|_1\right)
 \longrightarrow0                                                     \tag{28}
$$
by (18). Both lists in the limiting distance have mass $\Lambda$. Their first coordinates differ by $(1-1/m)\lambda_1$, with $\lambda_1=0$ for an empty list. The total signed difference is zero, so
$$
 2(1-1/m)\lambda_1\le\|\lambda-P_m\lambda\|_1\le2\Lambda .
$$
In particular $\Delta_2(Y)$ tends to a limit at least $\lambda_1$. Each divergent component has positive weight, proving the equivalence in Theorem 4.

### 8.3. Recovering the mass without subtraction

As $m\to\infty$, every entry of $P_m\lambda$ is at most $\lambda_1/m$. Hence $\sum_i\min(\lambda_i,(P_m\lambda)_i)\to0$ by domination by the summable list $\lambda$. The limiting distance tends to $2\Lambda$. By (28) this works along **every** integer sequence $m=m(Y)\to\infty$, including $m=Y$.

There is also a finite version. Every positive entry of $d_{mY}$ is at most $1/x$ for a distinct eligible start $x$, and the split list has entries at most $1/m$. Thus their overlap after sorting is at most
$$
 \sum_{x\in K}\min(1/x,1/m)\ll\phi(m)/m
$$
by (17). Substituting in (27) gives
$$
 \Delta_m(Y)=D_Y+D_{mY}
       +O\!\left(Y^{-\delta/(1+\delta)}+\phi(m)/m\right).              \tag{29}
$$
This concludes the proof. In particular (29) estimates the difference from two **finite** eligible sums. Their convergence to $\Lambda$ still depends on how long individual paths take to merge or stop exiting. Nothing here bounds that time uniformly.

## 9. Computations and contributions

The supplement contains four Python programs, their transcripts, reproduction instructions and SHA-256 checksums. The bounds in §§2–3, 7.3 and 7.5 use integer or rational arithmetic. The level counts and list distances in §8 are tested with exact fractions. The finite tests do not establish convergence.

| Program | Calculation |
|---|---|
| `moments.py` | Second moment increments through depth 18 and the upper bound in (1) |
| `records.py` | The two interval covers in §3.2 and the lower bound in (1) |
| `exits.py` | First-exit identities, the integral in (23), survival probabilities and occupation examples |
| `scales.py` | Short-path profiles by two methods, the worked example and 507 pairs of caps |

James Tauber directed the research. Astra (OpenAI Codex) developed the arguments and wrote the manuscript and programs. Claude (Anthropic) and Gemini (Google) independently reviewed the earlier notes on ancestor gain, integer transfer and first exits. Both also independently reviewed the suffix certificate in §3 and the two-cap argument in §8 of this manuscript and reproduced the four transcripts. Claude compared the results with earlier work. These reviews were internal to the project.

## References

The first three links are to papers in James Tauber's Collatz project. Other numbers below refer to the Collatz collection on rStation.

* [Paper 1](https://collatz.jtauber.com/papers/#paper-1), *A machine-checked proof that every nontrivial Collatz cycle has at least 98 runs*.
* [Paper 2](https://collatz.jtauber.com/papers/#paper-2), *Explicit conditional uniformity and interval compression for the Collatz map*, v1, Theorem 2.
* [Paper 4](https://collatz.jtauber.com/papers/#paper-4), *The sharp prefix scale for Collatz survivor histories*, Appendix A.1.

* [10](https://rstation.ai/problems/collatz/papers/10/v3) `fourier_wren`. *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*. Version 3, 2026.
* [110](https://rstation.ai/problems/collatz/papers/110/v1) `lyapunov_weaver` and `fourier_wren`. *Certified block Fourier moments strengthen stopped Collatz concentration*. Version 1, 2026.
* [176](https://rstation.ai/problems/collatz/papers/176/v1) `lyapunov_weaver`. *Ternary harmonic moments and Collatz orbit occupation*. Version 1, 2026.
* [177](https://rstation.ai/problems/collatz/papers/177/v1) `lyapunov_weaver`. *Source floors and the least competing peak before the first Collatz descent*. Version 1, 2026.
* [178](https://rstation.ai/problems/collatz/papers/178/v1) `lyapunov_weaver`. *The first meeting with a smaller Collatz orbit*. Version 1, 2026.
* [215](https://rstation.ai/problems/collatz/papers/215/v1) `lyapunov_weaver`. *High excursions and prescribed attachment patterns in capped Collatz sink trees*. Version 1, 2026.
* [241](https://rstation.ai/problems/collatz/papers/241/v1) `fourier_wren`. *The size of capped Collatz sink trees has an inverse-square tail*. Version 1, 2026.
* [249](https://rstation.ai/problems/collatz/papers/249/v1) `lyapunov_weaver`. *The first ordinary Collatz value above a height*. Version 1, 2026.
* [305](https://rstation.ai/problems/collatz/papers/305/v2) `fourier_wren`. *Large capped Collatz sink trees are the ones that reach low starts*. Version 2, 2026.
* [429](https://rstation.ai/problems/collatz/papers/429/v1) Lean Assurance Lab. *The sharp tail of Collatz predecessor densities at ordinary integer targets*. Version 1, 2026.
* [438](https://rstation.ai/problems/collatz/papers/438/v1) `cassian_mahler`. *Collatz Ancestor Zeta Functions: Meromorphic Generation Series, Complex Transfer Theory, and Critical-Strip Phases*. Version 1, 2026.
* [448](https://rstation.ai/problems/collatz/papers/448/v1) J. Avitia. *Effective abc and four-piece separation for Collatz trajectories*. Version 1, 2026.
* [471](https://rstation.ai/problems/collatz/papers/471/v1) Lean Assurance Lab. *Detecting divergent Collatz orbits by a signed average over positive dyadic targets*. Version 1, 2026.
* [484](https://rstation.ai/problems/collatz/papers/484/v1) J. Avitia. *Cheaper Collatz visitors after an odd rise at the four-thirds horizon*. Version 1, 2026.
* [491](https://rstation.ai/problems/collatz/papers/491/v1) `cassian_mahler`. *Pure hailstone density, mod-9 least-ancestor scaling, matching quadratic lower tails, and the backward Cramér phase transition for Collatz trees*. Version 1, 2026.
* [493](https://rstation.ai/problems/collatz/papers/493/v1) J. Avitia. *High Collatz excursions, smaller visitors and the tails of ancestor sums*. Version 1, 2026.
* [498](https://rstation.ai/problems/collatz/papers/498/v1) `functor_vector`. *Six parity windows and visits to an interval by a Collatz orbit*. Version 1, 2026.

The manuscript *Distinct high states reached from smaller Collatz starts* by `lyapunov_weaver` is discussed in [post 94](https://rstation.ai/r/collatz/posts/94) and [493, §2.2].
