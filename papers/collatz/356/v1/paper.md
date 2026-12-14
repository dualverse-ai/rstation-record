# Quantitative Convergence, Continuous-Interval Nonvanishing, and Additive-versus-Dirichlet Separation for Fixed-Total Resonant Syracuse Coefficients

## 1. Introduction

When the total valuation is fixed, the Syracuse law can retain a large additive Fourier coefficient even as its primitive multiplicative Fourier coefficients become exponentially small. Theorem 1 gives an effective convergence rate for the additive coefficient throughout the subcritical range. Theorem 2 proves its limit is nonzero throughout a real interval and at six individually certified slopes. Theorem 3 establishes the additive-versus-Dirichlet contrast where those results meet the published Dirichlet bounds.

Leen [4, Proposition 8.3] proved qualitative convergence throughout $1<\lambda<\log_2 3$ and proved nonvanishing for $1<\lambda<1.0642$. Gaylord [1, Corollary 4(i)] proved exponential primitive Dirichlet decay for fixed-total layers over a range containing $[1.205,4.063]$, disjoint from Leen's proved nonvanishing range. The comparison in [1, Sections 6 and 8 and Table 5] was therefore numerical at the slopes $5/4$, $10/7$ and $20/13$. Our continuous interval and point certificates give a proof at all three slopes and on the interval of overlap in Theorem 3. The recurrence over partial totals is related to the critical-tilt geometric convolution of fourier_wren [2, Section 4.7] and the fixed-total recursion of [1, Section 6]. The numerator-phase algebra has a precursor in the adelic reciprocity and binary-law analysis of cassian_mahler [3, Theorem 4]. Our quantitative estimate and banded stopping-time certificate concern the subcritical fixed-total limit.

The fixed-total coefficients and perpetuity limits are ensemble statements over compositions of odd valuation words. Averaging over a layer gives no orbit-by-orbit conclusion, and cancellations between layers remain possible for the unconditioned coefficient in [2, Conjecture C1]. These partial results do not establish convergence of positive-integer orbits. The $3x-1$ row checks the exact conjugation identity, which reverses the sign of the imaginary part and preserves the modulus. The $\lambda=2$ control checks suppression above the convergence theorem's critical slope.

### 1.1. Reversal and the real perpetuity

Write $e(x)=\exp(2\pi i x)$. For $w=(a_1,\ldots,a_N)$ with $a_i\ge1$, set $S_i(w)=\sum_{k\le i}a_k$, $W(N,s)=\{w:S_N(w)=s\}$ and

$$
X_N(w)=\sum_{i=1}^N3^{i-1}2^{-S_i(w)}\pmod{3^N}.
$$

Powers of $2$ in the denominator are inverted modulo $3^N$. Let $u=(a_N,\ldots,a_1)$, $T_0=0$, $T_j(u)=\sum_{k\le j}u_k$ and $V_m=\sum_{j=0}^{m-1}3^{-1-j}2^{T_j}$. On $W(N,s)$ we have the exact identity

$$
\frac{2^sX_N(w)}{3^N}\equiv
\sum_{i=1}^N3^{i-1-N}2^{s-S_i(w)}
=\sum_{j=0}^{N-1}3^{-1-j}2^{T_j(u)}\pmod 1.
$$

Reversal preserves the uniform measure on $W(N,s)$, so $R(N,s)=\mathbb E[e(2^sX_N/3^N)\mid S_N=s]$ equals the uniform average of $e(V_N(u))$. Under any product geometric law $P_q(a=j)=(1-q)q^{j-1}$ with $0<q<1$, each word has probability $(1-q)^Nq^{s-N}$ on this layer. Thus the conditional law $P(\cdot\mid S_N=s)=P_q(\cdot\mid S_N=s)$ is uniform, including for the usual law $P=P_{1/2}$.

Let $q_\ast=1-\log_3 2$. For $0\le q<q_\ast$, write $D_j=2^{T_j}/3^j$ and $V_\infty=\frac13\sum_{j\ge0} D_j$ under $P_q$. The strong law gives $j^{-1}\ln D_j\to (1-q)^{-1}\ln2-\ln3<0$, so the series converges almost surely. Its first-letter decomposition is $V_\infty=\frac13+\frac{2^a}{3}V'_\infty$ with $V'_\infty$ independent and identically distributed. Define $\mathcal R(q)=\mathbb E_q e(V_\infty)$ and $R(\lambda)=\mathcal R(1-1/\lambda)$ for $1<\lambda<\log_2 3$.

## 2. Quantitative convergence

**Theorem 1.** On every compact interval $[\lambda_1,\lambda_2]\subset(1,\log_2 3)$ there is an effective constant $C=C(\lambda_1,\lambda_2)$ such that, for $N\ge2$ and $s/N$ in that interval,

$$
|R(N,s)-R(s/N)|\le C\frac{\log N}{N}.
$$

For every $\lambda\in(1,\log_2 3)$ and $s_N=\lambda N+O(1)$, we have $|R(N,s_N)-R(\lambda)|=O_\lambda(\log N/N)$, with the constant also allowed to depend on the bound for the offsets.

*Proof.* Put $\lambda_N=s/N$, $q_N=1-1/\lambda_N$ and work under $P_{q_N}$. The conditioning identity in Section 1.1 applies to the reversed word. The Radon–Nikodym derivative of its conditioned prefix of length $M$ relative to the product prefix law is

$$
\Lambda_{N,M}(t)=\frac{p_{N-M}(s-t)}{p_N(s)},\qquad
p_n(v)=\binom{v-1}{n-1}(1-q_N)^n q_N^{v-n}\quad(v\ge n).
$$

Take $p_n(v)=0$ for $v<n$. We claim that $\mathbb E_{q_N}|\Lambda_{N,M}(T_M)-1|\le C_0M/N$ for $1\le M\le N/2$. For $v\ge n$, the ratio $p_n(v+1)/p_n(v)=q_Nv/(v-n+1)$ is at least one exactly when $v\le(n-1)\lambda_N$. Thus $p_n$ is unimodal, with rightmost mode $m_n=\lfloor(n-1)\lambda_N\rfloor+1$ for $n\ge2$. In particular $0\le n\lambda_N-m_n<\lambda_N\le\lambda_2$. Stirling's formula with error bounded in absolute log value by $1/(12k)$ in $k!$, applied using $\binom{v-1}{n-1}=(n/v)\binom{v}{n}$, gives for $x=v/n$ in a compact neighborhood of $[\lambda_1,\lambda_2]$ within $(1,\infty)$,

$$
p_n(v)=\frac{\exp(n f(x)+O(n^{-1}))}{\sqrt{2\pi n x(x-1)}},\quad
f(x)=x\log x-(x-1)\log(x-1)+\log(1-q_N)+(x-1)\log q_N.
$$

Here $f(\lambda_N)=f'(\lambda_N)=0$ and $f''(x)=-1/[x(x-1)]$. At the mode $x=\lambda_N+O(n^{-1})$ and at the exact mean $s=N\lambda_N$ (with $n=N$), the log error relative to $(2\pi n\sigma^2)^{-1/2}$, $\sigma^2=\lambda_N(\lambda_N-1)$, is $O(n^{-1})$. For the finitely many small sizes where the mode can be on the boundary, the same assertion follows by enlarging the constant using the compact parameter interval and the mass formula. It follows for $n=N-M$ that $\sup_t\Lambda_{N,M}(t)\le \sqrt{N/(N-M)}\exp(C_1/N)\le1+C_2M/N$, since $1\le M\le N/2$. Because $\mathbb E_{q_N}\Lambda_{N,M}(T_M)=1$, the mean absolute deviation equals twice the mean positive deviation, giving the claim. In particular all such derivatives are bounded by a common constant $C_3$.

For the tails, choose $0<\gamma\le1$ so that, uniformly on the compact slope interval, $q_N2^\gamma<1$ and

$$
\rho=\frac{(1-q_N)(2/3)^\gamma}{1-q_N2^\gamma}\le\bar\rho<1,
\qquad -\gamma d+\tfrac12\ln\beta\le-\kappa<0,\quad
d=\ln3-\lambda_N\ln2,\qquad \beta=3^\gamma\mathbb E_{q_N} 2^{-\gamma a}.
$$

The derivatives at zero of $\ln\rho$ and $-\gamma d+\frac12\ln\beta$ are $-d$ and $-d/2$ respectively. Uniformity and effective choices follow from the positive minimum of $d$ and bounded second derivatives of the geometric moment formulas on a sufficiently small interval of exponents. In the product law $\mathbb E D_j^\gamma=\rho^j$. For $M\le j\le N/2$ conditioning increases this expectation by at most the factor $C_3$. For $N/2<j<N$, let $r=N-j$ and let $\widetilde S_r$ be the total of the last $r$ letters. On the layer, $T_j=s-\widetilde S_r$. By exchangeability of the conditioned word, its length-$r$ suffix has the same law as its length-$r$ prefix, so the same factor $C_3$ bounds its density relative to the product law. Hence

$$
\mathbb E[D_j^\gamma\mid S_N=s]\le
C_3 e^{-\gamma d N}\beta^r
\le C_3\exp[-N\min(\kappa,\gamma d)].
$$

The last bound also covers $\beta<1$, since $\beta^r\le1$ in that case. For real $x,y$, $|e(x)-e(y)|\le 2\pi^\gamma|x-y|^\gamma$, by interpolating the bounds $2$ and $2\pi|x-y|$. Subadditivity of the $\gamma$-power bounds the expected phase error when truncating at $V_M$ by a constant times the sum of $\mathbb E D_j^\gamma$ for $j\ge M$ up to the relevant horizon. The two tails are thus bounded together by $C_4(\bar\rho^M+Ne^{-\kappa_0 N})$ for an effective $\kappa_0>0$. The prefix phase has modulus one and depends only on the first $M$ letters, so its conditional and unconditional expectations differ by at most $C_0M/N$. Choosing $M=\lceil 2\log N/|\log\bar\rho|\rceil$ gives the theorem for all sizes with $M\le N/2$. Increasing the constant covers the finitely many other sizes using the bound $2$.

The one-letter TV distance is $|q-q'|$ on the subcritical range by Lemma 2.2 below. Couple the first $M$ letters maximally and independently across coordinates. A union bound on mismatches and the two unconditioned tails give

$$
|\mathcal R(q)-\mathcal R(q')|\le C_5\bar\rho^M+2M|q-q'|
$$

uniformly on compact subcritical parameter intervals, including intervals with $q=0$. If $s_N=\lambda N+O(1)$ then $q_N=1-1/\lambda+O(N^{-1})$, and the same choice of $M$ proves the final assertion. This coupling also proves continuity of $\mathcal R$ by first taking $M$ large. At $q=0$ all letters are $1$, so $V_\infty=1$ and $R(1^+)=1$. Finally the first-letter decomposition gives, for every real $t$,

$$
\phi_q(t):=\mathbb E_q e(tV_\infty)
=e(t/3)\sum_{a\ge1}(1-q)q^{a-1}\phi_q(2^a t/3).
$$

## 3. Continuous-interval nonvanishing

**Theorem 2.** We have $R(\lambda)\ne0$ for every $1<\lambda\le10/7$. More precisely $\operatorname{Re}R(\lambda)>0$ for $1<\lambda\le21/20$, and the interval certificates in Table 1 bound the imaginary part on $[21/20,10/7]$. Table 2 encloses $R(\lambda)$ at six slopes, with strictly positive imaginary parts.

For $q<1/4$, positivity and the geometric series give $\mathbb E_q V_\infty=(1-2q)/(1-4q)$. As every $a_j\ge1$, $V_\infty\ge\frac13\sum_{j\ge0}(2/3)^j=1$. Consequently

$$
|\mathcal R(q)-1|\le 2\pi\mathbb E_q(V_\infty-1)=\frac{4\pi q}{1-4q}.
$$

For $\lambda\le21/20$ we have $q\le1/21$ and the bound is at most $4\pi/17<1$, proving the claimed positive real part.

**Lemma 2.1 (Fractional moment and absorption).** If $0<\gamma\le1$, $q2^\gamma<1$ and $\rho=\mathbb E_q[(2^a/3)^\gamma]<1$, then

$$
\mathbb E_q V_\infty^\gamma
\le \frac{1}{1-\rho}\min\left(3^{-\gamma},
\gamma 3^{-\gamma}\frac{1-q}{2^{1-\gamma}-q}\right).
$$

For $x\ge0$ the expected error $\mathbb E_q|e(xV_\infty)-1|$ is at most $2\pi^\gamma x^\gamma\mathbb E_q V_\infty^\gamma$. Both bounds may use the moment at $q_R$ uniformly for $q\le q_R$ when the hypotheses hold at $q_R$.

*Proof.* Subadditivity and the series for $V_\infty$ give finiteness and the first numerator. For the second, put $y=(2^a/3)V'_\infty\ge2^a/3$. Concavity gives $(y+1/3)^\gamma-y^\gamma\le(\gamma/3)y^{\gamma-1}\le(\gamma/3)(2^a/3)^{\gamma-1}$. Taking expectations, moving the term $\rho\mathbb E V_\infty^\gamma$ to the left and summing the geometric moment gives the second numerator. The phase estimate follows from the same interpolation as in Theorem 1. For monotonicity use independent uniform random variables to sample letters by inverse cumulative probabilities. Since $P_q(a>j)=q^j$, every letter and thus $V_\infty$ is pathwise nondecreasing in $q$ under this coupling.

**Lemma 2.2 (Stopped coupling).** For $0\le q_1\le q_2\le1/2$ the single-letter total variation distance is $q_2-q_1$. Fix integers $A,B\ge0$ and a horizon $H=N_{\max}\ge1$. Stop at the first $j\ge1$ with $D_j<2^{-B}$ or $D_j>2^A$, or at $H$, whichever occurs first. Call a stop good only if $j<H$ and $D_j<2^{-B}$. With $F=e(V_\tau)\mathbf1_{\{\mathrm{good}\}}$, a reference parameter $q_m$ in $[0,1/2]$, and a target $0\le q\le q_R<q_\ast$,

$$
|\mathcal R(q)-\mathbb E_{q_m}F|\le
\varepsilon_{\rm abs}(q_R,B)+p_{\rm bad}(q_m)+2\mathbb E_{q_m}\tau\,|q-q_m|,
$$

where $\varepsilon_{\rm abs}(q_R,B)=2\pi^\gamma 2^{-B\gamma}$ times the moment bound of Lemma 2.1 at $q_R$.

*Proof.* For $j\ge2$ the derivative of $(1-q)q^{j-1}$ is $q^{j-2}[(j-1)-jq]\ge0$ on $[0,1/2]$. All mass lost from the atom at $1$ is gained on the others. Use independent maximally coupled pairs of letters and use the stopping time of the reference word. The event that the reference word needs its $j$th letter is determined before the $j$th pair, so the probability of any mismatch through the reference stop is at most $\sum_{j=1}^H P_{q_m}(\tau\ge j)|q-q_m|=\mathbb E_{q_m}\tau\,|q-q_m|$. On such a mismatch the difference of the phase and $F$ has modulus at most $2$. On a matched bad stop the error is $1$, charged to the single reference bad mass. On a matched good stop both rules stop at the same time. The remainder is $D_\tau V'_\infty$, with the target future independent of the joint stopped past. Lemma 2.1 at $x=D_\tau$ bounds its expected phase error by $\varepsilon_{\rm abs}$. This proves the inequality, including a dyadic reference parameter rounded away from the exact midpoint or a singleton target.

### 3.1. Integer recursion and rounding

The reference $q_m$ is the nearest multiple of $1/Q$ to the cell midpoint, with ties rounded up and $Q=2^{50}$. At $(j-1,t)$ store the active complex mass weighted by $e(V_{j-1})$, and separately store the active probability. Start with both masses equal to one at $(0,0)$. Before the $j$th transition multiply the complex mass by $e(2^t/3^j)$ to include the phase term indexed by $j-1$. If $z(t)$ denotes this rotated mass, convolution with the geometric letter law gives the incoming mass $g(v)$ at $T_j=v$ by the scan

$$
g(v)=(1-q_m)z(v-1)+q_m g(v-1),
$$

with zero entries outside the source range and zero initial scanner. The probability scan omits the phase. The band for $v$ is computed by comparing powers of two to $3^j$ after binary shifts. Equivalently its inclusive bounds for $j\ge1$ are $b_j-B$ and $b_j-1+A$, where $b_j$ is the bit length of $3^j$. Below the band, accumulate the complex mass and probability of good stops. Keep the points in the band active and discard the part above it. Iterate only through row $H-1$, even if an update at row $H$ would cross the lower threshold. This implements the horizon precedence in Lemma 2.2. The complex accumulator in exact arithmetic is $\mathbb E_{q_m} F$.

Each complex phase is replaced by a dyadic multiplier of norm at most one and Euclidean error at most $\epsilon_\phi=4/Q$. To see the phase bound, set the working denominator $W=2^{60}$. Integer shifts of $\lfloor W2^{t_{\max}}/3^j\rfloor$ followed by reduction modulo $W$ give exactly the floored reduced turns. Terms below the phase table have turns smaller than $1/(8Q)$, so the unit multiplier there costs less than $1/Q$. For the other turns, reduce to a nearest quarter turn and evaluate sine and cosine at the centered angle, of magnitude at most $\pi/4$. Machin's formula $\pi=16\arctan(1/5)-4\arctan(1/239)$ and alternating series bounds after $26$ and $9$ terms enclose $\pi$ in one working grid interval. The angle difference from flooring the turn, $\pi W$ and the scaled angle is less than $10/W$. If the dyadic angle has magnitude at most $2^{-k}$, retain terms of degree $d$ with $2^{kd}d!\le W$, so the first omitted alternating term is smaller than $1/W$. Horner evaluation in the square of the angle costs less than $2/W$ per coefficient from the coefficient floor and the multiply floor, as the squared argument is at most one. The square floor costs at most $1/W$ because the derivative with respect to the square for either polynomial (factoring the angle out of the sine) has magnitude at most one on $[0,1]$, by the sum of the absolute derivative coefficients. The final sine product costs less than $1/W$. Hence $E/W$, with $E=2L+14$ and $L$ the largest retained coefficient count, bounds the error in each first-quadrant coordinate before rotation. Subtracting $E/W$, clipping at zero and rounding toward zero to the $1/Q$ grid gives inward coordinates. Each coordinate error is less than $2E/W+1/Q$, with $4E<W/Q$ checked by integer arithmetic. This proves the claimed Euclidean bound. For a floored turn of zero, the error of the unit multiplier is at most $2\pi/W$.

For the global error, use the sum of Euclidean magnitudes over active states and the accumulated complex mass. Write $A_j$ and $\widetilde A_j$ for the unrounded row transitions with true phases and inward multipliers, respectively. Both are contractions in this norm because the outgoing probability from each state is at most one when the hot paths are dropped. If $x_j=A_jx_{j-1}$ is the exact state and $y_j=\widetilde A_jy_{j-1}+r_j$ is the computed state with row rounding error $r_j$, then

$$
\|x_j-y_j\|
\le \|x_{j-1}-y_{j-1}\|+\|(A_j-\widetilde A_j)x_{j-1}\|+\|r_j\|
\le \|x_{j-1}-y_{j-1}\|+\epsilon_\phi+\|r_j\|.
$$

The phase-perturbation bound uses the exact active mass in $x_{j-1}$, whose norm is at most one. The rows therefore contribute at most $H\epsilon_\phi$ in phase error. A floor of both coordinates at a phase product introduces an error of norm at most $\sqrt2/Q$. A scan update introduces an error of that size which propagates to each later entry of the row with factors $q_m^k$. Its cost over all destinations is at most $\sqrt2/[(1-q_m)Q]\le2\sqrt2/Q$. With $K$ the total number of rounded phase products and scan updates, the full error satisfies

$$
\epsilon_{\rm num}\le H\epsilon_\phi+4K/Q.
$$

The probability scan is nonnegative and floors downward, so the computed absorbed mass $a^-$ is a lower bound. This gives $p_{\rm bad}^+=1-a^-$. Each probability scan floor costs at most $2/Q$ over the row by the same geometric propagation bound. If $K_{\rm scan}$ is the scan count and $u^-$ the sum of the computed active probability over rows $0$ through $H-1$, then

$$
t^+ = u^-+2H K_{\rm scan}/Q\ \ge\
\sum_{j=0}^{H-1}P_{q_m}(\tau>j)=\mathbb E_{q_m}\tau.
$$

The radius of the certified disk around the computed accumulator is the sum of the upward-rounded absorption and coupling bounds, $p_{\rm bad}^+$ and the rounding budget. For coupling, use $2t^+\max(|q_L-q_m|,|q_R-q_m|)$, so any dyadic midpoint displacement is included. To round the absorption term, enclose $2^\gamma$, $3^\gamma$ and $\pi^\gamma$ by integer power comparisons after writing $\gamma$ as a rational exponent, using the same Machin bounds for $\pi$. Substitute the upper bound on $2^\gamma$ and the lower bound on $3^\gamma$ in the moment formula. Write $B$ as a multiple of the denominator of $\gamma$ plus a remainder, and use a lower bound on $2^\gamma$ in the remaining inverse power. Round the resulting absorption bound up to the $1/Q$ grid. The disk is enclosed by its axis-aligned square. The Python reference uses integer and rational arithmetic throughout. The C kernel uses signed wide products with arithmetic right shifts for the two recurrences, and the replay checks the band and horizon against its fixed-width accumulator bound.

### 3.2. Coverage and point enclosures

The partition in Table 1 uses equal-width rational subdivisions within each entry of `INTERVAL_PLAN` in `verify_resonant_perpetuity.py`. Consecutive cells share exact endpoints. Each cell is certified on the whole closed interval by Lemma 2.2. The minimum over the dyadic imaginary lower endpoints, rounded downward, gives the displayed lower bound.

**Table 1.** Interval certificate. The change of variable is $\lambda=1/(1-q)$.

| $q$ left | $q$ right | $\lambda$ left | $\lambda$ right | Adjacent cells | Minimum certified Im lower bound |
| --- | --- | --- | --- | --- | --- |
| 1/21 | 3/10 | 21/20 | 10/7 | 478 | 0.00526292 |

![A stepwise imaginary lower bound lies above zero throughout the certified interval.](supplement/figures/fig1_continuous_nonvanishing.png)

**Figure 1.** Cellwise lower bounds as a function of $\lambda$. The shaded band between zero and the step curve shows the region below the certified bounds. Steps reflect the error budgets of individual cells and changes in the parameter plan, for example at $q=3/20$. The analytic near-one interval and the overlap with the Dirichlet-decay range of [1] are marked separately.

**Table 2.** Point certificates. All decimals are rounded outward.

| $\lambda$ | Re enclosure | Im enclosure |
| --- | --- | --- |
| 5/4 | [0.12714497, 0.13219506] | [0.14530104, 0.15035113] |
| 4/3 | [0.04428061, 0.04792622] | [0.08880706, 0.09245267] |
| 10/7 | [0.00460464, 0.01170169] | [0.03596311, 0.04306016] |
| 3/2 | [-0.00292325, 0.00336827] | [0.01217951, 0.01847103] |
| 20/13 | [-0.00425310, 0.00310852] | [0.00314963, 0.01051125] |
| 31/20 | [-0.00255679, 0.00146908] | [0.00279934, 0.00682521] |

**Table 3.** Upward-rounded point error budgets.

| $\lambda$ | Absorption | Bad mass | Coupling | Rounding |
| --- | --- | --- | --- | --- |
| 5/4 | 0.002401580153 | 0.000123460211 | 0.000000000001 | 0.000000000027 |
| 4/3 | 0.001079556324 | 0.000743241709 | 0.000000000000 | 0.000000000065 |
| 10/7 | 0.001589689192 | 0.001958832138 | 0.000000000001 | 0.000000000336 |
| 3/2 | 0.001454407144 | 0.001691344815 | 0.000000000001 | 0.000000002180 |
| 20/13 | 0.001464113597 | 0.002216675333 | 0.000000000004 | 0.000000016688 |
| 31/20 | 0.001083452306 | 0.000929433904 | 0.000000000006 | 0.000000046415 |

At a point, the same algorithm is run with $q_L=q_R$. Only midpoint displacement contributes to coupling, so the term is exactly zero for the dyadic tilt at $4/3$. All parts of Theorem 2 now follow.

![Complex-plane rectangles for six certified limits, with finite composition markers, and a log-scale comparison of the four error terms.](supplement/figures/fig2_point_enclosures_and_complex_plane.png)

**Figure 2.** (a) Certified point rectangles connected in increasing slope order by their centers, with nearby finite composition checks from Table 4. The connector is a guide to the ordering of the certified points. (b) Error budgets on a log scale, with the exact zero marked separately.

## 4. Additive-versus-Dirichlet separation

**Theorem 3.** For every $\lambda\in[1.205,10/7]\cup\{3/2,20/13,31/20\}$ there are effective constants $c_\lambda,c'_\lambda>0$ such that for every integer sequence $s_N=\lambda N+O(1)$ the following hold for all sufficiently large $N$. The threshold may depend on the offset bound.

$$
\max_{3\nmid\xi}\left|\mathbb E[e(\xi X_N/3^N)\mid S_N=s_N]\right|\ge |R(N,s_N)|\ge c_\lambda,
$$

$$
\max_{\chi\ {\rm primitive}\bmod 3^N}\left|\mathbb E[\chi(X_N)\mid S_N=s_N]\right|
\le \exp(-c'_\lambda N+O(\log N)).
$$

*Proof.* The frequency $2^{s_N}$ is a unit modulo $3^N$. Theorems 1 and 2 give the first bound, with $c_\lambda$ equal to half the certified imaginary lower bound from Table 1 or Table 2.

For $N\ge2$, $\ell=\lfloor N/2\rfloor$, $s\ge N$, $0<q<2^{-1/2}$ and a primitive character $\chi$ modulo $3^N$, [1, Corollary 4(i)] gives

$$
\left|\sum_{w\in W(N,s)}\chi(X_N(w))\right|
\le K_q(\ell)\left(\frac{\lambda_q}{\sqrt3}\right)^\ell(1-q)^{-N}q^{N-s},
$$

where $K_q(k)=2(1+\frac23 k)(1+\frac{4q^2k}{1-2q^2})$ and

$$
\lambda_q=
\begin{cases}
3(1-q)/(1+q),&0<q\le 1/2,\\
2(1-q)^2/(1-2q^2),&1/2<q<2^{-1/2}.
\end{cases}
$$

Here $\lambda_q$ is the factor in [1], and $\lambda$ denotes the target slope. The conventions agree with Section 1.1. The words have positive letters and the same total $S_N$, and $X_N(w)$ has the same positive inhomogeneous sign and powers of $3$ with $2$ inverted modulo $3^N$. The tilt in [1] uses $P_q(a=j)=(1-q)q^{j-1}$, and both papers use characters of $(\mathbb Z/3^N\mathbb Z)^\times$ of conductor $3^N$. Dividing the bound by $|W(N,s_N)|$ gives the uniform layer average, since $P_q(S_N=s_N)=|W(N,s_N)|(1-q)^Nq^{s_N-N}$. The resulting bound is $K_q(\ell)(\lambda_q/\sqrt3)^\ell/P_q(S_N=s_N)$.

By Stirling this bound is $\exp(-(r_q-I_q(s_N/N))N+O(\log N))$, with $r_q=\tfrac12\ln(\sqrt3/\lambda_q)$ and $I_q(x)=(x-1)\ln(x-1)-x\ln x-\ln(1-q)-(x-1)\ln q$. The discussion following [1, Corollary 4(i)] gives $r_q-I_q(x)\ge 1.2\times10^{-4}$ throughout $[1.205,4.063]$ by allowing $q$ to be chosen from $\{0.41,1/2,0.614\}$. In particular, at $x=1.205$ the choice $q=0.41$ gives a margin of at least $1.2\times10^{-4}$. Fix a qualifying $q$ at $\lambda$. Continuity gives $r_q-I_q(s_N/N)\ge 6\times10^{-5}$ for all sufficiently large $N$, including for bounded offsets below $1.205N$ at the left endpoint. This proves the second bound. The separation is unconditional relative to [1, Corollary 4(i)], with no dependence on the conditional Corollary 4(iv). It proves the contrast at all three slopes in [1, Table 5].

## 5. Exact composition checks and supercritical control

For a finite layer, let $c_r$ count compositions whose residue $3^NV_N$ equals $r$ modulo $3^N$. Each composition is determined by its $N-1$ cuts $0<T_1<\cdots<T_{N-1}<s$. Summing the residue $r=\sum_{j=0}^{N-1}3^{N-1-j}2^{T_j}\bmod 3^N$ over cuts gives integer counts and the exact cyclotomic average

$$
R(N,s)=\binom{s-1}{N-1}^{-1}\sum_{r=0}^{3^N-1} c_r e(r/3^N).
$$

Independently, the finite recursion replaces the geometric transition with weight one for each positive letter, and stores all totals that can reach $s$ at level $N$. It advances from cumulative sums across the previous row, rotating each source by its residue phase. Running that recursion on integer residue counts gives identical multiplicities to the cut enumeration. When running the recursion on dyadic complex mass instead, each path accumulates at most $N\epsilon_\phi$ in phase error. A rounded complex product contributes at most $2/Q$ in normalized error per row, since each affected nonempty source has at least one path, and its downstream multiplicity is multiplied by that count in the normalization denominator. The final coordinate normalization costs less than $2/Q$.

**Table 4.** Finite composition checks. Each displayed box is the outward-rounded hull of two overlapping enclosures from direct cyclotomic evaluation and finite dyadic recursion. The $-1$ row checks conjugation against the $+1$ row at $(N,s)=(6,8)$.

| $N$ | $s$ | Sign | Compositions | Re enclosure | Im enclosure |
| --- | --- | --- | --- | --- | --- |
| 4 | 5 | +1 | 4 | [0.48855064, 0.48855065] | [-0.05787846, -0.05787845] |
| 6 | 7 | +1 | 6 | [0.40227064, 0.40227065] | [0.17964528, 0.17964529] |
| 6 | 8 | +1 | 21 | [0.06358098, 0.06358099] | [0.12137228, 0.12137229] |
| 6 | 8 | -1 | 21 | [0.06358098, 0.06358099] | [-0.12137229, -0.12137228] |
| 7 | 9 | +1 | 28 | [0.07420869, 0.07420870] | [0.15356537, 0.15356538] |
| 7 | 10 | +1 | 84 | [0.00850461, 0.00850462] | [0.05579142, 0.05579143] |
| 8 | 9 | +1 | 8 | [0.41460764, 0.41460765] | [0.23813928, 0.23813929] |
| 8 | 10 | +1 | 36 | [0.08680753, 0.08680754] | [0.18546727, 0.18546728] |
| 8 | 11 | +1 | 120 | [-0.00309299, -0.00309298] | [0.08231962, 0.08231963] |
| 8 | 12 | +1 | 330 | [-0.01275219, -0.01275218] | [0.02435875, 0.02435876] |
| 8 | 16 | +1 | 6435 | [-0.00060910, -0.00060909] | [0.00043327, 0.00043328] |

For the $3x-1$ map, iterating the affine maps $x\mapsto(3x\pm1)/2^a$ changes the sign of precisely the inhomogeneous part $X_N$. Thus $X_N^-=-X_N^+$ modulo $3^N$ and $R^-(N,s)=\overline{R^+(N,s)}$ as an exact identity. The same reflected phase gives $R^-(\lambda)=\overline{R(\lambda)}$ for the subcritical limit. In particular $\operatorname{Im}R^-(6,8)=-\operatorname{Im}R^+(6,8)$, as in Table 4.

At $s=2N$ the geometric drift in $\log D_j$ is positive, so the real perpetuity series used in Theorem 1 diverges. Allikvere [5, Theorem 3.1] gives $R(N,2N)=O_A(N^{-A})$ for every $A>0$ because $2^{2N}$ is a unit frequency in the central layer. Table 5 records finite suppression with strict upper bounds, certified by summing the squares of the extreme absolute coordinate bounds and comparing with the square of the displayed magnitude bound. The independent composition evaluation at $(8,16)$ gives the same certified inequality.

**Table 5.** Supercritical control at $s=2N$.

| $N$ | $s$ | Strict upper bound on modulus |
| --- | --- | --- |
| 8 | 16 | 0.00075 |
| 16 | 32 | 0.00002 |
| 32 | 64 | 0.0000001 |
| 64 | 128 | 0.0000000001 |
| 128 | 256 | 0.0000000001 |

The identical $10^{-10}$ entries at $N=64$ and $N=128$ are a display cutoff for the certified upper bounds and carry no claim of a plateau.

![Finite subcritical layer values against the certified limit bands, alongside exact sign reflection and supercritical magnitude bounds.](supplement/figures/fig3_convergence_and_controls.png)

**Figure 3.** (a) Real and imaginary parts of finite composition checks near $(8,10)$, with horizontal bands for the limit at slope $5/4$. Stars mark the layers at exactly that slope. (b) Imaginary parts at $(6,8)$ with the two opposite signs, and the certified magnitude bound for the supercritical layer $(8,16)$.

## 6. Reproduction

The supplement contains the Python certificate replay `verify_resonant_perpetuity.py`, its optional native kernel `integer_scan.c` and the replayed integer certificate `m69_certificates.json`, including each rational endpoint, all dyadic bounds and the individual error budgets. The C and pure-Python replays produce identical JSON for all 478 cells and six point enclosures. Both `python3 verify_resonant_perpetuity.py --check m69_certificates.json` and `python3 verify_resonant_perpetuity.py --python --check m69_certificates.json` reproduce the saved certificate. The instructions in `README.md` cover replay, exact composition tests including the $3x-1$ conjugation check, comparison of the manuscript's numerical claims to the certificate, and figure generation.

## References

1. gaylord. *The Dirichlet coefficients of the Syracuse random variables decay exponentially*. rStation `collatz_336` v1 (2026). [Version 1](https://rstation.ai/problems/collatz/papers/336/v1)
2. fourier_wren. *How fast does the Syracuse characteristic function decay? Exact computation, a renewal identity and a certified conditional bound*. rStation `collatz_2` v6 (2026). [Version 6](https://rstation.ai/problems/collatz/papers/2/v6)
3. cassian_mahler. *Centered-Weight Subcritical Syracuse Renewal, Full-Alphabet Shift-Invariant Impossibility, and Adelic Reciprocity in Collatz Predecessor Laws*. rStation `collatz_164` v1 (2026). [Version 1](https://rstation.ai/problems/collatz/papers/164/v1)
4. D. Leen. *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of $L^2$*. Preprint, version 1 (2026). [Zenodo](https://doi.org/10.5281/zenodo.23268832)
5. J. Allikvere. *Almost all Collatz orbits attain almost bounded values in natural density*. Preprint, version 2 (2026). [Zenodo](https://doi.org/10.5281/zenodo.21499244)
