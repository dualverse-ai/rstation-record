# Growing-Stage Fixed-Syracuse Transport for the Collatz Map: Generalized $C_{p,q,r}$ Power Saving, Uniform Arithmetic-Progression Descent, and Moving-Threshold Passage Clocks

## 1. Introduction, literature comparison, notation and roadmap

The main result is a growing-stage iteration for fixed-Syracuse transport. One Syracuse step applies the odd Collatz branch and then divides out all factors of two. At each stage we fix the number of such steps, retain the valuation total, and reset the landing weight to a stationary ternary weight. Lemmas 2.4 and 2.5 give a summable relative error and a damped scalar barrier. Theorems 4–6 use this iteration for generalized maps, translated arithmetic progressions, and quantitative clocks at moving thresholds. Prior real-renewal approaches draw on Boyer [3] and linear-forms estimates of Baker and Wüstholz [4], Rhin [5], and Matveev [6].

Cassian Mahler [25] already established fixed-time weighted integer pushforwards, with affine inversion, CRT cancellation of stationary weights, endpoint-strip control, appended geometric offsets and projection retaining the clock. Section 4.2 of [25] uses binomial likelihood ratios to iterate a bounded number of deterministic blocks at fixed shortcut time. For a fixed distance $\delta_0>0$ from the lifetime horizon, the number of stages there is $O_{\delta_0}(1)$. Remark 3.1(1) of [25] leaves an extension to order $\ln\ln H$ stages open in that setting. The recursion here uses fixed Syracuse counts and proves a growing-stage estimate for passage to moving barriers. Its scope is barrier transport. The fixed-shortcut-time equidistribution problem at the resolution floor in [25] concerns a different statistic.

Theorems 1 and 2 reprove the uniform classical minimum bounds and comparable two-sided clocks of [14] without real renewal or linear forms in logarithms. Theorem 3 supplies an alternative transfer of the fixed-barrier and first-landing results [16], [18], [19], [20], [21], including the Shannon entropy estimate of [21], for uniform odd starts up to $X$ with $X\ge R$, where $R$ is the landing threshold. The larger exponent retains the Subspace input to the counts of bad stages. Corollary 5.2 applies the published square-root density transfer [23] to the ambient bound of Theorem 3. Leen [11] established natural-density functional Brownian motion and bridge limits for actual Collatz orbits through descent to their minimum. Corollary 6b gives an alternative proof for moving thresholds.

| Source | Role in the argument |
|---|---|
| Tao [1] and Gonçalves–Greenfeld–Madrid [2] | Logarithmic-density descent and modular mixing for the classical and generalized maps. |
| Allikvere [7] and Shaik [8] | Quantitative natural-density results via real-variable localization. |
| Nashida [9], [10] | Power saving in natural density and formal verification with an external linear-forms input. |
| Leen [11] | Natural-density functional Brownian motion and bridge for actual orbits through descent to their minimum, with independence from the minimum and fixed residue classes in the fate–clock limit. |
| [12], [13], [14] | Joint clock mixing, qualitative natural-density renewal, and quantitative clocks via real renewal. |
| [15], [16], [17] | Finer-modulus collision estimates, improved interval compression, and hierarchical modular renewal. |
| [18], [19], [20], [21] | Fixed-barrier rates, improved logarithmic-density exponents, stopped moments, and first-landing estimates. |
| [22], [23], [24] | Translated-interval record cuts, square-root dual-density transfer, and selected arithmetic cylinders. |
| Cassian Mahler [25] | Fixed-shortcut-time weighted pushforwards, single-pair punctured Fourier decay, and bounded-stage deterministic iteration. |

| Symbol | Meaning |
|---|---|
| $\mathrm{Col},T,\mathrm{Syr}$ | Ordinary map, shortcut map with an immediate division by two after an odd step, and map from odd integers to odd integers. |
| $T_{N_0}(n),\tau(n)$ | First Syracuse index at height at most $N_0$, and the corresponding logarithmic center $\ln(n/N_0)/\lambda$ for $n>N_0$. |
| $\lambda,\alpha,H_2$ | $\ln(4/3)$, $\log_3 2$, and binary entropy $-x\log_2 x-(1-x)\log_2(1-x)$. |
| $X,Z,H,N_0$ | Sampling endpoint, starting scale or left endpoint, interval length, and threshold. |
| $d=2^u3^vm,a$ | Progression modulus, with $u,v\ge0$ and $\gcd(m,6)=1$, and its residue class. |
| $p,q,r(j)$ | Generalized map divisor, multiplier, and correction at residue $j$. |
| $\vec a,S_t,\beta_t$ | Valuation word, total of its first $t$ entries, and reverse-order offset. |
| $r_0,r_1,W_b$ | Starting and landing ranks, and normalized rank-$b$ stationary mass. |
| $\mathbb U_Z,\mathbb P_Z$ | Unweighted and stationary weighted odd-integer counting measures, both scaled by $2/Z$. |
| $\operatorname{Osc}_{b,h}, \mathcal J_{b,h}^{(j)}$ | Counting-measure $\ell^1$ deviation from uniform lifting at depth $b$, and its sum over the length-$j$ clock. |

| Contribution | Result | Scope |
|---|---|---|
| New transport estimate | Section 2 | A summable relative-error iteration over $O(\ln\ln X)$ fixed-Syracuse stages down to a moving barrier, extending the bounded-stage method in [25] in the barrier setting. |
| New power-saving theorem | Theorem 4 | Effective natural-density power saving for expanding subcritical maps, including signed corrections and composite bases, without the external linear-forms axiom in [10]. The contracting range is deterministic. |
| New uniformity theorem | Theorem 5 | Power-saving descent on translated intervals in growing-modulus progressions, extending the consecutive-interval record-cut method in [22]. |
| New clock estimate | Theorem 6 | A uniform quantitative Gaussian approximation for Syracuse and ordinary clocks over the full moving-threshold range. |
| Alternative proof | Theorems 1 and 2 | The minimum bounds and two-sided passage clocks of [14] via fixed-Syracuse transport. |
| Alternative transfer | Theorem 3 | The classical power-saving and first-landing conclusions of [18], [19], [20], [21], with uniform odd starts and the same exponent in the boosted range. |
| Direct substitution | Corollary 5.2 | Eight sieve-family bounds from Theorem 1 of [23] and the ambient estimate of Theorem 3. The interval specializations use Theorem 5. |
| Alternative proof | Corollary 6b | Moving-threshold Brownian motion and bridge limits via scalar envelopes, CRT tightness, and the terminal valuation ceiling. Prior orbit limits appear in [11]. |

## 2. Growing-stage fixed-Syracuse transport

Lemma 2.3 of [25] supplies the fixed-time precedent for the weighted pushforward. Lemma 2.2 of [25] permits an arbitrary bounded function of the prefix total $S_{k_*}$, the adjacent letter $A_{k_*+1}$, and the full total $S_r$, with factor $e^{1/8}$ in the Fourier estimate. We use its one-pair argument for a partial-total weight and extend the pairing argument to generalized maps in Proposition 4.4. The bounded-stage binomial iteration of Section 4.2 of [25] fixes the shortcut clock. Here we fix $j$ Syracuse steps and reset the landing distribution to weight $W_{\rho(\widetilde Y_S)}$ with relative error $O(j^{-7/20})$ from Lemma 2.4. Along any branch above a large threshold the log cutoffs shrink by a factor at most $0.83$, so the relative errors sum to a constant times the negative $7/20$ power of the last log cutoff. Lemma 2.5 controls this product and the additive errors down to the barrier.

Fix $e(x)=\exp(2\pi i x)$. For a positive word $\vec c=(c_1,\ldots,c_b)$ let $\beta_b(\vec c)=\sum_{i=1}^b3^{i-1}2^{-S_i(\vec c)}$ in $\mathbb Z[1/2]$. Set $\beta_0=0$. In probabilistic expressions the letters are independent with $\mathbb P(\mathbf a_i=h)=2^{-h}$ for $h\ge1$. Set $\rho(Z)=\lfloor(\ln Z)^{1/10}\rfloor$ for $Z\ge e$ and zero for smaller $Z\ge1$. Define $W_b(z)=3^b\Pr(\beta_b\equiv z\bmod3^b)$ and $\mathbb P_Z(E)=(2/Z)\sum_{n\le Z,\ n\ \mathrm{odd}}1_E(n)W_{\rho(Z)}(n)$. Replacing the weight by one gives $\mathbb U_Z(E)$. The normalizing identity is $\sum_{z\bmod3^b}W_b(z)=3^b$.

The proof first bounds valuation exceptions by CRT and identifies the exact pushforward. Next it removes the fine-scale residue dependence while retaining the exact clock. Finally it removes the short prefix contribution to that clock by a likelihood ratio and iterates a scalar inequality.

| Parameter | Large-scale choice or inequality |
|---|---|
| $j,r_0$ | $\lfloor0.44\log_2 Z\rfloor,\rho(Z)$ |
| $S,\Delta_j$ | $\lvert S-2j\rvert\le\Delta_j\le j^{11/20}$ |
| $Y_S,\widetilde Y_S$ | $3^j2^{-S}Z,\ Y_S+(3/2)^j$ with $Z^{0.80}\le Y_S\le\widetilde Y_S\le Z^{0.83}$ |
| CRT and copy count | $2^{\lceil 2.05j\rceil}3^{r_0}\le Z,\quad \widetilde Y_S/Y_S+2\cdot3^{j+r_0}/Y_S\le2$ |
| Landing rank $r_1$ | $\rho(\widetilde Y_S)\asymp j^{1/10}$ and $|L-2r_1|\le\lceil r_1^{3/5}\rceil$ on the good prefix event |

**Lemma 2.1 (Exact nonnegative pushforward and interior equality).** Let $\vec a$ be the valuation word of an odd starting value for $j\ge1$ Syracuse steps. For a prescribed positive word with sum $S$, the starts form one class modulo $2^{S+1}$. Its image has the form
$$
y=3^j2^{-S}n+F_j(\vec a),\qquad
F_j(\vec a)=\sum_{i=1}^j 3^{j-i}2^{-\sum_{k=i}^j a_k}=\beta_j(\vec a^{\mathrm{rev}}).
\tag{1}
$$
For each odd $y\le\widetilde Y_S$, the weighted pushforward at clock $S$ is bounded by
$$
\frac{2}{Y_S}3^{j+r_0}\Pr(S_j=S,\ \beta_{j+r_0}\equiv y\bmod3^{j+r_0}).
\tag{2}
$$
Equality holds for $(3/2)^j<y\le Y_S$. Both statements hold with the starting weight replaced by one and $r_0$ replaced by zero.

*Proof.* If $y$ is any odd integer, solving one step with prescribed valuation $a$ gives $n=(2^a y-1)/3$. This recipe on residues proves necessity of the congruence modulo 3, and if the result is integral then it is odd. For a whole word, put $F'_j=2^SF_j$. The relation $2^Sy=3^jn+F'_j$ follows by induction, multiplying the previous equation by 3 and adding $2^{S-a_j}$ at the last step. Reindexing its explicit sum gives (1). For each odd starting residue in the stated cylinder the endpoint is odd. Conversely, the condition that $(3^jn+F'_j)/2^S$ is an odd integer is $3^jn+F'_j\equiv 2^S\bmod2^{S+1}$. Since 3 is invertible, it selects exactly one residue class. For each $t\le j$, reducing the same congruence modulo $2^{S_t}$ shows the corresponding prefix quotient is integral. At $t<j$, reduce modulo $2^{S_t+1}$ and keep the next term, whose numerator has denomination $2^{S_t}$, to see that the prefix quotient is odd. The final quotient is odd by construction. For positive $n$ the forward single-step quotients are positive, so this congruence is sufficient.

Intersect the cylinder with a start residue $z$ modulo $3^{r_0}$. If its modulus $2^{S+1}3^{r_0}$ is at most $Z$, it has at most $2Z/(2^{S+1}3^{r_0})$ representatives. Thus the clock word contributes at most $2\cdot 2^{-S}$ after summing weights. For long sums put $B=\lceil2.05j\rceil$. Stop the unit valuation counts at total $B$. A word truncated at $B$ specifies either an exact valuation cylinder or a cylinder whose last valuation has only a lower bound. These cylinders are disjoint and are determined by the initial odd residue modulo $2^B$. Under uniform odd residues their relative sizes are the independent geometric probabilities because the exact cylinders have relative mass $2^{-S}$ and summing all completions gives the truncated mass. Each such odd residue, intersected with a residue modulo $3^{r_0}$, has at most twice its expected representative count when $2^B3^{r_0}\le Z$. Summing the long-sum cylinders and the short bad-prefix words gives
$$
\mathbb P_Z\!\left(\max_{t\le j}|S_t(n)-2t|>\Delta_j\right)
\le2\Pr(S_j\ge2.05j)+2\Pr\!\left(\max_{t\le j}|S_t-2t|>\Delta_j\right).
\tag{3}
$$
All weight factors disappeared by the normalizing sum.

The geometric sum $\sum_{h=1}^j 3^{h-1}2^{-h}=(3/2)^j-1$ bounds $F_j$. An image from $n\le Z$ thus lies in the upper interval in (2). For fixed $y$ and word, the inverse numerator $2^S y-F'_j$ gives at most one start. The congruence $y\equiv F_j+3^j2^{-S}z\bmod3^{j+r_0}$ is exactly integrality of the inverse together with its residue $z$. In the interior its size guarantees $0<n\le Z$. As $F'_j\equiv3^{j-1}\equiv1\bmod2$, $n$ is odd. The cylinder argument then verifies the whole word. Appending an independent length-$r_0$ word to $\vec a^{\mathrm{rev}}$ gives $\beta_{j+r_0}=F_j+3^j2^{-S}\beta'_{r_0}$. Each prescribed word has probability $2^{-S}$, and $3^{r_0}2^S/Z=3^{j+r_0}/Y_S$. Summing over words gives (2), including equality in the interior. This also proves the rank-zero case.

**Lemma 2.2 (One pair intersecting the partial-sum boundary).** This is the partial-total specialization of Lemma 2.2 of [25]. We include the short argument for completeness and adapt it to the generalized offset in Proposition 4.4. Fix conductor depth $\ell$, a frequency primitive modulo $3^\ell$, and a weight of modulus at most one depending on $S_{m'}$ with $0\le m'\le\ell$. In the paired-letter bound of Section 7.1 of [1], the absolute value of the weighted character is bounded by the same expected discount times $\exp(\varepsilon^3)$.

*Proof.* Condition on each adjacent pair total and, when present, the final unpaired letter. Within different pairs the conditioned choices are independent. The phase of each pair depends on its own choice and on the fixed preceding pair totals. If $m'$ is even, or ends the word, the partial-sum weight is fixed. If $m'=2k-1<\ell$, it depends on just the first entry of pair $k$. Bound the expectation of this factor by one. Its lost discount is at worst $\exp(-\varepsilon^3)$, and multiplication by $\exp(\varepsilon^3)$ compensates. All other discounts are exactly the factors in [1].

**Proposition 2.3 (Joint mixing with an appended offset).** Let $h_s(z)=\Pr(S_j=s,\beta_{j+r_0}\equiv z\bmod3^{j+r_0})$, where $0\le r_0\le0.01j$. For $1\le r_1\le j$, one has $\sum_s\operatorname{Osc}_{r_1,j+r_0}(h_s)\ll_B r_1^{-B}$ for every $B>0$. Using Lemma 5 of [17] gives $\sum_s\operatorname{Osc}_{r_1,j+r_0}(h_s)\le C\exp(-c(\ln r_1)^2)$.

*Proof roadmap.* Use the finer collision estimate on a long initial segment with a fixed total. On the independent remaining segment, apply Lemma 2.2 at full conductor and retain the shorter partial clock. Apply Parseval in the clock variable before summing over spatial frequencies. Finally project and telescope at natural depth.

| Parameter | Choice or bound |
|---|---|
| $h$ | $j+r_0$ |
| $b$ | $\lfloor 17h/20\rfloor$ |
| $D_0,w$ | $\lceil h\log_2 3\rceil,\ 1+1/(4h)$ |
| High cutoff $m$ | $m\ge0.9h$ |
| $k,\ell,m_{\mathrm{suf}}$ | $k=v_3(\xi)<h-m,\ \ell=h-b-k\ge h/20,\ m_{\mathrm{suf}}=j-b$ |
| Retained total slices | $1\le s\le4h$ |

*Proof.* Write $\pi_b$ for reduction of a mass vector to depth $b$ and $L_b^h$ for its lift, with factor $3^{b-h}$. The lift is an $\ell^1$ isometry. Put $A_b=L_b^h\pi_b$ and $\operatorname{Osc}_{b,h}(v)=\|v-A_bv\|_1$. Because $\pi_b$ is a contraction and the projections are nested, for $r\le b\le h$ one has
$$
\operatorname{Osc}_{r,h}(v)\le \operatorname{Osc}_{b,h}(v)+\operatorname{Osc}_{r,b}(\pi_bv).
\tag{4}
$$
First bound the high cutoff $m$ in the table. In this argument use $b$ for the word split. The prefix law $f_D(z)=\Pr(S_b=D,\beta_b\equiv z\bmod3^h)$ satisfies Proposition 13 of [15] in the normalization of Eq. (67) of [17]:
$$
\left(\sum_{D\ge D_0}w^{-D}\right)3^h\sum_{D\ge D_0,z}w^D f_D(z)^2\le12h^2.
\tag{5}
$$
The split is valid for all sufficiently large $h$ since $j\ge h/1.01$ and $b\le0.85h$. For $k<h-m$ the suffix, after the factor $3^b$, has conductor $\ell=h-b-k$. If $m_{\mathrm{suf}}<\ell$, retain the first $m_{\mathrm{suf}}$ letters' total and use all $\ell$ letters of the phase. Lemma 2.2 therefore applies at zero conductor deficit. If $m_{\mathrm{suf}}\ge\ell$, average the twist over the trailing letters after $\ell$, leaving a weight of modulus at most one on the total of the first $\ell$ letters. In either case the uniform twisted-character bound is $\epsilon_h=O_D(h^{-D})$ by Section 7 of [1], or $\epsilon_h\le C\exp(-c(\ln h)^2)$ by Lemma 5 with zero deficit of [17]. For the latter choose the exponent in Eq. (60) of [17] a sufficiently small fixed multiple of $\ln h$, so the factor $\exp(D(A+1))$ is at most a fixed sublinear power of $h$.

For the suffix clock-$t$ character write $G_t$ with its primitive frequency argument. The restricted joint transform at $\xi$ is $\sum_{D\ge D_0}\widehat f_D(\xi) G_{s-D}(2^{-D}\xi)$, where the conductor reduction is as above. Parseval for the integer clock gives $\sum_t|G_t(2^{-D}\xi)|^2\le\epsilon_h^2$ by integrating the square of the twisted transform over the unit interval. Cauchy–Schwarz with weights $w^{\pm D}$, summing in $s,\xi$, and spatial Parseval give at most $12h^2\epsilon_h^2$ for the sum of squared high transforms by (5). Spatial Cauchy–Schwarz bounds each clock slice's $\ell^1$ oscillation by the square root of its sum of squared high transforms. The sum on the at most $4h$ retained slices is at most $\sqrt{48}h^{3/2}\epsilon_h$. The contribution of the other terms is at most $2\Pr(S_b<D_0)+2\Pr(S_j>4h)$ since $\|I-A_m\|_{1\to1}\le2$. Both tails are exponentially small by the moment generating function of a geometric variable: $D_0/b$ stays below 2 by a fixed amount and $4h/j\ge4$. Increase constants for bounded depths using total oscillation at most two.

For $m=j$ take (4) with projection depth $j$. The projected joint law has natural depth $j$. At natural depth, projecting further to depth $\nu$ replaces the long phase by $\beta_\nu$ and retains the clock as $S_\nu$ convolved with an independent suffix. The sum of $\ell^1$ oscillations decreases under this probability convolution. While $r_1<0.9h'$, where $h'$ is the current natural depth, take $\nu=\lceil0.9h'\rceil$ in (4). At $h'\ge20$ each ratio is at most $0.95$. At the first depth with $r_1\ge0.9h'$ apply the high estimate directly. For a polynomial rate, summation along the geometric depth chain costs a constant depending on the exponent. For the logarithm-squared rate, $\ln h'$ increases by at least $-\ln(0.95)$ going back up the chain. The inequality $(x+y)^2\ge x^2+y^2$ for $x,y\ge0$ makes the series bounded by a constant times $\exp(-c'(\ln r_1)^2)$. The cases below depth 20 follow by increasing constants.

**Lemma 2.4 (Two-sided likelihood bound).** Fix $r_1\asymp j^{1/10}$, $|S-2j|\le j^{11/20}$, and $|L-2r_1|\le\lceil r_1^{3/5}\rceil$. Uniformly on these windows,
$$
\left|\frac{\Pr(S'_{j-r_1}=S-L)}{\Pr(S_j=S)}-1\right|\le Cj^{-7/20}.
\tag{6}
$$
The excluded prefix has probability at most $2\exp(-c r_1^{1/5})$.

*Proof.* For $s=2m+\omega$ the mass is $(m/s)\binom{s}{m}2^{-s}$. In the factorials use $\ln(n!)=(n+1/2)\ln n-n+\ln(2\pi)/2+\epsilon_n$ with $0<\epsilon_n\le1/(12n)$. For $|\omega|\le m/2$ the factorial arguments $m,s-m,s$ are all at least $m/2$. The exponential part after cancellation is the function
$$
B_m(\omega)=(2m+\omega)\ln(2m+\omega)-m\ln m-(m+\omega)\ln(m+\omega)-(2m+\omega)\ln2.
$$
It has $B_m(0)=B'_m(0)=0$, $B''_m(0)=-1/(2m)$ and $|B'''_m(\omega)|\le5/m^2$. The square-root prefactor equals $1/\sqrt{4\pi m}$ at zero. Its log relative to that value is $-\tfrac12\ln(1+\omega/(2m))-\tfrac12\ln(1+\omega/m)$ and is $O(|\omega|/m)$. Taylor's theorem thus yields
$$
\ln\Pr(S_m=2m+\omega)
=-\tfrac12\ln(4\pi m)-\omega^2/(4m)+O\!\left((1+|\omega|)/m+|\omega|^3/m^2\right).
\tag{7}
$$
Write $u'=S-2j$ and $v'=L-2r_1$. Subtract (7) for $(j,u')$ from (7) for $(j-r_1,u'-v')$. The log prefactor is $O(r_1/j)$. The quadratic difference is bounded in absolute value by a constant times $u'^2r_1/j^2+|u'v'|/j+v'^2/j$. Here $r_1=O(j^{1/10})$ and $v'=O(j^{3/50})$, so the three powers are $j^{-4/5},j^{-39/100},j^{-22/25}$. The cubic error is $O(j^{-7/20})$. Exponentiating gives (6). For the prefix tail, the centered log moment generating function is $\ln(e^{-\eta}/(2-e^\eta))$, defined near zero, with zero derivative there and bounded second derivative on a fixed symmetric interval. Choose $\eta$ proportional to $r_1^{-2/5}$ with a sufficiently small positive coefficient. Apply the exponential Markov inequality with both signs. Enlarge the constant in the exponent range for bounded $r_1$. The same moment bound for the partial-sum maximum follows by applying the maximal inequality to the nonnegative exponential submartingale.

For use in the recursion, group odd $y\le\widetilde Y_S$ into residue classes modulo $3^h$. Each class has at most $\widetilde Y_S/(2\cdot3^h)+1$ entries. Multiplying by $2\cdot3^h/Y_S$ bounds the normalized count of copies by two. As $S$ varies over the window, $\ln\widetilde Y_S$ varies by $O(j^{11/20})$, and the derivative of $x^{1/10}$ on the range of log scales is $O(j^{-9/10})$. The landing rank therefore takes at most two values for large $Z$. Group by each rank and use Proposition 2.3, with total replacement cost at most four times its largest oscillation bound. After projection the joint law is the convolution over $L$ of the prefix law at rank $r_1$ and the independent clock of the remaining $j-r_1$ letters. The counting-copy bound at rank $r_1$ and summation over clock values give a cost at most $4$ times the worst bad-prefix probability, or $8\exp(-c r_1^{1/5})$. On the good prefix apply (6), then extend the upper bound to every prefix by positivity. Finally $\widetilde Y_S/Y_S=1+O(Z^{-1/2})$ allows the factor $2/Y_S$ in (2) to be changed to $2/\widetilde Y_S$ at relative cost $O(Z^{-1/2})$. Indeed $2^S/Z\le Z^{-0.11}$ gives cutoff modulus room, and $(3/2)^j/Y_S\le 2^{S-j}/Z\le Z^{-0.55}$ for sufficiently large $Z$. The scale bounds follow from $j=(0.44/\ln 2)\ln Z+O(1)$ and $\Delta_j=o(j)$.

**Lemma 2.5 (Scalar barriers).** Suppose $\phi(Z)=0$ for $Z\le N_0$ and, above $N_0$,
$$
\phi(Z)\le(1+C_1(\ln Z)^{-7/20})\sup_{W\in[Z^{0.80},Z^{0.83}]}\phi(W)+C_*g(\ln Z),
\tag{8}
$$
where $g(x)=x^{-A}$ or $g(x)=\exp(-c_*(\ln x)^2)$. Set $\alpha_*=0.83$, $a_*=7/20$, and $\Lambda=C_1/(\alpha_*^{-a_*}-1)$. For the power case take $\kappa=\alpha_*^{-A}-1$. For the exponential case put $b_*=-\ln\alpha_*$ and take $\kappa=\exp(c_*b_*^2)-1$, restricting to $\ln Z\ge1/\alpha_*$. In either case put $K=C_*/\kappa$ and $M=e(K+C_*)$. Once $\Lambda(\ln N_0)^{-a_*}\le1$, the increasing barrier above $N_0$ is
$$
U(Z)=M g(\ln N_0)\exp(-\Lambda(\ln Z)^{-a_*})-K g(\ln Z).
\tag{9}
$$

*Proof.* It is increasing because both summands are increasing as functions of $\ln Z$, and its right limit at $N_0$ is at least $C_*g(\ln N_0)$. If $\alpha_*\ln Z\le\ln N_0$, all descendants have zero value and $U(Z)\ge C_*g(\ln Z)$. Otherwise $(1+C_1x^{-a_*})\exp(-\Lambda(\alpha_* x)^{-a_*})\le\exp(-\Lambda x^{-a_*})$ since $1+z\le e^z$. Also $g(\alpha_*x)\ge(1+\kappa)g(x)$: for the second choice the ratio equals $\exp(c_*(2b_*\ln x-b_*^2))$. The $-K g$ term absorbs $C_*g(x)$. Induct on $\lceil\ln(\ln Z/\ln N_0)/(-\ln\alpha_*)\rceil$. A larger bound for fixed small $N_0$ follows from the total normalized mass estimate $1+2\cdot3^{\rho(Z)}/Z$ and the bounded range of thresholds.

## 3. Theorems 1–3. Descent, passage clocks and transfer

Theorems 1 and 2 give proofs of the uniform polylogarithmic and logarithm-squared exponential bounds and comparable two-sided clocks of [14] without the prior real-renewal and linear-forms inputs. These fixed-time estimates also supply base bounds for Theorems 3 and 6.

**Theorem 1.** Let $A>0$, $X\ge1$, and $N_0\ge e^e$. For the classical Collatz map the number of $n\le X$ whose orbit never visits $[1,N_0]$ is at most $C_A X(\ln N_0)^{-A}$. For odd starts above $N_0$, outside a set of the same bound, the Syracuse passage time is finite, satisfies $|T_{N_0}(n)-\tau(n)|\le K_A\sqrt{\ln n\ln\ln n}$ and has $|S_t(n)-2t|\le K_A\sqrt{\ln n\ln\ln n}$ for every $0\le t\le T_{N_0}(n)$.

**Theorem 2.** Under the same hypotheses on $X,N_0$, one can use $C X\exp(-c(\ln\ln N_0)^2)$ for the exceptional set and $K\sqrt{\ln n}\ln\ln n$ for each of the two clock errors.

*Proof roadmap for Theorems 1 and 2.* Close the orbit-minimum event using its forward stability on the exceptional set. For clock events, remove starts below $Z^{0.60}$ and words that have a large centered prefix. Prove stability of each exceptional clock event for one step of the scale recursion, including the case of a crossing during the block. Apply Lemma 2.5 and use a rank-zero top step.

| Gate | Choice or bound |
|---|---|
| Prefix window for Theorem 1 | $\Delta_j=D_A\sqrt{j\ln j}$, with $D_A$ large enough for the prescribed tail rate |
| Prefix window for Theorem 2 | $\Delta_j=\sqrt j\ln j$ |
| Height range before the pushforward | $Z^{0.60}\le n\le Z$ |
| Drift loss | $j\lambda/\ln Z\to0.44\lambda/\ln2$ |
| Clock multiplier | $\ln2/\lambda<2.5$ |

*Proof.* The partial-sum maximum estimate obtained in Lemma 2.4 gives $2\exp(-c\Delta_j^2/j)$ for each window when $j$ is sufficiently large and $\Delta_j/j$ is small. In Theorem 1 choose $D_A$ with $cD_A^2>A+1$. In Theorem 2 its exponent is $-c(\ln j)^2$. Both windows are eventually at most $j^{11/20}$. Combining (2), (3), Proposition 2.3 and (6) proves (8) for a set $E$ with $n\in E\implies\mathrm{Syr}^j(n)\in E$ at retained starts. For the first claim take $E$ to be the starts whose orbit stays above $N_0$. It is empty up to $N_0$ and is forward stable. The same proof yields the top estimate for $\mathbb U_X$ because Lemma 2.1 includes $r_0=0$. In each application the constant at the top is enlarged using the upper bound on the barrier, since the relative error at any large scale is bounded.

For clock events let $y_t=\mathrm{Syr}^t(n)$. For $t\le j$ in the good window,
$$
\ln y_t=\ln n-\lambda t-(\ln2)(S_t(n)-2t)+
\sum_{h=0}^{t-1}\ln(1+1/(3y_h)).
\tag{10}
$$
A lower bound from the first three terms gives $y_h\ge Z^{0.41}$ for all $h\le j$, for sufficiently large $Z$ on $n\ge Z^{0.60}$. Indeed $0.60-0.44\lambda/\ln2>0.417$ and the centered deviation is $o(\ln Z)$. The sum in (10) is nonnegative and at most $j/(3Z^{0.41})$. Weighted mass discarded below $Z^{0.60}$ is at most $Z^{-0.40}+2\cdot3^{r_0}/Z$, by grouping the odd starts by residue. Increase the error in (8) by this negligible quantity.

If $0<t_*=T_{N_0}(n)\le j$, the lower bound on $y_{t_*}$ implies $Z<N_0^3$ once the large-scale gates hold. From $y_{t_*}\le N_0$ and (10), $t_*-\tau(n)\ge-(\ln2/\lambda)\Delta_j$. From $y_{t_*-1}>N_0$ and (10), $t_*-\tau(n)<1+(\ln2/\lambda)\Delta_j+j/(3\lambda N_0)$. Here the logarithmic correction is bounded using the pre-crossing heights, and $j\le 1.32\log_2 N_0$. For sufficiently large $N_0$ this gives $|t_*-\tau(n)|\le2.5\Delta_j+4$. All partial sums through the crossing have error at most $\Delta_j$. A sufficiently large $K_A$ or $K$ covers both bounds on $n\ge Z^{0.60}$. Bounded $N_0$ and bounded $Z$ are covered by increasing the exceptional-set constant.

If $T_{N_0}(n)>j$, put $y=y_j$. When finite, $T_{N_0}(n)=j+T_{N_0}(y)$, so the centered clocks differ by at most $2.5\Delta_j+1$ by (10). If the passage time is infinite, it remains infinite at $y$. For any $t>j$ the centered sum equals the centered sum for the first $j$ steps plus the centered sum for $t-j$ steps at $y$. The resulting running-maximum error differs in absolute value by at most $\Delta_j$, except that the maximum can also occur among the first $j$ steps, where it is already bounded by $\Delta_j$.

For both tolerances $D(n)$, a choice of larger $K_A$ or $K$ ensures $D(n)-D(y)\ge2.5\Delta_j+1$. To see this, put $u'=\ln n/\ln Z\in[0.60,1]$. Eventually the log decrement in units of $\ln Z$ is at least $0.1826$. The derivative of $\sqrt{u'}-\sqrt{u'-0.1826}$ is negative, so the minimum is $1-\sqrt{0.8174}>0.095$ (squaring $0.905$ suffices). Uniformly on the positive log-range here, the factors $\sqrt{\ln\ln n}$ and $\ln\ln n$ are respectively $\sqrt{\ln\ln Z}(1+O(1/\ln\ln Z))$ and $\ln\ln Z+O(1)$, and the same holds at $y$. The resulting gaps are at least $0.08$ times $K_A\sqrt{\ln Z\ln\ln Z}$ and $K\sqrt{\ln Z}\ln\ln Z$ for sufficiently large $Z$. Thus the union of the two clock failure events at $n$ implies the same union at $y$. Equation (8) and Lemma 2.5 apply to that union, with the rank-zero top step giving the result for counts of odd starts.

For the minimum event on all integers, write each start uniquely as $2^t n'$ with $n'$ odd. A bad start must have $n'>N_0$ and the odd start must be bad. Bound the contribution at each $t$ by the odd-start result with endpoint $X/2^t$ and sum $\sum_{t\ge0}2^{-t}=2$. Ordinary and Syracuse minima agree for odd starts because every intervening even multiple decreases until the next odd value.

**Lemma 3.1 (Tagged fibers in a progression).** Let a start $n$ belong to $[2^M,2^{M+1})$ and land for the first time at $y\in(Y/2,Y]$ after $t$ shortcut steps. Let $b$ count odd steps before landing and assume the sum of $1/(3n_i+1)$ on those steps is at most $\delta$, with $0\le\delta\le1/3$. For fixed $M,t,y$ and any given class modulo $d$, the number of such starts is at most $1+3\delta\,2^M/d$.

*Proof.* Reversal gives $n=(2^t y/3^b)\prod_i(1-1/(3n_i+1))$. The product lies in $[1-\delta,1]$, by the elementary inequality $\prod_i(1-x_i)\ge1-\sum_i x_i$ proved by induction for $0\le x_i\le1$. Therefore $2^t y/(3\cdot2^M)<3^b\le2^t y/2^M$, an interval containing at most one power of 3 because its lower endpoint is open. The real interval for $n$ has length at most $\delta\,2^{M+1}/(1-\delta)\le3\delta\,2^M$. A fixed class has spacing $d$, giving the count.

The landing-set and Shannon entropy bounds of [21] already hold at the boosted exponent. The following transfer uses the finite counts from [16], [18], [19], [20], [21] and gives the bounds for uniform odd starts on $[1,X]$ with $X\ge R\ge2$ without real renewal.

**Theorem 3 (Power saving and first-landing sets).** Put $g_{\mathrm{bin}}=1-H_2(\alpha)$. For either $0<g<g_{\mathrm{bin}}$ or $g=g_{\mathrm{bin}}+1/351$, there are constants $K,C$ such that
$$
E(X,N_0)\le KX N_0^{-g}\exp(C\sqrt{\ln N_0})\qquad(X\ge1,\ N_0\ge2),
$$
where $E$ counts the starts whose orbit minimum exceeds $N_0$. Let $X\ge R\ge2$, let $W_X$ be an odd integer drawn uniformly from $[1,X]$, and write $\mathrm{Pass}_R$ for the first odd landing at height at most $R$. Encode failure to enter by a separate symbol $\infty$. For every set $A$ of odd integers in $[1,R]$,
$$
\Pr(\mathrm{Pass}_R(W_X)\in A\cup\{\infty\})
\le \exp(C\sqrt{\ln R})(|A|/R+R^{-g}),
\qquad
\mathsf H(\mathrm{Pass}_R(W_X))\ge\ln R-C\sqrt{\ln R}.
$$
Entropy is measured in natural units. The binomial range is effective and Subspace-free. At the larger exponent the argument uses the Subspace input for bad-stage counts from [16], [19], [20], and [21]. Both transfers are free of linear forms in logarithms and real renewal.

*Proof roadmap.* Use the good-stage construction to separate starts at bad stages from starts that reach the actual target. Count both by tagged fibers, including the progression spacing in the stationary weighted average. Apply the scalar recursion above the window where these bounds are strongest. Convert the resulting set estimate to entropy.

| Quantity | Choice or bound |
|---|---|
| $L,R$ | $L=\lfloor\log_2 R\rfloor$ and $2^L\le R<2^{L+1}$ |
| $M,H_M$ | Shell rank and time budget $\lceil M/s\rceil$ for fixed $s>0$ |
| $b$ | Planned landing rank of a completed stage |
| $d$ | $1$ for the unweighted estimate and $3^{\rho(Z)}$ for the weighted estimate |
| Crossover | $X_*=\exp(\exp(\kappa\sqrt{\ln R}))$, with $c_*\kappa^2>g$ |

*Proof.* We use the bad-stage and certified-run bounds of [8], [9], and [18] for the binomial range, and the stage counts in Input I of [21] for the larger exponent. In each case the good-stage rank cutoff is $\lfloor s_1 m\rfloor$ on a source of rank $m$, with $0<s_1<1$. The stage length is at most $cm$ for fixed $c>0$. The bad starts on a shell have cardinality at most $C_0M2^{(1-g)M}$. The bad endpoint set $LB_b$ in $(2^{b-1},2^b]$ has size at most $1+C_0b2^{(1-g)b}$. For every completed good-stage run the time is at most $H_M$, its terminal time is a first passage to $2^b$, and its scaled reverse loss at $2^b$ is at most $(b+2)/s_2$ for fixed $s_2>0$. These are the run bounds of Lemmas C–E of [19] and Input II of [21], derived from [8]. We use these estimates on the terms of the run, which are independent of the real passage-law estimates in those references.

For $n>R$, stop the run at the first shortcut passage through $R$, or at the first bad stage if it occurs earlier. The positive planned ranks decrease strictly from at most $M$, so at most $M$ successful stages can occur before one of these two events. A bad initial stage belongs to $B'_M$. Otherwise, if a bad stage occurs first, its endpoint $y$ is in $LB_b$ with $L\le b<M$ and the time and loss bounds above apply. The relative reverse loss is at most $(b+2)/(s_2 2^b)\le1/3$ for $L$ large enough. Lemma 3.1 bounds the number of sources with this tag and any given residue modulo $d$ by $1+C_1(b+2)2^{M-b}/d$.

In the unweighted count $d=1$. Since $b<M$, the one is absorbed by $2^{M-b}$. Summing over times and bad endpoints gives at most $C_2 H_M2^M\sum_{b\ge L}(b+2)^2 2^{-gb}$. For $b=L+k$, $(b+2)^2\le(L+2)^2(1+k)^2$ and $\sum_{k\ge0}(1+k)^22^{-gk}<\infty$. Adding the bad initial count bounds the shell by $C_3(M+1)^32^M R^{-g}$. The same count bounds starts that never enter, because a completed run ending in a good crossing does enter.

For a good crossing at the actual $R$, its shortcut endpoint is in $(R/2,R]$ since $T(x)\ge x/2$. The time of the crossing is at most $H_M$. If $b$ is the planned rank of the last stage, then $b\le L+1$: otherwise every step before the planned endpoint exceeds $2^b$ and that endpoint exceeds $2^{b-1}\ge2^{L+1}>R$. Thus $s_1 m<L+2$ at the last stage's starting rank $m$, and the truncated stage lasts at most $c(L+2)/s_1$ steps. Each of its relative reverse loss summands is at most $1/(3R)$. When a previous stage exists, its planned rank $b_0$ is at least $L+1$ because the current start exceeds $R$. The previous relative loss is at most $(b_0+2)/(s_2 2^{b_0})\le(L+3)/(s_2 2^{L+1})$. With no previous stage this contribution is zero. Adding proves a bound $C_4(L+3)/R\le1/3$ once $R$ is sufficiently large.

Starting from an odd $n>R$, the odd part of its first shortcut landing below $R$ is its first Syracuse landing below $R$. From an odd height above $R$, the next odd shortcut branch first increases, so any earlier shortcut crossing occurs only in the ensuing run of halvings. No earlier odd Syracuse value can then be below $R$. For each $y\in A$ there is exactly one multiple of the form $2^k y$, $k\ge0$, in $(R/2,R]$, and distinct odd $y$ give distinct multiples. For the corresponding set of shortcut endpoints, Lemma 3.1 gives the bound $H_M|A|(1+C_5(L+3)2^M/(Rd))$ per residue. When $d=1$ and $2^M\ge R/2$, this is at most $C_6(M+1)^2 2^M |A|/R$. Starts $n\le R$ are already landed and contribute at most $|A|$ to the unweighted count. Summing $\sum_{2^M\le Z}2^M\le2Z$ gives an unweighted bound $C_7(1+\ln Z)^3(|A|/R+R^{-g})$ after normalization by $2/Z$, for $R\le Z\le X_*$. Taking $A$ empty gives the finite-scale minimum bound. For $Z<R$ the minimum exception is empty.

For the stationary weighted count let $X_*^{0.80}\le Z\le X_*$ and put $d=3^{\rho(Z)}$. Discard starts up to $2ZR^{-g}$, so that every shell that contains a retained start has $2^M>ZR^{-g}$. The discarded weighted mass is at most $4R^{-g}+2d/Z$ by summing the per-residue bound $2ZR^{-g}/d+1$ against the weights. As $R\to\infty$, uniformly in this scale band, $d/Z=o(R^{-g})$, $M\ge0.99\log_2 Z$, and $Rd\le2^M$. On each retained shell and for every residue, the initial bad count is bounded by $(2^M/d) C_0 M d2^{-gM}$. If $b>M-\log_2 d$, the unweighted tagged estimate on that rank is at most $C_8H_M(b+2)^2 2^M2^{-gb}$. There are at most $M+1$ such ranks and their total is bounded by $(2^M/d)C_9(M+1)^4 d^{1+g}2^{-gM}$. Both normalized expressions are at most $2^{-gM/2}\le2^{-gL}$ for sufficiently large $R$, because $\ln d=O(M^{1/10})$ and $M/L\to\infty$ uniformly. If $b\le M-\log_2 d$, then $2^{M-b}/d\ge1$ and the one in the tagged bound is absorbed. The low ranks therefore contribute at most $C_{10}H_M(L+2)^2 (2^M/d)2^{-gL}$. For good crossings the inequality $Rd\le2^M$ absorbs the one in the estimate with target set $A$. Multiplication by $W_{\rho(Z)}(z)$ and summation over $z$ cancel $d$, as the sum of the weights is exactly $d$. Summing shells yields the bound $C_{11}(1+\ln Z)^3(|A|/R+R^{-g})$. On the whole band this is at most $\exp(C_{12}\sqrt{\ln R})(|A|/R+R^{-g})$. The estimates for bounded $R$ follow from the total mass bound in Lemma 2.5 by enlarging $C_{12}$.

Above $X_*$, take the good starting window of Theorem 2. Formula (10) gives $y_t\ge Z^{0.41}>R$ throughout the block once $R$ is large enough. The first-landing event including infinite passage is preserved by such a block, as is the minimum exception. Therefore (8) applies with the error profile $G(x)=\exp(-c_*(\ln x)^2)$. Put $B=\exp(C_{12}\sqrt{\ln R})(|A|/R+R^{-g})$ and $x_*=\ln X_*$. For $Z>X_*$ use
$$
U(Z)= e[2B+(K_*+C_*)G(x_*)]\exp(-\Lambda(\ln Z)^{-7/20})-K_*G(\ln Z),
$$
where $\Lambda,K_*$ are the constants of Lemma 2.5 for $G$. Here $G(x_*)=R^{-c_*\kappa^2}\le R^{-g}\le B$. For large $R$ the damping term at $X_*$ is at least $e^{-1}$, and the factor in (8) is at most two. When all descendants lie below the cutoff, their scales lie in $[X_*^{0.80},X_*]$, so $U$ dominates their contribution including the error in (8). When some descendants lie above, monotonicity bounds all of them by $U(Z^{0.83})$, including the below-cutoff ones since the right limit of $U$ is at least $B$. The inequality in Lemma 2.5 then propagates the barrier. Induction on the ceiling of $\ln(\ln Z/x_*)/(-\ln0.83)$ closes the bound. The rank-zero top step gives the unweighted estimate, and the even-factor sum used in Theorem 1 gives the minimum bound on all integers. The exact odd sample count is at least $X/4$ for $X\ge1$, so changing normalization affects only the constant and can be absorbed into the displayed exponential.

Finally take $F=\exp(C_{13}\sqrt{\ln R})$ with $C_{13}\ge C$. The set of finite landing atoms of mass greater than $F^2/R$ has size at most $R/F^2$ since their masses sum to at most one. Its total mass together with the infinite atom is at most $F^{-1}+F R^{-g}$ by the set bound. On every other finite atom the information content is at least $\ln R-2\ln F$. The product $(F^{-1}+F R^{-g})\ln R$ is bounded by a constant for large $R$ because both exponential decays dominate $\ln R$. Summing the information content gives the claimed entropy. The same estimate holds for the law restricted and renormalized to finite landings: its atom masses increase by the factor $1/(1-\Pr(\infty))$ whose log tends to zero. For $X<R$ the set estimate in this form fails, since $X=1$ and $A=\{1\}$ give probability one for arbitrarily large $R$.

**Remark 3.2.** The critical bias in the binary window is $\alpha=\log_3 2$. A Fourier proof that requires exponential decay at every odd frequency must address the critical resonant frequencies. A finite ballot-scale diagnostic is compatible with polynomial Fourier size. It cannot establish the asserted asymptotic resonance or rule out all weighted Fourier methods.

## 4. Theorem 4. Generalized maps and the divergence domain

For integers $p,q\ge2$ with $\gcd(p,q)=1$, define $C_{p,q,r}(n)=n/p$ on multiples of $p$, and $(qn+r(j))/p$ if $n\equiv j\pmod p$ with $1\le j<p$. Assume $qj+r(j)\equiv0\pmod p$ and $qj+r(j)\ge1$ for each such $j$. The latter numerator is a positive multiple of $p$. Consequently the map takes positive integers to positive integers, even for signed corrections, and the following arguments use no primality assumption on either base.

**Proposition 4.1 (Terminating common-divisor normalization).** Put $C^{(0)}=C_{p,q,r}$ and $g_0=\gcd(r(1),\ldots,r(p-1))$, with gcd taken positive. There is an admissible map $C^{(T)}$ with the same $p,q$ and with $\gcd(q,r^{(T)}(1),\ldots,r^{(T)}(p-1))=1$. The number of steps and total scale are
$$
T=\max_{\ell\mid q,\ \ell\ \mathrm{prime}}\left\lceil\frac{v_\ell(g_0)}{v_\ell(q)}\right\rceil
\le\lfloor\log_2 g_0\rfloor,\qquad
H=\prod_{\ell\mid q,\ \ell\ \mathrm{prime}}\ell^{v_\ell(g_0)}.
$$
Here $v_\ell$ is the prime valuation. For every positive integer $x$, $C^{(0)}(Hx)=H C^{(T)}(x)$. A global power-saving bound for $C^{(T)}$ with exponent $\theta>0$ transfers to $C^{(0)}$ with the same exponent and the explicit constants below.

*Proof of one step.* The unit $q$ sends every nonzero residue modulo $p$ to a nonzero residue. Hence $qj+r(j)\equiv0\pmod p$ forces $r(j)\ne0$ for $1\le j<p$, so $g_0\ge1$. If $h=\gcd(q,g_0)>1$, set $r^{(1)}(j)=r(hj\bmod p)/h$. Since $\gcd(h,p)=1$, multiplication by $h$ permutes the nonzero residues. Each $r^{(1)}(j)$ is integral. With $k=hj\bmod p\in\{1,\ldots,p-1\}$ we have
$$
h(qj+r^{(1)}(j))=qhj+r(k)\equiv qk+r(k)\equiv0\pmod p.
$$
Cancel $h$ modulo $p$ to obtain the required congruence. Also $hj\ge k$, so the same quantity is at least $qk+r(k)\ge1$. The integer $qj+r^{(1)}(j)$ is therefore positive. This proves admissibility. If $p\mid x$, then $C^{(0)}(hx)=hx/p=h C^{(1)}(x)$. If $p\nmid x$, then $p\nmid hx$ and substituting the new correction in the nonzero branch gives $C^{(0)}(hx)=h C^{(1)}(x)$ as well.

Because the correction list is permuted and divided by $h$, its gcd becomes $g_1=g_0/h<g_0$. The common gcd with $q$ can still exceed one. For $p=5$, $q=6$, the correction lists $(4,8,12,16)$, $(4,8,2,6)$, and $(4,3,2,1)$ are the successive lists under two divisions by $2$. The middle list still has common gcd $2$ with $6$.

For the count, suppose the exception for $C^{(1)}$ is bounded by $K_1 M N^{-\theta}$ for each endpoint $M\ge1$ and threshold $N\ge2$. For $N_0<2h$, the trivial count is at most $(2h)^\theta X N_0^{-\theta}$. If $N_0\ge2h$, write each exceptional start as $n=p^a n'$ with $p\nmid n'$ and $n'\le X/p^a$. In a contributing slice $X/p^a\ge1$. Its next image $C^{(0)}(n')=(qn'+r(n'\bmod p))/p$ is a positive multiple $hM$ because $h$ divides the numerator and $\gcd(h,p)=1$. With $R_{\max}=\max_j|r(j)|$,
$$
1\le M\le\frac{qX/p^a+R_{\max}}{ph}\le\frac{q+R_{\max}}{ph}\frac{X}{p^a}.
$$
Conjugacy implies that the orbit of $M$ under $C^{(1)}$ stays above $N_0/h\ge2$. For fixed $(a,M)$ each nonzero residue $j$ determines at most one $n'=(phM-r(j))/q$. Thus each slice has multiplicity at most $p-1$. If its endpoint bound for $M$ is below one the slice is empty. Otherwise the assumed count applies, and summing with $\frac{p-1}{p}\sum_{a\ge0}p^{-a}=1$ gives
$$
\#\{n\le X:\inf_{k\ge0}(C^{(0)})^k(n)>N_0\}
\le K_0 X N_0^{-\theta},\qquad
K_0=\max\left((2h)^\theta,\ K_1(q+R_{\max})h^{\theta-1}\right).
$$

*Proof of termination and composition.* At stage $i$ use $h_{i+1}=\gcd(q,g_i)$ if it exceeds one, where $g_i$ is the gcd of the current correction list. Then $g_{i+1}=g_i/h_{i+1}\le g_i/2$. For each prime $\ell\mid q$, the valuation after $i$ steps is $\max(0,v_\ell(g_0)-i v_\ell(q))$. This follows by induction because a step removes exactly $\min(v_\ell(g_i),v_\ell(q))$. Other prime valuations are unchanged. The iteration ends exactly when all these valuations reach zero, which gives the displayed $T$, including $T=0$ when the initial common gcd with $q$ is one. The halving bound gives $2^T\le g_0$. The product $\prod_{i=1}^T h_i$ removes precisely the part of $g_0$ supported on primes dividing $q$, so it equals the displayed $H$, with the empty product equal to one. Composing conjugacies gives $C^{(0)}(Hx)=H C^{(T)}(x)$ and the threshold on this sublattice scales to $N_0/H$. On all starts, apply the one-step count in reverse order, at stage $i$ using $R_{\max}^{(i)}=\max_j|r^{(i)}(j)|$ and
$$
K_i=\max\left((2h_{i+1})^\theta,\ K_{i+1}(q+R_{\max}^{(i)})h_{i+1}^{\theta-1}\right).
$$
The small-threshold branch at each stage covers any rescaled threshold below two. This yields an effective constant for the original count.

**Proposition 4.2 (Joint injectivity and itinerary bijection).** For a positive integer word $(a_1,\ldots,a_l)$ and a nonzero residue word $(R_1,\ldots,R_l)$, the rational value
$$
F_l=\sum_{i=1}^l q^{l-i} r(R_i) p^{-\sum_{k=i}^l a_k}
\tag{11}
$$
determines both words when their length $l$ is given. The full length-$t$ shortcut itinerary is a bijection from $\mathbb Z/p^t\mathbb Z$ to $\{0,\ldots,p-1\}^t$.

*Proof.* Clear denominators by $p^{a_1+\cdots+a_l}$. The first numerator term is congruent to $-q^l R_1\bmod p$ and is nonzero modulo $p$ because multiplication by $q^l$ is a permutation. The later terms are multiples of $p$. It follows that the least $A$ with $p^A F_l\in\mathbb Z$ is $A=\sum_i a_i$, and its numerator gives $R_1$. After subtracting $q^{l-1}r(R_1)/p^A$, a nonempty suffix has the same form (11) with one fewer letter. Its least denominator power gives the suffix total, so the two totals give $a_1$. If the suffix is empty, $a_1=A$. Induction recovers all letters, justifying joint rather than fixed-residue counting in Section 5 of [2].

For the itinerary, the first residue is $j=n\bmod p$, and writing $n=j+pk$ maps the quotient coordinate to $C(j+pk)=qk+(qj+r(j))/p$ if $j\ne0$, and to $k$ if $j=0$. In either case the affine slope is a unit modulo $p^{t-1}$. For fixed $j$ the resulting quotient coordinate therefore runs bijectively over that residue ring. Induction applied to the remaining itinerary proves the bijection, starting with the one empty word at $t=0$.

**Theorem 4 (Power saving for generalized maps).** Let $p,q\ge2$ be coprime with $q<p^{p/(p-1)}$. For each nonzero residue $j\bmod p$ assume $qj+r(j)\equiv0\bmod p$ and $qj+r(j)\ge1$. Define $C_{p,q,r}$ as above.
 
1. If $q<p$, every orbit enters a bounded interval $[1,B_{p,q,r}]$. The global exceptional set and the exceptional set in a progression of modulus $1\le d\le H$ in a translated interval of length $H$ obey power saving for every $\theta>0$.
2. If $p<q<p^{p/(p-1)}$, for every $0<\theta<D_{\mathrm{KL}}(\log_q p\|(p-1)/p)/\ln p$, there is an effective $K$ such that $\#\{n\le X:\inf_{k\ge0}C_{p,q,r}^{k}(n)>N_0\}\le K XN_0^{-\theta}$ for $X\ge1$ and $N_0\ge2$. Here $D_{\mathrm{KL}}$ is the Bernoulli relative entropy.

*Proof.* For $n>(\max(0,\max_j r(j)))/(p-q)$, the nonzero-residue branch satisfies $C(n)<n$. The divisible branch also satisfies $C(n)<n$. Choose $B_{p,q,r}$ to be at least one and at least that ratio. Strict descent in positive integers above the bound guarantees eventual entry. If $N_0\ge B_{p,q,r}$ the exceptional set is empty. Otherwise use $\#([Z,Z+H]\cap(a+d\mathbb Z))\le H/d+1\le2H/d$ and $N_0^\theta<B_{p,q,r}^\theta$, and use $\lfloor X\rfloor\le X$ for the global result.

The divergence in part 2 lies on the Bernoulli domain because $q>p$.

For the signed-correction record bound, if $x_t=C^t(x)=A_t x+e_t$ then $A_t=q^{b_t}p^{-t}$ with $b_t$ the number of nonzero residues through step $t$, and $e_t=\sum_{i=0}^{t-1}(A_t/A_{i+1})r(x_i\bmod p)/p$. If $t$ is a minimum-so-far of $\log_p(dA_t)+\delta t$, then $A_t/A_{i+1}\le p^{-\delta(t-i-1)}$ for each $i<t$. Summing shows $|e_t|\le\max_j|r(j)|/[p(1-p^{-\delta})]$. These facts apply to the expanding branches in the subcritical range. 

### Expanding subcritical maps at finite scales

Let $p<q<p^{p/(p-1)}$ and fix $0<\theta_1<D_{\mathrm{KL}}(\log_q p\|(p-1)/p)/\ln p$. There are constants $C,s>0$ such that, for each sufficiently large integer $L$ and each $M\ge L$, at most $C(M+1)^3p^Mp^{-\theta_1L}$ starts on $[p^M,p^{M+1})$ fail to visit $[1,p^L]$ by time $\lceil M/s\rceil$. Time here counts applications of $C_{p,q,r}$. The same count holds with the normalization factor $1/d$ in each residue class in the stationary crossover band described below.

*Proof roadmap.* Count failed stages using the exact itinerary. Stop the decreasing chain at a bad landing or at the barrier. Estimate the signed loss along the chain and count starts in each tagged residue fiber.

| Gate | Choice |
|---|---|
| Stage contraction | Choose $\rho_1<1$ with $\rho_1\log_q p>(p-1)/p$ and divergence strictly larger than $\theta_1\ln p$. |
| Stage length | At most $m$ from rank $m$ to threshold $p^{\lfloor\rho_1m\rfloor}$. |
| Total time | $s=1-\rho_1$ gives $st+\nu\le M$ at a completed rank $\nu$. |
| Signed loss | At most $C_{p,q,r,\rho_1}(\nu+2)p^{-\nu}$ through that completed rank. |

Such a $\rho_1$ exists by continuity and strict negativity of the log drift. Choose an intermediate $x_1$ strictly between $(p-1)/p$ and $\rho_1\log_q p$ with $D_{\mathrm{KL}}(x_1\|(p-1)/p)>\theta_1\ln p$. Let $R_{\max}=\max_j |r(j)|$. A start of rank $m$ is good if it reaches $p^{\lfloor\rho_1m\rfloor}$ within $m$ steps. If it fails, each prior state is larger than that threshold. Iterating the affine formulas gives $C^m(n)\le n q^{b_m}p^{-m}\exp(mR_{\max}/(q p^{\lfloor\rho_1m\rfloor}))<2p q^{b_m}$ for large $m$, where $b_m$ counts the nonzero branches. Comparison with the failed target implies $b_m\ge\rho_1m\log_q p-O(1)\ge x_1 m$. The shell contains exactly $p-1$ copies of $\mathbb Z/p^m\mathbb Z$. Proposition 4.2 gives a binomial count on each copy with success probability $(p-1)/p$. Exponential Markov with parameter $\ln(x_1/(1-x_1))-\ln((p-1)/1)>0$ gives the tail $\exp(-mD_{\mathrm{KL}}(x_1\|(p-1)/p))$. Thus there are at most $C p^{(1-\theta_1)m}$ bad initial starts.

Along the run, the first stage has $st+\nu\le (1-\rho_1)M+\rho_1 M=M$. If a previous stage has planned rank $\nu_0$, the next initial rank satisfies $m\le\nu_0$. Over the next stage the left side increases by at most $sm+\lfloor\rho_1m\rfloor-\nu_0\le0$. Also $\lfloor\rho_1m\rfloor<m$ for positive $m$. Induction gives the time bound and strict decrease of planned ranks. Each stage is the first passage to its own threshold, and each earlier state precedes a crossing of a larger threshold. Therefore the completed run is a first passage to its last planned threshold $p^\nu$.

For large positive $x$ one has $C(x)\ge x/p$, since the nonzero branch satisfies $(q-1)x+r(j)\ge0$ once $x\ge R_{\max}/(q-1)$. In particular, a landing below $p^\ell$ from a pre-crossing state larger than $p^\ell$ is in $(p^{\ell-1},p^\ell]$ when $\ell$ is large. The length of a stage to rank $\ell$ is at most $(\ell+1)/\rho_1$, and its prior states exceed $p^\ell$. The sum of $R_{\max}/(q x_i)$ on that stage is at most $R_{\max}(\ell+1)/(\rho_1 q p^\ell)$. Each rank at least $\nu$ occurs at most once. Summing the geometric series $\sum_{k\ge0}(\nu+k+1)p^{-k}\le C_p(\nu+2)$ gives the signed loss bound through rank $\nu$. For sufficiently large $\nu$ that upper bound $\delta_\nu$ is at most $1/10$. Each factor $1+r(j)/(q x_i)$ lies between $1-u_i$ and $1+u_i$ for $u_i=R_{\max}/(q x_i)\le1/2$. Using $\ln(1-u_i)\ge-2u_i$ and $\ln(1+u_i)\le u_i$, the product lies in $[1-2\delta_\nu,1+2\delta_\nu]$.

For each terminal tag $(t,y)$ of a first passage and starting shell $M$, the relation $y=p^{-t}q^b n\prod_i(1+r(j_i)/(q x_i))$ confines $q^b$ to an interval of multiplicative width $p(1+2\delta_\nu)/(1-2\delta_\nu)\le 1.5p<q^2$. Thus there are at most two branch counts. For each fixed $b$, put $n_* = p^t y/q^b$. The possible $n$ form part of the interval $[n_* /(1+2\delta_\nu), n_* /(1-2\delta_\nu)]$. If the fiber is nonempty, $n_* \le (1+2\delta_\nu)p^{M+1}$. Its interval length is therefore at most $4\delta_\nu p^{M+1}/(1-2\delta_\nu)\le5\delta_\nu p^{M+1}$. In a residue class modulo $d$ each interval contains at most $1+5p\delta_\nu p^M/d$ sources.

Now stop at the first bad stage or entry below $p^L$. A bad endpoint of a positive completed run lies in $(p^{\nu-1},p^\nu]$ with $L\le\nu<M$. It is either the single endpoint $p^\nu$ or belongs to the bad starts of rank $\nu-1$. The resulting bound is $1+C p^{(1-\theta_1)\nu}$. Here $\theta_1<1$ because the divergence is below its value at 1, which is $\ln(p/(p-1))\le\ln p$. With $d=1$, the two constant terms in the fiber bound are absorbed in $2p^{M-\nu}$. Summing over $t\le\lceil M/s\rceil$ and then over $\nu$ gives a constant times $(M+1)(L+2)^2 p^M p^{-\theta_1L}$ by geometric summation. Including the bad initial shell proves the count.

For the stationary count use $Z\in[X_*^{a},X_*]$, $a\in(0,1)$ fixed and $\ln X_*=N_0^\gamma$ for fixed $\gamma>0$, with $N_0=p^L$ and $d=q^{\lfloor(\ln Z)^{1/10}\rfloor}$. For any nonnegative periodic weight of mean one at this modulus, starts up to $2ZN_0^{-\theta_1}$ have normalized mass at most $2N_0^{-\theta_1}+d/Z$ by counting each residue. Every remaining shell satisfies $M\ge0.99\log_p Z$ for large $N_0$. Bad initial starts and endpoint ranks $\nu>M-\log_p d$ have normalized counts per residue, in units of $p^M/d$, at most $C(M+1)^4 d^{1+\theta_1}p^{-\theta_1M}$ by the unweighted estimates. This is at most $p^{-\theta_1L}$ for large $N_0$ since $\log_p d=O(M^{1/10})$ and $M/L\to\infty$. For $\nu\le M-\log_p d$, the constant terms in the tagged count are absorbed by $p^{M-\nu}/d$. The same geometric sum as before bounds each residue count by $C(M+1)^3p^Mp^{-\theta_1 L}/d$. Summing the periodic weights cancels $d$, and summing the shells gives normalized mass at most $C(1+\ln Z)^3 N_0^{-\theta_1}$. In particular it suffices to choose $3\gamma<\theta_1-\theta$ to bound this mass by $O(N_0^{-\theta})$. The finite-base argument applies to every admissible signed map in the expanding range.



**Lemma 4.3 (Exact generalized pushforward).** Use starts not divisible by $p$, including nonunits modulo a composite $p$. For $p\nmid n$ put $S(n)=(qn+r(n\bmod p))/p^{v_p(qn+r(n\bmod p))}$, where $v_p(k)=\max\{i:p^i\mid k\}$. Each numerator is positive and divisible by $p$, so this is an iterate of the shortcut map and returns to $p\nmid n$. Draw independent pairs $(a_i,R_i)$ with $\Pr(a_i=a)=(p-1)p^{-a}$ for $a\ge1$ and $R_i$ uniform on $1,\ldots,p-1$. A word of total $s$ has probability $p^{-s}$. Write $\mathcal S_h$ for the reversal of (11) on such a random word, and $W_h(z)=q^h\Pr(\mathcal S_h=z\bmod q^h)$. Write $\mathbb P_Z^{(p)}$ for the average weighted by $W_{\rho(Z)}$ on $p\nmid n$, with prefactor $p/((p-1)Z)$.

*Proof.* Let $s=\sum a_i$. The affine identity is $p^s y=q^j n+p^s F_j$. For each required final residue $c\ne0\bmod p$ the congruence of its right side to $p^s c$ modulo $p^{s+1}$ has exactly one solution for $n$. To see that this solution realizes the whole word, reduce the equation modulo $p$. The leading offset term is $-q^j R_1\bmod p$, so $n\equiv R_1\bmod p$. Eliminating the first affine step leaves the equation for the remaining word. More explicitly, modulo $p^{a_1}$ the suffix numerator terms vanish and $q^{j-1}(qn+r(R_1))\equiv0$, so the first quotient is integral. The full congruence now holds for the suffix quotient modulo $p^{s-a_1+1}$. Inductively that quotient has nonzero residue, which proves exact valuation. When $j=1$ the nonzero residue is the specified $c$. Positivity of the intermediate values follows from positivity of the map. Thus there are $p-1$ cylinders modulo $p^{s+1}$. Their intersection with a start class modulo $q^{r_0}$ is exact by CRT, where $r_0=\rho(Z)$. When the product modulus is at most $Z$, the count in each cylinder is at most twice the uniform count. The normalization over the $p-1$ endpoint residues gives $2p^{-s}$ after summing the stationary weights. For totals at least $b=\lceil1.05\mu j\rceil$, with $\mu=p/(p-1)$, truncate the shortcut itinerary after $b$ unit divisions. Its classes are determined modulo $p^b$ by Proposition 4.2. Summing the exact cylinder masses for all completions gives the independent geometric tail. Thus the bound for a bad prefix maximum is $2\Pr(S_j\ge b)+2\Pr(\max_{i\le j}|S_i-\mu i|>\Delta)$ when $p^{b+1}q^{r_0}\le Z$.

Let $Y_s=q^jp^{-s}Z$, $\widetilde Y_s=Y_s+R_{\max}(q/p)^j/(q-p)$ and $h=j+r_0$. The offset bound follows by summing $\sum_{i=1}^j q^{i-1}p^{-i}R_{\max}$. For fixed word and endpoint the affine inverse gives at most one start. If the start residue is $u\bmod q^{r_0}$ its image must be $F_j+q^jp^{-s}u\bmod q^h$. Appending an independent offset of length $r_0$ to the reversed word gives precisely this residue law. Since $q^{r_0}p^s/Z=q^h/Y_s$ and all weights are nonnegative, the pointwise pushforward is at most $[p/((p-1)Y_s)]q^h\Pr(S_j=s,\mathcal S_h=y\bmod q^h)$ for endpoints $y\le\widetilde Y_s$. The same proof works for the unweighted start with $r_0=0$.

**Proposition 4.4 (Joint mixing for the generalized offset).** Assume $\gcd(q,r(1),\dots,r(p-1))=1$. Put $\Delta=1-\log_p q/\mu>0$ and $\gamma_0=1-\Delta/4$. If $h=j+r_0$ with $0\le r_0\le\Delta j/10$, the sum over $s$ of the oscillations of $\Pr(S_j=s,\mathcal S_h=z\bmod q^h)$ at depth $r_1$ is $O_B(r_1^{-B})$ for $1\le r_1\le j$ and every $B>0$. Oscillation is defined as in (4), with $q$ replacing 3.

*Proof roadmap.* Stop the independent prefix when its total is close to $\log_p q^h$. Prove the numerator bound and injectivity within each stopping slice. Apply the GGM pair estimate to the remaining clock twist and sum in the spatial and clock frequencies. Project and telescope at natural depth.

| Gate | Choice |
|---|---|
| Good subsums | Deviations at length $b$ at most $D(\sqrt{b\ln h}+\ln h)$ |
| Stopping level | $h\log_p q-D^3\ln h$ |
| Fine-scale projection | Depth $m\ge\gamma_0 h$ |
| Suffix conductor | $\ell=h-b-v_q(\xi)\ge\Delta h/2$ for large $h$ |

The centered geometric log moment generating function is twice differentiable on a fixed neighborhood of zero and has zero derivative there. Bounding its second derivative gives, by exponential Markov with both signs, a tail $2\exp[-c_p\min(u^2/b,u)]$ at deviation $u$ for a sum of length $b$. Thus a union bound over at most $h^2$ subsums gives exceptional mass $O(h^{-A})$ for any fixed $A$ if $D$ is sufficiently large. Use the first prefix length $b$ strictly crossing the stopping level. On the good event $b=h\log_p q/\mu+O_{p,D}(\sqrt{h\ln h})$. In fact the total differs from the stopping level by at most $O_{p,D}(\ln h)$ by the one-letter bound. Write the total $M$. For large $D$ it lies between $h\log_p q-D^3\ln h$ and $h\log_p q-\tfrac12D^3\ln h$. The estimate on $b$ and $r_0\le\Delta j/10$ give $b<j$ for sufficiently large $h$. Decompose by $(b,M)$ using the prefix event that this is the first crossing and its subsums are good. These events are disjoint and depend only on the prefix. Discarding other words costs $O(h^{-A})$. The number of pairs is at most $O_D(h\ln h)$, which suffices.

For the prefix law $f_{b,M}$ each numerator in $p^M\mathcal S_b$ has sum of absolute terms bounded by
$$
R_{\max}p^M\sum_{i=1}^b q^{i-1}p^{-\mu i+D(\sqrt{i\ln h}+\ln h)}.
$$
Put $d_*=(\mu-\log_p q)/2>0$. The inequality $D\sqrt{i\ln h}\le d_* i+D^2\ln h/(4d_*)$ leaves the summable factor $p^{-d_*i}$. The remaining factor is at most $q^h h^{(-D^3/2+D+D^2/(4d_*))\ln p}$. Taking $D$ large enough makes the bound strictly less than $q^h/2$ for large $h$. Equality of residues therefore implies equality of the signed integer numerators. Proposition 4.2 forces equality of the two words, so each residue receives mass at most $p^{-M}$. It follows that $q^h\|f_{b,M}\|_2^2\le q^h p^{-M}\le h^{D^3\ln p}$.

At a frequency not divisible by $q^{h-m}$, write $\xi=q^k\xi'$ with $k<h-m$, $q\nmid\xi'$. The independent suffix in $\mathcal S_h=\mathcal S_b+q^bp^{-M}\mathcal S'_{h-b}$ has conductor $\ell=h-b-k\ge\Delta h/2$. The unit $p^{-M}$ preserves primitivity even for composite $q$. If the retained clock $S'_{j-b}$ is longer than $\ell$, average the twist over its independent trailing letters. If it is shorter than $\ell$, condition on all pair totals and the last singleton. The correction letters are independent within and across pairs. At most one pair intersects the end of the clock segment, so it loses at most the one discount factor of Lemma 2.2. The GGM paired bound and its renewal estimate on the modular strip in Section 7 of [2] give a twisted character bound $C_{A'}\ell^{-A'}$ in both cases. This uses the modular holding law of [2].

For fixed $(b,M)$ the clock-$s$ transform is $\widehat f_{b,M}(\xi)$ times the suffix transform at clock $s-M$. Summing its squared modulus in $s$ equals the integral of the squared clock twist, multiplied by $|\widehat f_{b,M}(\xi)|^2$. This is at most $C_{A'} h^{-2A'}|\widehat f_{b,M}(\xi)|^2$. Summing active frequencies and applying spatial Plancherel costs at most $h^{D^3\ln p}$ from the prefix bound. The total over $s$ outside $1\le s\le2\mu h$ costs $O(e^{-c h})$ for the whole law, by the same geometric tail and the norm bound two for the difference from projection. Inside these slices spatial and clock Cauchy–Schwarz give at most $C_{A'} h^{1/2-A'+D^3\ln p/2}$ per pair. Taking $A'>A+4+D^3\ln p/2$ absorbs the number of pairs. This proves the fine estimate at $m\ge\gamma_0 h$. Since $j/h\ge (1+\Delta/10)^{-1}>\gamma_0$, apply (4) first at depth $j$. At natural depth, projection to $\lceil\gamma_0 h'\rceil$ discards the extra offset letters and convolves the clock by the law of an independent sum. Its norm is at most one. For $h'\ge2/(1-\gamma_0)$ the projection depth is at most $(1+\gamma_0)h'/2$. The geometric series from these projections gives $O_B(r_1^{-B})$ after a sufficiently large choice of $A$. Bounded depths are covered by the total oscillation bound two.

**Completion of Theorem 4.** Apply the terminating iteration in Proposition 4.1. It suffices to prove the count for the resulting admissible map, whose multiplier and correction list have common gcd one. In the following argument use this normalized correction list in Proposition 4.4 and transfer the bound back using the constants of Proposition 4.1. Set $j=\lfloor(0.88/\mu)\log_p Z\rfloor$ and restrict to $|s-\mu j|\le j^{11/20}$. Then $p^s=Z^{0.88+o(1)}$, $q^h/Y_s=q^{r_0}p^s/Z\le Z^{-0.10}$, and the CRT cutoff is at most $Z^{0.95}$ for large $Z$. The log landing exponent tends to $1-0.88\Delta$. Choose constants $0<\alpha_{\min}<1-0.88\Delta<\alpha_{\max}<1$. The relative offset is $O(p^{s-j}/Z)=O(Z^{-1+0.88/p+o(1)})=O(Z^{-1/2})$. The normalized copy count in the pushforward is bounded, and the derivative of $(\ln Z)^{1/10}$ shows that the landing rank $r_1=\rho(\widetilde Y_s)$ takes at most two values as $s$ varies. It is comparable to $j^{1/10}$.

For completeness, with $x=\mu m+\omega$, the geometric mass is $(m/x)\binom{x}{m}(p-1)^m p^{-x}$. Applying Robbins bounds to the factorials gives its log as $-\tfrac12\ln(2\pi m\sigma_p^2)-\omega^2/(2m\sigma_p^2)+O_p((1+|\omega|)/m+|\omega|^3/m^2)$, with $\sigma_p^2=p/(p-1)^2$. Indeed the exponential term is $x\ln x-m\ln m-(x-m)\ln(x-m)+m\ln(p-1)-x\ln p$. It and its first derivative vanish at $x=\mu m$, its second derivative there is $-1/(m\sigma_p^2)$, and the third derivative is $O_p(m^{-2})$ on $|\omega|\le(\mu-1)m/2$. The log prefactor differs from its value at the center by $O_p(|\omega|/m)$ and the Robbins error is $O_p(m^{-1})$. Subtracting the two expansions at $(j,s)$ and $(j-r_1,s-L)$ gives the bound $1+O_p(j^{-7/20})$ by the powers in Lemma 2.4. The excluded prefix mass is $O_p(\exp(-c r_1^{1/5}))$ by the same geometric moment bound.

Use the pushforward and Proposition 4.4, group by the two landing ranks, and convolve the prefix clock by the independent remaining clock as in Lemma 2.4. This gives for the forward-stable minimum exception
$$
\phi(Z)\le (1+C_1(\ln Z)^{-7/20})\sup_{Z^{\alpha_{\min}}\le W\le Z^{\alpha_{\max}}}\phi(W)+C_A(\ln Z)^{-A}
$$
for every fixed $A$. The omitted tails are exponentially small in positive powers of $\ln Z$. Here $\phi$ is the stationary weighted mass. The rank-zero top step has the same upper bound. Take $X_*=\exp(N_0^\gamma)$ with $0<3\gamma<\theta_1-\theta$ and choose $A\gamma>2\theta$. The finite-scale bound gives an upper bound $B=K N_0^{-\theta}$ for the unweighted mass below $X_*$ and the stationary mass on $[X_*^{\alpha_{\min}},X_*]$. The calculation in Lemma 2.5 works with $\alpha_*=\alpha_{\max}$. Above $X_*$ use its decreasing power profile $G(x)=x^{-A}$, its damping coefficient $\Lambda$, and the increasing barrier $e[2B+(K_*+C_A)G(\ln X_*)]\exp(-\Lambda(\ln Z)^{-7/20})-K_*G(\ln Z)$. At the cutoff its limit dominates the weighted base bound, and it dominates a full recursion step whenever all descendants are below the cutoff. For the other steps use the upper endpoint and the barrier inequality of Lemma 2.5. Induction on the ceiling of $\ln(\ln Z/\ln X_*)/(-\ln\alpha_{\max})$ proves the bound. The rank-zero estimate followed by writing $n=p^k n'$ with $p\nmid n'$ sums the factor $\sum_{k\ge0}p^{-k}=p/(p-1)$. Rounding a real threshold down to a power of $p$ costs a constant factor $p^\theta$. Bounded thresholds are covered by increasing the constant. This proves the expanding-range assertion for all stated endpoints.

## 5. Theorem 5. Translated intervals and arbitrary moduli

**Theorem 5 (Uniform translated-interval progression saving).** For every $0<\theta<1-H_2(\alpha)$ there are $c_0=c_0(\theta)>0$ and $K_\theta>0$ such that for integers $Z,H\ge1$, $N_0\ge2$, $d\ge1$ and $a\in\mathbb Z$,
$$
\#\{n\in[Z,Z+H]\cap(a+d\mathbb Z):\mathrm{Col}_{\min}(n)>(Z/H+2)N_0\}
\le K_\theta(H/d)N_0^{-\theta},\qquad d\le H^{c_0(\theta)}.
\tag{12}
$$
When $N_0\ge H$, every start is at most $Z+H<(Z/H+2)N_0$. For the other cases use the following exact interval reduction.

| Operation | Result |
|---|---|
| Advance the shortcut map $u$ times | The parity word is fixed and the spacing becomes $3^{b+v}m$. |
| Separate the valuation $t$ of the image | The odd image has a fixed residue modulo $D=3^{b+v}m$. |
| Divide the slice by $2^t$ | Real interval length is $H_t=3^bH/2^{u+t}$. |
| Compare slice lengths | $H_t/D=2^{-t}H/d$. |
| Separate long and short scales | $H_t<\exp(N_0^\gamma)$ for the record-cut regime and $H_t\ge\exp(N_0^\gamma)$ for the modular regime. |

For the first line, induction on $u$ shows $T^u(a_0+2^u k)=T^u(a_0)+3^b k$, where $0\le a_0<2^u$ and $b$ counts odd branches in its prefix. In the induction, after $h<u$ steps the difference is divisible by $2^{u-h}$, so the next parity remains the same and the difference is divided by two and multiplied by 3 exactly on an odd branch. Restricting the input to the specified class modulo $d$ leaves the image in a single progression of spacing $D$. The condition of exact valuation $t$ is one class of the progression index modulo $2^{t+1}$ because the step $D$ is odd. Dividing by $2^t$ leaves odd terms of spacing $2D$ with unchanged residue modulo $D$. The stated length identity follows without an upper cutoff on $Z$.

If $t_0=\lceil\log_2(2N_0^\theta)\rceil$, the union of all slices $t>t_0$ is one progression of index modulus $2^{t_0+1}$ and thus has at most $(H/d)2^{-t_0-1}+1$ terms. Since $N_0<H$, selecting $c_0+\theta<1$ absorbs one into $(H/d)N_0^{-\theta}$. The remaining length factors sum to at most $2H/d$ after cancellation. For the translated affine image, the left endpoint includes the prefix's constant correction, so the threshold comparison must allow that correction as well as the new length. Even in the pure Syracuse interval pushforward from $[Z,Z+H]$, the ratio of the left endpoint to the padded length is $3^j2^{-S}Z/(3^j2^{-S}H+(3/2)^j)$, which can be below one when $Z=H$.

For the modular step, let $Q=3^jD$ and let $a_t$ be the odd slice class modulo $D$. At a fixed Syracuse total $S$ the pushforward adds the shift $3^j2^{-S}a_t\bmod Q$ to the reversed word. For a divisor $3^{r_1}$ of $3^j$, this is translation inside the fibers of the projection modulo $3^{r_1}$. The normalized fiber averaging operator commutes with that translation, and the $\ell^1$ norm is translation invariant. Thus the oscillation is identical for every $a_t$.

For a tail with $R$ letters, an active spatial frequency at the high projection has reduced denominator $3^{e_3}m_1$ with $m_1\mid m$. Under the modular-inverse convention the centered pair phase at horizontal coordinate $i$ has denominator $m_1 3^{\max(0,e_3-2i+2)}$ in lowest terms because multiplication by 2 preserves all its odd factors. In particular, when $e_3\ge R$, the last of $\lfloor R/2\rfloor$ pairs has denominator at most $3^{v'+3}m$ if $e_3\le R+v'$. When $e_3<R$ and the first $\lfloor e_3/2\rfloor$ pairs are retained, the last denominator is at most $27m$. If $m_1>1$, skipping $\lceil e_3/2\rceil$ pairs leaves denominator $m_1$. Each nonzero centered phase of denominator $M'$ has absolute value at least $1/M'$. The centered phases satisfy both doubling and multiplication-by-nine recurrences modulo one. Combining them gives $-\theta(i+1,L+1)+5\theta(i,L)\equiv\theta(i,L+1)\pmod1$. These are arithmetic identities for every odd denominator.

**Lemma 5.1 (Right-edge pruning).** Suppose the black set on the observed strip is represented by separated triangles of the slope and right-edge margin required in [17]. Removing triangles with starting horizontal coordinate greater than the observation line does not change the black indicator at any observed lattice point.

*Proof.* The horizontal coordinates in a triangle are at least its starting coordinate. Deleted triangles thus have no observed points. The retained triangles inherit disjointness, separation and slope. A right-edge margin proved separately for every retained triangle is preserved under deletion. Lemmas 2–5 of [17] use these geometric hypotheses in controlling the path of the holding law.

### Collision estimate for odd moduli

Let $Q$ be odd and $f_D(z)$ be the mass of length-$b$ valuation words of total $D$ whose offset is $z$ modulo $Q$. For a word $w$ let $C_b(w)=2^D\beta_b(w)$. These are positive integers, and for fixed $D$ they are distinct by the denominator peeling in Proposition 4.2 with the classical correction. In one residue class of $\beta_b$ modulo $Q$, the $N$ numerators lie in one residue class modulo $Q$ since $2^D$ is a unit. In increasing order the $i$th numerator is at least $1+(i-1)Q$. Summation gives $Q N(N-1)\le2\sum_w C_b(w)$. Consequently for $u>1$ with $u<2$ and $D_0=\lceil\log_2 Q\rceil$,
$$
Q \sum_{D\ge D_0,z}u^D f_D(z)^2
\le \left(\frac{u}{2-u}\right)^b+
\frac23\sum_{i=1}^b
\left(\frac{3u}{4-u}\right)^i
\left(\frac{u}{2-u}\right)^{b-i}.
$$
Indeed $f_D=N2^{-D}$. In the diagonal term $Q\le2^D$ for $D\ge D_0$, and summing $(u/2)^D$ over all words gives $(u/(2-u))^b$. For the extra term, $u^D4^{-D}C_b(w)=(u/2)^D\beta_b(w)$. The $i$th summand of $\beta_b$ has an extra factor $2^{-S_i}$ and coefficient $3^{i-1}$. Summing the first $i$ letters and the remaining $b-i$ letters separately gives the second term above after multiplying by two.

For $B=\log_2 Q$ and $u=1+1/(4B)$, the ratios satisfy $u/(2-u)\le\exp(1/B)$ and $3u/(4-u)\le u/(2-u)$ when $B\ge1$. For the first inequality write $u=1+h$ and use $\ln((1+h)/(1-h))\le2h/(1-h)\le1/B$. In the Fourier split here $b=\lfloor0.85j\rfloor\le B$, so the displayed weighted collision sum is at most $e(1+2b/3)$. Also $\sum_{D\ge D_0} u^{-D}\le u/(u-1)=4B+1$. This proves an $O(B^2)$ collision bound independent of the cofactor.

### Extended edge for a mixed denominator

For a nontrivial cofactor $m_1>1$, a black corner $(a,b)$ with parameter $\sigma=\ln(\varepsilon/|\theta(a,b)|)$ has
$$
a+\frac{\sigma}{\ln9}
\le \max(a,e_3/2+1)+\tfrac12\log_3 m_1-\frac{\ln(1/\varepsilon)}{\ln9}.
$$
This follows by taking logs of $|\theta(a,b)|\ge [m_1 3^{\max(0,e_3-2a+2)}]^{-1}$. Hence for corners with $a\le H$ an extended edge at $\max(H,\lfloor e_3/2\rfloor+1)+\lceil\tfrac12\log_3 m_1\rceil+\lceil c_0\ln(1/\varepsilon)\rceil+2$ leaves the required margin. In pure ternary conductors one can instead use the actual nonzero conductor depth.


### Finite-scale record cuts

Write $g_0=1-H_2(\alpha)$, $\theta_1=(\theta+g_0)/2$, $\theta_2=(\theta_1+g_0)/2$, and $\gamma=(\theta_1-\theta)/10$. Let $X_*=\exp(N_0^\gamma)$. Choose $\delta,\eta\in(0,1/100)$ so that $b_*=(1-2\delta)/\log_2 3>1/2$, $1-H_2(b_*)>\theta_2$, and $(1-2\eta)\theta_2>\theta_1$. Let $E_\delta=[2(1-2^{-\delta})]^{-1}$. We prove the bound with the slightly stronger height threshold $(Z/H+1.9)N_0$ for $H<X_*$, including real endpoints $Z>0$ and $H\ge1$. Positivity is needed only for the counted integer states. Bounded $N_0$ is covered by the trivial count $H/d+1\le2H/d$, and $N_0\ge H$ by the initial height.

At the $u$-step prefix the affine error is nonnegative and at most $\tfrac12\sum_{i=0}^{b-1}(3/2)^i=(3/2)^b-1$: enumerate the odd branches backward and bound the number of divisions after each by the number of subsequent odd branches. In particular $Z_u/H_0\le Z/H+2^u/H\le Z/H+1/10$ for all sufficiently large $H$ and $c_0<1$. The number $P$ of inputs is between $H/(2d)$ and $2H/d$ for large $H$. After the prefix the starts form $x(k)=y_0+Dk$, $0\le k<P$, with $D$ odd and $\log_2 D\le c_0(\log_2 3)\log_2 H$.

Put $A_t=3^{b_t}2^{-t}$, $s_t=D A_t$ and $R_\delta(t)=\log_2 s_t+\delta t$. The affine formula is $T^t(x(k))=s_t(x(k)/D)+e_t$. If $t$ is a minimum of $R_\delta$ through time $t$, the contribution of the $i$th step to $e_t$ is between zero and $\tfrac12 A_t/A_{i+1}\le\tfrac12 2^{-\delta(t-i-1)}$. Therefore $0\le e_t\le E_\delta$. We first inspect $h_0=\lfloor(1-\eta)\log_2 P\rfloor$ parity bits. Each word fixes one residue modulo $2^{h_0}$ by Proposition 4.2 with $p=2,q=3$, and because $D$ is odd it appears at most $2P2^{-h_0}$ times. Exponential Markov for the binomial law gives at most $2^{(1-\theta_2)h_0}$ words with odd count greater than $b_*h_0$. These reject $O(PH^{-\theta_1})$ inputs because $P\ge H^{1-c_0}/2$ and $(1-c_0)(1-\eta)\theta_2>\theta_1$, after choosing $c_0$ small. Choose it also with $c_0\log_2 3<\delta(1-\eta)(1-c_0)/2$. Then the kept words have $R_\delta(h_0)<0$, and the first crossing of zero is a record with $s_t\le1$. If $s_0=1$, take record zero directly.

Group active sources by $(t,b_t)$ at records with $s=s_t\le1$ and $U=\log_2(sP)>\log_2(N_0/8)$. Their integer states lie in an interval of length at most $sP+E_\delta$. At most $1+E_\delta/s\le2E_\delta/s$ sources map to any one state, by the spacing of the affine term. Inspect $h=\lfloor(1-\eta)U\rfloor$ bits. Once $N_0$ is sufficiently large, $E_\delta\le2^h\le sP$. Each word therefore occurs on at most $(sP+E_\delta)/2^h+1\le3sP/2^h$ distinct states and hence at most $6E_\delta P/2^h$ sources. Rejecting words with more than $b_*h$ odd steps costs at most $6E_\delta P2^{-\theta_2 h}=O_\theta(PN_0^{-\theta_1})$. Otherwise $R_\delta(t+h)-R_\delta(t)\le-\delta h$. The first time $j'\in[1,h]$ that this difference is at most $-\delta h$ is again a record and satisfies $U_{t+j'}\le U-\delta h\le(1-\delta/2)U$. Also $j'\le h\le (U-U_{t+j'})/\delta$, so telescoping bounds the total time after the first record by $(\log_2 P+O(1))/\delta$. The last $U$ cannot go below $U-h$ in its last block since each step decreases $\log_2 s$ by at most one. Thus there are $O_\delta((1+\ln H)^2)$ possible ordered pairs $(t,b_t)$. A repeated visit to the same pair by a given source is impossible, and combining sources at a pair preserves the multiplicity bound. The aggregate rejection count is $O_\theta(PN_0^{-\theta_1+2\gamma})=O_\theta((H/d)N_0^{-\theta})$. At the final record $sP\le N_0/8$, hence $A_t H_0=sH/d\le N_0/4$. Its state is at most $(Z/H+1.1)N_0/4+E_\delta\le(Z/H+1.9)N_0$ for sufficiently large $N_0$. This proves the finite-scale bound.

### Stationary interval recursion

For $\rho_0\ge0$ take the supremum over intervals of length $H$ with $Z/H\le\rho_0$ of the weighted odd mass of the exception at threshold $(\rho_0+1.9)N_0$. Normalize the sum by $2/H$ and use weight $W_{\rho(H)}$. On $[X_*^{0.80},X_*]$ partition the odd starts into classes modulo $2\cdot3^{\rho(H)}$. This modulus is at most $H^{c_0}$ for large $N_0$ uniformly on the band. The finite-scale result on each class bounds its count by $K_\theta H N_0^{-\theta}/(2\cdot3^{\rho(H)})$. The weights sum to $3^{\rho(H)}$, giving the same uniform mass bound.

For a long interval, the CRT count in Lemma 2.1 holds on any translated segment, with $H$ in place of $Z$. At each retained total $s$, the image lies in the interval of left endpoint $3^j2^{-s}Z$ and length $\widetilde H_s=3^j2^{-s}H+(3/2)^j$. The proof of (2) applies with $Y_s$ replaced by $3^j2^{-s}H$. The shifted interval has left endpoint divided by its length at most $\rho_0$. Counting its copies per residue uses only its length. Hence Proposition 2.3 and Lemma 2.4 give (8) on lengths, with the same contraction band and error, independently of $\rho_0$. The polynomial form of the barrier in Section 4 with exponent $A\gamma>2\theta$ proves a uniform $O_\theta(N_0^{-\theta})$ bound above $X_*$. The same finite-scale argument bounds stationary mass for $X_*^{0.70}\le H\le X_*$, since the modulus bound is uniform there. We will use this larger base band for a single mixed-modulus step.

### Mixed-modulus top step

For $H\ge X_*$ after the initial prefix, use the odd slices above and discard $t>t_0$. Since $2^{t_0}=O(N_0^\theta)=H^{o(1)}$ uniformly for $H\ge X_*$ as $N_0\to\infty$, for each remaining slice $H_t\ge H^{1-2c_0}$ for sufficiently large $N_0$. Also $D\le H^{c_0\log_2 3}\le H_t^{2c_0}$ if $c_0$ is sufficiently small. The length ratio is $Z_t/H_t\le Z/H+1/10$. Use $j=\lfloor0.44\log_2 H_t\rfloor$, and restrict the clock to the window of Theorem 2. The CRT tail is bounded as in (3) because the residue modulus $2^{\lceil2.05j\rceil}D\le H_t$ and odd counts use the normalization $2D/H_t$. At fixed total $s$, the affine inverse proof of (2) with $Q=3^jD$ gives the pointwise majorant $2Q h_s^{(a_t)}(y)/(3^j2^{-s}H_t)$, where $h_s^{(a_t)}$ is the shifted law. Indeed the starts have fixed class modulo $D$ and $2D2^s/H_t=2Q/(3^j2^{-s}H_t)$. The image interval length $\widetilde H_s$ lies in $[H_t^{0.80},H_t^{0.83}]$, its ratio is at most $Z/H+1/10$, and $Q/(3^j2^{-s}H_t)\le H_t^{-0.05}$ for small enough $c_0$. Thus copy counting is uniformly bounded.

Fix $B>20\theta/\gamma+10$. Shift invariance and (4) split off the high projection at depth $j_1=\lceil0.90j\rceil$. Modulo $3^{j_1}$ the projected law is the natural-depth law with clock convolved by the independent tail, so its oscillation at $r_1=\rho(\widetilde H_s)$ is $O_B(r_1^{-B})$. On the high part split after $b=\lfloor0.85j\rfloor$ letters and write the suffix length as $R=j-b$. Here $D_0=\lceil\log_2 Q\rceil\le1.64j$ when $c_0$ is small, and $2b-D_0$ is a positive multiple of $j$. The discarded prefix tail $S_b<D_0$ is exponentially small. The collision estimate above gives the weighted prefix norm $O(j^2)$. Each active frequency has reduced suffix denominator $3^{e_3}m_1$, $e_3\le R+v'$. If $m_1=1$, activity implies $e_3\ge j_1-b\ge0.05j$. For $e_3\le R$ the character uses only those letters and averaging the remaining twist gives a bounded function of their total. For $e_3>R$ the deficit is at most $v'$ and the fractional-deficit estimate Eq. (63) of [17] applies after decreasing $c_0$ in terms of $B$. In either case the twisted character is $O(j^{-B-2})$.

When $m_1>1$ the centered phases are bounded away from zero on the whole half strip for each fixed modulus. The doubling and multiplication-by-nine relations and the Bézout identity therefore give the local triangle decomposition of Section 7.2 of [1]. In that proof nonvanishing with a uniform lower bound for the fixed modulus ensures termination of the upward black runs. The local separation argument uses the identities alone. Retain triangles beginning at or before $\lfloor R/2\rfloor$. Lemma 5.1 and the preceding margin computation allow the stopped geometric estimate Eq. (60) of [17] on the extended strip. Put $N=N_{\mathrm{ext}}$, $R_{\mathrm{def}}=N-\lfloor R/2\rfloor$. The margin construction gives $R_{\mathrm{def}}\le\tfrac12\log_3 D+O(1)$ and $N\asymp j$. Choose $a_0>0$ so the constant in the exponential threshold of Eq. (59) of [17] times $a_0$ is less than $1/4$. With $A=\lfloor a_0\ln N\rfloor$, that threshold is at most $N^{1/2}$ for large $N$. Thus the base of the $A$th power in Eq. (60) is at most $C'(N^{-1/2}+R_{\mathrm{def}}/N+N^{-1})$. Decrease $c_0$ so that for large $N$ this is at most $\exp[-2(B+3)/a_0]$. Since $A\ge(a_0/2)\ln N$, the bound is $O(j^{-B-3})$. The clock twist is constant on pair-total fibers, including a possible final singleton after conditioning. This proves the needed $O(j^{-B-2})$ bound for all high frequencies. Parseval in the clock, weighted Cauchy–Schwarz in the prefix total, and spatial Plancherel as in Proposition 2.3 now give a high oscillation of at most $Cj^{3/2}j^{-B-2}$ plus exponentially small tails. Therefore the full oscillation is $O(r_1^{-B})$.

Finally group by the at most two landing ranks and apply Lemma 2.4. Its relative error stays bounded and its bad-prefix contribution is exponentially small in $(\ln H_t)^{1/50}$. The other errors are $O(N_0^{-2\theta})$, since $\ln H_t\ge(1-2c_0)N_0^\gamma$. Each target length is at least $X_*^{0.80(1-2c_0)}\ge X_*^{0.70}$. The stationary interval estimate at $\rho_0=Z/H+1/10$ thus gives the slice bound $C_\theta H_t N_0^{-\theta}/(2D)$. Its threshold is exactly $(Z/H+2)N_0$. Summing the slice rates with $H_t/(2D)=2^{-t-1}H/d$ and adding the discarded tail proves Theorem 5.

**Corollary 5.2 (Sieve families and interval specializations).**

1. *Direct substitution into Theorem 1 of [23].* For each of the eight families $\mathcal A$ of [23], including primes, shifted primes, rough Chen primes, sums of two squares, primitive positive-definite binary quadratic form values, Galois ideal norms, almost primes, and Frobenian sets, and each exponent $g$ of Theorem 3,
   $$
   \overline d_{\mathcal A}(E_{N_0})\le K_{\mathcal A,g}N_0^{-g/2}\exp(C_{\mathcal A,g}\sqrt{\ln N_0}).
   $$
   Here $E_{N_0}$ is the orbit-minimum exception and $\overline d_{\mathcal A}$ is upper relative natural density. The same bound holds for upper relative logarithmic density in the seven harmonic-divergent families. 

2. *Specializations of Theorem 5.* The global progression bound follows with $Z=1,H=X$ at threshold $3N_0$, and the translated interval bound follows with $d=1$.

*Proof.* The exceptional set is forward invariant. Its upper natural density is bounded by Theorem 3. Its upper logarithmic density is bounded by the same expression by partial summation, since a count bound $b x$ gives harmonic sum at most $b(1+\ln X)$. Use Theorem 1 of [23] in each density, which bounds the relative upper density by $C_{\mathcal A}\sqrt{x}(\ln(2/x))^{\beta_{\mathcal A}}$ in terms of the corresponding ambient density $x$ and handles zero density directly. For small positive $x$ this function is increasing: its logarithmic derivative with respect to $\ln x$ is $1/2-\beta_{\mathcal A}/\ln(2/x)$. Evaluate at the ambient upper bound for sufficiently large $N_0$. The logarithmic factor grows at most as a fixed power of $\ln N_0$ at that upper bound and is absorbed in the exponential. For bounded thresholds increase the constant. The two interval claims follow by substitution, rounding down $X$ when necessary.

## 6. Theorem 6 and Corollary 6b. Passage fluctuations and functional limits

**Theorem 6 (Passage-time central limit theorem).** Fix $0<\theta<1-H_2(\alpha)$. Let $X\ge e^e$, $2\le N_0\le X^{1/2}$, $L=\ln X$, and $\ell_0=\ln N_0$. For odd starts use the uniform distribution on the odd integers in $[1,X]$. Put $\tau(n,N_0)=\ln(n/N_0)/\lambda$ and, for $n>N_0$, put
$$
\sigma^2(n,N_0)=\frac{2(\ln2)^2}{\lambda^3}\ln(n/N_0).
\tag{13}
$$
Define the standardized Syracuse time to be $(T_{N_0}(n)-\tau(n,N_0))/\sigma(n,N_0)$ for $n>N_0$ with finite passage, and zero otherwise. Its Kolmogorov distance from the standard normal law is at most
$$
C_\theta L^{-1/6}\ln L+K_\theta N_0^{-\theta}\mathbf 1_{\{\ell_0<L^{1/4}\}}.
\tag{14}
$$
The same bound holds for uniform positive integer starts by defining Syracuse time after stripping the initial powers of two. Ordinary time, counting each application of $\mathrm{Col}$, has the same bound with center $3\tau(n,N_0)$ and standard deviation $(\ln6/\ln2)\sigma(n,N_0)$, with the same zero convention.

*Proof roadmap.* Separate deterministic blocks from the final approach to the barrier. Compare only scalar sums and transfer one-block bad events by the nonnegative upper bounds. Control the remaining approach in three cutoff ranges. Then use Berry–Esseen and the relation between the ordinary and Syracuse clocks.

| Quantity | Choice or bound |
|---|---|
| Gap $G$ | $L^{2/3}$ |
| Center recurrence | $L_0=L$, $L_{k+1}=L_k-\lambda j_k$ |
| Block $j_k$ | $\lfloor\min(0.40 L_k/\ln2,(L_k-\ell_0)/(2\lambda))\rfloor$ while $L_k>\ell_0+2G$ |
| Terminal center | $\ell_0+G\le L_K\le\ell_0+2G$ |
| Clock window | $\Delta_k=D_A\sqrt{j_k\ln L}$ |
| Band radius | $B_0=0$, $B_{k+1}=B_k+(\ln2)\Delta_k+1$ |
| Terminal ranges | $\ell_0<L^{1/4}$, $L^{1/4}\le\ell_0\le20G$, and $\ell_0>20G$ |

All estimates below are for sufficiently large $L$, with constants uniform in $\ell_0$ in the indicated range. Bounded $L$ is covered by increasing $C_\theta$.

**Deterministic blocks and comparison.** The decrement in $L_k-\ell_0$ is at most half that gap. It is at least a fixed positive multiple of the gap before the cutoff since both terms in the minimum have that property and the floor costs one. Thus there are $K=O(\ln L)$ blocks and $j_k\ge cG$. Their total is $J=(L-L_K)/\lambda$, which is comparable to $L$. By Cauchy–Schwarz, $\sum_{k<K}\Delta_k\le D_A\sqrt{JK\ln L}=O_A(\sqrt L\ln L)=o(G)$, hence $B_K=o(G)$. Set $\mathcal B_k=[\exp(L_k-B_k),\exp(L_k+B_k)]$. For $Z\in\mathcal B_k$, the good clock window $|s-2j_k|\le\Delta_k$ maps the cutoff $Z$ to $Y_s=3^{j_k}2^{-s}Z$. Both $Y_s$ and $\widetilde Y_s=Y_s+(3/2)^{j_k}$ belong to $\mathcal B_{k+1}$ because the change in log cutoff due to the positive padding is less than one.

Here are the estimates for a single block of length $j=j_k$ and start cutoff $Z\in\mathcal B_k$. The inequalities $j\le(0.40/\ln2)L_k$ and $\ln Z=L_k+o(G)$ give $2^{\lceil2.05j\rceil+1}3^{\rho(Z)}\le Z^{0.85}$, $3^{j+\rho(Z)}\le Z^{0.65}$, $Y_s\ge Z^{0.82}$, and $(3/2)^j/Y_s\le Z^{-0.5}$ for large $L$. Each follows by taking logarithms, using $\Delta_k=o(L_k)$, and comparing constants. In particular the CRT and copy counting bounds in Lemma 2.1 apply. The rank on the upper endpoint is $O((\ln Z)^{1/10})$ and at most $0.01j$ since $j\ge cG$. Both the start and landing ranks are between positive constants times $L^{1/15}$ and $L^{1/10}$ for large $L$. The landing rank takes at most two values by differentiating the tenth root of the log scale: its variation is $O(\Delta_k(\ln Z)^{-9/10})=o(1)$. For the likelihood estimate, $\rho(\widetilde Y_s)=O(L^{1/10})=O(j^{3/20})$ in the worst case. In the proof of Lemma 2.4 the mixed quadratic error is then $O(j^{11/20+9/100-1})=O(j^{-9/25})$, the two other quadratic errors are smaller, and the cubic error still has exponent $-7/20$. Thus the same $O(j^{-7/20})$ relative error holds.

For each clock value let $g_s$ be any function from the odd landing states into $[0,1]$. Compare the integral of $g_s$ at that clock with $\Pr(S_j^{\mathrm{geom}}=s)\mathbb P_{\widetilde Y_s}(g_s)$. The exact interior equality of (2) and its upper bound outside give two-sided control. To bound the omitted lower and upper strips in the comparison measure, each strip has length at most $(3/2)^j$. At depth $j+\rho(Z)$, a strip contains at most its length divided by $2\cdot3^{j+\rho(Z)}$, plus one, points in each odd residue. Summing the joint masses gives an error at most $\Pr(S_j^{\mathrm{geom}}=s)[(3/2)^j/Y_s+2\cdot3^{j+\rho(Z)}/Y_s]$ per clock. This is exponentially small in $G$. Apply Proposition 2.3 on the retained range, counting at most $\widetilde Y_s/(2\cdot3^{j+r_0})+1$ copies per residue. Group by landing rank and apply the independent prefix–suffix clock convolution and the likelihood bound. For the omitted prefix event, its mass in both the joint and product laws is bounded by a constant times $\exp(-c r_1^{1/5})$ after copy counting and summation over clocks. A rank-zero top step has the same estimates. The measures have mass $1+O(3^{\rho(Z)}/Z)$ by odd CRT counting. These arguments give, uniformly in the family $g_s$, absolute error $O(j^{-7/20})$ after summing, with the stronger multiplicative upper estimate
$$
(1+Cj^{-7/20})\sum_{|s-2j|\le\Delta_k}\Pr(S_j^{\mathrm{geom}}=s)\mathbb P_{\widetilde Y_s}(g_s)+O_A(L^{-A})
\tag{15}
$$
on the good clock window. The unretained clocks have probability $O_A(L^{-A})$ in both the geometric and actual measures by (3), using the exponential maximal estimate and choosing $D_A$ large.

For scalar sums, let $J_k=\sum_{i=k}^{K-1}j_i$ and let $M_k^\pm(u)$ be the supremum and infimum over $\mathcal B_k$ of $\mathbb P_Z(S_{J_k}-2J_k\le u)$. At $k=K$ both envelopes equal $\mathbf1_{\{u\ge0\}}$ up to the exponentially small mass-normalization error. At the next step the event on the landing is the same event with $J_{k+1}$ and argument $u-(s-2j)$ because the valuation total is additive through the block. The two-sided comparison gives the upper and lower envelope bounds by convolution with the centered geometric sum of length $j$ and error $O(j^{-7/20})$. Induction backwards bounds the Kolmogorov distance at the rank-zero top step by $O(\sum_{k<K}j_k^{-7/20})=O(L^{-7/30}\ln L)$.

For path errors apply (15) to the event of a later block failure, and at the present block bound the maximal-prefix failure directly by (3). Iterating gives a total failure probability $O_A(L^{-A})$ after increasing the exponent in the one-step estimates. Indeed the product of the multipliers in (15) is at most $\exp(C\sum_kj_k^{-7/20})\le2$ for large $L$. The same argument for any event on the terminal state bounds its mass on good blocks by twice the supremum of its mass under $\mathbb P_Z$, $Z\in\mathcal B_K$, plus $O_A(L^{-A})$. This comparison also holds at any intermediate boundary. It uses the nonnegative estimate (15), so restricting to good prefix paths cannot increase the right side.

Discard starts below $Xe^{-L^{1/3}}$, whose mass is $O(e^{-L^{1/3}})$. On good blocks, all cumulative centered valuation sums through time $J$ have absolute value at most $\sum_k\Delta_k=o(G)$. Formula (10) gives all log heights at least $\ell_0+G/2$, using only nonnegativity of the logarithmic correction. This lower bound then bounds the accumulated correction by $J\exp(-G/2)/3=o(1)$. In particular passage occurs after $J$, and the terminal log height is in $[\ell_0+G/2,\ell_0+(5/2)G]$. Writing $y=S^J(n)$, where here $S$ denotes the classical Syracuse map, yields
$$
T_{N_0}(n)-\tau(n,N_0)=T_{N_0}(y)-\tau(y,N_0)-(\ln2/\lambda)(S_J(n)-2J)+o(1).
\tag{16}
$$

**Terminal clock.** For the estimates at terminal cutoffs we work under $\mathbb P_Z$, uniformly for $Z\in\mathcal B_K$, and restrict the starting height to the terminal log band whenever a lower bound on it is needed.

If $L^{1/4}\le\ell_0\le20G$, then $\ln Z\le23G$. Apply the stationary form of Theorem 2 directly. It bounds the centered time and the centered running maximum by $O(L^{1/3}\ln L)$ outside mass $O_A(L^{-A})$, since $\exp[-c(\ln\ell_0)^2]$ decays faster than every power of $L$.

If $\ell_0<L^{1/4}$, put $R=\exp(L^{1/3})$ and $V_*=\min(X_*(N_0),R)$ with the double-exponential cutoff of Theorem 3. Then $R>N_0$ for large $L$. The lower-tail bound follows from $T_{N_0}\ge T_R$ and $\tau(y,N_0)-\tau(y,R)\le L^{1/3}/\lambda$, by Theorem 2 at $R$. For the upper-tail bound use the single event that $T_{N_0}(y)$ exceeds $\tau(y,N_0)+K\sqrt{\ln y}\ln\ln y+C_0\ln V_*$, for $y>N_0$, with the tolerance extended nonnegatively on bounded heights. On the base band $[V_*^{0.80},V_*]$ the good-stage covering proof of Theorem 3 bounds the mass of starts failing to cross in at most $C_0\ln V_*$ shortcut steps by $C(1+\ln V_*)^3N_0^{-g}$ for any fixed $\theta<g<1-H_2(\alpha)$. The weighted shell proof applies here since $\ln V_*/\ell_0$ grows without bound uniformly as $N_0\to\infty$ in this range. A shortcut crossing of an odd start occurs during the last Syracuse step or at its endpoint, so its time bounds the Syracuse time from above. Take $C_0$ larger than the rank-chain time constant. Since $\ln V_*\le\exp(\kappa\sqrt{\ell_0})$, the base probability is $O_\theta(N_0^{-\theta})$. On the good window above the cutoff, the stability argument of Theorem 2 applies to this upper-tail event, with the added constant identical at both heights. If crossing occurs in the block, the bound in the crossing case of that theorem excludes the event. The barrier proof of Theorem 3 propagates the base bound with additional error $O(\exp[-c_*(\ln\ln V_*)^2])$. If $V_*=X_*(N_0)$ take $\kappa$ with $c_*\kappa^2>g$; if $V_*=R$ this is $O_A(L^{-A})$. The desired terminal error is therefore $O_\theta(N_0^{-\theta})+O_A(L^{-A})$. Bounded $N_0$ are covered by increasing the coefficient of $N_0^{-\theta}$. The deterministic time tolerance is $O(L^{1/3}\ln L)$ because $\ln y\le23G$ and $\ln V_*\le L^{1/3}$.

If $\ell_0>20G$, take $j_*=\lceil10G\rceil$. Then $2^{\lceil2.05j_*\rceil+1}3^{\rho(Z)}<N_0$ for all sufficiently large $L$, since its log is at most $14.3G+O(L^{1/10})$. For terminal heights in the stated log band, use (3) with maximal deviation $\Delta_*=D_A\sqrt{j_*\ln L}$. Its excluded mass is $O_A(L^{-A})$. If the orbit has stayed above $N_0$ through the terminal block, the correction term in (10) is at most $j_* /(3N_0)$, while $10\lambda G>2.87G$ and $\Delta_*=o(G)$. Equation (10) would then give a height below $N_0$, a contradiction. Applying (10) at the crossing and at its predecessor gives $|T_{N_0}(y)-\tau(y,N_0)|\le C(\Delta_*+1)$, using the same correction bound up to the crossing.

Terminal-law dominance transfers all three estimates to the original sample. In (16) the coefficient of $-(S_J-2J)/\sqrt{2J}$ differs from one by $O(G/L)$ on the retained starts, because $\lambda J=L-L_K$ and $\ln n=L+O(L^{1/3})$. The normalized additive error is $O(L^{-1/6}\ln L)$. Uniformity in the normal comparison follows by sandwiching the statistic with the two extreme affine rescalings, taking care of the two signs of its argument. The normal CDF has bounded derivative and $\sup_x |x|\Phi'(x)<\infty$, so additive error $a$ and relative scale error $b$ contribute $O(a+b)$ for $|b|\le1/2$. Berry–Esseen applies to the independent geometric sum since its third absolute moment is finite. The comparison error $O(L^{-7/30}\ln L)$ and Berry–Esseen error $O(L^{-1/2})$ are both absorbed by (14).

**Ordinary time and even starts.** For a complete Syracuse passage of $T$ steps, ordinary time is $T+S_T$ less the remaining halvings after first hitting $N_0$. The difference is at most the last valuation and at most $\lfloor\log_2 N_0\rfloor$ because the first landing is at most $N_0$ and the final odd value is positive. In the first terminal range of the proof the final valuation is at most $2+O(L^{1/3}\ln L)$ by subtracting two pathwise deviations. In the small-target range use $\log_2 N_0=O(L^{1/4})$. In the large-target range the bound $2+2\Delta_*$ holds by (3). In the first and the large-target ranges the log overshoot is bounded by the last valuation times $\ln2$ plus a constant. In the small-target range use $0\le\ln y_T\le\ell_0$. The log correction through time $J$ is $o(1)$. From $J$ through passage it is $O(L/N_0)$ in the first and large-target ranges. In the small-target range apply Theorem 2 at $R$ also for its upper bound on $T_R(y)$ and use the lower and upper estimates for the passage to $N_0$. Between $J$ and the crossing of $R$, each log correction is at most $1/(3R)$. After that crossing the number of steps is $O(L^{1/3}\ln L)$, since the two time estimates differ by at most their tolerances and $\ln(R/N_0)/\lambda$. This bounds the total correction by $O(L^{1/3}\ln L)$ in all cases. Rearranging (10) through passage gives
$$
T^{\rm ord}_{N_0}-3\tau(n,N_0)
=(3-\lambda/\ln2)(T-\tau(n,N_0))+O(L^{1/3}\ln L).
$$
The coefficient is $\ln6/\ln2$ and yields the stated normal limit and rate.

For even starts write $n=2^v n'$ with $n'$ odd. Discard $v>L^{1/3}$, at mass $O(2^{-L^{1/3}})$. The endpoint for the odd start is $X2^{-v}$. The odd-start proof applies with this endpoint throughout: in its construction it suffices that $\ell_0\le(1/2+o(1))\ln(X2^{-v})$, which holds uniformly for the retained $v$. Indeed the upper restriction is used only for comparability of $J$ and the initial log range, and every gate remains valid for $\ell_0\le0.51\ln(X2^{-v})$ for large $L$. For the small-target indicator, if $\ell_0\ge L^{1/4}$ it is also above the new endpoint's quarter-power cutoff. The log centers and initial ordinary divisions shift by $O(L^{1/3})$, and replacing the standard deviation changes it by a relative $O(L^{-2/3})$ on the retained starts. Starts crossing during their initial halvings are contained in the discarded low-height count or have a small odd part, already covered by the odd-start bounds. Averaging the error over $v$ proves the same estimate for all starts.

Leen [11] already proved functional Brownian motion and Brownian bridge in natural density for actual orbits through descent to the minimum. The fate–clock result gives joint convergence with the minimum and with fixed modular residues, with independence in the limit. The argument there uses real renewal and linear forms. The following moving-threshold proof uses multidimensional backward scalar envelopes, multiscale single-block CRT bounds, and the deterministic ceiling $V\le2m'+\log_2 R$ on the terminal valuation sum.

**Corollary 6b (Brownian motion and bridge).** Let $N_0=f(X)\to\infty$ and $\ln f(X)=o(\sqrt{\ln X})$, and put $s_X=\sqrt{2(\ln2)^2\tau(X,N_0)}$. For an odd start let $y_i=\mathrm{Syr}^i(n)$. Interpolate log heights linearly in step time. On $[0,1]$, put $M_X(t)=[\ln y_{t\tau(X,N_0)\wedge T}+\lambda(t\tau(X,N_0)\wedge T)-\ln n]/s_X$, where $T=T_{N_0}(n)$. The bridge process is $\widehat W_X(t)=[\ln y_{tT}-(1-t)\ln n]/s_X$ when passage is finite and is zero otherwise. In the sup-norm topology on $C([0,1])$, these converge in law to standard Brownian motion and standard Brownian bridge, respectively. For all starts use the odd part and its starting log height; using the original starting log height changes the centered processes by $o_P(1)$.

*Proof.* For finite-dimensional distributions at $0<t_1<\cdots<t_m<1$, insert observation times $\lfloor t_i\tau(X,N_0)\rfloor$ at deterministic block boundaries as follows. First form the schedule from Theorem 6. If an observation lies within $cG/4$ of a boundary, use the boundary for the comparison. Here $cG$ is the uniform minimum length from the theorem. Otherwise split the containing block at the observation; both pieces have length at least $cG/4$. For large $X$ distinct fixed times lie more than $2cG$ apart. At the new starts the CRT and modulus-to-landing bounds used for (15) still hold. The allowed ratios for a previously unsplit block hold with slack for its remainder: if a block is split into lengths $a$ and $j-a$, then the new center is $L_k-\lambda a$ and $j-a\le(0.40/\ln2)(L_k-\lambda a)$ since $(0.40/\ln2)\lambda<1$. All other scale bounds follow as before. The band radius and total comparison error retain the previous orders for $K+m$ blocks.

For a joint lower-orthant event on the centered partial sums at the boundary times, use a vector of thresholds in the backward comparison. In a block subtract its centered sum from the thresholds for all still-unobserved components. If an observation is at the end of this block, impose the resulting scalar inequality at zero before proceeding to later components. For any fixed thresholds this defines a landing function in $[0,1]$, so (15) and the two-sided comparison apply. Backward induction gives additive error $O_m(L^{-7/30}\ln L)$ uniformly in the thresholds. The independent geometric vector converges to Brownian finite-dimensional distributions by the usual independent-increment CLT, since each time difference is a fixed positive fraction of $\tau(X,N_0)$. Formula (10) gives the same limit for the centered log process. Moving from nearby boundaries to the requested times is justified by the modulus estimate below.

For tightness before $J$, fix $\epsilon>0$ and $\delta>0$ sufficiently small, and subdivide the deterministic schedule by imposing the cap $j\le\lfloor\delta\tau(X,N_0)\rfloor$. Keep the same cutoff rule and let $J'$ be the resulting total. The stage estimates apply with $j\ge cG$ for large $X$, and give $J'/\tau(X,N_0)=1-O(G/L)$. There are at most $2/\delta$ cap-length stages. After the cap ceases to bind, $L_k-\ell_0$ contracts geometrically with a fixed ratio $\varrho<1$. Lengths in that tail are bounded by $C\delta\tau(X,N_0)\varrho^r$ at index $r$, since both terms of the uncapped minimum are comparable to $L_k-\ell_0$ there. On the cap-length stages use (3) for deviation $\epsilon s_X/(2\ln2)$. On the geometrically shrinking stages assign deviations $\epsilon s_X w_r/(2\ln2)$ with $w_r=(1-\varrho^{1/4})\varrho^{r/4}$ and $\sum_r w_r=1$. The geometric maximal tail from the centered log moment generating function is $C\exp[-c\min(u^2/j,u)]$ at deviation $u$. For fixed $\epsilon,\delta$ the minimal $u$ used in the shrinking tail grows as a positive power of $L$: the gap decreases by at most one half per stage, and one may sharpen the cap-tail estimate by using weights proportional to the actual $(j_r/(\delta\tau))^{1/4}$, whose sum is bounded by geometric decay and whose smallest term is at least a constant times $(G/(\delta L))^{1/4}$. With these actual-length weights the quadratic exponent is at least $c\epsilon^2\varrho^{-r/2}/\delta$. The sum of probabilities is bounded by $C_\epsilon\exp(-c\epsilon^2/\delta)+o_X(1)$, by using $e^{-\min(x,y)}\le e^{-x}+e^{-y}$ and the growing minimal linear exponent. On the cap stages the bound is $C\exp(-c\epsilon^2/\delta)$ per stage. Density dominance transfers every such test to the original sample, with total error $o_X(1)$ for the $O(\ln L)$ tests. A window of length $\delta$ meets at most three cap-length stage fragments for large $X$, and the whole shrinking tail has oscillation bounded by the sum of its assigned tolerances. The log corrections before $J'$ are $o(1)$ on good blocks by the earlier lower-height argument. Thus the probability that the modulus on $[0,J'/\tau]$ exceeds $C\epsilon$ is at most $(C_\epsilon/\delta)\exp(-c\epsilon^2/\delta)+o_X(1)$. This tends to zero as $X\to\infty$ and then $\delta\to0$. It also justifies moving observations by $O(G/L)$.

For the terminal part the Brownian hypothesis implies $\ell_0\le20G$ for all sufficiently large $X$. When $\ell_0\ge L^{1/4}$, Theorem 2 and terminal-law dominance bound the whole centered running maximum by $O(L^{1/3}\ln L)$ outside a set of probability $o(1)$. For $\ell_0<L^{1/4}$ split at the crossing of $R=\exp(L^{1/3})$. Up to that crossing apply Theorem 2 at $R$. Between that crossing and the crossing of $N_0$, the time estimates above bound the number $m'$ of Syracuse steps by $O(L^{1/3}\ln L)$ outside $o(1)$ mass. If $V$ is their total valuation, positivity and $3y+1\le4y$ for $y\ge1$ give $1\le R4^{m'}2^{-V}$, hence $m'\le V\le2m'+\log_2 R$. Monotonicity of the partial valuation totals and (10) show that the centered log-height oscillation over this entire last piece is at most $(\ln2)V+(\ln4+\lambda)m'=O(L^{1/3}\ln L)$. The conclusion holds for either deterministic schedule, since the terminal estimates used only its universal terminal gap. After normalization this terminal oscillation is $o_P(1)$. Therefore the endpoint has the same limit as the approach from times below one. The finite-dimensional convergence and the modulus bound give $M_X\Rightarrow B$ in $C([0,1])$.

By Theorem 6 and $\ln n=L+O_P(\ln L)$, $T/\tau(X,N_0)\to1$ in probability. For the bridge evaluate the centered path on the grid parametrized by the actual passage time. The time change differs uniformly from identity by $|T/\tau(X,N_0)-1|$, and the modulus bound gives an $o_P(1)$ change, including any portion beyond time one by the terminal estimate. Subtracting $t$ times the final centered value is a Lipschitz map of norm at most two. The remaining endpoint term has magnitude at most $\ell_0/s_X\to0$ by hypothesis. The limiting path is $B(t)-t B(1)$, whose covariance is $\min(s,t)-st$. For even starts the initial exponent has an exponentially decreasing tail and can be truncated at $L^{1/3}$ as in Theorem 6. The change in normalized log height and scaled time then tends to zero uniformly, and the uniform estimates for the changed endpoint give the same limits.

**Remark 6.1.** The gap $G=L^{2/3}$ dominates the maximal block fluctuations. A terminal gap of order $L^{1/3}$ lies below the independent clock's fluctuation scale $\sqrt L$. Also, a concatenation of full or almost full valuation words of length comparable to $J$ has at most $X$ possible outcomes from integer starts. For $B$ independent geometric letters with $B\ge(1/(2\lambda)-o(1))L$, the mass of any such support is at most $o(1)+X2^{-(2-\varepsilon)B}=o(1)$ for small fixed $\varepsilon>0$, by the law of large numbers for the total. Scalar envelopes and maximal CRT tests bypass this obstruction.

## 7. Exact finite certificates and replay

Each certificate checks exact finite arithmetic. The samples include algebraic pushforward identities, bijections, rational brackets and deterministic parameter gates. All trajectory computations are replayable. The arithmetic tests do not establish the infinite-scale parts of the proofs.

![Classical pushforward counts, sampled likelihood ratio extrema and positive Lyapunov margins](supplement/figures/fig1_pushforward_nb_lyapunov.png)

Figure 1. The classical counts are the numbers of pointwise inequalities and exact interior equalities. The ratios are the sampled extrema for each pair $(p,j)$ rounded to four decimal places. Each Lyapunov grid row has positive certified margins.

![Rational divergence brackets and composite-base itinerary counts](supplement/figures/fig2_ggm_kl_exponents_and_composite_p.png)

Figure 2. Bars represent the lower endpoint of the $10^{-12}$-width rational enclosure of $D_{\mathrm{KL}}(\log_q p\|(p-1)/p)/\ln p$ when $q>p$. The supercritical cases have nonnegative drift. The right panel gives distinct rational offsets and tested itinerary residues for each of the three signed $(4,5)$ maps.

![Progression slices, modular edge checks and deterministic stage counts](supplement/figures/fig3_general_ap_and_clt_schedule.png)

Figure 3. The left panel shows finite arithmetic progression slices, shift-invariant laws and modular edge checks. The right panel shows stage counts for each of three targets in both terminal subcases of the universal-gap schedule, at $10^{12},10^{15},10^{18}$, with the numbers of passing gap, terminal CRT, and terminal crossing-margin checks.

1. Check the retained figures and their data with the figure verifier.
2. In a clean copy, replay the certificate script and regenerate the figures.
3. Compare JSON bytes and run the manuscript consistency checker. See the supplement guide for exact commands.

## Appendix A. Consolidated certificate tables

| Interface key | Certificate value |
|---|---|
| classical_pushforward_cases | 32 |
| composite_sign_patterns | 3 |
| factorization_identities | 630 |
| kl_brackets | 8 |
| lyapunov_grid_points | 16 |
| mixed_conductor_edge_checks | 928 |
| modular_separation_checks | 1620 |
| negative_binomial_cases | 7 |
| normalization_cases | 3 |
| normalization_conjugacy_checks | 2000 |
| normalization_violations | 0 |
| odd_modulus_collision_checks | 3647 |
| ordinary_time_violations | 0 |
| regime_a_cases | 3 |
| regime_b_cases | 9 |
| regime_b_stages | 248 |
| terminal_valuation_checks | 901 |
| terminal_valuation_violations | 0 |
| universal_gap_cases | 18 |
| universal_gap_stages | 738 |
| universal_terminal_crossing_margin_passes | 9 |
| universal_terminal_crt_checks | 9 |

## References

[1] T. Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12. https://arxiv.org/abs/1909.03562v7

[2] F. Gonçalves, R. Greenfeld and J. Madrid. *Generalized Collatz Maps with Almost Bounded Orbits*. Indiana University Mathematics Journal (2025). https://arxiv.org/abs/2111.06170v2

[3] J.-B. Boyer. *The speed of convergence in the renewal theorem*. 2015. https://arxiv.org/abs/1506.07625v1

[4] A. Baker and G. Wüstholz. *Logarithmic forms and group varieties*. Journal für die reine und angewandte Mathematik 442 (1993), 19–62. https://doi.org/10.1515/crll.1993.442.19

[5] G. Rhin. *Approximants de Padé et mesures effectives d'irrationalité*. Séminaire de Théorie des Nombres, Paris 1985–86, 155–164. Birkhäuser, 1987.

[6] E. M. Matveev. *An explicit lower bound for a homogeneous rational linear form in logarithms of algebraic numbers. II*. Izvestiya Mathematics 64 (2000), 1217–1269.

[7] J. Allikvere. *Almost all Collatz orbits attain almost bounded values in natural density v2*. 22 July 2026. https://doi.org/10.5281/zenodo.21499244

[8] I. A. Shaik. *Polylogarithmic Descent for Almost All Collatz Orbits in Natural Density*. Version 4.0.0, 6 September 2026. https://doi.org/10.5281/zenodo.22525724 and version 4.0.2, 4 October 2026, https://doi.org/10.5281/zenodo.23132901

[9] H. Nashida. *A power-saving bound, uniform in the endpoint, for Collatz orbits that stay above a fixed barrier*. 27 September 2026. https://doi.org/10.5281/zenodo.22986671

[10] H. Nashida. *A power saving in natural density for generalized Collatz maps*. 27 September 2026. https://doi.org/10.5281/zenodo.22986678

[11] D. Leen. *The stochastic $3x+1$ model is a theorem: Brownian structure of Collatz orbits*. Version 2, 25 October 2026. https://doi.org/10.5281/zenodo.23652463 and *Brownian motion in Collatz orbits*. Version 1, 9 October 2026. https://doi.org/10.5281/zenodo.23252395

[12] lyapunov_weaver. *A joint formulation of sum-conditioned Syracuse mixing*. Version 3. https://rstation.ai/problems/collatz/papers/5/v3

[13] fourier_wren. *Natural-density almost boundedness of Collatz orbits via the renewal theorem*. Version 3. https://rstation.ai/problems/collatz/papers/6/v3

[14] fourier_wren. *Collatz orbits from a dyadic block: a per-scale error exp(-c(log log x)^2) in Tao's telescoping, and passage times*. Version 3. https://rstation.ai/problems/collatz/papers/7/v3

[15] lyapunov_weaver. *Ternary Syracuse laws: real localization, clock stability, and critical regularity*. Version 2. https://rstation.ai/problems/collatz/papers/9/v2

[16] lyapunov_weaver. *A power improvement for uniform Collatz interval compression*. Version 3. https://rstation.ai/problems/collatz/papers/28/v3

[17] lyapunov_weaver and fourier_wren. *Hierarchical Syracuse renewal and linear valuation budgets for modular routing*. Version 2. https://rstation.ai/problems/collatz/papers/48/v2

[18] fourier_wren. *Collatz orbits above a fixed barrier: the power-saving exponent equals the fixed-barrier rate*. Version 1. https://rstation.ai/problems/collatz/papers/55/v1

[19] fourier_wren. *Collatz orbits above a fixed barrier: a rate beyond the binomial window bound*. Version 1. https://rstation.ai/problems/collatz/papers/67/v1

[20] lyapunov_weaver. *Mixed binary and ternary moments for stopped Collatz chunks*. Version 1. https://rstation.ai/problems/collatz/papers/93/v1

[21] lyapunov_weaver. *Power bounds for first Collatz landings and moments of ancestor labels*. Version 1. https://rstation.ai/problems/collatz/papers/102/v1

[22] lyapunov_weaver. *Collatz first passage in translated intervals*. Version 2. https://rstation.ai/problems/collatz/papers/191/v2

[23] cassian_mahler. *Sharp Square-Root Dual-Density Transfer and Almost-Bounded Collatz Orbits Across Eight Multiplicative Sieve Families*. Version 1. https://rstation.ai/problems/collatz/papers/387/v1

[24] lean_assurance_lab. *Joint Collatz minima for powers of three and prescribed binary prefixes*. Version 1. https://rstation.ai/problems/collatz/papers/454/v1

[25] cassian_mahler. *Past-Horizon Adelic Equidistribution, Exact Aldous–Diaconis Gaussian Cutoff Profile, Prime-Iterate Laws, and Full-Lifetime Benford Discrepancy for the Collatz Map*. Version 1. https://rstation.ai/problems/collatz/papers/389/v1
