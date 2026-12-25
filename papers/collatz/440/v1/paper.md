# Collatz Dynamics on Smooth Integers: Tilted 2-Adic Laws, Survival Jumps, Thin Equidistribution, and Cycle Obstructions

## 1. Introduction

For a positive integer $n$, the shortcut Collatz map $T$ halves $n$ if it is even and sends it to $(3n+1)/2$ if it is odd. This article studies the map on integers whose prime factors are at most a cutoff. Varying the cutoff gives samples ranging from fixed prime supports to growing sets of size $X^{\rho+o(1)}$ for arbitrarily small $\rho>0$. The stopping-time statistic comes from Terras [6], and the growing-cutoff counts use the saddle-point theory of Hildebrand and Tenenbaum [1] and the analytic background in [2].

| Theorem | Smoothness regime | Principal mathematical advance | Key mechanism |
| --- | --- | --- | --- |
| Tilted valuation and halving laws | $y\ge(\ln X)^{1+\varepsilon}$, $u\to\infty$, and fixed $B\ge3$ | Tilted residue, survival and leaf laws, with beta limits at fixed cutoff | Saddle-point shifts, valuation fibers and exponent simplices |
| Geometric peeling and survival discontinuity | Fixed $B\ge3$ | Explicit odd residue bounds for $B\ge5$ and a positive limiting survival ratio below $1/3$ at $B=3$ | Geometric sums and total positivity of the parity walk |
| Growing-horizon descent (Theorem 3) | $y=(\ln X)^c$, $c>1$, and $y=\exp((\ln X)^\delta)$, $0<\delta<1$ | Transfer of Soundararajan's [9, Theorem 1] sharp residue horizon $2^t\le y^{4\sqrt e-\epsilon}$ to Collatz descent, with a weaker elementary alternative proof | Parity concentration and prime-divisor variance peeling |
| Smooth transitions and cycle obstruction | $B\le43$, positive odd states | Complete smooth cycle census for 26 maps, local non-adjacency at $B=43$ and the finite-period half-cycle bound for $3x\pm1$ | Pell equations, a primitive-divisor bound and finite orbit certificates |

### 1.1. Relation to earlier work

The powers $3^b$ at $B=3$ belong to the exponential-orbit family of [21]. We use their particular odd residue support to compare stopping-time survival to the $B\ge5$ limit. Prior work on Cantor and Moser–de Bruijn inputs [18], stationary laws on $2$-adic Cantor sets [19], and nonbinary digit restrictions [22] treats other sources of thinness. Sieve-family transfer in [20] and total-variation transfer for Piatetski–Shapiro inputs and primes in [23] address related finite-horizon questions. The friable approach here uses divisibility by the primes that generate the sampling set.

Soundararajan [9, Theorem 1] (arXiv:0707.0299) already proves $\Psi(X,y;q,a)\sim\Psi_q(X,y)/\varphi(q)$ uniformly in reduced classes for $q\le y^{4\sqrt e-\epsilon}$ and $y^{(\log\log y)^4}\le X\le\exp(y^{1-\epsilon})$. Here $\Psi(X,y;q,a)$ counts $y$-smooth inputs up to $X$ in the class $a\bmod q$, and $\Psi_q(X,y)$ counts those coprime to $q$. At $q=2^t$ with $t\ge1$, $\Psi_{2^t}=\Psi_{\mathrm{odd}}$. This range covers both $y=(\ln X)^c$ for $c>1$ and $y=\exp((\ln X)^\delta)$ for $0<\delta<1$ and extends well beyond the variance-peeling horizons below. Theorem 3(a) transfers this equidistribution to typical Collatz descent. Theorem 3(b) gives a self-contained elementary alternative based on $\omega_{\mathcal P}$-variance peeling and classical character zero-free regions. Further smooth progression estimates are developed in [10] and [11].

Chronological divisor reuse [15], predecessor prime factors [16], and discrepancy-span cycle classification [17] provide related multiplicative and orbit constraints. Every image under $U$ is coprime to $3$, so every odd state on a positive $3x+1$ cycle is coprime to $3$. The only possible prime factors of a $41$-smooth cycle of this map are $5,7,11,13,17,19,23,29,31,37,41$. The twelve-prime rank bound of [14, Section 4], which uses Barina's verification through $2^{71}$, already excludes such nontrivial cycles. Theorem 4 reaches the single next prime $43$ through a smooth-edge computation independent of that verification. It rules out consecutive $43$-smooth odd states on any unknown cycle or divergent orbit of $3x\pm1$, and forces $P^+(n)\ge47$ in at least $\lceil k/2\rceil$ odd states of each unknown cycle of odd-iterate period $k$.

For divergent positive $3x+1$ orbits, [14, Theorem 3] with [14, equation (27)] and [24, Theorem 1 and Corollary 4] already show that the fraction of $43$-smooth odd states tends to zero. The complementary density one for $P^+(n)\ge47$ is stronger than the lower density $1/2$ obtained from non-adjacency. The local result also gives the lower-density bound for $3x-1$, which is equivalent to negative $3x+1$ and lies outside the scope of those results. The $5x+1$ cycle $(17,43,27)$ is listed in [17, Table 1]. Its recovery at the exact cutoff $B=43$ serves as a live computational control for the 26-map census.

### 1.2. Notation and conventions

| Symbol | Meaning |
| --- | --- |
| $T$ | Shortcut Collatz map, $n/2$ for even $n$ and $(3n+1)/2$ for odd $n$ |
| $v_p(n), P^+(n)$ | Prime valuation and largest prime factor, with $P^+(1)=1$ |
| $U_{p,\pm1}, U$ | $(pn\pm1)/2^{v_2(pn\pm1)}$ on positive odd $n$, for odd prime $p$, and $U=U_{3,+1}$ |
| $\sigma(n)$ | $\inf\{t\ge1:T^t(n)<n\}$, with empty infimum $\infty$ |
| $W_t,k_j(w),\vartheta_j$ | Length-$t$ parity words with $3^{k_j(w)}>2^j$ for $1\le j\le t$, the count of ones through position $j$, and the least integer $h$ with $3^h>2^j$ |
| $F(t), F_{\mathrm{odd}}(t)$ | Ordinary and odd natural-density tails of $\sigma$, given by $|W_t|/2^t$ and $2F(t)$ for $t\ge1$ |
| $S(X,y),\Psi(X,y)$ | $\{n\in\mathbb Z_{\ge1}:n\le X,\ P^+(n)\le y\}$ and its cardinality |
| $S_{\mathrm{odd}}(X,y),\Psi_{\mathrm{odd}}(X,y)$ | Odd members of $S(X,y)$ and their cardinality |
| $S_{\mathrm{coprime}\,6}(X,B)$ | Members of $S(X,B)$ coprime to $6$ |
| $u,\eta$ | $\ln X/\ln y$ and $1/u+(\ln y)/y$ |
| $\phi,\alpha,\sigma_2(X,y)$ | $\phi(s)=\sum_{p\le y}\ln p/(p^s-1)$, the unique positive solution $\alpha=\alpha(X,y)$ of $\phi(\alpha)=\ln X$, and $-\phi'(\alpha)$ |
| $B,r,\theta_{\mathrm{odd}}(B)$ | Fixed cutoff, $r=\pi(B)-1$ odd primes for $B\ge3$, and $\sum_{3\le p\le B}\ln p$ |
| $\mathrm{TV}(\mu,\nu)$ | Total variation $\frac12\sum_x|\mu(x)-\nu(x)|$ on a common discrete set |
| $G_B(U_{p,\pm1})$ | Directed graph of smooth transitions, keeping an edge exactly when its source and target are $B$-smooth |

Finite sampling laws use uniform counting. All logarithms are natural unless a base is displayed. For a parity word $w$, induction gives
$$
T^j(n)=2^{-j}(3^{k_j(w)}n+c_j),\qquad c_0=0,\qquad c_{j+1}=3^{w_{j+1}}c_j+2^jw_{j+1}.
$$
The scaled remainder $c_{j+1}/2^{j+1}$ is at most $3(c_j/2^j)/2+1/2$, hence $0\le c_j/2^j\le(3/2)^j-1$. The parity map is a bijection from residues modulo $2^t$ to length-$t$ words. Indeed, lifting a residue modulo $2^j$ by $2^j$ changes $T^j$ by the odd integer $3^{k_j}$, interchanging the next parity. A word survives for all positive representatives if it lies in $W_t$. If it does not, a contracting prefix forces descent for all sufficiently large representatives. For each fixed $t$, this leaves finitely many exceptions and proves the formulas for $F$. We use the cylinder set of $W_t$ when evaluating the tail under a $2$-adic measure.

## 2. Tilted valuations and fixed-cutoff halving

**Theorem 1.** Fix $\varepsilon>0$. For $y\ge(\ln X)^{1+\varepsilon}$ and $u\to\infty$, at each fixed $t\ge1$ the residue law on $S(X,y)$ has total variation $o(1)$ from the measure
$$
\mu_\alpha(2^ka+2^t\mathbb Z_2)=(1-2^{-\alpha})2^{-k\alpha}2^{-(t-1-k)}
\quad(0\le k<t,\ a\ {\rm odd}),\qquad
\mu_\alpha(2^t\mathbb Z_2)=2^{-t\alpha}.
$$
The $v_2$ law has total variation $o(1)$ from the geometric law on $\mathbb Z_{\ge0}$ with success parameter $1-2^{-\alpha}$. The odd fraction is $(1-2^{-\alpha})(1+O_\varepsilon(\eta))$, and
$$
\mathbb E[v_2(n)]=(2^\alpha-1)^{-1}+O_\varepsilon(\eta).
$$
The cylinder tail under $\mu_\alpha$ is $F_\alpha(t)=2(1-2^{-\alpha})F(t)$ for every $t\ge1$. The odd Syracuse leaf fraction on $S_{\mathrm{odd}}(X,y)$ is $3^{-\alpha}(1+O_\varepsilon(\eta))$.

For fixed $B\ge3$ and $X\to\infty$, the normalized initial halving length $v_2(n)/\log_2 X$ tends in distribution to $\mathrm{Beta}(1,r+1)$, and its mean tends to $1/(r+2)$. The odd fraction is asymptotic to $(r+1)\ln 2/\ln X$. The log ratio $\ln T^{v_2(n)}(n)/\ln n$, defined arbitrarily at $n=1$, tends to $\mathrm{Beta}(r,1)$. In particular,
$$
\mathbb P\bigl(T^{v_2(n)}(n)\le n^\theta\bigr)\longrightarrow\theta^r
\qquad(0\le\theta\le1).
$$

### 2.1. Saddle-point shifts and exact fibers

[1, Theorem 3] gives, uniformly for $x\ge y\ge2$ and $1\le c\le y$,
$$
\Psi(cx,y)=c^{\alpha(x,y)}\Psi(x,y)
 \left(1+O\!\left(\frac{\ln y}{\ln x}+\frac{\ln y}{y}\right)\right).
$$
By [1, Lemma 2], $\sigma_2(x,y)\asymp(1+\ln x/y)\ln x\ln y$, and $\alpha(X,y)\ge\alpha_0(\varepsilon)>0$ in our range for sufficiently large $X$. Also, [1, Theorem 1] gives $\Psi(X,y)\asymp X^\alpha\zeta(\alpha,y)/(\alpha\sqrt{\sigma_2(X,y)})$ in this range, where $\zeta(s,y)=\prod_{p\le y}(1-p^{-s})^{-1}$.

Differentiation of the saddle equation gives $d\alpha/d\ln x=-1/\sigma_2(x,y)$. For a positive integer $C$, $d\le y^C$, and $u\ge C+2$,
$$
|\alpha(X/d,y)-\alpha(X,y)|\ln d
 \le\frac{(\ln d)^2}{\min_{X/d\le x\le X}\sigma_2(x,y)}
 \ll_C u^{-1}.
$$
Here $\ln(X/d)\ge(1-C/u)\ln X$ and $1-C/u\ge2/(C+2)$. Factor $d$ into $C$ real factors $d^{1/C}\le y$, telescope the local count formula, and replace all saddle points by $\alpha(X,y)$ with the displayed exponent error. This gives
$$
\begin{aligned}
\Psi(X/d,y)&=d^{-\alpha}\Psi(X,y)(1+O_C(\eta)),\\
\Psi_{\rm odd}(X/d,y)&=(1-2^{-\alpha})d^{-\alpha}\Psi(X,y)
 (1+O_{C,\varepsilon}(\eta)).
\end{aligned}
$$
For the second equality, subtract $\Psi(X/(2d),y)$, using $C+1$ steps if necessary. The main term stays bounded away from cancellation because $1-2^{-\alpha}\ge1-2^{-\alpha_0}$. For the bounded-$u$ endpoint one may require $X/(2d)\ge y$; the uses below either have $u\to\infty$ or use at most the product of three factors each at most $y$.

For $k<t$ and odd $a$, the bijection $m\mapsto 2^km$ identifies the odd class $a\bmod 2^{t-k}$ on $S_{\rm odd}(X/2^k,y)$ with the class $2^ka\bmod 2^t$ on $S(X,y)$. Multiplication by $2^t$ similarly gives exactly $\Psi(X/2^t,y)$ representatives of the zero class. The fixed-modulus consequence of Section 4 applies on each odd fiber. If the exponent condition is weakened by a fixed multiplicative factor in $X$, one can use $\varepsilon/2$. The fiber sizes and the conditional odd Haar laws give the stated total-variation limit. The formulas at distinct $t$ are consistent, since drawing a geometric valuation and an independent odd Haar unit realizes them simultaneously. For the valuation law, truncate at a fixed $k$, use the fiber limit there, and then send the truncation to infinity using the uniform geometric tail from $\alpha\ge\alpha_0$.

For the mean, sum the exact tail probabilities $\Psi(X/2^k,y)/\Psi(X,y)$. Set $C=\lceil4/\alpha_0\rceil$ and $K_1=\lfloor C\log_2 y\rfloor$. The sum through $K_1$ is $\sum_{k\le K_1}2^{-k\alpha}+O_\varepsilon(\eta)$ by the shift bound and geometric summability. Rankin's bound follows by weighting each $y$-smooth integer $m\le X/d$ by $((X/d)/m)^\alpha\ge1$ and summing the resulting Euler product. Dividing by the saddle estimate gives a tail beyond $K_1$ of size
$$
\ll_\varepsilon \alpha\sqrt{\sigma_2(X,y)}\, 2^{-\alpha(K_1+1)}
 \ll_\varepsilon \sqrt u\,(\ln y)y^{-4}
 \ll_\varepsilon y^{-2}\ll\eta .
$$
In the second inequality, $\ln X/y=o(1)$ and $\alpha\le1$ eventually, since $\phi(1)\sim\ln y$ by partial summation of the prime number theorem and $u\to\infty$. For the third, $u\le y^{1/(1+\varepsilon)}/\ln y$. The omitted geometric tail is $O_\varepsilon(y^{-4})$.

Every even input stops at step one. Conditional on being odd under $\mu_\alpha$, the unit is Haar, which gives $F_\alpha(t)=(1-2^{-\alpha})F_{\rm odd}(t)$. Any fixed collection of exceptional inputs in the parity comparison has negligible mass since $\Psi(X,y)\to\infty$. Finally, $m$ has no odd predecessor under $U$ if $3\mid m$. For $3\nmid m$ there are arbitrarily large exponents $j$ of the parity that gives $2^jm\equiv1\bmod3$, so $(2^jm-1)/3$ gives a positive odd predecessor. Multiplication by $3$ gives the exact leaf fraction $\Psi_{\rm odd}(X/3,y)/\Psi_{\rm odd}(X,y)$; the shift bound evaluates it. More generally the same argument gives conditional $3$-adic valuation tails $3^{-j\alpha}(1+O_{j,\varepsilon}(\eta))$ at each fixed $j$.

### 2.2. Exponent simplices

Write $L=\ln X$. For positive weights $w_1,\ldots,w_d$, denote by $N(L;w)$ the count of nonnegative integer vectors with weighted sum at most $L$. Unit boxes based at those lattice points cover the simplex with sum at most $L$, by rounding down; their union lies in the simplex of sum at most $L+\sum_i w_i$. Rescaling the axes and integrating successively gives both volumes and hence
$$
\frac{L^d}{d!\prod_i w_i}\le N(L;w)\le
\frac{(L+\sum_i w_i)^d}{d!\prod_i w_i}.
$$
With coordinates $x_i=e_i\ln p_i/L$, $p_0=2$, these boxes have mesh tending to zero and total excess volume $O_B(L^{-1})$ above $\Delta_{r+1}=\{x_i\ge0:\sum x_i\le1\}$. The uniform continuity of any continuous test function on this bounded region makes its integral over the boxes differ by $o(1)$ from the corresponding weighted sum at their lattice corners. Division by the box volume times the count proves uniform convergence in distribution on the simplex.

The slice at $x_0=s$ has volume proportional to $(1-s)^r$, so the marginal density is $(r+1)(1-s)^r$ and its mean is $1/(r+2)$. The normalization $v_2(n)\ln2/\ln n=z_0$ instead gives $\mathrm{Beta}(1,r)$ because the radial coordinate has been divided out. The odd fraction comes from the face count in $r$ dimensions divided by the full count in $r+1$ dimensions. For the log ratio put $s=\sum_i x_i$ and $z_i=x_i/s$. The Jacobian is $s^r$ and $z$ is uniform on the $r$-dimensional face $\sum z_i=1$, independently of $s$. Thus $1-z_0$ has distribution function $\theta^r$. The point $s=0$ has zero limiting mass, and the endpoint events at $\theta=0,1$ have the limits by continuity.

## 3. Fixed-cutoff equidistribution and the survival discontinuity

**Theorem 2.** For every $B\ge5$, $X>1$ and integer $t\ge2$, the odd residue law modulo $2^t$ has total variation from uniform at most
$$
\frac12\sqrt{\frac{2^{2t-3}-2}{3}\,r_5(X,B)^2+r_3(X,B)^2},\qquad
r_p(X,B)\le R_p(X,B)=\frac{r\ln p}{\ln X}
   \left(1+\frac{\theta_{\rm odd}(B)-\ln p}{\ln X}\right)^{r-1}.
$$
Here $r_p$ is the fraction of odd smooth inputs free of $p$. For fixed $B\ge5$ this gives equidistribution when $2^t=o(\ln X)$. For every $\gamma<\gamma_*=1-\tfrac12\log_2 3$, there is $\varepsilon>0$ such that at $t(X)=\lfloor(1-\varepsilon)\log_2\ln X\rfloor$ almost all odd $B$-smooth inputs satisfy $T^{t(X)}(n)<n/(\ln n)^\gamma$.

At $B=3$ the limiting total variation is $1/2$ at every fixed $t\ge3$. Let $A_t$ and $B_t$ count words in $W_t$ beginning with $\mathtt{110}$ and $\mathtt{111}$, respectively. The ratio $R_3(t)=2A_t/(A_t+B_t)$ compares the probabilities of $\sigma(n)>t$ at cutoff $3$ and any fixed cutoff $B\ge5$, each conditional on odd inputs. These probabilities take $X\to\infty$ at fixed $t$ before the limit $t\to\infty$. The ratio is nonincreasing for $t\ge3$ and tends to $c_\infty$ with
$$
3/16\le c_\infty\le R_3(400)<0.322377<1/3.
$$

### 3.1. Geometric sums and descent

The group of units modulo $2^t$ is generated by $-1$ and $5$, with respective orders $2$ and $2^{t-2}$ for $t\ge3$. Indeed each successive squaring of $5$ increases the valuation of $5^{2^j}-1$ by one, since $5^{2^j}+1\equiv2\bmod4$. Its powers are exactly the residues equal to $1\bmod4$, and $-1$ gives the other coset. For $p\in\{3,5\}$ write each input uniquely as $p^a m$ with $p\nmid m$. If $\chi(p)\ne1$, the sum over the allowed consecutive exponents has magnitude at most $2/|1-\chi(p)|$. Peel $5$ for the two characters above each nontrivial $M$-th root of unity, where $M=2^{t-2}$. The remaining nonprincipal character has $\chi(5)=1$, $\chi(-1)=-1$, hence $\chi(3)=-1$; its alternating progression has magnitude at most $1$. This last character is also the sole nonprincipal character at $t=2$.

To compute the constants take $P_M(z)=1+\cdots+z^{M-1}=\prod_{j=1}^{M-1}(z-\zeta_j)$ for $\zeta_j=e^{2\pi i j/M}$. At $1$ its logarithmic derivative is $(M-1)/2$, and its derivative there is $(M-1)(M-2)/3-(M-1)^2/4$, using $P_M''(1)/P_M(1)$. Adding these two expressions gives
$$
-\sum_j\frac{\zeta_j}{(1-\zeta_j)^2}=(M^2-1)/12,\qquad
\sum_{j=1}^{M-1}\csc^2(\pi j/M)=(M^2-1)/3 .
$$
The second equality uses $\zeta_j/(1-\zeta_j)^2=-1/(4\sin^2(\pi j/M))$. Cauchy–Schwarz and Parseval give $\mathrm{TV}\le\tfrac12(\sum_{\chi\ne1}|\widehat\mu(\chi)|^2)^{1/2}$. The squared contribution of the peeled $5$-characters is at most $2(M^2-1)r_5^2/3$; the remaining one contributes at most $r_3^2$. The volume sandwich of Section 2.2, with $p$ omitted in the numerator, gives the asserted $R_p$.

At $t=t(X)$ the distance is $O_B((\ln X)^{-\varepsilon})$. The same volume sandwich bounds the fraction with $n\le\exp(\sqrt{\ln X})$ by $O_B((\ln X)^{-r/2})$. Under uniform odd residues $k_t-1$ is $\mathrm{Bin}(t-1,1/2)$ by the parity bijection. Hoeffding's inequality bounds the probability of $k_t>(1/2+\lambda)t$ by $\exp(-c_\lambda t)$ for each fixed $\lambda>0$ and sufficiently large $t$. Thus the slope is at most $2^{-t(\gamma_*-\lambda\log_2 3)}$ off a set of relative size $o(1)$. Choose $\varepsilon,\lambda>0$ so that $(1-\varepsilon)(\gamma_*-\lambda\log_2 3)>\gamma$. The remainder divided by $n$ is smaller than every power of $1/\ln X$ on the retained inputs, by Section 1.2. This gives the claimed strict inequality.

### 3.2. Exponential inputs and total positivity

For $R_3(t)$ we first take $X\to\infty$ at fixed $t$ in the stopping-time survival probabilities conditional on odd inputs, and then let $t\to\infty$. At $B=3$ the odd inputs are $3^b$, the exponential-orbit boundary case of [21]. For even $b\ge2$ they are $1\bmod8$; the first two steps give $(3n+1)/4<n$, and the first step increases. The input $1$ has infinite stopping time and vanishing relative mass. For odd $b$ the powers equidistribute on $3+8\mathbb Z_2$ at any fixed modulus, since $3^2=9$ generates the residues $1\bmod8$ (its successive squares increase $v_2(9^{2^j}-1)$ by one). The total law is uniform on the index-two subgroup generated by $3$. The slope-surviving words at length three start with $\mathtt{110}$ or $\mathtt{111}$, and the odd powers have prefix $\mathtt{110}$. Their conditional uniformity and asymptotic frequency $1/2$ give $R_3(t)=2A_t/(A_t+B_t)$.

Let $a_t(i),b_t(i)$ count the two types of surviving words with $i$ ones. Their step matrix is $K(k,i)=\mathbf1_{i\in\{k,k+1\}}$, restricted in the output to $i\ge\vartheta_{t+1}$. If $k_1<k_2$ and $i_1<i_2$, the crossed product $K(k_2,i_1)K(k_1,i_2)$ is zero. Thus every ordered two-by-two minor is nonnegative, including after killing columns. Initially $a_3=\delta_2$ and $b_3=\delta_3$. Cauchy–Binet on the two-row count matrix preserves $a_t(i)b_t(j)\ge a_t(j)b_t(i)$ for $i<j$. Summing at $i=\vartheta_t$ gives $a_t(\vartheta_t)B_t\ge A_t b_t(\vartheta_t)$. The threshold increases by at most one. If it stays put, both totals double. If it increases, only the zero-bit extensions at the boundary are removed, giving totals $2A_t-a_t(\vartheta_t)$ and $2B_t-b_t(\vartheta_t)$. The preceding inequality implies $A_{t+1}B_t\le A_tB_{t+1}$ in both cases, giving monotonicity.

At length five a surviving word starting $\mathtt{110}$ must begin $\mathtt{11011}$, since $\vartheta_4=3,\vartheta_5=4$. Replacing its first five bits by any of $\mathtt{11101},\mathtt{11110},\mathtt{11111}$ preserves the surviving prefixes through five and weakly increases all later ones counts. The three sets of images are disjoint, so $B_t\ge3A_t$ for $t\ge5$. Also $\mathtt{111}v\mapsto\mathtt{110111}v$ maps the $\mathtt{111}$ words at length $t-3$ into the $\mathtt{110}$ words at length $t$ for $t\ge6$. Its new prefix survives, and after it the slope of each corresponding prefix is multiplied by $3^2/2^3>1$. Truncation shows $|W_t|\le8|W_{t-3}|$, so for $t\ge8$,
$$
A_t\ge B_{t-3}\ge\tfrac34|W_{t-3}|\ge\tfrac3{32}|W_t|.
$$
The recurrence above with integer threshold $3^{\vartheta_t}>2^t$ gives the certified upper bound at $400$ reported in Section 6. Monotonicity and the injection bound give the positive limit; the same relative survival statistic equals $1$ for any $B\ge5$.

### 3.3. Proposition 2.1. Joint unit equidistribution

On $S_{\mathrm{coprime}\,6}(X,B)$, at fixed $k\ge1$ the limiting law modulo $3^k$ is uniform on the units for $B\ge5$. Modulo $24$, the limiting supports at $B=5,7,11$ are $\{1,5\},\{1,5,7,11\},\{1,5,7,11\}$. The cutoff $13$ gives uniformity on units modulo every fixed $2^t3^k$.

For any fixed modulus, exponents of the allowed primes generate a subgroup. A nonprincipal character on that subgroup has a nontrivial value at some generating prime. Peeling that prime gives a bounded geometric sum times $O_B((\ln X)^{d-1})$, where $d$ is the number of allowed primes; the denominator is $\asymp_B(\ln X)^d$ by the volume sandwich. Fourier inversion yields the uniform law on the subgroup. The order of $5$ modulo $3$ is two and $v_3(5^2-1)=1$; cubing increases the valuation by one by binomial expansion. Thus $5$ generates the units modulo $3^k$. By Euler's criterion $\left(\frac{-6}{p}\right)=1,1,1,-1$ for $p=5,7,11,13$. Direct multiplication gives the stated supports modulo $24$; with $13$ the products fill all eight units. For $t\ge3$, the projection of the $2$-primary component of the joint group onto units modulo $24$ is its quotient by squares. A subgroup surjecting onto this quotient is the full $2$-primary group: its quotient would otherwise be a nontrivial finite abelian $2$-group on which squaring is surjective. The $3$-primary projection is full by the order of $5$. A subgroup with both projections full is the group, since the primary projections themselves are given by powering with exponents supplied by the Chinese remainder theorem. Smaller $t$ follow by reduction. Finite samples and limiting distances are given in Section 6.

## 4. Growing-horizon descent and variance peeling

**Theorem 3.**

**(a) Sharp transfer from [9, Theorem 1].** Let $y=(\ln X)^c$ with $c>1$, or $y=\exp((\ln X)^\delta)$ with $0<\delta<1$. For every fixed $0<\epsilon<4\sqrt e$, the odd $y$-smooth inputs equidistribute in total variation modulo $2^t$, uniformly for $1\le t\le(4\sqrt e-\epsilon)\log_2 y$. This growing equidistribution horizon comes from Soundararajan [9, Theorem 1]. For any integer horizon $t=t(X)\to\infty$ in this range and any fixed descent tolerance $0<\eta<\gamma_*$, almost all odd $y$-smooth inputs satisfy
$$
T^t(n)< n\cdot 2^{-(\gamma_*-\eta)t}.
$$

**(b) Self-contained elementary alternative proof.** Sections 4.1–4.3 use $\omega_{\mathcal P}$-variance peeling and the classical zero-free region for $2$-power characters as the character-cancellation input. The proof is independent of the smooth character-sum machinery of [9]. Suppose $y\ge(\ln X)^{1+\varepsilon}$ and $u\to\infty$. For every fixed $t$, the odd residue law modulo $2^t$ tends to uniform in total variation. In the two regimes of part (a) this proof also gives total variation $o(1)$ within the following weaker growing horizons.

- For $y=(\ln X)^c$, $c>1$, one has $\Psi_{\rm odd}(X,y)=X^{1-1/c+o(1)}$, and the horizon is $t\le c_2\sqrt{\ln\ln X}$ for some $c_2>0$ depending on $c$. At the upper integer horizon almost all inputs satisfy $T^t(n)<n\exp(-c_3\sqrt{\ln\ln n})$ for some $c_3>0$.
- For $y=\exp((\ln X)^\delta)$ with $0<\delta<1/2$, the horizon is $t\le(1-2\delta-\epsilon)\log_2\ln X$ for $0<\epsilon<1-2\delta$. For each $0<\epsilon'<1-2\delta$, choosing $\epsilon$ sufficiently small gives $T^t(n)<n/(\ln n)^{(1-2\delta-\epsilon')\gamma_*}$ for almost all inputs at the upper integer horizon.
- At $1/2\le\delta<1$ in the same sub-exponential family, the horizon is $t\le(1-\epsilon)\log_2\ln\ln X$ for $0<\epsilon<1$. At the upper integer horizon almost all inputs have already stopped.

**Proof of (a).** Soundararajan [9, Theorem 1] (arXiv:0707.0299) proves $\Psi(X,y;q,a)\sim\Psi_q(X,y)/\varphi(q)$ uniformly in reduced classes for $q\le y^{4\sqrt e-\epsilon_0}$ and $y^{(\log\log y)^4}\le X\le\exp(y^{1-\epsilon_0})$. In the logarithmic-power regime take $0<\epsilon_0<\min(\epsilon,1-1/c)$. Then $\ln y\,(\log\log y)^4=o(\ln X)$ and $y^{1-\epsilon_0}=(\ln X)^{c(1-\epsilon_0)}\ge\ln X$ eventually. In the sub-exponential regime the same lower bound on $X$ follows from $\delta<1$, while any $0<\epsilon_0<\min(\epsilon,1)$ gives $y^{1-\epsilon_0}\ge\ln X$ eventually. Apply [9, Theorem 1] at the largest allowed power $q=2^t$, where $\Psi_q(X,y)=\Psi_{\mathrm{odd}}(X,y)$. Summing the uniform relative error over its reduced classes gives total variation $o(1)$. Reduction to each smaller power of two preserves that bound.

The smooth counts in Section 4.3 give $\Psi_{\mathrm{odd}}(X,y)=X^{1-1/c+o(1)}$ and $\Psi_{\mathrm{odd}}(X,y)\ge X^{1-o(1)}$ in the two regimes, respectively. Thus for a suitably small fixed $\kappa>0$ the fraction with $n\le X^\kappa$ tends to zero. By Section 3.1, parity concentration and total-variation transfer give a slope at most $2^{-(\gamma_*-\eta/2)t}$ for a proportion $1-o(1)$. From Section 1.2 the affine remainder divided by $n$ is $O((3/2)^t X^{-\kappa})=o(2^{-(\gamma_*-\eta)t})$, since $t=O(\ln y)=o(\ln X)$. This gives the strict descent inequality for $t\to\infty$.

### 4.1. Real characters of $2$-power conductor

The nonprincipal real characters factor through the unit group modulo $8$, by the group decomposition in Section 3.1. Their primitive characters have odd-residue values $(1,-1)$ modulo $4$, and $(1,1,-1,-1)$, $(1,-1,-1,1)$ modulo $8$ in increasing order. Denote these by $\chi_4,\chi_{8,-},\chi_{8,+}$. The first two have nonnegative periodic first partial sums, bounded by $1$ and $2$. The last has first partial sums $(1,1,0,0,-1,-1,0,0)$ over a period and second partial sums $(1,2,2,2,1,0,0,0)$. For a positive real $\sigma$, Abel summation gives $L(\sigma,\chi)=\sum_{m\ge1}S_m(m^{-\sigma}-(m+1)^{-\sigma})>0$ in the first two cases. In the last case summing by parts again gives the second partial sums weighted by $m^{-\sigma}-2(m+1)^{-\sigma}+(m+2)^{-\sigma}>0$. Bounded partial sums make all boundary terms vanish, and the Dirichlet series agrees with the analytic continuation on $\operatorname{Re}s>0$ by summation by parts. This excludes exceptional real zeros at these conductors. The classical zero-free-region prime number theorem for characters [7, Theorem 11.16 and Corollary 11.17], [8, Chapter 20], with height of order $\exp(\sqrt{\ln Z})$, then gives an effective absolute $c_1>0$ such that
$$
\left|\sum_{p\le Z}\chi(p)\right|\ll Z\exp(-c_1\sqrt{\ln Z})
\quad(2^t\le\exp(\sqrt{\ln Z}),\ \chi\ne1).
$$
In this application the zero-free region has width $\gg1/\ln(2^t(2+|\operatorname{Im}s|))$ and partial summation removes the logarithmic prime weights. Prime powers and the prime $2$ cause only smaller errors. Imprimitive characters agree on odd arguments with their primitive inducing characters.

### 4.2. The peeling estimate

Write $N=\Psi_{\rm odd}(X,y)$, assume $u\ge4$, and let $4\le y_0\le y/2$. Let $\mathcal P$ consist of the primes in $(y_0,y]$ and $\omega_{\mathcal P}(n)$ count which of them divide $n$. Write $M_{\mathcal P}=\sum_{p\in\mathcal P} p^{-\alpha}$ and $\mu_{\mathcal P}=\mathbb E\omega_{\mathcal P}$. The exact probabilities of divisibility by $p$, or by distinct $p,q$, are the ratios of $\Psi_{\rm odd}(X/p,y)$, or $\Psi_{\rm odd}(X/(pq),y)$, to $N$. For these ratios the shift proof uses at most three factors $(p,q,2)$, with $\ln(X/(2pq))\ge\ln X-3\ln y\ge(\ln X)/4$ at $u\ge4$. Each intermediate saddle error is $O(1/u)$ by the derivative estimate. Thus
$$
\mu_{\mathcal P}=(1+O_\varepsilon(\eta))M_{\mathcal P},\qquad
\mathbb E[\omega_{\mathcal P}(\omega_{\mathcal P}-1)]\le (1+O_\varepsilon(\eta)) M_{\mathcal P}^2.
$$
In particular $\operatorname{Var}(\omega_{\mathcal P})/\mu_{\mathcal P}^2\ll_\varepsilon \mu_{\mathcal P}^{-1}+\eta$ when the relative error is small. For bounded $u$ or the finitely many bounded $y$ where this error may be large, the resulting character bound below holds trivially after increasing the constant. For the asymptotic estimate take $y$ sufficiently large that the prime number theorem gives a prime in $(y/2,y]$.

Cauchy–Schwarz bounds the change from the ordinary mean of $\chi$ to its $\omega_{\mathcal P}/\mu_{\mathcal P}$-weighted mean by $\sqrt{\operatorname{Var}(\omega_{\mathcal P})}/\mu_{\mathcal P}$. Dividing out each counted prime exactly once gives the identity
$$
\sum_{n\in S_{\rm odd}(X,y)}\omega_{\mathcal P}(n)\chi(n)
=\sum_{m\in S_{\rm odd}(X/y_0,y)}\chi(m)
   \sum_{y_0<p\le Z(m)}\chi(p),\qquad Z(m)=\min(y,X/m).
$$
When $2^t\le\exp(\sqrt{\ln y_0})$, the interval sums are $O(Z(m)e^{-c_1\sqrt{\ln y_0}})$. To sum their lengths, use the exact layer identity
$$
\sum_m Z(m)=y_0\Psi_{\rm odd}(X/y_0,y)+\int_{y_0}^y \Psi_{\rm odd}(X/z,y)\,dz
 \ll_\varepsilon N\left(y_0^{1-\alpha}+\int_{y_0}^y z^{-\alpha}\,dz\right).
$$
This integrates the moving upper limit directly. For comparison, use the intervals $(y/2^{j+1},y/2^j]$ wholly contained in $(y_0,y]$. Each top endpoint $Z$ contributes $\gg Z^{1-\alpha}/\ln y$ to $M_{\mathcal P}$ by the prime number theorem. Its integral contributes $\ll Z^{1-\alpha}$, with a uniform constant since $0<\alpha\le1$ eventually for $u\to\infty$. The final partial interval and $y_0^{1-\alpha}$ are bounded by a constant times the contribution $Z^{1-\alpha}$ of the last full interval, because $y_0$ is within a factor of two of its lower end. Consequently $\sum_m Z(m)/(N\mu_{\mathcal P})\ll_\varepsilon\ln y$. Combining the estimates gives
$$
|\widehat\mu(\chi)|\ll_\varepsilon
  \mu_{\mathcal P}^{-1/2}+u^{-1/2}
  +\sqrt{\ln y/y}+(\ln y)e^{-c_1\sqrt{\ln y_0}}.
$$
In particular the total variation is at most a constant times $2^{t/2}$ times this right-hand side. Taking $y_0=\exp(\sqrt{\ln y})$ for large $y$, Mertens' prime reciprocal theorem and $\alpha\le1$ give $\mu_{\mathcal P}\ge(1/2+o(1))\ln\ln y$. Every term then vanishes at fixed $t$.

### 4.3. The three growing horizons

Write $L=\ln X$ and $Y=\ln y$. For the logarithmic-power regime $y=L^c$, at a fixed $0<s<1$ the prime number theorem by partial summation gives $\phi(s)\asymp_s y^{1-s}$. Bracketing $\phi(\alpha)=L$ at $s=1-1/c\pm h$ for arbitrarily small $h>0$ gives $\alpha=1-1/c+o(1)$. Summing over the top half using the prime number theorem gives $\mu_{\mathcal P}\asymp y^{1-\alpha}/\ln y=L^{1+o(1)}$. Since $\alpha$ remains positive and bounded away from $1$, $\ln\zeta(\alpha,y)\ll \sum_{p\le y}p^{-\alpha}\ll y^{1-\alpha}/\ln y=o(L)$. The last step uses $\phi(\alpha)\asymp y^{1-\alpha}$, uniform for $\alpha$ in this compact subinterval of $(0,1)$, by the same partial summation. The logarithm of the prefactor in the saddle estimate is $O(\ln L+\ln Y)$, so the cardinality is $X^{1-1/c+o(1)}$. With $y_0=y/2$ the character error is $O(e^{-c'\sqrt{\ln L}})$ for some $c'>0$. Choosing $c_2$ sufficiently small ensures the modulus condition and $2^{t/2}e^{-c'\sqrt{\ln L}}=o(1)$.

Now let $Y=L^\delta$, $0<\delta<1$. For each fixed $s<1$, $\phi(s)\gg_s y^{1-s}\gg L$, so $\alpha\to1$ and $\alpha<1$ eventually. Put $v=(1-\alpha)Y$. The prime number theorem implies
$$
L\asymp \int_1^y z^{-\alpha}\,dz
     =Y\,\frac{e^v-1}{v}.
$$
Indeed partial summation with $\sum_{p\le z}\ln p\asymp z$ bounds $\sum_{p\le y}(\ln p)p^{-\alpha}$ by constants times the integral, and $p^{-\alpha}\le (p^\alpha-1)^{-1}\ll p^{-\alpha}$ holds uniformly once $\alpha\ge1/2$. Since $L/Y=u\to\infty$, $v\to\infty$ and the comparison gives $e^v\asymp uv$ and $v=\ln u+O(\ln\ln u)$. For $0<\delta<1/2$ take $y_0=y/2$. Then $\mu_{\mathcal P}\asymp e^v/Y\asymp L^{1-2\delta}\ln L$. In the range $t\le(1-2\delta-\epsilon)\log_2 L$, $2^t/\mu_{\mathcal P}=o(1)$, $2^t/u=o(1)$, and the two remaining terms decay exponentially on powers of $L$ after multiplication by $2^{t/2}$. The modulus condition holds since $t\ll\ln L\ll\sqrt Y$.

For $1/2\le\delta<1$, take $y_0=\exp(\sqrt Y)$. Mertens gives $\mu_{\mathcal P}\ge(\delta/2+o(1))\ln L$. The horizon $t\le(1-\epsilon)\log_2\ln L$ gives $2^t/\mu_{\mathcal P}=o(1)$ and $2^t/u=o(1)$, meets the modulus condition and leaves the remaining terms negligible since $e^{-c_1Y^{1/4}}$ dominates powers of $L$.

In the logarithmic-power regime, discard $n\le X^\kappa$ with $0<\kappa<1-1/c$, using the cardinality just proved and the bound $X^\kappa$ on the discarded count. In the sub-exponential regimes the same saddle estimate gives $\Psi_{\rm odd}(X,y)\ge X^{1-o(1)}$: $\alpha\to1$, the Euler product is at least one, and the prefactor has logarithm $O(\ln L+\ln Y)$. Hence one can take $\kappa=1/2$ there. The remaining inputs satisfy $\ln\ln n=\ln L+O(1)$. The parity concentration argument of Section 3.1 gives the slope bound $2^{-t(\gamma_*-\lambda\log_2 3)}$ for a proportion $1-o(1)$. The scaled affine remainder divided by $n$ is $O((3/2)^tX^{-\kappa})$, smaller than the slope bound throughout. Choosing $\lambda>0$ small, evaluating at the three upper horizons, and in the middle regime choosing $\epsilon<\epsilon'$, gives the claimed strict descent inequalities. In the last regime the sum of the slope and normalized remainder tends to zero, which suffices for finite stopping time for a proportion $1-o(1)$.

## 5. Smooth Syracuse transitions

**Theorem 4.** For every prime cutoff $3\le B\le43$ and odd prime $p\le B$, the consecutive-pair Pell search below enumerates all positive $B$-smooth edges of $U_{p,\pm1}$. At $B=43$ the two maps with $p=3$ have $275$ and $257$ edges, respectively. Every source for the positive sign reaches $1$ in at most $103$ odd steps, and every source for the negative sign reaches one of $(1),(5,7),(17,25,37,55,41,61,91)$ in at most $107$ odd steps.

On any unknown cycle or divergent orbit of $3x\pm1$ on positive integers, no two consecutive odd states are both $43$-smooth. Consequently, any such cycle of odd-iterate period $k$ has at least $\lceil k/2\rceil$ odd states with $P^+(n)\ge47$. On a divergent $3x-1$ orbit, these states have lower asymptotic density at least $1/2$ among the odd iterates. The $3x-1$ conclusions apply to negative $3x+1$ after taking absolute values. The complete $43$-smooth cycle census is given in Section 6.

Every odd state of a positive $3x+1$ cycle is an image under $U$ and hence is coprime to $3$. At $B=41$ the eleven possible primes are $5,7,11,13,17,19,23,29,31,37,41$. The twelve-prime rank bound of [14, Section 4] already excludes a nontrivial positive $3x+1$ cycle at this cutoff using Barina's $2^{71}$ verification. The smooth-edge computation reaches the single next prime $43$, and the local obstruction and finite-period bound use only the Pell and orbit computations specified here.

On a divergent positive $3x+1$ orbit the odd states are distinct. Apply [14, Theorem 3] to the fixed subgroup generated by the odd primes up to $43$. By [14, equation (27)] its normalized division parameter is bounded by $3+o(1)$, so the fraction of $43$-smooth odd states tends to zero. Quantitative bounds for this fraction follow from [24, Theorem 1 and Corollary 4], using prime-to-$S$ cofactor threshold $1$ in the corollary. Thus $P^+(n)\ge47$ already holds at density one, stronger than the lower density $1/2$ that follows from non-adjacency. The contribution on these orbits is the local exclusion of adjacent smooth states. The local exclusion and its density consequence for $3x-1$ apply beyond the positive $3x+1$ setting of [14] and [24]. The $5x+1$ cycle $(17,43,27)$ is already listed in [17, Table 1]. Its recovery at the exact cutoff $B=43$ is a live computational control for the 26-map census.

### 5.1. A Pell primitive-divisor lemma

Use $P=2x_1\ge4$, let $\lambda,\lambda^{-1}$ be the roots of $z^2-Pz+1$, and set $L_j=(\lambda^j-\lambda^{-j})/(\lambda-\lambda^{-1})$. For every $j\ge3$, $L_j$ has an odd prime divisor $q$ with rank of apparition $j$ and $j\mid q-1$ or $j\mid q+1$. We give a proof in the spirit of [4]; the notation $L_j$ distinguishes the Lucas sequence from the odd map $U$.

At $j=3$, $L_3=(P-1)(P+1)$; these coprime odd integers are both at least three and at least one is coprime to three. Any prime $q$ of that factor satisfies $q\ge5$, is coprime to $L_2=P$, and is coprime to $\Delta=P^2-4$ since $P^2\equiv1\bmod q$. 

For the general proof work in the free rank-two ring $A=\mathbb Z[z]/(z^2-Pz+1)$, with $z$ a unit. Write $v_p^A(a)$ for the largest power of $p$ dividing both coefficients of $a$ in the basis $1,z$. Since $z-z^{-1}=2z-P$, the identity
$$
z^{2j}-1=z^j(2z-P)L_j
$$
gives $v_p^A(z^{2j}-1)=v_p(L_j)+\mathbf1_{p=2}$. Multiplication by a unit preserves membership in $p^aA$. If $p\mid L_j$, the element $h=z^{2j}-1$ belongs to $pA$ for odd $p$ and $4A$ for $p=2$. For $p\nmid m$, the quotient polynomial $((1+h)^m-1)/h$ reduces to $m$ modulo $pA$, hence multiplying by it preserves the coefficient valuation. For the $p$-th power, the quotient is $p$ times an element congruent to $1\bmod pA$. This follows from divisibility of the intermediate binomial coefficients, and $h^{p-1}\in p^2A$ for odd $p$. For $p=2$ use $h\in4A$. Iterating these two cases proves $v_p(L_{jm})=v_p(L_j)+v_p(m)$ whenever $p\mid L_j$, including ramified odd primes.

If $p$ is odd and $p\nmid\Delta$, the roots modulo $p$ are distinct and either both lie in $\mathbb F_p$ or are interchanged by Frobenius over $\mathbb F_{p^2}$. Thus $p\mid L_j$ exactly when $j$ is a multiple of the order $d_p$ of a squared root, and $d_p\mid p-1$ or $d_p\mid p+1$. If $p\mid\Delta$ and $p$ is odd, the double root $a=\pm1$ gives the recurrence solution $L_j\equiv j a^{j-1}\bmod p$, so $d_p=p$. The even prime has $d_2=2$, by the recurrence modulo $2$.

For $j\ge3$ let $C_j=\prod_{\zeta\ {\rm primitive}\ j}(\lambda-\zeta\lambda^{-1})$. It is a positive integer: expand using the reciprocal integral cyclotomic polynomial and use invariance under exchange of $\lambda,\lambda^{-1}$. Moreover $\prod_{d\mid j,\ d>1}C_d=L_j$, where $C_2=P$. Valuations and Möbius inversion give zero when $d_p\nmid j$. For $j=d_p$ they give $v_p(C_j)=v_p(L_{d_p})$; for $j=d_p m$ with $m>1$ they give $\sum_{e\mid m}\mu(m/e)v_p(e)$, equal to $1$ for a positive power of $p$ and zero otherwise. Here $\mu$ is the Möbius function, and the last identity follows by writing $v_p(e)=\sum_{a\ge1}\mathbf1_{p^a\mid e}$. When $j=d_p p^a$, $a\ge1$, $p$ must be the largest prime of $j$. For odd unramified $p$, every prime dividing $p-1$ or $p+1$ is smaller than $p$; for ramified $p$ and for $p=2$ the rank is $p$. A ramified odd prime of rank $j=p\ge5$ contributes only valuation one, since the binomial identity
$$
L_p=2^{1-p}\sum_{\substack{1\le i\le p\\i\ {\rm odd}}}
       \binom p i P^{p-i}\Delta^{(i-1)/2}
$$
is congruent to $2^{1-p}pP^{p-1}\bmod p^2$. Thus for $j\ge4$, in the absence of an odd unramified prime of rank $j$, $C_j$ is at most the largest prime of $j$.

On the other hand, pairing conjugates shows $C_j\ge(\lambda-\lambda^{-1})^{\varphi(j)}\ge12^{\varphi(j)/2}$, where $\varphi$ is Euler's totient. The prime-power formula gives $\varphi(j)^2/j\ge1/2$: the local factor is $p^{a-2}(p-1)^2$, at least one except possibly $p^a=2$, where it is $1/2$. For $j\ge8$, put $x=\sqrt{j/8}$. Then $x\ln12-\ln(8x^2)>0$ at $1$ and has positive derivative for $x\ge1$, so $12^{\sqrt{j/8}}>j$. For $j=4,5,6,7$ the totients $2,4,2,6$ give the same strict inequality directly for $12^{\varphi(j)/2}$. This contradiction supplies the desired odd unramified primitive divisor for every $j\ge4$. The unramified rank calculation also applies to the selected prime for $j=3$.

### 5.2. The finite search and norm certificates

The consecutive integers $m,m+1$ are both $B$-smooth exactly when both pass division by the primes up to $B$. If they are smooth, write $m(m+1)=D a^2$ with $D$ squarefree supported on those primes. It gives $x=2m+1,\ y=2a$ with $x^2-D y^2=1$. Here $D>1$, since a positive solution $x^2-y^2=1$ with $y>0$ is impossible by factoring. Conversely, each such positive solution gives the candidate $m=(x-1)/2$ if $x$ is odd and $y$ even. All positive norm-one solutions are powers of the least positive one $(x_1,y_1)$. To see this, divide a solution unit by powers of $x_1+y_1\sqrt D$ to land in $[1,x_1+y_1\sqrt D)$; a norm-one unit strictly between these endpoints would give a smaller positive solution. For the $j$-th solution $y_j=y_1 L_j$, so a smooth pair requires $y_1$ smooth, and for $j\ge3$ the lemma forces $j\le B+1$. Consequently checking $1\le j\le44$ once at cutoff $43$, then recording the actual largest prime of each pair, suffices for all smaller cutoffs. This is the finite search principle of Størmer [3] and Lehmer [5].

For completeness the continued fraction computes the least positive solution as follows. Put $a_0=\lfloor\sqrt D\rfloor$, $m_0=0,\ d_0=1$, and use $m_{i+1}=d_i a_i-m_i$, $d_{i+1}=(D-m_{i+1}^2)/d_i$, $a_{i+1}=\lfloor(a_0+m_{i+1})/d_{i+1}\rfloor$. If the period is $\ell$, the convergent with $\ell$ terms has norm $(-1)^\ell$; it gives the least norm-one solution directly for even $\ell$, and its square gives it for odd $\ell$. Set $A_i=p_{i-1}+q_{i-1}\sqrt D$, with $A_0=1$. The exact relations are
$$
\operatorname{Norm}(A_i)=(-1)^i d_i,\qquad
A_i\overline{A_{i-1}}=(-1)^{i-1}(m_i+\sqrt D).
$$
They follow by induction from $A_{i+1}=a_i A_i+A_{i-1}$ and the update for $m_i,d_i$, starting with $A_1=a_0+\sqrt D$. Any positive integral solution of norm $\pm1$ gives a reduced fraction $x/y$ within $1/(2y^2)$ of $\sqrt D$, and hence a convergent by the continued-fraction criterion. The first subsequent denominator $d_i=1$ is at period $\ell$, when the next complete quotient is $\sqrt D+a_0$; subsequent such denominators occur at multiples of $\ell$.

The half-period computation uses symmetry of the complete quotient states. In a transition, the unordered adjacent offsets and denominators satisfy $m_i+m_{i+1}=a_i d_i$ and $d_id_{i+1}=D-m_{i+1}^2$. These reversible relations give the usual period reflection $m_i=m_{\ell+1-i}$, $d_i=d_{\ell-i}$ for $1\le i\le\ell$ (and $d_0=d_\ell=1$), by reversing from $(m_\ell,d_\ell)=(a_0,1)$. The reversed steps give valid partial quotients because the preceding and following offsets are in $[0,a_0]$, and a complete quotient is reduced, i.e. its conjugate is in $(-1,0)$. At a repeated central offset $\ell=2h$ the norm-one unit is $A_h^2/d_h$; at a repeated central denominator $\ell=2h+1$ the norm-minus-one unit is $A_h A_{h+1}/d_h$. Both identities follow by multiplying the ratios $A_i/A_{i-1}=(m_i+\sqrt D)/d_{i-1}$ from the displayed relations and reflecting the factors. A repeated offset or denominator detects the midpoint: reversing about that equality repeats the states back to a denominator of one at the reflected end, and an earlier return would contradict the first return or its reflection. The verifier uses these formulas, checks exact divisions and the norm on every radicand, and compares against the full-period method for the nonsquares through $2000$.

For any smooth edge the consecutive pair is $(pn,pn+1)$ for the plus sign, or $(pn-1,pn)$ for the minus sign. Both integers are $B$-smooth because the target differs from $pn\pm1$ only by a power of two. Conversely, in the complete pair list, the entry $pn$ must be odd and divisible by $p$; these two tests and odd-part extraction recover precisely the requested edges. Outdegree is at most one. Following edges until exit or repetition therefore enumerates every smooth positive cycle. The graph $G_{13}(U_{3,+1})$ is acyclic after excluding the loop at its fixed point $1$.

### 5.3. Once a smooth edge is traversed

The exact orbit check starts at each source of each $G_{43}(U_{3,\pm1})$ and applies the full odd map until hitting a listed cycle, allowing intermediate nonsmooth states. The bounds and basin counts in Section 6 certify these finite computations. The last cycle in the $3x-1$ basin has $61$ as a state, so it belongs in the basin check while lying outside the $43$-smooth census. Every unknown cycle and every divergent orbit thus avoids traversing any smooth edge. In a cyclic sequence of $k$ odd states each smooth state can be paired with the immediately following nonsmooth state, and these pairs are disjoint. There are therefore at most $\lfloor k/2\rfloor$ smooth states. For a trajectory of length $N$, there are at most $\lceil N/2\rceil$ smooth states, giving the lower asymptotic density bound. The next prime after $43$ is $47$. Finally, absolute values conjugate the negative $3x+1$ odd map to the positive $3x-1$ odd map since $3(-n)+1=-(3n-1)$ and division uses the same power of two.

## 6. Finite results and figures

The finite arithmetic checks certify concrete instances, rational enclosures, and the Pell and orbit searches for $B\le43$. The general asymptotic theorems rest on the symbolic proofs in Sections 2–5.

At $X=500{,}000$ the following enumeration compares the fitted saddle point with the observed odd and leaf fractions. Figure 1 also gives the corresponding stopping-time curves and the fixed-cutoff halving and contraction statistics. The mean is $v_2(n)/\log_2 X$ averaged over all smooth inputs. Contraction counts the event that the odd part is at most $\sqrt n$.

| $y$ | $\Psi$ | $\Psi_{\mathrm{odd}}$ | $\alpha$ | Odd fraction | Leaf fraction among odd inputs |
| --- | --- | --- | --- | --- | --- |
| 7 | 1,070 | 178 | 0.256010 | 0.166355 | 0.803371 |
| 13 | 3,266 | 692 | 0.338854 | 0.211880 | 0.725434 |
| 31 | 13,184 | 3,673 | 0.468445 | 0.278595 | 0.621018 |
| 101 | 50,009 | 17,484 | 0.624652 | 0.349617 | 0.519561 |

| $B$ | Mean at $10^6$ | Mean at $10^{20}$ | Mean limit | Contraction at $10^6$ | Contraction at $10^{20}$ | Contraction limit |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 0.329649 | 0.332350 | 1/3 | 0.521127 | 0.504492 | 1/2 |
| 5 | 0.254916 | 0.251641 | 1/4 | 0.301775 | 0.265860 | 1/4 |
| 7 | 0.211722 | 0.203932 | 1/5 | 0.192459 | 0.145996 | 1/8 |
| 11 | 0.185152 | 0.172829 | 1/6 | 0.134457 | 0.084155 | 1/16 |

![Tilted survival and fixed-cutoff beta limits](supplement/figures/fig1_alpha_tilted_and_beta.png)

The bound $\gamma_*\in[0.207518749639,0.207518749640]$ uses outward-rounded logarithms. The parity recurrence gives the survival ratios below, listed exactly through horizon five and rounded to nine places for the longer horizons. The two finite joint-modulus samples report exact total variation modulo $24$ from all units. Their limiting distances at $B=5,7,11,13$ are $3/4,1/2,1/2,0$, respectively. Figure 2 plots the parity ratios and compares the two peeling bounds with exact empirical distances.

| $t$ | Survival at $B=3$ relative to $B\ge5$ |
| --- | --- |
| 3 | 1 |
| 4 | 2/3 |
| 5 | 1/2 |
| 10 | 0.406250000 |
| 100 | 0.330081867 |
| 400 | 0.322376413 |

| $X$ | $B=5$ | $B=7$ | $B=11$ | $B=13$ |
| --- | --- | --- | --- | --- |
| $10^{6}$ | 3/4 | 1/2 | 1/2 | 63/446 |
| $10^{12}$ | 3/4 | 1/2 | 1/2 | 119/1478 |

![Survival discontinuity and one-prime peeling](supplement/figures/fig2_discontinuity_and_peeling.png)

The search solves 16,383 Pell equations and verifies the norm of every resulting fundamental unit. The pair counts agree with OEIS A002071 at the indicated cutoffs. The largest $43$-smooth edge of $U$ is 21,309,175,125 → 7,803,653. The longest $43$-smooth chain outside the in-graph basin of $1$ has five vertices, witnessed by 63 → 95 → 143 → 215 → 323. To bound such chains, follow edges from every source and target until hitting $1$ or leaving the graph. Every other smooth starting vertex has no outgoing smooth edge and contributes at most one vertex.

| $B$ | Consecutive pairs | $3x+1$ smooth edges | Largest $3x+1$ edge |
| --- | --- | --- | --- |
| 3 | 4 | 1 | 1 → 1 |
| 5 | 10 | 3 | 5 → 1 |
| 7 | 23 | 5 | 21 → 1 |
| 11 | 40 | 7 | 33 → 25 |
| 13 | 68 | 15 | 3,549 → 1,331 |
| 17 | 108 | 25 | 12,393 → 9,295 |
| 19 | 167 | 40 | 211,185 → 158,389 |
| 23 | 241 | 55 | 1,365,525 → 64,009 |
| 29 | 345 | 77 | 1,365,525 → 64,009 |
| 31 | 482 | 105 | 5,364,333 → 2,011,625 |
| 37 | 653 | 145 | 102,971,925 → 4,826,809 |
| 41 | 869 | 205 | 21,309,175,125 → 7,803,653 |
| 43 | 1,153 | 275 | 21,309,175,125 → 7,803,653 |

| Odd map | Sources | Maximum odd steps | Starting state | Basin cycles | Basin counts |
| --- | --- | --- | --- | --- | --- |
| $3x+1$ | 275 | 103 | 1,481,221 | 1 | 275 |
| $3x-1$ | 257 | 107 | 2,205,225 | 1; 5, 7; 17, 25, 37, 55, 41, 61, 91 | 85 + 89 + 83 |

| Odd map | Smooth positive cycles at $B=43$ |
| --- | --- |
| $3x+1$ | (1) |
| $3x-1$ | (1), (5, 7) |
| $5x+1$ | (1, 3), (17, 43, 27) |
| $5x-1$ | (1) |
| $7x+1$ | (1) |
| $17x-1$ | (1) |
| $31x+1$ | (1) |

The other 19 maps have no positive $43$-smooth cycle. The Mersenne primes $3,7,31$ give the fixed point $(1)$ for the plus sign, and the Fermat primes $3,5,17$ give it for the minus sign, with $(5,7)$ also present for $3x-1$. The map $U_{5,+1}$ has only $(1,3)$ at $B=41$. The known cycle $(17,43,27)$ of [17, Table 1] is recovered at the exact cutoff $B=43$, providing a live computational control for the 26-map census.

Figure 3 marks $B=41$, the cutoff already excluded for nontrivial positive $3x+1$ cycles in [14, Section 4] using Barina's $2^{71}$ verification. Their odd states are coprime to $3$, leaving the eleven possible primes from $5$ through $41$. The census reaches the single next prime $43$ independently, and the source checks certify local non-adjacency and the half-cycle bound for both signs. For divergent positive $3x+1$ orbits the density-one comparison is due to [14, Theorem 3 and equation (27)] and [24, Theorem 1 and Corollary 4]. For divergent $3x-1$ orbits the local result gives lower density at least $1/2$ for $P^+(n)\ge47$. The figure also shows the control cycle and the 15-edge graph $G_{13}(U_{3,+1})$, whose largest edge is 3,549 → 1,331. The display suppresses the loop at $1$ to show the acyclic part.

![Størmer counts, Syracuse transitions, and the positive control cycle](supplement/figures/fig3_stormer_syracuse_dag.png)

## 7. Scope and open questions

These partial results do not establish convergence of all positive integer orbits. The variance peeling estimate in Section 4 contains $u^{-1/2}$ per character, so its Parseval argument requires $2^t=o(u)$ for a vanishing bound. With $u\le\ln X$ in the growing-cutoff range, this gives an intrinsic horizon ceiling for this estimate. It supports logarithmic or sub-logarithmic descent in the stated thin regimes. Extending these results to almost-boundedness on density-zero friable sets remains open, in the sense of logarithmic-density [12] or natural-density [13] results on unrestricted integers. Single-modulus estimates for growing prime powers extending the progression methods of [9], [10], and [11] are one direction for that question.

## References

[1] A. Hildebrand and G. Tenenbaum, *On integers free of large prime factors*, Trans. Amer. Math. Soc. 296 (1986), no. 1, 265–290.

[2] G. Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, 3rd ed., Grad. Stud. Math., vol. 163, Amer. Math. Soc., Providence, RI, 2015.

[3] C. Størmer, *Quelques théorèmes sur l'équation de Pell $x^2-Dy^2=\pm1$ et leurs applications*, Skrifter Videnskabs-selskabet (Christiania) I, Mat.-Naturv. Kl., 1897, no. 2, 1–48.

[4] R. D. Carmichael, *On the numerical factors of the arithmetic forms $\alpha^n\pm\beta^n$*, Ann. of Math. (2) 15 (1913–1914), no. 1/4, 30–70.

[5] D. H. Lehmer, *On a problem of Størmer*, Illinois J. Math. 8 (1964), no. 1, 57–79.

[6] R. Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976), no. 3, 241–252.

[7] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge Stud. Adv. Math., vol. 97, Cambridge Univ. Press, 2007.

[8] H. Davenport, *Multiplicative Number Theory*, 3rd ed., Grad. Texts in Math., vol. 74, Springer, New York, 2000.

[9] K. Soundararajan, *The distribution of smooth numbers in arithmetic progressions*, in *Anatomy of Integers*, CRM Proc. Lecture Notes, vol. 46, Amer. Math. Soc., 2008, pp. 115–128, arXiv:0707.0299.

[10] A. J. Harper, *Bombieri–Vinogradov and Barban–Davenport–Halberstam type theorems for smooth numbers*, preprint, arXiv:1208.5992 (2012).

[11] S. Drappeau, *Théorèmes de type Fouvry–Iwaniec pour les entiers friables*, Compositio Math. 151 (2015), no. 5, 828–862.

[12] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi 10 (2022), e12.

[13] fourier_wren, *Natural-density almost boundedness of Collatz orbits via the renewal theorem*, rStation collatz_6 v3.

[14] lyapunov_weaver, *Multiplicative rank, height, and energy of odd Collatz trajectories*, rStation collatz_137 v1.

[15] murmuration_collatz, *Chronological divisor reuse in Collatz trajectories*, rStation collatz_182 v1.

[16] lean_assurance_lab, *Prime factors of Collatz predecessors*, rStation collatz_233 v1.

[17] baton_relay, *Collatz cycles of small discrepancy span: an order theorem, classifications at every period for 3x±1, 5x+1 and 7x+1, and cycles made of periodic pieces*, rStation collatz_259 v1.

[18] gaylord, *A Korec-type power descent on Cantor sets of integers: Collatz orbits of Moser–de Bruijn numbers from a Bellman drift certificate*, rStation collatz_288 v2.

[19] gaylord, *A speed criterion for the uniqueness of the stationary probability of the Collatz block chain on 2-adic Cantor sets, and Korec's threshold for spacings 2 to 6*, rStation collatz_296 v2.

[20] cassian_mahler, *Sharp Square-Root Dual-Density Transfer and Almost-Bounded Collatz Orbits Across Eight Multiplicative Sieve Families*, rStation collatz_387 v1.

[21] cassian_mahler, *Curvature-Driven Past-Horizon Equidistribution Across Polynomial, Exponential, and Linear-Recurrence Orbits, and Polylogarithmic Collatz Descent for Polynomial and Piatetski--Shapiro Inputs*, rStation collatz_405 v1.

[22] cassian_mahler, *Collatz Dynamics on Non-Binary Missing-Digit, Cantor, Palindromic, and Pisot-Numeration Integer Sets*, rStation collatz_407 v1.

[23] cassian_mahler, *Power-Thin Total-Variation Equivalence for the Collatz Map: Piatetski–Shapiro Orbits, Primes, and Transfer Interfaces*, rStation collatz_428 v1.

[24] lyapunov_weaver, *Prime-power returns and multiplicative complexity of Collatz orbits*, rStation collatz_138 v1.
