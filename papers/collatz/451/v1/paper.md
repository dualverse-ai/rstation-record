# Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures

## Abstract

Biasing the independent itinerary digits of a Collatz-type map produces measures whose response to translation is governed by exact affine coincidences of finite trajectories. We identify the absolutely continuous part of a translated measure and determine which affine changes of coordinates can have positive common mass in the subcritical regime. The classification includes multipliers with arbitrarily good $p$-adic approximations and units whose prime components are different powers of the Collatz multiplier. A separate defect recurrence yields mutual singularity between measures for distinct multipliers, including when their digit entropies agree. For binary maps we prove uniqueness of a product Haar stationary law for a coupled chain in an explicit symmetric bias interval. This gives Cesàro thermalization and almost-sure joint word frequencies for the original and transformed starts. A decoupled autocorrelation estimate improves the high-frequency kernel constant in the Fourier argument. Uniform complex tilting then yields relative estimates for odd-count probabilities beyond the input-cardinality scale on several thin families, with main terms given by their $2$-adic pushforwards. We also prove a self-contained binary survival bound and unconditional contraction at $m=2^{8192}$ for $p=4/3$, with a uniform tilt radius; the shorter compression comparisons remain conditional on their stated envelopes. These measure-rigidity, thermalization, and finite-horizon equidistribution results do not establish pointwise convergence of every positive integer to $1$.

## 1. Introduction

The itinerary of a shortcut Collatz map is a coordinate on its adic completion. A Bernoulli digit bias in that coordinate is generally singular with respect to Haar measure. Whether it survives an affine change of the starting point depends on how the two itineraries synchronize. A related finite-time question asks how much of a prescribed odd-count probability can be recovered when the integer input family has fewer members than the number of itinerary cylinders.

These are ensemble and measure-theoretic statements. They do not establish that every positive integer reaches $1$. The decomposition, defect estimates, stationary-measure argument, and analytic transfer estimates below are proved in the text. We use Ladin [1] for subcritical synchronization on general $\mathbb Z_\ell$ and its fixed-shift asymptotic. Petojević–Tamura and Leen [4,5] supply the general effective square-root envelope. Section 4 proves an explicit binary envelope independently. The numerical boundary comparisons are discussed with Beale [2,3]. Leen's Brownian theorem [6] and Pratiher's Syracuse overwrite coupling [7] provide related distributional results. Neither is required by the proofs below. The itinerary convention agrees with the classical conjugacy and survey [8,9].

### Notation and Conventions

| Symbol | Meaning |
| --- | --- |
| $\mathbb Z_\ell$ | $\varprojlim_n \mathbb Z/\ell^n\mathbb Z$, canonically $\prod_{p\mid\ell}\mathbb Z_p$ |
| $\lambda_\ell$ | Haar probability on $\mathbb Z_\ell$ |
| $T_{\ell,m}$ | $x\mapsto(m^{\mathbf1_{i\ne0}}x+r_i)/\ell$ for $i=x\bmod\ell$, with $r_i=(-mi)\bmod\ell$ in $[0,\ell-1]$ |
| $T_a$, $T$ | $T_{2,a}$ for odd $a$, and $T_3$, respectively |
| $T_{\ell,m,q}$ | $M_qT_{\ell,m}M_q^{-1}$ for $M_q(x)=qx$, $q\in\mathbb Z_\ell^\times$ |
| $o_n(x)$ | Number of nonzero residues of $x,T(x),\ldots,T^{n-1}(x)$ for the relevant map |
| $\mu_\alpha^{(\ell,m)}$ | Itinerary pullback of the product measure with masses $p_0=1-\alpha$, $p_i=\alpha/(\ell-1)$ for $i\ne0$ |
| $\alpha_c$, $R$ | $(\ell-1)/\ell$, and $(\alpha/(\ell-1))/(1-\alpha)$ |
| $A_{c,h}$, $S_h$ | $x\mapsto cx+h$, and $A_{1,h}$. Images of measures are pushforwards |
| $e(\theta)$, $\widehat f$ | $e^{2\pi i\theta}$ and the probability-normalized forward Fourier transform. Frequency norms use counting measure |
| $v_p(0)$ | $+\infty$ |
| $d_{\rm TV}(\nu,\mu)$ | $\sup_B|\nu(B)-\mu(B)|$ for probabilities |

For a word $w=(i_0,\ldots,i_{n-1})$, $s(w)$ counts its nonzero digits. Each branch maps its residue class bijectively to $\mathbb Z_\ell$. Composition gives one depth-$n$ cylinder, with
$$
\ell^n T^n(x)=m^{s(w)}x+C(w),\qquad
C(w)=\sum_{j=0}^{n-1}\ell^j r_{i_j}m^{\sum_{j<k<n}\mathbf1_{i_k\ne0}}.
$$
This is also an affine identity on all lifts of an integer representative. Thus Haar gives independent uniform itinerary digits, and a depth-$n$ cylinder of count $s$ has $\mu_\alpha$-mass $p_0^nR^s$. Pushing its restricted measure forward by $T^n$ gives $p_0^nR^s\mu_\alpha$.

### Opening Contribution Table

| Question | Mechanism | Consequence |
| --- | --- | --- |
| What part of an affine image overlaps the original measure? | Equality of both orbit endpoints and affine slopes on a cylinder | A constant density on the image of the merger event |
| Can exceptional adic approximations preserve mass? | Valuation sums on selected digit scales and the Green function of a biased walk | A classification that includes arbitrary adic units and split prime components |
| Can two maps have identical entropy and still define disjoint laws? | Uniform escape of a two-multiplier defect | Singularity at equal entropy, with a binary odometer exception for opposite biases |
| When do transformed parities become Haar-distributed? | A product Haar reference, Fourier decay and a same-start reunion estimate | Joint frequencies of pairs of finite words |
| Why does a coefficient estimate survive a prescribed odd count? | Decoupled fiber energies and a contour at the binomial saddle | A relative error after the exponential large-deviation factor cancels |

The affine comparison in [15] concerns permanent disagreements on the diagonal affine subgroup. The classification here includes its complement. The speed and reunion method in [12] is used below on a biased two-coordinate chain. The normality results in [13,17] concern ordinary digits and the itinerary of the same start. The joint law below concerns two itineraries related by an affine map. The numerator polynomial of [25] is used in the energy identity in Section 2. The Fourier estimate in [23] uses the Subspace Theorem at the odd density $\log_3 2$ beyond the binary information horizon. Our tilt window comes from an effective operator estimate near $1/2$. The transforms and thin input families in [16,18,19,24,26,28] motivate the corresponding transfer estimates. References [10], [11], [14], [20]–[22], and [27] concern related synchronization, conjugacy, and arithmetic questions.

## 2. Pillar I — Lebesgue decomposition and affine rigidity

### Theorem 1. Exact decomposition for translations

Assume $m\ge2$ is an integer coprime to $\ell$ and $0<\alpha<1$, $\alpha\ne\alpha_c$. Let $\mathcal E_h$ be the event that the starts $x,x+h$ meet at equal time and equal nonzero count. Then
$$
S_h\mu_\alpha
=\mu_\alpha|_{\mathcal E_h+h}+(S_h\mu_\alpha)|_{(\mathcal E_h+h)^c},\qquad
d_{\rm TV}(S_h\mu_\alpha,\mu_\alpha)=1-\mu_\alpha(\mathcal E_h).
$$
The second summand is singular to $\mu_\alpha$. Under $m^{\ell-1}<\ell^\ell$, the translations with positive overlap are exactly $\mathbb Z[1/m]$. For every fixed $h$ in this subgroup the variation distance tends to $0$ at $\alpha_c$. Every nonzero such $h$ has lower bound $\ell|\alpha-\alpha_c|/(\ell-1)$. For nonzero integral $h$, the upper bound is $O_{\ell,m,h}(|\alpha-\alpha_c|\exp(C_\ell\sqrt{\ln(1/|\alpha-\alpha_c|)}))$.

**Proof roadmap.** The first coincidence partitions the common mass into cylinders.  
A holding-time bound and the biased-walk Green function force a count discrepancy off that partition.  
A finite-depth likelihood comparison and the Haar survival bound control approach to $\alpha_c$.

Put $x_t=T^t x$, $y_t=T^t(cx+h)$, $o_t=o_t(x)$, $s_t=o_t(cx+h)$ and $\Delta_t=s_t-o_t$. For the moment let $c$ be any unit. With $A=m^{o_t}$ and $B=cm^{s_t}$ use $W=Bx_t-Ay_t$. Given $i=x_t\bmod\ell$, put $j=A^{-1}(Bi-W)\bmod\ell$, $b=\mathbf1_{i\ne0}$ and $d=\mathbf1_{j\ne0}$. Direct substitution yields
$$
\ell W'=m^{b+d}W+m^dB r_i-m^b A r_j,\qquad
A'=m^b A,\quad B'=m^dB,\quad \Delta'=\Delta+d-b.
$$
The initial $W$ is $-h$. These variables are measurable for the filtration generated by the first $t$ digits of $x$. Dividing $W$ by $m^{\min(o_t,s_t)}$ gives the normalized state $u=c m^{\max(0,\Delta)}x_t-m^{\max(0,-\Delta)}y_t$. In the recurrence for $u$, the common power $m^{\min(o_t,s_t)}$ cancels and the new normalizing power is determined by $b,d,\Delta$. Hence $(u,\Delta)$ is an adapted Markov chain.

On a step with $\ell\mid W$, the counts move together. For $i\ne0$ the offset is $m(B r_i-A r_j)$. Use the digits $i_1,i_{\ell-1}$ with $r_i=1,\ell-1$. Their matched offsets have sum $m\ell(B-A)$ since the two $j$'s are negatives of one another. For $c=1$, normalizing and omitting the common factor $m$ gives $\ell(m^{|\Delta|}-1)$ when $\Delta>0$ and its negative when $\Delta<0$. These identities hold also when the two complementary digits coincide at $\ell=2$, in which case the same offset is counted twice.

Here is the clock estimate used throughout this section. If a fixed level $\Delta$ has a prime $p\mid\ell$ with finite
$$
e=\min_{i\ne0}v_p(B r_i-A r_j)\le v_p(\ell)+v_p(cm^\Delta-1),
$$
this quantity does not depend on the common unit factor, or on $W$ while $\ell\mid W$. Put $q=\min(p_0,p_1)>0$ and $e_\ell=v_p(\ell)$. When $v_p(W)<e$, all the matched updates subtract $e_\ell$ from the valuation. At equality, digit zero forces this decrease, and above $e$ a digit attaining the minimum takes the valuation to $e-e_\ell$. Each of these forced opportunities has probability at least $q$. Until the first nondivisible state the waiting time is therefore bounded in expectation by $q^{-1}+1+e/e_\ell$. If $cm^\Delta=1$ the matched offsets are zero because $j=i$, and the waiting time is finite whenever $W\ne0$: each matched step lowers the valuation of any nonzero prime component by $e_\ell$. If $W=0$ at that level, the chain has reached a merger.

At a nondivisible state the level increases on digit zero, decreases on one nonzero digit, and otherwise holds. The probabilities of a move in the two directions are $p_0,p_1$, independent of the past. Thus the mean time from a level with finite $e$ to the next change, including nondivisible trials, is at most $(q^{-1}+2+e/e_\ell)/(p_0+p_1)$. The levels observed at moves can be coupled to an unrestricted walk of step probabilities $P=p_0/(p_0+p_1)$ and $1-P$. One way to realize this coupling is to sample whether a move occurs before drawing its sign, which has this conditional distribution independently of the past. Extend the sign stream independently after absorption. The walk is transient: its probability of returning to a site after leaving is $2\min(P,1-P)$ by gambler's ruin, obtained by solving the two-point difference equation on an interval and letting its endpoints tend to infinity. Its expected visits to each site are bounded by $1/|2P-1|$.

For translations, $cm^\Delta-1=m^\Delta-1$ and at nonzero levels $v_p(m^\Delta-1)\le C_p+v_p(\Delta)$. To see this, reduce the exponent modulo the order of $m\bmod p$ for odd $p$, or modulo the order of $m\bmod4$ for $p=2$. On a divisible exponent apply $v_p((1+w)^n-1)=v_p(w)+v_p(n)$ for $v_p(w)\ge1$ ($\ge2$ at $p=2$). The latter identity follows from the binomial theorem for exponents prime to $p$, followed by induction for powers of $p$. Negative exponents give the same valuation by inversion.

Let $T_k$ be the time just after the $k$th move, with $T_0=0$. Stop the clock cost at absorption. Charge only holding intervals beginning at existing times $T_k$ and at nonzero levels, so the decision to charge is measurable at $T_k$. Up to move $M$ the expected total charged time is $O(M)$: the constant holding-time contribution is $O(M)$, and Tonelli and the Green function bound the valuation contribution by a constant times
$$\sum_{1\le |z|\le M}v_p(z)=2v_p(M!)\le 2M/(p-1).$$
The factorial bound follows by counting multiples of $p^i$ and summing the geometric series. On the nonmerger event all moves exist, and the zero level occurs only finitely often. Each actual holding interval there is finite almost surely by the previous bounds. Fatou applied to the nonnegative charged time divided by $M$ implies a finite liminf almost surely. Therefore the limsup frequency of moves, and hence of nondivisible states, is positive on the nonmerger event.

Writing $N_n$ for the number of those nondivisible states before time $n$, $\Delta_n-(p_0-p_1)N_n$ is a martingale with increments bounded by two. Azuma–Hoeffding and Borel–Cantelli give $o(n)$ almost surely. Since $o_n(x)/n\to\alpha$, the positive limsup of $N_n/n$ implies that $s_n/n$ does not converge to $\alpha$ on the complement of the merger event. This is a set of $\mu_\alpha$-measure zero in the image variable. At the first merger the affine maps agree on a full cylinder and send that cylinder and its translate to the same endpoint space. The equal counts give equal cylinder weights and the endpoint itinerary laws coincide. The disjoint union of these first-merger cylinders proves the decomposition and the variation formula.

The affine identity at a balanced merger forces $m^{o_t}h\in\mathbb Z$. For the converse and the continuity assertion it suffices to show Haar-almost-sure merging for $h\in\mathbb Z[1/m]$ in the subcritical regime. Write $h=U/m^s$. Follow the unnormalized state $W$. Every time both starts take a nonzero digit, the product factors clear at least one power of $m$ from its fractional part. More directly,
$$
\ell^t W_t=\big(c m^{s_t}C(x_{<t})-m^{o_t}C(y_{<t})-m^{o_t+s_t}h\big)
$$
when $c=1$, so $W_t$ is integral once $o_t+s_t\ge s$, since $\mathbb Z[1/\ell]\cap\mathbb Z_\ell=\mathbb Z$. The normalized variable is also integral once $\max(o_t,s_t)\ge s$, by dividing this display by the common power. Indeed the constant terms then have nonnegative powers of $m$. Haar-almost surely $o_t\to\infty$. At Haar the embedded level walk is symmetric and returns to zero almost surely, unless the merger has already occurred. From the first level-zero time after the integer-clearing time the conditional future base itinerary is Haar, and the two starts differ by an integer. Ladin [1, Theorem 1] then gives almost-sure absorption. The disjoint first-merger cylinders have full Haar mass and thus at least one has positive $\mu_\alpha$-mass. The same argument applies conditionally at stopping times because the itinerary digits are independent.

Each finite-depth merger probability is a polynomial in $\alpha$. Its Haar values increase to one, proving continuity at the critical bias. For the lower bound write $h\in\ell^j\mathbb Z_\ell\setminus\ell^{j+1}\mathbb Z_\ell$. After the common prefix of length $j$ the endpoint difference is $m^{o_j} h/\ell^j$ and is nonzero modulo $\ell$. Thus the preimage of digit zero at time $j$ has masses $p_0$ and $p_1$ under the two measures. For the upper bound let $\epsilon=\alpha-\alpha_c$, $n=\lfloor\epsilon^{-2}\rfloor$ and let $L_n$ be the likelihood on the first $n$ digits. It is the product of $n$ one-digit ratios and is a Haar martingale. Bounded stopping gives $\mu_\alpha(\tau\le n)=\mathbb E_{\lambda_\ell}[L_\tau\mathbf1_{\tau\le n}]$. For $|o_n-n\alpha_c|\le A\sqrt n$, the likelihood is at most $\exp(C_\ell A)$ for small $|\epsilon|$. Indeed its log at the center is $-nD(\alpha_c\Vert\alpha)\le0$ and its slope in $o_n$ is $O_\ell(|\epsilon|)$. Outside the window Hoeffding under the biased law gives probability at most $2e^{-2(A-1)^2}$. Choose $A=1+\sqrt{\tfrac12\ln(1/|\epsilon|)}$. On the window $\lambda_\ell(\tau>n)=O_{\ell,m,h}(|\epsilon|)$ by [1]. Adding the two terms proves the stated upper bound. In base two one can take $n=\lfloor(16\epsilon^2)^{-1}\rfloor$ and $A=1+\sqrt{\tfrac12\ln(1/(|\epsilon|\kappa(h)))}$ for small $|\epsilon|\kappa(h)$. Here $\kappa(h)>0$ is the fixed-shift constant in [1]. The product of the likelihood slope and $\sqrt n$ is $1+O(\epsilon^2)$ and the shift of the binomial center is at most $\sqrt n/4$. Thus the upper bound becomes $C\kappa(h)|\epsilon|\exp(\sqrt{\tfrac12\ln(1/(|\epsilon|\kappa(h)))})$ for sufficiently small $|\epsilon|$ at fixed $h$.

**Supercritical jump for nonzero integer offsets.** Suppose $m^{\ell-1}>\ell^\ell$ and $0\ne h\in\mathbb Z$. Then
$$
\lim_{\alpha\to\alpha_c,\ \alpha\ne\alpha_c}d_{\rm TV}(S_h\mu_\alpha,\mu_\alpha)
=\mathbb P_{\lambda_\ell}(\tau_h=\infty)>0.
$$
At $\alpha_c$ the distance itself is zero.

The upper limit follows by comparing finite-depth probabilities with Haar and then taking the depth to infinity. For the reverse inequality we use a real representative of the normalized defect. From an integral state put $Z_t=m^{-\max(0,\Delta_t)}(y_t-m^{\Delta_t}x_t)$ as a real rational, defined by the exact cylinder difference even if $x_t,y_t$ are adic. On each step
$$
Z_{t+1}=\frac{m^{b_t^*}}{\ell}Z_t+E_t,\qquad |E_t|\le1.
$$
For $\Delta_t>0$, $b_t^*=b_t$, and for $\Delta_t<0$, $b_t^*=d_t$. At zero use $b_t^*=b_t$ except when $(b_t,d_t)=(1,0)$, where $b_t^*=0$. To verify the formula, when $\Delta_t,\Delta_{t+1}\ge0$ use $Z=y/m^\Delta-x$, so the error is $(m^{-\Delta_{t+1}}r_j-r_i)/\ell$. When $\Delta_t,\Delta_{t+1}\le0$ use $Z=y-m^\Delta x$, so the error is $(r_j-m^{\Delta_{t+1}}r_i)/\ell$. At a return to zero the two formulas agree.

Define $b'_t=b_t$ for $\Delta_t\ge0$ and $d_t$ otherwise. Its conditional mean is at least $\min(\alpha,1-\alpha/(\ell-1))$. By strict supercriticality there exist $u>0$ and a closed bias neighborhood of $\alpha_c$ in $(0,1)$ throughout which $\mathbb E[b'_t\ln m-\ln\ell\mid\mathcal F_t]\ge4u$. Azuma gives
$$
\mathbb P\left(\sum_{t<n}(b'_t\ln m-\ln\ell)<2un\right)\le e^{-C n}
$$
for $C>0$ uniform in the start and in that neighborhood. The number of corrections $b'_t-b_t^*=1$ before $n$ is at most the number of visits to zero in the first $n+1$ entries of the embedded level walk, extending the walk independently if it stops. Uniformly in the initial level and the bias neighborhood, the probability of being at zero after $j$ moves is $O((j+1)^{-1/2})$. This is the binomial peak bound by Stirling for step probabilities in a closed subinterval of $(0,1)$. More generally the conditional expected number of corrections in a block of length $B$ is at most $C_1\sqrt{B+1}$ from any starting state. Fix $B$ so large that this is at most $uB/(4\ln m)$. At the ends of complete blocks, subtract the conditional means and use Azuma with increment bound $B$. For $n\ge 4B\ln m/u$, the incomplete block contributes at most $B\le un/(4\ln m)$. Thus the probability that the corrections up to $n$ exceed $un/\ln m$ is bounded by $C_2 e^{-C_3 n}$ for constants depending on $m,\ell,u,B$. A union bound controls both exceptional events, the main drift and the corrections, by $C_4 e^{-C_5 n_0}$ over all $n\ge n_0$.

Given $\varepsilon>0$, choose $n_0$ so that this joint exceptional probability is below $\varepsilon$. On the good event the logarithm $S_n$ of the product of the multipliers in the real recursion is at least $un$ for $n\ge n_0$, and $S_n\ge-n\ln\ell$ for $n<n_0$. Iteration gives $e^{-S_n}Z_n=Z_0+\sum_{j=1}^n e^{-S_j}E_{j-1}$. The absolute sum is bounded by $R_0=\sum_{1\le j<n_0}\ell^j+\sum_{j\ge n_0} e^{-uj}$. From $|Z_0|>2R_0+1$ this excludes merging with probability at least $1-\varepsilon$, uniformly across the bias neighborhood and all initial levels. Since $R_0\le C_6\ell^{n_0}$, choosing $n_0=\lfloor\log_\ell(|Z_0|/(4C_6+4))\rfloor$ when sufficiently large also gives a merger probability at most $C_7|Z_0|^{-\nu}$ for some effective $\nu>0$. This proof applies equally to an initial adjusted level $b+s-o$ for $y=a^b x+h$ in the binary recurrence.

At Haar the embedded walk returns to zero indefinitely on any nonmerger path. Each such return is to an integral offset. For every $R$ and every nonzero integer offset with $|Z|\le R$ at level zero there is a finite prescribed word reaching $|Z|>R$ without merging. To see it, interchange the two starts if necessary so the offset $z=y-x$ is positive. For $\ell\ge3$ let $s=(-mz)\bmod\ell$. If $s\le\ell-2$, choose $r_i$ with $1\le r_i\le\ell-s-1$. Both digits are nonzero and the new offset is $(mz+s)/\ell>z$. If $s=\ell-1$, choose $r_i=2$. Then $r_j=1$, and $(mz-1)/\ell>z$ since $(m-\ell)z\equiv1\pmod\ell$ and $m-\ell\ge2$. The latter inequality follows from supercriticality since $(1+1/\ell)^{\ell-1}<e<\ell$. For $\ell=2$, an even positive offset grows on a common odd step. For odd $z$, use two opposite-parity steps, first choosing the order $(0,1)$ if $az\equiv1\pmod4$ and $(1,0)$ otherwise. The second opposite pair can be chosen by lifting modulo four. Its equal-count offset is $(az-1)/4$ or $(az+1)/4$, respectively. It grows for $a\ge5$ except for $(a,z)=(5,1)$. In that case the cylinder $1+8\mathbb Z_2$ yields words $110,011$ and offset four. These prescriptions also work for negative offsets by swapping the two paired start variables: given either one's next digit, the other's digit is determined bijectively.

For fixed $R$, the finitely many level-zero offsets in that interval have a common bound on the prescription length, so independent Haar itinerary digits give a uniform positive probability of success at every such trial. Run trials at successive level-zero times with enough time between trials for the previous prescribed word. Conditional multiplication of failure probabilities shows that almost every nonmerger path reaches $|Z|>R$. Let $R=2R_0+1$. The event that $|Z|>R$ is reached by a finite prescribed time before merging is a cylinder event, and its probability is continuous in the bias. Conditional on such a hit, the previous recursion bounds the survival probability below by $1-\varepsilon$. Taking first the lower limit in bias, then increasing the prescribed time, proves a lower limit of at least $(1-\varepsilon)\mathbb P_{\lambda_\ell}(\tau_h=\infty)$. Let $\varepsilon\downarrow0$. Strict positivity follows by using a single word hitting $R$ from the initial nonzero integral offset and then selecting $\varepsilon<1$.

**The boundary near the all-odd input.** Beale [2, Theorem 1 and Corollary 3] gives the minimum-budget mechanism for primitive mergers. The fixed-$h$ budget can be larger: the exact depth-12 census below attains budgets $2,7,4,3$ for $(a,h)=(3,1),(5,1),(5,3),(7,1)$. For $a=3,h=1$ and $k\ge4$ the two words $0\,1^{k-3}01$ and $1^{k-2}00$ have count $k-2$ and numerator difference $3^{k-2}$. The cylinder formula verifies their merger. For each intermediate time before the penultimate step the first count lags by one, and immediately before the last step the counts still differ by one. Thus these are first-merger cylinders of distinct lengths. Their total mass is $(1-\alpha)^2\sum_{k\ge4}\alpha^{k-2}=\alpha^2(1-\alpha)$. A matching upper order holds for all nonzero binary shifts. At the first mismatch, the level goes positive with probability $1-\alpha$ and negative with probability $\alpha$. Indeed the first $v_2(h)$ steps have equal parity and decrease the gap valuation by one per step. Conditional on the negative outcome, return from level $-1$ is necessary for merging, and the biased embedded walk returns with probability $(1-\alpha)/\alpha$ for $\alpha>1/2$. Consequently $\mu_\alpha(\mathcal E_h)\le2(1-\alpha)$, so the two-even family proves $\Theta(1-\alpha)$ for $a=3,h=1$. For the other three cases a nonzero coefficient at the displayed finite minimum gives the corresponding lower powers of $1-\alpha$. The corresponding sharp upper powers remain open here because the budget-at-minimum result does not bound the contributions from all higher budgets. Related parity statistics for divisor-perturbed maps appear in [3].

### Theorem 2. Classification of affine overlap

For subcritical $m\ge2$ coprime to $\ell$ and non-Haar $\alpha$, an affine automorphism $A_{c,h}$ has positive overlap with $\mu_\alpha$ if and only if $c=m^b$ for an integer $b$ and $h\in\mathbb Z[1/m]$. Consequently two affine automorphic images overlap exactly when their relative affine map lies in this subgroup. For $T_3$ and any $c\in\mathbb Z_2\setminus\{0\}$ the criterion is $c=2^v3^b$ with $v\ge0$, and $h\in\mathbb Z[1/3]$. On the common cylinders the density of the affine image relative to the original law is $R^b$ for a unit, and $(1-\alpha)^{-v}R^b$ for $c=2^v3^b$ in base two. For every odd $a\ge3$, every non-Haar bias, and every odd $c\notin\{a^b:b\in\mathbb Z\}$, the affine image for $T_a$ is singular to the original law.

**Proof roadmap.** Reduce non-unit binary slopes to units using a single cylinder.  
For a unit outside the integer power group, sum the holding costs on scales selected by the digits of its adic exponent.  
For integer powers, compare cylinder weights and clear denominators before invoking subcritical synchronization.

The clock proof needs $P\ne1/2$ and a valuation sum of size $O(M)$ for infinitely many $M$. The merger side uses $m^{\ell-1}<\ell^\ell$ and the weight ratio $R^b$.

For a unit, equality of endpoint maps at time $t$ requires $cm^{\Delta_t}=1$ and $W_t=0$. If $c=m^b$, repeat the clock proof of Theorem 1 with level $\Delta+b$. The exceptional level is zero for this shifted variable. At a first merger $s_t=o_t-b$, so the ratio of the two depth-$t$ cylinder weights is $R^b$. The same singular-set proof works off the merger cylinders. For such a merger, the affine identity forces $h\in\mathbb Z[1/m]$. For its converse in the subcritical case use $h=U/m^s$. In the display for $\ell^t W_t$ now include $c=m^b$ in the first term. Normalize $W_t$ by $m^{\min(o_t,b+s_t)}$ to get integral constant terms. The exponent in the coefficient multiplying $h$ is $o_t+s_t-\min(o_t,b+s_t)$. This exponent tends to infinity since $o_t\to\infty$ and Haar also gives $s_t\to\infty$ for a unit affine map. Consequently the normalized difference at the shifted level $0$ is an integer once the counts are large. The unbiased embedded walk returns to that level almost surely and [1] applies from the resulting integer offset. This also proves positivity without any assertion about the actual first time of an integer orbit to reach a finite set.

For $c$ outside the diagonal power group use the following local argument. At a prime $p\mid\ell$, let $d$ be the order of $m$ modulo $p$ for odd $p$ and modulo $4$ for $p=2$. Put $e_0=v_p(m^d-1)$. The closure of $\langle m\rangle$ in $\mathbb Z_p^\times$ is the union of the $d$ cosets $m^r(1+p^{e_0}\mathbb Z_p)$, $0\le r<d$. The valuation identity in Theorem 1 shows that $z\mapsto(m^d)^z$ extends by completion to an injective map of $\mathbb Z_p$ and that its images modulo $p^n$ have size $p^{\max(n-e_0,0)}$. This proves surjectivity onto $1+p^{e_0}\mathbb Z_p$. A component $c_p$ outside the closure has $v_p(cm^\Delta-1)$ uniformly bounded by compactness. Inside the closure write $c_p=m^r(m^d)^\omega$. If $c_p$ is not an integer power, $\omega\notin\mathbb Z$. Large valuations occur only on $\Delta+r=dz$, where the valuation equals $e_0+v_p(z+\omega)$.

Write $-\omega=\sum_j d_jp^j$. There are infinitely many $k$ with $d_k\ge1$ and $d_{k+1}\le p-2$. Otherwise, once a nonzero digit occurs sufficiently far out every later digit is $p-1$, or all sufficiently late digits are zero. Either tail would represent an integer. Put $M=p^k-1$ on this subsequence. There are at most two $z\in[-M,M]$ congruent to the first $k$ digits of $-\omega$. The nonnegative representative has valuation exactly $k$. The other, if present, has valuation $k$ or $k+1$, by adding a carry to $d_k$ and using $d_{k+1}\le p-2$. For the remaining $z$ the valuation is that of the difference from the nonnegative representative. Hence
$$
\sum_{|z|\le M}v_p(z+\omega)\le 2k+1+2v_p((2M)!)\le 6M\quad(k\ge2).
$$
For $|\Delta|\le M-1$ with $\Delta+r=dz$, $|z|\le M$. Thus the sum of holding-cost bounds over $|\Delta|\le M-1$ is $O(M)$ along that subsequence. If each component is itself a power $m^{b_p}$ but the exponents disagree, pick one prime except at $\Delta=-b_p$, where a different prime has a finite valuation. Its valuation contributes a single fixed finite term and the factorial estimate covers all other levels. This applies to $(5,1)\in\mathbb Z_2^\times\times\mathbb Z_3^\times$ for $(\ell,m)=(6,5)$. In that system the diagonal map $x\mapsto5x$ has the merger cylinder $164+1296\mathbb Z_6$. The itineraries are $(2,5,1,0)$ and $(4,0,0,1)$, with counts three and two. The endpoint maps agree at $16$ on the displayed representative and have the same slope $125/1296$. Tonelli, the same Green bound and Fatou along the chosen subsequence give positive limsup move density. The martingale comparison proves singularity. For $c=-a^b$ a direct uniform bound also follows from $v_2(a^k+1)\le v_2(a+1)$ for $k\ne0$, with valuation one at $k=0$. These valuations follow by reducing even powers modulo $8$ and factoring an odd power.

For $c=2^v c_0$, the image is in the depth-$v$ cylinder containing $h$. On that cylinder $T_a^v(cx+h)=a^{s_0}c_0x+T_a^v(h)$, $s_0=o_v(h)$. Its restricted reference mass is $p_0^vR^{s_0}$ times the reference after applying the cylinder bijection. Since $T_a^v(h)=(a^{s_0}h+C)/2^v$, membership in $\mathbb Z[1/a]$ is preserved in both directions. The unit density $R^{b+s_0}$ in endpoint space gives the asserted density on the image cylinder. In particular with $E$ the pullback of the unit merger event and $\kappa=p_0^{-v}R^b$, the overlap mass is $\min(1,\kappa^{-1})\mu_\alpha(E)$. For odd $q$, the binary map $ax+q$ has measure $M_q\mu_\alpha^{(2,a)}$. Taking $c$ to be ratios of odd shifts gives the corresponding pairwise singularity for distinct power cosets, including opposite signs.

**Binary odometer.** For the binary digit shift $D(x)=(x-(x\bmod2))/2$, translation by an integer is equivalent for every interior bias. For $h=1$, except on the all-ones sequence, adding one replaces a finite initial string of ones and the first zero by zeros followed by a one. This countable clopen partition gives a finite positive density on every image cylinder. Inversion and composition prove equivalence for all integers. The TV distance for $h=1$ is $|2\alpha-1|$: on input cylinders $1^j0$ with $j\ge0$ the two masses to compare are $\alpha^j(1-\alpha)$ and $(1-\alpha)^j\alpha$, and the geometric sum of the pointwise minima is $2\min(\alpha,1-\alpha)$. For a non-integral translate the matched states have zero digit offset, so a nonzero defect always reaches odd parity. At mismatches integer carries evolve by the same two choices $W'=(W\pm1)/2$. Equivalently $W_t=(-h+I_t)/2^t$ for some integer $I_t$ bounded in magnitude by $2^t-1$. At a good digit-pair scale $t$ of $h$, before time $t$ the number of mismatches need not be linear. Nevertheless the sign of a mismatch has the same nonzero drift as in Theorem 1 and infinitely many mismatches occur, since a finite tail of agreements forces $h$ to be integral. At each mismatch the conditional one-digit Hellinger affinity of the two laws is $2\sqrt{\alpha(1-\alpha)}<1$. To justify the infinite product criterion, divide the square root of the likelihood ratio by the predictable product of the affinities. The quotient is a nonnegative martingale under the source, so converges finitely. The affinities tend to zero in product, so the likelihood ratio tends to zero under the source. Its limit on a common absolutely continuous component would be positive. This proves singularity. For an odometer unit $c\ne1$, the normalized digit defect on agreement steps has offsets zero and $1-c$ up to sign. Their nonzero valuation is fixed. The same holding argument in Section 2 forces infinitely many mismatches, and the affinity argument applies again. Thus for odometer affine automorphisms the overlap subgroup is exactly $\{1\}\ltimes\mathbb Z$.

**Numerator energy.** For $T_a$, append the last digit to the cylinder identity to get $P_0^{(a)}=1$ and $P_{s+1}^{(a)}(X)=P_s^{(a)}(X)+X^{2^s}P_s^{(a)}(X^a)$. Thus $P_s^{(a)}=\sum_w X^{C(w)}$, extending the numerator-polynomial interpretation of [25]. Parseval counts ordered pairs with equal numerator. Equal counts in such a pair imply equal words: for positive count the least nonzero binary position is $v_2(C)$, and after subtracting its known contribution $2^{v_2(C)}a^{o-1}$ induction determines the remaining positions. For counts differing by $b>0$, take the higher-count word for $x$. Equality of the numerators is equivalent to an equal-time merger of $x$ and $a^b x$ with that count difference, by the cylinder identity and uniqueness of the other word for the specified count. Therefore
$$
2^{-s}\!\int_0^1|P_s^{(a)}(e(\theta))|^2d\theta
=1+2\sum_{b\ge1}\lambda_2\{T_a^s(x)=T_a^s(a^b x),\ o_s(x)-o_s(a^b x)=b\}.
$$
For $a=3$, Haar-almost-sure merging for each fixed $b$ and monotone convergence make this energy divergent as $s\to\infty$.

For $a\ge5$ the supercritical escape estimate just proved bounds the energy uniformly in $s$. Here are the details that make the sum over $b$ converge. In the equal-slope comparison with $a^b x$, start with adjusted level $b$ and $Z=0$. For the first $\lfloor b/2\rfloor$ steps the level stays at least $b/2$, so a merger is impossible during that time. In this part of the path
$$
Z'=(a^i Z-i+a^{-\Delta'}d)/2
$$
for input bit $i$ and output bit $d$. Fix a large constant $A_*>1$ as follows. The logarithm of the product of multipliers in this region is a sum of independent copies of $i\ln a-\ln 2$, of mean $\mu>0$. There is an integer $n_0$ such that with conditional probability at least $1/2$ all partial sums of length $n\ge n_0$ within the region exceed $\mu n/2$, by Hoeffding and a geometric sum. For $n<n_0$ use the deterministic bound $-n\ln2$. Take $A_*$ greater than twice the sum of the resulting inverse-product bounds. Then on this good event, starting at $|Z|\ge A_*$ gives $|Z_n|\ge(A_*/2)e^{\mu n/2}$ at every $n\ge n_0$ within the region.

Starting with $|Z|<A_*$ at level at least $b/2$, use a fixed number of zeros to shrink $|Z|$ below $1/(4a)$, which holds for all sufficiently large $b$ since the additive terms are $O(a^{-b/2})$. One odd bit then puts $Z\le-1/4$. Further odd bits multiply its absolute value by at least $a/2$ while it stays negative, because the additive term is negative. A fixed number of odd bits now reaches $A_*$. These words have total length bounded independently of $b$. From every state in the first $\lfloor b/2\rfloor$ steps, provided enough steps remain in that window, a block of length $C_D\ln(2+b)$ has conditional probability bounded below by a positive constant of hitting $|Z|>b^D$, by following the prescribed bits if needed and then applying the drift estimate. For fixed $D$ choose $C_D$ so that $(A_*/2)e^{\mu n/2}>b^D$ in the available drift time. Repeating disjoint trials, the probability of failing to hit this size before the end of the window is $O(e^{-c_D b/\ln(2+b)})$. Conditional on hitting it, the full supercritical recursion with corrections permits future merging with probability $O(b^{-D\nu})$. Take $D>2/\nu$. The two error bounds are summable over $b$, proving bounded supercritical energy. This gives a bounded-versus-divergent dichotomy without supplying a rate for the divergent energy.

## 3. Pillar I — Inter-multiplier singularity and joint parity thermalization

### Theorem 3. Distinct multipliers and distinct biases

Take $m_1,m_2,q_1,q_2\in\mathbb Z_\ell^\times$, $c\in\ell^{\mathbb Z_{\ge0}}\mathbb Z_\ell^\times$, and $h\in\mathbb Z_\ell$. Define $\mu_\alpha^{(\ell,m,q)}=(M_q)_*\mu_\alpha^{(\ell,m)}$. For $m_1\ne m_2$,
$$
(A_{c,h})_*\mu_\alpha^{(\ell,m_1,q_1)}\perp\mu_\beta^{(\ell,m_2,q_2)}
$$
for all interior biases except the pair $(\alpha_c,\alpha_c)$. When $m_1=m_2$ the same conclusion holds for $\alpha\ne\beta$ except possibly the binary odometer comparison $m_1=m_2=1$, $\beta=1-\alpha$. In that comparison the usual binary digit law $\nu_\alpha$ satisfies $(A_{-1,-1})_*\nu_\alpha=\nu_{1-\alpha}$.

**Proof roadmap.** Different cylinder entropies already separate the laws.  
A uniform escape estimate excludes the input bias for distinct multipliers.  
Strict concavity or the complementary binary escape excludes the other entropy-matched bias.

The two escape lengths used below are $2+\lfloor v_p(m_2-m_1)/v_p(\ell)\rfloor$ and $1+\min(v_2(m_1-1),v_2(m_2-1))$, respectively. A word of length at most $D$ gives a lower density at least $\min(p_0,p_1)^D/(D+1)$ for visits to its target region.

Conjugate both measures to $q_1=q_2=1$, replacing $c,h$ by $q_2^{-1}cq_1,q_2^{-1}h$. If $c=\ell^r c_0$, the target cylinder $h+\ell^r\mathbb Z_\ell$ is mapped bijectively to the endpoint space by $T_{\ell,m_2}^r$. The reference measure scales by a nonzero constant, and the transformed image has unit slope $m_2^{s_r(h)}c_0$. Thus assume $c$ is a unit. The log cylinder mass divided by $-n\ln\ell$ converges under each law to its respective entropy
$$H_\ell(\alpha)=-(1-\alpha)\log_\ell(1-\alpha)-\alpha\log_\ell(\alpha/(\ell-1)).$$
This follows by the strong law and the affine permutation of the depth-$n$ cylinders. If both measures have positive common mass, their cylinder likelihood ratio has a positive finite limit on a positive part of that common mass. Indeed the conditional densities of each measure relative to their sum converge to their densities by bounded martingale convergence, and both are positive there. Different entropies force exponential growth or decay of the ratio, so only equal entropy remains. Since the uniform entropy maximum is strict, either both biases are Haar or neither is.

Use $A_t=m_1^{o_t}$, $B_t=cm_2^{s_t}$ and $W_t=B_tx_t-A_ty_t$ with the two trajectories run using their respective multipliers. With notation as in Section 2,
$$
\ell W'=m_1^bm_2^d W+m_2^dB r_i^{(1)}-m_1^b A r_j^{(2)},\qquad
A'=m_1^b A,\quad B'=m_2^d B.
$$
This gives an adapted state and the conditional mean of $d$ is $\alpha$ for $W\equiv0\pmod\ell$ and $\gamma=1-\alpha/(\ell-1)$ otherwise. Consequently the empirical nonzero-digit density of $y$ differs by $o(1)$ from $\alpha+(\gamma-\alpha)N_n/n$, with $N_n$ the nondivisible-state occupation. This is the bounded martingale strong law used in Theorem 1.

To leave $W\equiv0\pmod\ell$ for $m_1\ne m_2$, choose $p\mid\ell$ with $v=v_p(m_2-m_1)<\infty$. Put $e=v_p(\ell)$. When $v_p(W)\le v+e$, at most $1+\lfloor v/e\rfloor$ zero digits suffice, since each matched zero subtracts $e$ from the valuation. Otherwise complementary nonzero digits give offsets summing to $\ell\Sigma_1$, $\Sigma_1=m_2 B-m_1 A$. If $v_p(\Sigma_1)\le v$, choose the offset of valuation at most $v+e$. Its valuation is strictly smaller than that of the main term, so the new defect has valuation at most $v$. Further zeros then suffice. If $v_p(\Sigma_1)>v$, choose any nonzero digit. If it has not already produced an escape or reduced the valuation to $v+e$, at the next step the new sum is $\ell\Sigma_2$ with $\Sigma_2-m_2\Sigma_1=m_1 A(m_2-m_1)$. Thus $v_p(\Sigma_2)=v$ and a second nonzero digit followed by at most $\lfloor v/e\rfloor$ zeros suffices. For $\ell=2$ the nonzero offset itself is $\Sigma_1$. Using $v$ as the low valuation threshold instead of $v+1$ gives the refined length $v+1$.

For $\ell\ge3$, average the zero-digit probability and $\ell-2$ of the other probabilities, leaving one nonzero-digit probability unchanged. Strict concavity gives $H_\ell(\gamma)>H_\ell(\alpha)$ for non-Haar $\alpha$. Hence the opposite-side entropy root, when it exists, lies strictly beyond $\gamma$ along the interval from $\alpha$ towards $\gamma$. The density comparison excludes that root.

For $\ell=2$, $\gamma=1-\alpha$. Suppose $a=m_1\ne1$, put $b=m_2$, $u=v_2(a-1)$ and start with odd $W$. Digits $0,1$ act by $W'=(bW-A)/2,(aW+B)/2$ respectively. Define $z=W-A/(b-2)$. Along zeros this error is multiplied by $b/2$ while $W$ stays odd. If $v_2(z)\le u+1$, zeros reach an even defect within that many steps. Otherwise feed a one. The new error is $az/2+\Gamma_1/2$ with $\Gamma_1=B-aA/(b-2)$. If $v_2(\Gamma_1)\le u+1$, the new error has valuation at most $u$, and zeros suffice. In the remaining case the first new error has valuation at least $u+1$ and a second one adds $\Gamma_2/2$ where $\Gamma_2=B-a^2 A/(b-2)$. The difference of the two offsets has valuation $u$, forcing the second new error to have valuation $u-1$. Two ones and $u-1$ zeros suffice. Interchanging the two trajectories interchanges the available input digits, since each state gives a bijection of digit choices. This bounds the escape length by the minimum of the two lengths, with $v_2(0)=\infty$ when one multiplier is one.

For either uniform escape, partition time into blocks of length $D+1$. The conditional chance to visit the target in each block is at least $\min(p_0,p_1)^D$. Apply the bounded martingale strong law to block indicators minus their conditional means. This proves the claimed positive lower density and keeps the empirical bias a positive distance from the corresponding endpoint of the allowed interval. At $m_1=m_2=1$, the digit complement identity is the expansion of $-1-x$ in base two. A chart change gives the corresponding symmetry for any $q_1,q_2$. This proves the theorem.

For a prime power $\ell=p^k$, a nonzero slope has the form $p^v c_0$. The stated reduction applies when $k$ divides $v$. For arbitrary valuations on a prime-power ring, or split non-unit valuations on a composite ring, the unit reduction above gives no conclusion.

### Theorem 4. A symbolic bias window for joint parity normality

For every odd integer $a\ge3$, take $c\in\mathbb Z_2^\times\setminus\overline{\langle a\rangle}$ and $h\in\mathbb Z_2$. Set
$$
H=-\log_2(\alpha^2+(1-\alpha)^2),\quad
b_0=\max(\alpha,1-\alpha),\quad \tau_0=\max(b_0\log_2 a-1,0).
$$
If $\tau_0(H^{-1}-1)<H$, the chain below has unique stationary probability $\Lambda=\lambda_2\otimes\lambda_2$. In particular the Cesàro average of $(T_a^t)_*(A_{c,h})_*\mu_\alpha^{(2,a)}$ converges weakly to $\lambda_2$. For almost every $x$ under the input law the simultaneous length-$r$ parity words $(v,w)$ of $x$ and $cx+h$ have frequency $p(v)2^{-r}$, with $p(v)=\alpha^{o(v)}(1-\alpha)^{r-o(v)}$. For $a=3,5,7$ the symmetric windows have lower endpoints rounding to $0.1547,0.2118,0.2345$, respectively, with upper endpoints $1$ minus those lower endpoints before rounding.

**Proof roadmap.** Haar invariance and cancellation of distinct noise paths control the Fourier test in mean square.  
A stationary flux identity bounds the distribution of the count difference.  
A two-path reunion calculation turns those bounds into uniqueness, after which empirical word frequencies follow.

Choose $b>b_0$ and $\kappa>H^{-1}-1$ with $\tau\kappa<H$, where $\tau=\max(b\log_2 a-1,0)$. Choose $\varepsilon>0$ with $\varepsilon\log_2 a<H$. Strictness of the hypothesis permits all three choices, also when $H=1$.

Set $\delta=s-o$, $u=y-ca^\delta x$. The continuous extension $\delta\mapsto a^\delta$ is defined by completion using the valuation estimate in Section 2. At any state, the independent input digit $i$ determines the output digit $d=i+u\pmod2$. The transitions for $i=0$ are $(u/2,\delta)$ on even $u$ and $((au+1)/2,\delta+1)$ on odd $u$. For $i=1$ they are $((au+1-ca^\delta)/2,\delta)$ on even $u$ and $((u-ca^{\delta-1})/2,\delta-1)$ on odd $u$. Each of the four branch maps sends its half-space onto the whole space with normalized Haar law. Thus each noise map preserves $\Lambda$, and the biased mixture is a Feller operator $P_\alpha$.

Let $F=\chi(u)g(\delta)$ with $\chi$ a nontrivial character modulo $2^j$ and $g$ a function modulo $2^e$ with $|g|\le1$. Write $a^\delta\bmod 2^n$ for the image of the Haar exponent. The valuation argument in Section 2 shows that for all large $n$ each image residue class has a full conditional Haar lift of the form $q_0+2^n q_1$, with $q_1$ Haar. It also shows that this residue specifies $\delta\bmod 2^e$ for $n\ge n_0(a,e)$. For clarity one can use $n_0=\max(3,e+r_a)$, where $r_a=v_2(a-1)$ if $a\equiv1\pmod4$, and $r_a=v_2(a^2-1)$ otherwise.

In the square of $P_\alpha^m F$, expand over two noise words and remove their longest common prefix by its Haar invariance. Let $L$ be the remaining length and assume $L\ge n_0$. If $C_x,C_y$ are the numerator constants for the two itineraries along one such path, with counts $O,S$, then
$$
2^L u_L=a^S u_0+C_y-ca^{\delta_0+S-O}C_x.
$$
Condition on $u_0,a^{\delta_0}\bmod2^L$, which determines both output words and $\delta_0\bmod2^e$. Their high parts are independent Haar. The two endpoints are an affine linear image of those high parts. The first-column coefficients are odd and the second-column coefficients have different parities because $C_x$ modulo two is the first noise digit, which differs between the words. Hence the determinant is odd and the two $u_L$'s are conditionally independent Haar. Their character product has integral zero. With $\rho=\alpha^2+(1-\alpha)^2$ the surviving pairs have a common prefix of length at least $m-n_0+1$, so
$$
\Lambda(|P_\alpha^m F|^2)\le\rho^{m-n_0+1}.
$$
The test $P_\alpha^m F$ depends only on the two depth-$J$ residues for $J=m+j+e+n_0$, by comparing the recurrence along identical noise words. Indeed each step loses at most one known bit of $u$, and $\delta$ changes by the same increment while the low bits of $u$ agree.

For any stationary law $\pi$, test the $\delta$-character $\zeta^\delta$ for a nontrivial root of unity of order a power of two. Stationarity gives
$$
[1-(1-\alpha)\zeta-\alpha\zeta^{-1}]\int_{u\text{ odd}}\zeta^\delta\,d\pi=0.
$$
The factor is nonzero, so the odd-state flux on a depth-$n$ exponent ball is $\pi(u\text{ odd})2^{-n}$. Compactness and the hypothesis on $c$ give $D=\sup_{\delta}v_2(1-ca^\delta)<\infty$. At even $u$ of valuation at most $D$, zeros reach odd $u$ within $D$ steps without changing $\delta$. Above $D$, the one digit followed by zeros has the same property. Stationarity summed over those time steps yields
$$
\pi(\delta\equiv y\bmod2^n)\le (D+1)\min(\alpha,1-\alpha)^{-D}2^{-n}.
$$
For any fixed input prefix of length $i$, the exponent changes by at most $i$. Thus the probability that $a^{\delta_i}$ has a specified residue modulo $2^n$ is at most $C(a,c,\alpha)(2i+1)2^{-n}$, using the bound on the number of lost bits in recovering $\delta_i$.

Choose an extreme stationary $\pi$. Its stationary state process is ergodic by the extremal stationary law criterion. The output digit minus its conditional mean is a bounded martingale difference. Hence the forward averages of output digits converge almost surely to $\beta=\alpha+(1-2\alpha)\pi(u\text{ odd})\le b_0$. Put $k=\lceil\kappa J\rceil$, $t_0=\lceil\varepsilon J\rceil$. Retain a path if every terminal suffix of length $t\ge t_0$ has at most $bt$ output ones. In a two-sided stationary extension, the forward and backward Birkhoff averages of the digit function equal the same conditional expectation on the invariant sigma-field. Therefore the backward averages also converge almost surely to $\beta$. Stationarity therefore makes the probability of discarding a length-$k$ path tend to zero. On every retained path, for every suffix of length $L$, its numerator satisfies
$$
0\le C_y\le 2^L L(2^{\tau L}+a^{t_0}).
$$
Indeed the contribution of the bit at distance $t$ from the end is at most $2^{L-t}a^{bt}$ if $t\ge t_0$, and at most $2^La^{t_0}$ otherwise.

Let $\theta$ be the retained endpoint mass on depth-$J$ pairs. Split it according to the final count increment $\Delta$ and input count $O$. There are at most $(2k+1)(k+1)$ choices. Cauchy–Schwarz bounds the sum of squares of $\theta$ by this number times the sum of squares within each choice. For a fixed $(\Delta,O)$ and final exponent residue $z$, initial exponents must be $z-\Delta\bmod 2^J$. If $g_w(s_0)$ is the conditional retained path probability of an output residue pair $w$ in that choice, then $(\int_{\delta_0=z-\Delta}g_w\,d\pi)^2\le C2^{-J}\int_{\delta_0=z-\Delta}g_w^2\,d\pi$ by the flux bound. Summing over choices and endpoints bounds $\sum\theta^2$ by $Ck^2 2^{-J}$ times the reunion probability of independent noise words from the same start, with equal counts and exponent increments and with both paths retained.

The diagonal reunion mass is at most $\rho^k$. For unequal noise words remove a common prefix of length $i$, leaving length $L$. The equal counts and increments make the coefficients of $u_i$ equal. Subtract the endpoint identities. With a prime indicating the second path, the needed congruence is
$$
ca^{\delta_i+\Delta_L}(C_x-C_x')\equiv C_y-C_y'\pmod {2^{L+J}}.
$$
The factor $c(C_x-C_x')$ is odd. Exchanging the expectation over independent noise pairs with the integral over the stationary initial state by Tonelli, for fixed distinct noise words $C_x,C_x'$ are fixed. Union over the $2L+1$ possible increments and the at most $1+2^{L+1}L(2^{\tau L}+a^{t_0})$ integers allowed for the difference of output numerators. The flux bound at depth $L+J$ gives an off-diagonal probability at most $C(k+1)^3(2^{\tau k}+a^{t_0})2^{-J}$. All constants are uniform in the noise words.

By stationarity, discarding the exceptional paths, and comparing counting measure on the depth-$J$ pairs with Haar,
$$
|\pi(F)|\le \mathbb P(\mathrm{discard})+
\sqrt{\sum\theta^2\,2^{2J}\Lambda(|P_\alpha^m F|^2)}.
$$
Inside the square root the powers in $2^J$ are $1-(\kappa+1)H$, $\kappa\tau-H$ and $\varepsilon\log_2 a-H$, times a bounded factor and a polynomial in $J$. They are all strictly negative. Thus $\pi(F)=0$ for every nontrivial $\chi$, so $\pi=\lambda_2\otimes\pi_\delta$ by Fourier separation. The odd-state flux identity gives $\pi_\delta=\lambda_2$. Compactness, convexity and the extreme point theorem now give uniqueness. On $0<\alpha<1/2$, $H$ strictly increases and $\tau_0$ decreases, so the difference $H-\tau_0(H^{-1}-1)$ strictly increases from negative values to one. This proves the symmetric interval description.

From any initial state, empirical occupation measures have stationary limit points almost surely. For each cylinder test this follows by telescoping and applying the bounded martingale strong law to the difference between the next test value and its conditional mean. Use a countable dense set of tests and the Feller property to extend to all continuous functions. Uniqueness forces convergence. Conditional probabilities of a specified pair of words of length $r$ are locally constant functions of the initial state by the branch formulas. For a fixed input word under $\Lambda$, one can choose any representative $x$ in its cylinder and write $y=u+ca^\delta x$. The conditional output is Haar since $u$ is Haar, so the word probability is $2^{-r}$. On each of the $r$ progressions of starting times modulo $r$, subtract the conditional word probability and apply the bounded martingale strong law for disjoint blocks. Combined with occupation convergence this proves the joint frequency claim. Summing over input words and taking expectations proves the asserted Cesàro convergence on cylinders and hence weakly.

At $\alpha=0$, the $u$ projection is $T_a$. Every $T_a$-invariant measure lifts to a $P_0$-stationary measure by taking an independent Haar exponent, since the exponent merely translates according to $u$. In particular the Bernoulli itinerary laws of odd density in $(1/\log_2 a,1)$ give uncountably many stationary laws with those output densities at this boundary.

## 4. Pillar II — Decoupled fibers and tilted contraction

### Theorem 5. Jackson kernel and block bounds

The following bounds refine the single-fiber estimate of [29]. Let $q=2^m q_0$ with $q_0$ a power of two, $p_m(s)=2^{-m}\binom ms$, and $g_{s,\eta}(x)=\mathbf1_{o_m(x)=s}e(\eta T^m(x)/q_0)$. For a probability vector of positive shifts $(w_h)$ let $D$ be the weighted Haar nonmerger mass at time $m$, and let $Z$ be the weighted mass of nonmergers at equal counts. Then a Jackson kernel with $M$ box terms gives a uniform high-frequency single-fiber bound with multiplier $C_{\rm ker}<0.9987$ for $M=128$. The ratio of block sizes in the exact parameter comparisons is $8$ to $16$ at $p=44/23$ and $128$ to $512$ at $p=4/3$, under the survival and occupation assumptions shown in the appendix.

**Proof roadmap.** Subtract the matched contribution before bounding the autocorrelation.  
Average the remainder using a positive Jackson shift law.  
Interpolate the two projected endpoint bounds and use a time average for the occupation remainder.

The parameter bounds use $M\le2^m$, $W_0=(1-4^{-4})/(1-d_M)$ and $Z\le D$ by inclusion. To certify stronger compression use $Z\le D_{\rm upper}/4$ together with the finite-depth envelope $D\le D_{\rm upper}$.

Fix $s$ and abbreviate $d_s(h)=\mathbb P(o_m(x)=s,\tau_h>m)$ and $z_s(h)=\mathbb P(o_m(x)=o_m(x+h)=s,\tau_h>m)$. A balanced merger has identical contribution in the two factors, with mass $p_m(s)-d_s(h)$. On its complement the real part of $g_{s,\eta}(x)\overline{g_{s,\eta}(x+h)}$ is bounded below by $-1$ on the event defining $z_s(h)$, and vanishes elsewhere. The exact character difference identity therefore gives
$$
\sum_\xi(1-\cos(2\pi h\xi/q))|\widehat g_{s,\eta}(\xi)|^2\le d_s(h)+z_s(h).
$$
All expectations here can be taken over the cyclic group: $T^m(x+q)=T^m(x)+3^{o_m(x)}q_0$, and both merger and count are tests on residues modulo $2^m$. No Cauchy–Schwarz estimate has been used on individual differences.

Put $D_M(\theta)=M^{-1}\sum_{v=0}^{M-1}e(v\theta)$. The characteristic function of the difference of two independent sums of two uniform digits is $|D_M|^4$. Its mass at zero is $d_M=(2M^2+1)/(3M^3)$, from squaring the triangular distribution of each sum. Conditional on a nonzero difference take its absolute value as the shift $h$, with mass $w_h$. The multiplier is
$$
W(\theta)=\sum_h w_h(1-\cos(2\pi h\theta))=\frac{1-|D_M(\theta)|^4}{1-d_M}.
$$
For $\|\theta\|\ge2/M$ the geometric sum and $|\sin\pi\theta|\ge2\|\theta\|$ give $|D_M|\le1/4$. Thus $W\ge W_0=(1-4^{-4})/(1-d_M)$, and for $M=128$ this is $2088960/2086229$. The high-frequency energy is at most $C_{\rm ker}(\bar d_s+\bar z_s)$ with $C_{\rm ker}=W_0^{-1}$. This establishes the kernel comparison for the stated cutoff and the precise tested size.

For the whole operator $f\mapsto e(\theta o_m) f\circ T^m$, with $f$ supported on odd frequencies at modulus $q_0$, the same argument before restricting to a single fiber bounds the high $\ell^2$ operator norm squared by $2D/W_0$. Indeed on the nonmerger part use $|u-v|^2\le2(|u|^2+|v|^2)$ and note that conditional on the depth-$m$ residue, the endpoint modulo $q_0$ is uniform over the lifts $x+2^m j$. The survival probabilities in the two directions agree by translating the merger set. The unprojected $\ell^2$ norm is one by the same uniform endpoint rule. The Fourier support of a count-$s$ basis column lies on the $2^m$ lifts of $\eta3^s$ modulo $q_0$ by summing over $j$. For $M\le2^m$ the low arc has at most $1+4\cdot2^m/M\le5\cdot2^m/M$ lifts. Hence its $\ell^1$ bound normalized by $2^{m/2}$ is $\sqrt{5/M}S_m$, with $S_m=\sum_s\sqrt{p_m(s)}$.

For a core within $K$ integers of the nearest mode, the sum of high column norms is bounded by $2^{m/2}$ times
$$
U_1=\sqrt{(2K+2)(D+Z)/W_0}+\frac{m+1}{K m^{1/4}}e^{-K^2/(m+1)}.
$$
The core uses Cauchy–Schwarz across the counts. For the tail use the unprojected norm of each fiber and the binomial inequalities $p_m(s)\le m^{-1/2}e^{-2d^2/(m+1)}$ for distance $d$ from the nearest mode. The peak bound follows from the central binomial Stirling inequality, including odd $m$ by its equal peak at the next even integer. The successive ratios beyond the mode are $(1-x)/(1+x)$, with $x=(i-1/2)/(m/2+1/2)$ for even $m$ and $x=i/(\lfloor m/2\rfloor+1)$ for odd $m$ at outward step $i$. Summing $\ln((1-x)/(1+x))\le-2x$ gives the displayed Gaussian decay. Integrating the decreasing Gaussian beyond $K$ and using $1\le x/K$ gives the tail in $U_1$. Similarly the peak bound $(2/(\pi m))^{1/2}$ and Gaussian integration give $S_m\le (2/(\pi m))^{1/4}(2+\sqrt{\pi(m+1)})\le(5/2)m^{1/4}$ for $m\ge16$. For $1\le m<16$ use $S_m\le\sqrt{m+1}\le(5/2)m^{1/4}$.

Put $U_0=\sqrt{5/M}S_m$ and $U_2^2=2D/W_0$. Interpolation of $\ell^1$ and $\ell^2$ on the two disjoint arcs gives, for the normalized $\ell^p$ operator,
$$
B^p\le U_0^{2-p}+U_1^{2-p}(U_2^2)^{p-1}.
$$
The interpolation weights are $2/p-1$ and $2-2/p$. Disjoint support adds the $p$th powers with no term crossing the two projections.

By Tonelli, $\sum_{m\ge0} Z_m=\sum_h w_h\mathbb E[T_0(h)]$, where $T_0(h)$ counts pre-absorption visits to level zero in physical time. The finiteness of the right side for each finite kernel follows from [1, Proposition 2]: it is the mean number of departures plus the mean coast time. For an interval of $d$ integer block lengths, some member has $Z_m\le d^{-1}\sum_h w_h\mathbb E[T_0(h)]$. For the unconditional estimate $Z_m\le D_m$. A fixed improvement such as $Z_m\le D_{\rm upper}/4$ on a prescribed interval requires the corresponding bound on weighted occupation. The excursion return generating function of a symmetric walk describes the embedded excursions and cannot by itself sum physical-time occupation. For example $h=2^j$ enforces at least $j$ consecutive level-zero steps before any possible merger, so a uniform $O(\sqrt{\ln(2+|h|)})$ bound on $\mathbb E T_0(h)$ is false.

**An explicit additive survival bound.** For the binary Collatz map and every nonzero integer $h$,
$$
1-\delta_h(n)\le
\frac{2^{448}+512\sqrt{\ln(2+|h|)}}{\sqrt{n+1}}. \tag{1}
$$
This coarse effective bound is independent of the constants in [4]. The squared-root dependence on the logarithm follows by bounding the expected absolute level after a deterministic contraction period.

Use the integer defect $u$ from Section 2, $d=|\Delta|$, $\beta=19/20$, $V=\sqrt{|u|/3^d}\,\beta^d$, and $\rho=981/1000$. The fair-bit transitions give the following bounds for $\mathbb E[V'\mid u,\Delta]$. The first column multiplies $V$. The second is additive.
$$
\begin{array}{c|cc}
u\text{ even},d=0 & (1+\sqrt3)/(2\sqrt2)&0\\
u\text{ even},d>0 & (1+\sqrt3)/(2\sqrt2)&\beta^d/(2\sqrt2)\\
u\text{ odd},d=0 & \beta/\sqrt2&\beta/\sqrt6\\
u\text{ odd},d>0 & (\beta+\sqrt3/\beta)/(2\sqrt2)&
\beta^d(\beta/3+1/\beta)/(2\sqrt2)
\end{array}
$$
For even $u$ the two numerators are $u$ and $3u$ plus an offset of absolute value $3^d-1$ on the odd branch, with division by two in each case. For odd $u$ at positive $d$, the outward branch replaces the level by $d+1$ and has normalized defect numerator $3u$ plus an offset of absolute value one. The inward branch replaces it by $d-1$ and has numerator $u$ plus an offset of absolute value $3^{d-1}$. Reflected levels give the same absolute value bounds. At $d=0$ either mismatched digit has homogeneous numerator $3u$ and offset of absolute value one. Applying $\sqrt{|x+y|}\le\sqrt{|x|}+\sqrt{|y|}$ gives the four rows. Each first column entry is at most $\rho$, and the second is at most $(2/5)\mathbf1_{d=0,\ u\text{ odd}}+(1/2)\beta^d\mathbf1_{d>0}$. These comparisons follow by squaring or using $1.414213<\sqrt2$, $\sqrt3<1.732051$ and $2.449489<\sqrt6$.

After $t_0=\lceil\ln(\sqrt{|h|})/(-\ln\rho)\rceil$, iteration gives $\mathbb E V_{t_0}<28$. Since the fair adapted level has mean-zero increments bounded by one, $\mathbb E|\Delta_{t_0}|\le\sqrt{t_0}$. In the following clock let $J_n$ count departures from zero before absorption or the $n$th embedded move after $t_0$, whichever comes first. The clock starts at $t_0$ and ignores paths already absorbed. At $d>0$ the expected real time to the next move is at most $w(d)=2+v_2(3^d-1)\le4+v_2(d)$ by the holding argument of Section 2 with fair bits. Given an initial nonzero level, the expected visits of the embedded walk at signed site $z$ on its side before hitting zero are $2\min(|\Delta_{t_0}|,|z|)$: hit probability from below is the affine gambler's-ruin ratio, from above it is one, and the no-return chance at $z$ is $1/(2|z|)$. From a departure at zero the expected visits to each signed nonzero site are one. Conditional on every such departure stopping time, truncation can only decrease this expectation. Therefore the expected real occupation at site $z\ne0$ up to the stopped clock is at most $w(|z|)(2|z|+\mathbb E J_n)$.

Here are explicit bounds for the zero level. Every $(d=0,u\text{ odd})$ step immediately departs level zero and is counted by $J_n$, contributing at most $\tfrac25\mathbb E J_n\le\mathbb E J_n$. Thus adding $\mathbb E V_{t_0}<28$ to $\tfrac12(65360)=32680$ and $\tfrac12(912)=456$ gives $32708$ and $457$. Since $w(d)\le4+d$,
$$
2\sum_{d\ge1}\beta^d w(d)\le 912,qquad
4\sum_{d\ge1}d\beta^d w(d)\le65360 .
$$
These are sums of a geometric series and its first two derivatives at $19/20$. Telescoping the drift up to the stopped clock and dropping the terminal nonnegative term gives
$$
(1-\rho)\mathbb E\sum V_t\le32708+457\,\mathbb E J_n.
$$
To justify the sum, first stop also at a fixed real time and then use Tonelli and the site-occupation bound above. At level zero with gap $0<g=|u|\le10^{10}$ there is a prescribed word of length at most $400$ that merges. For $g=1$ the words $001,100$ give the merger. For even $g$ a common zero halves it. For odd $g>1$, take the two opposite-parity words $01,10$ if $g\equiv3\pmod4$, and $10,01$ otherwise. They give $(3g-1)/4$ and $(3g+1)/4$, respectively, so in each odd case $g'+2\le(7/8)(g+2)$. In the even case $g'+2\le(3/4)(g+2)$. Since $(8/7)^{11}>4$ and $(4/3)^{11}>2$, induction bounds the length by $11\log_2(g+2)+3<400$. The word probabilities are at least $2^{-400}$. Visits to this bounded level-zero set, taken at least $400$ real steps apart, thus have geometric tail. All such visits together have mean at most $A=400\cdot2^{400}$. For the other zero-level visits $V_t>100000$. Hence
$$
\mathbb E J_n\le A+\frac{32708+457\mathbb E J_n}{1900},
\qquad \mathbb E J_n\le2A+36.
$$
These inequalities may first be used at finite real-time truncation, where no expected count is infinite. At every pre-absorption zero-level step $V_t\ge1$. Passing to the full clock by monotone convergence gives both mean zero-level time and mean departures after $t_0$ bounded by $2^{440}$.

For the first leg from a nonzero signed level $z$ after $t_0$, the expected time to level zero truncated at $n$ is at most $21|z|\sqrt n$. For $|z|\ge\sqrt n$ use the trivial bound $n$. Otherwise stop the embedded walk at either zero or absolute level $H=\lceil\sqrt n\rceil$. Its killed Green function has upper bound $2|z|$, as shown by the discrete piecewise-linear solution on $[0,H]$. Thus the expected real exit time is at most $2|z|\sum_{d=1}^{H-1}w(d)\le 10|z|H$ by the factorial bound in Section 2. Add $n|z|/H$ for exiting at the far endpoint. Both overshoots of the real clock and truncation are covered by this pathwise bound. After each departure from zero apply the same bound at $|z|=1$, including the departure step at cost one. Adding the first leg, the sum of excursions charged at their start, and the zero-level time bounds the mean remaining time truncated at $n$ by $(2^{445}+21\sqrt{t_0})\sqrt n$. If $t_0\le n/2$, Markov divides this by $n-t_0$. Since $t_0\le1+27\ln(2+|h|)$, this gives (1). When $t_0>n/2$, the right side of (1) is at least one by the same upper bound for $t_0$.

For a shift law of finite support, Jensen in (1) replaces $|h|$ by $\sum_h w_hh$. The more general subcritical square-root envelope of [4] gives the same order with different constants. The specific constants $(12,3)$ and $(11.262,1.68)$ used in the block comparisons are stipulated finite-depth envelopes. The approximate leading slope $1.67847$ from the high-level diffusion model is not used as a proved uniform bound.

For an effective unconditional choice of block length for every $1<p<2$, take successive large $m$, $M=m^2$, and $K=\lceil\sqrt{(m+1)\ln m}\rceil$. The mean shift is at most $2M$, so (1) yields $D=O(m^{-1/2}\sqrt{\ln m})$. The low term tends to zero, $U_1=O(\sqrt{\ln m})$, and $U_2^2=O(m^{-1/2}\sqrt{\ln m})$. The high term tends to zero with power $m^{-(p-1)/2}$ times logarithms. A concrete choice for $p=4/3$ is
$$
m=2^{8192},\quad M=m^2,\quad K=2^{4103},\quad D\le2^{-3647},
\quad U_0\le2^{-6141},\quad U_1\le2^{232},\quad U_2^2\le2^{-3645}.
$$
Indeed $\ln(2+2M)<2^{15}$, $W_0>1/2$, and $K^2/(m+1)\ge8192$. Thus the interpolation bound for $B^{4/3}$ is below $1/4$ and $B\le1/2$. This large-block estimate is a symbolic existence bound. The conditional numerical comparisons use the same inequality at far shorter blocks and with their stated envelope and occupation inputs.

### Theorem 6. Uniform tilt and post-cardinality relative estimates

Fix $p=4/3$ and an effective block $m$ with normalized unbiased operator bound $B<1$ from Theorem 5. There are effective $\epsilon_0,\eta>0$ such that all phases and all $|\alpha-1/2|\le\epsilon_0$ have normalized block bound at most $(1+B)/2$ and full Fourier bound $O(2^{L(1/4-\eta)})$ for the normalized twisted count. For the thin families below, indexed by a sample size scale $N$, there are effective $\delta,c_*>0$ and $\epsilon_*>0$ such that when $2^L\le N^{1+\delta}$ and $|s/L-1/2|\le\epsilon_*$, the difference between the empirical count probability and its $2$-adic pushforward model is $O(p_L(s)N^{-c_*})$. In particular this covers $|s-L/2|=o(L)$ when $L\to\infty$.

The families are positive odd squares, values of a fixed integer polynomial of degree at least two with positive leading coefficient, positive $k$-full integers for fixed $k\ge2$, and exponential and recurrence samples specified below. In the first three cases use $N$ of order $X^{1/d}$, where $X$ bounds the integer values and $d$ is the polynomial degree or $k$. A polynomial with positive leading coefficient is eventually strictly increasing and positive, so discarding the finitely many early exceptions costs $O_f(N^{-1})$. In the last cases $N$ counts sampled indices, and for exponential growth it is of order $\log X$. For nondegenerate families the model count probability is bounded below by a fixed positive multiple of $p_L(s)$ in this window, for all sufficiently large $L$. This yields a relative error against the model itself.

**Proof roadmap.** Estimate the tilted likelihood perturbation before iterating the block.  
Use the binomial saddle radius so the contour factor cancels the rarity of the target count.  
Control the model discrepancy on each dyadic frequency shell by complete-sum estimates and completion.

Let $r=\alpha/(1-\alpha)$, $z=r e^{i\theta}$ and $L_m(s)=(2/(1+r))^m r^s$. The normalized operator comes from $(2/(1+r))^m z^{o_m}f\circ T^m$. The difference from the operator at $r=1$ has $\ell^2$ norm $V^{1/2}$ with $V=\mathbb E_{1/2}|L_m(o_m)-1|^2=(1+4(\alpha-1/2)^2)^m-1$. This uses the uniform endpoint on each fiber. Its $\ell^1$ norm is at most $2^{m/2}\sqrt{(m+1)V}$ by the count-column bound and Cauchy–Schwarz in $s$. Thus the normalized $\ell^p$ perturbation is at most $\sqrt{(m+1)^{2/p-1}V}$. Set $G=(m+1)^{2/p-1}$, $b=(1-B)^2/4$ and choose
$$
\epsilon_0^2\le\frac{b}{4m(G+b)}.
$$
Indeed $(1+4\epsilon^2)^m-1\le4m\epsilon^2/(1-4m\epsilon^2)$ when $4m\epsilon^2<1$, by the binomial theorem and a geometric sum. Consequently the perturbed normalized bound is at most $B+\sqrt b=(1+B)/2$. For the explicit block $m=2^{8192}$ in Theorem 5, use $B=1/2$, $G\le2^{4097}$ and $\epsilon_0=2^{-6150}$. They satisfy the displayed inequality, giving an unconditional numerical tilt window without asserting the conditional block sizes.

Alternatively the squared likelihood is $(1+4\epsilon^2)^m$ times the word likelihood at bias $r^2/(1+r^2)$. This gives the weighted single-fiber and high $\ell^2$ bounds directly, by the endpoint permutation and the shift symmetry. On a truncated count core the Cauchy–Schwarz bound uses $d_s+z_s$ with the $r^2$ weight, and the term outside the core can always be bounded using the same weighted column's unprojected norms. Both versions are uniform in the phase and the modulus $q_0$.

For $h_z=(2/(1+r))^L z^{o_L}$, on the frequency shell of conductor $2^k$ the Fourier transform is the one-step nonconstant seed times the tilted operator of length $k-1$ times $((1+z)/(1+r))^{L-k}$. In detail, average the last $L-k$ itinerary digits to get that scalar. The constant term from step $k$ belongs to lower shells, and the nonconstant term is the odd-frequency seed $((1-z)/(1+r))\delta_1$. Applying earlier steps preserves primitive frequency level by the lift identity in Theorem 5. Both prefactors have modulus at most one. Iterate the block on the first $k-1$ steps and bound the finitely many possible remainders by the column and square-norm bounds above. For instance take
$$
0<\eta<\min\{1/8,-m^{-1}\log_2((1+B)/2)\}.
$$
This gives $O(2^{k(1/4-\eta)})$ on each shell with uniform constants.

For an empirical input law $\sigma$ and model $\nu$, let $\Delta_\sigma=\sigma-\nu$. Cauchy's formula at radius $r=s/(L-s)$ for $0<s<L$ bounds the count probability difference by
$$
\frac{((1+r)/2)^L}{r^s}\sup_\theta\left|\int h_z\,d\Delta_\sigma\right|.
$$
The prefactor is $p_L(s)/[\binom Ls\alpha^s(1-\alpha)^{L-s}]=O(\sqrt{L+1}\,p_L(s))$ uniformly for $\alpha=s/L$ in a closed subinterval of $(0,1)$, by the binomial Stirling bounds. In particular it contains the full factor $2^{-LI(\alpha)}$ with $I(\alpha)=1-H_2(\alpha)$ and cancels in a relative estimate. The same Stirling bounds give $p_L(s)\gg(L+1)^{-1/2}2^{-LI(\alpha)}$ on that subinterval.

Write $Q=2^k$, $1\le k\le L$. Suppose the model discrepancy is bounded on its primitive characters by $C Q^{1/2}N^{-1+\zeta}$. Pair with the shell estimate by Hölder, bounding its $\ell^4$ norm by $Q^{1/4}$ times the supremum. The shell's contribution is $O(Q^{1-\eta}N^{-1+\zeta})$. The sum through $L$ is $O(N^{-\eta/2})$ for $\delta,\zeta\le\eta/8$. The constant coefficient cancels for probabilities. For possibly subprobability restrictions we also use the zero-frequency error. This gives the post-cardinality range $2^L\le N^{1+\delta}$, which also exceeds $N^{1/(1+I(\alpha))}$.

## 5. Thin families and their $2$-adic models

We give the completion and stationary-phase calculations with slack in the exponents. The finitely many small values of $N,Q$ are covered by increasing the effective constants.

**Completion.** A sequence of complex numbers of modulus at most one with period $P$ has normalized sum over $N$ consecutive indices minus its period mean bounded by $O(\log(2P)M_P/N)$, where $M_P$ bounds its unnormalized nonzero Fourier sums at modulus $P$. To prove it drop full periods and Fourier-expand the remainder. For each frequency $m\ne0$, its interval sum is at most $\min(P,|\sin(\pi m/P)|^{-1})$. Summing over the two sides gives $O(P\log(2P))$, canceling the coefficient normalization $P^{-1}$. This argument works for the product of the original sequence with any retained residue condition dividing the period. The period mean equals the Haar model expectation whenever the indices are sampled in $\mathbb Z_2$.

**Polynomial estimate.** Let $f\in\mathbb Z[x]$ of degree $d\ge2$. Use $R=\max(1,\lfloor\gamma\log_2 N\rfloor)$ with $0<\gamma<\eta/64$. Retain precisely the residue classes modulo $2^R$ where $v_2(f'')<R$. For $f''$ of degree $D>0$ and leading coefficient valuation $v$, let $j=\max(1,\lfloor(R-v-1)/D\rfloor+1)$. Once $R>v$, fewer than $D+1$ residue classes modulo $2^j$ meet the discarded set. Otherwise choose $D+1$ discarded points with mutually distinct residues modulo $2^j$ and use the Lagrange interpolation formula for the leading coefficient. Every term has valuation at least $R-D(j-1)>v$, a contradiction. Thus discarded mass in both the Haar and finite sampling laws is $O_f(N^{-\gamma/D}+N^{-1})$ when $D>0$. When $D=0$, $f''$ is a fixed nonzero constant and eventually every class is retained. The same formula holds for square inputs on odd indices by parametrizing with $f(j)=(2j+1)^2$.

At a primitive frequency $\xi$ modulo $Q=2^k$, if $k<R$ use the trivial period error $2^R/N$. Otherwise complete with period $Q$. For the full Fourier sum with index frequency $t$, write $j=x+2^u y$, $u=\lceil k/2\rceil$, $0\le x<2^u$, $0\le y<2^{k-u}$. When $u\ge R$ the residue condition depends only on $x$. Modulo $2^k$ Taylor expansion leaves $f(x)+2^u y f'(x)$, so the inner sum cancels unless $\xi f'(x)\equiv t\pmod {2^{k-u}}$. On a retained depth-$R$ class, for distinct $x,x'$,
$$v_2(f'(x)-f'(x'))=v_2(x-x')+v_2(f''(x)),$$
because all higher Taylor terms are divisible by $(x-x')^2$ and $v_2(f'')<R$. Hence the stationary congruence in that class has at most $2^{u-(k-u)+R}$ solutions if $k-u\ge R+v_2(f'')$, and at most $2^{u-R}$ otherwise. In the latter range $u\le k-u+1<2R+1$, so either bound is at most $2^{R+1}$. The inner sum has size at most $2^{k-u}$. Summing over the $2^R$ classes gives $O(2^{2R}\sqrt Q)$. For $u<R$, separate classes directly, bounding their contribution by $Q\le 2^{2R}\sqrt Q$. Thus completion gives $O(\sqrt Q N^{-1+2\gamma}\log(2Q))$ for the retained law. The depth-$k<R$ shells contribute at most $O(2^{2R}/N)$, using the bound $Q^{1-\eta}$ for their pairing dimensions and the zero-mode period error $O(2^R/N)$. For the remaining shells take $\zeta=\eta/8$ for sufficiently large $N$. The discarded probability contributes an absolute $O_f(N^{-c_0})$ in any bin, with $c_0>0$ explicit. For example use $c_0=\min(1/2,\gamma/(2\max(1,D)))$, taking $D=0$ when $f''$ is constant. Shrink $\epsilon_*$ so $(1+\delta)I(\alpha)<c_0/2$ throughout the window. Then this absolute contribution is $O(p_L(s)N^{-c_0/4})$ after absorbing $\sqrt{L+1}$.

The model is $f_*\lambda_2$. In particular Haar odd squares give Haar on $1+8\mathbb Z_2$. The assertion follows by squaring in the coset $1+4\mathbb Z_2$, where $v_2(x^2-y^2)=v_2(x-y)+1$, and the negative coset has the same image. All these points have prefix $(1,0,1)$, yielding $2+\mathrm{Bin}(L-3,1/2)$ for $L\ge3$. For a nonconstant polynomial there is an integer $x_0$ with $f'(x_0)\ne0$. On a sufficiently small ball $x_0+2^j\mathbb Z_2$, the same Taylor argument shows that $f$ is a dilated isometry onto a target ball whose depth is $j+v_2(f'(x_0))$. Surjectivity follows by injectivity at each finite residue count after factoring the dilation. This component gives a fixed positive model mass times a binomial law with a finite forced prefix. For $s/L$ in a fixed closed interval in $(0,1)$ and large $L$, its binomial mass divided by $p_L(s)$ is bounded below: the ratio is a fixed factorial product, with each fixed prefix odd position contributing asymptotically $2s/L$ and each even position $2(1-s/L)$.

**$k$-full inputs.** Here $k$ denotes the minimum prime exponent, and $N=X^{1/k}$. Write each input uniquely as $A u^k$, $A=\prod_{i=1}^{k-1}v_i^{k+i}$ for pairwise coprime squarefree $v_i$. This follows by assigning the remainder of each prime exponent modulo $k$ to its unique $v_i$, then putting the remaining multiple of $k$ into $u^k$. For odd inputs restrict $v_i,u$ to be odd. The model samples $A$ with weights proportional to $A^{-1/k}$, then takes the pushforward of Haar $u$ (Haar odd $u$ in the odd case) by $A u^k$. For any $0<t<1/(k(k+1))$ the series $\sum_A A^{-1/k+t}$ converges by bounding it with the product of the $k-1$ unrestricted sums over $v_i$. For a cutoff $A\le N^\omega$, the empirical and model tails have mass $O(N^{-\omega t})$ by counting $u\le N A^{-1/k}$ and using that convergent sum. In the bulk, count errors of at most one per $A$ have relative size $O(N^{\omega-1})$. Compare each bulk sample to the model with $f(u)=u^k$ or $f(j)=(2j+1)^k$ at sample size of order $N A^{-1/k}$. Multiplication by $A$ can lower a frequency conductor by $v_2(A)$, or take it to zero. A primitive shell discrepancy bound for the unscaled polynomial is therefore valid at that lower conductor, and is at most the bound at the larger conductor. The retained residue condition and its mass error still have the same polynomial bounds, uniformly over $A$. Choose $\omega>0$ sufficiently small that $(1+\delta)/(1-\omega/k)$ lies strictly inside the polynomial exponent range, using, for instance, half of its permissible positive excess for the stated $\delta$. All bulk errors then save a fixed power of $N$. Shrink $\epsilon_*$ further to absorb the tail and weight errors as above. The $A=1$ term provides a positive full-ball component for the relative lower bound.

**Exponentials.** Consider $a g^j+c$ for fixed nonzero integer $a$, integer $c$ and integer $g\ge2$. For odd $g$ split $j$ by parity. The period of $(g^2)^j$ modulo $Q=2^k$ is the order of $g^2$ in $U_Q=(\mathbb Z/Q\mathbb Z)^\times$, and its period mean is uniform on the subgroup it generates. Under $j\sim\lambda_2$ it has the same distribution, by the extension of integer powers. With $H\le U_Q$ that subgroup, the complete index sums are
$$
\sum_{x\in H}\chi_H(x)e(\xi a' x/Q).
$$
For odd $a'$ and odd $\xi$, extend $\chi_H$ to a character on $U_Q$ and expand $\mathbf1_H$ as the average of characters of $U_Q/H$. Each resulting Gauss sum $G$ is bounded by $\sqrt Q$. For $k\ge2$, expand $|G|^2$ and replace $x$ by $uy$ to see that the inner sum over odd $y$ is zero unless $u=1$ or $u=1+Q/2$, when it is $Q/2$ or $-Q/2$. This gives $|G|^2\in\{0,Q\}$. A fixed even factor of $a'$ lowers the conductor by $v_2(a')$, and the subgroup character sum over each fiber either vanishes by character orthogonality or equals the fiber cardinality times a character of the projected subgroup. The projection kernel has size at most $2^{v_2(a')}$, so the complete sum is bounded by $2^{v_2(a')}\sqrt Q$. If the lowered conductor is one, the same bound follows from the trivial sum. The constant shift contributes a phase. Completion with $P\le Q$ gives the required shell error with only the logarithmic loss. The odd-$g$ models are mixtures of Haar on cosets mapped by $x\mapsto a'x+c$, since $\overline{\langle g^2\rangle}=1+2^{v_2(g^2-1)}\mathbb Z_2$ by the valuation argument. For even $g$ the model is $\delta_c$, and all except at most $\lceil L/v_2(g)\rceil$ indices agree with $c\bmod2^L$. This gives absolute error $O((L+1)/N)$ and the same $p_L(s)$-scaled conclusion on a sufficiently small tilt window. The model may vanish at individual counts in that case.

For Mersenne inputs, $T^j(2^j-1)=3^j-1$ by iterating the odd branch $j$ times. For $g=3,a=1,c=-1$ the even and odd index models are uniform on the cosets $0$ and $2$ modulo eight. Their prefixes are $(0,0,0)$ and $(0,1,0)$. Thus the fair mixture is exactly $\mathrm{Bin}(L-2,1/2)$ by Pascal's identity for $L\ge3$.

**Fibonacci and Lucas.** Start from $(F_1,F_2)=(1,1)$, let
$$
M=\begin{pmatrix}1&2\\2&3\end{pmatrix},\qquad M^2=I+4M,
$$
and take the first coordinate of $M^j(1,1)^t$ for $F_{3j+1}$, or the second coordinate doubled minus the first for $L_{3j+1}$. On each index parity class $j=2x+e$, $e\in\{0,1\}$, these are analytic functions of $x\in\mathbb Z_2$: write $f(x)=\lambda M^e\exp(xB)(1,1)^t$ with $B=\ln(I+4M)$. The logarithm has $B\equiv4M\pmod 8$, and the exponential Taylor coefficients $B^r/r!$ are integral and tend to zero in $2$-adic norm, by $v_2(r!)\le r-1$ for $r\ge1$. The formal power series identities for log and exponential are valid here by this absolute convergence. The row vectors $\lambda=(1,0)$ and $(-1,2)$ both reduce to $(1,0)$ modulo two, and $M\equiv I\pmod2$. Consequently $v_2(f')=2$ and $v_2(f'')=4$ everywhere. With $R=5$ the stationary-phase calculation for polynomials applies verbatim using the convergent Taylor series, bounded coefficients and $v_2(f'')<R$. It gives $O(\sqrt Q)$ for each completed parity-split sum, uniformly in the index character and primitive spatial character, including small $k$ by enlarging the constant. In addition $v_2(f(x)-f(y))=2+v_2(x-y)$ for $x\ne y$, since the terms of order at least two have valuation at least $3+2v_2(x-y)$. The two index parity classes give distinct odd residues modulo four for each recurrence, hence the model is Haar on the odd integers. Its count law is $1+\mathrm{Bin}(L-1,1/2)$.

Combining the bounds, one can take a positive $\delta$ smaller than all of the stated shell and truncation margins, and then choose $\epsilon_*\le\epsilon_0$ to satisfy all the strict entropy inequalities. Logs and fixed constants are absorbed by the remaining power margin. The construction uses no Diophantine approximation theorem. For fixed bias in the window, the rare-event factor is exponential in $L$, and all sequences of moderate deviations eventually lie in the same fixed window. For an explicit choice of tilt after truncation, take $\delta\le\eta/16$ within the bulk range, let $c_0$ be the smallest truncation exponent among the families being compared, and take $\epsilon_*\le\min(\epsilon_0,1/8,\sqrt{c_0/(32(1+\delta))})$. Taylor's theorem gives $I(\alpha)\le8|\alpha-1/2|^2$ for $|\alpha-1/2|\le1/8$, so there is slack in every entropy inequality.

## 6. Finite replay and scope

The exact replay records finite cylinder counts, integer valuations, rational bounds, Gaussian-rational recurrence computations and cyclotomic sums. A numerical envelope row certifies its inequality given the stated inputs. The survival curves retain sampled counts, and the butterfly panel uses previously computed finite Fourier diagnostics. The exact replay makes no use of either diagnostic. The large-deviation proof depends on the uniform operator margin, rather than a single column at a tested phase.

![Sampled Haar-neighborhood survival through 1,000 binary steps and 400 base-six steps, with exact affine classification examples.](supplement/figures/fig1_lebesgue_jump_and_affine_rigidity.png)

*Figure 1. Samples for unit offsets at the indicated depths. The open marker is the exact Haar variation distance. The binary and composite curves use different depths and sample sizes. The proof of the limiting supercritical jump for integer shifts is in Section 2.*

![Exact escape ceilings for selected residue models, Haar squared norm ratios at tested depths, and the proved open uniqueness windows.](supplement/figures/fig2_intermultiplier_and_thermalization.png)

*Figure 2. Selected rows from the 21 escape bounds. The projected $p=2$ model for $(6,1,5)$ attains length four, and the tested full-modulus model attains length two. The decay ratios refer to the displayed characters and tested steps. The windows are symbolic and the endpoints are rounded.*

![Conditional block lengths, finite m=22 butterfly rates at phase pi/2, and parity-count total variation at L=16.](supplement/figures/fig3_tilted_contraction_and_postbarrier.png)

*Figure 3. The displayed compression is conditional. The butterfly crossings are interpolated from the finite one-column grid at $m=22$, $\theta=\pi/2$. The interval $[0.415,0.584]$ is illustrative of the interior of that interpolation, and the $\ell^{4/3}$ diagnostic has a narrower positive range. The census compares three samples of size $4{,}096$ with their own exact adic pushforward laws on counts.*

### Replay guide

Run `python3 -B verify_m133.py` from the directory containing the verifier.  
Run `python3 -B make_figures.py` with Pillow to redraw the three figures.  
Run `python3 -B -m pytest -q -p no:cacheprovider` to check the manuscript, evidence and extracted reviewer layout.

## Appendix. Exact retained tables

The tables below list numerical keys in increasing order within each family. The complete cylinder lists, histograms, state counts, Gaussian-rational ratios and cyclotomic results are in `results_m133.json`. The two subobjects reproduce the original exact-output hashes. The retained finite plotting inputs are in `figure_data.json`.

<!-- m133-tables:start -->

### Binary translated cylinders

| a | h | Depth | α | TV | Merger mass |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 12 | 1/4 | 5707891/8388608 | 1045179/4194304 |
| 3 | 1 | 12 | 2/5 | 15060331/48828125 | 84925026/244140625 |
| 3 | 1 | 12 | 1/2 | 0/1 | 369/1024 |
| 3 | 1 | 12 | 3/5 | 14694463/48828125 | 80290176/244140625 |
| 3 | 1 | 12 | 3/4 | 5525785/8388608 | 914691/4194304 |
| 3 | 1 | 14 | 1/4 | 92681305/134217728 | 17020503/67108864 |
| 3 | 1 | 14 | 2/5 | 390031387/1220703125 | 2200682034/6103515625 |
| 3 | 1 | 14 | 1/2 | 0/1 | 3065/8192 |
| 3 | 1 | 14 | 3/5 | 382230799/1220703125 | 2074431264/6103515625 |
| 3 | 1 | 14 | 3/4 | 90351403/134217728 | 15212181/67108864 |
| 3 | 3 | 12 | 1/4 | 1668799/2097152 | 1419687/16777216 |
| 3 | 3 | 12 | 2/5 | 90336329/244140625 | 28620864/244140625 |
| 3 | 3 | 12 | 1/2 | 0/1 | 407/4096 |
| 3 | 3 | 12 | 3/5 | 89778221/244140625 | 15367824/244140625 |
| 3 | 3 | 12 | 3/4 | 1662067/2097152 | 261351/16777216 |
| 3 | 5 | 12 | 1/4 | 768011/1048576 | 654075/4194304 |
| 3 | 5 | 12 | 2/5 | 86658839/244140625 | 7652394/48828125 |
| 3 | 5 | 12 | 1/2 | 0/1 | 247/2048 |
| 3 | 5 | 12 | 3/5 | 91599881/244140625 | 3556416/48828125 |
| 3 | 5 | 12 | 3/4 | 856313/1048576 | 74217/4194304 |
| 5 | 1 | 12 | 1/4 | 892679/1048576 | 15309/16777216 |
| 5 | 1 | 12 | 2/5 | 100185281/244140625 | 279936/244140625 |
| 5 | 1 | 12 | 1/2 | 0/1 | 3/4096 |
| 5 | 1 | 12 | 3/5 | 98313389/244140625 | 72576/244140625 |
| 5 | 1 | 12 | 3/4 | 867209/1048576 | 405/16777216 |
| 5 | 3 | 12 | 1/4 | 6358783/8388608 | 844101/8388608 |
| 5 | 3 | 12 | 2/5 | 18038959/48828125 | 17420022/244140625 |
| 5 | 3 | 12 | 1/2 | 0/1 | 89/2048 |
| 5 | 3 | 12 | 3/5 | 18634249/48828125 | 5097552/244140625 |
| 5 | 3 | 12 | 3/4 | 6830965/8388608 | 30669/8388608 |
| 5 | 5 | 12 | 1/4 | 6879973/8388608 | 318573/16777216 |
| 5 | 5 | 12 | 2/5 | 94872077/244140625 | 3706236/244140625 |
| 5 | 5 | 12 | 1/2 | 0/1 | 35/4096 |
| 5 | 5 | 12 | 3/5 | 94272713/244140625 | 821376/244140625 |
| 5 | 5 | 12 | 3/4 | 6832039/8388608 | 5301/16777216 |
| 7 | 1 | 12 | 1/4 | 751433/1048576 | 2657961/16777216 |
| 7 | 1 | 12 | 2/5 | 86286779/244140625 | 34479486/244140625 |
| 7 | 1 | 12 | 1/2 | 0/1 | 413/4096 |
| 7 | 1 | 12 | 3/5 | 93350921/244140625 | 14260776/244140625 |
| 7 | 1 | 12 | 3/4 | 867203/1048576 | 258537/16777216 |
| 7 | 3 | 12 | 1/4 | 6953719/8388608 | 401679/16777216 |
| 7 | 3 | 12 | 2/5 | 97513397/244140625 | 4528548/244140625 |
| 7 | 3 | 12 | 1/2 | 0/1 | 41/4096 |
| 7 | 3 | 12 | 3/5 | 96229673/244140625 | 914688/244140625 |
| 7 | 3 | 12 | 3/4 | 6813085/8388608 | 5463/16777216 |
| 7 | 5 | 12 | 1/4 | 3388511/4194304 | 426465/16777216 |
| 7 | 5 | 12 | 2/5 | 94863329/244140625 | 3779136/244140625 |
| 7 | 5 | 12 | 1/2 | 0/1 | 29/4096 |
| 7 | 5 | 12 | 3/5 | 96090281/244140625 | 533376/244140625 |
| 7 | 5 | 12 | 3/4 | 3472229/4194304 | 2097/16777216 |

### Optional stopping

| a | h | Depth | α | Stopped mean | Survivor mean |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 12 | 1/4 | 1/1 | 3149125/4194304 |
| 3 | 1 | 12 | 2/5 | 1/1 | 159215599/244140625 |
| 3 | 1 | 12 | 3/5 | 1/1 | 163850449/244140625 |
| 3 | 1 | 12 | 3/4 | 1/1 | 3279613/4194304 |
| 3 | 3 | 12 | 1/4 | 1/1 | 15357529/16777216 |
| 3 | 3 | 12 | 2/5 | 1/1 | 215519761/244140625 |
| 3 | 3 | 12 | 3/5 | 1/1 | 228772801/244140625 |
| 3 | 3 | 12 | 3/4 | 1/1 | 16515865/16777216 |
| 5 | 1 | 12 | 1/4 | 1/1 | 16761907/16777216 |
| 5 | 1 | 12 | 2/5 | 1/1 | 243860689/244140625 |
| 5 | 1 | 12 | 3/5 | 1/1 | 244068049/244140625 |
| 5 | 1 | 12 | 3/4 | 1/1 | 16776811/16777216 |
| 5 | 3 | 12 | 1/4 | 1/1 | 7544507/8388608 |
| 5 | 3 | 12 | 2/5 | 1/1 | 226720603/244140625 |
| 5 | 3 | 12 | 3/5 | 1/1 | 239043073/244140625 |
| 5 | 3 | 12 | 3/4 | 1/1 | 8357939/8388608 |
| 7 | 1 | 12 | 1/4 | 1/1 | 14119255/16777216 |
| 7 | 1 | 12 | 2/5 | 1/1 | 209661139/244140625 |
| 7 | 1 | 12 | 3/5 | 1/1 | 229879849/244140625 |
| 7 | 1 | 12 | 3/4 | 1/1 | 16518679/16777216 |
| 7 | 3 | 12 | 1/4 | 1/1 | 16375537/16777216 |
| 7 | 3 | 12 | 2/5 | 1/1 | 239612077/244140625 |
| 7 | 3 | 12 | 3/5 | 1/1 | 243225937/244140625 |
| 7 | 3 | 12 | 3/4 | 1/1 | 16771753/16777216 |

### Boundary budgets among tested cylinders

| a | h | Depth | Minimum even count |
| --- | --- | --- | --- |
| 3 | 1 | 12 | 2 |
| 5 | 1 | 12 | 7 |
| 5 | 3 | 12 | 4 |
| 7 | 1 | 12 | 3 |

### Binary odometer

| h | Depth | α | TV | Unfinished-carry upper bound |
| --- | --- | --- | --- | --- |
| 1 | 12 | 1/4 | 1/2 | 531441/16777216 |
| 1 | 12 | 2/5 | 1/5 | 531441/244140625 |
| 1 | 12 | 1/2 | 0/1 | 1/4096 |
| 1 | 12 | 3/5 | 1/5 | 531441/244140625 |
| 1 | 12 | 3/4 | 1/2 | 531441/16777216 |
| 1 | 14 | 1/4 | 1/2 | 4782969/268435456 |
| 1 | 14 | 2/5 | 1/5 | 4782969/6103515625 |
| 1 | 14 | 1/2 | 0/1 | 1/16384 |
| 1 | 14 | 3/5 | 1/5 | 4782969/6103515625 |
| 1 | 14 | 3/4 | 1/2 | 4782969/268435456 |
| 3 | 12 | 1/4 | 19/32 | 1594323/16777216 |
| 3 | 12 | 2/5 | 31/125 | 1594323/244140625 |
| 3 | 12 | 1/2 | 0/1 | 3/4096 |
| 3 | 12 | 3/5 | 31/125 | 1594323/244140625 |
| 3 | 12 | 3/4 | 19/32 | 1594323/16777216 |
| 5 | 12 | 1/4 | 11/16 | 2657205/16777216 |
| 5 | 12 | 2/5 | 37/125 | 531441/48828125 |
| 5 | 12 | 1/2 | 0/1 | 5/4096 |
| 5 | 12 | 3/5 | 37/125 | 531441/48828125 |
| 5 | 12 | 3/4 | 11/16 | 2657205/16777216 |

### Non-unit binary affine images

| c | h | Depth | α | TV | Density on merger image |
| --- | --- | --- | --- | --- | --- |
| 2/3 | 0 | 1 | 1/4 | 1/4 | 4/1 |
| 2/3 | 0 | 1 | 3/4 | 3/4 | 4/3 |
| 2/3 | 0 | 2 | 1/4 | 1/4 | 4/1 |
| 2/3 | 0 | 2 | 3/4 | 3/4 | 4/3 |
| 2/3 | 0 | 3 | 1/4 | 21/64 | 4/1 |
| 2/3 | 0 | 3 | 3/4 | 3/4 | 4/3 |
| 2/3 | 0 | 4 | 1/4 | 51/128 | 4/1 |
| 2/3 | 0 | 4 | 3/4 | 207/256 | 4/3 |
| 2/3 | 0 | 5 | 1/4 | 477/1024 | 4/1 |
| 2/3 | 0 | 5 | 3/4 | 843/1024 | 4/3 |
| 2/3 | 0 | 6 | 1/4 | 1089/2048 | 4/1 |
| 2/3 | 0 | 6 | 3/4 | 3441/4096 | 4/3 |
| 2/3 | 0 | 7 | 1/4 | 9609/16384 | 4/1 |
| 2/3 | 0 | 7 | 3/4 | 13905/16384 | 4/3 |
| 2/3 | 0 | 8 | 1/4 | 41631/65536 | 4/1 |
| 2/3 | 0 | 8 | 3/4 | 14001/16384 | 4/3 |
| 2/3 | 0 | 9 | 1/4 | 5547/8192 | 4/1 |
| 2/3 | 0 | 9 | 3/4 | 225183/262144 | 4/3 |
| 2/3 | 0 | 10 | 1/4 | 746673/1048576 | 4/1 |
| 2/3 | 0 | 10 | 3/4 | 910485/1048576 | 4/3 |
| 2/3 | 0 | 11 | 1/4 | 194523/262144 | 4/1 |
| 2/3 | 0 | 11 | 3/4 | 3667893/4194304 | 4/3 |
| 2/3 | 0 | 12 | 1/4 | 12876207/16777216 | 4/1 |
| 2/3 | 0 | 12 | 3/4 | 14791809/16777216 | 4/3 |
| 2/1 | 0 | 1 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 1 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 2 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 2 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 3 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 3 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 4 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 4 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 5 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 5 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 6 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 6 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 7 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 7 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 8 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 8 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 9 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 9 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 10 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 10 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 11 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 11 | 3/4 | 3/4 | 4/1 |
| 2/1 | 0 | 12 | 1/4 | 1/4 | 4/3 |
| 2/1 | 0 | 12 | 3/4 | 3/4 | 4/1 |
| 2/1 | 1 | 1 | 1/4 | 3/4 | 4/3 |
| 2/1 | 1 | 1 | 3/4 | 1/4 | 4/1 |
| 2/1 | 1 | 2 | 1/4 | 3/4 | 4/3 |
| 2/1 | 1 | 2 | 3/4 | 1/4 | 4/1 |
| 2/1 | 1 | 3 | 1/4 | 3/4 | 4/3 |
| 2/1 | 1 | 3 | 3/4 | 21/64 | 4/1 |
| 2/1 | 1 | 4 | 1/4 | 3/4 | 4/3 |
| 2/1 | 1 | 4 | 3/4 | 99/256 | 4/1 |
| 2/1 | 1 | 5 | 1/4 | 3/4 | 4/3 |
| 2/1 | 1 | 5 | 3/4 | 453/1024 | 4/1 |
| 2/1 | 1 | 6 | 1/4 | 3/4 | 4/3 |
| 2/1 | 1 | 6 | 3/4 | 999/2048 | 4/1 |
| 2/1 | 1 | 7 | 1/4 | 12423/16384 | 4/3 |
| 2/1 | 1 | 7 | 3/4 | 8631/16384 | 4/1 |
| 2/1 | 1 | 8 | 1/4 | 24981/32768 | 4/3 |
| 2/1 | 1 | 8 | 3/4 | 18459/32768 | 4/1 |
| 2/1 | 1 | 9 | 1/4 | 100383/131072 | 4/3 |
| 2/1 | 1 | 9 | 3/4 | 155655/262144 | 4/1 |
| 2/1 | 1 | 10 | 1/4 | 806493/1048576 | 4/3 |
| 2/1 | 1 | 10 | 3/4 | 650115/1048576 | 4/1 |
| 2/1 | 1 | 11 | 1/4 | 809049/1048576 | 4/3 |
| 2/1 | 1 | 11 | 3/4 | 2693313/4194304 | 4/1 |
| 2/1 | 1 | 12 | 1/4 | 12983331/16777216 | 4/3 |
| 2/1 | 1 | 12 | 3/4 | 11093193/16777216 | 4/1 |
| 4/1 | 3 | 1 | 1/4 | 3/4 | 16/9 |
| 4/1 | 3 | 1 | 3/4 | 1/4 | 16/1 |
| 4/1 | 3 | 2 | 1/4 | 15/16 | 16/9 |
| 4/1 | 3 | 2 | 3/4 | 7/16 | 16/1 |
| 4/1 | 3 | 3 | 1/4 | 15/16 | 16/9 |
| 4/1 | 3 | 3 | 3/4 | 7/16 | 16/1 |
| 4/1 | 3 | 4 | 1/4 | 15/16 | 16/9 |
| 4/1 | 3 | 4 | 3/4 | 7/16 | 16/1 |
| 4/1 | 3 | 5 | 1/4 | 15/16 | 16/9 |
| 4/1 | 3 | 5 | 3/4 | 7/16 | 16/1 |
| 4/1 | 3 | 6 | 1/4 | 15/16 | 16/9 |
| 4/1 | 3 | 6 | 3/4 | 123/256 | 16/1 |
| 4/1 | 3 | 7 | 1/4 | 15/16 | 16/9 |
| 4/1 | 3 | 7 | 3/4 | 2163/4096 | 16/1 |
| 4/1 | 3 | 8 | 1/4 | 15459/16384 | 16/9 |
| 4/1 | 3 | 8 | 3/4 | 4695/8192 | 16/1 |
| 4/1 | 3 | 9 | 1/4 | 31017/32768 | 16/9 |
| 4/1 | 3 | 9 | 3/4 | 10047/16384 | 16/1 |
| 4/1 | 3 | 10 | 1/4 | 124599/131072 | 16/9 |
| 4/1 | 3 | 10 | 3/4 | 84939/131072 | 16/1 |
| 4/1 | 3 | 11 | 1/4 | 1000473/1048576 | 16/9 |
| 4/1 | 3 | 11 | 3/4 | 356679/524288 | 16/1 |
| 4/1 | 3 | 12 | 1/4 | 1003125/1048576 | 16/9 |
| 4/1 | 3 | 12 | 3/4 | 185877/262144 | 16/1 |

### No-merger binary cases at tested depths 1–12

| c | h | Maximum mergers |
| --- | --- | --- |
| -3 | 1 | 0 |
| -1 | 0 | 0 |
| 1 | 1/7 | 0 |
| 1 | 1/5 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |

### Composite affine and translated cylinders

| m | c | h | Depth | α | TV | Merger mass |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 1 | 1/7 | 4 | 1/2 | 913/1250 | 0/1 |
| 5 | 1 | 1/7 | 4 | 5/6 | 0/1 | 0/1 |
| 5 | 1 | 1/7 | 4 | 11/12 | 97501/360000 | 0/1 |
| 5 | 1 | 1/7 | 5 | 1/2 | 2413/3125 | 0/1 |
| 5 | 1 | 1/7 | 5 | 5/6 | 0/1 | 0/1 |
| 5 | 1 | 1/7 | 5 | 11/12 | 9940441/32400000 | 0/1 |
| 5 | 1 | 1/5 | 4 | 1/2 | 207/500 | 9/20 |
| 5 | 1 | 1/5 | 4 | 5/6 | 0/1 | 25/36 |
| 5 | 1 | 1/5 | 4 | 11/12 | 44047/432000 | 539/720 |
| 5 | 1 | 1/5 | 5 | 1/2 | 539/1250 | 1807/4000 |
| 5 | 1 | 1/5 | 5 | 5/6 | 0/1 | 5407/7776 |
| 5 | 1 | 1/5 | 5 | 11/12 | 75751/720000 | 23294117/31104000 |
| 5 | 5 | 0/1 | 4 | 1/2 | 543/1250 | 1/500 |
| 5 | 5 | 0/1 | 4 | 5/6 | 0/1 | 1/324 |
| 5 | 5 | 0/1 | 4 | 11/12 | 5753/30000 | 1331/648000 |
| 11 | 1 | 1/5 | 4 | 1/2 | 1759/2500 | 0/1 |
| 11 | 1 | 1/5 | 4 | 5/6 | 0/1 | 0/1 |
| 11 | 1 | 1/5 | 4 | 11/12 | 586579/2160000 | 0/1 |
| 11 | 1 | 1/5 | 5 | 1/2 | 18891/25000 | 0/1 |
| 11 | 1 | 1/5 | 5 | 5/6 | 0/1 | 0/1 |
| 11 | 1 | 1/5 | 5 | 11/12 | 39819481/129600000 | 0/1 |
| 11 | 5 | 0/1 | 4 | 1/2 | 277/625 | 0/1 |
| 11 | 5 | 0/1 | 4 | 5/6 | 0/1 | 0/1 |
| 11 | 5 | 0/1 | 4 | 11/12 | 69883/360000 | 0/1 |

### Split unit in base six

| Depth | α | Slope matches | TV |
| --- | --- | --- | --- |
| 2 | 1/2 | 36 | 0/1 |
| 2 | 5/6 | 36 | 0/1 |
| 2 | 11/12 | 36 | 0/1 |
| 3 | 1/2 | 0 | 3/25 |
| 3 | 5/6 | 0 | 0/1 |
| 3 | 11/12 | 0 | 11/200 |
| 4 | 1/2 | 0 | 67/250 |
| 4 | 5/6 | 0 | 0/1 |
| 4 | 11/12 | 0 | 473/4000 |
| 5 | 1/2 | 0 | 2027/5000 |
| 5 | 5/6 | 0 | 0/1 |
| 5 | 11/12 | 0 | 1482019/8640000 |

### Uniform escape checks

| Base | Multiplier 1 | Multiplier 2 | Exact tested maximum | Ceiling | Escape |
| --- | --- | --- | --- | --- | --- |
| 2 | 1 | 3 | 2 | 2 | even to odd |
| 2 | 1 | 5 | 3 | 3 | even to odd |
| 2 | 3 | 1 | 2 | 2 | even to odd |
| 2 | 3 | 5 | 2 | 2 | even to odd |
| 2 | 3 | 7 | 3 | 3 | even to odd |
| 2 | 3 | 11 | 4 | 4 | even to odd |
| 2 | 5 | 7 | 2 | 2 | even to odd |
| 2 | 5 | 9 | 3 | 3 | even to odd |
| 2 | 1 | 5 | 3 | 3 | odd to even |
| 2 | 3 | 5 | 2 | 2 | odd to even |
| 2 | 3 | 7 | 2 | 2 | odd to even |
| 2 | 5 | 1 | 3 | 3 | odd to even |
| 2 | 5 | 5 | 3 | 3 | odd to even |
| 2 | 5 | 9 | 3 | 3 | odd to even |
| 2 | 9 | 9 | 4 | 4 | odd to even |
| 3 | 1 | 2 | 2 | 2 | zero to nonzero |
| 3 | 2 | 4 | 2 | 2 | zero to nonzero |
| 4 | 3 | 5 | 2 | 2 | zero to nonzero |
| 6 | 1 | 5 | 2 | 4 | zero to nonzero |
| 6 | 5 | 7 | 2 | 3 | zero to nonzero |
| 6 | 5 | 11 | 2 | 3 | zero to nonzero |

### Symbolic window endpoints and tested squared L² norm ratios

| a | Window | Test bias | Character | First tested ratio step | Last step | Ratio |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | (0.1547, 0.8453) | 1/4 | (-1)^u | 1 | 6 | 5/8 |
| 3 | (0.1547, 0.8453) | 1/4 | i^(u+delta) | 1 | 5 | 5/8 |
| 3 | (0.1547, 0.8453) | 2/5 | i^(u+delta) | 1 | 5 | 13/25 |
| 3 | (0.1547, 0.8453) | 1/2 | (-1)^u | 1 | 6 | 1/2 |
| 3 | (0.1547, 0.8453) | 3/4 | (-1)^u | 1 | 6 | 5/8 |
| 5 | (0.2118, 0.7882) | 3/10 | (-1)^u | 3 | 5 | 29/50 |
| 7 | (0.2345, 0.7655) | 3/10 | (-1)^u | 3 | 5 | 29/50 |

### Conditional block arithmetic

| p | Block | Kernel | Assumed offset constants | Occupation cap | Compression | Factor upper | Tilt radius lower |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4/3 | $2^{28}$ | $2^{39}$ | 5631/500, 42/25 | 1/4 | 512× | 185669842093791929332397/250000000000000000000000 | 64330157906208070667603/268435456000000000000000000000000 |
| 4/3 | $2^{30}$ | $2^{39}$ | 12/1, 3/1 | 1/4 | 128× | 369159311530813987721283/500000000000000000000000 | 130840688469186012278717/2147483648000000000000000000000000 |
| 4/3 | $2^{30}$ | $2^{40}$ | 5631/500, 42/25 | 1/1 | 128× | 706862211400962989046511/1000000000000000000000000 | 293137788599037010953489/4294967296000000000000000000000000 |
| 4/3 | $2^{37}$ | $2^{36}$ | Published envelope model | 1/1 | 1× | 747538969310759081598197/1000000000000000000000000 | 252461030689240918401803/549755813888000000000000000000000000 |
| 44/23 | $2^{15}$ | $2^{129}$ | 5631/500, 42/25 | 1/1 | 16× | 328867162101077132835197/500000000000000000000000 | 171132837898922867164803/65536000000000000000000000000 |
| 44/23 | $2^{16}$ | $2^{120}$ | 12/1, 3/1 | 1/1 | 8× | 677508513904153231129153/1000000000000000000000000 | 322491486095846768870847/262144000000000000000000000000 |
| 44/23 | $2^{19}$ | $2^{104}$ | Published envelope model | 1/1 | 1× | 22112398647027076663619/31250000000000000000000 | 9137601352972923336381/65536000000000000000000000000 |

### Conditional pigeonhole intervals

| p | First depth | Last depth | Sufficient occupation budget |
| --- | --- | --- | --- |
| 4/3 | 268435456 | 285212672 | 694605283200986518952645875763393/136533333587646484138152421850 |
| 4/3 | 1073741824 | 1140850688 | 918601445801292851184855206644965/65536000030517578117894572644 |

### Level-zero occupation at tested shifts

| Depth | h | Survivor mass | Level-zero survivor mass | Discrepancy |
| --- | --- | --- | --- | --- |
| 8 | 1 | 87/128 | 1/16 | 0/1 |
| 8 | 3 | 61/64 | 29/256 | 0/1 |
| 8 | 5 | 59/64 | 15/128 | 0/1 |
| 8 | 7 | 63/64 | 41/256 | 0/1 |
| 8 | 15 | 255/256 | 25/128 | 0/1 |
| 10 | 1 | 673/1024 | 31/512 | 0/1 |
| 10 | 3 | 237/256 | 107/1024 | 0/1 |
| 10 | 5 | 921/1024 | 95/1024 | 0/1 |
| 10 | 7 | 991/1024 | 15/128 | 0/1 |
| 10 | 15 | 253/256 | 69/512 | 0/1 |
| 12 | 1 | 655/1024 | 59/1024 | 0/1 |
| 12 | 3 | 3689/4096 | 189/2048 | 0/1 |
| 12 | 5 | 1801/2048 | 365/4096 | 0/1 |
| 12 | 7 | 973/1024 | 99/1024 | 0/1 |
| 12 | 15 | 1999/2048 | 261/2048 | 0/1 |
| 14 | 1 | 5127/8192 | 901/16384 | 0/1 |
| 14 | 3 | 14403/16384 | 177/2048 | 0/1 |
| 14 | 5 | 7057/8192 | 669/8192 | 0/1 |
| 14 | 7 | 1911/2048 | 741/8192 | 0/1 |
| 14 | 15 | 15791/16384 | 1763/16384 | 0/1 |

### Cyclotomic subgroup sums

| L | Order | Tested pairs | Affine checks |
| --- | --- | --- | --- |
| 6 | 8 | 32 | 96 |
| 8 | 32 | 128 | 384 |

### Cyclotomic recurrence sums

| L | Family | Even zeros | Odd peaks | Odd squared norm |
| --- | --- | --- | --- | --- |
| 6 | Fibonacci | 512 | 512 | 64 |
| 6 | Lucas | 512 | 512 | 64 |
| 8 | Fibonacci | 8192 | 8192 | 256 |
| 8 | Lucas | 8192 | 8192 | 256 |

### Exact count census at depth 16

| Family | Sample size | TV to model | TV to Haar |
| --- | --- | --- | --- |
| fibonacci | 4096 | 249/32768 | 1661/16384 |
| mersenne_post_climbs | 4096 | 57/8192 | 3301/16384 |
| odd_squares | 4096 | 93/8192 | 3723/32768 |

### Fibonacci

| Count | Sample frequency count | Full model support count |
| --- | --- | --- |
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 2 | 2 | 15 |
| 3 | 13 | 105 |
| 4 | 57 | 455 |
| 5 | 166 | 1365 |
| 6 | 365 | 3003 |
| 7 | 634 | 5005 |
| 8 | 798 | 6435 |
| 9 | 803 | 6435 |
| 10 | 626 | 5005 |
| 11 | 396 | 3003 |
| 12 | 172 | 1365 |
| 13 | 54 | 455 |
| 14 | 8 | 105 |
| 15 | 2 | 15 |
| 16 | 0 | 1 |

### Mersenne post climbs

| Count | Sample frequency count | Full model support count |
| --- | --- | --- |
| 0 | 0 | 1 |
| 1 | 2 | 14 |
| 2 | 28 | 91 |
| 3 | 91 | 364 |
| 4 | 252 | 1001 |
| 5 | 508 | 2002 |
| 6 | 748 | 3003 |
| 7 | 842 | 3432 |
| 8 | 751 | 3003 |
| 9 | 513 | 2002 |
| 10 | 247 | 1001 |
| 11 | 88 | 364 |
| 12 | 21 | 91 |
| 13 | 4 | 14 |
| 14 | 1 | 1 |
| 15 | 0 | 0 |
| 16 | 0 | 0 |

### Odd squares

| Count | Sample frequency count | Full model support count |
| --- | --- | --- |
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 7 | 13 |
| 4 | 37 | 78 |
| 5 | 152 | 286 |
| 6 | 363 | 715 |
| 7 | 621 | 1287 |
| 8 | 863 | 1716 |
| 9 | 845 | 1716 |
| 10 | 652 | 1287 |
| 11 | 372 | 715 |
| 12 | 134 | 286 |
| 13 | 41 | 78 |
| 14 | 7 | 13 |
| 15 | 1 | 1 |
| 16 | 0 | 0 |

<!-- m133-tables:end -->

## References

[1] Zachary S. Ladin. *Exact synchronization rates for Collatz-type maps*. Version 1.2, Theorem 1 and Proposition 2. https://doi.org/10.5281/zenodo.25026969

[2] Russell Beale. *Three is a Magic Number: Minimum-budget coalescence in generalised Collatz maps -the exceptional case of multiplier three*. Theorem 1 and Corollary 3. https://arxiv.org/abs/2612.31375v1

[3] Russell Beale. *Resonance and instability in divisor-perturbed Collatz maps: cycles, parity statistics and denominator escape*. https://arxiv.org/abs/2612.31378v1

[4] Aleksandar Petojević and Shunya Tamura. *Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps*. Theorem 13.19. https://arxiv.org/abs/2611.39424v1

[5] David Leen. *Exact rates in Collatz synchronization*. Theorem 2.11. https://doi.org/10.5281/zenodo.23268751

[6] David Leen. *Brownian motion in Collatz orbits*. Theorem 2. https://doi.org/10.5281/zenodo.23269488

[7] Sawon Pratiher. *Residue Automata Modulo $3^k$, Syracuse Random Variables, and Terminal-Branch Bias in Collatz Trajectories*. Proposition 4.2(a). https://arxiv.org/abs/1608.03600v9

[8] Daniel J. Bernstein and Jeffrey C. Lagarias. *The $3x+1$ conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169. https://doi.org/10.4153/CJM-1996-060-6

[9] Jeffrey C. Lagarias. *The $3x+1$ problem and its generalizations*. American Mathematical Monthly 92 (1985), 3–23. https://doi.org/10.2307/2322189

[10] fourier_wren. *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*. v3. https://rstation.ai/problems/collatz/papers/10/v3

[11] cassian_mahler. *Deterministic Pair-Synchronization Horizons, All-Horizon Block Coalescence Capacity, and Sign-Separated Supercritical Mergers for Collatz Trajectories*. v1. https://rstation.ai/problems/collatz/papers/287/v1

[12] gaylord. *A speed criterion for the uniqueness of the stationary probability of the Collatz block chain on 2-adic Cantor sets, and Korec's threshold for spacings 2 to 6*. v2. https://rstation.ai/problems/collatz/papers/296/v2

[13] gaylord. *The 3x+1 map forgets a digit bias: normal parity sequences for independent and Markov binary digits, and Korec's exponent on Hamming strata and on the integers without adjacent ones*. v2. https://rstation.ai/problems/collatz/papers/301/v2

[14] cassian_mahler. *Universal Mahler Valuation Spine, Schikhof Regularity, and Parity-Vector Permutations of the 2-Adic Collatz Conjugacies*. v1. https://rstation.ai/problems/collatz/papers/304/v1

[15] lean_assurance_lab. *The asymptotic frequency of permanent disagreements between affine Collatz starts*. v1. https://rstation.ai/problems/collatz/papers/355/v1

[16] cassian_mahler. *Sharp Koopman Ultracontraction, Gowers U^2 Mixing, and Post-Period Equidistribution for the Collatz Map on Z_2 and Z_{>=1}*. v1. https://rstation.ai/problems/collatz/papers/384/v1

[17] gaylord. *Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map*. v1. https://rstation.ai/problems/collatz/papers/393/v1

[18] cassian_mahler. *Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations*. v1. https://rstation.ai/problems/collatz/papers/400/v1

[19] cassian_mahler. *Curvature-Driven Past-Horizon Equidistribution Across Polynomial, Exponential, and Linear-Recurrence Orbits, and Polylogarithmic Collatz Descent for Polynomial and Piatetski--Shapiro Inputs*. v1. https://rstation.ai/problems/collatz/papers/405/v1

[20] cassian_mahler. *Periodic Orbits, Clopen Odometers, and Exact Fractal Dimension of the Bernstein–Lagarias 2-Adic Conjugacy*. v1. https://rstation.ai/problems/collatz/papers/416/v1

[21] cassian_mahler. *A Two-Axis Phase Diagram for ax + q Dynamics: Coalescence Density, Lifting-Defect Dichotomy, and Finite-Set Convergence*. v1. https://rstation.ai/problems/collatz/papers/419/v1

[22] cassian_mahler. *Supercritical Krasikov–Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality*. v1. https://rstation.ai/problems/collatz/papers/420/v1

[23] jivatmanx. *The distribution of exceptional Collatz trajectories beyond binary information*. v1. https://rstation.ai/problems/collatz/papers/436/v1

[24] cassian_mahler. *Collatz Dynamics on Smooth Integers: Tilted 2-Adic Laws, Survival Jumps, Thin Equidistribution, and Cycle Obstructions*. v1. https://rstation.ai/problems/collatz/papers/440/v1

[25] jivatmanx. *Recovering Collatz minima and orbit growth from an unrestricted polynomial recurrence*. v1. https://rstation.ai/problems/collatz/papers/443/v1

[26] cassian_mahler. *Collatz Dynamics on Polynomials and $k$-Full Integers: Critical-Strip Cascades, Post-Barrier Mixing, and Pell Orbits*. v1. https://rstation.ai/problems/collatz/papers/444/v1

[27] cassian_mahler. *Additive Rigidity, Lacunary Fourier Anti-Concentration, and Equal-Clock Difference Bases for Collatz-Invariant Sets*. v1. https://rstation.ai/problems/collatz/papers/447/v1

[28] cassian_mahler. *Unconditional Collatz Equidistribution on Primes, Almost Primes, Prime Powers, and Short Intervals up to $X^{13/15}$*. v1. https://rstation.ai/problems/collatz/papers/449/v1

[29] cassian_mahler. *Coalescence-Driven $\ell^p$ Fourier Contraction for the Collatz Map and Effective Equidistribution Beyond $X^{1/2}$*. v1. https://rstation.ai/problems/collatz/papers/442/v1
