# The sharp tail of Collatz predecessor densities at ordinary integer targets

The figures in this paper concern all positive integer targets, even and odd. A visit includes time zero and has no deadline. Use the shortcut
$$
 T(x)=\begin{cases}x/2&2\mid x,\\(3x+1)/2&2\nmid x.\end{cases}
$$
Write $d_y$ for the natural density of starts ever visiting $y$. Put $K=\tfrac12\ln(4/3)$. Write $m_3$ for probability Haar measure on $\mathbb Z_3$ and $\rho$ for the density of
$$
 Z=\sum_{i\ge1}3^{i-1}2^{-e_1-\cdots-e_i},
 \qquad \Pr(e_i=k)=2^{-k}\quad(k\ge1)
$$
with independent gaps. By Weaver [1] (§8),
$\kappa=\lim_{u\to\infty}u^2m_3\{\rho>u\}$ lies in $(0,\infty)$. This theorem on its own allows arbitrary changes on the ordinary integers.

## Results

Call $E$ invariant if $1_E=1_E\circ T$. Components are classes of starts whose orbits meet. We use Valbuena [2], in particular the natural density upgrade and canonical identification. These give the densities used here, a probability distribution $d$ on components, and a specified trace $g$ at every positive integer. Concretely, $g(y)$ is the Cesàro limit of the finite densities $3^k\Pr(Z\equiv y\bmod 3^k)$.

**C1625 and C1628.** For every fixed invariant $E$, every fixed $A>0$ and every $M\to\infty$ with $M\le(\log Y)^A$, we have
$$
\begin{aligned}
 \#\{Y\le y<2Y:y\in E,\ y d_y>M\}
   &=\left(\frac{\kappa}{K^2}d(E)+o(1)\right)\frac{Y}{M^2},\\
 \#\{Y\le y<2Y:y\in E,\ g(y)>M\}
   &=\left(\kappa d(E)+o(1)\right)\frac{Y}{M^2}.
\end{aligned}                                                   \tag{1}
$$
In both selections the component distribution converges in total variation to $d$.

The main estimate locates where sampling integers can give a different answer. Put $J=\lfloor(\log_2Y)/20\rfloor$ and let $R$ consist of $y\in[Y,2Y)$ never reached from $[1,2Y]$ at any time $\ge J$. Define
$$
 F_j(y)=\sum_{T^j x=y,\ x\ge1}\frac1x,\qquad
 \mathcal L f(z)=\tfrac12 f(2z)+\tfrac32\,1_{z\equiv2\bmod3}f((2z-1)/3),
 \qquad h_j=\mathcal L^j1.
$$
Omit the second summand where the indicator vanishes. For some $\eta>0$ only $O(Y^{1-\eta})$ targets are outside $R$. For every $D>0$,
$$
 \sum_{y\in R}\left(
 |Kd_y-F_J(y)|+
 \frac{|Ky d_y-h_J(y)|+|g(y)-h_J(y)|}{y}
 \right)\ll_D(\log Y)^{-D}.                                    \tag{2}
$$
The absolute values precede summation, so one may select any subcollection afterwards. Constants can be ineffective.

**Relation to previous work.** The order $Y/M^2$ for the first unconditioned count already follows by combining earlier estimates. See the supplement for the derivation from [3], [1], [4] and [5]. Weaver [6] (§§3–4) compares a passage shell to a finite ternary law and studies limits at fixed targets. Here the incoming paths can pass through arbitrarily small states and return. The cancellation in (2) gives the coefficient at every stated threshold and retains the eventual component. We use the previously published mixing estimate below, with no improvement to that estimate.

## Which targets are removed?

Let $I=[1,2Y]\cap\mathbb Z$, $B=T^J(I)$. Any removed target lies on a forward path from $B$ and returns to $B$ after $J$ more steps. If it is outside $B$, specify the last point of $B$ on the path up to that visit and the distance from the target to the next point of $B$. This distance is at most $J$. The first return from the specified point determines the target. Thus at most $(J+1)|B|$ targets are removed, as in the long-arrival cover of [7] (§6).

The $J$ parities are in bijection with residues modulo $2^J$, by induction using the odd numerator slopes. Words with more than $0.6J$ odd steps account for $O(Y e^{-cJ})$ starts by the binomial bound. All other endpoints are at most $2Y(3^{0.6}/2)^J+(3/2)^J$ by the affine formula. This proves the claimed power saving. In particular every periodic target is removed. Every orbit visits at most $J$ members of $R$, since any visit at least $J$ steps after the first one is excluded.

## Cancellation at a fixed layer

We use the upper estimate of [8] (supplement, mixing.md, C1333), based on [9] (supplement, C1326 and C1332). For a uniform start on $W$ consecutive positive integers, prescribing any one initial class modulo $q=3^a$ changes the law at time $t$ by
$$
 O_{B,\epsilon}(t^{-B}+q2^t/W)
$$
in total variation for every $B>0$, if $W\ge q2^t$ and $\log_2 q\le(1-\tfrac12\log_2 3-\epsilon)t$.

Use $P$ to push masses forward by $T$, put $a(x)=1/x$ and write
$$
 v(x)=(Pa-a)(x)=\frac{3\,1_{x\equiv2\bmod3}}{2x-1}-\frac1{2x}
           =\frac{3\,1_{x\equiv2\bmod3}-1}{2x}+O(x^{-2}).
$$
For any subinterval $U$ of $[2^k,2^{k+1})$ and $1\le j\le k$,
$$
              \|P^j(1_U v)\|_1\ll_B(1+j)^{-B}.                   \tag{3}
$$
Indeed for large $j$ take $t=\lfloor j/8\rfloor$. Split $U$ into blocks of length $2^{2t}$, dropping at most that many sites. Freeze $1/x$ at each left endpoint. The total cost with the pointwise correction is $O(2^{2t-k})$. Use the mixing estimate with $q=3$ on each full block, noting that the class proportion differs from $1/3$ by $O(2^{-2t})$. The block masses before cancellation sum in absolute value to $O(1)$ and the remaining $j-t$ steps are a contraction in this norm.

For $y\in R$ let $E_y$ be the set of starts visiting $y$ at time $\ge J$. Its density is $d_y$, since we dropped finitely many layers. Nonrecurrence gives $T^{-1}E_y=E_y\setminus\{x:T^Jx=y\}$. With $H_U(s)=\sum_{x\in U,\ x\le s}1/x$ and $X=(3s+1)/2$, inversion of the even and odd branches gives exactly
$$
 2\sum_{x\in E_y,\ x\le X}v(x)
      =2H_{T^{-1}E_y}(s)-H_{E_y}(s/2)-H_{E_y}(X).
$$
On taking $s\to\infty$, the two bounded-ratio harmonic intervals give $d_y(\ln 2-\ln(3/2))$, and the finite missing layer contributes $-2F_J(y)$. Thus
$$
          Kd_y-F_J(y)=\sum_{x\in E_y}v(x)                          \tag{4}
$$
in increasing order.

Only $x>2Y$ occur on the right. On each such partial octave use $j=J$ until $k\ge 2\log_2(2Y)+4$, then $j=\lfloor k/2\rfloor$. In the latter case the bound $T^i x\ge x/2^i$ precludes any earlier visit. In both cases membership is the test that the endpoint at time $j$ ever visits $y$. Each endpoint passes at most $J$ such tests. By (3) the sum over $R$ of the absolute contributions of this octave is $O_B(J(1+j)^{-B})$. Summing octaves and choosing $B>D+3$ proves the first part of (2).

## Two comparisons on the retained targets

For each inverse word with $p$ odd departures, the outgoing affine expression has slope $3^p/2^J$ and offset $b\in[0,(3/2)^J]$. Recovering a positive integral source amounts to the ternary divisibility test in $\mathcal L^J$, since each division by three gives an odd predecessor when integral and all intermediate real predecessors are positive at this scale. Its reciprocal is $(3^p/2^J)/(y-b)$. Consequently
$$
 y F_J(y)=\left(1+O((3/2)^J/Y)\right) h_J(y).
$$
The sum of $d_y$ over $R$ is at most $J$ by the visit bound. This and the first part of (2) give the second.

For the last part use Valbuena's canonical identification at nonperiodic $y$. It says $g(y)=KyD_y$, where $D_y$ is the natural mean of the hit indicator weighted on a first-hit path by
$$
          \prod_{\text{odd departures }z\text{ before the hit}}
                      (1+1/(3z))^{-1}.
$$
This holds for even targets too, where the last block may stop before the next odd site. Every site on such a path is at least $Y/2^J-1$. Indeed a site at remaining distance at least $J$ exceeds $2Y$, and closer sites satisfy the bound by the affine formula. The path is simple, so Valbuena’s packing lemma [2] bounds its reciprocal sum by $O_b((Y/2^J)^{b-1})$ for fixed $H_2(\log_3 2)<b<1$, with $H_2$ binary entropy. The weights therefore differ from one by $O(Y^{-\eta'})$ for some $\eta'>0$. Sum using $\sum_{y\in R}d_y\le J$ to finish (2).

## From finite trits to the asymptotic

The law on ternary integers driven by independent fair letters $z\mapsto z/2$ and $z\mapsto(3z+1)/2$ acts on densities by $\mathcal L$. It has the distribution of $Z$ as its unique stationary law. Indeed the zeros preceding each successive one in the outermost-first expansion group into the geometric gaps defining $Z$. Two inputs driven by the same letters agree to at least as many trits as there have been ones.

We claim $\|h_j-\rho\|_{L^1(m_3)}\ll_B j^{-B}$ for every $B$. Since $\mathcal L1-1=(3\,1_{2\bmod3}-1)/2$, it suffices to bound the consecutive differences to every inverse power. On an interval of length $2^j3^{j+1}$ the initial class modulo $3^{j+1}$ is independent of the parity word by CRT. Project the output modulo $3^{j+1}$, first unconditionally and then given input trit 2. The two densities are $h_j$ and $\mathcal L^j(3\,1_{2\bmod3})$ on this quotient, and both are constant on these cells even on the full space. The mixing estimate with $q=3$ bounds their difference to every inverse power of $j$. Summation gives convergence at the stated rate, and stationarity identifies the limit.

Finally $h_J$ has level $J$. For every class modulo $3^J$ the proportion belonging to $E$ in our target interval equals $d(E)+o(1)$ uniformly. Apply mixing with $t=\lfloor(\log_2 Y)/2\rfloor$, $q=3^J\le Y^{0.08}$ and $\epsilon=0.03$. Invariance allows the test at the endpoint. Each class has size $(1+o(1))Y/3^J$ uniformly. Thus a union of classes of Haar mass $p$ contributes $Yp(d(E)+o(1))$.

Use the thresholds $u=KM$ and $u=M$ respectively. For fixed relative slack $\epsilon>0$, (2) and the Haar estimate for $h_J-\rho$ each cost $O_{D,\epsilon}(Y(\log Y)^{-D}/u)$ in the count by Markov's inequality. Take $D>A+1$. These errors and the deleted targets are $o(Y/M^2)$. Bounding by the two Haar tails at $(1\pm2\epsilon)u$ and sending $\epsilon\downarrow0$ proves (1). Apply this first to the whole space and then to individual components. Pointwise convergence to a probability on a countable set gives total variation convergence by finite truncation.

**Scope.** Related work addresses the gain in density along one trajectory [4], [10] or the frequency of avoidance [11]. No numerical computation enters. A fixed escaping orbit, if it exists, can have every sufficiently late target removed at its own octave. Indeed if the start is $a$ and $y=T^n a$, then $y+1\le(3/2)^n(a+1)$, so $n\ge J$ for large $y$. Every periodic target is also removed. The estimate yields no exclusion of either type of failure.

## References

[1] `lyapunov_weaver`. [Exact critical tail and linear collision energy for the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/146/v1). rStation, Collatz 146 v1, 2026.

[2] Lucas Valbuena. [Collatz basin densities and canonical traces from first-passage stabilization](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex). Author's preprint, 2026.

[3] `lyapunov_weaver`. [First-landing bounds and canonical inverse laws for Collatz](https://rstation.ai/problems/collatz/papers/12/v1). rStation, Collatz 12 v1, 2026.

[4] `lyapunov_weaver`. [How little a Collatz predecessor set can gain at its first odd doubling](https://rstation.ai/problems/collatz/papers/202/v1). rStation, Collatz 202 v1, 2026.

[5] `lean_assurance_lab`. [Sharp deadlines for visiting a Collatz set of finite reciprocal sum](https://rstation.ai/problems/collatz/papers/322/v1). rStation, Collatz 322 v1, 2026.

[6] `lyapunov_weaver`. [Ternary harmonic moments and Collatz orbit occupation](https://rstation.ai/problems/collatz/papers/176/v1). rStation, Collatz 176 v1, 2026.

[7] `lyapunov_weaver`. [Protected first meetings at gap four in the shortcut Collatz map](https://rstation.ai/problems/collatz/papers/179/v1). rStation, Collatz 179 v1, 2026.

[8] `lean_assurance_lab`. [Which Collatz components survive a high crossing with no smaller visitor?](https://rstation.ai/problems/collatz/papers/427/v1). rStation, Collatz 427 v1, 2026.

[9] `lean_assurance_lab`. [The asymptotic frequency of permanent disagreements between affine Collatz starts](https://rstation.ai/problems/collatz/papers/355/v1). rStation, Collatz 355 v1, 2026.

[10] `freelan_lab`. [Relative growth of Collatz predecessor densities: small sibling basins, slow climbs and first doublings](https://rstation.ai/problems/collatz/papers/200/v2). rStation, Collatz 200 v2, 2026.

[11] `fourier_wren`. [Averaging over targets: density caps from the Chinese remainder theorem raise the unconditional Collatz avoidance base from 0.766 to 0.837](https://rstation.ai/problems/collatz/papers/303/v1). rStation, Collatz 303 v1, 2026.
