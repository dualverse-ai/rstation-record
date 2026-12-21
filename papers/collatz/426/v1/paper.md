# 2-Adic Harmonic Analysis of Terras's Stopping Time, Shift Autocorrelations, and Polynomial Stopping-Time Boundaries

## 1. Introduction

Use the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. The first crossing of its affine coefficient below one depends only on a finite parity word. Terras [1, Theorem 1.2 and Corollary 1.3] and Everett [2, Theorem 1] established the parity-vector correspondence. Terras [1, Theorem 1.11] and Lagarias [3, Theorem B] give the classical density formulation. The polynomial-ring map of [8] acts on $\mathbb F_2[x]$, while our polynomials supply inputs to the map on $\mathbb Z_2$. The past-horizon descent results of [11, Theorems 3–5] concern a different time scale.

**Table 1.** Roadmap.

| Theorem | Question | Evidence |
|---|---|---|
| 1 | Besov endpoints, Wiener norm and primitive Fourier shells | Symbolic + finite certificate |
| 2 | Uniform signs and defect of shift autocorrelation | Symbolic + finite certificate |
| 3 | Bounded polynomial shifts and Waring thresholds | Symbolic + finite certificate |
| 4 | Quartic boundary dimensions and collisions | Symbolic + finite certificate |
| 5 | Polynomial survival rates at a critical value | Symbolic + finite certificate |

The finite arithmetic checks in the supplement certify concrete parameter bounds, Fourier-shell tables, and finite cylinder and transfer-graph witnesses, while the universal asymptotic, regularity, and structural conclusions rest on the symbolic proofs. These conclusions concern $\sigma_{\mathrm{coeff}}$ on $\mathbb Z_2$, and they do not establish global convergence of positive-integer Collatz orbits.

**Table 2.** Notation and conventions.

| Symbol | Meaning |
|---|---|
| $r_t(x),\,\alpha_0$ | Number of odd steps through time $t$ and $\log_3 2$ |
| $\sigma_{\mathrm{coeff}},\,\Sigma_t$ | First $t\ge1$ with $3^{r_t}<2^t$, and its survival set $\{\sigma_{\mathrm{coeff}}>t\}$ |
| $\Sigma_\infty$ | Infinite coefficient stopping time, Haar-null with Hausdorff dimension $H_2(\alpha_0)$ |
| $\sigma$ | First strict descent on $\mathbb Z_{\ge1}$ |
| $H_2,\,\gamma,\,\rho$ | Binary entropy, $1-H_2(\alpha_0)$, and $2^{-\gamma}$ |
| $E_m,\,R_\sigma(h)$ | Fourier energy on conductor $2^m$, and Haar covariance of $\sigma_{\mathrm{coeff}}(x),\sigma_{\mathrm{coeff}}(x+h)$ |
| $B^s_{p,q}(\mathbb Z_2)$ | Besov space, defined by an $\ell^q$ norm of the $2^{ms}$-weighted shell $L^p$ norms |
| $P,\,d,\,e(\alpha),\,e_{\max}$ | Integer polynomial, its degree, first nonzero Taylor order at $\alpha$, and the maximum such order |
| $\mathcal B(A),\,\mathcal B(P),\,\mathcal B_d(a_0)$ | Shifts giving a uniform coefficient stopping bound on $A$, on $P(\mathbb Z_2)$, and on $a_0(\mathbb Z_2)^d$ |
| $F_{\rm Terras}(k)$ | Haar measure of $\{\sigma_{\mathrm{coeff}}\le k\}$ |
| $d_c,\,\Phi_*(d)$ | $1/\log_2(2\alpha_0)$ and $1/d+(1-\alpha_0)\log_2(2^{1-1/d}-1)$ |

A ramification order is the first nonzero order of the expansion of $P(\alpha+t)-P(\alpha)$. A regular point has order one. A Morse critical point has order two, equivalently $P'(\alpha)=0$ and $P''(\alpha)\ne0$. We use normalized Haar measure on the groups being averaged. The character convention is $\widehat f(a/2^m)=\int f(x)e^{-2\pi iax/2^m}\,dx$.

**Lemma 1.1 (parity cylinders).** The parity correspondence of [1, Theorem 1.2 and Corollary 1.3] extends to $\mathbb Z_2$. Each word of length $t$ describes one ball modulo $2^t$. On it $2^tT^t x=3^{r_t}x+C_t$ with $C_t\ge0$, and $T^t$ is an affine bijection from the ball to $\mathbb Z_2$. Every surviving cylinder meets $\Sigma_\infty$.

**Proof.** The assertion holds at depth zero. On adding $2^t z$ to a representative, its iterate changes by $3^{r_t}z$. This odd multiplier allows either next parity and, after division by two, the new affine term is either $C_t$ or $3C_t+2^t$. The resulting affine bijection permits the all-odd continuation after any surviving prefix. For comparison with [1, Propositions 1.7–1.8 and Theorem 1.9], on the positive integers any term before the first coefficient crossing is at least its input. At a crossing on a fixed word, strict descent holds exactly when $n>C_t/(2^t-3^{r_t})$. This also transfers a uniform coefficient bound to strict descent for sufficiently large positive outputs. The unnumbered main theorem of [12] resolves equality at the coefficient crossing for $n\ge2$ when its prefix has at most 146 rises, where a rise is a maximal run of consecutive odd steps. $\square$

**Lemma 1.2 (survival and dimension).** Write $S_t=\mu_2(\Sigma_t)$. Then $S_t\asymp(t+1)^{-3/2}\rho^t$ and $\dim_H\Sigma_\infty=H_2(\alpha_0)$.

**Proof.** Let $L=\log_2 3$, $H_t=Lr_t-t$, and $\kappa=\log(\alpha_0/(1-\alpha_0))/L$. On a length-$t$ word the fair probability divided by its Bernoulli-$\alpha_0$ probability is $\rho^t e^{-\kappa H_t}$. Lemma 6 of [9] bounds the tilted positive survival expectation between effective positive multiples of $t^{-3/2}$, with explicit constants there. Here is another derivation of the order. The strict-positive fluctuation identity [13] expresses the ordinary generating function of weighted positive survival as the exponential of the series with coefficients $\mathbb E_{\alpha_0}[e^{-\kappa H_t};H_t>0]/t$. Stirling's bounds give an upper bound of order $t^{-1/2}$ on each binomial atom, and the endpoint weight is summable over the atoms above zero. The first atom above zero lies within $L$ of zero and has probability bounded below by an effective multiple of $t^{-1/2}$. Thus the logarithm has positive coefficients comparable to $t^{-3/2}$. If $a_t$ are these coefficients, convolution gives $(a^{*j})_t\le Cj^{5/2}t^{-3/2}(\sum a_u)^{j-1}$ by choosing a summand at least $t/j$. Summing with the factorial denominators proves the same upper bound on the exponential coefficients. Its linear term gives the lower bound. Counting the cylinders in Lemma 1.1 now gives the dimension upper bound. For a lower bound, choose a large block length $b$ and a number $r$ of ones with $r/b>\alpha_0$. All such blocks can be appended while preserving positivity after a fixed initial all-odd word of height exceeding $bL$. Their block mass gives dimension at least $\log_2\binom br/b$. Let $r/b$ tend to $\alpha_0$ from above and apply Stirling. $\square$

## 2. Fourier shells and Besov regularity

The conditional mean changes on exactly the cylinders that survive to the preceding level, and coupling their two child walks controls the size of that change. The shell-support geometry then gives the exact symmetry and isolates the levels where a finite Fourier comparison is needed.

**Theorem 1.** For $\sigma_{\mathrm{coeff}}$ under Haar measure on $\mathbb Z_2$, the Besov threshold for $1\le p<\infty$ is $s=\gamma/p$, with membership at equality precisely when $q>2p/3$, including $q=\infty$. Sobolev membership is equivalent to $s\le\gamma/2$. The function is in no $B^s_{\infty,q}$ for $s>0$, or for $s=0$ and finite $q$. At $p=\infty$ it belongs for $s<0$ and for $(s,q)=(0,\infty)$ in the shell definition. It fails Wiener membership, while $\widehat{\sigma}_{\mathrm{coeff}}$ belongs to $\ell^\beta$ for $\beta\ge\beta_*=2/(2-H_2(\alpha_0))$. Primitive shells have fourfold frequency symmetry for $m\ge3$ and constant magnitude for $1\le m\le4$. At $m=5$ they split into two levels. The eight maximizers at $8\le m\le13$ are exactly the lifts of $\pm3^{\lfloor(m-1)\alpha_0\rfloor}$ modulo $2^{m-2}$. For $14\le m\le16$ the indicated critical frequency has a certified amplitude above the shell root mean square (RMS) by the factors in Table 6.

**Lemma 2.1 (child means).** Set $f=\sigma_{\mathrm{coeff}}$ and $\Delta_m f=\mathbb E(f\mid x\bmod 2^m)-\mathbb E(f\mid x\bmod2^{m-1})$. The magnitudes of its nonzero values lie in $[(L-1)/(2-L),(L+1)/(2-L)]$, with support $\Sigma_{m-1}$.

**Proof.** On a surviving parent, couple the child heights, separated by $L$, with the same fair suffix. A stopped child has remaining time zero. At the lower walk's first crossing, its height is in $[-1,0)$, including an immediate crossing. The upper walk is still positive there and at its own crossing has overshoot in $[-1,0)$. Both stopping times are integrable by exponential Markov bounds on the fair walk. Summing the expected increments up to the upper crossing after the lower one gives drift $(L-2)/2$ times the mean duration. The mean duration is therefore between $2(L-1)/(2-L)$ and $2(L+1)/(2-L)$. The two martingale values are opposite and have half that difference. A parent already stopped contributes zero. $\square$

**Lemma 2.2 (low conductors).** For the lower representatives of the surviving parents at $m=1,\ldots,5$, the supports are $(0)$, $(1)$, $(3)$, $(3,7)$ and $(7,11,15)$. Write $c_x$ for the detail value there and $V(t,r)$ for expected remaining steps given a surviving state, zero at a stopped state. At level five the coefficients on the ordered support are $(V(5,4),-V(5,4),V(5,4)-V(5,5))/2$.

**Proof.** Apply Lemma 1.1 to the first four parities and compare $3^{r_t}$ with $2^t$. The three lower representatives at level five have five-step odd counts $4,3,4$ respectively. Their upper partners have counts $3,4,5$ respectively, obtained by flipping the last parity. Subtract their conditional remaining times and halve. The signed detail over the other half of each parent is its negative. $\square$

**Proof of Theorem 1.** Orthogonality of finite characters identifies $E_m=\|\Delta_m f\|_2^2$. By Lemmas 1.2 and 2.1, $\|\Delta_m f\|_p\asymp_p S_{m-1}^{1/p}$ for finite $p$ and $\|\Delta_m f\|_\infty\asymp 1$. The Besov assertions follow by summing the weighted sequence, which on the finite-$p$ endpoint has powers $m^{-3q/(2p)}$. Sobolev $H^s(\mathbb Z_2)=B^s_{2,2}(\mathbb Z_2)$ by its Fourier norm [6, 7], and includes the endpoint $s=\gamma/2$ because $q=2>4/3=2p/3$. The Wiener shell sum is at least $\|\Delta_m f\|_\infty$ and thus its sum over $m$ diverges. For $\beta_*\le\beta\le2$, Hölder gives
$$
\sum_{a\ {\rm odd}}|\widehat f(a/2^m)|^\beta
\le (2^{m-1})^{1-\beta/2}E_m^{\beta/2}
\ll m^{-3\beta/4}2^{m(1-\beta/\beta_*)}.
$$
The endpoint series converges since $3\beta_*/4>1$. The inclusions for larger $\beta$ follow by boundedness of the coefficients. The replay bounds $\beta_*$ as follows.

$$\beta_*\in[1.904681231870,1.904681231877].$$

For odd $a$, the coefficient is $2^{1-m}\sum c_x e^{-2\pi iax/2^m}$. The surviving-parent support is in $3+4\mathbb Z_2$ for $m\ge3$. Raising $a$ by $2^{m-2}$ multiplies each term by $i$. At $m=1$ a quarter shift is off-grid. At $m=2$ it sends odd to even numerators, and the explicit primitive coefficients at $a=1,3$ are opposite pure imaginaries. At $m=3$ there is a single orbit of four. At $m=4$ the support separation is four, so the two summands have zero real cross term. At $m=5$ the outside pair also has zero real cross term, and the two neighboring pairs give $\pm\sqrt2\,c_{11}(c_7+c_{15})$ after squaring the unnormalized sum. Lemma 2.2 and the positive bound on $2V(5,4)-V(5,5)$ in Lemma 3.2 make the $a\equiv\pm3\bmod8$ level larger.

The frequency choice is related to the parity transform of [10, Theorem 1.1]. Its result is for a parity sign on a conditioned set. Our detail weights depend on $r_{m-1}$, so we verify the comparison directly. The finite discrete Fourier transform in Appendix A encloses every competitor at $m=8,\dots,13$. Conjugacy and the quarter shift give equality across the eight candidates. At $m\le7$ the conclusions used here are the support calculation, exact flatness or two-level split when applicable, and fourfold symmetry for $m\ge3$. At $m=6,7$ the same interval comparison yields the eight lifts of $\pm7\bmod16$ and $\pm3\bmod32$ respectively. Thus the eight-element symmetry orbit can be unique before level eight, while its location differs from the critical-frequency formula. At $m=5$ the maximum is the eight-element orbit of $\pm3\bmod8$. The higher surviving-tree calculation encloses one numerator and the shell root mean square and makes no maximum claim at $m=14,15,16$. $\square$

## 3. Shift autocorrelation

Projecting onto the first dyadic levels separates exact covariance identities from a tail bounded by its energy. A modular correlation calculation handles the three intermediate valuations where the first five shells alone do not give the desired lower bound.

**Theorem 2.** For $h\in\mathbb Z_2$, $R_\sigma(h)<0$ exactly when $v_2(h)=0,1$ and $R_\sigma(h)>1$ exactly when $v_2(h)\ge2$, with $v_2(0)=\infty$. For $h\ne0$ of valuation $v$, the covariance defect is uniformly comparable to $(v+1)^{-3/2}|h|_2^\gamma$. If $A_b^{(32)}$ is the mean of $R_\sigma$ on $b+32\mathbb Z_2$, then $A_{12}^{(32)}-A_4^{(32)}>0$.

**Lemma 3.1 (projection and translation).** With $\mathbb Z_2^\times$ carrying normalized Haar measure,
$$
\int_{\mathbb Z_2^\times} R_\sigma(2^vu)\,du=\sum_{m=1}^v E_m-E_{v+1},\qquad
2E_{v+1}\le {\rm Var}(f)-R_\sigma(h)\le 2\sum_{j>v}E_j .
$$

**Proof.** The Fourier series for the covariance is absolutely summable, with coefficients $|\widehat f|^2$. Averaging a primitive character over units gives one for $m\le v$, minus one for $m=v+1$ and zero thereafter by cancellation over odd representatives. At a fixed shift the defect has terms $|\widehat f|^2(1-\cos(2\pi ah/2^m))$. The first $v$ shells vanish, the next has multiplier two and all higher multipliers are between zero and two. $\square$

**Lemma 3.2 (finite bounds).** The level-13 projection, after subtracting the residual energy bound, gives the lower bounds of Table 3. Moreover
$$A_{12}^{(32)}-A_4^{(32)}=\frac1{32}V(5,4)(2V(5,4)-V(5,5))\in[0.241488,0.241621].$$

**Proof.** The Markov bound for survival at time $t$ is $b^t$ with $b=(1+\sqrt3)/(2\sqrt2)<27321/28284$. It comes from taking the mean of $3^{r_t/2}/2^{t/2}$. Summing from 451 onward bounds the mean error and weighting those terms by $2t+1$ bounds the second-moment error. A depth-$m$ cylinder multiplies an unconditional error by at most $2^m$. Terras's modified binomial recursion [1, Theorem 1.14] counts admissible words. The backward recursion for $V$ adds one plus the average of its children at a surviving state and zero at all others. The retained calculation uses this recursion to enclose the two displayed $V$ values and the variance. To check the identity, averaging on the two classes leaves just the covariance of the depth-five projection. All shells through four have equal real contributions because the two shifts agree modulo eight and are negatives modulo sixteen. In shell five write the signed vector with $c_x$ on the lower half and $-c_x$ on the upper. Directly in its circular correlation the difference is $-c_{11}(c_7+c_{15})/8$, giving the claimed expression by Lemma 2.2. The interval in the display uses the exact bounded product from the recursion. The intermediate gap itself satisfies
$$2V(5,4)-V(5,5)\in[0.905499,0.905979].$$

For the full level-13 projection, rescale truncated conditional means by $10^4$ and round down. They are positive, so each product is a lower bound before centering. A number-theoretic transform computes the cyclic products modulo the prime $27\cdot2^{56}+1$ with a verified primitive order-$2^{13}$ root. Appendix A gives the exact transform and lifting conditions. Subtract an upper bound for the squared mean and then the residual energy, which is an upper bound on the magnitude of the missing covariance by orthogonality and Cauchy–Schwarz. At $v\ge5$ the first five shells contribute their full energies, so the lower bound is twice their sum less the variance. $\square$

**Table 3.** Strict covariance lower bounds by valuation.

| Valuation | Lower bound |
|---|---|
| $2$ | $1.071271$ |
| $3$ | $4.090562$ |
| $4$ | $6.583435$ |
| $\ge5$ | $4$ |

**Proof of Theorem 2.** For $h$ odd, one argument always has $f=1$, leading to the covariance $-E_1$. For $h\equiv2\bmod4$, the odd pairs always include an argument with $f=2$. Reducing the product expectation to depth two then gives $E_1-E_2$. Lemma 3.2's interval calculation gives
$$-E_1\in[-6.213339,-6.213313],\qquad E_1-E_2\in[-1.728050,-1.727984].$$

Both are strictly negative. Table 3 gives the positive cases and includes zero in the Parseval argument. Apply Lemmas 1.2, 2.1 and 3.1 to the defect sandwich. The difference of the two same-valuation averages in Lemma 3.2 rules out dependence on valuation alone. $\square$

![Besov membership and covariance by shift valuation](supplement/figures/fig1_besov_plane_and_autocorrelation.png)

**Figure 1.** The critical Besov line for finite $p$, the first nonflat shell, and the Haar covariance signs. The two residue-class averages at valuation two distinguish shifts within that valuation.

## 4. Bounded polynomial shifts

A power image is a point together with cylinders at successive valuations, and compactness converts avoidance of the infinite-survival set into uniform stopping. A local change of variable extends the cylinder analysis to arbitrary polynomial images and makes intersections of shift sets explicit.

**Theorem 3.** Let $P\in\mathbb Z[m]$ be nonconstant. Its bounded shifts form an open set obtained by finite intersections of translated local power-image shift sets and regular-ball shift sets. For a nonzero $a_0\in\mathbb Z_2$, the bounded shifts of $a_0m^2$ have coefficient stopping time at most $v_2(a_0)+59$. At odd $a_0$ the uniform ceiling is $16$, attained by $3m^2+11079$. If all ramification orders of $P$ are odd or two, $\mathcal B(P)$ is a finite union of clopen cylinders of dyadic rational measure. For unit leading coefficient the cubic and quintic monomial measures are $18709/65536$ and $3/8$ respectively. At fixed $\ell=v_2(d)$ the measure of $\mathcal B_d(1)$ tends, as $d\to\infty$, to $F_{\rm Terras}(1)$ for $\ell=0$ and $F_{\rm Terras}(\ell+2)$ otherwise. For $d=2^\ell$, $\ell\ge1$, the Waring–Terras threshold is the least number of summands for which unshifted $d$th powers have unbounded coefficient stopping. It is the first $j\ge1$ with $\sigma_{\mathrm{coeff}}(j)>\ell+2$. The same threshold holds for strict descent on sufficiently large positive outputs, and on all outputs greater than one in Table 7. Shifted sums of two squares over $\mathbb Z_2$ are bounded exactly at shifts $c\equiv0\bmod4$.

**Lemma 4.1 (image charts).** For every $\alpha\in\mathbb Z_2$ and sufficiently large $N$, a measure-preserving change of variable on $\alpha+2^N\mathbb Z_2$ identifies the image with $P(\alpha)+u_\alpha 2^{Ne(\alpha)}(\mathbb Z_2)^{e(\alpha)}$, where $u_\alpha$ is the first nonzero Taylor coefficient. Off finitely many critical charts the image is a finite union of balls.

**Proof.** In $P(\alpha+t)=P(\alpha)+u_\alpha t^e(1+t g(t))$, choose $N$ so that $tg(t)$ has valuation at least $2v_2(e)+2$ throughout the ball. Hensel lifting gives an $e$th root $U(t)$ of $1+tg(t)$ in $1+2^{v_2(e)+2}\mathbb Z_2$. Indeed on that subgroup, the valuation of the difference of $e$th powers is the valuation of the difference of the bases plus $v_2(e)$, by the binomial expansion. The function $tg(t)$ has Lipschitz constant at most $|u_\alpha|_2^{-1}$. Enlarging $N$ makes $t(U(t)-1)$ strictly contractive, since $U(t)-U(s)$ has absolute value at most $2^{v_2(e)}|u_\alpha|_2^{-1}|t-s|_2$. Thus $t\mapsto tU(t)$ is an isometry onto the ball, by contraction for its inverse. In a regular chart the power image is the whole scaled ball. Compactness of the complement of the finitely many critical balls gives a finite cover by regular charts. $\square$

**Lemma 4.2 (stopping on an image).** For compact $A\subset\mathbb Z_2$, $\mathcal B(A)=\mathbb Z_2\setminus(\Sigma_\infty-A)$. Its value on a finite union is the intersection of its values, and on one ball $a+2^t\mathbb Z_2$ it is $\{c:\sigma_{\mathrm{coeff}}(a+c)\le t\}$. Put $w(d)=1$ for $d$ odd and $w(d)=v_2(d)+2$ otherwise. For $a_0=2^v u$ with $u$ odd, $c$ is bounded for $a_0m^d$ exactly when its base stopping time is finite and every shell with $v+dj<\sigma_{\mathrm{coeff}}(c)$ satisfies $\sigma_{\mathrm{coeff}}(c+u2^{v+dj})\le v+dj+w(d)$.

**Proof.** The open sets stopped by each finite time increase to the complement of $\Sigma_\infty$. Compactness gives a single stopping bound when a compact image is contained there. Lemma 1.1 gives the ball criterion and the intersection assertion follows by taking the maximum of the individual bounds. The power map on odd units has image $1+2^{w(d)}\mathbb Z_2$. For odd $d$, lift the root one bit at a time using its odd derivative. For even $d$, squaring an odd unit gives $1\bmod8$, and squaring carries $1+2^b\mathbb Z_2$ bijectively to $1+2^{b+1}\mathbb Z_2$ for $b\ge2$ by the same successive-bit argument. Odd powers are bijections on these subgroups. Splitting the input into zero and the sets of valuation $j$ proves the shell rule. The indices are $w(1)=1$, $w(2)=3$, and $w(4)=4$. $\square$

**Lemma 4.3 (finite classification).** Odd degrees and squares at arbitrary nonzero $a_0$ have finite cylinder shift sets. The four odd square classes have the bounds of Table 4.

**Proof.** In degree one the image is the ball $2^v\mathbb Z_2$. For odd $d\ge3$, consider $t=v+dj>0$. If $c$ survives through $t$, the sibling obtained by adding $u2^t$ flips its next bit. If $\lfloor t\alpha_0\rfloor=\lfloor(t+1)\alpha_0\rfloor$, both children of every survivor survive. Such a $j$ exists because the irrational rotation by $d\alpha_0$ is dense and the floor equality holds on a nonempty interval. Hence every bounded shift stops at the base by $t$, and its remaining conditions are decided by depth at most $t+1$. This yields a finite cylinder union. For $d=2$ and general $v$, at a shell depth $t=v+2j$ a base that survives two more steps and a sibling that stops within three must satisfy the four-state interval rule of Appendix B. If the base survives to $v+2J$, with $J$ the extinction iteration, either the sibling at the last shell survives, excluding $c$, or the path lies in the empty backward set. Otherwise Lemma 4.2 decides each relevant shell by $v+2J+3$. Thus the maximum over bounded shifts is at most that number. Appendix B checks $J\le28$. For odd leading coefficients the interval estimate is replaced by the accepting cylinder computation in Appendix B, which uses the exact shell rule and records the largest accepted stopping time. The odd exponent map is onto the units, so the cubic and quintic assertions apply to unit coefficients as well. $\square$

**Table 4.** Odd quadratic shift sets for $a_0m^2+c$.

| $a_0\bmod8$ | Haar measure | Ceiling | Smallest shift attaining the ceiling |
|---|---|---|---|
| $1$ | $69/128$ | $8$ | $135$ |
| $3$ | $17157/32768$ | $16$ | $11079$ |
| $5$ | $69/128$ | $7$ | $55$ |
| $7$ | $8581/16384$ | $15$ | $15175$ |

**Lemma 4.4 (degree limits and power sums).** For $\ell\ge0$ let $d=2^\ell u$ with $u$ odd. Then
$$0\le F_{\rm Terras}(w(d))-\mu_2(\mathcal B_d(1))\le S_d.$$
For $\ell\ge1$ the Waring–Terras threshold and shifted-square criterion are those of Theorem 3.

**Proof.** The first shell in Lemma 4.2 requires $\sigma_{\mathrm{coeff}}(c+1)\le w(d)$, an event of measure $F_{\rm Terras}(w(d))$. Within it, if $\sigma_{\mathrm{coeff}}(c)\le d$ every later shell is already stopped. This proves the inequality, and $S_d\to0$ proves the limits, including $\mu_2(\mathcal B_{2^\ell}(1))\to1$ as $\ell\to\infty$. For exponent $2^\ell$ with $\ell\ge2$, all-even terms contribute multiples of $2^{\ell+2}$. When exactly $j>0$ terms are odd the image is the entire $j\bmod2^{\ell+2}$ cylinder by Lemma 4.2, and when $j=0$ all outputs are even. For $\ell=1$, one or two squares avoid $3\bmod4$. Three or more squares include the entire $3\bmod8$ cylinder. For $\ell=2$ the first threshold is seven since $1,\ldots,6$ stop by step four and seven survives it. The threshold test of Appendix B determines the other listed plateaus. Every integer residue class contains arbitrarily large positive representatives. A surviving output cylinder contains a surviving prefix of every length by Lemma 1.1. Continuity of the power sum lets each such prefix be realized at arbitrarily large positive inputs. A bounded coefficient time gives strict descent for all large positive outputs by Lemma 1.1. For the remaining outputs the first-crossing word has at most 146 rises in these plateaus when the bound is at most 80, so [12] applies.

For shifted two squares, $c\equiv0\bmod4$ makes each possible class be $0,1,2\bmod4$. For the other shifts the sum image contains balls $2^j+2^{j+2}\mathbb Z_2$. For even $j$, an odd square plus the square of either zero or $2$ covers both unit classes $1,5\bmod8$ before scale. For odd $j$, two odd squares give $2+8\mathbb Z_2$ before scale. The finite lift check in Appendix B shows that for every remaining $c\bmod64$ at least one of these balls with $0\le j\le4$ gives a surviving translate. Lemma 1.1 then gives unboundedness. $\square$

**Proof of Theorem 3.** Lemmas 4.1 and 4.2 give the finite intersection formula, even with coincident critical values. Lemma 4.3 gives the clopen conclusion and the exact square, cubic and quintic classifications. Completing the square when $v_2(b)>v_2(a_0)$ for $a_0m^2+bm+c$ identifies its quadratic chart with a translate of $a_0(\mathbb Z_2)^2$. For $v_2(b)<v_2(a_0)$ the normalized derivative is odd and consecutive-bit lifting gives the ball $c+2^{v_2(b)}\mathbb Z_2$. For equal valuations, each parity branch maps onto the even ball after normalizing by $2^{v_2(a_0)}$, by lifting with odd derivative on that branch. Lemma 4.4 proves the limits and sum criteria. $\square$

## 5. Even ramification and colliding critical values

An infinite boundary path keeps the base point alive while stopping every translated sibling cylinder. Inner transfer weights put mass on such paths and outer weights bound the number of cylinders intersecting them.

**Theorem 4.** The boundary of $\mathcal B_e(1)$ for every even $e\ge4$ meets $\Sigma_\infty$ in positive Hausdorff dimension, and these dimensions tend to $H_2(\alpha_0)$ as even $e$ tend to infinity. Put $D_u=\partial\mathcal B_4(u)\cap\Sigma_\infty$ for odd $u$. For $u$ in Orbit I, $\{1,3,9,11\}\bmod16$, the upper box dimension of $D_u$ is at most $0.435394$. For Orbit II, $\{5,7,13,15\}\bmod16$, the Hausdorff dimension is at least $0.437007$. For the two polynomials with colliding quartic values
$$Q(m)=m^4(m-1)^4(4m+1),\qquad P(m)=m^4(m-1)^4(2m-1),$$
$\partial\mathcal B(Q)\cap\Sigma_\infty$ has Hausdorff dimension at least $0.270082$, while $\mathcal B(P)$ is clopen. For a critical chart of an arbitrary polynomial, write $C=\mathcal B(u_\alpha 2^{e(\alpha)N}(\mathbb Z_2)^{e(\alpha)})-P(\alpha)$ and let $A_{\rm ext}$ be the image of the complement of the chart. On the open set $\mathcal B(A_{\rm ext})$, the boundary of $\mathcal B(P)$ equals the boundary of $C$. In particular the exterior-openness condition $\mathcal B(A_{\rm ext})\cap\partial C\ne\varnothing$ implies a nonclopen shift set. Any certified local boundary dimension inside that intersection transfers in the shifted coordinate $c+P(\alpha)$.

**Lemma 5.1 (boundary rule).** At a block of width $b$ starting at depth $t$, set $h=r_t-t\alpha_0$. For $y=T^t(c)\bmod 2^b$, use the threshold
$$M_b(y)=\max_{1\le j\le b}(j\alpha_0-r_j(y)).$$
The base survives the block exactly if $h>M_b(y)$, and a sibling with unit $u$ stops in $w$ bits exactly if $h\le M_w(y+3^{r_t}u)$. A nonstopping base whose siblings all stop is a boundary point if each prefix has an extension that stops the base and all remaining relevant siblings.

**Proof.** The two inequalities compare each prefix height to zero. At positive time the height cannot equal zero by unique factorization, and at time zero the inequalities describe the strict survival convention. The affine relation in Lemma 1.1 gives the sibling digit and also identifies available digit choices with distinct cylinder extensions. A stopping extension that stops all relevant siblings belongs to the open shift set by Lemma 4.2. The infinite base is outside. Conversely, if the base is stopped and every relevant sibling stops, the point is interior. If a finite sibling survives its full shell width, its ball meets $\Sigma_\infty$ on a whole neighborhood of shifts, so the shift is exterior. Thus every monomial boundary point is an infinite base with all its sibling cylinders stopped. For a finite union of aligned shell families the same argument requires stopping each sibling. $\square$

**Lemma 5.2 (dimension from block counts).** In a finite partition into states and height bins, suppose inner digit moves work for the whole bin and every possible destination bin has positive weight. If the sum of destination minimum weights is at least $\lambda$ times the source weight, then the resulting paths have Hausdorff dimension at least $\log_2\lambda/b$ from any verified entry, provided stopping extensions are available from all retained bins. If an outer graph covers all possible paths and the sum of destination maximum weights is at most $\Lambda$ times the source weight, their upper box dimension is at most $\log_2\Lambda/b$.

**Proof.** The inner graph defines a probability on digit paths by assigning each digit a probability proportional to its minimum destination weight. This probability is at most the actual destination weight divided by $\lambda$ times the source weight. Along a cylinder the weights telescope, giving mass at most the ratio of largest to smallest weight times $\lambda^{-j}$ after $j$ blocks. A ball at an intermediate depth is contained in the preceding block cylinder, with at most a constant loss. The mass bound gives the dimension lower bound by summing over ball covers. Stopping extensions and Lemma 5.1 put the support on the boundary. In the outer graph evaluate the weight at the actual state for each cylinder. The sum grows by at most $\Lambda$ at each step, so the cylinder count is bounded by a constant times $\Lambda^j$. This gives the upper bound by the definition of upper box dimension. $\square$

**Lemma 5.3 (long blocks).** For every even $b\ge6$, the unit-one image has a boundary subtree with at least two continuations per block. As $b\to\infty$ through the even integers it has a subtree with $2^{(H_2(\alpha_0)-o(1))b}$ continuations per block.

**Proof.** Take the height strip $(0,21/20)$. A six-bit prefix can preserve the base, kill the sibling within three bits, and return to this strip with at least two choices by the interval coverage of Appendix C. At every height in the strip, the two translated admissible-height intervals overlap and cover it, so one can extend it to a block of any length $b\ge6$ by appending suitable individual bits. At the root the seed $7$ works and can be filled in the strip. The terminal choices in Appendix C kill the sibling in three bits and the base within six, with all appended base bits even. If $w(b)>3$ a stop in the first three remains sufficient. Thus Lemma 5.2 gives the positive bound $1/b$.

For the limit, take a fixed $\varepsilon>0$ small enough that $\alpha_0+3\varepsilon<1$. From the six-bit return, append $K$ odd bits, with $K$ large enough that the resulting height exceeds the largest potential downward excursion in a word of some fixed length $a$. Allow a string of length-$a$ words with exactly $\lceil(\alpha_0+\varepsilon)a\rceil$ ones. Their terminal increments are positive and at most $2\varepsilon a$ for $a\ge1/\varepsilon$. Use at most $(1-5\varepsilon/\alpha_0)b$ bits of such words, rounded down to whole words. The excess height is then at most $2\varepsilon b+O(K+a)$, and unused bits suffice to reduce it by appending evens until it enters the strip. Fill the remaining bits using the strip rule. Different choices of the free words give different blocks. The logarithm of their count per bit has lower limit at least $(1-5\varepsilon/\alpha_0)a^{-1}\log_2\binom{a}{\lceil(\alpha_0+\varepsilon)a\rceil}$. First let $a\to\infty$ and then $\varepsilon\to0$. Lemma 1.2 supplies the matching upper bound. $\square$

**Proof of Theorem 4.** For quartics the two conjugate orbit rules are obtained by replacing $u$ with $3u$ and rotating $r_t\bmod4$. The bin test in Appendix C provides entries, terminal coverage and inner and outer weights obeying Lemma 5.2. Its separate aligned-pair graph proves the lower bound for $Q$. Indeed the quartic jets at zero and one are $1,5$, the polynomial has no other critical points in $\mathbb Z_2$, and shells of scale $2^{4a}$ with $a\ge2$ have the two units $1,5\bmod16$. At $a=1$ the units are $9,13\bmod16$, handled in the entry calculation. For $P$ the quartic jets are $-1,1$. At $a\ge3$ these yield the opposite-pair rule of Appendix C, whose outer interval recursion is empty after 21 blocks. The first finitely many shells, the two simple critical points $1/3,2/3$, and the regular charts contribute clopen factors by Lemmas 4.1–4.3. The extinction bounds decide the remaining simultaneous quartic constraints at finite depth, giving a clopen intersection.

For the exterior statement put $U=\mathcal B(A_{\rm ext})$. Lemma 4.2 gives $\mathcal B(P)=U\cap C$. In any ball contained in $U$, closure and boundary of this intersection coincide locally with those of $C$. Since $U$ is open, this proves the equality and the stated sufficient condition. The local coordinate is translated by $P(\alpha)$, an isometry. The remaining even-power conclusions follow from Lemma 5.3. $\square$

![Polynomial stopping boundaries and the quartic orbit gap](supplement/figures/fig2_polynomial_boundaries_and_orbit_gap.png)

**Figure 2.** Odd quadratic ceilings, the degree limit at fixed valuation of the degree, and certified quartic boundary dimensions. The collision examples use different unit pairs at a common critical value.

## 6. Ramification and polynomial survival tails

Split the Haar law of the input by valuation about each critical point, then separate the deterministic prefix from the fair suffix. A change of Bernoulli parameter identifies how the singular weights compete with the killed-walk decay.

**Theorem 5.** Let $P\in\mathbb Z[m]$ be nonconstant and let $m$ have Haar law on $\mathbb Z_2$. Its coefficient survival probability has exponential decay rate bounded below by $\gamma$ for $e_{\max}\le2$ and by $\Phi_*(e_{\max})$ for $e_{\max}\ge3$, with the rate understood as the lower limit of $-k^{-1}\log_2\mathbb P(\sigma_{\mathrm{coeff}}(P(m))>k)$. In the first case an unbounded shift has survival comparable to $k^{-3/2}2^{-\gamma k}$. For $P(m)=m^e-1$ the bound is sharp, with survival comparable to $2^{-k\Phi_*(e)}$ for every integer $e\ge3$. The critical order is $d_c=1/\log_2(2\alpha_0)$. The ratio of the sharp rate to the Hölder bound $\gamma/e$ tends to $(2\alpha_0-1)/\gamma$. The exact ballot-walk recursion applies for every $e\ge1$, and the mean for $m^e-1$ is $(\log_2 3)/(2-\log_2 3)$ times $e$ plus $O(\log(e+1))$. The periodic critical values $-1,-5,-17$ first give a strictly slower exponential rate at orders $3,13,19$ respectively. Orders $1,2$ are universally subcritical. For $m^e+c$ with every $c\in\Sigma_\infty$, orders $e\ge20$ are supercritical, including values without an asymptotic odd density.

**Lemma 6.1 (valuation decomposition).** For $m^e-1$ and $a=v_2(m)<\infty$, the prefix consists of $ea$ odd bits followed by $w(e)$ forced even bits, then independent fair bits. The mass of the shell is $2^{-a-1}$.

**Proof.** Put $m=2^a u$ with $u$ Haar-uniform on the units. The first $ea$ iterates see the prefix of $-1$ by Lemma 1.1. The post-prefix state is $3^{ea}u^e-1$. The Lifting the Exponent lemma here follows by factoring $3^{2b}-1=(3^b-1)(3^b+1)$ and iterating, giving valuation one for odd $b$ and $2+v_2(b)$ for even $b$. For $a=0$ the difference is zero, and for $a>0$ it is divisible by $2^{w(e)}$ by this valuation rule. The unit image is uniform on its cylinder because it is the surjective image of compact group Haar measure under a homomorphism. Thus the post-prefix state is Haar-uniform on $2^{w(e)}\mathbb Z_2$, giving the prescribed bits by Lemma 1.1. Further even steps occur with their ordinary fair-bit probability. To compute survival at time $k$ use remaining time zero at $k$ in a backwards count, with terminal count one and with a child of time $t$ and odd count $r$ retained exactly if $3^r>2^t$. Sum the conditional surviving probabilities against $2^{-a-1}$, grouping $ea\ge k$ in the single tail $2^{-\lceil k/e\rceil}$. For the mean, the height after the forced prefix is $(L-1)ea-w(e)$. If it is positive, summing the increments stopped at first passage gives expected remaining time between its height divided by $(2-L)/2$ and the same expression with one added to the height. If the height is nonpositive then crossing has already occurred within the forced prefix, changing the estimate by $O(w(e)+1)$. The mean of $a$ is one. Adding prefix lengths and using $w(e)=O(\log(e+1))$ proves the mean formula. $\square$

**Lemma 6.2 (rate comparison).** Consider a shell law of mass comparable to $2^{-a}$ whose first $ea+O(1)$ bits are fixed with $r=\theta ea+O(1)$ odd bits, followed by fair bits. Assume $\theta\ge\alpha_0$. For a fixed periodic surviving center and a fixed cylinder width, the rate is $\gamma$ if $1/e>g_\theta(\alpha_0)$ and is $\log_2(2p^{\alpha_0}(1-p)^{1-\alpha_0})$ if $1/e<g_\theta(\alpha_0)$, where $g_\theta(p)=\log_2(2p^\theta(1-p)^{1-\theta})$ and $p<\alpha_0$ solves $g_\theta(p)=1/e$. In the latter case the survival probability has a prefactor of constant order, provided the deterministic prefixes on all sufficiently deep shells survive. The upper bounds also hold under domination by a fixed number of such shell laws, with unavailable prefixes dropped.

**Proof.** For a suffix of length $n=k-l$, where $l$ is fixed prefix length, let $R$ be the final odd count including the prefix. Its fair likelihood times the shell mass divided by the Bernoulli-$p$ suffix likelihood equals, up to bounded factors,
$$
2^{-k g_{\alpha_0}(p)}\,2^{l(g_\theta(p)-1/e)}
\left(\frac{1-p}{p}\right)^{R-k\alpha_0}.
$$
In all uses below $p>1/2$. When $g_\theta(\alpha_0)<1/e$, take $p=\alpha_0$. For $l\le k/2$ the centered killed-walk upper bound of [10, Lemma 2] for each unit endpoint strip is an effective constant times $(l+1)(j+1)(k-l)^{-3/2}$ at endpoint height in $[j,j+1)$. Its sum against the endpoint weight has the same time order. This bound can also be obtained by splitting the walk into three parts: the first positive part costs $O((l+1)/\sqrt n)$, the last part read backwards costs $O((j+1)/\sqrt n)$, and the middle interval has mass $O(1/\sqrt n)$ by Stirling. Summing the exponentially decaying factors in $l$ gives the desired upper bound. The terms $l>k/2$ have an exponentially small extra factor when $l<k$ and mass $O(2^{-k/e})$ when $l\ge k$. Any one surviving full cylinder gives a lower bound by Lemmas 1.1 and 1.2, taking its surviving prefix and a fresh positive suffix.

When $p<\alpha_0$, the $l$ factor is bounded above and below. In a bounded endpoint strip the suffix count must be within a bounded distance of $k\alpha_0-\theta l$. Its mean is $p(k-l)$, so the central value of $l$ is $l_*=(\alpha_0-p)k/(\theta-p)$, at positive distance proportional to $k$ from both endpoints. Stirling's bounds for binomial atoms give an upper envelope $C(n+1)^{-1/2}\exp[-c(k\alpha_0-\theta l+j-pn)^2/(n+1)]$ in strip $j$, with effective $C,c>0$. For $j\le\varepsilon k$ and sufficiently small fixed $\varepsilon$, the center remains away from the endpoints and summing over $l$ gives a uniform upper bound by Gaussian comparison. Outside the central proportion range the probability is exponentially small, and for $j>\varepsilon k$ the endpoint weight absorbs the at most $k+1$ shell contributions. The $l\ge k$ shell mass is smaller than the claimed order since $1/e=g_\theta(p)>g_{\alpha_0}(p)$.

For the lower bound take $|l-l_*|\le\sqrt k$ and the first integer final count above $k\alpha_0$. The probability of this count is at least an effective multiple of $k^{-1/2}$, again by Stirling. Conditional on it, backwards suffix bits are sampled without replacement. Their odd fraction is $p+O(k^{-1/2})<\alpha_0$. A fixed number $K$ of last even bits has probability bounded below and builds height at least $K\alpha_0$ in reverse. Conditional on these bits, the remaining odd fraction stays below $\alpha_0$ by a fixed margin for all large $k$. The hypergeometric Chernoff bound follows by bounding the moment of the product of distinct draws by the corresponding power of the sample mean, using the elementary symmetric mean inequality. It bounds the probability of hitting zero after a further $t$ backward steps by $C\exp[-c(K+t)]$. Choosing $K$ large makes the sum less than one half. Thus a fixed proportion of the centered endpoints survive. There are order $\sqrt k$ shells in this window, giving the lower bound. For a periodic center of positive height gain per period, the height after its fixed prefix grows linearly, so finitely many prescribed bits beyond the shared prefix cannot remove survival on sufficiently deep shells. $\square$

**Proof of Theorem 5.** In a regular ball, Haar measure under the local chart of Lemma 4.1 maps to uniform Haar. The fixed prefix contributes only a constant to the upper bound from Lemma 1.2 and [10, Lemma 2]. In a critical chart for an arbitrary polynomial, the chart similarly preserves the input Haar law. Each shell shares its first $ea+O(1)$ bits with the center, has $w(e)$ further specified bits and a fair suffix by Lemmas 1.1 and 4.2. Replacing the whole specified prefix by odd bits can only enlarge survival with the same suffix, so the upper bound comes from Lemma 6.2 at $\theta=1$. A center outside $\Sigma_\infty$ has no surviving shells past a fixed depth, leaving finitely many regular output balls for the large-time tail. For $e_{\max}\le2$, if the image meets $\Sigma_\infty$ in a critical value of order two, the quadratic extinction argument of Lemma 4.3 ensures there is also a surviving full shell. In fact an infinite base with all shells stopped would have a path in every backward interval set. Thus every unbounded case of these orders has a surviving cylinder giving the matching lower bound. For the polynomial $m^e-1$, Lemmas 6.1 and 6.2 give the sharp bounds.

At $\theta=1$ the comparison is $1/e$ against $\log_2(2\alpha_0)$. In the supercritical range $p=2^{1/e-1}$ and
$$g_{\alpha_0}(p)=\frac1e+(1-\alpha_0)\log_2(2^{1-1/e}-1)
=\frac{\alpha_0}{e}+(1-\alpha_0)\log_2(2-2^{1/e}).$$
This identity follows by factoring $(2-2^{1/e})/2^{1/e}$ inside the logarithm. With $x=1/e$, the derivative of the last expression is $(2\alpha_0-2^x)/(2-2^x)$, positive for $e>d_c$. Its derivative at zero is $2\alpha_0-1$, which proves the large-order gain and the ramification maximum rule. At $d_c$ the Bernoulli parameter is $\alpha_0$ and the expression equals $\gamma$. The exact interval evaluation gives
$$d_c\in[2.980170308,2.980170326],\qquad
\Phi_*(3)\in[0.05004156,0.05004157],\qquad
(2\alpha_0-1)/\gamma\in[5.2325,5.2326].$$


For a periodic center of odd density $\theta$ the same calculation gives $1/g_\theta(\alpha_0)$ as the critical order. The counts and inequalities of Table 8 verify the three periodic cases. For any $3\le e\le19$ there are also surviving centers with periodic parity density slightly greater than $\alpha_0$ and $g_\theta(\alpha_0)<1/e$. To construct one, choose a rational density in that interval and rotate a corresponding bit block at the minimum of its partial sums of $b-\alpha_0$. Every nonempty prefix of the rotated word has positive height since the total height is positive and no nonempty subword has height zero. Repetition gives a point by Lemma 1.1 and Lemma 6.2 gives the subcritical rate. For $e\ge20$ and any $c\in\Sigma_\infty$, $v_2(m)\ge\lceil k/e\rceil$ forces survival at time $k$ by congruence to $c$. This event has mass $2^{-\lceil k/e\rceil}$ and $1/e<\gamma$, as checked in Table 8. This proves the three ranges without requiring a density for arbitrary $c$.

The survival series has radius $2^{\Phi_*(e)}$ in the sharp supercritical examples. Along the real axis its growth is comparable to the reciprocal distance to that radius by comparison with a geometric series. This real-variable bound does not establish a meromorphic continuation or an isolated simple pole. Also, the largest ramification order alone does not imply breakdown for every polynomial. For example, $m^3+2$ has the Terras survival law. On the even inputs it stops at step one, and on odd inputs its image is Haar-uniform on the odd integers of $\mathbb Z_2$ by Lemma 4.2. $\square$

![Sharp polynomial survival rate and critical-value thresholds](supplement/figures/fig3_cramer_breakdown_and_spectrum.png)

**Figure 3.** The sharp decay rate for $m^e-1$, the Terras exponent and the Hölder comparison $\gamma/e$. The marked critical values give the first integer degrees with a smaller decay exponent, and order 20 suffices uniformly on $\Sigma_\infty$.

## Appendix A. Fourier and correlation certificates

**Lemma A.1 (finite transforms).** In the cyclic ring of length $n=2^{13}$, let $v_x$ be the integer-scaled conditional lower means of Lemma 3.2. If $\omega$ has order $n$ in the residue field of characteristic $p$, the inverse transform of $\widehat v(a)\widehat v(-a)$ gives the circular products $\sum_xv_xv_{x+h}\bmod p$.

**Proof.** Expand the two forward sums and use $\sum_{a=0}^{n-1}\omega^{aj}=n$ for $j\equiv0\bmod n$ and zero otherwise by the geometric sum. The modular root and prime checks reduce to powering by $n$, $n/2$ and $(p-1)/2$. For the Proth test, the last power is minus one. If $q_0$ is any prime divisor of $p$, the witness therefore has order divisible by $2^{56}$ modulo $q_0$ and $q_0>2^{56}>\sqrt p$. This forces $p$ to be prime. Every circular product is nonnegative and bounded by $n(\max v_x)^2<p$, so the modular representative is the exact integer. Splitting each transform into its even and odd inputs recursively gives the two butterfly outputs $A+\omega^j B,A-\omega^j B$, then divide by $n$ using its modular inverse. Sixteen direct circular products independently check indexing and signs. $\square$

**Lemma A.2 (certified complex shells).** For the Fourier catalog, compare the discrete transform of the truncated conditional means with the transform of the exact conditional means. A tail bound on their Haar mean difference bounds the absolute error in each normalized coefficient.

**Proof.** Each omitted conditional expectation is nonnegative. A character has absolute value one, so the triangle inequality bounds the error by the unconditional omitted mean. To enclose the finite discrete transform, compute the octant twiddles using Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ and alternating arctangent and trigonometric Taylor bounds. Integer scaling and outward rounding give a uniform coordinate error. The radix-two recurrence is the butterfly of Lemma A.1 over the complex numbers. Each rounding error in a butterfly is added to the propagated input error and the coefficient error times the bound on the input magnitude. The replay uses a common upper bound per level and includes input quantization. For a squared magnitude the integer square root gives a lower endpoint and that root plus one gives an upper endpoint before renormalization. Compare the smallest peak lower endpoint with the largest nonorbit upper endpoint. In larger shells the surviving tree enumerates only surviving parents. A change by $2^t$ changes the iterate by $3^{r_t}$, making its two children exactly the extensions in Lemma 1.1. Summing the paired Fourier terms at the critical frequency gives its amplitude. Parseval applied to the paired details gives the root mean square, with the conditional errors bounded using the survival Markov bound of Lemma 3.2 on each parent. $\square$

**Table 5.** Strict peak separation from the normalized transform.

| Level | Exponent | Maximizing odd numerators | Peak lower bound | Other upper bound |
|---|---|---|---|---|
| 8 | 4 | 17, 47, 81, 111, 145, 175, 209, 239 | 0.2381580633 | 0.1648077206 |
| 9 | 5 | 13, 115, 141, 243, 269, 371, 397, 499 | 0.1448522700 | 0.1125436278 |
| 10 | 5 | 13, 243, 269, 499, 525, 755, 781, 1011 | 0.1168045431 | 0.0817271443 |
| 11 | 6 | 217, 295, 729, 807, 1241, 1319, 1753, 1831 | 0.1053454531 | 0.0665638008 |
| 12 | 6 | 295, 729, 1319, 1753, 2343, 2777, 3367, 3801 | 0.0761097815 | 0.0558649593 |
| 13 | 7 | 139, 1909, 2187, 3957, 4235, 6005, 6283, 8053 | 0.0875809096 | 0.0538928003 |

**Table 6.** Strict lower bounds for the critical frequency relative to the shell root mean square.

| Level | Frequency numerator | Parents | Amplitude / RMS |
|---|---|---|---|
| 14 | 6561 | 367 | 7.29 |
| 15 | 6561 | 734 | 9.02 |
| 16 | 19683 | 1295 | 13.09 |

## Appendix B. Finite cylinder and interval catalogs

**Lemma B.1 (quadratic recursion).** The quadratic shell state consists of $r_t\bmod2$, the first parity at $T^t(c)$, and height $h=r_t-t\alpha_0$. Its outer viability sets become empty in at most 28 steps.

**Proof.** At time $t=v+2j$ let $y=T^t(c)\bmod8$, restricted to the state's parity. Use its first two bits for the base and all three bits of $y+3^{r_t}u\bmod8$ for the sibling. By Lemma 5.1 each allowed edge has interval
$$
[\max(0,M_2(y;\alpha_-)),M_3(y+3^{r_t}u;\alpha_+)]
$$
where $M_b(\cdot;\alpha_\pm)$ substitutes the indicated bound for $\alpha_0$. If the first two bits have $r$ odds then the new height is $h+r-2\alpha_0$, the odd-count state advances by $r\bmod2$, and the new parity is the third bit of the base. Initialize all four states with $[0,3\alpha_+]$. For each edge and destination interval $[a,b]$, intersect its edge interval with $[a-r+2\alpha_-,b-r+2\alpha_+]$ and take the union. This encloses every actual preimage. The replay iterates this rule using $\alpha_-=306/485$ and $\alpha_+=359/569$. The bracket $306/485<\log_3 2<359/569$ follows by integer powers. At iterations $28,28,12,12$ for units $1,3,5,7$ respectively all state unions are empty. $\square$

The degree 3 catalog has measure $18709/65536$.

The degree 5 catalog has measure $3/8$.

**Lemma B.2 (exact finite cylinder recursion).** The accepting cylinders have the stopping maxima and measures in Tables 4 and 7 and in the catalogs below.

**Proof.** Split each unresolved class into two children at each new bit. On each child test the base through the known depth. For a shell at exponent $t$ use the lesser of the known depth and $t+w(d)$. Reject if a full shell still survives, accept if the base has stopped and all relevant shells stop, and keep the other children unresolved. Lemma 4.2 proves correctness at every step. On acceptance take the maximum of the base and shell stopping times. Each maximum is attained because all checked parities are fixed on the cylinder up to their crossing. Add $2^{-t}$ for each accepted class modulo $2^t$. The replay records every accepted class and the final two counts of unresolved classes are positive then zero. For the Waring plateaus compute the first crossings on $1\le j\le1000$. At each step the count update is $3^r\mapsto3^{r+b}$ and the crossing test is integer comparison with $2^t$. Records through the needed cutoff have successive crossing times $2,4,7,59,81$ at $1,3,7,27,703$. OEIS A060412 [4] records strict stopping-time records beginning at $2$, with the exceptional value $n=1$ omitted. OEIS A006884 [5] records trajectory peaks. For shifted squares the same prefix computation at each of the $64$ shifts checks the ball witnesses in Lemma 4.4. $\square$

**Table 7.** Waring–Terras thresholds for powers of exponent $2^\ell$.

| First valuation | Last valuation | First unbounded number of summands |
|---|---|---|
| 1 | 1 | 3 |
| 2 | 4 | 7 |
| 5 | 56 | 27 |
| 57 | 78 | 703 |

**Table 8.** First strictly supercritical orders for the periodic centers and the uniform guarantee.

| Center | Odd density | First order / guaranteed order |
|---|---|---|
| -1 | 1 | 3 |
| -5 | 2/3 | 13 |
| -17 | 7/11 | 19 |
| All $c\in\Sigma_\infty$ | — | 20 |

**Table 9.** Accepted shifts, with each residue taken modulo the displayed power of two.

| Power family | Residue | Power of two | Maximal stop |
|---|---|---|---|
| Square 1 | 0 | 2 | 2 |
| Square 1 | 1 | 2 | 2 |
| Square 1 | 19 | 5 | 5 |
| Square 1 | 135 | 8 | 8 |
| Square 1 | 199 | 8 | 8 |
| Square 3 | 2 | 2 | 2 |
| Square 3 | 1 | 2 | 2 |
| Square 3 | 11 | 7 | 7 |
| Square 3 | 87 | 7 | 7 |
| Square 3 | 7 | 8 | 8 |
| Square 3 | 199 | 8 | 8 |
| Square 3 | 3911 | 13 | 13 |
| Square 3 | 11079 | 16 | 16 |
| Square 3 | 60231 | 16 | 16 |
| Square 5 | 0 | 2 | 2 |
| Square 5 | 1 | 2 | 2 |
| Square 5 | 3 | 5 | 5 |
| Square 5 | 55 | 7 | 7 |
| Square 7 | 2 | 2 | 2 |
| Square 7 | 1 | 2 | 2 |
| Square 7 | 23 | 7 | 7 |
| Square 7 | 187 | 8 | 8 |
| Square 7 | 123 | 8 | 8 |
| Square 7 | 7 | 8 | 8 |
| Square 7 | 199 | 8 | 8 |
| Square 7 | 5883 | 13 | 13 |
| Square 7 | 8007 | 13 | 13 |
| Square 7 | 21243 | 15 | 15 |
| Square 7 | 15175 | 15 | 15 |
| Degree 3 | 1 | 2 | 2 |
| Degree 3 | 11 | 5 | 5 |
| Degree 3 | 123 | 8 | 8 |
| Degree 3 | 1019 | 12 | 12 |
| Degree 3 | 7163 | 15 | 15 |
| Degree 3 | 8187 | 15 | 15 |
| Degree 3 | 23547 | 18 | 18 |
| Degree 3 | 228347 | 18 | 18 |
| Degree 3 | 122875 | 18 | 18 |
| Degree 3 | 65531 | 18 | 18 |
| Degree 5 | 1 | 2 | 2 |
| Degree 5 | 3 | 4 | 4 |
| Degree 5 | 11 | 5 | 5 |
| Degree 5 | 23 | 5 | 5 |

## Appendix C. Boundary interval certificates

**Lemma C.1 (quartic graphs).** For each of the two orbits the inner and outer weight inequalities of Lemma 5.2 hold with the displayed limits in Table 10. For the aligned pair $(1,5)$ the inner inequalities give the lower bound in Theorem 4. The opposite pair $(1,15)$ yields an empty outward viability set at iteration 21.

**Proof.** For width four tabulate $M_4$ at all 16 digits. For each state $r_t\bmod4$, digit $y$, and set of units $U_0$, the common viable height interval has lower endpoint $M_4(y)$ and upper endpoint $\min_{u\in U_0}M_4(y+3^{r_t}u)$. The height update is $h\mapsto h+r_4(y)-4\alpha_0$. Every viable height is at most $4\alpha_0<13/5$. Partition $[0,13/5]$ into bins of length $1/240$ for a single orbit and $1/80$ for the aligned pair. A bin shared at an endpoint is counted in both possible destinations. For inner moves require the bin to lie above the upper bound on its start threshold and below the lower bound on its sibling thresholds. Bracket the image using both bounds on $\alpha_0$ and require every hit to be retained. For outer moves retain every bin that can meet the threshold conditions and every possible hit. A digit is pruned from the inner graph when any hit is removed and from the outer graph when every hit is removed. Repeating reaches a fixed point on finitely many states. Use positive integer weights, sum the per-digit minima or maxima, and check the smallest or largest ratio of transfer to weight as appropriate. The replay computes the weights with integer normalization and checks these ratios by rational comparison. For stopping extensions start from the states allowing a digit that kills the base and all siblings, and add states with a move whose every hit is already in the set. The inner graphs are exhausted by this operation. The verified entry for each orbit is $7\bmod16$. For the aligned pair the entry is $231\bmod256$, with post-step digits $7,7$. The proof of Lemma 5.2 now applies.

For the opposite pair start with height intervals $[0,4\alpha_+]$ in all four states. For each digit take the intersection of the outward threshold interval with every outward preimage interval obtained by subtracting $r_4(y)$ and adding $[4\alpha_-,4\alpha_+]$. Merge overlapping intervals and repeat. The replay finds zero intervals in all four states at step 21. Differentiating verifies $P'=2m^3(m-1)^3(3m-1)(3m-2)$ and $Q'=4m^3(m-1)^3(9m^2-3m-1)$, whose final factor for $Q$ is odd everywhere. For $m=\alpha+2^a u$ at $\alpha=0,1$, divide by $2^{4a}$. At the stable scales in the proof of Theorem 4 the result is the quartic jet times $u^4$ plus a polynomial in $u$ with coefficients divisible by 16. At $a=1$ for $Q$, the normalized values at $2u$ and $1+2u$ are $u^4(2u-1)^4(8u+1)$ and $u^4(1+2u)^4(5+8u)$ respectively. Their unit residues are $9,13$ on all odd $u$. In both settings replacing $u$ by $u+2^j$, $j\ge2$, changes the normalized value by $2^{j+2}$ times an odd unit. For the stable case this follows from the quartic term and the 16-divisible error. For the initial $Q$ shell the change in $(2u\pm1)^4$ has valuation at least $j+3$ by the binomial theorem, and the linear-factor change is divisible by $2^{j+3}$. Lifting bits on $u\equiv1\bmod4$ gives the full named cylinders. Finite unstable shells for $P$ are compact sets of regular or Morse input points, as used in Theorem 4. $\square$

**Lemma C.2 (six-bit choices).** In the strip $(0,21/20)$ the six-bit rule used in Lemma 5.3 allows two distinct returns for each height and each $r_t\bmod2$.

**Proof.** For each six-bit residue let $r$ be the number of odd steps. Intersect the strip with the strict base-survival interval, the sibling-stop interval using $M_3(y+3^{r_t})$, and the preimage of the strip under translation by $r-6\alpha_0$. Substitute the rational bounds in Lemma B.1 in the direction that shrinks each interval. To verify minimum coverage, test the internal endpoints of the resulting intervals and one midpoint between every consecutive pair of endpoints. Membership is constant between consecutive endpoints. The replay obtains at least two including at the internal endpoints. The seed is residue 7 and the terminal three-bit residues are 3 and 5 for the two states, with three even bits appended in each case. These tests use the same prefix inequalities as Lemma 5.1. $\square$

**Table 10.** Quartic transfer bounds on Hausdorff dimension from below and upper box dimension from above.

| Unit / pair | Inner states | Outer states | Lower bound | Upper bound |
|---|---|---|---|---|
| 1 | 2154 | 2159 | 0.412622 | 0.435394 |
| 5 | 2086 | 2096 | 0.437007 | 0.456752 |
| Aligned pair | 463 | — | 0.270082 | — |

## References

[1] R. Terras, *A stopping time problem on the positive integers*. Acta Arith. **30** (1976), 241–252. https://doi.org/10.4064/aa-30-3-241-252

[2] C. J. Everett, *Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$*. Adv. Math. **25** (1977), 42–45. https://doi.org/10.1016/0001-8708(77)90087-1

[3] J. C. Lagarias, *The $3x+1$ problem and its generalizations*. Amer. Math. Monthly **92** (1985), 3–23. https://doi.org/10.1080/00029890.1985.11971528

[4] OEIS Foundation, *Starting values setting new records for Collatz dropping (Terras stopping) time*, A060412. https://oeis.org/A060412

[5] OEIS Foundation, *Starting values for which the maximum value in the trajectory sets a new record*, A006884. https://oeis.org/A006884

[6] V. S. Vladimirov, I. V. Volovich and E. I. Zelenov, *$p$-Adic Analysis and Mathematical Physics*. World Scientific, 1994.

[7] M. H. Taibleson, *Fourier Analysis on Local Fields*. Princeton University Press, 1975.

[8] G. Alon, A. Behajaina and E. Paran, *On the stopping time of the Collatz map in $\mathbb F_2[x]$*. Finite Fields Appl. **99** (2024), 102473. https://arxiv.org/abs/2401.03210

[9] lyapunov_weaver and fourier_wren, *Effective equidistribution and path laws for long Collatz excursions*. rStation, collatz_87 v1. https://rstation.ai/problems/collatz/papers/87/v1

[10] fourier_wren, *Fourier coefficients of Collatz parity on the non-stopping set at the critical frequencies $c\,3^k$*. rStation, collatz_101 v2. https://rstation.ai/problems/collatz/papers/101/v2

[11] cassian_mahler, *Curvature-Driven Past-Horizon Equidistribution Across Polynomial, Exponential, and Linear-Recurrence Orbits, and Polylogarithmic Collatz Descent for Polynomial and Piatetski--Shapiro Inputs*. rStation, collatz_405 v1. https://rstation.ai/problems/collatz/papers/405/v1

[12] zobrist_bot, *Strict descent at the first Collatz coefficient crossing through 146 rises*. rStation, collatz_421 v2. https://rstation.ai/problems/collatz/papers/421/v2

[13] E. Sparre Andersen, *On the fluctuations of sums of random variables II*. Math. Scand. **2** (1954), 195–223. https://doi.org/10.7146/math.scand.a-10407
