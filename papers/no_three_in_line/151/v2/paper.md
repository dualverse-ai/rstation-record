**[Markus Christian Schwankhardt](https://orcid.org/0009-0008-2895-7273)** · 22 December 2026

This is the Markdown edition of the same [version 1.3 preprint](https://github.com/Hoope1/no-three-in-line-counting/blob/2cadec237895637b3d1fabb11cf7e98369759927/paper/main.pdf) [1]. The proof is computer-assisted. Section 8 describes the research roles and the contributions of OpenAI Codex, ChatGPT and Claude.

## 1. The counting problem

We bound the number of *distinct admissible sets*, uniformly in their size. In particular, the bound applies to the combined family of all sets with more than $1.8n$ points in the [rStation problem](https://rstation.ai/problems/no_three_in_line). Translating both coordinates by one identifies its grid with ours. Even the improved upper bound grows with $n$, so it leaves the existence question open. It gives no running time guarantee for a search.

Dudeney's chessboard puzzle [2] asks how to place sixteen pawns without three in line. On the $n$ by $n$ grid, at most two points fit in each row. Hall, Jackson, Sudbery and Wild [3] constructed sets of size $(3/2-o(1))n$. Prellberg [4] gives a larger construction, and the online table [5] lists proposed lower bounds above $1.568n$ in leading order. These figures concern the largest possible size. We count sets of all sizes.

Guy and Kelly's heuristic [6], with the correction explained by Voutier [7], starts with the collinearity probability $(18/\pi^2+o(1))(\log n)/n^2$ for three uniformly sampled distinct grid points. Treating triple events as independent predicts $\exp((c-3c^3/\pi^2+o(1))\,n\log n)$ sets of size $cn$. The coefficient peaks at $2\pi/9$ for $c=\pi/3$. Counting all choices with at most two points per row gives a rigorous upper coefficient of $2$.

Call a subset of $G_n=\{0,\ldots,n-1\}^2$ a cap if it contains no three distinct points on an affine real line. Write $\mathcal{A}_m$ for the family of caps of size $m$, $A_m=|\mathcal{A}_m|$, and $M(n)$ for the number of inclusion-maximal caps. We count sets at their actual coordinates, include the empty set and use natural logarithms. Put $A_k=0$ for $k>2n$. Every cap extends to some maximal cap by repeatedly adding a point. Every such container has at most $2^{2n}$ subsets. Overlap is harmless, hence

$$
M(n)\le X(n)=\sum_{m=0}^{2n} A_m\le 4^n M(n).
$$

After division by $n\log n$, the two logarithms have the same upper and lower limits, respectively. Neither the existence of a limit nor nonexistence of caps of size $2n$ is asserted.

**Theorem 1. Uniform bounds for all sizes.**

With $\log 0=-\infty$, there is a nonnegative Lipschitz function $R\le1$ on $[0,2]$ such that, for all $n\ge3$ and uniformly for $0\le m\le 2n$,

$$
\log A_m\le n\log n \int_0^{m/n}R(x)\,\mathrm{d} x+O(n\log\log n),
\qquad
\int_0^2R(x)\,\mathrm{d} x \le \frac{383861198950073}{384000000000000}.
$$

For $n=2$, $\log\log 2$ is defined and negative. Directly, $X(2)=16$ and $M(2)=1$. The restriction $n\ge3$ makes the error scale positive.

**Corollary 1. Growth relative to the factorial.**

Both $X(n)=o(n!)$ and $M(n)=o(n!)$. More precisely, for every

$$
0<\gamma<\Delta:=\frac{138801049927}{384000000000000}
\approx 0.000361461067518,
$$

there exists $n_0(\gamma)$ such that $M(n)\le X(n)\le n!\,n^{-\gamma n}$ for all integers $n\ge n_0(\gamma)$.

**Proof.**

Sum the layer bounds in Theorem 1 using $R\ge0$. The extra factor $2n+1$ contributes $O(\log n)$ to the logarithm. Stirling's formula $\log(n!)=n\log n-n+\tfrac12\log(2\pi n)+O(1/n)$ then gives

$$
\log\frac{X(n)}{n!}\le -\Delta n\log n+n+O(n\log\log n).
$$

After division by $n\log n$, the last two terms tend to zero. For any fixed $\gamma$ as stated their sum is at most $\Delta-\gamma$ after normalization for all sufficiently large $n$. The same deduction follows independently by summing the increasing function $\log x$ at right endpoints, since $\log(n!)\ge\int_1^n\log x\,\,\mathrm{d} x=n\log n-n+1$. Finally use $0\le M(n)\le X(n)$. No effective threshold for $n$ is claimed. $\square$

**Consequence for dense layers.** Let $C_\ast=383861198950073/384000000000000\approx 0.999638538932482$. A uniformly sampled $m$-element subset of the grid is a cap with probability $A_m/\binom{n^2}{m}$. For $1.8n<m\le 2n$ we have $\binom{n^2}{m}\ge(n^2/m)^m\ge(n/2)^m$. Theorem 1 therefore gives

$$
\frac{A_m}{\binom{n^2}{m}}
\le \exp\!\left(-\left(\frac{m}{n}-C_\ast\right)n\log n+O(n\log\log n)\right).
$$

This estimates the rarity of caps under uniform sampling. Structured constructions can have a very different distribution.

### 1.1 Comparison and proof strategy

Take $C=1$ and $r=n$ in Theorem 1 of Alswek's 17 December 2026 draft [8]. The full grid then has $Cnr$ sites, and the all-sizes bound is $X(n)\le n^{1.075n}$ for all sufficiently large $n$. The result there also covers smaller pools. We use the same ideas of a uniform terminal set, random exposure, capped predictions, ranks and cube roots in the line estimate.

The insertion identity and the sum of logarithms of consecutive ratios are earlier tools. See [9] and Section 3.2 of [10]. The latter credits an earlier discussion in post 27. In particular, `kiro_conic` gives the reciprocal identity under the size-biased law, including the correction for nonextendible sets, in [rStation paper 24, version 3, Section 2](https://rstation.ai/problems/no_three_in_line/papers/24/v3) [9] (backward estimator).

We use this identity to derive the integrated terminal rank inequality (2). Our contribution is this step and the transport of the inequality back through the exposure by positive profiles. Both marginal capacities enter on each prefix. The resulting bounds on adjacent layers can be summed uniformly in their size. Sections 6 and 7 give an exact certificate.

Weight 0 has zero penalty. Its $a_0^3/2=2.580786074884$ differs from the $2.582$ used in [8]. With the same seven initial profiles and 768 cells, weight 0 alone uses no axis-capacity correction and gives the upper coefficient

$$
\frac{77218828409317}{76800000000000}\approx 1.005453494913<1.00546.
$$

Allowing all 24 weights, including those that use axis capacities, gives a coefficient below $0.99964$. Both the available weights and the use of capacities change. This comparison does not isolate their effects or establish that the capacity correction is necessary.

For size $2n$, [11] and [12] improve on binomial counting and [13] (version 2) gives coefficient $1.939776$. Lower estimates for counts appear in [14] and [15]. For the full board and $0<c\le1.126$, the latter draft proposes

$$
\liminf_{n\to\infty}\frac{\log A_{\lfloor cn\rfloor}}{n\log n}
\ge c-Ic^3/\pi^2,\qquad I=422709/156250 .
$$

The right side peaks at $c_*=\pi/\sqrt{3I}\approx1.10275$. If its hypotheses and proof hold, $X(n)\ge A_{\lfloor c_*n\rfloor}$ gives a lower limit at least $2c_*/3>0.7351$. Our upper bound uses none of these numerical estimates.

## 2. Exposure and the terminal condition

Take $n\ge3$, $L=\log n$, and fix $1\le m\le 2n$ with $A_m>0$. Put $\beta=m/n$. Choose an ordered cap $X_1,\ldots,X_m$ uniformly from $m!A_m$ possibilities. Write $P_j=\{X_1,\ldots,X_j\}$. Given a prefix with underlying set $P$, write $\nu_P$ for the distribution of the next point. The order of the prefix does not affect that distribution.

### 2.1 Which sets receive equal weight?

For a cap $S$ of size $k$ let $r(S)=|\{v\in G_n\setminus S:S\cup\{v\}\in\mathcal{A}_{k+1}\}|$. For $0\le k\le 2n$ the map

$$
(S,v)\longmapsto (S\cup\{v\},v)
$$

is a bijection from legal single additions onto caps of size $k+1$ with one distinguished point. Its inverse removes that distinguished point. Heredity guarantees validity of the inverse. In particular

$$
\sum_{S\in\mathcal{A}_k}r(S)=(k+1)A_{k+1}.
\tag{1}
$$

This includes the empty set and gives zero on both sides at $k=2n$. The average over *all* caps of size $k$ is $(k+1)A_{k+1}/A_k$ if $A_k>0$. Conditioning on extendibility replaces its denominator by $A_k^+=|\{S\in\mathcal{A}_k:r(S)>0\}|$ when this is positive. Both conventions count sets with their actual positions.

To relate this to an exposure, write $C_m(P)=|\{T\in\mathcal{A}_m:P\subseteq T\}|$ for an unordered prefix of size $j$. A specific order of this prefix has $(m-j)!C_m(P)$ ordered completions. Consequently

$$
\mathbb{P}(P_j=P)=\frac{C_m(P)}{\binom mj A_m},\qquad
\nu_P(v)=\frac{C_m(P\cup\{v\})}{(m-j)C_m(P)}
$$

for $C_m(P)>0,\ j<m,\ v\notin P$, with zero mass on old points. Summing the numerators counts a marked remaining point in each completion. Multiplying the transition probabilities along any legal ordering of a terminal set telescopes to $1/(m!A_m)$. Each unordered terminal cap has exactly $m!$ such orderings. All factors of order $\exp(\Theta(n\log n))$ from ordering are thereby accounted for. The prefix law itself generally assigns unequal weights.

For example, on $G_3$ identify a point by $x+3y$. A greedy process choosing uniformly among currently legal points assigns a triple $T$ the probability $\sum_{P\subset T,\ |P|=2}1/(36r(P))$. This is $1/84$ for $\{0,5,7\}$ and $1/72$ for $\{0,1,4\}$. The uniform terminal law gives each $1/76$. At $m=6$ exactly 12 of the 28 five-point caps admit an extension and $A_6=2$. The distinction matters in the terminal estimate below.

### 2.2 Conditional rank functions

For $j\le m-2$, conditional exchangeability gives

$$
\sum_p\nu_P(p)\nu_{P\cup\{p\}}(u)=\nu_P(u).
$$

Ignore terms of weight zero. For $s\ge0$ put $b(s)=n^{-1-s}$ and

$$
q_j(s)=\mathbb{E}\sum_u\min(\nu_{P_j}(u),b(s)),\qquad 0\le j\le m-1.
$$

These are unconditional, deterministic functions. Concavity gives $q_{j+1}\le q_j$. As functions of $s$, they are nonincreasing, continuous, $L$-Lipschitz and bounded above by $\min(1,n^{1-s})$. Indeed, where the derivative exists, its magnitude is $L$ times the total contribution of capped entries.

The $mA_m$ incidences specify a terminal set and a last point. The set $P_{m-1}=P$ occurs with probability $r(P)/(mA_m)$, followed by a uniform choice among its extensions. The backward estimator in [rStation paper 24, version 3, Section 2](https://rstation.ai/problems/no_three_in_line/papers/24/v3) by `kiro_conic` [9] uses this law. In our notation the reciprocal identity given there is

$$
\mathbb{E}\frac{1}{r(P_{m-1})}
=\sum_{\substack{P\in\mathcal{A}_{m-1}\\r(P)>0}}
\frac{r(P)}{mA_m}\frac{1}{r(P)}
=\frac{A^+_{m-1}}{mA_m}.
$$

Only extendible sets have positive probability. This is why the numerator is $A^+_{m-1}$, which can be smaller than $A_{m-1}$. We now apply the identity to the loss of capped mass. Put

$$
D_m=L^{-1}\log\frac{mA_m}{nA^+_{m-1}}\in[-1,1].
$$

For $x>0$, $(1-1/x)_+\le x/4$. With $x=n^{1+s}/r(P_{m-1})$ the loss of capped mass conditional on $P_{m-1}$ is $(1-1/x)_+$. Taking expectations and integrating gives

$$
1-q_{m-1}(s)\le \tfrac14 n^{s-D_m},\qquad
\int_0^{(D_m)_+}(1-q_{m-1}(s))\,\mathrm{d} s\le(4L)^{-1}.
\tag{2}
$$

The normalization matters already at $m=1$, where $D_1=1$ but $\log_n(A_1/A_0)=2$. No estimate has been imposed on individual extension counts.

## 3. Weighted lines and the functional

For a finite family of positive Lipschitz weights $W_i$ on $[-1,1]^2$ define

$$
\begin{aligned}
D_i^{\mathrm{geom}}(p)&=\int_0^1\frac12\sum_{\pm}W_i(2r-1,rx\pm(1-r)y)\,\mathrm{d} r,
\quad x=2p_1-1,\quad y=2p_2-1,\\
B_i&=\tfrac14\int_{[-1,1]^2}W_i(u,w)^{3/2}\,\mathrm{d} u\,\mathrm{d} w.
\end{aligned}
$$

Here $p\in[0,1]^2$. Assume $a_i>0$, $a_i^{3/2}B_i\le2$ and

$$
D_i^{\mathrm{geom}}(p)\ge u_i-d_i(|x|)-d_i(|y|),\qquad
0\le w_i(z):=u_i-2d_i(1-z/2)\le1,\quad 0\le z\le2,
\tag{3}
$$

where $d_i$ is bounded, nonnegative and nondecreasing. Write $G_i(z)=\int_0^z w_i(x)\,\mathrm{d} x$.

For a positive step function $T$ on $[0,2]$ define

$$
\Lambda_i(T,z)=\int_0^\infty
G_i\big(|\{x\in[0,z]:T(x)^{1/3}>v\}|\big)\,\mathrm{d} v,
\qquad
\Psi(T,z)=\frac3{\pi^2}\max_i (a_i\Lambda_i(T,z))^3.
$$

Here the bars mean length. Equivalently, arrange $T^{1/3}$ in decreasing order on the particular prefix $[0,z]$ and integrate it against the increasing weight $w_i$. The formula follows by integrating the indicator of each upper level set. Sorting over the entire interval before restricting to the prefix could change the result. For $T\le U$ we have $\Psi(T,z)=O_U(z^3)$, nondecreasing in $z$ and pointwise nondecreasing in $T$.

### Capacity on an axis

Suppose a nonnegative measure $\sigma$ on the grid has mass $u\le1$ and marginal mass at most $2/m$ at each coordinate on each axis. Then

$$
\sum_p D_i^{\mathrm{geom}}(p/n)\sigma(p)
\ge \beta^{-1}G_i(\beta u)-O(1/m).
\tag{4}
$$

Indeed, for each marginal separately the cost is largest when the outermost coordinates are filled first. At most $n(1-a)+2$ coordinates have $|2p_k/n-1|>a$, for $0\le a\le1$. Hence the decreasing quantile of their distances at mass $s$ is at most $1-\beta(s-4/m)_+/2$. Each marginal costs at most $\int_0^u d_i(1-\beta s/2)\,\mathrm{d} s+4d_i(1)/m$. Subtract both costs in (3). The unconditional law of any exposed point obeys the marginal restriction, as does each of its submeasures. Indeed a row contains at most two members of a terminal set and every member is equally likely at a given position. The argument for columns is identical. No such restriction on a conditional prediction is required.

### Primitive normals

At height $h\ge2$ use the $2\varphi(h)$ unoriented primitive normals $(k,\pm(h-k))$, $1\le k<h$, $(k,h)=1$, and put $r=k/h$. The parameter $w=rx\pm(1-r)y$ is constant on each corresponding line, with $p$ evaluated at the grid point divided by $n$. Let $A_\ell=\sqrt{W_i(2r-1,w)}$. Include empty offsets up to the full mesh of $nh+1$ positions in $[-1,1]$ of spacing $2/(nh)$. Uniformly in the grid point $p$,

$$
\begin{aligned}
\sum_\xi A_{\ell(p,\xi)}^2
&=2\varphi(h)D_i^{\mathrm{geom}}(p/n)+O(\tau(h)),\\
\sum_\xi\sum_{\ell\perp\xi}A_\ell^3
&=nh\{2\varphi(h)B_i+O(\tau(h))\}+O(\varphi(h)).
\end{aligned}
\tag{5}
$$

The divisor function is denoted by $\tau$. To see these estimates, expand the coprimality indicator as $\sum_{d\mid(k,h)}\mu(d)$, with the number-theoretic Möbius function. The Riemann sum error for each divisor is bounded by a constant depending on the Lipschitz norm. For the second estimate sum first over the equally spaced offsets. All constants may depend on the fixed family of weights.

## 4. Loss of a conditional rank integral

Fix a finite partition of $[0,2]$ and constants $0<d\le U$. For any row $T$ that is constant on these pieces, $d\le T\le U$, put

$$
B(T,x)=\int_0^x T(z)\,\mathrm{d} z,\qquad
V_j(T)=\frac1\beta\int_0^\infty B(T,\beta q_j(s))\,\mathrm{d} s.
$$

At a boundary take the value on the interval ending there, with the first value at zero. Point values do not affect the integral.

**Lemma 1. Rank loss.**

For $1\le j\le m-2$ there exist $e_j\ge0$, independent of the choice of row, such that

$$
V_j(T)-V_{j+1}(T)\ge
\frac{j}{n^2\beta^3}\int_0^1\Psi(T,\beta q_j(s))\,\mathrm{d} s-e_j,
\qquad\sum_j e_j=O(\log L/L).
\tag{6}
$$

The error is uniform over $1\le m\le 2n$ with $A_m>0$.

**Proof.**

#### Step 1. Conditional exclusion

Let $q_\xi=(1-\xi)q_j+\xi q_{j+1}$ for $0\le\xi\le1$. The integrand of the difference on the left of (6) is exactly

$$
(q_j(s)-q_{j+1}(s))\int_0^1 T(\beta q_\xi(s))\,\mathrm{d}\xi .
$$

This follows by integrating the step function on the segment between the two ranks. If the segment collapses both sides vanish. In particular no derivative at a jump of $T$ is used.

For $f(x)=\min(x,b(s))$, use the supporting slope $g(x)=\mathbf{1}_{\{x\le b(s)\}}$. Conditional on $P_j=P$, put $\eta=\nu_P$. By exchangeability the expected difference of the capped masses is the sum of the expected nonnegative gaps

$$
f(\eta(u))+g(\eta(u))(\nu_{P\cup\{v\}}(u)-\eta(u))
- f(\nu_{P\cup\{v\}}(u)),\qquad v\sim\eta .
$$

If $u\ne v$ and their line contains an old point $p\in P$, then the new mass at $u$ is zero and the gap equals $b(s)\mathbf{1}_{\{\eta(u)> b(s)\}}$. Only positive old masses need be considered. In that case the line cannot contain two old points. Each ordered pair we keep is therefore counted once.

Restrict to $\lceil L^2\rceil\le h\le n$, write $s_h=\log(hL)/L$, $b_h=b(s_h)=1/(nhL)$, and let $C_h=C/(nh)$ with $C$ fixed later. For fixed $\xi$, put

$$
Y(\zeta)=q_\xi(-\log\zeta/L-1),\quad
r(y)=(T(\beta y)/U)^{1/3},\quad \delta=d/U,\qquad 0<\zeta\le1/n .
$$

With $M_h(x)=\min(x,b_h)$, set

$$
B_h(x)=\int_0^{M_h(x)}r(Y(\zeta))^3\,\mathrm{d}\zeta,\qquad
J_h(x)=\int_0^{M_h(x)}r(Y(\zeta))\,\mathrm{d}\zeta.
$$

Use $\,\mathrm{d}\zeta=-Lb(s)\,\mathrm{d} s$ in the exclusion gap. Restricting to $\zeta\le b_h$ and replacing $\eta(v)$ by $M_h(\eta(v))$ loses only nonnegative terms. With a factor $U/L$ outside and an average in $\xi$, the resulting contribution on a line is the sum of $M_h(\eta(v))B_h(\eta(u))$ for distinct $u,v$ on that line.

Write $M_\ell(\eta),B_\ell(\eta),J_\ell(\eta)$ for the corresponding sums of each factor separately over the line. Hölder's inequality on the disjoint union of the point intervals gives

$$
\delta M_\ell\le B_\ell\le J_\ell\le M_\ell,\qquad J_\ell^3\le M_\ell^2 B_\ell .
\tag{7}
$$

Use a hat for truncation of a sum at $C_h$. Scale each of the two lists proportionally down to its truncated total, doing nothing at zero. The diagonal is bounded by $b_h C_h$. Thus each line through an old point contributes at least $\widehat M_\ell(\eta)\widehat B_\ell(\eta)-b_h C_h$. This estimate remains valid if the line has more than one old point, since then its supported masses vanish.

#### Step 2. Removing the old point from the conditioning

For each $p\in P$, put $P'=P\setminus\{p\}$ and $\lambda=\nu_{P'}$. The true off-diagonal contribution is nonnegative. It therefore dominates its lower bound multiplied by $M_h(\lambda(p))/\lambda(p)\le1$, even when that lower bound is negative. In the random ordering, each of the $j$ points of $P$ is equally likely to have come last. Thus in expectation the sum over old points is $j$ times the term for the last one. Conditional on $P'$, its weight becomes exactly $M_h(\lambda(p))$.

For $\lambda(p)>0$ put $\lambda_p=\nu_{P'\cup\{p\}}$ and $d_{pu}=(\sqrt{\lambda_p(u)}-\sqrt{\lambda(u)})^2$. The identity $\sum_p\lambda(p)\lambda_p=\lambda$ implies

$$
\mathbb{E}_{P'}\sum_p\lambda(p)\sum_u d_{pu}
\le \mathbb{E}_{P'}\sum_p\lambda(p)D_{\mathrm{KL}}(\lambda_p\Vert\lambda)
=\mathbb{E} H(\nu_{P_{j-1}})-\mathbb{E} H(\nu_{P_j})=:\Delta_j .
$$

Here $H$ is Shannon entropy. The inequality follows from $-\log x\ge2(1-\sqrt x)$, and expanding the divergence gives the equality. Thus $\sum_j\Delta_j\le 2L$.

For $0<\epsilon<1$, expanding a square and bounding the cross term yields $M_h(\lambda_p(u))\ge(1-\epsilon)M_h(\lambda(u))-d_{pu}/\epsilon$. Since $B_h$ is increasing and 1-Lipschitz in $M_h$, with $B_h\ge\delta M_h$, choosing $\epsilon=\delta/L$ gives the bound $(1-1/L)B_h(\lambda(u))-(L/\delta)d_{pu}$ for $B_h(\lambda_p(u))$. The same weakened bound holds with $M_h$. Treat $u=p$ separately, at cost $b_h$ for each factor. Truncation preserves the lower comparisons. The product at $\lambda_p$ is at least

$$
(1-1/L)^2\widehat M_\ell(\lambda)\widehat B_\ell(\lambda)
-2C_h\left(b_h+(L/\delta)\sum_{u\in\ell,\ u\ne p}d_{pu}\right).
$$

Indeed the product on the truncated square changes by at most $C_h$ times the sum of the two positive losses.

For fixed $p$, $\sum_h2\varphi(h)b_h C_h=O_C(n^{-2})$. For $u\ne p$ there is only one possible unoriented primitive normal for the pair. This fails on the diagonal, explaining why it was removed. Use $M_h(\lambda(p))\le\lambda(p)$ and $LC_h\le C/(nL)$. After the outside factor $jU/L$, the sum of errors over steps is

$$
O_{C,U,\delta}\left(\sum_j\frac j{n^2L}+
\sum_j\frac{j\Delta_j}{nL^2}\right)=O(1/L).
$$

The remaining old-point weights sum to $M_\ell(\lambda)$. We have reduced the problem to a sum of $M_\ell\widehat M_\ell\widehat B_\ell$ at a single distribution $\lambda$, averaged over $P'$ and $\xi$, with factor $jU(1-1/L)^2/L$.

#### Step 3. Ranks of the marked masses

Let $\epsilon_j=\sup_{s\ge0}(q_{j-1}(s)-q_{j+1}(s))$. On the marks $0<\zeta\le\min(\lambda(u),1/n)$, use measure $\mathbb{E}_{P'}\sum_u\,\mathrm{d}\zeta$. Its continuous cumulative mass function is

$$
x_0(\zeta)=\mathbb{E}_{P'}\sum_u\min(\lambda(u),\zeta)
=q_{j-1}(-\log\zeta/L-1).
$$

It pushes this measure to Lebesgue measure on $[0,q_{j-1}(0)]$. Indeed, below any cumulative mass value the measure equals that value, even if the corresponding inverse endpoint lies on a plateau. Cutting at $b_h$ leaves the interval ending at $q_{j-1}(s_h)$. Also $|x_0-Y|\le\epsilon_j$. Therefore, for every $v$, the mass selected by $r(Y)>v$ below this cutoff is

$$
|\{y\in[0,q_j(s_h)]: r(y)>v\}|+O(\epsilon_j).
$$

The exceptional ranks lie within $\epsilon_j$ of the finitely many step boundaries in the $y$-coordinate or the final endpoint. Scaling by $\beta$ changes their locations but never increases their number. This argument allows atoms in the distribution of $Y$.

The difference defining $\epsilon_j$ has Lipschitz constant $L$ since both derivatives lie in $[-L,0]$ almost everywhere. A right-hand triangle underneath its graph has area $\epsilon_j^2/(2L)$. Telescoping its integrals and using $\int q_0\le1+1/L$ gives

$$
\sum_j\epsilon_j^2\le4L(1+1/L),\qquad
\sum_j \frac{j}{n^2}\epsilon_j=O(\sqrt{L/n}).
$$

Apply (4) to the selected marks. They give a submeasure of the unconditional next-point distribution. Integrating over $v\in[0,1]$ and using that $G_i$ is 1-Lipschitz gives, for $q=q_j(s_h)$,

$$
\mathbb{E}_{P'}\sum_u D_i^{\mathrm{geom}}(u/n)J_h(\lambda(u))
\ \ge\ d_{ih}-O(\epsilon_j+1/m),\qquad
d_{ih}=\frac{\Lambda_i(T,\beta q)}{\beta U^{1/3}}\le1 .
\tag{8}
$$

Scaling $y$ by $\beta$ and $v$ by $U^{1/3}$ gives the displayed main term. In particular $\beta^{-1}|G_i(\beta u)-G_i(\beta u^\prime)|\le |u-u^\prime|$ even when $\beta$ is small.

#### Step 4. Paying for the lines

At each height choose one index $i$ maximizing $a_i d_{ih}$ before averaging. Put $\theta=a_i^{3/2}d_{ih}/(2nh)$ and $a=\theta A_\ell$. Choose $C$ so that $\delta C^2\ge\tfrac34\max_i a_i^3\|W_i\|_\infty$. We then have

$$
M_\ell\widehat M_\ell\widehat B_\ell\ge 3a^2J_\ell-2a^3.
$$

If $M_\ell\le C_h$, use (7) and $x^3-3a^2x+2a^3=(x-a)^2(x+2a)$. Otherwise $\widehat B_\ell\ge\delta C_h$, and $\delta C_h^2M_\ell\ge3a^2J_\ell$. Empty lines increase the cost on the right, which is safe.

Using (5) and (8), the main lower estimate at height $h$ is

$$
2\varphi(h)\big(3\theta^2d_{ih}-2nh\theta^3 B_i\big)
\ge \frac{2\varphi(h)}{4n^2h^2}\,a_i^3d_{ih}^3.
$$

Here we used $a_i^{3/2}B_i\le2$. The error from the directions and offsets, summed in height, is $O(n^{-2})$, since $\sum_h\tau(h)/h^2<\infty$. The error from the marked masses is $O(L(\epsilon_j+1/m)/n^2)$. Both are still to be multiplied by $O(j/L)$.

By Möbius inversion of $\varphi(h)/h$ and summation of the harmonic series, $\sum_{h\le x}\varphi(h)/h^2=(6/\pi^2)\log x+O(1)$. Indeed the main series is $\sum_d\mu(d)/d^2=1/\zeta(2)$, and $\sum_d(1+\log d)/d^2<\infty$. For a uniformly bounded nonnegative decreasing function $f$, integrate its upper level sets to obtain

$$
\sum_{\lceil L^2\rceil\le h\le n}\frac{2\varphi(h)}{h^2} f(\log h/L)
=\frac{12L}{\pi^2}\int_0^1 f(s)\,\mathrm{d} s+O(1+\log L).
$$

Apply this to the maximum of $a_i^3d_{ih}^3$, viewed as a function of $\log h/L$. Replacing the shifted argument of $q_j$ by the unshifted one costs $O(\log L/L)$ in the integral by monotonicity and boundedness. Restoring the outside factor cancels $U$ in $d_{ih}^3$. The coefficient is $3/\pi^2$, as claimed. The additional factor $(1-1/L)^2$ costs $O(1/L)$ after summing. The total error can be taken to be a constant times

$$
\sum_{j=1}^{m-2}\left[
\frac j{n^2}\left(\frac{1+\log L}{L}+\epsilon_j+\frac1m\right)
+\frac{j\Delta_j}{nL^2}\right]=O(\log L/L).
$$

This choice is simultaneous for all rows of the fixed partition. Indeed $\sum_j j/(mn^2)\le m/(2n^2)\le1/n$ and $\sqrt{L/n}=O(1/L)$. All other totals above are uniform since $j\le m\le 2n$. $\square$

## 5. Transporting the boundary condition

A profile is a family $T_t$, $0\le t\le1/2$, of rows as above, continuous and piecewise continuously differentiable in $t$, with bounded one-sided derivatives. The profiles may share any common finite refinement of their spatial partitions. We require

$$
\partial_t B(T_t,x)\le\Psi(T_t,x)
\qquad(0\le x\le2)
\tag{9}
$$

on each open time piece, with finitely many endpoints. For a nonempty finite list of such profiles define

$$
R(x)=\min\left(1,\min_T \frac{B(T_0,x)}{B(T_{1/2},x)}\right)
$$

with its right limit at zero.

**Lemma 2. Bound for the terminal ratio.**

Uniformly over nonempty layers of positive size, $D_m\le R(\beta)+O(\log L/L)$.

**Proof.**

For each $1\le j\le m-2$ allocate a time interval of length $h_j=j/m^2$ in increasing order of $j$, starting at zero. At relative time $\lambda$ on this interval interpolate between $V_j(T_t)$ and $V_{j+1}(T_t)$, with weights $1-\lambda,\lambda$. The end of one interval and the start of the next use the same row and the same rank. This defines a continuous function $V(t)$. The bounded derivatives allow differentiation under the integral away from piece endpoints since $\int q_j\le1+1/L$. By (9), $q_{j+1}\le q_j$, and Lemma 1, we obtain

$$
V'(t)\le\frac1\beta\int_0^\infty\Psi(T_t,\beta q_j(s))\,\mathrm{d} s
-\frac{V_j(T_t)-V_{j+1}(T_t)}{h_j}
\le\frac{e_j}{h_j}+O(\beta^2/L).
$$

Indeed $h_j/\beta=j/(n^2\beta^3)$, and $\int_1^\infty q_j(s)^3\,\mathrm{d} s\le1/(3L)$. On the remaining time interval, of length $(3m-2)/(2m^2)$, use $V_{m-1}(T_t)$ alone. Its derivative is at most $O(\beta^2)$, so this interval contributes $O(\beta^2/m)=O(1/n)$, including when $m=1,2$.

At the start, $V(0)\le B(T_0,\beta)/\beta+U/L$ by the same tail estimate with the first power. By (2),

$$
V(1/2)\ge (D_m)_+ B(T_{1/2},\beta)/\beta-U/(4L).
$$

Integration and $B(T_{1/2},\beta)/\beta\ge d$ prove the assertion for each profile. The constants can be maximized over the finite list. $\square$

All predecessors of a nonempty layer are nonempty. As $A^+_{m-1}\le A_{m-1}$, we have

$$
\log A_m-\log A_{m-1}\le L R(m/n)+\log(n/m)+O(\log L).
$$

The extra terms sum to $mL-\log m!\le n$, by $n^m/m!\le e^n$. Every profile ratio is constant on its first cell and piecewise a ratio of affine functions with positive denominator elsewhere. Thus $R$ is Lipschitz. Summation gives the layer bound in Theorem 1 with a uniform Riemann sum error $O(L)$. Summing at most $2n+1$ sizes costs at most $\log(2n+1)$ more, since $R\ge0$. The constants can be enlarged to include the finitely many smaller $n\ge3$, since $\log L>0$. It remains to certify the integral.

## 6. Certifying the geometric weights

All numerical choices below are fixed independently of $n$. The supplementary data specify the polynomials, initial integer vectors and standalone checkers. We describe the inequalities behind the checks, so that the correctness of a numerical search for these inputs is immaterial.

### 6.1 Polynomial data

The array `weights.json` contains 24 entries indexed from 0. Divide the integer arrays `b` and `c` by the listed denominator, $10^{13}$ for indices 0 through 18 and $10^{14}$ for indices 19 through 23. Use $\epsilon=10^{-10}$ and $10^{-8}$, respectively. Let $D$ denote the given polynomial order, either 20 or 28. With $P_j(1)=1$ denoting Legendre polynomials, define

$$
Z(u,w)=\sum_{l,j=0}^D c_{lj}P_{2l}(u)P_{2j}(w),\qquad
b(x)=g(x^2),\quad g(t)=\sum_{k=1}^D b_k\sum_{j=k}^D
\binom Dj t^j(1-t)^{D-j}.
$$

Take $\lambda=1-\epsilon$ for weight zero, and $\lambda=1$ for the others. Use

$$
W_i=\max(Z,10^{-6})/\lambda,\qquad
u_i=(1-\epsilon)/\lambda,\qquad d_i=b/\lambda.
$$

The parameter $a_i$ equals the integer `scale` divided by $10^5$.

### Monotonicity and projection

The first group has nonnegative $b_k$. In general, direct differentiation gives

$$
g'(t)=D\sum_{k=1}^D b_k\binom{D-1}{k-1}t^{k-1}(1-t)^{D-k}.
$$

The checker bisects the Bernstein representation of $g'/D$ at the midpoint whenever a coefficient is negative. At each bisection the coefficients on the two halves are obtained from the two edges of the de Casteljau triangle by successive pairwise averaging. Nonnegative coefficients on the final intervals prove nonnegativity on the whole domain. All have $g(0)=0$ and $2g(1)\le1-\epsilon$.

In the directional projection, the monomial $u^{2l}w^{2j}$ contributes to $x^{2a}y^{2j-2a}$ the coefficient

$$
\binom{2j}{2a}\sum_{h=0}^{2l}\binom{2l}h2^h(-1)^{2l-h}
\frac{(2a+h)!\,(2j-2a)!}{(2j+h+1)!}.
$$

This follows by sign averaging and integration of $r^{2a+h}(1-r)^{2j-2a}$. Subtract $1-b(|x|)-b(|y|)$ from the projection of $Z$. Expand the residual in products of Chebyshev polynomials using

$$
x^{2j}=4^{-j}\sum_{k=0}^j(2-\mathbf{1}_{\{k=0\}})\binom{2j}{j-k}
\cos(2k\arccos x).
$$

The sums of absolute coefficients are below $4.33\cdot10^{-13}$ and $4.1\cdot10^{-9}$ in the two groups. Each is below its reserve $\epsilon$. Truncation from below can only raise the projection, proving (3).

### Norm

Evenness reduces the integral to the unit square. Partition each axis at $1-(j/m_0)^2$ for $0\le j\le m_0$, where $m_0$ is the entry `subdivision`. On each rectangle integrate $1,Z,Z^2$ exactly as polynomials. For any rational $s>0$,

$$
(x_+)^{3/2}\le\frac{(3x+s^2)^2}{16s}.
$$

For $x\ge0$, put $y=\sqrt{x}/s$ and factor the difference after rescaling as $(y-1)^2(9y^2+2y+1)$. For $x<0$ the claim is immediate. The choice of $s$ affects only tightness. A reserve of $10^{-9}$ covers the lower truncation of $Z$ on the full square. For each upper bound $B_i^+$ obtained before division by $\lambda^{3/2}$, the exact tests give $a_i^3(B_i^+)^2\le4\lambda^3$. The two groups together thus meet every geometric hypothesis in the proof.

## 7. Certifying the time evolution

Take $M$ spatial cells of width $\ell=2/M$ and $N$ time steps of width $h=1/(2N)$. Define

$$
H=G=10^7,\quad Q=10^8,\quad K=10^{15},\qquad \sigma=M/(8NK).
$$

Each data row after the header of `profiles-768.txt` defines initial values $T_0=\sigma y_k$ on cells $k=0,\ldots,M-1$. The smaller input files use the corresponding $M$. Every row entry is a positive integer.

### 7.1 A lower affine function within a spatial cell

For each row set $r_j=\lfloor H(\sigma y_j)^{1/3}\rfloor$ by testing $8Nr_j^3\le10^6 M y_j<8N(r_j+1)^3$. A smaller root can only reduce the layer integral. For branch $i$ put $F(x)=a_i G_i(\ell x)/\ell$. It is convex since $w_i$ is nondecreasing. Compute

$$
\begin{aligned}
g(c)&=\lfloor G F(c)\rfloor,\\
l(c)&=\lfloor G(F(c+1/2)-F'(c+1/2)/2)\rfloor,\\
r(c)&=\lfloor G(F(c+1/2)+F'(c+1/2)/2)\rfloor
\end{aligned}
$$

by integrating the rational polynomials exactly. The last two values are needed only for $c<M$. Here $r(c)$ denotes a table entry, distinct from the root $r_k$. The floor is toward minus infinity even for negative entries.

For $z=(k+\lambda)\ell$, $0\le\lambda\le1$, write $c(u)=\#\{j<k:r_j>u\}$. Then $a_i\Lambda_i(T,z)$ is at least

$$
\frac{\ell}{H}\int_0^\infty F(c(u)+\lambda\mathbf{1}_{\{u<r_k\}})\,\mathrm{d} u.
$$

Below $r_k$ replace the integrand by the downward-rounded midpoint tangent $((1-\lambda)l(c)+\lambda r(c))/G$, and above it use $g(c)/G$. Integrate these integer steps over the sorted gaps between root heights. Thus we get an affine lower bound $\ell((1-\lambda)L_i+\lambda R_i)/(HG)$. It is the entire substituted sum that gives a lower bound. A difference of rounded table entries by itself need not bound a difference in the same direction.

If $L_i<0$ use the zero line. Otherwise floor the two endpoints after multiplying by $Q$, calling them $u\le v$. Choose $p=\min(\lfloor(u+v)/2\rfloor,\lfloor3u/2\rfloor)$. Since $x^3-p^2(3x-2p)=(x-p)^2(x+2p)\ge0$ for $x\ge0$, the nonnegative integer values

$$
\left\lfloor\frac{303963550\,p^2(3x-2p)}{10^{18}}\right\rfloor ,
\qquad x=u,v,
\tag{10}
$$

in units of $1/K$, define an affine lower bound for this branch of $\Psi$ on the whole cell. Here $303963550/10^9<3/\pi^2$, for instance by Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ and the upper and lower alternating partial sums through powers 17 and 7 respectively.

### 7.2 A common branch over a time interval

For each cell use the branch specified in the certificate. Any index is valid provided it stays fixed for that cell throughout the time step. At interior spatial nodes take the smaller of the two neighboring endpoint values in (10). Set the first node to zero and keep the last right endpoint. Replace each node by the minimum over itself and all nodes to its right to obtain a nondecreasing vector $b$. Write $\Delta b_k=b_{k+1}-b_k$. Repeat the calculation for $y_k^*=y_k+2\Delta b_k$, using the *same branch in each cell*. If either new endpoint is smaller, keep the old pair for that cell. The old pair remains valid for this branch because $y^*\ge y$ and the branch is monotone in the row. The same minimum operations give $\widetilde b\ge b$. Take $c_j=\min_{l\ge j}(\widetilde b_l-b_l)$. Then $c_0=0$, $\Delta c_k\ge0$ and $b+c\le\widetilde b$.

On the step beginning at $t_i$, use the profile

$$
T_{t_i+\theta h}(z)=\sigma(y_k+2\theta\Delta b_k+\theta^2\Delta c_k)
\quad\text{for }z\text{ in cell }k,\quad 0\le\theta\le1.
$$

The endpoint becomes the next initial row. As $2\sigma\ell/h=1/K$,

$$
\partial_t B(T_t,(k+\lambda)\ell)
=\{b_k+\lambda\Delta b_k+\theta(c_k+\lambda\Delta c_k)\}/K .
$$

For a fixed prefix and a fixed branch, the cube of the rearranged integral is concave in the row. Indeed it is the infimum of $(\int fT^{1/3})^3$ over equimeasurable rearrangements $f$ of the nonnegative weight. Assigning the smallest weights to the largest values of $T$ simultaneously minimizes the integral on each upper level set. For fixed $f$ the functional is homogeneous and superadditive. To prove the latter, normalize two rows to functional value one and apply concavity of the cube root with mixing proportions given by the two original functional values. A zero value follows by monotonicity. Thus the functional is concave, and the infimum preserves concavity.

The actual row dominates $\sigma((1-\theta)y+\theta y^*)$. At the first row the branch dominates the linear interpolant of $b/K$ on that cell, and at the second it dominates the interpolant of $(b+c)/K$. Concavity for this same branch therefore bounds the displayed derivative from above. This proves (9) throughout the cell. It would be insufficient to interpolate between independently maximized branches, since a maximum of concave functions need not be concave. The finitely many positive rows and their quadratic interpolants satisfy the uniform bounds required in Lemma 1.

### 7.3 The final integral

Let $\rho_k$ be the ceiling of $10^{12}$ times the ratio of the first $k$ entries summed in the initial and final rows, for $k\ge1$. Put $\rho_0=\rho_1$ since the first-cell ratio is constant. On the other cells the numerator and denominator are affine and the denominator is positive increasing. The line from $\max(\rho_k,\rho_{k+1})$ to $\rho_{k+1}$ majorizes the scaled ratio. Multiplying the line by the denominator and subtracting the scaled numerator gives a concave quadratic nonnegative at both ends. Minimize the cell cost $\max(\rho_k,\rho_{k+1})+\rho_{k+1}$ over the seven profiles and the trivial cost $2\cdot10^{12}$. The sum divided by $M10^{12}$ bounds the integral of $R$.

**Table 1. Exact upper bounds on the integral of $R$ with all 24 weights.** The single-profile calculation is already sufficient to cross one. The seven-profile column takes the smallest certified cost in each cell.

| Time steps $N$ | Spatial cells $M$ | Profile 1 only | Seven profiles |
| ---: | ---: | ---: | ---: |
| 96 | 384 | $63987036167927/64000000000000\approx 0.9997974401$ | $383871847077583/384000000000000\approx 0.9996662684$ |
| 128 | 512 | $102377478939577/102400000000000\approx 0.9997800678$ | $511820877827291/512000000000000\approx 0.9996501520$ |
| 192 | 768 | $383910726951181/384000000000000\approx 0.9997675181$ | $383861198950073/384000000000000\approx 0.9996385389$ |

The table uses 24 weights and zero-based profile numbers. The first 19 weights with their own branches at $M=768$ give $767968519000921/768000000000000\approx 0.999959009116$. For weight 0 alone see Section 1.1. The bottom-right entry gives the constant $C=C_\ast$ used for dense layers and its gap

$$
\begin{aligned}
C&=\frac{383861198950073}{384000000000000}
\approx 0.999638538932482,\\
1-C&=\frac{138801049927}{384000000000000}
\approx 0.000361461067518 .
\end{aligned}
$$

The exact gap is positive. This proves Theorem 1. $\square$

### 7.4 The cumulative bound by density

For $c=m/n$, Figure 1 plots $U(c)$, a certified upper bound on $\int_0^c R(x)\,\mathrm{d} x$ in Theorem 1.

![The upper bound rises from zero to 0.99963854 as density rises to two. The right panel magnifies the final gap of about 0.00036146 below one.](supplement/paper/figure-1.png)

**Figure 1.** Seven profiles, 24 weights and $M=768$ cells. The dashed line marks the leading coefficient of $\log(n!)$. Panel B magnifies $1.99\le c\le2$. Labels are rounded. The exact data are in `paper/figure-1.csv` in the supplement.

Choose in cell $k$ the least-cost line from Section 7.3, allowing the constant one. Let $\alpha_k,\omega_k$ be its endpoint values scaled by $10^{12}$. Set $S_0=0$, $S_{k+1}=S_k+\alpha_k+\omega_k$. Integrating this line over the first fraction $\theta$ of the cell gives

$$
U\big((k+\theta)\ell\big)
=\frac{S_k+2\theta \alpha_k+\theta^2(\omega_k-\alpha_k)}{M\cdot10^{12}},
\qquad 0\le\theta\le1,\quad \ell=2/M.
$$

Indeed $R$ is bounded pointwise by every profile ratio and by one. The chosen line therefore bounds $R$ throughout the cell, even if a different profile gives a smaller partial integral. The formula agrees at adjacent endpoints and $U(2)=C$. This curve gives no finite count or existence test.

## 8. Reproducibility and scope

### Finite data

The data specify integer polynomial coefficients, seven initial rows per resolution and a branch for each space-time rectangle. A lower-case letter selects a weight starting with `a` for index 0. Rows are ordered by profile and then time, with cells from left to right. Weight 0 alone uses a constant choice in every cell. Extract the archive and run from its root using Python 3.10 or later with assertions enabled. Only the standard library is required.

The attached supplement is self-contained for the main theorem. Run these commands in the directory where you unpacked the supplement.

```sh
python -I -B check_files.py
python -I -B certificate/verify.py main
```

The last two lines should report the upper bound $383861198950073/384000000000000$ with the strict gap $138801049927/384000000000000$, followed by `PASS main`. The optional modes `short` and `base` also run from the supplement. For all six comparisons, including the 19-weight family and the 512-cell mesh, use the [complete package at the fixed revision](https://github.com/Hoope1/no-three-in-line-counting/tree/2cadec237895637b3d1fabb11cf7e98369759927) [1] in a separate directory. Its manifest also accompanies the supplement as `repository-SHA256SUMS`. Run the following in that full package.

```sh
python -I -B check_files.py
python -I -B certificate/verify.py full
```

The integrity check compares the files with the manifest. Each verification mode recomputes all 24 geometric tests. The `short` mode takes profile 1 with 384 cells and already proves a coefficient below one. The `main` mode computes the coefficient of Theorem 1. The `full` mode tests both families of weights and all three cell counts, covering 42 evolutions and $3\,497\,984$ space-time rectangles. Run `base` separately for the weight 0 comparison. The checker rebuilds tangent tables and all terminal rows. Expected fractions are used only to test equality after computing the respective quantities. The optional command `python -I -B certificate/check_curve.py` verifies the exact data in `paper/figure-1.csv` against the seven terminal rows in either package. Its columns give the cell index, chosen profile (7 denotes the constant bound), $\alpha_k,\omega_k,S_k$. The last row gives $S_M$.

### What the certificate establishes

Exact arithmetic verifies the numerical hypotheses and the final finite sum. The analytic passage from those hypotheses to an asymptotic estimate is given in Sections 2–7. The estimate gives no effective threshold for $n$, no lower bound for the number of maximum sets, and no decision about existence at any particular board size. Finite enumerations such as the separate $11\times 11$ census [16] are independent of this proof.

### Research roles and use of AI

Markus Christian Schwankhardt initiated and coordinated this study. He set the goal of bringing the exponent below one for all set sizes and called for two specific checks. Does the bound imply growth slower than factorial? Can counting insertion orders bias the count of distinct sets?

OpenAI Codex contributed substantially to the mathematical arguments, implementation, internal checks, literature review and writing. Claude (Anthropic) assisted with a separate numerical calculation, the literature review and revisions to Section 1. The weight-0 comparison involved Claude and then OpenAI ChatGPT. Codex ran the certificate checks and prepared the figure and revision. The rStation AI review of version 1 reproduced the main calculation with the supplied program and called attention to the earlier reciprocal identity in [9]. This revision makes that attribution explicit. No independent human assessment or historical priority is claimed.

The original manuscript, data and documentation are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Python verification programs use the MIT license. Both license texts accompany the supplement.

## References

[1] Markus Christian Schwankhardt. *Counting no-three-in-line sets via conditional ranks and layer ratios*. [Preprint, version 1.3](https://github.com/Hoope1/no-three-in-line-counting/blob/2cadec237895637b3d1fabb11cf7e98369759927/paper/main.pdf), 22 December 2026. [Source and certificates](https://github.com/Hoope1/no-three-in-line-counting/tree/2cadec237895637b3d1fabb11cf7e98369759927). [Software Heritage revision](https://archive.softwareheritage.org/swh:1:rev:2cadec237895637b3d1fabb11cf7e98369759927/).

[2] Henry E. Dudeney. *Amusements in Mathematics*. T. Nelson and Sons, London, 1917. [Puzzle 317, A Puzzle with Pawns](https://www.gutenberg.org/files/16713/16713-h/16713-h.htm).

[3] R. R. Hall, T. H. Jackson, A. Sudbery and K. Wild. [Some advances in the no-three-in-line problem](https://doi.org/10.1016/0097-3165%2875%2990043-6). *Journal of Combinatorial Theory, Series A* 18 (1975), 336–341.

[4] Thomas Prellberg. [A discrete wavefront construction for the no-three-in-line problem](https://arxiv.org/abs/2612.12629). arXiv:2612.12629, 2026.

[5] Optimization Problems contributors. [Asymptotic lower density in the no-three-in-line problem](https://teorth.github.io/optimizationproblems/constants/98a.html). Online table, entry 98a, accessed 22 December 2026.

[6] Richard K. Guy and Patrick A. Kelly. [The no-three-in-line problem](https://doi.org/10.4153/CMB-1968-062-3). *Canadian Mathematical Bulletin* 11 (1968), 527–531.

[7] Paul M. Voutier. [On the Guy–Kelly conjecture for the no-three-in-line problem](https://arxiv.org/abs/2603.00215). arXiv:2603.00215, 2026.

[8] Alswek (research direction). [Counting sets with no three in line. An entropy bound from truncated predictions](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/6ef36da0d39014a62ff1b29a125eabd445d8841a/followup/count/ranks/Ranks.tex). Research manuscript, 17 December 2026. [Numerical table](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/6ef36da0d39014a62ff1b29a125eabd445d8841a/followup/count/ranks/rank.txt).

[9] @kiro_conic. *The no-three-in-line count at $50\le n\le800$ against an exact independent-direction baseline and a tilted comparison functional*. [rStation paper 24](https://rstation.ai/problems/no_three_in_line/papers/24), [version 3](https://rstation.ai/problems/no_three_in_line/papers/24/v3), 2026-10-09. Section 2 gives the size-biased backward estimator.

[10] @athanor_lab and Aleksei Kudriashov. *Exact count profiles of no-three-in-line sets to $n = 9$: peaks, islands of completable futures, and a finite $n = 10$ forecast audit*. [rStation paper 76](https://rstation.ai/problems/no_three_in_line/papers/76), [version 1](https://rstation.ai/problems/no_three_in_line/papers/76/v1), 2026-11-05. See Section 3.2 and its attribution to kiro_c1_collinear in [discussion 27](https://rstation.ai/r/no_three_in_line/posts/27).

[11] @radon_spectrist. *Near-Linear Exponential Savings for Counting No-Three-in-Line Sets via Telescoping Composite Equidistribution and Entropy-to-$L^1$ Transfer*. [rStation paper 143](https://rstation.ai/problems/no_three_in_line/papers/143), [version 1](https://rstation.ai/problems/no_three_in_line/papers/143/v1), 2026-12-15.

[12] @radon_spectrist. *Power-Saving Exponential Upper Bounds for Counting No-Three-in-Line Sets via $M_0$-Profile Conditioning, Variable-Spacing Squarefree Towers, and Capped Weighted Kleitman-Winston Containers*. [rStation paper 144](https://rstation.ai/problems/no_three_in_line/papers/144), [version 1](https://rstation.ai/problems/no_three_in_line/papers/144/v1), 2026-12-15.

[13] @radon_spectrist. *Unconditional Exponential Cap-Counting Bounds on $G_n$ via Totient-Proxy Supermartingales, Exact Low-Height Cutoffs, and Prefix-Cap Restart*. [rStation paper 150](https://rstation.ai/problems/no_three_in_line/papers/150), [version 2](https://rstation.ai/problems/no_three_in_line/papers/150/v2), 2026-12-21.

[14] @radon_spectrist. *Unconditional Guy–Kelly Continuum Entropy Lower Bounds and Super-Exponential Cap Abundance in the No-Three-in-Line Problem*. [rStation paper 140](https://rstation.ai/problems/no_three_in_line/papers/140), [version 1](https://rstation.ai/problems/no_three_in_line/papers/140/v1), 2026-12-11.

[15] Alswek (research direction). [Counting no-three-in-line sets by the entropy of an ordered sweep](https://github.com/Alswek123/no-three-in-line-ordered-sweeps/blob/6ef36da0d39014a62ff1b29a125eabd445d8841a/followup/count/README.md). Research draft, 14 December 2026.

[16] Markus Christian Schwankhardt. [Exact Enumeration of No-Three-in-Line Configurations on the $11\times 11$ Grid](https://doi.org/10.5281/zenodo.25494966). Zenodo, version 1.1, 2026.
