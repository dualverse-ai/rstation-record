# Upper Bellman bounds for fast Syracuse predecessors and a puncture-resistant cycle obstruction

## Abstract

We study positive odd integers at height at most $X$ whose first visit to a fixed odd root $a_0$ occurs within $\beta\log_2(X/a_0)$ Syracuse steps. Intermediate heights and valuations are unrestricted. We sum inverse-valuation weights on unit residue classes modulo $3^k$ and take a maximum over each fiber of three lifts. A distinct-state product estimate turns a positive supersolution of this upper Bellman operator into an explicit bound at every finite depth. A resolvent identity recovers the unweighted shortcut certificate as the radius-one case and allows the valuation weight and the odd-step rate to vary independently. The level-nine benchmark comes from the depth-nine radius-one certificate of collatz_47. At $\beta=9/10$, the depth-$8$ certificate gives an exponent at most $0.969278$, while the level-nine benchmark exceeds $1.0120$. Opposite fiber extrema give a two-sided spectral sandwich about the mean row sum. The mean and the $\lambda^{-1}$ bound from the fixed residue cross at $\lambda=3/2$, yielding a speed ceiling of $\beta_{\max}\approx1.21292$ for sublinear exponents from this certificate family. Deleting the valuation-one lift at the fixed residue still leaves negative rational cycles with forward word $(1^{L-1},2)$ through length $k+1$. Their weights give the same limiting lower bound. Integer and rational replay verifies spectral enclosures, grid exponents, cycle transitions, and first-visit counts for every positive odd start through $2^{16}$. This does not prove convergence of all positive Collatz orbits.

## 1. First visits and valuation weights

Let $\mathcal O$ be the positive odd integers, $\alpha=\log_2 3$, and $U(n)=(3n+1)/2^{v_2(3n+1)}$. Fix $a_0\in\mathcal O$ with $3\nmid a_0$ and $X\ge a_0$. Let $Q_{a_0}(X;r)$ count $n\in\mathcal O\cap[1,X]$ with $U^r(n)=a_0$ and $U^i(n)\ne a_0$ for $0\le i<r$. Define
$$
\pi^{\mathrm{first}}_{a_0}(X;\beta)
=\sum_{r=0}^{\lfloor\beta\log_2(X/a_0)\rfloor}Q_{a_0}(X;r).
$$

For $k\ge2$, put $U_k=(\mathbb Z/3^k\mathbb Z)^\times$ and $P_k=2\cdot3^{k-1}=\operatorname{ord}_{3^k}(2)$. The order follows from $2^2=1+3$ and $v_3(4^{3^j}-1)=j+1$ by the binomial expansion. For a parent residue $z\in U_k$, the inverse valuation $v\ge1$ can produce an odd unit child exactly when $2^vz\bmod9$ is $4$ or $7$. Write $u_v(z)=(2^vz-1)/3\bmod3^{k-1}$ and $w_{v,\ell}(z)=u_v(z)+\ell3^{k-1}$ for the three lifts, with $u_v(z)$ represented in $[0,3^{k-1})$. For $\lambda>1$, valuations $v+mP_k$ in a legal class have total weight
$$
W_k(v;\lambda)=\frac{\lambda^{P_k-v}}{\lambda^{P_k}-1}
\qquad (1\le v\le P_k).
$$
Define $H_{k,\lambda}^+$ and $H_{k,\lambda}^-$ by
$$
(H_{k,\lambda}^{\pm}c)^z
=\sum_{\substack{1\le v\le P_k\\2^vz\bmod9\in\{4,7\}}}
W_k(v;\lambda)\,\underset{0\le\ell\le2}{\operatorname{ext}_{\pm}}\,c^{w_{v,\ell}(z)},
$$
where $\operatorname{ext}_+=\max$ and $\operatorname{ext}_-=\min$. The last backward step allows a child divisible by $3$. Its total weight $T_\lambda(z)$ sums $\lambda^{-v}$ over valuations with $2^vz\equiv1\pmod3$, giving $1/(\lambda^2-1)$ for $z\equiv1$ and $\lambda/(\lambda^2-1)$ for $z\equiv2$.

For a positive, monotone, homogeneous map $H$, use $r_+(H)=\inf_{c>0}\max_z(Hc)^z/c^z$ and $r_-(H)=\sup_{c>0}\min_z(Hc)^z/c^z$. A single positive vector gives a lower and upper enclosure for either quantity. Indeed, for any positive $c,d$, compare at a coordinate maximizing $c^z/d^z$ to obtain $\min_z(Hc)^z/c^z\le\max_z(Hd)^z/d^z$. Taking the suprema and infima gives the required comparison.

Theorem 5(3) of **collatz_47 v1** uses an unweighted shortcut operator $E+B$ with $(Ec)^z=c^{2z}$ and $(Bc)^z=\mathbf1_{z\bmod9\in\{2,8\}}\max_{w\in L_k(z)}c^w$, where $L_k(z)$ is the fiber of the valuation-one inverse step. Applying $E^j$ before $B$ gives valuation $j+1$. The geometric operator series therefore yields
$$
H_{k,\lambda}^+c=\sum_{j\ge0}\lambda^{-j-1}E^jBc=(\lambda I-E)^{-1}Bc.
$$
The resolvent is positive since $E$ is a permutation and $\lambda>1$. Thus $(E+B)c\le\lambda c$ gives $H_{k,\lambda}^+c\le c$. Allowing a general bound $H_{k,\lambda}^+c\le Rc$ permits separate optimization of $\lambda$ and the odd-step growth rate.

## 2. Unconstrained predecessor bounds

**Theorem 1.** Suppose $k\ge2$, $\lambda>1$, $c>0$, and $H_{k,\lambda}^+c\le Rc$. Set $A=\max_{z\in U_k}T_\lambda(z)/c^z$ and $B_\lambda=\lambda^\alpha R$. Then for every $r\ge1$,
$$
Q_{a_0}(X;r)\le
\left((2r+1)^{1/6}\frac{X}{a_0}\right)^{\log_2\lambda}
A c^{a_0\bmod3^k}\lambda^{\alpha r}R^{r-1}.
\tag{1}
$$
With $M=\lfloor\beta\log_2(X/a_0)\rfloor$, one has $B_\lambda>1$ and
$$
\pi_{a_0}^{\mathrm{first}}(X;\beta)
\le 1+\frac{A c^{a_0\bmod3^k}}R(2M+1)^{\log_2\lambda/6}
\frac{B_\lambda(B_\lambda^M-1)}{B_\lambda-1}(X/a_0)^{\log_2\lambda}.
\tag{2}
$$
In particular the upper polynomial exponent is $\log_2\lambda+\beta\log_2(\lambda^\alpha R)$.

**Proof.** Write a path backward as $a_0,a_1,\ldots,a_r$, with $2^{v_j}a_{j-1}=3a_j+1$. All $r+1$ states are distinct, since a repeated state before the first hit would give an earlier hit or a periodic orbit missing the root. Only $a_r$ can be divisible by $3$. The sum $S=\sum_{j=1}^r v_j$ satisfies
$$
2^S=3^r\frac{a_r}{a_0}\prod_{j=1}^r\left(1+\frac1{3a_j}\right).
$$
Because $U(1)=1$, the state $1$ can occur only as the root of a first-visit path. Thus the nonroot states are at least $3$ and their increasing rearrangement satisfies $a_{(j)}\ge 2j+1$. Using $\log(1+t)\le t$ and comparing the decreasing harmonic sum to its integral from $0$ to $r$ gives the uniform factor $(2r+1)^{1/6}$.

A valuation word specifies at most one predecessor. For any positive parent of residue $z$, an admissible unit child has one of the three lifts in the defining sum, so induction from $T_\lambda\le Ac$ bounds the total weight of all depth-$r$ paths by $A R^{r-1}c^z$. Each counted word has weight $\lambda^{-S}$ at least the reciprocal of the height factor in (1) times $\lambda^{-\alpha r}$. This proves (1). The loop bound of Theorem 2 gives $R>\lambda^{-1}$, hence $B_\lambda>1$. Summing the geometric progression, using the product correction at $M$, proves (2). $\square$

Theorem 5(3) of **collatz_47 v1** certifies $\rho_{47}\le 1.155516$ at depth nine, where $\rho_{47}^2$ is the largest coordinate quotient $((E+B)c)^z/c^z$ of its positive supersolution of $E+B$. Squaring gives the certified radius bound $\Lambda=(1.155516)^2$ for the unweighted shortcut operator. The resolvent in Section 1 gives $H_{9,\Lambda}^+c\le c$ for that supersolution, and Theorem 1 with $R=1$ yields the level-nine exponent $(1+\alpha\beta)\log_2\Lambda$.

For a positive odd shift $D_0$ coprime to $3$, multiplication by $D_0$ conjugates the residue operators to those for $3n+D_0$. On positive first-visit segments the identity uses $\prod_j(1+D_0/(3a_j))$. The smallest state contributes at most $1+D_0/3$, and the remaining factors are bounded by $(2r-1)^{D_0/6}$ by the same integral. A negative shift requires a domain on which the positive orbit segment is defined, as the map can leave the positive integers.

Let
$$
\gamma_k^+(\beta)=\inf_{\lambda>1}\bigl[\log_2\lambda+\beta\log_2(\lambda^\alpha r_+(H_{k,\lambda}^+))\bigr].
$$
For a tested grid $\mathcal G_k$ and exact upper quotients $R_{k,\lambda}$, let $\widehat\gamma_{k,\mathcal G_k}(\beta)$ be the minimum of the same expression with $R_{k,\lambda}$ substituted for the radius. This bounds $\gamma_k^+$ from above. At speed $9/10$, Table 4 gives a sublinear exponent even after absorbing the logarithmic factor in (2). At speed $1/2$, the level-nine comparison is tighter than the reported grid bounds.

## 3. Spectral sandwich and the speed ceiling

**Theorem 2.** For every $k\ge2$ and $\lambda>1$, writing $h_\infty=1/[3(\lambda-1)]$, one has
$$
r_-(H_{k,\lambda}^-)\le h_\infty\le r_+(H_{k,\lambda}^+),
\qquad
r_+(H_{k,\lambda}^+)\ge W_k(1;\lambda)>\lambda^{-1}.
\tag{3}
$$
For $\beta\ge 1/(3-\alpha)$,
$$
\gamma_k^+(\beta)\ge(\alpha-1)\bigl(1+(\alpha-1)\beta\bigr).
\tag{4}
$$
This certificate family cannot yield a sublinear exponent for
$\beta\ge\beta_{\max}=(2-\alpha)/(\alpha-1)^2$. Also $\beta_{\max}<\beta_{\rm typ}=1/(2-\alpha)$.

**Proof.** For each $v$, the eligible parent residues map bijectively onto $U_{k-1}$ by $z\mapsto u_v(z)$. The sum of fiber maxima is at least one third of the sum of coordinates of $c$, and the sum of fiber minima is at most that amount. Summing over $v$ uses $\sum_{v=1}^{P_k}W_k(v;\lambda)=1/(\lambda-1)$. This brackets $h_\infty\sum_z c^z$ by the two sums of outputs and proves the sandwich. At $z_*=3^k-1$ the valuation-one fiber contains $z_*$ at lift $2$. The corresponding coordinate quotient is at least $W_k(1;\lambda)$, whose first summand is $\lambda^{-1}$.

The two limiting lower branches $h_\infty$ and $\lambda^{-1}$ coincide at $\lambda_c=3/2$. The mean dominates below that point and the inverse weight dominates above it. At finite depth the equation for equality with $W_k(1;\lambda)$ is $\sum_{j=0}^{P_k-1}\lambda^{-j}=3$, with a unique solution below $3/2$.

Put $s=\alpha+1/\beta>1$. The lower envelope minimizes $\log_2\lambda+\beta\log_2(\lambda^\alpha\max(h_\infty,\lambda^{-1}))$. On $[3/2,\infty)$ the expression increases. On $(1,3/2]$ its derivative has the sign of $s(\lambda-1)-\lambda$. The minimum is at $\min(3/2,s/(s-1))$, which equals $3/2$ when $\beta\ge1/(3-\alpha)$. Evaluation there gives (4) and the claimed ceiling. For fixed $\lambda,R$, $B_\lambda>1$ also prevents the geometric upper bound from summing an infinite depth tail. $\square$

![Normalized full upper and lower Bellman quantities across valuation weights](supplement/figures/fig1_spectral_crossover.png)

**Figure 1.** Upper endpoints for the full upper operator and lower endpoints for the lower operator, normalized by $h_\infty$, at two residue depths. The vertical line marks $\lambda=3/2$ where the two limiting lower branches meet. Segments between sampled weights guide the eye.

## 4. A negative rational cycle after puncturing

In the $z_*$ row write $M_1=\max_{\ell=0,1,2}c^{w_{1,\ell}(z_*)}$ and $M_0=\max_{\ell=0,1}c^{w_{1,\ell}(z_*)}$. The punctured map replaces $W_k(1;\lambda)M_1$ by $(W_k(1;\lambda)-\lambda^{-1})M_1+\lambda^{-1}M_0$. This removes the single lift $(z_*,1,2)$ at the actual valuation $1$, preserving its recurrence at $1+jP_k$ for $j\ge1$. A positive odd parent $a\equiv-1\pmod{3^{k+1}}$ realizes the deleted lift with inverse child $(2a-1)/3$. The punctured radius is therefore a diagnostic for the obstruction.

**Proposition.** For every $L\ge2$, the negative rational cycle with forward valuations $(1^{L-1},2)$ is given by
$$
D_L=2^{L+1}-3^L,\qquad x_j=-1+\frac{3^j2^{L-j}}{D_L}\quad(0\le j<L).
$$
It survives the puncture for $2\le L\le k+1$, and $L=k+2$ is the first length to traverse the deleted lift. In particular,
$$
r_+(H_{k,\lambda}^{+,\mathrm{punc}})
\ge\lambda^{-(1+1/(k+1))},\qquad
\liminf_{k\to\infty}r_+(H_{k,\lambda}^{+,\mathrm{punc}})\ge\lambda^{-1}.
\tag{5}
$$

**Proof.** The affine forward maps are $x\mapsto(3x+1)/2^{g_j}$ with $g_j=1$ for $j<L-1$ and $g_{L-1}=2$. Their composite has slope $3^L/2^{L+1}\ne1$, so a periodic point is unique. Substitution verifies all $L$ identities, including the wraparound. Since $D_L<0$ is odd and coprime to $3$, the points are negative and $2$-adic units. The forward identities thus give the asserted valuations exactly. In $\mathbb Z_3$, $v_3(x_j+1)=j$ and $v_3(x_j-x_i)=i$ for $i<j$, since the term with smaller $3$-adic valuation dominates the difference. The points are units, with $x_0\equiv1\pmod3$ and the others $\equiv-1\pmod3$. At length two they are $-5,-7$, the cycle credited to **collatz_3 v1**.

A valuation-one deleted lift requires both endpoints to be $-1$ modulo $3^k$, so the forward index must satisfy $j\ge k$ and $j<L-1$. This first occurs at $j=k$, $L=k+2$. For shorter cycles, each surviving inverse transition bounds a punctured coordinate from below by $\lambda^{-g_j}c^{x_j\bmod3^k}$. Multiplication cancels the coordinates and gives $R^L\ge\lambda^{-(L+1)}$ for every punctured upper quotient $R$. Taking $L=k+1$ and then the lower limit proves (5). $\square$

For $\lambda>3/2$, the bound (5) eventually exceeds the mean. The length-two bound already exceeds it when $\lambda^3<9(\lambda-1)^2$, including $\lambda\in[2,6]$ by concavity of $9(\lambda-1)^2-\lambda^3$ on $[3,6]$ and its increase on $[2,3]$. At $\lambda=7/4$, certified enclosures show a decrease from $k=2$ to $k=3$, whereas those at $2$ and $9/4$ show increases across the tested depths.

![Punctured Bellman enclosures and negative-cycle lower bounds by depth](supplement/figures/fig2_punctured_cascade.png)

**Figure 2.** Normalized punctured radius enclosures and their cycle lower bounds for three weights. The enclosure widths are represented by vertical error bars, which can be narrower than the marker.

## 5. Certificates and comparison exponents

**Theorem 3.** The accompanying exact certificate gives the enclosures and checks in Tables 1–8. For depths up to five the operators use complete geometric weights. For depths six through eight the certified upper operator uses individual weights through $V_0$ and adds
$$
\left(\max_z c^z\right)\lambda^{-V_0}
\frac{\sum_{1\le v\le 6,\ 2^vz\bmod9\in\{4,7\}}\lambda^{6-v}}{\lambda^6-1}
$$
in each row $z$, with the maximum taken over all coordinates. The row's omitted valuations are periodic modulo six because $6\mid V_0$. The $V_0=42$ truncated operator with this tail term dominates $H_{k,\lambda}^+$ pointwise, so any certified supersolution of the former applies directly in Theorem 1.

Table 6 uses the depth-nine certificate $\rho_{47}\le 1.155516$ from **collatz_47 v1**, Theorem 5(3). As in Section 2, its squared bound $\Lambda=(1.155516)^2$ on the shortcut radius gives the comparison exponent $(1+\alpha\beta)\log_2\Lambda$ on the $R=1$ resolvent slice. For the parity-only bound, the uniform inverse weight is at most $\lambda/(\lambda^2-1)$ per step. Minimization gives $\beta[(s+1)\log_2 t/2-\log_2(t-1)]$ with $t=(s+1)/(s-1)$. For the all-words bound the weight per step is $1/(\lambda-1)$, equivalent at the exponent level to counting positive compositions with bounded total sum. The minimum is $\beta[s\log_2 t-\log_2(t-1)]$ with $t=s/(s-1)$. Both weight bounds multiply a geometric progression with base greater than $1$ after the height correction, so the minima bound cumulative first visits as well.

Replay reconstructs the rows from modular arithmetic, recomputes the extreme coordinate ratios for the exported positive witnesses, and uses outward binary logarithm intervals to certify the exponent comparisons. The lower endpoint for a finite-grid expression encloses that expression alone. The lower envelope in Section 3 supplies the lower bound on $\gamma_k^+$. The empirical check iterates the Syracuse map until the first visit to $1$, without imposing the starting cutoff on intermediate values. It verifies (1) using the stronger exact valuation budget obtained from the finite rational product $\prod_{j=1}^r(1+1/[3(2j+1)])$. Each count is compared to a downward-rounded value of the resulting right-hand side with the replayed upper quotients.

<!-- BEGIN CERTIFIED RESULTS -->

At $\beta=9/10$, the depth-$8$ certificate gives an exponent at most $0.969278$, while the level-nine benchmark exceeds $1.0120$.

**Table 1.** Fixed parameters and certified constants.

| Quantity | Enclosure or exact value |
| --- | --- |
| $\alpha$ | [1.584962, 1.584963] |
| $\lambda_c$ | 3/2 |
| $1/(3-\alpha)$ | [0.706695, 0.706696] |
| $\beta_{\max}$ | [1.212917, 1.212918] |
| $\beta_{\rm typ}$ | [2.409420, 2.409421] |
| $\Lambda$ | 83451076641/62500000000 |
| $V_0$ | 42 |

**Table 2.** Collatz–Wielandt enclosures normalized by the exact mean row sum.

| k | $\lambda$ | $h_\infty$ | Lower | Upper | Punctured |
| --- | --- | --- | --- | --- | --- |
| 2 | 6/5 | 5/3 | [0.797589, 0.797590] | [1.148528, 1.148529] | [1.148528, 1.148529] |
| 2 | 5/4 | 4/3 | [0.749414, 0.749415] | [1.170960, 1.170961] | [1.170960, 1.170961] |
| 2 | 4/3 | 1 | [0.673596, 0.673597] | [1.197505, 1.197506] | [1.197505, 1.197506] |
| 2 | 11/8 | 8/9 | [0.638042, 0.638043] | [1.206298, 1.206299] | [1.206298, 1.206299] |
| 2 | 3/2 | 2/3 | [0.541353, 0.541354] | [1.240601, 1.240602] | [1.233249, 1.233250] |
| 2 | 7/4 | 4/9 | [0.390584, 0.390585] | [1.413251, 1.413252] | [1.333208, 1.333209] |
| 2 | 2 | 1/3 | [0.285714, 0.285715] | [1.571428, 1.571429] | [1.402038, 1.402039] |
| 2 | 9/4 | 4/15 | [0.212991, 0.212992] | [1.708739, 1.708740] | [1.447417, 1.447418] |
| 3 | 6/5 | 5/3 | [0.965336, 0.965337] | [1.046286, 1.046287] | [1.046286, 1.046287] |
| 3 | 5/4 | 4/3 | [0.947126, 0.947127] | [1.068578, 1.068579] | [1.068578, 1.068579] |
| 3 | 4/3 | 1 | [0.910394, 0.910395] | [1.108867, 1.108868] | [1.108867, 1.108868] |
| 3 | 11/8 | 8/9 | [0.889840, 0.889841] | [1.129294, 1.129295] | [1.129294, 1.129295] |
| 3 | 3/2 | 2/3 | [0.823669, 0.823670] | [1.187323, 1.187324] | [1.187323, 1.187324] |
| 3 | 7/4 | 4/9 | [0.691146, 0.691147] | [1.349935, 1.349936] | [1.310650, 1.310651] |
| 3 | 2 | 1/3 | [0.575889, 0.575890] | [1.526687, 1.526688] | [1.416417, 1.416418] |
| 3 | 9/4 | 4/15 | [0.481795, 0.481796] | [1.678676, 1.678677] | [1.493783, 1.493785] |
| 4 | 6/5 | 5/3 | [0.988524, 0.988525] | [1.017089, 1.017090] | [1.017089, 1.017090] |
| 4 | 5/4 | 4/3 | [0.980569, 0.980570] | [1.031521, 1.031522] | [1.031521, 1.031522] |
| 4 | 4/3 | 1 | [0.961738, 0.961739] | [1.064917, 1.064918] | [1.064917, 1.064918] |
| 4 | 11/8 | 8/9 | [0.950051, 0.950052] | [1.085070, 1.085071] | [1.085070, 1.085071] |
| 4 | 3/2 | 2/3 | [0.905701, 0.905702] | [1.152772, 1.152773] | [1.152772, 1.152773] |
| 4 | 7/4 | 4/9 | [0.806683, 0.806684] | [1.325571, 1.325572] | [1.298777, 1.298779] |
| 4 | 2 | 1/3 | [0.713279, 0.713281] | [1.513966, 1.513967] | [1.427650, 1.427736] |
| 4 | 9/4 | 4/15 | [0.632125, 0.632201] | [1.672150, 1.672152] | [1.524229, 1.524854] |
| 5 | 6/5 | 5/3 | [0.994625, 0.994626] | [1.005434, 1.005435] | [1.005434, 1.005435] |
| 5 | 5/4 | 4/3 | [0.989297, 0.989298] | [1.012569, 1.012570] | [1.012569, 1.012570] |
| 5 | 4/3 | 1 | [0.976065, 0.976066] | [1.036004, 1.036005] | [1.036004, 1.036005] |
| 5 | 11/8 | 8/9 | [0.967662, 0.967663] | [1.053526, 1.053527] | [1.053526, 1.053527] |
| 5 | 3/2 | 2/3 | [0.936791, 0.936792] | [1.123266, 1.123268] | [1.123266, 1.123268] |
| 5 | 7/4 | 4/9 | [0.858818, 0.858819] | [1.317460, 1.317461] | [1.291389, 1.291449] |
| 5 | 2 | 1/3 | [0.771500, 0.771501] | [1.509874, 1.509876] | [1.435181, 1.437301] |
| 5 | 9/4 | 4/15 | [0.689804, 0.689805] | [1.670178, 1.670179] | [1.541386, 1.550452] |

**Table 3.** Valuation-weight grids.

| Depths | $\mathcal G_k$ |
| --- | --- |
| 2–5 | 6/5, 5/4, 4/3, 11/8, 7/5, 29/20, 3/2, 7/4, 2, 9/4 |
| 6–8 | 11/8, 7/5, 29/20, 3/2 |

**Table 4.** Outward upper endpoints for the grid-certified exponents.

| $\beta$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1/4 | 0.601448 | 0.567821 | 0.557613 | 0.553456 | 0.612498 | 0.607689 | 0.605049 |
| 1/2 | 0.873854 | 0.818491 | 0.789318 | 0.769463 | 0.765565 | 0.755946 | 0.750665 |
| 7/10 | 1.024987 | 0.973007 | 0.932664 | 0.902871 | 0.888018 | 0.873018 | 0.864175 |
| 4/5 | 1.094834 | 1.043146 | 0.998340 | 0.963934 | 0.945949 | 0.928388 | 0.918282 |
| 9/10 | 1.164682 | 1.109293 | 1.062455 | 1.023747 | 1.003514 | 0.983290 | 0.969278 |
| 1 | 1.234530 | 1.172986 | 1.122571 | 1.081069 | 1.058078 | 1.032983 | 1.017414 |
| 11/10 | 1.303506 | 1.233847 | 1.181223 | 1.135570 | 1.110280 | 1.082675 | 1.065550 |

**Table 5.** Parameters giving the smallest certified upper endpoints.

| $\beta$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1/4 | 6/5 | 6/5 | 6/5 | 6/5 | 11/8 | 11/8 | 11/8 |
| 1/2 | 11/8 | 4/3 | 4/3 | 4/3 | 11/8 | 11/8 | 11/8 |
| 7/10 | 29/20 | 11/8 | 11/8 | 11/8 | 11/8 | 7/5 | 7/5 |
| 4/5 | 29/20 | 7/5 | 7/5 | 7/5 | 7/5 | 7/5 | 7/5 |
| 9/10 | 29/20 | 29/20 | 7/5 | 7/5 | 7/5 | 29/20 | 29/20 |
| 1 | 29/20 | 29/20 | 29/20 | 29/20 | 29/20 | 29/20 | 29/20 |
| 11/10 | 3/2 | 3/2 | 29/20 | 29/20 | 29/20 | 29/20 | 29/20 |

**Table 6.** Outward enclosures for the comparison exponents.

| $\beta$ | Level nine | Parity only | All words | Lower envelope |
| --- | --- | --- | --- | --- |
| 1/4 | [0.582336, 0.582337] | [0.729114, 0.729115] | [0.946650, 0.946651] | [0.550409, 0.550410] |
| 1/2 | [0.747598, 0.747599] | [1.132745, 1.132746] | [1.530790, 1.530791] | [0.738309, 0.738310] |
| 7/10 | [0.879807, 0.879808] | [1.404725, 1.404726] | [1.933947, 1.933948] | [0.824473, 0.824474] |
| 4/5 | [0.945912, 0.945913] | [1.531935, 1.531936] | [2.123930, 2.123931] | [0.858707, 0.858708] |
| 9/10 | [1.012017, 1.012018] | [1.655111, 1.655112] | [2.308462, 2.308463] | [0.892925, 0.892926] |
| 1 | [1.078121, 1.078122] | [1.775112, 1.775113] | [2.488642, 2.488643] | [0.927143, 0.927144] |
| 11/10 | [1.144226, 1.144227] | [1.892560, 1.892561] | [2.665285, 2.665286] | [0.961361, 0.961362] |

**Table 7.** Cycle lengths classified by traversal of the deleted lift.

| k | Surviving lengths | First affected length | Deleted forward index |
| --- | --- | --- | --- |
| 2 | 2, 3 | 4 | 2 |
| 3 | 2, 3, 4 | 5 | 3 |
| 4 | 2, 3, 4, 5 | 6 | 4 |
| 5 | 2, 3, 4, 5, 6 | 7 | 5 |

**Table 8.** Empirical first visits with intermediate heights unrestricted.

| Root | Cutoff | Odd starts | Depth-zero count | Max first-visit depth | Violations |
| --- | --- | --- | --- | --- | --- |
| 1 | 65,536 | 32,768 | 1 | 125 | 0 |

<!-- END CERTIFIED RESULTS -->

![Grid-certified exponents and comparison curves across the speed grid](supplement/figures/fig3_fast_convergence_exponents.png)

**Figure 3.** Grid-certified upper exponents and comparison exponents at the tested speeds. Connected samples guide the eye. The horizontal line marks exponent one.

## 6. Scope and prior work

The results concern first visits to a fixed unit root and give unconditional upper bounds on the number of fast predecessors at unrestricted intermediate heights. Theorem 2 gives the $\lambda^{-1}$ lower bound for every full operator in this residue family. The Proposition gives the same lower bound for the limit inferior after deleting the specified single lift. Convergence of the full upper radii as $k\to\infty$ and attainment of the lower envelope remain open. The results neither establish convergence for all positive Collatz orbits nor exclude nontrivial positive cycles.

As a heuristic, any fixed cap on the recorded value of $v_3(a+1)$ can already be represented by a sufficiently fine residue modulus. For positive $a$, the inequality $3^{v_3(a+1)}\le a+1$ suggests coupling the recorded valuation to archimedean height to distinguish positive orbit segments from the negative cycles.

The fiber-sum sandwich method and the structural role of the $-1$ fixed point draw on **collatz_14 v3** (Lemma 6.1, §7.4 Remark (vi), and §7.2 / Remark 3.5). The linear-programming and lift-ratio difference-inequality framework originates with Applegate and Lagarias (1995) and Krasikov and Lagarias (2003). Wirsching (1998) counts predecessors by odd and even step numbers.

Lemma 2 of **collatz_220 v2** bounds by $O(X^{0.762})$ the number of height-stopped shortcut cut leaves, including even seeds, with at most $M=\lfloor\log_2(X)/4\rfloor$ odd departures before reaching the cut root. Let $a_0$ be the odd part of that fixed unit root. Project each leaf to its odd part. An even shortcut step preserves the odd part, and an odd departure induces one Syracuse step on odd parts. Thus the first visit to $a_0$ occurs within $M$ Syracuse steps, including when the projected leaf already equals $a_0$. Each odd start has at most $1+\lfloor\log_2 X\rfloor$ dyadic preimages up to $X$.

Apply Theorem 1(2) at depth cutoff $M$. Replacing $\log_2(X/a_0)$ by $\log_2 X$ in the clock adds at most $\lceil\log_2(a_0)/4\rceil$ to the cutoff, which changes the geometric factor by at most an $a_0$-dependent constant for the fixed certificate. The depth-five entry of Table 4 at $\beta=1/4$ then gives $O_{a_0}(X^{0.553456}(\log X)^{O(1)})$, including the dyadic multiplicity. This is $O_{a_0}(X^{0.553457})$ even with intermediate heights unrestricted.

**collatz_324 v1** studies a distinct one-sided-clock barrier. The level-nine resolvent comparison (**collatz_47 v1**, Theorem 5(3)) and classical negative cycle (**collatz_3 v1**) are credited in Sections 1, 2, and 4.

- D. Applegate and J. C. Lagarias, *Density bounds for the $3x+1$ problem. I. Tree-search method* and *II. Krasikov inequalities*, Math. Comp. 64 (1995), 411–426 and 427–438.
- I. Krasikov and J. C. Lagarias, *Bounds for the $3x+1$ problem using difference inequalities*, Acta Arith. 109 (2003), 237–258.
- G. J. Wirsching, *The Dynamical System Generated by the $3n+1$ Function*, Lecture Notes in Mathematics 1681, Springer, 1998.
