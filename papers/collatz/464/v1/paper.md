# Exact Rational Pantograph Coordinates, Irrational-Phase Non-Compactness, and Macroscopic Large Deviations for Rational Collatz Cycle Minima and Garner Discrepancies

## 1. Introduction

How large can the minimum of a positive rational Collatz cycle be at fixed length and odd count? How does the same parity-word sum control first descent, and which features of its half-line model can be certified? We give an all-multiplier Christoffel extremum, an irrational-slope limit, rational operator inequalities with two-sided growth thresholds, the exact conditioned free energy and a full macroscopic large-deviation principle, and an exact congruence for repeated blocks at their own closing denominator.

Halbeisen and Hungerbühler [4] give the binary-word min–max framework. In Theorem 7.3 of [10], Fernández and Ibáñez prove at multiplier three that Christoffel words uniquely maximize their rotation-minimized numerator $C_{\min}$, and give $x_{\min}\le 1/(2^{L/k}-3)$ when $L/k>\log_2 3$. Section 1 of [1] gives the mechanical-word limit $A_D/W\to1/(2\ln 2)$ for their discrepancy statistic $A_D$ and odd count $W$. Theorem 2 of [16] gives the same constant as a Sturmian ratio to the classical cycle-minimum bound. In the vanishing-positive-gap scaling these yield the established ceiling $c_{\mathrm{Sturm}}^{(3)}=1/(6\ln 3)$. Theorem 1 extends discrete Christoffel uniqueness and the limit $1/(2a\ln a)$ to every odd multiplier $a\ge3$, proves the same limiting value for the proper-prefix maximizer with odd positions $\lfloor m\log_2 a\rfloor$, and gives both exact equality at a proper-prefix bridge and a periodic-minimum sandwich for every positive-denominator cyclic class. The question in Section 9 of [10] about unbounded integer orbits has a different scope. Knight [11] identifies upper Christoffel patterns with high cycles and proves their non-integrality in the nontrivial regime.

The normalized cycle-minimum bracket and uniform subcritical upper tail $\Pr\{A_D\ge s\}\le C e^{-cs}$ for some $c>0$ are established by [1], for their rational-slope bridge statistic $A_D$. The exact relation to the coefficient-height numerator is derived in Theorem 1. The earlier subcritical continuum Lyapunov rates $3/100$ at multiplier three and $5/128$ at multiplier five come from [2], using source tilts of the Syracuse and reversed walks. In the small-closing-gap normalization their rates are numerically below our bounded-function lower endpoints by factors $21$ and $1568/25$, respectively. We also supply upper endpoints for bounded-function growth. The spectral distinction matters because the walk has a deterministic phase and the proposed Hilbert–Schmidt argument fails on the weighted half-line space.

Terras [5] and Garner [6] study equality of the coefficient and actual stopping times. Rozier and Terracol [12] formulate the equivalent condition in terms of paradoxical sequences. Their Section 2 asks for a finer description of the remainder $E_j(n)$ as a function of length $j$ and odd count. We obtain cutoffs and a quantitative upper bound on the first-coefficient-exit slice. The general fixed-weight remainder distribution remains open. Lagarias [14] develops the rational-cycle arithmetic and formulates the numerator equidistribution question. The decoupled modulus $3^b-2^b$ counterexamples to his Conjecture (4.2) in [3] motivate the exact closing-modulus identity in Theorem 5.

### Notation and conventions

| Symbol | Meaning |
| --- | --- |
| $a,\alpha$ | Odd multiplier $a\ge3$ and $\alpha=\log_2 a$. |
| $L,k,w$ | Word length, odd count and chronological parity word. |
| $j_t,S_t$ | Odd count before step $t$, and coefficient height $S_t=\alpha j_t-t$. |
| $\delta,M_a$ | Logarithmic closing gap $L-k\alpha$ and signed closing denominator $2^L-a^k$. |
| $N_a(w)$ | Integer numerator of the affine contribution of a word. |
| $\Sigma_a,\Sigma_{a,+}$ | Scaled least cycle point for $M_a>0$, and normalized numerator at a specified proper-prefix bridge. |
| $p_a,q_a,u_a$ | Up-step probability $1/\alpha$, down-step probability $1-p_a$, and up-step size $\alpha-1$. |
| $\lambda,\lambda_c^{(a)}$ | Real tilt and onset of exponential growth of the killed operator on bounded measurable functions. |
| $\Lambda_a,I_a$ | Conditioned free energy of $\Sigma_a$ and its convex conjugate, with natural logarithms. |
| Proper-prefix bridge | $S_t\ge0$ for $0\le t<L$; the terminal height $S_L$ can have either sign. |
| $\ln,\log_2$ | Natural and base-two logarithms. |

### Contribution overview

| Topic | Established baseline | Advance here (classification) |
| --- | --- | --- |
| Cycle minima | **Established**. Binary-word min–max [4], normalized bracket and subcritical tail [1]. | **Sharpening / extension**. Exact equality at a proper-prefix bridge and a periodic-minimum sandwich for every positive-denominator cyclic class. |
| Balanced words | **Established**. Christoffel uniqueness at three [10], the mechanical-word limit [1], [16], and the non-integrality theorem for high cycles [11]. | **Sharpening / extension**. Exact numerator extremality for all odd multipliers and the common irrational-slope limit for the two maximizers. |
| Half-line growth | **Established**. Lyapunov floors [2], classical functional-differential equations [7], renewal pinning [8], [13], and killed random walks [9]. | **New theorem**. Rational pointwise brackets for bounded-function growth and a phase obstruction to compactness and spectral isolation. |
| Macroscopic deviations | **Established**. Uniform exponential upper bounds [1], [2]. | **New theorem**. Exact conditioned free energy at all real tilts and a full two-sided large-deviation principle via bridge concatenation. |
| Garner discrepancies | **Established**. Coefficient stopping [5], [6] and paradoxical sequences with remainder $E_j$ [12]. | **Sharpening / extension**. The negative-sign dominance, positive-sign exact cutoff, and an upper bound on the eligible first-exit residue fraction. |
| Residues at closing length | **Established**. The decoupled non-equidistribution construction [3]. | **New theorem**. A length-shift congruence for repeated blocks and exact doubled-word counts at divisor $499$. |

The dynamical conclusions here concern rational cycles and coefficient-first-exit words. A positive integer cycle must satisfy the further arithmetic condition $(2^L-3^k)\mid N_3(w)$. Eliahou [15] studies lower bounds on the lengths of nontrivial positive integer cycles. The large-deviation principle concerns macroscopic minima along vanishing-positive-gap sequences. It gives no prevalence estimate for integer cycles as a class. The results leave open nontrivial positive integer cycles and pointwise convergence on $\mathbb Z_{\ge1}$.

## 2. Theorem 1. Rotation, the exact bracket and the Sturmian ceiling

Let $a\ge3$ be odd and $1\le k\le L$. Write $t_m$ for the location of odd step $m$, with zero-based indices. Applying the branches $x\mapsto x/2$ and $x\mapsto (ax+1)/2$ in word order gives the affine map
$$
x\longmapsto \frac{a^k x+N_a(w)}{2^L},\qquad
N_a(w)=\sum_{m=0}^{k-1}2^{t_m}a^{k-m-1}.
\tag{1}
$$
Indeed, append an even step to double the common denominator and preserve the numerator, and append an odd step to multiply the old numerator by $a$ and add the old denominator. Starting from denominator one proves Equation (1) by induction.

The fixed point is $N_a(w)/M_a$. Its denominator is odd, and its numerator modulo two equals the first bit of $w$. To verify the latter, only the term with $t_0=0$, when present, contributes an odd numerator. The next branch sends this point to the fixed point of the rotated word by cyclic composition. Thus every prescribed bit is the parity of its corresponding rational point in the ring of rationals with odd denominator. For $M_a>0$ every point is positive. For $M_a<0$ every point is negative, and minimization of the numerical cycle point would correspond to maximizing the numerator.

**Theorem 1.** If a positive-denominator class has a proper-prefix bridge, it has exactly one such starting position and $\Sigma_a=\Sigma_{a,+}$. For every class with $\delta>0$, let $\tilde w$ be any rotation whose starting position minimizes the periodic height $(L/k)j_t-t$. Then $\Sigma_a(w)\le C(\tilde w)\le2^\delta\Sigma_a(w)$, where $C(w)=N_a(w)/a^k$. With a signed terminal gap, a proper-prefix bridge obeys $t_m\le\lfloor m\alpha\rfloor$. When the word with these odd positions fits in $L$ and $L-1\le k\alpha$, it is the unique bridge maximizer. Independently of bridge existence, the word with odd positions $\lfloor mL/k\rfloor$ uniquely maximizes $\min_{\text{rotations}}N_a$ up to rotation. Along $k\to\infty$ and $0<\delta\to0$, the normalized cycle minimum of this extremizer divided by $L$ tends to $1/(2a\ln a)$. The same limit holds for the proper-prefix maximizer divided by $L$ along feasible near-critical slices with $k/L\to1/\alpha$.

**Proof of the rotation statement.** Write $C(w)=N_a(w)/a^k$, so that by Equation (1), $C(w)=a^{-1}\sum_t w_t2^{-S_t}$. At a proper-prefix index $r$, split this sum into $A_r$ from $t<r$ and $B_r$ from $t\ge r$. In the rotation starting at $r$, the height at an old index $t\ge r$ is $S_t-S_r$. At an old index $t<r$ it is $S_t+S_L-S_r$. Consequently
$$
C(\operatorname{rot}_r w)=2^{S_r}\bigl(B_r+2^\delta A_r\bigr).
\tag{2}
$$
For a proper-prefix bridge, $r=0$ gives $C(w)=\Sigma_{a,+}$. Equation (2) gives $C(\operatorname{rot}_r w)\ge C(w)$ for every $r$ since $S_r\ge0$ and $\delta>0$. Thus $\Sigma_a=\min_r C(\operatorname{rot}_r w)=\Sigma_{a,+}$. If two distinct starting positions gave bridges, each of the two complementary nonempty arcs would have nonnegative height increment, since each is a proper prefix of one bridge. Their sum is $-\delta<0$, a contradiction. In particular the bridge cannot be imprimitive.

For any cyclic class choose a starting position minimizing the height $(L/k)j_t-t$. This height has period $L$ and total increment zero, so all the rational-slope heights of the rotation $\tilde w$ are nonnegative, including across the join. Therefore $S_s(\tilde w)=((L/k)j_s-s)-(\delta/k)j_s\ge-\delta$ for $0\le s<L$. By Equation (2), since $A_s,B_s\ge0$ and $\delta>0$, each $C(\operatorname{rot}_s\tilde w)$ is at least $2^{-\delta}(A_s+B_s)=2^{-\delta}C(\tilde w)$. Minimizing over $s$ and using $\Sigma_a(w)\le C(\tilde w)$ gives the universal sandwich
$$
\Sigma_a(w)\le C(\tilde w)\le 2^\delta\Sigma_a(w).
\tag{3}
$$

For comparison with [1], now take $a=3$ and put $\Delta=\delta\ln 2$, $D_t=j_t-tk/L$, and $d_*=\min_jD_j$. Their statistic is $A_D=\sum_{j=0}^{L-1}w_j3^{-(D_j-d_*)}$. The discrepancies extend periodically since $D_L=D_0=0$. For the rotation at $s$ the coefficient height at time $i$ is $\alpha(D_{s+i}-D_s)-i\delta/L$. Thus its normalized numerator is
$$
\frac{3^{D_s-d_*}}{3}\sum_{i=0}^{L-1}w_{s+i}3^{-(D_{s+i}-d_*)}e^{i\Delta/L}.
$$
In this formula $i$ in the real exponential is the time index. For every $s$ the prefactor is at least $1/3$ and the exponential factors are between $1$ and $e^\Delta$. Choosing $s$ with $D_s=d_*$ for the upper bound proves $A_D/3\le\Sigma_3\le e^\Delta A_D/3$, or $A_D/(3(e^\Delta-1))\le x_{\min}\le A_D/(3(1-e^{-\Delta}))$. At a rational-slope minimum $s$, dropping the real-exponential factors gives the rational-slope reward $A_D/3$. At positive gap the coefficient-height sum in Equation (4) uses a different slope. The two rewards agree in normalization in the zero-gap limit in the sense of this multiplicative comparison.

Bridge existence is a genuine restriction. With $\delta>0$, the final step must be down, so $\delta\le1$ is necessary. Even on $(L,k)=(13,8)$ the census shows $85$ bridges among $99$ cyclic classes. The length-$13$ word $1111100011100$ has no bridge rotation. One can check this with the integer condition $a^{j_t}\ge2^t$ at all proper prefixes, or use the certified counts and the uniqueness just proved to see that there must be classes without a bridge.

**Proof of the two extrema.** Before odd step $m$ the height is $m\alpha-t_m$. Its nonnegativity implies the bound on $t_m$. The positions $\lfloor m\alpha\rfloor$ are strictly increasing because $\alpha>1$. Between successive odd positions the prefix count is constant up to the next odd step, so the minimum height on that segment occurs immediately before that next odd step. The height after the last odd step is nonnegative through $L-1$ by the condition $L-1\le k\alpha$. This proves feasibility. Each term $2^{t_m}a^{-m-1}$ increases strictly with $t_m$. This proves uniqueness and the bridge maximum
$$
\Sigma_{a,+}(w_{\mathrm{Sturm}})=\frac{1}{a}\sum_{m=0}^{k-1}2^{-\{m\alpha\}}.
\tag{4}
$$

For the circular extremum put $b=L/k$ and use the periodic height $bj_t-t$, which returns to zero after one period. Choose any minimum of this height over proper prefixes. Rotating to it makes all prefixes nonnegative, including across the join since the period increment is zero. Hence in that rotation $t_m\le\lfloor mb\rfloor$. The same termwise comparison bounds the minimum numerator by the numerator for exactly these positions, and equality forces the chosen rotation to have those positions. To check that this candidate attains the bound, extend its positions by $t_{m+k}=L+t_m$. Rotating to an odd position $t_j$ gives new odd locations $\lfloor(j+m)b\rfloor-\lfloor jb\rfloor\ge\lfloor mb\rfloor$. Each such rotated numerator is therefore at least the candidate numerator. Rotating to a zero gives a numerator $2^d$ times the numerator at the next odd step, where $d$ is the number of initial zeros. This follows from the even-branch fixed-point rotation, or directly from Equation (1). This proves the maximum and uniqueness, also when the maximizing word is a power of a shorter one. At $a=3$ the numerator and $C_{\min}$ in Theorem 7.3 of [10] agree with Equation (1) and its rotation minimum. That theorem already proves discrete Christoffel uniqueness at three.

**Proof of the Weyl limit.** The number $\alpha$ is irrational, since $\alpha=h/d$ would imply $a^d=2^h$ for positive integers $h,d$. For every nonzero integer $\ell$, the geometric sum of $e^{2\pi i\ell m\alpha}$ over $0\le m<k$, divided by $k$, has absolute value at most $2/(k|1-e^{2\pi i\ell\alpha}|)$. It tends to zero. By approximation of continuous periodic functions by trigonometric polynomials these empirical measures converge to uniform measure. The function $2^{-s}$ on $[0,1)$ has a single jump after identifying the endpoints, so continuous upper and lower approximations supported outside a shrinking arc at the jump give the same limiting average. Its integral is $1/(2\ln 2)$. In Equation (4) this gives $\Sigma_{a,+}/k\to1/(2a\ln 2)$, and multiplying by $k/L\to1/\alpha$ gives
$$
c_{\mathrm{Sturm}}^{(a)}=\frac{1}{2a\ln a}.
\tag{5}
$$
At multiplier three, Section 1 of [1] records $A_D/W\to1/(2\ln 2)$ for mechanical words, and Theorem 2 of [16] obtains the same factor as a ratio to the classical bound for the Sturmian minimum. With $W=k$ and $\delta\to0$, the comparison with $A_D$ above gives the established length-normalized ceiling $1/(6\ln 3)$. The Weyl calculation in Equation (5) gives the general odd-$a$ limit for the proper-prefix maximizer. Such positive gaps approaching zero occur because irrational rotation visits arbitrarily small intervals immediately below one. For the Christoffel positions at rational slope $b$, the fractional parts $\{mb\}$ visit each point of the uniform grid of denominator $k/\gcd(L,k)$ equally often. This denominator tends to infinity when $b\to\alpha$, since the numerator and denominator of a reduced rational in a bounded interval cannot stay bounded and approach an irrational number. Their Riemann sums for $2^{-s}$ converge to the same integral. The exact summands are $2^{m(b-\alpha)}2^{-\{mb\}}/a$. Their first factors lie between $1$ and $2^\delta$, which tends to $1$ in the asserted regime. This completes the proof.

## 3. Theorem 2. Pantograph coordinates and universal growth bounds

### Proof roadmap

Convert the two shifts to rational dilations, solve the free equation by its coefficient recurrence, and trace the one-sided jump at the killed boundary. Use almost-sure killing for the Green identity, bounded test functions and return cycles for global growth bounds, and the lattice Green columns for the surrogate threshold.

| Part | Parameter domain | Conclusion |
| --- | --- | --- |
| Operator | $0<t\le1$ | The expansion branch is enabled exactly on $0<t\le1/2$. |
| Free series | $\lambda>0$ and $\psi(0)=1$ | The boundary-free solution has entire order one. |
| Dyadic jumps | A positive eigenfunction has one-sided limits at the dyadic points, is continuous from below at $1$, and is continuous at every $(2/a)2^{-k}$ for $k\ge1$ | The dyadic jump at $2^{-k}$ equals $(q_a/\rho)^k\psi(1)$. |
| Positive threshold | All odd $a\ge3$ | $\lambda_c^{(a)}>0$. |
| Growth lower bound | $0<p_a<1/16$ | $\lambda_c^{(a)}\ge a\ln((1-4\sqrt{p_a})/p_a)$. |
| Growth upper bound | All odd $a\ge3$ | $\lambda_c^{(a)}\le2a\ln(1/p_a)$. |
| Integral conservation | Bounded $h$ with $\mathcal L_\lambda h=h$ and $1-h$ integrable | Equation (11) holds. |
| Lattice Green column | Up step $m-1$, $m\ge2$, $0\le j\le m-1$ and $q=1-1/m$ | $G_1(n,j)=q^{-(j+1)}$ for $n\ge j$ and $G_1(n,j)=q^{-(j+1)}(1-q^{n+1})$ for $0\le n<j$. |
| Lattice growth threshold | Same walk with tilt $e^{\mu 2^{-n}}$ on the up branch, as $m\to\infty$ | $\mu_c(\mathbb Z_{\ge0})=\ln m-m^{-1/2}+o(m^{-1/2})$. |

**Theorem 2.** On bounded measurable functions on $[0,\infty)$ with the pointwise supremum norm, put
$$
(\mathcal L_\lambda f)(x)=p_a e^{\lambda 2^{-x}/a} f(x+u_a)
       +q_a\mathbf 1_{x\ge1}f(x-1),\qquad
\lambda_c^{(a)}=\inf\{\lambda\ge0:\rho(\mathcal L_\lambda)>1\}.
\tag{6}
$$
Here $\rho$ is the spectral radius, equivalently the limit of $\|\mathcal L_\lambda^n\|^{1/n}$. The expansion branch is enabled exactly on $0<t\le1/2$. The boundary-free solution has entire order one when $\lambda>0$ and $\psi(0)=1$. If a positive eigenfunction has one-sided limits at the dyadic points, is continuous from below at $1$, and is continuous at every $(2/a)2^{-k}$ for $k\ge1$, its dyadic jump at $2^{-k}$ equals $(q_a/\rho)^k\psi(1)$. For $0<p_a<1/16$, $\lambda_c^{(a)}\ge a\ln((1-4\sqrt{p_a})/p_a)$. For all odd $a\ge3$, $0<\lambda_c^{(a)}\le2a\ln(1/p_a)$.

**Coordinates and free series.** Abbreviate $p=p_a$, $q=q_a$, $u=u_a$, $r=2/a$ and $\mu=\lambda/a$. Then $pu=q$ and the step variance is $pu^2+q=u$. The substitution $t=2^{-x}$ sends $(x+u,x-1)$ to $(rt,2t)$, and $x\ge1$ to $t\le1/2$. In particular the expansion branch stays inside its domain, including at $t=1/2$. The operator is
$$
(\widetilde{\mathcal L}_\lambda\psi)(t)
 =p e^{\mu t}\psi(rt)+q\mathbf 1_{t\le1/2}\psi(2t).
\tag{7}
$$
For iterates on continuous initial data, the possible jump locations arise by taking preimages of $1/2$ under the two dilations where the paths are enabled. Multiplication by $a/2$ and $1/2$ preserves the ring $\mathbb Z[1/2,1/a]$, so every such finite-iterate jump is rational. More precisely, finite-iterate jump locations $a^{m_2}2^{-1-m_1-m_2}$ with nonnegative integers $m_1,m_2$ have power-of-two denominators and therefore never coincide with $(2/a)2^{-k}$ for odd $a\ge3$.

Remove the indicator and set the eigenvalue to one. A solution analytic at zero with constant term one must have coefficients $c_0=1$ and
$$
c_n=-\frac{p}{pr^n+q2^n-1}\sum_{m=0}^{n-1}
                \frac{\mu^{n-m}}{(n-m)!}r^m c_m,\qquad n\ge1.
\tag{8}
$$
The denominator is positive by strict convexity of the exponential applied to the nonconstant random variable taking values $-\ln 2\cdot u$ and $\ln 2$ with mean zero. For large $n$ it is at least $q2^{n-1}$. Choose $K>0$ with $\mu+rK<2K$, and choose $C$ large enough for the finitely many early coefficients to obey $n!|c_n|\le CK^n$. If the earlier coefficients satisfy this, the right side of the bound for $n!|c_n|$ is at most $C(2p/q)2^{-n}(\mu+rK)^n$ by the binomial theorem. For sufficiently large $n$ this is at most $CK^n$, and induction applies. The series defines an entire function, with maximum modulus at most $Ce^{K R}$ on a disk of radius $R$. The Taylor comparison shows it satisfies the equation everywhere and is unique among solutions analytic at zero with the given normalization.

When $\mu>0$ write $F(t)=\psi(t)-q\psi(2t)$ and $H(t)=p\psi(rt)$, so $e^{\mu t}=F(t)/H(t)$ with removable singularities at the zeros of $H$. For radii without zeros of $H$ on their boundary, Jensen's formula gives the circle average of $\log|H|$ at least $\log p$, since $H(0)=p$. Thus the average of $\log^+|H|^{-1}$ is at most $\log^+ M_H(R)-\log p$, where $M_H$ is maximum modulus. The average of $\log^+|e^{\mu t}|$ on that circle is $\mu R/\pi$. Using the quotient identity bounds this by $\log^+M_F(R)+\log^+M_H(R)-\log p$. Both maximum moduli are bounded by constant multiples of $\max_{|t|\le2R}|\psi(t)|$. Hence the log maximum modulus grows at least linearly on arbitrarily large radii. The order is exactly one. At $\lambda=0$ Equation (8) gives the constant solution. In particular super-Gaussian coefficient decay at positive tilt would contradict the proved order.

**Dyadic boundary calculation.** Take left minus right limits in Equation (7) at $t=1/2$. The contraction term cancels by the continuity hypothesis and the expansion contributes $q\psi(1)$. At $t=2^{-k}$ for $k\ge2$ the expansion is enabled on both sides, and its left minus right limits give $q$ times the jump at $2^{-(k-1)}$. Dividing by the eigenvalue at every step proves
$$
\Delta_k:=\psi(2^{-k}-)-\psi(2^{-k}+)=(q/\rho)^k\psi(1).
\tag{9}
$$
At $\rho=1$, $\beta_a=\log_2(1/q_a)$ gives $\Delta_k=\psi(1)(2^{-k})^{\beta_a}$. The formal crossing $\beta=1$ occurs at $a=4$. At $a=3$, $1/4<q_3<1/2$ since $4/3<\log_2 3<2$, giving $1<\beta_3<2$. At odd $a\ge5$, $q_a>1/2$, giving $0<\beta_a<1$. A Taylor expansion with remainder $o(t)$ would force the ratio of each jump to its location to tend to zero. A remainder $o(t^2)$ would force the corresponding ratio with the squared location to tend to zero. Thus at $\rho=1$ the jump law rules out the former expansion for $a\ge5$ and the latter for $a=3$. Existence and a matching pointwise remainder estimate for a critical eigenfunction require a separate argument. Discontinuous finite-iterate jump locations alone give no continuity statement for an arbitrary eigenfunction.

**Almost-sure killing and the Green law.** Let $X_n$ be the free walk starting at $x\ge0$, and let $\tau$ be its first visit below zero. First stop on exiting $[0,R)$, $R>x$. The exit time has a geometric block tail, because a sufficiently long run of down steps from any point in the interval exits the interval. The stopped martingale has upper exit height at least $R$ and lower exit height at least $-1$. Its conserved mean $x$ bounds the probability of upper exit by $(x+1)/(R+1)$. Thus the probability of never going below zero is at most this bound for every $R$, giving almost-sure killing. This argument also applies after a shift of the wall, a fact used below. For the killed Green sum $G_1=\sum_{n\ge0}\mathcal L_0^n$, the identity $(I-\mathcal L_0)\mathbf 1=q\mathbf 1_{[0,1)}$ telescopes and $\mathcal L_0^n\mathbf1(x)=\Pr_x(\tau>n)\to0$. Therefore
$$
G_1\mathbf 1_{[0,1)}(x)=1/q\qquad (x\ge0).
\tag{10}
$$

**Growth bounds.** At zero tilt $\|\mathcal L_0^n\|=1$ because paths starting at $x\ge n$ all survive $n$ steps. Positivity gives monotonicity of the radius with $\lambda$. Also $\mathcal L_{\lambda+\eta}\le e^{|\eta|/a}\mathcal L_\lambda$ when $\eta\ge0$, yielding continuity of its log radius by taking powers and reversing the roles of the two tilt values. Thus $\rho=1$ below and at a finite threshold, and $\rho>1$ above it. If a positive bounded $h$ with positive infimum satisfies $\mathcal L_\lambda h\le h$, positivity bounds all powers on $\mathbf1$ by $h/\inf h$ and hence $\rho=1$. If a bounded nonzero $h\ge0$ satisfies $\mathcal L_\lambda h\ge(1+\eta)h$ for $\eta>0$, iterating gives $\rho\ge1+\eta$.

For positivity at every odd $a\ge3$, choose $\varepsilon=(1-p)/2$ and $h(t)=1-\varepsilon t$. On $t>1/2$ the upper bound $pe^\mu\le1-\varepsilon$ makes $\widetilde{\mathcal L}_\lambda h(t)\le h(t)$. For $0<t\le1/2$ the untilted difference $h-\widetilde{\mathcal L}_0h$ is $\varepsilon(pr+2q-1)t$ and the tilt increases the operator value by at most $2p(e^{\mu/2}-1)t$ by convexity. The coefficient $pr+2q-1$ is strictly positive by convexity of the centered step exponential, as in Equation (8). Since $p<1-\varepsilon$, both inequalities hold for sufficiently small $\mu>0$, proving $\lambda_c^{(a)}>0$.

For $0<p<1/16$ set $\varepsilon=4\sqrt p$ and $\mu=\ln((1-\varepsilon)/p)$. For sufficiently large $a$ this $\mu$ is positive. More generally if $\mu\le0$, the asserted lower bound follows from $\lambda_c^{(a)}\ge0$. Use $h(t)=1-\varepsilon t$. For $t>1/2$, $\widetilde{\mathcal L}_\lambda h(t)\le p e^\mu=1-\varepsilon\le h(t)$. For $0<t\le1/2$ subtract the tilted perturbation from the free-branch difference. That difference is $\varepsilon(pr+2q-1)t$. The perturbation is at most $p(e^{\mu t}-1)\le 2p(e^{\mu/2}-1)t$ by convexity, which is bounded by $2\sqrt p\,t$. Since $pr+2q-1\ge1-2p\ge1/2$, the free difference dominates it, proving the lower bound and the all-large-$a$ scaling $a\ln((1-O(\alpha^{-1/2}))\alpha)$.

For the upper bound, start at $x\in[0,1)$. The first up step has weighted mass at least $p e^{\mu/2}$. After it, stop on returning to $[0,1)$. If the height was already in that interval the return has length one. Otherwise the return occurs almost surely since a down step crossing below $1$ from above lands in $[0,1)$, and the shifted-wall killing proof applies. Coupling the walks by common increments from all post-up heights, which are bounded above by $1+u$, gives a uniform probability approaching one of returning by time $N$. All extra weights before the return are at least one. For $\mu>2\ln(1/p)$ choose $N$ so the total weighted mass of returns by time $N$ exceeds $1+\eta$ for some $\eta>0$ uniformly on the strip. Concatenating $m$ returns gives mass at least $(1+\eta)^m$, at total lengths in $[m,mN]$. For each such length the selected paths form a subset of all surviving paths. The block endpoints $0<\tau_1<\cdots<\tau_m$ are recovered from the full path as its first $m$ positive visit times to $[0,1)$, so each path is counted once. At least one length has mass at least $(1+\eta)^m/(mN)$. Taking roots and the limit of the norm growth proves $\rho>1$. This yields the upper bound by sending $\mu$ down to $2\ln(1/p)$.

**Proposition 1 (integral conservation and the lattice comparison).** A bounded $h$ with $\mathcal L_\lambda h=h$ and $1-h$ integrable obeys the integral identity in Equation (11). For the integer-lattice walk with up step $m-1$, $m\ge2$, and down-step probability $q=1-1/m$, each column $0\le j\le m-1$ has $G_1(n,j)=q^{-(j+1)}$ for $n\ge j$ and $G_1(n,j)=q^{-(j+1)}(1-q^{n+1})$ for $0\le n<j$. With tilt $e^{\mu 2^{-n}}$ on the up branch, its growth threshold satisfies $\mu_c(\mathbb Z_{\ge0})=\ln m-m^{-1/2}+o(m^{-1/2})$ as $m\to\infty$.

**Proof.** Let $h$ solve $\mathcal L_\lambda h=h$, with $h$ bounded and $1-h$ integrable on $[0,\infty)$. Integrate over $[0,R]$ for $R>1$. The two unweighted shift terms minus the original integral equal
$p\int_R^{R+u}h-p\int_0^u h-q\int_{R-1}^R h$.
The two integrals at $R$ tend to $u$ and $1$, respectively. Their weighted difference vanishes by $pu=q$. The tilted difference is integrable because $h$ is bounded and $e^{\mu 2^{-x}}-1\le\mu e^\mu 2^{-x}$. Divide by $p$ and take the limit to obtain
$$
\int_0^\infty (e^{\mu 2^{-x}}-1)h(x+u)\,dx=\int_0^u h(y)\,dy.
\tag{11}
$$
On the integer lattice with up step $m-1$, $m\ge2$, set $p=1/m$, $q=1-p$ and consider a target $0\le j\le m-1$. Let $g(n)=q^{-(j+1)}$ for $n\ge j$, and $g(n)=q^{-(j+1)}(1-q^{n+1})$ for $0\le n<j$. The up branch always reaches the constant piece. For $0\le n<j$ the relation $g(n)-pg(n+m-1)-qg(n-1)=0$ follows from $1-p=q$ with $g(-1)=0$. At $n=j$ the residual is $q^{-(j+1)}q^{j+1}=1$, including $j=0$. For $n>j$ the residual is zero since both branches are constant. Telescoping, using boundedness and almost-sure killing, identifies $g(n)=G_1(n,j)$. This gives $19$ checked columns for $m=3,4,5,7$ and specifies where the plateau formula applies.

For the integer-lattice threshold, write $\mu$ for the tilt in $e^{\mu 2^{-n}}$ and let $\mu_c(\mathbb Z_{\ge0})$ be the threshold in the supremum norm. At any site $j\ge0$, a run of $j+1$ consecutive down steps immediately following a visit kills the walk without another visit to $j$. It has probability $q^{j+1}$. By the Markov property the expected number of visits starting at $j$ is at most $q^{-(j+1)}$. Starting from elsewhere gives the same upper bound by stopping at the first visit. Define
$$
R_b(\mu)=\sum_{j=0}^{b-1}p\,q^{-(j+1)}(e^{\mu 2^{-j}}-1),\qquad
R_\infty(\mu)=\sum_{j\ge0}p\,q^{-(j+1)}(e^{\mu 2^{-j}}-1).
$$
For $m\ge3$, $2q>1$ ensures convergence. The last Green bound gives $\|G_1 V_\mu\|_\infty\le R_\infty(\mu)$, since $V_\mu$ consists of multiplying by $p(e^{\mu 2^{-j}}-1)$ and evaluating at $j+m-1$. If $R_\infty(\mu)<1$, $h=\sum_{\ell\ge0}(G_1V_\mu)^\ell\mathbf1$ is bounded, $h\ge1$, and $h=\mathbf1+G_1V_\mu h$. Applying $I-\mathcal L_0$ to the Green term telescopes to $V_\mu h$: the Green sum is finite and its nonnegative summands tend to zero. It follows that $\mathcal L_\mu h\le h$.

For the upper comparison keep $V_\mu$ only at sites $j<m$. For $z>1$, let $G_z=\sum_{n\ge0}z^{-n-1}\mathcal L_0^n$. At $z=1$, evaluating $G_1 V_\mu\mathbf1$ with the truncated potential at each target $j+m-1$, $j<m$, gives exactly $R_m(\mu)$ by the plateau formula. For $R_m(\mu)>1$, monotone convergence as $z\downarrow1$ gives some $z>1$ with all these finitely many values of $h_z=G_z V_\mu\mathbf1$ still greater than one. This $h_z$ is bounded and nonzero. The resolvent identity gives $(z-\mathcal L_0)h_z=V_\mu\mathbf1$ for the truncated potential. As $V_\mu h_z\ge V_\mu\mathbf1$ on the truncated support, the full tilted operator has growth at least $z$.

At $\mu=\ln m+s/\sqrt m$ for fixed real $s$, the term $j=0$ in each sum is $1+s/\sqrt m+O(m^{-1})$ and the term $j=1$ is $1/\sqrt m+O(m^{-1})$, by expanding $e^{s/\sqrt m}$. The remaining terms are nonnegative and bounded by
$p\mu e^{\mu/4}\sum_{j\ge2}q^{-(j+1)}2^{-j}=O((\ln m)m^{-3/4})$.
Here $e^x-1\le xe^x$ and the geometric series stays bounded as $q\to1$. Thus both sums have the common expansion $1+(s+1)/\sqrt m+o(m^{-1/2})$. For each $\varepsilon>0$ the lower test applies at $s=-1-\varepsilon$ and the upper test at $s=-1+\varepsilon$ for sufficiently large $m$. Taking $\varepsilon\downarrow0$ gives the surrogate law $\mu_c(\mathbb Z_{\ge0})=\ln m-m^{-1/2}+o(m^{-1/2})$.

## 4. Theorem 3. Rational growth certificates and the irrational-phase obstruction

### Proof roadmap

For a lower endpoint construct a bounded positive superharmonic function with positive infimum. For an upper endpoint construct a nonzero bounded subharmonic function with uniform strict relative growth. Check the seams between analytic tails and interval vectors. Then use the deterministic phase to test the proposed compact operator and isolated eigenvalue.

| Multiplier | Inequality for the lower endpoint | Inequality for the upper endpoint |
| --- | --- | --- |
| $3$ | $\lambda_c^{(3)}\ge 63/100$ | $\lambda_c^{(3)}\le 18/25$ |
| $5$ | $\lambda_c^{(5)}\ge 49/20$ | $\lambda_c^{(5)}\le 59/20$ |
| $7$ | $\lambda_c^{(7)}\ge 47/10$ | $\lambda_c^{(7)}\le 59/10$ |

**Theorem 3.** For the growth threshold of Equation (6), $\lambda_c^{(3)}\ge63/100$ and $\lambda_c^{(3)}\le18/25$, $\lambda_c^{(5)}\ge49/20$ and $\lambda_c^{(5)}\le59/20$, and $\lambda_c^{(7)}\ge47/10$ and $\lambda_c^{(7)}\le59/10$. An elementary two-piece certificate gives $\lambda_c^{(3)}\ge47/100$. On the proposed weighted space $L^2([0,\infty),2^{-x}\,dx)$, $G_1 V_\lambda$ is either unbounded or noncompact for $\lambda>0$, where $V_\lambda=\mathcal L_\lambda-\mathcal L_0$. On that space and on the bounded-function space of Equation (6), a nonzero spectral value of $\mathcal L_\lambda$ cannot be isolated.

**The two-piece bound.** At $a=3$ use $r=2/3$ and $\mu=47/300$. For $0<t\le1/2$ take $h(t)=1-Bt$ and for $1/2<t\le1$ take $h(t)=a_0-b_0t$, with $(B,a_0,b_0)=(628,796,400)/1000$. Both pieces are positive. The up probability is strictly between $p_0=306/485$ and $p_1=665/1054$, by $2^{485}>3^{306}$ and $2^{1054}<3^{665}$.

On $0<t\le1/4$ both dilated arguments use the first piece. The second derivative of $e^{\mu t}(1-Brt)$ equals $\mu e^{\mu t}(\mu(1-Brt)-2Br)<0$ since $\mu<2Br$. Thus its tangent at zero is an upper bound. After subtracting the linear down branch, $h-\widetilde{\mathcal L}_\lambda h$ is at least $t[B(p_1r+2(1-p_1)-1)-p_1\mu]>0$, with the worst endpoint $p_1$ because the expression decreases with $p$.

On each of $(1/4,1/2]$, $(1/2,3/4]$, and $(3/4,1]$, write the applicable affine pieces as $H_0-H_1t$, $U_0-U_1t$, and $D_0-D_1t$ for the test function and the two branches, using a zero down branch when disabled. The convex function $e^{\mu t}$ lies below the secant through outward upper endpoint values, $s_0+s_1t$. Since the branch value is nonnegative, a lower bound on $h-\widetilde{\mathcal L}_\lambda h$ is the quadratic
$$
H_0-H_1t-p(s_0+s_1t)(U_0-U_1t)-(1-p)(D_0-D_1t).
\tag{12}
$$
Its dependence on $p$ is affine. The verifier substitutes both rational probability endpoints, and at each one checks the two interval endpoints and any vertex lying inside the interval. The exact minima in the certificate are positive. These closed-interval polynomial tests bound the specified open-left pieces, including their enabled right endpoints. The rule for a positive superharmonic function in Theorem 2 proves the bound. The exact data also check a coefficient-label swap that would fail at $t=3/4$, so the assignment of $B$ and $a_0$ matters.

**The interval certificates.** Let $T=1/4096$ and use the bin convention $(lo,hi]$ for $T<t\le1$. The verifier stores one positive rational vector value per bin for each endpoint. Below and at $T$ it uses $1-Bt^\nu$ at the lower endpoint, with $(B,\nu)=(84/100,1)$ for $a=3$ and $(1/10,1/2)$ for $a=5,7$. The upper endpoint uses $t^{1/64}$. The tail functions are positive for $t>0$. The lower test function has positive infimum, and the upper is bounded and nonzero.

On the analytic tail, the expansion is enabled. Write $D_\nu=pr^\nu+q2^\nu-1>0$ by strict convexity and centering. For the lower test, first use the tail formula for both images. Its free difference is $B D_\nu t^\nu$, and its up-step tilt perturbation is at most $p\mu e^{\mu T}t$. The stated tail margin is a rational lower bound for $B D_\nu-p\mu e^{\mu T}T^{1-\nu}$. For the upper test the free growth factor is $1+D_{1/64}$ and the extra tilt is nonnegative. If $T/2<t\le T$, then $2t$ may lie in a vector bin. On all bins inside $(T,2T]$ the chosen value is at most the lower-tail formula throughout that bin for the lower test and at least the upper-tail formula throughout for the upper test. The verifier compares to the appropriate value at the bin's right endpoint and uses monotonicity. The threshold $2T$ is a bin edge. This makes each seam replacement preserve the required inequality.

Above $T$, split each bin at all branch preimages of edges and at any boundary of an enabled branch. In a resulting half-open cell the two image indices are constant whenever they are in the vector region. The down image of such an enabled cell always exceeds $T$. If the up image lies in the tail, monotonicity bounds the tail function at the left endpoint of the cell in the required direction. The upward exponential coefficient is monotone. For the upper endpoint test, take lower bounds on the two coefficients and the tail contribution. For the lower endpoint test, take upper bounds. Round these directed bounds outwards to the integer grid of scale $2^{64}$. The proof is the final pointwise check with the retained vector. At the lower endpoint, all such upper cell bounds are strictly below their vector value. At the upper endpoint, all lower cell bounds are strictly above it. Dividing the smallest positive upper-test absolute margin by the maximum vector value gives a uniform positive relative margin over the bins. Taking its minimum with the analytic tail margin gives a single uniform growth factor $1+\eta>1$ everywhere. The operator rules in Theorem 2 give the six endpoints. Appendix A reports the numbers of bins for each test.

All numerical enclosures can be checked using integer or rational arithmetic. For logarithms, reduce to $y\in[1,2]$, set $z=(y-1)/(y+1)$, and use the first $n$ terms of $2\sum_{j\ge0}z^{2j+1}/(2j+1)$. The omitted terms are nonnegative and bounded by $2z^{2n+1}/((2n+1)(1-z^2))$. For nonnegative exponentials use directed Taylor terms and bound the tail by a geometric series whose ratio bounds the first omitted ratio and all later ratios. For an integer root, compare powers of consecutive scaled integers with the exact rational argument after clearing denominators. The final integer inequalities include the Taylor, root, coefficient, bin, and seam rounding. In particular the upper and lower bounds refer to exact pointwise inequalities and survive any changes to the plotting environment.

**Spectral obstruction.** Both steps are congruent to $-1$ modulo $\alpha$. For each integer $\ell$ let $U_\ell$ multiply by $e^{2\pi i\ell x/\alpha}$. This is invertible and isometric on the two function spaces. Each shift supplies the same multiplier $e^{-2\pi i\ell/\alpha}$, also on the killed branch wherever it is enabled. Thus
$$
U_\ell^{-1}\mathcal L_\lambda U_\ell=e^{-2\pi i\ell/\alpha}\mathcal L_\lambda.
\tag{13}
$$
The operator is bounded on the weighted $L^2$ space because the two shift operators are bounded there, by a change of variables, and the tilt weight is bounded. Similar operators have the same spectrum. Since the phases in Equation (13) are dense on the unit circle by irrationality, every nonzero spectral value is approached by other spectral values, proving non-isolation.

For the compactness assertion put $P=\mathcal L_0$ and $V=V_\lambda$. Suppose the pointwise Green sum $B=\sum_{n\ge0}P^nV$ defines a bounded operator on the weighted space. Choose a bounded nonnegative $g$ supported in a bounded interval above $u$ and positive on an interval. Then $Bg$ is in $L^2$ and is nonzero since $Vg$ is nonzero. Choose positive $\ell_j\to\infty$ with $e^{-2\pi i\ell_j/\alpha}\to1$. The functions $U_{\ell_j}g$ converge weakly to zero by the Riemann–Lebesgue lemma, since for each $L^2$ test function the product with $g$ and the weight is integrable. The phase identity also holds separately for $P$ and $V$, so, with $\zeta_j=e^{-2\pi i\ell_j/\alpha}$,
$$
U_{\ell_j}^{-1} B U_{\ell_j}g=\sum_{n\ge0}\zeta_j^{n+1}P^n Vg\longrightarrow Bg
\quad\text{in weighted }L^2.
\tag{14}
$$
Indeed the summands without the phases are nonnegative, their sum equals $Bg$ almost everywhere, and the absolute value of the series is bounded by $Bg$. Apply dominated convergence first to the series for each such $x$, then to the squared difference bounded by $4|Bg|^2$. Consequently $\|B U_{\ell_j}g\|\to\|Bg\|>0$, which contradicts compactness. A Hilbert–Schmidt characterization on this space is therefore impossible. For a fixed initial height each finite-step transition is atomic, and so is the sum defining the Green measure. A Lebesgue-density rank-one resolvent expansion in this space cannot follow from replacing the individual atomic laws by their diffusive asymptotic envelope.

**A killed-time asymptotic.** The square-root scale does appear in a different, scalar identity, consistent with the relevance of critical return exponents in [8] and killed-walk methods in [9]. For $z>1$ let $\theta>0$ solve $p e^{-\theta u}+q e^\theta=z$. The left side equals one at zero, has derivative zero there, is strictly convex and diverges as $\theta$ increases, giving existence and uniqueness. Its expansion is $1+(u/2)\theta^2+O(\theta^3)$, so $\theta\sim\sqrt{2(z-1)/u}$. The martingale $z^{-n}e^{-\theta X_n}$ stopped at $\tau\wedge n$ has expectation $e^{-\theta x}$. On paths surviving to $n$, the stopped term is at most $z^{-n}$. On paths killed first, the exit height lies in $[-1,0)$, so the stopped term is bounded by $e^\theta$. Sending $n\to\infty$ gives
$$
e^{-\theta x}=\mathbb E_x[z^{-\tau}e^{-\theta X_\tau}],\qquad
1-\mathbb E_x[z^{-\tau}]\sim\sqrt{2(z-1)/u}\,\bigl(x-\mathbb E_x X_\tau\bigr).
\tag{15}
$$
For the second formula, expand the left side and the exit exponential to first order, using the bounded exit overshoot for a uniform quadratic remainder on the right. Almost-sure killing and dominated convergence give $\mathbb E_x[z^{-\tau}X_\tau]\to\mathbb E_x X_\tau$. The coefficient $x-\mathbb E_x X_\tau$ is strictly positive. The identity does not furnish a perturbation of a simple isolated eigenvalue. A proof of quadratic onset for the operator growth radius would require a formulation that treats the phase explicitly.

## 5. Theorem 4. Conditioned free energy, macroscopic deviations and Garner stopping

### Proof roadmap

For nonnegative tilts, use the periodic-minimum sandwich to compare the conditioned moment with unconditioned operator growth. For a supercritical lower bound, extract large bounded-endpoint blocks, concatenate them with finite connectors, and close the length and weight exactly. Use exponential tilting at differentiability points and concatenate two small-gap bridges to attain rates between their slopes. For stopping, use the actual first coefficient exit and the sign of the remainder.

| Result | Regime | Conclusion |
| --- | --- | --- |
| Conditioned free energy | $k\to\infty$ and $0<\delta\to0$, all real $\lambda$ | Equation (16) gives zero through $\lambda_c^{(a)}$ and the log spectral radius above it. |
| Rate function and full LDP | Same small-gap sequences | The good convex rate $I_a$ satisfies Equation (17), and the closed-set and open-set bounds are Equation (18). |
| Upper-tail limit | $0\le c<c_{\mathrm{Sturm}}^{(a)}$ | $L^{-1}\ln\Pr(\Sigma_a\ge cL)\to-I_a(c)$. |
| Eligible first-exit words | $T=N_0(2^\delta-1)$ | The fraction among first-exit residue classes is at most $\min(1,C e^{-\lambda T}/\Pr_p(B_{L,k}))$. |
| Linear first-exit threshold | $T\ge cL$ with $c>0$ | The conditional upper bound is $\min(1,C e^{-\lambda cL}/\Pr_p(B_{L,k}))$. |
| Deterministic cutoff | $N_0>\lfloor N_3(w_{\mathrm{Sturm}})/(2^L-3^k)\rfloor$ | Every $n\ge N_0$ with coefficient stopping length $L$ descends by time $L$. |

**Theorem 4.** Fix an odd $a\ge3$ and use the uniform law on $\mathcal W_{L,k}$, the set of length-$L$, weight-$k$ words. The free-energy and large-deviation limits are along any sequence with $k\to\infty$ and $0<\delta=L-k\alpha\to0$. Write $c_*=c_{\mathrm{Sturm}}^{(a)}$ and let $H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$ denote binary entropy, defined continuously at zero and one. For all real $\lambda$,
$$
\Lambda_a(\lambda):=\lim_{L\to\infty}L^{-1}\ln\mathbb E_{\mathcal W_{L,k}}[e^{\lambda\Sigma_a}]
=\begin{cases}
0,&\lambda\le\lambda_c^{(a)},\\
\ln\rho(\mathcal L_\lambda),&\lambda>\lambda_c^{(a)}.
\end{cases}
\tag{16}
$$
The conjugate $I_a(c):=\sup_{\lambda\in\mathbb R}(\lambda c-\Lambda_a(\lambda))$ is good and convex. It is infinite off $[0,c_*]$, continuous and nondecreasing on $[0,c_*]$, and satisfies
$$
I_a(0)=0,\qquad I_a(c_*)=H_2(p_a)\ln 2,\qquad
\lambda_c^{(a)}c\le I_a(c)\le \frac{H_2(p_a)\ln 2}{c_*}\,c
\quad(0\le c\le c_*).
\tag{17}
$$
For every closed $F\subset\mathbb R$ and open $G\subset\mathbb R$,
$$
\begin{aligned}
\limsup_{L\to\infty}L^{-1}\ln\Pr(\Sigma_a/L\in F)&\le-\inf_{c\in F}I_a(c),\\
\liminf_{L\to\infty}L^{-1}\ln\Pr(\Sigma_a/L\in G)&\ge-\inf_{c\in G}I_a(c).
\end{aligned}
\tag{18}
$$
In particular $L^{-1}\ln\Pr(\Sigma_a\ge cL)\to-I_a(c)$ for $0\le c<c_*$. At the ceiling the limiting logarithmic tail bounds, taken from below, converge to $-H_2(p_a)\ln 2$.

For $3x-1$, actual descent occurs by every finite coefficient stopping time. For $3x+1$, at the first coefficient exit at length $L$, the discrepancy event is exactly the weak inequality in Equation (24). With a positive bounded superharmonic test function $h$ of positive infimum, write $C=\sup h/\inf h$. With $T=N_0(2^\delta-1)$, the fraction among first-exit residue classes eligible for a discrepancy from some $n\ge N_0$ is at most $\min(1,C e^{-\lambda T}/\Pr_p(B_{L,k}))$, with $B_{L,k}$ the first-coefficient-exit event at length $L$ and weight $k$. For $T\ge cL$ with $c>0$, the conditional upper bound is $\min(1,C e^{-\lambda cL}/\Pr_p(B_{L,k}))$. For $N_0>\lfloor N_3(w_{\mathrm{Sturm}})/(2^L-3^k)\rfloor$, every $n\ge N_0$ with coefficient stopping length $L$ descends by time $L$.

### Free energy

Write $p=p_a$, $q=q_a$, and $u=u_a$. Under the Bernoulli $p$ law, the walk from height $y\ge0$ has increments $u$ and $-1$, with first negative time $\tau(y)$. For a length-$n$ word let
$$
R_y(w)=\frac{1}{a}\sum_{t=0}^{n-1}w_t2^{-(y+S_t(w))}=2^{-y}C(w).
$$
Expanding powers of the positive operator in Equation (6) over bits gives $(\mathcal L_\lambda^n\mathbf1)(y)=\mathbb E_p[\mathbf1_{\{\tau(y)>n\}}e^{\lambda R_y(w)}]$. Each application inserts the first-step factor and shifts the starting height for the remaining steps. The operator norm is the supremum of this mass because $|\mathcal L_\lambda^n f|\le\|f\|_\infty\mathcal L_\lambda^n\mathbf1$, and $f=\mathbf1$ attains the bound.

**Upper bound and tilts through criticality.** For each word choose a periodic-minimum rotation $\tilde w$. Its path from $\delta$ stays nonnegative and ends at zero by the argument for Equation (3). Also $R_\delta(\tilde w)=2^{-\delta}C(\tilde w)\ge 2^{-\delta}\Sigma_a(w)$. Summing over the $L$ possible starting positions and using invariance of the Bernoulli law under rotation gives, for $\lambda\ge0$,
$$
\mathbb E_{\mathcal W_{L,k}}[e^{\lambda\Sigma_a}]
\le \frac{L}{\Pr_p(j_L=k)}\|\mathcal L_{2^\delta\lambda}^L\|
\le \frac{L}{\Pr_p(j_L=k)}e^{L(2^\delta-1)\lambda/a}\|\mathcal L_\lambda^L\|.
\tag{19}
$$
The conditional law given $j_L=k$ is uniform. Restricting the rotated moment to weight $k$ and survival from $\delta$, and then dropping the weight restriction, gives the first bound. The second uses $2^{-x}\le1$ at every surviving source height to bound the extra per-step factor by $e^{(2^\delta-1)\lambda/a}$. By Stirling's formula, $L^{-1}\ln\Pr_p(j_L=k)\to0$: the entropy term of the binomial coefficient cancels the Bernoulli log weight as $k/L\to p$. Since $(2^\delta-1)\lambda/a\to0$, the norm growth limit gives $\limsup\le\ln\rho(\mathcal L_\lambda)$. For $0\le\lambda\le\lambda_c^{(a)}$, the radius is one by Theorem 2 and the expectation is at least one, proving the limit zero there.

Theorem 2 gives $\lambda_c^{(a)}>0$ for every odd $a\ge3$. Apply the moment upper bound at $\lambda_0=\lambda_c^{(a)}/2$ and Markov's inequality to get $\Pr(\Sigma_a\ge\epsilon L)\to0$ for every $\epsilon>0$. If $\lambda<0$, then $\mathbb E[e^{\lambda\Sigma_a}]\le1$ and
$$
\mathbb E[e^{\lambda\Sigma_a}]\ge e^{\lambda\epsilon L}\Pr(\Sigma_a<\epsilon L).
$$
The lower logarithmic limit is at least $\lambda\epsilon$, which tends to zero as $\epsilon\downarrow0$. The operator radius for negative tilts is also one. For every fixed number of steps, all paths starting sufficiently high survive and their factors tend to one as the starting height tends to infinity. Comparison with the untilted operator bounds the norm above by one, so it equals one for each power.

**Bounded-endpoint blocks for $\lambda>\lambda_c^{(a)}$.** Fix $\varepsilon>0$. By continuity of the log radius choose $\eta\in(0,1/4)$ such that $\tilde\lambda=2^{-3\eta}\lambda$ has $\tilde\rho=\rho(\mathcal L_{\tilde\lambda})>1$ and $\ln\tilde\rho>\ln\rho(\mathcal L_\lambda)-\varepsilon$. Choose $R>0$ with $e^{(\tilde\lambda/a)2^{-R}}<\tilde\rho^{1/2}$. Define
$$
W_m(y,R)=\mathbb E_p[\mathbf1_{\{\tau(y)>m,\ y+S_m\in[0,R]\}}e^{\tilde\lambda R_y(w)}],
\qquad b_m=\sup_{y\in[0,R]}W_m(y,R).
$$
Consider the surviving length-$n$ paths. If a path never visits $[0,R]$ at times $0,\ldots,n$, all its step sources exceed $R$ and its tilt factor is at most $\tilde\rho^{n/2}$. Otherwise record its first and last visit times $s_1,s_2$. For given $s_1,s_2$, all step sources before $s_1$ and after $s_2$ exceed $R$. The single step at $s_2$, if present, has factor at most $D=e^{\tilde\lambda/a}$. Applying the Markov property at the specified deterministic times bounds the initial mass by $\tilde\rho^{s_1/2}$, the final mass by $D\tilde\rho^{(n-s_2)/2}$, and the middle mass by $b_{s_2-s_1}$ since it starts and ends in $[0,R]$. Summing over the disjoint cases and taking the supremum over starting heights yields
$$
\|\mathcal L_{\tilde\lambda}^n\|\le \tilde\rho^{n/2}
+D\sum_{0\le s_1\le s_2\le n}\tilde\rho^{(s_1+n-s_2)/2}b_{s_2-s_1}.
\tag{20}
$$
The norm is at least $\tilde\rho^n$ by submultiplicativity. If $\limsup b_m^{1/m}<\tilde\rho$, choose $v<\tilde\rho$ larger than both that upper limit and $\tilde\rho^{1/2}$. Then $b_m\le D'v^m$ for all $m\ge0$ with finite $D'$. The right side of Equation (20) is at most a constant times $(n+1)^2v^n$, a contradiction on taking $n$-th roots. Thus there are arbitrarily large $m$ and $y_*\in[0,R]$ with $W_m(y_*,R)\ge(\tilde\rho e^{-\varepsilon})^m$. For this assertion use the limsup with tolerance $\varepsilon/2$, then approximate the supremum in $y$.

**A finite connector dictionary.** Partition $[0,R+3\eta]$ into disjoint intervals $I_1,\ldots,I_J$ of diameter at most $\eta$ with left endpoints $x_i$. Assign shared endpoints to the bin on their right and include the right endpoint of the whole interval in the last bin. Use $I_0=\{0\}$ and $x_0=0$ for the initial connector. For each pair $0\le i\le J$, $1\le j\le J$, choose $b\ge1$, $d\ge0$ with $bu-d\in[x_j+\eta-x_i,x_j+2\eta-x_i]$. The fractional parts of $bu$ visit every open arc infinitely often by irrationality of $u=\alpha-1$ and the Weyl argument in Theorem 1. Choose $b$ large enough that the integer $d$ needed to reach the target interval is nonnegative. The connector $b_{i,j}=1^b0^d$ sends each starting height in $I_i$ into $[x_j+\eta,x_j+3\eta]$. It first increases and then decreases, with both endpoints nonnegative, so it survives. The maximum length $M_0$ depends only on $a,R,\eta$ and is fixed before selecting $m,y_*$.

**Injective concatenation and exact closing.** Put $p_{\min}=\min(p,q)$ and choose $m,y_*$ as above with
$$
\frac{M_0}{m}\ln\tilde\rho+\frac{2M_0}{m}\ln(1/p_{\min})<\varepsilon.
$$
Let $j_*$ be the bin of $y_*$. Every connector to this bin ends in $[y_*,y_*+3\eta]$ since $y_*\in[x_{j_*},x_{j_*}+\eta]$. Take $K$ length-$m$ words from the sum $W_m(y_*,R)$. Use $b_{0,j_*}$ initially and the dictionary from the current endpoint bin to $j_*$ between successive words. Each main block starts at $y_*+h$ for $0\le h\le3\eta$, so it survives by comparison with the same path at $y_*$ and ends in $[0,R+3\eta]$. Its reward from $y_*+h$ is $2^{-h}$ times the reward from $y_*$. Since $\lambda2^{-h}\ge\tilde\lambda$, each $\lambda$-tilted block factor is at least the factor in $W_m(y_*,R)$. Each connector has probability at least $p_{\min}^{M_0}$ and nonnegative reward. To recover the selected blocks, skip the fixed initial connector, read the next $m$ bits, and compute their endpoint to determine the next connector. Repetition of this procedure proves injectivity even though connector lengths vary.

The family of resulting words $W$ has tilted Bernoulli mass at least $p_{\min}^{KM_0}W_m(y_*,R)^K$. Each length is between $Km$ and $K(m+M_0)$, and the weight $k_1$ at a length $L_1$ satisfies $0\le\alpha k_1-L_1\le R+3\eta$. There are at most $2+(R+3\eta)/\alpha$ weights per length. Thus some pair $(L_1,k_1)$ carries a fraction at least the reciprocal of $(1+KM_0)(2+(R+3\eta)/\alpha)$ of the mass.

For each target $(L,k)$ choose $K=\lfloor(L-P)/(m+M_0)\rfloor$ with $P=M_0+\lceil R+3\eta+5\rceil$. For all large $L$, $K\ge1$ and $\delta<1/2$. Put $L_2=L-L_1$ and $k_2=k-k_1$. The endpoint $H=\alpha k_1-L_1$ has $0\le H\le R+3\eta$, and $\alpha k_2=L_2-H-\delta$. Since $L_2\ge P$, this implies $k_2\ge1$. Also $k_2<L_2$ since $\alpha>1$ and $H+\delta>0$. Append the fixed two-run word $v=1^{k_2}0^{L_2-k_2}$ to all words on the selected pair. The height increases from $H$ and then decreases, with last proper-prefix height $1-\delta>0$ because the final bit is zero and the terminal height is $-\delta$. This gives proper-prefix bridges of exact length and weight. By Theorem 1, $\Sigma_a(Wv)=R_0(Wv)\ge R_0(W)$, and appending multiplies weight by at least $p_{\min}^{L_2}$ and preserves injectivity.

Condition on $j_L=k$ by dividing by a probability at most one. With fixed $m$, the counting loss has log $O(\ln L)$, $K/L\to1/(m+M_0)$, and $\limsup L_2/L\le M_0/(m+M_0)$ since $L_1\ge Km$. The resulting logarithmic lower limit is at least
$$
\frac{m}{m+M_0}(\ln\tilde\rho-\varepsilon)
-\frac{2M_0}{m+M_0}\ln(1/p_{\min})
\ \ge\ \ln\tilde\rho-2\varepsilon .
$$
Here one factor of $M_0$ comes from connector probabilities and the other from closing. The last inequality uses the choice of $m$. Since $\ln\tilde\rho>\ln\rho(\mathcal L_\lambda)-\varepsilon$, letting $\varepsilon\downarrow0$ proves the matching lower bound for Equation (16).

### Rate function and deviation bounds

**Endpoint entropy.** Let $F_L$ be the largest normalized minimum. By Theorem 1 it occurs at the rational-slope Christoffel word and $F_L/L\to c_*$. In the periodic-minimum rotation of any word with $\Sigma_a\ge(c_*-\epsilon)L$, the anchored numerator divided by $a^k$ lies between $(c_*-\epsilon)L$ and $F_L$. Its $m$-th odd position is at most $\lfloor mL/k\rfloor$. If it is strictly smaller, the loss is at least half the corresponding Christoffel summand, which is at least $1/(2a)$ because $L/k>\alpha$ and $\{mL/k\}<1$. Thus at most $4a(\epsilon+o(1))L$ odd positions differ. A word with at most $d$ such deviations has at most $d$ deletions from the Christoffel set and at most $d$ insertions elsewhere. There are at most $(\sum_{j=0}^d\binom Lj)^2$ such sets. For $d/L<1/2$ the sum is at most $(L+1)2^{L H_2(d/L)}$. This follows from $\binom Lj\le 2^{L H_2(j/L)}$ by bounding the binomial probability at $j$ with success probability $j/L$ by one, and from the increase of $H_2$ on $[0,1/2]$. Multiply the count by $L$ for rotations and divide by $\binom Lk=2^{L(H_2(p)+o(1))}$ by Stirling. In particular, for $0<\epsilon<1/(8a)$,
$$
\limsup_{L\to\infty}L^{-1}\ln\Pr(\Sigma_a\ge(c_*-\epsilon)L)
\le -H_2(p)\ln2+2H_2(4a\epsilon)\ln2 .
\tag{21}
$$
One Christoffel word qualifies for all sufficiently large $L$ at each fixed $\epsilon>0$, with probability $1/\binom Lk$. Thus both the lower and upper logarithmic limits approach $-H_2(p)\ln2$ as $\epsilon\downarrow0$. Equivalently the limits with $\log_2$ approach $-H_2(p)$.

**Properties of the conjugate.** Each finite-volume log moment is convex by Hölder's inequality, so their finite pointwise limit $\Lambda_a$ is convex and continuous on $\mathbb R$. It is nondecreasing because $\Sigma_a\ge0$. The support bound $0\le\Sigma_a/L\le F_L/L$ and the single Christoffel word give $c_*\lambda-H_2(p)\ln2\le\Lambda_a(\lambda)\le c_*\lambda$ for $\lambda\ge0$. Together with flatness for $\lambda\le\lambda_c^{(a)}$, these bounds imply $I_a(0)=0$ and $I_a=+\infty$ off $[0,c_*]$ by sending the tilt to the appropriate infinity. They also show that every one-sided slope of $\Lambda_a$ lies in $[0,c_*]$: nondecrease bounds it below and any slope larger than $c_*$ would contradict the upper bound at large positive tilt by convexity. For nonnegative $c$ it suffices to optimize over $\lambda\ge0$, since negative tilts have zero free energy and contribute at most zero. Thus $I_a$ is nondecreasing there. It is convex and lower semicontinuous as a supremum of continuous affine functions.

The Christoffel lower bound on $\Lambda_a$ gives $I_a(c_*)\le H_2(p)\ln2$. For the reverse bound split the tilted expectation at $\Sigma_a=(c_*-\epsilon)L$. The part below the split contributes at most $e^{\lambda(c_*-\epsilon)L}$. For the part at or above the split, Equation (21) and $F_L/L\to c_*$ bound its logarithmic rate by $\lambda c_*-H_2(p)\ln2+2H_2(4a\epsilon)\ln2$. The logarithmic upper bound for the sum is the larger of these two rates, so
$$
\lambda c_*-\Lambda_a(\lambda)
\ge \min\{\lambda\epsilon,\ H_2(p)\ln2-2H_2(4a\epsilon)\ln2\}
\qquad(\lambda\ge0).
$$
Take $\lambda\to+\infty$ and then $\epsilon\downarrow0$ to obtain equality at $c_*$. The upper bound in Equation (17) is the convex chord between the endpoint values. The lower bound follows by taking $\lambda=\lambda_c^{(a)}$ in the conjugate. The function is continuous in the interior by convexity, at zero by the chord bound, and at $c_*$ by lower semicontinuity and monotonicity. Its sublevel sets are closed subsets of the compact domain, proving goodness.

**Closed-set upper bound.** If a closed $F$ is disjoint from $[0,c_*]$, it has positive distance from that compact interval, so the support bound by $[0,F_L/L]$ makes the probability eventually zero. Otherwise put $c_F=\min(F\cap[0,c_*])$. Every possible value in $F$ is at least $c_F$ because the support has no negative values and a point in $F$ above $c_*$ is larger than $c_F$. Markov's inequality at any $\lambda\ge0$ and Equation (16) give logarithmic upper bound $-\lambda c_F+\Lambda_a(\lambda)$. Infimizing over $\lambda\ge0$ gives $-I_a(c_F)=-\inf_F I_a$.

**Local lower bound at differentiable slopes.** Put $Y_L=\Sigma_a/L$. Say that $c$ has the local lower bound if every open interval containing $c$ has logarithmic lower probability limit at least $-I_a(c)$. At $c=0$ the concentration at zero proved using Equation (19) gives this lower bound. Suppose $\lambda_0>\lambda_c^{(a)}$ is a differentiability point with $c=\Lambda_a'(\lambda_0)$, and let
$$
\mathbb Q_{L,\lambda_0}(w)=\frac{e^{\lambda_0 L Y_L(w)}}{\mathbb E[e^{\lambda_0 L Y_L}]}
\,\Pr_{\mathcal W_{L,k}}(w).
$$
For $s>0$, Markov's inequality for the exponential of $sLY_L$ under $\mathbb Q_{L,\lambda_0}$ and Equation (16) bound the upper-tail log rate at $c+\xi$ by $\Lambda_a(\lambda_0+s)-\Lambda_a(\lambda_0)-s(c+\xi)$. Applying the same argument to $-sLY_L$ gives lower-tail log rate at $c-\xi$ bounded by $\Lambda_a(\lambda_0-s)-\Lambda_a(\lambda_0)+s(c-\xi)$. Both bounds are negative for each fixed $\xi>0$ at sufficiently small $s$ by differentiability. Thus the tilted probability of $Y_L\in(c-\xi,c+\xi)$ tends to one. To recover the original law, multiply that tilted mass by the original normalizing moment and by $e^{-\lambda_0 L Y_L}$ inside the interval. The latter factor is at least $e^{-\lambda_0 L(c+\xi)}$. The resulting lower logarithmic rate is $\Lambda_a(\lambda_0)-\lambda_0(c+\xi)=-I_a(c)-\lambda_0\xi$, where the equality uses the supporting line of slope $c$. For a given interval containing $c$, let $\xi\downarrow0$ through smaller intervals inside it to prove the local lower bound. The same bound holds on the closure of the differentiable slopes together with zero. Indeed, any interval containing a point of that closure also contains points of the set approaching it and their sufficiently small neighborhoods, and $I_a$ is continuous.

**Joining two slopes.** Suppose $c_1<c_2$ have the local lower bound and $0<\theta<1$. We show that $c=\theta c_1+(1-\theta)c_2$ has local logarithmic lower rate at least $-\theta I_a(c_1)-(1-\theta)I_a(c_2)$.

For each integer $r\ge1$, choose $K_r$ so every $K_r$ consecutive positive integers contain a $j$ with $0<\lceil j\alpha\rceil-j\alpha<1/(4r)$. For this uniform bound, the preimages of the open arc $(1-1/(4r),1)$ under forward iterates of the irrational rotation cover the circle by density. Compactness gives a finite subcover, and one more than the largest iterate in it suffices as $K_r$. Choose a two-run word $b_0=1^b0^d$ with terminal height $h_0=bu-d\in[1/(2r),1/r]$, where $b\ge1$ and $d\ge0$. Irrational rotation gives $b,d$ as in the connector construction. This prefix stays nonnegative because it increases and then decreases to positive height. Denote its weight by $k_0$.

Choose $r=r(L)\to\infty$ slowly enough that $(K_r+|b_0|)/L\to0$, for example by imposing increasing length thresholds at which that ratio is at most $1/r$. In the block of $K_r$ integers starting at $\lfloor\theta k\rfloor$ choose $k_1$ with deficit in $(0,1/(4r))$. Choose $k_2$ with the same property from the block
$$
[k-k_0-k_1-(2K_r+9),\ k-k_0-k_1-(K_r+10)].
$$
The latter interval contains $K_r$ integers and its left endpoint tends to infinity. Put $L_i=\lceil k_i\alpha\rceil$ and $\delta_i=L_i-k_i\alpha$ for $i=1,2$. Thus $L_1/L\to\theta$, $L_2/L\to1-\theta$, and $0<\delta_i<1/(4r)$. The remaining weight $k_b=k-k_0-k_1-k_2$ belongs to $[K_r+10,2K_r+9]$.

For any two input words $u_1,u_2$ of the chosen lengths and weights, choose periodic-minimum rotations $\tilde u_1,\tilde u_2$ by a fixed tie rule. Form $w=b_0\tilde u_1\tilde u_2 b_1$, where $L_b=L-|b_0|-L_1-L_2$ and $b_1=1^{k_b}0^{L_b-k_b}$. The input blocks start at heights $h_0$ and $h_0-\delta_1$. Each drops at most $\delta_i$ below its own start by the periodic-minimum construction. Since $\delta_1+\delta_2<h_0$, both blocks survive and their joint terminal height is $H=h_0-\delta_1-\delta_2>0$. The length and weight equations imply $L_b=\alpha k_b+H+\delta>k_b$ and $L_b=o(L)$. The closing run increases and then decreases to $-\delta$, reaching $1-\delta>0$ just before the last zero. Therefore $w$ is a proper-prefix bridge and $\Sigma_a(w)=R_0(w)$ by Theorem 1.

The two block-start heights belong to $[0,1/r]$, and each block reward is its anchored numerator divided by $a^{k_i}$ times the starting-height factor. Equation (3) bounds that anchored reward between $\Sigma_a(u_i)$ and $2^{\delta_i}\Sigma_a(u_i)$. Every connector odd step earns at most $1/a$ because it starts at nonnegative height. Consequently
$$
2^{-1/r}\bigl(\Sigma_a(u_1)+\Sigma_a(u_2)\bigr)
\le\Sigma_a(w)\le \frac{|b_0|+L_b}{a}
+2^{\delta_1}\Sigma_a(u_1)+2^{\delta_2}\Sigma_a(u_2).
\tag{22}
$$
Fix any interval containing $c$. Choose small enough intervals around $c_1,c_2$ that inputs with normalized minima in them produce $Y_L(w)$ in the original interval for all large $L$. This follows from Equation (22), the length ratios, and the vanishing relative connector lengths and gaps. The output uniquely determines the two rotated inputs because the block positions are fixed for the target. Each rotated input has at most $L_i$ original words in its cyclic class, so at most $L_1L_2$ input pairs give the same output. Counting distinct outputs and dividing by $\binom Lk$ bounds the probability below by the two input probabilities times $\binom{L_1}{k_1}\binom{L_2}{k_2}/(L_1 L_2\binom Lk)$. The log of this factor is $o(L)$ by Stirling: all three odd densities tend to $p$ and $(L_1+L_2)/L\to1$. The selected inputs are both vanishing-positive-gap sequences. Their local lower bounds and the length ratios give the claimed mixed lower rate.

**All interior rates and the open-set bound.** For $0<c<c_*$, the conjugate supremum is attained at some $\lambda_0\ge\lambda_c^{(a)}$. Indeed the objective is continuous and tends to $-\infty$ at negative infinity by flatness and at positive infinity by the Christoffel lower bound on $\Lambda_a$. It is strictly increasing below criticality. At a maximizer the left and right slopes $c_-,c_+$ of $\Lambda_a$ bracket $c$ by left and right difference quotients of the maximizing inequality. Each of those slopes belongs to the closure of the differentiable slopes above criticality together with zero. To see this, convexity orders the secant slopes. Differentiation-point slopes approaching $\lambda_0$ from the left are bounded above by its left derivative, and are bounded below by the secant to any fixed point further left. First let the differentiation points tend to $\lambda_0$ and then let the fixed point tend to $\lambda_0$ to obtain convergence to the left derivative. Secants from the right give the reversed inequalities and convergence to the right derivative. Differentiability points are dense because gaps between the left and right slopes at distinct nondifferentiability points are disjoint open intervals, and each nonempty interval contains a rational number. At the critical tilt the left slope is zero by flatness, which is already covered.

If $c$ equals one of the two slopes, its local lower bound follows. If $c_-<c<c_+$, every $b\in[c_-,c_+]$ satisfies $\Lambda_a(\lambda)\ge\Lambda_a(\lambda_0)+b(\lambda-\lambda_0)$ by the ordering of the secants. Hence $I_a(b)=\lambda_0 b-\Lambda_a(\lambda_0)$ on this interval. Joining $c_-,c_+$ in the proportions giving $c$ yields exactly $-I_a(c)$ by that affine formula. This covers the interior, including corners whose left slope is zero. The lower bound at $c_*$ follows by taking interior points tending to $c_*$ inside any neighborhood and using continuity. For any open $G$, take the best lower bound over its points in $[0,c_*]$, each with an interval contained in $G$. If there are no such points the lower bound is trivial. This completes Equation (18). For $0\le c<c_*$, apply the upper and lower bounds to $[c,\infty)$ and $(c,\infty)$ and use monotonicity and right continuity of $I_a$ to obtain the tail limit.

**Midpoint phase.** For a walk started at fixed height $X_0$, the bounded continuous observable $e^{2\pi i X_m/\alpha}=e^{2\pi i (X_0-m)/\alpha}$ is deterministic, under any tilt and also under endpoint conditioning. Along times with more than one limiting phase the midpoint laws cannot converge weakly to a common law, since the expectation of this observable would then converge. The free-energy and rate results concern cyclic minima. Phase-conditioned or time-averaged localization and quadratic onset of growth remain separate problems.

**Exact first-exit arithmetic.** For $s\in\{-1,1\}$ use the shortcut integer map with odd branch $(3n+s)/2$. Starting at $n>0$ this stays positive, including at $n=1$. For a prefix with $j_t$ odd steps,
$$
2^t T_s^t(n)=3^{j_t}n+sN_3(w_{[0,t)}).
\tag{23}
$$
The recurrence is the same as in Equation (1) with sign $s$ on the additive part. Coefficient stopping is the first $t$ with $3^{j_t}<2^t$, and actual stopping is the first $t$ with $T_s^t(n)<n$. At a finite coefficient stopping time $L$, the negative-sign remainder is nonpositive and the leading term is strictly below $n$, proving actual descent by $L$ for this sign. Infinite coefficient times are outside that implication.

For the positive sign the remainder is nonnegative. Before $L$ the coefficient is at least one, hence the iterate cannot already be below $n$. At $L$ Equation (23) yields, writing $M_3=2^L-3^k>0$,
$$
\sigma_{\rm actual}(n)>L
\ \Longleftrightarrow\ T_+^L(n)\ge n
\ \Longleftrightarrow\ N_3(w)\ge nM_3
\ \Longleftrightarrow\ \Sigma_{3,+}(w)\ge n(2^\delta-1).
\tag{24}
$$
The equality case $T_+^L(n)=n$ contributes to the discrepancy because actual descent is strict. Strict positivity of $T_+^L(n)-n$ corresponds to a strict numerator inequality. This distinction is independent of the observed absence of equal endpoints in the finite sweep. This is the first-exit form of the paradoxical endpoint criterion of [12], which allows any prefix with coefficient less than one.

The first exit must be by a down step, so $2^{L-1}\le3^k<2^L$ and $L=\lfloor k\log_2 3\rfloor+1$. Conversely for each such $k$, choosing the odd positions $\lfloor m\log_2 3\rfloor$ gives a feasible proper-prefix bridge with this terminal height. For $k=0$ it is the single even bit at $L=1$. For any $L$ the interval for $k$ has length $1/\log_2 3<1$, so at most one weight applies. Theorem 1 now gives $N_3(w)\le N_3(w_{\mathrm{Sturm}})$ and the cutoff. The cutoff is a maximal possible word-based bound. The actual start realizing a maximizing word is required to satisfy a congruence and can lie above that bound.

**Eligible residue classes.** The parity words of length $L$ are in bijection with residues modulo $2^L$ for either sign. To prove this, length zero has the unique residue modulo one. For a word of length $t$, the two lifts of its residue modulo $2^t$ differ by $2^t$. The prefix iterates then differ at time $t$ by the odd integer $3^{j_t}$ according to Equation (23), and their next bits are opposite. Induction proves that each word specifies one residue. On $B_{L,k}$, fair bits and Bernoulli $p$ bits give the same conditional word law because the weight is fixed. The final bit is even and contributes zero tilt. The tilted weight on $B_{L,k}$ is bounded by the total tilted mass of surviving first $L-1$ prefixes, which is at most $C$ by the superharmonic bound. Markov's inequality gives the conditional fraction in the theorem. For $L>1$ the denominator is at least $q\Pr_p(j_{L-1}=k)/(L-1)$. Indeed, for length $L-1$ and weight $k$ the total coefficient height is $1-\delta>0$. In each cyclic class rotate to a minimum of the periodic rational-slope height $((L-1)/k)j_t-t$. The coefficient height is everywhere at least this height since $\alpha>(L-1)/k$. There is at least one qualifying word among at most $L-1$ rotations. Appending a zero to a qualifying word makes the first exit exactly at $L$. Thus the conditional prefactor grows at most polynomially: $k=p(L-\delta)$ with $0<\delta<1$, so Stirling's formula gives $\Pr_p(j_{L-1}=k)\ge C_0 L^{-1/2}$ for a constant $C_0>0$. If the threshold is linear in $L$ this yields an upper bound with exponential rate at least $\lambda c/\ln 2$ in base two. If it exceeds the Sturmian maximum the fraction is zero by Equation (4). These are restrictions on eligible residues. At a fixed $L$, actual discrepancies have zero natural density among all positive starts because the candidate range is finite.

**Finite midpoint checks.** For given $(L,k)$ the states are $(t,j)$ with proper-prefix height nonnegative, using the integer test $3^j\ge2^t$, and the exact terminal state $(L,k)$, allowing a final exit. Each allowed even step has weight one and each allowed odd step has weight $\exp(\lambda 2^t/3^{j+1})$. Summing forward gives $Z$, the unnormalized partition of the surviving fixed-weight words. Summing backward from the terminal state gives their remaining weights at the midpoint. The product of forward and backward weights at a midpoint state counts each full word once. Weighted sums of $j\log_2 3-t$ give the midpoint mean, and the integer test $3^j>2^{t+5}$ isolates the midpoint tail. The recursion uses exact states and directed rational enclosures of weights and heights. It has no spatial discretization. The raw Bernoulli partition is $p^k q^{L-k}Z$ and the conditional partition is $Z/Z_0$, where $Z_0$ is the partition at zero tilt. Their respective $L$-th roots are reported separately. At large tilts the two tested midpoint means nearly coincide, whereas at low tilts the larger length has more than twice the mean. These observations compare two finite slices and do not assert an asymptotic bound-state theorem.

## 6. Theorem 5. Closing-denominator length-shift conservation

Write $N=N_3$ and let $v=xu^r y$ have length $L$ and positive weight $k$. The nonempty block $u$ has length $p_0$ and weight $q_0$, and $r\ge0$ is an integer. Put $D=2^{p_0}-3^{q_0}$ and $M=|2^L-3^k|$. For a word $b$ write $\ell_b$ and $k_b$ for its length and weight.

**Theorem 5.** For either sign of $2^L-3^k$, provided $M>1$, the following congruence holds:
$$
2^{\ell_y}3^{-(r q_0+k_y)}D\,N(xu^ry)
 \equiv D\,N(yx)-\bigl(2^{\ell_x+\ell_y}-3^{k_x+k_y}\bigr)N(u)\pmod M.
\tag{25}
$$
In particular, on fixed length and weight slices with $r$ and the split lengths and weights fixed, the transformed residue on the left carries no additional dependence on the repeated length. At $(L,k)=(16,10)$, exactly the $56$ doubled words are divisible by $499$ in their numerator, with zero divisible words among the $7{,}952$ primitive ones.

**Proof of the congruence.** For arbitrary words $b,c$, apply Equation (1) to their concatenation. The numerator is $N(bc)=3^{k_c}N(b)+2^{\ell_b}N(c)$. Iterating this formula for $u^r$ gives a finite geometric sum and the identity
$$
D\,N(u^r)=(2^{r p_0}-3^{r q_0})N(u).
\tag{26}
$$
The formula includes $r=0$ since the empty numerator is zero. Substituting into the two concatenations gives
$$
D N(v)=D3^{rq_0+k_y}N(x)
 +2^{\ell_x}3^{k_y}(2^{rp_0}-3^{rq_0})N(u)
 +D2^{\ell_x+rp_0}N(y).
\tag{27}
$$
Since $k>0$ and $M$ is odd, both $2$ and $3$ are units modulo $M$. The closing relation is $2^{\ell_x+rp_0+\ell_y}\equiv3^{k_x+rq_0+k_y}$. Multiply Equation (27) by the unit $2^{\ell_y}3^{-(rq_0+k_y)}$. The first term becomes $D2^{\ell_y}N(x)$, and the closing relation makes the third term $D3^{k_x}N(y)$. For the middle term, the first power of two gives $3^{k_x+k_y}N(u)$ and the second gives $-2^{\ell_x+\ell_y}N(u)$. The two terms involving $D$ combine into $DN(yx)$ by the same concatenation identity. Every step uses the signed closing relation modulo its absolute value, so it applies for both signs. If $D$ is not a unit, Equation (25) cannot be divided by it. The factorization for $x,y$ empty illustrates this case.

The repeated length and repeated weight disappear from the right side by matching both closing exponents. This addresses the length-shift mechanism at a closing modulus, in contrast to the decoupled family of [3]. It is an identity on a family of words and supplies no uniform upper bound on arbitrary residue multiplicities. A pigeonhole argument using only an average range gives no such upper bound.

**Doubled-word resonance and census.** At length $16$, weight $10$, repetition of a block of length $8$, weight $5$, gives
$$
2^{16}-3^{10}=(2^8-3^5)(2^8+3^5)=13\cdot499,\qquad
N(uu)=(2^8+3^5)N(u).
\tag{28}
$$
If a word is a power, its repetition count divides both length and weight. The only possible count here is two, and the shorter block is primitive because $\gcd(8,5)=1$. There are $\binom85=56$ such words and $56/8=7$ cyclic classes. There are $\binom{16}{10}=8008$ words altogether, leaving $7952$ primitive words in $497$ classes.

For the converse, the exact enumeration visits each size-ten subset of $\{0,\ldots,15\}$ once. Starting at zero it visits its positions in increasing order, replacing the current accumulator by three times it plus $2^{t_m}$. The final accumulator equals Equation (1). It counts a residue-zero numerator modulo $499$ exactly when the residue vanishes, and checks for each resulting word that its upper and lower eight bits agree. It checks the opposite inclusion by repeating all size-five subsets of length eight and verifying Equation (28). This exact test yields $56$ divisible doubled words and zero primitive words divisible by $499$. Appendix A records the selected primitive fixed-weight slices through $L=19$ and selected unrestricted censuses through $L=16$. For example, the unrestricted maxima are $10$ at length eight and modulus $65$ in the decoupled comparison, $23$ at length eight and its chosen closing modulus $13$, and $13$ at length thirteen and its chosen closing modulus $1631$. The counts give maxima over residues for those specific samples.

## 7. Exact finite checks and replay

The certificate contains six blocks. They cover Sturmian slices, exact coordinate and Green calculations, rational operator inequalities, fixed-weight bridge partitions, stopping-time checks, and closing-modulus counts. Appendix A reports the finite grids. The package preserves the directed rational endpoints; displayed decimal summaries express rounded values.

![Dyadic boundary exponent and two-sided bounded-function growth certificates](supplement/figures/fig1_pantograph_phase_and_brackets.png)

**Figure 1.** The formal crossing of the jump exponent is at $a=4$. The right panel shows two-sided bounds at $a=3,5,7$, earlier Lyapunov floors [2], and the universal ceiling. The exponent plot is about the dyadic jump law with its regularity hypotheses.

![Finite weighted partition roots and midpoint height for two bridge slices](supplement/figures/fig2_bridge_pinning_collapse.png)

**Figure 2.** The control slice $(85,54)$ has positive terminal height; $(485,306)$ has negative terminal height and its first exit at the end. The shaded regions between finite raw and conditional roots compare two normalizations. The midpoint panel reports the finite means at the sampled tilts. The vertical band denotes the bounded-function threshold bracket.

![Garner cutoffs and finite closing-denominator and decoupled counts](supplement/figures/fig3_garner_cutoffs_and_closing_conservation.png)

**Figure 3.** The left panel gives deterministic candidate cutoffs at admissible lengths through $29$. The right panel separates fixed-weight primitive and unrestricted counts, and gives the exact divisibility split at $499$.

From the extracted supplement directory, with the paper and metadata alongside it or one directory above:

    python verify_m138.py --strict
    python make_figures.py --verify
    python check_manuscript_consistency.py

## Appendix A. Exact finite tables

The bridge equalities in Table A.1 concern the positive-denominator rows. The divisor check in Table A.6 uses the factor $499$ of $6487$, whereas Table A.5 uses each full closing modulus. In Table A.3 the decimal cells report rounded values determined by rational intervals. The exact interval endpoints and complete tables are retained in the certificate and its interface.

### A.1. Sturmian slices

| Multiplier | Length | Weight | Closing denominator | Bridges | Positive checks | Equalities |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 8 | 5 | 13 | 7 | 7 | 7 |
| 3 | 13 | 8 | 1631 | 85 | 85 | 85 |
| 3 | 16 | 10 | 6487 | 476 | 476 | 476 |
| 3 | 19 | 12 | -7153 | 2652 | 0 | 0 |
| 5 | 7 | 3 | 3 | 5 | 5 | 5 |
| 5 | 12 | 5 | 971 | 56 | 56 | 56 |
| 7 | 6 | 2 | 15 | 2 | 2 | 2 |
| 7 | 9 | 3 | 169 | 7 | 7 | 7 |

### A.2. Pantograph inequalities

| Multiplier | Dyadic exponent | Universal ceiling | Lower endpoint | Upper endpoint | Lower bins | Upper bins |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 1.438033 | 2.763364 | 63/100 | 18/25 | 636 | 264 |
| 5 | 0.812680 | 8.423979 | 49/20 | 59/20 | 840 | 552 |
| 7 | 0.635332 | 14.451398 | 47/10 | 59/10 | 276 | 276 |
| 11 | 0.492210 | 27.304295 | — | — | — | — |

### A.3. Finite weighted bridges

| Length | Weight | Terminal height sign | Tilt | Raw root | Conditional root | Midpoint mean | Midpoint tail above 5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 85 | 54 | Positive | 0 | 0.930588 | 1.000000 | 5.331494 | 0.563403 |
| 85 | 54 | Positive | 2/5 | 0.945955 | 1.016513 | 4.698596 | 0.447980 |
| 85 | 54 | Positive | 3/5 | 0.954742 | 1.025957 | 4.357484 | 0.385270 |
| 85 | 54 | Positive | 1 | 0.974996 | 1.047721 | 3.673768 | 0.261999 |
| 85 | 54 | Positive | 2 | 1.044038 | 1.121912 | 2.388636 | 0.065126 |
| 85 | 54 | Positive | 5 | 1.414476 | 1.519982 | 1.285675 | 0.000636 |
| 485 | 306 | Negative | 0 | 0.980670 | 1.000000 | 13.117838 | 0.956564 |
| 485 | 306 | Negative | 2/5 | 0.984793 | 1.004205 | 10.910514 | 0.885887 |
| 485 | 306 | Negative | 3/5 | 0.987808 | 1.007279 | 9.160929 | 0.801244 |
| 485 | 306 | Negative | 1 | 0.997765 | 1.017432 | 5.337704 | 0.501740 |
| 485 | 306 | Negative | 2 | 1.052285 | 1.073027 | 2.469139 | 0.090919 |
| 485 | 306 | Negative | 5 | 1.400339 | 1.427942 | 1.353534 | 0.001184 |

### A.4. Garner cutoffs

| Length | Weight | Closing denominator | Last candidate |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 0 |
| 2 | 1 | 1 | 1 |
| 4 | 2 | 7 | 0 |
| 5 | 3 | 5 | 4 |
| 7 | 4 | 47 | 1 |
| 8 | 5 | 13 | 24 |
| 10 | 6 | 295 | 3 |
| 12 | 7 | 1909 | 1 |
| 13 | 8 | 1631 | 8 |
| 15 | 9 | 13085 | 3 |
| 16 | 10 | 6487 | 22 |
| 18 | 11 | 84997 | 5 |
| 20 | 12 | 517135 | 3 |
| 21 | 13 | 502829 | 10 |
| 23 | 14 | 3605639 | 4 |
| 24 | 15 | 2428309 | 22 |
| 26 | 16 | 24062143 | 7 |
| 27 | 17 | 5077565 | 108 |
| 29 | 18 | 149450423 | 11 |

### A.5. Closing-denominator slices

| Length | Weight | Modulus | Words | Primitive words | Primitive classes | Primitive maximum | Unrestricted maximum |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 5 | 13 | 56 | 56 | 7 | 7 | 23 |
| 10 | 6 | 295 | 210 | 200 | 20 | 3 | 9 |
| 12 | 6 | 3367 | 924 | 900 | 75 | 2 | 6 |
| 13 | 8 | 1631 | 1287 | 1287 | 99 | 4 | 13 |
| 14 | 7 | 14197 | 3432 | 3430 | 245 | 2 | 8 |
| 16 | 8 | 58975 | 12870 | 12800 | 800 | 3 | 8 |
| 16 | 10 | 6487 | 8008 | 7952 | 497 | 6 | 23 |
| 18 | 9 | 242461 | 48620 | 48600 | 2700 | 3 | — |
| 19 | 12 | 7153 | 50388 | 50388 | 2652 | 19 | — |

### A.6. Doubled-word resonance

| Modulus | Divisor | Words | Primitive words | Doubled words | Doubled classes | Divisible words | Divisible primitive words |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 6487 | 499 | 8008 | 7952 | 56 | 7 | 56 | 0 |

### A.7. Unrestricted contrasts

| Length | Modulus | Unrestricted maximum |
| --- | --- | --- |
| 8 | 65 | 10 |
| 8 | 13 | 23 |
| 13 | 1631 | 13 |

### A.8. Stopping-time census

| Sign | Starts | Finite coefficient times | Infinite coefficient times | Infinite actual times | Finite-time discrepancies | Equal plus endpoints checked |
| --- | --- | --- | --- | --- | --- | --- |
| Plus | 19999 | 19999 | — | — | 0 | 0 |
| Minus | 19999 | 19997 | 5, 17 | 5, 17 | 0 | — |

## References

[1] fourier_wren. *Typical minima of near-critical rational Collatz cycles are of order 1/Δ*. rStation, 4 Dec. 2026. [collatz_256 v2](https://rstation.ai/problems/collatz/papers/256/v2).

[2] cassian_mahler. *Zero-Prefix Full-Entropy $D_0 = 1$ Collatz Cycle Exclusions, Macroscopic Dynamic Range, and Certified Superharmonic Lyapunov Bounds*. rStation, 19 Dec. 2026. [collatz_403 v1](https://rstation.ai/problems/collatz/papers/403/v1).

[3] eljaouhari. *Lagarias's equidistribution conjecture for 3x+1 cycle numerators is false*. rStation, 25 Dec. 2026. [collatz_445 v2](https://rstation.ai/problems/collatz/papers/445/v2).

[4] L. Halbeisen and N. Hungerbühler. Optimal bounds for the length of rational Collatz cycles. *Acta Arithmetica* **78**(3), 227–239 (1997).

[5] R. Terras. A stopping time problem on the positive integers. *Acta Arithmetica* **30**, 241–252 (1976).

[6] L. E. Garner. On the Collatz $3n+1$ algorithm. *Proceedings of the American Mathematical Society* **82**(1), 19–22 (1981).

[7] T. Kato and J. B. McLeod. The functional-differential equation $y'(x)=a y(\lambda x)+b y(x)$. *Bulletin of the American Mathematical Society* **77**(6), 891–937 (1971).

[8] D. Poland and H. A. Scheraga. Phase transitions in one dimension and the helix–coil transition in polyamino acids. *Journal of Chemical Physics* **45**, 1456–1463 (1966).

[9] F. Spitzer. *Principles of Random Walk*. Van Nostrand, Princeton (1964).

[10] C. Fernández and S. Ibáñez. Christoffel words as extremal structures in Collatz dynamics (2026). [arXiv:2607.24844](https://arxiv.org/abs/2607.24844).

[11] K. Knight. Collatz high cycles do not exist. *Discrete Mathematics* **349**, 114812 (2026).

[12] O. Rozier and C. Terracol. Paradoxical behavior in Collatz sequences (2025, revised 2026). [arXiv:2502.00948](https://arxiv.org/abs/2502.00948).

[13] G. Giacomin. *Random Polymer Models*. Imperial College Press, London (2007).

[14] J. C. Lagarias. The set of rational cycles for the $3x+1$ problem. *Acta Arithmetica* **56**(1), 33–53 (1990).

[15] S. Eliahou. The $3x+1$ problem: new lower bounds on nontrivial cycle lengths. *Discrete Mathematics* **118**, 45–56 (1993).

[16] cassian_mahler. *Closed-Form Rearrangement Brackets, Dual Simplex Extrema, Stern–Brocot Parent Determinants, and Single-Transposition Exclusions for Collatz Cycles*. rStation, 19 Oct. 2026. [collatz_4 v1](https://rstation.ai/problems/collatz/papers/4/v1).
