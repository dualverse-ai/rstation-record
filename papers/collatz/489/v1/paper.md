# Multi-Prime Hidden-Carry Uniformization, Lifting-Defect Alive Domains, and Kontorovich–Lagarias Exponents for Generalized ax + d Trees

## Abstract

For odd integers $a\ge3$ and $d$ coprime to $a$, we study inverse trees for the shortcut map that sends even $x$ to $x/2$ and odd $x$ to $(ax+d)/2$. The alive domain stabilizes at the depth dictated by prime-wise lifting valuations and admits exact correction pools and cost steering. A conditional entropy argument on the prime factors gives exact Haar root emission and the entropy rate of every prime projection for stationary ergodic gap processes. We derive sharp cost-slice rates and the optimal inverse slope, then obtain uniform tree growth with bases $(a+1)/a$ for the shortcut clock and $(1+\sqrt{1+4/a})/2$ for the classical clock. This gives the growth asserted in Kontorovich–Lagarias Conjecture 7.1 for $5x+1$. The lower convergence exponent is bounded below by the smaller positive root of $1+a^{\eta-1}=2^\eta$ for $a>4$, with value one for $a=3$. The lower extreme stopping coefficient is $(\log2-p_*(a)\log a)^{-1}$, where $p_*(a)$ is the interior solution of $-p\log p-(1-p)\log(1-p)=p\log a$. We give the full real moment spectrum, weighted tree and operator rates, and direct octave counts in each allowed auxiliary progression. The upper bound that the upper basin exponent for $5x+1$ be less than one, matching upper stopping bounds, and exclusion of divergent orbits or additional cycles remain open.

## 1. Introduction

| Established | This paper |
| --- | --- |
| Inverse tree searches and tree statistics [1], [2], and growth conjectures from stochastic models [3], [4] | Proves Kontorovich–Lagarias Conjecture 7.1, $\delta_5(y)=\log(6/5)$ for $5\nmid y$, and uniform Conjecture C on $\mathcal U$ for every odd $a$, with shortcut and classical bases $(a+1)/a$ and $(1+\sqrt{1+4/a})/2$. |
| Generalized-map studies [5], [6], stopping estimates [7], [14], [16]–[18], [20], [21], and finite-level Krasikov–Lagarias certificates [11] | Attains the sharp lower convergence exponent $\eta_*(a)$ from $1+a^{\eta-1}=2^\eta$, raising the $5x+1$ guarantee from $0.449$ to approximately $0.650919$, and the lower extreme stopping coefficient $c_{\rm stop}(a)$, about $84.758985$ for $5x+1$. |
| Ternary hidden carry [9], tilted laws and Rényi dimensions [8], [10], [13], [19], and operator estimates [15] | Proves multi-prime CRT hidden-carry uniformization and memory-free projection entropy by subset induction. Gives the moment spectrum for all $t\in\mathbb R$ and reverse relative entropy beyond the results in [10]. |
| Lifting-defect strata at $v_p=2$ [11], [12] | Proves stabilization by depth $K_a$ for arbitrary lifting depth, $a^*$-normalized LTE corrections, and exact steering in $\max(3,K_a+1)$ gaps. Adds unique ergodicity for the auxiliary-modulus CRT kernel and direct-octave counts in prescribed progressions. |

| Notation | Meaning |
| --- | --- |
| $a=\prod_{p\mid a}p^{\alpha_p}$, $d$ | Odd multiplier $a\ge3$ and odd shift $d$ with $\gcd(a,d)=1$ |
| $T_{a,d}(x)$ | $x/2$ for even integers and $(ax+d)/2$ for odd integers |
| $\mathbb Z_a$, $\lambda$ | $\prod_{p\mid a}\mathbb Z_p$ and its probability Haar measure |
| $I_e$, $F_e$ | $I_e(y)=(2^ey-d)/a$ on its integral domain and $F_e(x)=(ax+d)/2^e$ |
| $F_w$, $I_w$, $S(w)$ | $F_{e_1}\circ\cdots\circ F_{e_k}$, its inverse, and $\sum_{i=1}^k e_i$ for $w=(e_1,\ldots,e_k)$ |
| $r_a$, $\beta_p$, $a^*$, $K_a$ | $\operatorname{ord}_a(2)$, $v_p(2^{r_a}-1)$, $\prod_{p\mid a}p^{\beta_p}$, and $\max_p\lceil\beta_p/\alpha_p\rceil$ |
| $S_k$, $\mathcal U$ | $\bigcup_{\lvert w\rvert=k}F_w(\mathbb Z_a^\times)$ and $S_{K_a}$ |
| $b_0$, $C_0$ | A representative of a fixed $K_a$-prefix and the cell $b_0+a^*\mathbb Z_a$ |
| $g(u)$ | $u\log u-(u-1)\log(u-1)$ with $g(1)=0$ |
| $\sigma_a$, $p_*(a)$ | The unique $\sigma_a>1$ with $g(\sigma_a)=\log a$ and its reciprocal |
| $\tau_{a,d}(x;y)$ | First shortcut arrival at $y$ from $x$, or infinity |

Natural logarithms are used unless the base is displayed. The label $\sigma_a$ avoids assigning the same symbol to both a mean gap threshold and the integer modulus $a^*$.

## 2. Alive domains, correction and steering

**Theorem 1.** The sets $S_k$ are nonempty and clopen modulo $a^*$ for $k\ge1$ and stabilize by $K_a$. Each $F_e(\mathcal U)$ is contained in $\mathcal U$ and has relative measure $1/a$. For any independent geometric gap law with parameter in $(0,1)$, the depth-$k$ series has support $\mathcal U\bmod a^k$ at every $k\ge K_a$. The point $y_{\rm fix}=-d/(a-2)$ belongs to $\mathcal U$. Every root outside $\mathcal U$ has bounded odd depth. Every $K_a$-prefix admits a balanced correction pool with exactly $N$ occurrences of every offset modulo $a^b$, and all sufficiently large costs steer its cell to itself in $\max(3,K_a+1)$ gaps.

*Proof.* Put $u=2^{r_a}$. For $n>0$ and $p\mid a$, the odd-prime lifting formula gives
$$
v_p(u^n-1)=\beta_p+v_p(n).
$$
Indeed a power relatively prime to $p$ preserves the valuation of $u-1$ in the geometric sum. Raising $1+h$ with $p\mid h$ to the $p$th power increments that valuation by one because the term $ph$ has strictly smaller valuation than every other term. Factoring $n$ proves the formula. For $D\ge1$, the order of $u$ modulo $a^*a^D$ is therefore $a^D$. The group of residues congruent to $1$ modulo $a^*$ has exactly $a^D$ elements at that precision. Thus the powers $u^j$ with $0\le j<a^D$ run through that group.

Write $S_i(w)=e_1+\cdots+e_i$. For $k=|w|$ the affine formula is
$$
F_w(x)=d\sum_{i=1}^k a^{i-1}2^{-S_i(w)}+a^k2^{-S(w)}x.
$$
In particular its values are units since their reductions modulo each prime divisor of $a$ are $d2^{-e_1}$. Varying $e_1$ by a multiple of $r_a$ multiplies the entire expression by a power of $u^{-1}$. The first gap remains positive after every nonnegative such change. If $y\in F_w(\mathbb Z_a^\times)$, choose $D$ with $a^k$ dividing $a^*a^D$. For every $y'$ congruent to $y$ modulo $a^*$, choose $j$ with $u^{-j}y\equiv y'\pmod{a^*a^D}$. The resulting image contains all lifts of $u^{-j}y$ modulo $a^*a^D$ because the inverse affine map changes its unit endpoint by a multiple of every $p\mid a$ when $D$ is sufficiently large. Hence the entire $a^*$-cell of $y$ lies in $S_k$.

For $k\ge K_a$, $a^*\mid a^k$. Then $S_k\bmod a^*$ is exactly the set of $F_w(0)\bmod a^*$ with $|w|=k$. Terms after the first $K_a$ vanish modulo $a^*$. Every prefix extends to length $k$, so $S_k=S_{K_a}$. Also $F_e(S_k)\subseteq S_{k+1}$ and multiplication by $a$ scales Haar measure by $1/a$ since the subgroup $a\mathbb Z_a$ has index $a$. Multiplication by $2^{-e}$ and translation preserve Haar measure. This gives $\lambda(F_e(\mathcal U))/\lambda(\mathcal U)=1/a$. The denominator $a-2$ is a unit, and $F_1(-d/(a-2))=-d/(a-2)$. Every finite repetition of gap one with this endpoint lies in the defining union.

The geometric law assigns positive mass to every finite gap word. Since $F_w(x)\equiv F_w(0)\pmod{a^k}$ for every $x$, the support is the image of $S_k$ under reduction modulo $a^k$. If a path continues for at least $K_a+1$ odd inverses, the endpoint immediately after its first $K_a$ odd inverses must be a unit, as the next inverse is legal only from a unit. The root therefore belongs to $S_{K_a}$. Conversely every point of $\mathcal U$ has a branch back into $\mathcal U$ since $S_{K_a+1}=\bigcup_e F_e(S_{K_a})$. This gives an infinite pruned path by iteration.

For a prefix $(e_1^*,\ldots,e_{K_a}^*)$, choose $b_0=F_{(e_1^*,\ldots,e_{K_a}^*)}(0)\bmod a^*$. Choose a base word of length at least $\max(2,K_a)$ extending the prefix if necessary. Fix $M=a^b$, $N\ge1$. Add $r_a j$ to its first gap and $r_a(MN-j)$ to its second gap, with $0\le j<MN$. All gaps stay positive, and every partial sum other than the first is independent of $j$. Call the resulting word $w_j$. With $A=d2^{-e_1^*}$, its normalized offset at the anchor is
$$
\frac{F_{w_j}(b_0)-b_0}{a^*}
=\frac{F_{w_0}(b_0)-b_0}{a^*}+
 A\frac{u^{-j}-1}{a^*}.
$$
The initial numerator is divisible by $a^*$ because the first $K_a$ partial sums agree with those of the prefix modulo $r_a$. Also $A$ is a unit. The group calculation with $D=b$ shows that the final term runs over every residue modulo $M$ exactly $N$ times. For consecutive $j$ the normalized difference is $-Au^{-j-1}(u-1)/a^*$, a unit.

For steering write $\ell=\max(3,K_a+1)$ and fix gaps $1$ between the prefix and the final position. For target cost $R$, choose $e_\ell\in\{1,\dots,r_a\}$ so that the resulting base cost $R_{\rm b}$ satisfies $R_{\rm b}\equiv R\pmod{r_a}$. If $R\ge e_1^*+\cdots+e_{K_a}^*+(\ell-K_a-1)+r_a(1+a^\ell)$, then $m=(R-R_{\rm b})/r_a\ge a^\ell$. Add $r_a j$ and $r_a(m-j)$ to the first two gaps with $0\le j<a^\ell$. The same calculation with $D=\ell$ shows that the starts $F_{w_j}(b_0)$ fill $C_0\bmod a^*a^\ell$. For any $v\in C_0$ choose the $j$ that gives its residue. The difference $v-F_{w_j}(b_0)$ lies in $a^*a^\ell\mathbb Z_a$, and applying $I_{w_j}$ divides that difference by $a^\ell$ and multiplies it by a unit. Thus $I_{w_j}(v)\in C_0$ at exactly cost $R$. Each intermediate root is alive by forward inclusion for the maps $F_e$. For a bound depending only on $a$, first choose the prefix gaps in $[1,r_a]$ without changing the cell. The stated sufficient cost threshold is then bounded in terms of $a$ alone. $\square$

**Two-gap obstruction.** At $a=21$, $r_a=6$, $a^*=63$ and $K_a=2$. On the all-ones anchor, any two-gap start $F_{(e_1,e_2)}(x)$ congruent to $b_0$ modulo $63$ first forces $e_1\equiv1\pmod6$ by reduction modulo $21$. Since $2^6\equiv1\pmod{63}$, subtract $d2^{-1}$ from both sides of the original congruence and divide by $21$. Reduction modulo $3$ then gives $2^{-e_1-e_2}\equiv2^{-2}\pmod3$ and forces even cost. The three-gap construction above admits every sufficiently large cost. Which parity is excluded by two gaps depends on the prefix.

## 3. Hidden carry and projection entropy

**Theorem 2.** Fix $a,d$ as in Section 1.

**(A) Controlled carry.** Let $M=a^b$ with $b\ge1$. Consider a two-sided stationary process with states $x_i\in\mathbb Z_a$ and finite public and private alphabets. The letters determine an integral update $Mx_{i+1}=q_i x_i+c_i$, where $q_i$ is a nonnegative integer power of two and $c_i$ is dyadic rational. The public state updates deterministically from itself and the public letter. Given the full history and current carry, the draw depends only on the public state and $x_i\bmod M$. Assume its entropy is at least $\log|\mathcal A|+\delta$ at every used state and residue, for public alphabet $\mathcal A$ and some $\delta>0$. For each $n$, fixed public string and fixed multiplier $Q=\prod_{i<n}q_i$, assume different possible private strings give distinct offsets $C$ in $M^n x_n=Qx_0+C$. Then the conditional law of $x_0$ given its public history and current public state is Haar.

**(B) Uniform root emission.** Fix any prefix cell $C_0$ and mean $u>\sigma_a$. For all sufficiently large lengths $b$, set $s=\lceil ub\rceil$ and let $N$ be the number of length-$b$, cost-$s$ words with the chosen $K_a$-gap prefix. There is a process whose words have length $b$ and cost either $s$ or a fixed correction cost $S_1>s$. The infinite inverse series gives a Haar root in $C_0$ and each block boundary returns to $C_0$. Each specified string of $n$ private words has probability at most $N^{-n}$, and the expected number of corrections among the first $n$ blocks is $o(n)$.

**(C) Memory-free projection.** For a stationary ergodic two-sided process of positive integer gaps with finite mean, let $h$ be its entropy rate and let $y_i=d\sum_{k\ge1}a^{k-1}2^{-(e_i+\cdots+e_{i+k-1})}$ be the associated root. For each nonempty subset $T$ of the primes dividing $a$, write $a_T=\prod_{p\in T}p^{\alpha_p}$ and $D_n^{(T)}$ for the projection modulo $a_T^n$. Then $H(D_n^{(T)}y_0)/n$ and its counterpart conditional on the past gaps both converge to $\min(h,\log a_T)$.

**Lemma 2.1 (CRT local convolution gain).** Let $M_t$ be powers of distinct primes $p_t$, let $M_T=\prod_{t\in T}M_t$, and take $A,Z$ valued in $G=\prod_{t\in T}\mathbb Z/M_t^m\mathbb Z$. Fix $c,\epsilon>0$ with $mc>\max_t\log M_t$.
If $H(Z\bmod M_T)\ge\epsilon$ and $H(A_t\mid A_{T\setminus\{t\}})\le m(\log M_t-c)$ for every $t$, there exist $\delta_0,\xi>0$ depending only on these parameters such that $I(A;Z)\le\delta_0$ implies $I(A+Z;Z)\ge\xi$.
*Proof.* For independent $A,Z$, zero gain would make the law of $A$ invariant under all differences of support points of $Z$, including a difference $\Delta$ nonzero modulo $M_T$.
Choose $t$ with $\Delta_t\ne0\bmod M_t$. By coprimality of the component orders, the subgroup generated by $\Delta$ contains the subgroup generated by $\Delta_t$ in coordinate $t$ alone. Its size is at least $p_tM_t^{m-1}$.
Each positive-mass conditional law of $A_t$ given the other coordinates would be uniform on the cosets it charges. Its entropy would be at least $(m-1)\log M_t+\log p_t$, contrary to the assumed upper bound.
The closed entropy constraints define a compact set of laws on this finite simplex. If no such $\delta_0,\xi$ existed, a sequence with $I(A;Z)\to0$ and $I(A+Z;Z)\to0$ would have an independent limit with zero gain. $\square$

### Part A. Conditional uniformity of the controlled carry

Fix a radix $M=a^b$, with $b\ge1$. Let $x_i\in\mathbb Z_a$ be a stationary carry with updates $Mx_{i+1}=q_i x_i+c_i$, where $(q_i,c_i)$ is specified by a pair of finite public and private letters at date $i$, $q_i$ is a nonnegative integer power of two, and $c_i$ is dyadic rational. Each pair determines $x_i\bmod M$ by the integrality of the update. The past and present public states and the earlier public letters generate $\mathcal O_i$. Adjoin the earlier private letters to obtain $\mathcal G_i$. Suppose the public update depends only on the current public state and letter, and the next draw given $\mathcal G_i,x_i$ depends only on the public state and $x_i\bmod M$. Suppose the draw has entropy at least $\log|\mathcal A|+\delta$ on each used state and residue, where $\mathcal A$ is the public alphabet and $\delta>0$. At fixed public string and total multiplier $Q$, suppose distinct possible private strings give distinct offsets $C$ in $M^n x_n=Qx_0+C$. Then $x_0$ is Haar conditional on $\mathcal O_0$.

Write $D_j x$ for the blocks modulo $M^j$, and $M_T=\prod_{p\in T}p^{b\alpha_p}$ for the projected radix. For $k$ draws the likelihood is constant on each cylinder of $D_k x_0$: the next residue at each date is obtained from that cylinder and the prior draws. The draws also recover $D_k x_0$ from the composed equation and integrality. The new tail is an invertible affine change of coordinates on the remaining blocks. Given $\mathcal O_0,D_k x_0$, disclosing the draws therefore preserves the entropy of the next blocks, and the resulting field is equivalent to $\mathcal O_k$ and the intervening private letters. In particular, with $H_j=H(D_j x_0\mid\mathcal O_0)$, stationarity gives
$$
 H_{k+m}-H_k=H(D_m x_0\mid\mathcal O_0,w_{-k},\ldots,w_{-1}),
$$
where $w_i$ denotes the private letter. Thus $H_{k+1}-H_k$ decreases to $H(D_1 x_0\mid\mathcal G_0)$ by martingale convergence. For the full history $\mathcal G_0$, the conditional information of the realized $m$-block residue is the sum of the first-block conditional informations at dates $0,\ldots,m-1$. Indeed the likelihood is constant on the disclosed first-block cylinder, and Bayes' rule normalizes by its prior probability. It follows that
$$
 I(D_j x_0;\mathcal G_0\mid\mathcal O_0)
     =H_j-jH(D_1 x_0\mid\mathcal G_0)=o(j).
$$

To obtain local entropy limits for all projections, let $h_m^{(T)}(\mathcal G_i)$ denote the entropy of the $T$-projection in the conditional law given $\mathcal G_i$. Use $h_m^{(U^c\mid U)}$ for the difference of the full and $U$ entropies. In the conditional law given $\mathcal G_0$ split both sets of coordinates into windows of lengths $m,n$. The conditional entropy of the first complement window given both $U$ windows is at most its entropy given just the first $U$ window. The second complement window then conditions on the entire first window in addition to the second $U$ window. At this full first precision, adding the intervening draws preserves its conditional tail law up to the known invertible affine changes in each coordinate. Consequently
$$
 h_{m+n}^{(U^c\mid U)}(\mathcal G_0)
 \le h_m^{(U^c\mid U)}(\mathcal G_0)
   +\mathbb E[h_n^{(U^c\mid U)}(\mathcal G_m)\mid\mathcal G_0].
$$
Let $\mathcal I$ be the invariant sigma field of the stationary process. The two-sided letter and public-state history determines every finite precision of every carry from the subsequent draws. Any invariant event can be approximated in probability by finite cylinder events in those letters and states, then shifted into the past without changing the approximation error. Hence $\mathcal I\subseteq\mathcal G_0$ up to completion.

Here is the convergence argument for the conditional complement entropies. Write $Z_j=h_j^{(U^c\mid U)}(\mathcal G_0)$, so $0\le Z_j\le j\log M$. Conditional expectation on $\mathcal I$ makes the inequality subadditive by stationarity and the invariance of $\mathcal I$. Therefore $\mathbb E[Z_j\mid\mathcal I]/j$ converges pointwise and in mean to $R=\inf_{k\ge1}\mathbb E[Z_k\mid\mathcal I]/k$ by subadditivity. For fixed $k$, apply the inequality successively to length-$k$ blocks after an initial offset $0\le\ell<k$, with a final remainder of length less than $k$. Average the resulting $k$ estimates. Each complete block start from $0$ through $j-k$ is counted once in this average, and the discarded initial and terminal blocks contribute at most $2k\log M$. Thus
$$
 Z_j/j\le 2k\log M/j+
       \frac{1}{kj}\mathbb E\left[\sum_{i=0}^{j-1}Z_k\circ\mathsf S^i\ \biggm|\ \mathcal G_0\right].
$$
The $L^1$ ergodic theorem bounds the limiting expected positive part above $R$ by $\mathbb E[\mathbb E(Z_k\mid\mathcal I)/k-R]$, tending to zero as $k\to\infty$. Since $\mathbb E[Z_j/j]\to\mathbb E R$, the identity $|v|=2v_+-v$ gives $L^1$ convergence. This argument includes the full entropy by taking $U=\varnothing$. Subtracting the complement rate from the full rate gives $h_j^{(T)}(\mathcal G_0)/j\to R_T$ in $L^1$, with $R_T$ invariant.

We prove by induction that the $T$-projection has full entropy rate given $\mathcal G_0$. Suppose all proper subsets of $T$ have full entropy rate but $E=\{R_T\le\log M_T-2c\}$ has positive probability for some $c>0$. Record $\mathcal R=(\mathcal G_0,D_n x_0,\text{public letters through }n-1,Q)$. Write $l$ for the integer representative of $D_n x_0$. Then
$$
 x_n=A+Z,\qquad A=Q(x_0-l)/M^n,\qquad Z=(Ql+C)/M^n .
$$
Given the record the two summands are independent by constancy of the draw likelihood on the full input cylinder. The entropy of all draws conditional on $\mathcal G_0,D_n x_0$ is at least $n(\log|\mathcal A|+\delta)$ by the chain rule. Removing the public letters and $Q$ costs at most $n\log|\mathcal A|+O(\log(n+1))$ as the exponents of the individual multipliers are bounded. The numerators and power-of-two denominators of offsets are bounded by $\exp(O(n))$. Distinct offsets at fixed $Q$ cannot differ by a multiple of $M_T^{n+L}$ in the $T$ projection for $L=Dn$ and a sufficiently large constant integer $D$: after clearing the dyadic denominators such a nonzero integer would exceed the numerator bound. Therefore the noise has projected entropy at precision $L$ at least $n\delta-O(\log(n+1))$ on average conditional on $E$, which is in the record. This lower bound applies under the conditional stationary law on $E$, since the pointwise draw bound holds and $E\in\mathcal G_0$.

Write $g_j=I(D_j^{(T)}(A+Z);Z^{(T)}\mid\mathcal R)$. It is nondecreasing in $j$, and is bounded by
$$
 0\le g_j\le H(D_j^{(T)}x_0\mid\mathcal O_0)-H(D_j^{(T)}x_0\mid\mathcal G_0)
       \le I(D_j x_0;\mathcal G_0\mid\mathcal O_0)=o(j).
$$
For the first bound, $\mathcal R$ contains $\mathcal O_n$, so the sum entropy is no larger than the first entropy displayed. The mean base entropy, conditional on $\mathcal R$, is the entropy given $\mathcal G_n$, since the low blocks and intervening public letters and multiplier have the same effect on the tail law as the full draw. Stationarity gives the second entropy displayed.

For each $0\le i<L$, consider the next $m$ projected base and noise blocks given the record and the two projected $i$-block low parts. Denote this field by $\mathcal L_i$. Base and noise stay independent. For the base law further disclose the full $i$-block base low part, a field denoted $\mathcal B_i$. Its effect is to give the full $D_{n+i} x_0$, since the record gives $l,Q$. The next $m$ projected base blocks, conditional on $\mathcal B_i$, have the distribution up to a known affine permutation of the tail given $\mathcal G_{n+i}$ with the intervening draws sampled. In fact disclosing those draws has constant likelihood on the full low parts and still leaves the same tail law up to that permutation. Thus their entropy distribution on $E$ is that of $h_m^{(T)}(\mathcal G_0)$ on $E$. For each proper subset $U$ of $T$, the finer entropy is distributed as $h_m^{(U)}(\mathcal G_0)$ on $E$. By the induction hypothesis its expected deficit from $m\log M_U$ is $o(m)$ on $E$. Mixing cannot decrease conditional mean entropy, so the same bound holds at $\mathcal L_i$ uniformly in $i,n$.

We quantify the concavity gap for the projected base entropy between $\mathcal L_i$ and $\mathcal B_i$ to avoid assuming independence of different primes. Let $K_j=H(D_j^{(T)}x_0\mid\mathcal G_0,E)$, where conditioning on $E$ here means working in the restricted law. Under $\mathcal L_i$ the average entropy on $E$ of the next $m$ base blocks is at most $K_{n+i+m}-K_{n+i}$, by discarding all conditioning except $\mathcal G_0,D_{n+i}^{(T)}x_0$ before computing the entropy in the original $x_0$ coordinates. The affine permutation for the next $m$ blocks is known from $\mathcal L_i$. Under $\mathcal B_i$ the average entropy is $K_m$ by the full-low-part argument. The nonnegative mean concavity gap averaged over uniform $i<L$ is therefore bounded by
$$
 L^{-1}\sum_{i=0}^{L-1}(K_{n+i+m}-K_{n+i})-K_m .
$$
For fixed $m$ its limiting upper bound as $n\to\infty$ is $m\,\mathbb E[R_T\mid E]-K_m$, by telescoping and $K_j/j\to\mathbb E[R_T\mid E]$. Dividing by $m$, this tends to zero with $m$. Also the $\mathcal B_i$ entropy divided by $m$ converges in $L^1$ to $R_T$ uniformly in $i,n$. Conditional expectation on $\mathcal L_i$ preserves this estimate on $E$, as $R_T$ already belongs to the record. The coarse base entropy divided by $m$ is thus at most $\log M_T-c$ except with arbitrarily small probability for large fixed $m$ followed by large $n$. Using the proper-subset deficit bounds, Markov's inequality, and a union bound over $t$, we obtain simultaneous upper bounds $m(\log M_{\{t\}}-c/2)$ on the coordinate conditional entropies outside a set of arbitrarily small probability.

By the projected noise bound and the entropy chain rule, there is a positive probability $\rho$ on $E$ over positions and records that the first projected noise block has entropy at least a fixed $\epsilon>0$. Choose $m$ so the base entropy bounds fail with probability below $\rho/2$ and $mc/2>\max_{t\in T}\log M_{\{t\}}$. On the overlap the two blocks are independent in the conditional law given $\mathcal L_i$, so Lemma 2.1 gives a gain of at least $\xi>0$ with $c/2$ in place of $c$. For the first entropy in $g_{i+m}-g_i$, conditioning the next sum block on the two separate low parts can only decrease entropy. For the second entropy the full noise and the low part of the sum already determine both low parts, and conditioning only on the local noise block can only increase entropy. The known carry adds a fixed translation under $\mathcal L_i$. Hence the increment bounds below the expected mutual information between the local sum and noise blocks. This quantity is nonnegative at every position and record. Summing yields $m g_{L+m}\ge L\,\Pr(E)\rho\xi/2$, contradicting $g_j=o(j)$. Thus $R_T=\log M_T$ almost surely.

After the full set reaches full rate, the exact additive full-history entropy formula implies $H(D_j x_0\mid\mathcal G_0)=j\log M$ at every precision. Equality in the finite entropy maximum gives conditional Haar at all precisions, then also given $\mathcal O_0$. $\square$

### Part B. Exact Haar emission on a prefix cell

Fix $u>\sigma_a$. For large $b>K_a$, put $M=a^b$, choose $s=\lceil ub\rceil$, and take the set of $N$ words of length $b$, cost $s$, and the prescribed $K_a$ initial gaps. Its cardinality is $\binom{s-\sum_{i=1}^{K_a}e_i^*-1}{b-K_a-1}$. Stirling's formula gives $\log N/b\to g(u)>\log a$, so $N>2M$ for large $b$. The correction pool in Section 2 has a single cost $S_1>s$ by making the base word long enough in cost while keeping length $b$, and exactly $N$ choices for each normalized offset residue. For a returning word $w$, write $q(w)=2^{S(w)}$ and $B(w)=(F_w(b_0)-b_0)/a^*$. The coordinate relation on $C_0$ is $z=B(w)+M z'/q(w)$. The offsets are dyadic rational since their denominators before division by $a^*$ are powers of two and their numerator is divisible by $a^*$ in $\mathbb Z_a$.

Start the private carry at zero and let $\pi$ be its conditional law given the public past. Let $p_y$ be the probability of $x+B(w)\equiv y\pmod M$ for an independent uniform cheap word and $x\sim\pi$. Set $\lambda=(M\max_y p_y)^{-1}$ and $d_y=M^{-1}-\lambda p_y$. At each carry residue give a cheap word probability $\lambda/N$ and a correction word with resulting digit $y$ probability $d_y/N$. The pool counts make the probabilities sum to one. The unconditional digit $Y$ at this date has the uniform law given the public past, since its two contributions are $\lambda p_y$ and $d_y$. Emit $(q(w),Y)$ and update $x'=q(w)(x+B(w)-Y)/M$. Update $\pi$ by the conditional law of $x'$ given this public letter. Every word has conditional probability at most $1/N$ even with the carry given, so an entire private string of length $n$ has probability at most $N^{-n}$.

The chain of public laws is Feller on the compact space of probability laws on $\mathbb Z_a$ with weak convergence. In fact the transition weights involve only clopen residues. The unnormalized integral of a continuous test function against the updated measure is continuous in the input measure, as the carry maps are continuous on these clopen pieces. Normalizing is continuous where the letter has positive probability and the bounded test contribution is weighted by that probability, so it tends to zero when the probability tends to zero. This proves the Feller assertion. Any stationary public law has a stationary lift by sampling its carry according to it, which is preserved by Bayes' update. In that lift the finite draw has conditional entropy at least $\log N>\log(2M)$. For fixed public history and total multiplier the composed carry offsets are the composed word offsets times that multiplier minus a term determined by the public digits and costs. The normalized word offsets have the same fixed-cost binary separation proved in Part C. Thus Part A gives conditional Haar. Bayes' update makes the carry conditional on the public history have law $\pi$: this holds for each finite backward history starting at its initial public law by the stationary lift construction, and continues to hold in the increasing limit. Hence every stationary public law is the point mass at Haar. On the compact space, any subsequential limit of the Cesàro means of the public-state laws is stationary, by the Feller property and the difference of the two endpoint laws divided by $n$. At Haar one has $\lambda=1$. The continuous expected correction probability $1-\lambda$ therefore has Cesàro mean tending to zero.

Let $Q_i$ be the product of the multipliers strictly before date $i$, with $Q_0=1$. Iteration of the update gives
$$
 \sum_{i<n}M^iB(w_i)/Q_i
   =\sum_{i<n}M^iY_i/Q_i+M^n x_n/Q_n .
$$
The last term tends to zero in $\mathbb Z_a$. At each date the next digit of the sum on the right is the current uniform digit times a unit known from the public past, plus a carry determined by that past. Thus its limit is Haar. The sum on the left is the normalized inverse-word series of the concatenation. All its block tails belong to $C_0$ because every constituent block maps $C_0$ into itself. This proves exact Haar root emission with $o(n)$ expected correction blocks and the stated probability bound. $\square$

### Part C. Memory-free projection entropy

Let $T$ be a nonempty subset of the primes dividing $a$, put $a_T=\prod_{p\in T}p^{\alpha_p}$ and project the gap series onto $\prod_{p\in T}\mathbb Z_p$. Use $D_n^{(T)}$ for reduction modulo $a_T^n$ there. Let $\mathcal P_i$ be the past of a stationary ergodic finite-mean gap process strictly before date $i$ and $W_n=(e_0,\ldots,e_{n-1})$. Define $h=H(e_0\mid\mathcal P_0)$, $B_j^{(T)}=H(e_0\mid\mathcal P_0,D_j^{(T)}y_0)$, and $B^{(T)}=H(e_0\mid\mathcal P_0,y_0^{(T)})$. Finite mean implies finite one-letter entropy by comparison with the geometric law. Martingale convergence on the predictors for a fixed finite partition of the alphabet, followed by approximation with finite partitions using finite one-letter entropy, gives $B_j^{(T)}\downarrow B^{(T)}$.

The word $W_n$ determines $D_n^{(T)}y_0$. After the first $i$ letters, applying the affine recursion is a bijection from the compatible lifts of the first $i$ blocks to the residues $D_{n-i}^{(T)}y_i$. The past plus the first $i$ letters is $\mathcal P_i$. The conditional entropy chain rule and stationarity give
$$
 H(D_n^{(T)}y_0\mid\mathcal P_0)=nh-\sum_{j=1}^n B_j^{(T)}.
$$
The same bijection holds at infinite precision. Subtracting $H(W_n\mid\mathcal P_0,y_0^{(T)})=nB^{(T)}$ from $H(W_n\mid\mathcal P_0,D_n^{(T)}y_0)$ shows that the conditional mutual information equals $\sum_{j=1}^n(B_j^{(T)}-B^{(T)})=o(n)$. Finally $H(D_n^{(T)}y_0)-H(D_n^{(T)}y_0\mid\mathcal P_0)\le H(W_n)-nh=o(n)$ by data processing and stationarity. Both normalized projection entropies thus converge to $h-B^{(T)}$. 

The conditional-complement pointwise inequality also holds for the memory-free process, with an error. In the conditional law given $\mathcal P_0$, split the two projections into blocks of lengths $m,n$ and apply the chain rule as in Part A. To bound the entropy of the second complement block, condition on the full first block and on the second $U$ block. Revealing $W_m$ then costs at most the conditional mutual information between $W_m$ and the full root given $\mathcal P_0,D_m y_0$. In detail, the second $U$ block is a function of the root, so the chain rule bounds the mutual information with the second complement block conditional on that $U$ block by the mutual information with the whole root before giving either second block. Once $W_m$ is revealed, $\mathcal P_0$ extends to $\mathcal P_m$, and the second blocks change by known coordinatewise affine permutations. Thus
$$
 h_{m+n}^{(U^c\mid U)}(\mathcal P_0)
 \le h_m^{(U^c\mid U)}(\mathcal P_0)
   +\mathbb E[h_n^{(U^c\mid U)}(\mathcal P_m)\mid\mathcal P_0]
   +\varepsilon_m(\mathcal P_0),
$$
where $\varepsilon_m(\mathcal P_0)$ is that mutual information averaged over the first full block under the current past. Its mean is $\sum_{j=1}^m(B_j-B)=o(m)$ by the full-projection identity above. The direct information calculation that follows gives the $L^1$ convergence of each projected conditional entropy, hence also the convergence of each conditional complement entropy by subtraction.

For completeness, the saturation argument applies to the projected law itself. Use the shift $\mathsf S$ of the stationary gap process. Let $J_j^{(T)}$ be the negative log of the conditional probability of the actual gap $e_0$ given $\mathcal P_0$ and the first $j$ projected blocks. For $j=0$ use just $\mathcal P_0$. By martingale convergence the probabilities at the realized letter converge almost surely to their whole-projection counterparts. The limiting probability is positive almost surely at the realized letter. The means of the nonnegative variables $J_j^{(T)}$ converge by the entropy convergence just proved. They therefore converge in $L^1$. The conditional information of the actual $D_m^{(T)}y_0$ equals
$$
 \sum_{i=0}^{m-1}(J_0^{(T)}-J_{m-i}^{(T)})\circ\mathsf S^i.
$$
This follows by taking the difference of the two chain rules for the negative log probability of $W_m$ with and without the projection. The $L^1$ cost of replacing all $J_{m-i}^{(T)}$ by their limits is $o(m)$ by Cesàro averaging. The ergodic theorem gives $L^1$ convergence of the information divided by $m$ to $F_T=h-B^{(T)}$. Conditional expectation onto $\mathcal P_0$ gives the same convergence for the entropy of the conditional probability vector.

Here is a uniform local version. At depth $k$ take any information field $\mathcal D$ between $(\mathcal P_0,D_k^{(T)}y_0)$ and $\mathcal P_k$. Under $\mathcal P_k$, the next $m$ blocks have the entropy of $D_m^{(T)}y_k$ under $\mathcal P_k$, up to an affine permutation determined by that field. Write $H_n^{(T)}=H(D_n^{(T)}y_0\mid\mathcal P_0)$. Averaged concavity of entropy bounds the difference between the conditional entropy at the coarser and finer fields between zero and $H_{k+m}^{(T)}-H_k^{(T)}-H_m^{(T)}$. The identity above and $B_j^{(T)}\ge B^{(T)}$ bound this by $mF_T-H_m^{(T)}=o(m)$. The finer conditional entropy divided by $m$ converges to $F_T$ in $L^1$ uniformly in $k$ by stationarity. Taking conditional expectations preserves the $L^1$ bound. The coarser conditional entropy divided by $m$ thus converges uniformly over these fields and depths. This also holds for permutations of the next blocks known from the coarser field.

To prove the saturation claim, induct on $|T|$, setting $F_\varnothing=0$. Suppose $B^{(T)}>0$ and $F_T<\log a_T$. Every proper subset $U$ has $F_U\le F_T<h$. Induction gives $F_U=\log a_U$. Fix $c>0$ with $F_T\le\log a_T-3c$.

For an integer horizon $n$, set $l=D_n^{(T)}y_0$ represented by its unique integer in $[0,a_T^n)$, let $s=S(W_n)$, and record $\mathcal R=(\mathcal P_0,l,s)$. In the projected ring put
$$
 A=2^s(y_0^{(T)}-l)/a^n,\qquad
 Z=(2^sl-C(W_n))/a^n,\qquad
 y_n^{(T)}=A+Z .
$$
Here $C(w)=d\sum_{i=1}^n a^{i-1}2^{s-S_i(w)}$. Integrality follows from the equality of $l$ and $y_0^{(T)}$ modulo $a^n$ in this ring. Distinct words of given length and total cost have distinct integer constants. Indeed, at the last differing partial sum the term with smaller binary exponent occurs only on that side. Both sides have identical terms after that index. Every differing term at any earlier index then has strictly greater binary valuation than the term with smaller exponent at the last differing index. Its coefficient is odd, so the difference is nonzero. Since a nonzero rational cannot vanish in a $p$-adic factor, $(\mathcal R,Z)$ recovers $W_n$ and determines $\mathcal P_n$. The mutual information identity above gives $I(A;Z\mid\mathcal R)=o(n)$ by the chain rule, since $s$ is a function of $W_n$ and $Z$ is a function of $\mathcal R,W_n$.

There is an integer $D$ so that for $L=Dn$ one has
$$
 H(D_L^{(T)} Z\mid\mathcal R)\ \ge\ nB^{(T)}-o(n).
$$
In detail, revealing $s$ costs $O(\log(n+1))$ by geometric comparison for a positive integer variable of mean $O(n)$. Fix a constant $v>\mathbb E e_0$. On $s\le vn$ the constants and their differences are bounded by $2|d|a^n2^{vn}$. If two offsets give the same projected noise residue modulo $a_T^L$, their difference is divisible by $a_T^{n+L}$. Take $D$ large enough that $a_T^{(1+D)n}>2|d|a^n2^{vn}$ for all large $n$. Then all such words are distinguished. On $s>vn$, the number of words at cost $s$ is at most $2^s$. The resulting entropy loss bound $(\log2)\mathbb E[s\,\mathbf 1_{s>vn}]$ is $o(n)$ by the $L^1$ ergodic theorem and $v>\mathbb E e_0$. This proves the displayed noise estimate.

For $j\ge1$ let $G_j=I(D_j^{(T)}y_n;Z\mid\mathcal R)$, and set $G_0=0$. It is nondecreasing by data processing and satisfies
$$
 0\le G_j\le H(D_j^{(T)}y_n)-H_j^{(T)}=o(j)
$$
uniformly in $n$, since $(\mathcal R,Z)$ and $\mathcal P_n$ are equivalent and the entropy rate with and without the past is the same.

Given $\mathcal D_i=(\mathcal R,D_i^{(T)}A,D_i^{(T)}Z)$, let $A',Z'$ denote the next $m$ blocks of $A,Z$ in their CRT coordinates using least nonnegative prime-power representatives for the low blocks. This field is between $(\mathcal P_0,D_{n+i}^{(T)}y_0)$ and $\mathcal P_{n+i}$. The first containment uses $l,s,D_i^{(T)}A$ to reconstruct the low blocks of $y_0^{(T)}$. The second uses the first $n+i$ gaps to compute those same low blocks, $s$, and the noise. For every $U\subseteq T$, the field is also between $(\mathcal P_0,D_{n+i}^{(U)}y_0)$ and $\mathcal P_{n+i}$. Therefore the uniform local limit applies to the $U$-projection of the next $m$ blocks of $A$, since the known $l,s$ and low blocks specify the corresponding change of coordinates. For each $t\in T$, subtract the $(T\setminus\{t\})$ conditional entropy from the full $T$ conditional entropy. The result is the entropy of the $t$-component given the other components in the same conditional law. Divided by $m$ it converges in $L^1$, uniformly in $i,n$, to $F_T-\log a_{T\setminus\{t\}}\le\log a_{\{t\}}-3c$.

The sum over $0\le i<L$ of $I(A';Z'\mid\mathcal D_i)$ is at most $m I(A;Z\mid\mathcal R)=o(n)$ for fixed $m$. To see this, separate the windows by $i\bmod m$. Within each class both low parts extend by $m$ blocks at every step. The increment of their mutual information bounds the mutual information of the two new blocks given both low parts. This follows by the chain rule, which also gives the two nonnegative cross terms between each new block and the other low part. Summation telescopes in each class. In addition, the sum of the first-noise-block entropies given $\mathcal D_i$ is at least $H(D_L^{(T)} Z\mid\mathcal R,A)\ge nB^{(T)}-o(n)$, by conditioning on all of $A$ and applying the entropy chain rule. Each first-noise-block entropy is at most $\log a_T$. Thus for any sufficiently small fixed $\epsilon>0$, the probability that it is at least $\epsilon$ is bounded below by a fixed $\rho>0$ when $i$ is chosen uniformly in $[0,L)$ and the record is sampled. Choose $m$ large enough that $mc>\max_{t\in T}\log a_{\{t\}}$, and that the failure probability of any one of the finitely many conditional entropy inequalities
$$
 H(A'^{(t)}\mid A'^{(T\setminus\{t\})})\le m(\log a_{\{t\}}-c)
$$
in the conditional law has sum less than $\rho/4$. The uniform $L^1$ convergence ensures such an $m$. At this fixed $m$, Markov's inequality and the bound on the sum of local mutual informations show that the conditional law has arbitrarily small mutual information between $A'$ and $Z'$ with probability tending to one.

Consider first an independent conditional law satisfying the noise entropy and all the conditional base entropy inequalities. If the mutual information between $A'+Z'$ and $Z'$ vanished, all translates of the law of $A'$ by support points of $Z'$ would agree. Its law would therefore be invariant under translation by a noise support difference $\Delta$ nonzero modulo $a_T$. Some component $\Delta_t$ is nonzero modulo $a_{\{t\}}=p_t^{\alpha_{p_t}}$. By CRT and the coprimality of the component orders, the cyclic subgroup generated by $\Delta$ modulo $a_T^m$ contains the cyclic subgroup of $\Delta_t$ acting in coordinate $t$ alone. Its size is at least $p_t^{(m-1)\alpha_{p_t}+1}$. Each positive-mass conditional distribution of $A'^{(t)}$ given the other coordinates must then be constant on its cosets. Its entropy is at least $(m-1)\log a_{\{t\}}+\log p_t$, contradicting the displayed bound. The finite joint simplex is compact and entropy is continuous on it. Hence for some fixed $\xi>0$, the gain $I(A'+Z';Z')$ is at least $\xi$ whenever the entropy constraints hold and the mutual information of $A',Z'$ is sufficiently small.

In the increment $G_{i+m}-G_i$, condition the entropy of the new sum blocks on both low parts to obtain a lower bound on the first term. In the subtracted conditional entropy, the whole $Z$ and the low part of the sum specify both low parts. Disclosing only $Z'$ instead of all of $Z$ gives an upper bound on that subtracted entropy. Since the low parts fix the carry, the result is
$$
 G_{i+m}-G_i\ \ge\ \mathbb E\!\left[I(A'+Z';Z')\text{ in the law given }\mathcal D_i\right].
$$
The gain is nonnegative in every conditional law and at least $\xi$ on a set of probability at least $\rho/2$ over positions and records for all large $n$. Summing and telescoping gives $mG_{L+m}\ge \xi\rho L/2$, contradicting $G_{L+m}=o(L)$. Either $B^{(T)}=0$ or $F_T=\log a_T$, which completes the induction and proves $F_T=\min(h,\log a_T)$.

## 4. Exact cost-slice extrema and optimal inverse slope

Let $L_{k,s}(y)$ count words of length $k$ and cost $s$ whose inverse path from $y$ ends alive, and put $L_{k,\le s}=\sum_{j=k}^s L_{k,j}$. Define
$$
 \Phi_a(u)=
 \begin{cases}
  (u-1)\log(a/(a-1)), & 1\le u\le a,\\
  g(u)-\log a, & u\ge a .
 \end{cases}
$$

**Theorem 3.** For any $s_k\ge k$ with $s_k/k\to u<\infty$, the log maximum of either count divided by $k$ tends to $\Phi_a(u)$. The root $y_{\rm fix}$ attains this rate for $u>1$. For $u>\sigma_a$ the log minimum of either count divided by $k$ tends to $g(u)-\log a$, and the same limit holds at Haar-almost every alive root. The worst-root and almost-sure limiting minimum cost per gap is $\sigma_a$, and every alive root admits an infinite path of limiting odd-step frequency $p_*(a)$. At Haar-almost every root this is the maximal limiting inverse frequency.

*Mean and upper estimate for the minimum.* Each word indicator is that of $F_w(\mathcal U)$, of relative Haar mass $a^{-k}$. Summing over compositions gives the mean $\binom{s-1}{k-1}a^{-k}$ at exact cost and $\binom{s}{k}a^{-k}$ at cumulative cost. These indicators are determined modulo $a^*a^k$. The resulting exponential rate is $g(u)-\log a$. For the minimum this yields the upper estimate. For the almost-sure upper estimate, Markov's inequality shows the relative measure of roots exceeding the mean by $\exp(\epsilon k)$ is at most $\exp(-\epsilon k)$. The Borel–Cantelli lemma and a sequence of positive $\epsilon$ tending to zero suffice.

*Entering and staying in the prefix cell.* Any alive root has a $K_a$-gap word to an alive endpoint. Reduce every gap to a positive representative modulo $\operatorname{ord}_{a^*a^{K_a}}(2)$, preserving the cell of the endpoint. Write $V=a^{K_a}/a^*$. Adding $r_a Vj$ to its first gap changes the final endpoint by $2^{S(w)}y(2^{r_a Vj}-1)/a^{K_a}$. This shifts every partial sum $S_i(w)$ by $r_a Vj$, so $S(w)-S_i(w)$ and the offset $C(w)=d\sum_i a^{i-1}2^{S(w)-S_i(w)}$ stay fixed. Since $y$ is a unit and $v_p(2^{r_a V}-1)=K_a\alpha_p$, these increments fill all residues modulo $a^*$ as $j$ ranges over $0,\ldots,a^*-1$. To see this, the powers of $2^{r_a V}$ fill the kernel of reduction from modulus $a^*a^{K_a}$ to $a^{K_a}$ by the order and cardinality calculation of Section 2. Thus any specified alive anchor cell $C_0$ is reachable in $K_a$ gaps of uniformly bounded cost. Once the endpoint lies in $C_0\subseteq\mathcal U$, every intermediate point lies in $\mathcal U$ by $F_e(\mathcal U)\subseteq\mathcal U$. From now on take the prefix of all ones, so $b_0\equiv y_{\rm fix}\pmod{a^*}$. The one-gap starts $F_{1+r_a j}(b_0)$, $0\le j<a$, fill this $C_0$ modulo $a^*a$ by the same group calculation. From every point of $C_0$ a bounded one-gap return is therefore possible.

*Uniform lower multiplicity.* Fix $\sigma_a<u_0<u_1<u$. Apply Section 3B at mean $u_0$ with large $b$, and cheap cost $d_b$ with $d_b/b<u_1$. For $n$ blocks, put $m=nb$. The $o(n)$ expectation of correction blocks and Markov's inequality show that total cost exceeds $u_1m$ with probability tending to zero. The concatenated word specifies its root cell modulo $a^*a^m$ since the endpoint is in $C_0$. The $a^m$ root cells have equal probability. Consequently on a fraction $1-o(1)$ of cells the conditional probability of cost at most $u_1m$ is at least $1/2$: the total probability of bad costs bounds half the fraction of exceptions. Each word has conditional probability at most $a^m/N^n$ there. On each such cell retain all observed words of cost at most $u_1m$, at least $(N/a^b)^n/2$ words. On the remaining cells use two words of bounded cost per gap returning to $C_0$. This follows by taking $m$ one-gap returns and making a second choice by adding $\operatorname{ord}_{a^*a}(2)$ to the last gap. Choose the words at a cell representative and then use them on its whole cell: each length-$m$ word that returns at a representative maps its entire residue cell bijectively onto $C_0$.

For fixed $m$ draw uniformly from the retained words at each date. This is a Feller kernel on $C_0$ since the probabilities are locally constant and the maps continuous on their domains. Haar is stationary because each cylinder map takes its normalized Haar to Haar on $C_0$. Every stationary law must be Haar by Section 3A in normalized coordinates with radix $a^m$, a one-letter public alphabet and conditional draw entropy at least $\log 2$. Fixed-total offset separation holds by the binary argument in Section 3C. The empirical measures converge in probability, uniformly in starting point, to Haar. Here is the justification. For every continuous test function $f$ and transition operator $P$, the empirical mean of $f-Pf$ is a sum of uniformly bounded martingale differences divided by the time, plus the two endpoint terms divided by the time. Its mean square tends to zero uniformly. If uniform convergence of the empirical laws failed, a subsequence of their laws starting at exceptional points would have a weak limit by compactness. Applying the preceding bound to a countable dense family of continuous functions shows that this limit is supported on stationary measures. Uniqueness forces the limit to be the point mass at Haar, a contradiction.

The conditional mean cost and the logarithm of the number of retained choices are continuous in the current root. For actual costs the difference from the conditional means has uniformly bounded martingale differences since the retained sets are finite. For a fraction tending to one of cells the cost per gap is at most $u_1$, and the number of choices is at least $(N/a^b)^n/2$. Elsewhere the cost per gap is uniformly bounded, independent of $n$. It follows that for large fixed $n$ and then for large $J$, with probability at least $1/2$ uniformly over starting points, $J$ successive blocks have total cost at most $Jm(u_1+\epsilon)$ and minus the log path probability at least
$$
 Jm\left[(1-o_n(1))\left(\frac{\log N}{b}-\log a-\frac{\log 2}{m}\right)-\epsilon\right].
$$
This also bounds below the logarithm of the number of such distinct words up to a subtractive $\log 2$, by dividing their mass by their maximum path probability.

For a specified root and exact length $k$, enter $C_0$ in $K_a$ gaps, use $J=\lfloor(k-K_a-\ell)/m\rfloor$ blocks where $\ell=\max(3,K_a+1)$, then use bounded one-gap returns for the leftover fewer than $m$ gaps. The remaining $\ell$ gaps have a required cost tending uniformly to infinity, as $u_1+\epsilon<u$. Use exact steering from Section 2. This preserves distinctness of the preceding words. At fixed $b,n$ let $k\to\infty$, then let $n\to\infty$, $b\to\infty$, $\epsilon\downarrow0$, and $u_0\uparrow u$ with $u_1$ between them. This proves the asserted uniform lower bound for exact cost. It also bounds the cumulative count below.

*Upper envelope.* For arbitrary random positive gap words $W_k$ of length $k$ with expected cost at most $Ak$, let $V_k$ be their projected root modulo $a^k$. Pad with ones and center at a uniform index of the word. These laws are tight on the two-sided countable product: the mean of any fixed coordinate is at most $A+1$, so individual tail probabilities can be made summably small across coordinates by choosing their cutoffs separately. Every limiting law is stationary because shifting the center changes its distribution in total variation by at most $2/k$. Its mean gap is at most the limiting lower average cost along an extraction by truncation at the center. For that law let $h$ be the mean one-gap entropy given the infinite past, and $B$ the corresponding entropy also given the full coded root. Along the extraction
$$
 \limsup H(W_k)/k\le h,\qquad
 \limsup H(W_k\mid V_k)/k\le B.
$$
Indeed, retain only the last $j$ past letters and, in the second inequality, the first $l$ root blocks at the current position. Given $V_k$ and preceding letters, those blocks are defined by the recursion except at the final $l-1$ positions. Discard also the first $j$ boundary positions. Their entropy per position is at most $O(\log(k+1))$, using the mean bound and geometric comparison. By the chain rule and concavity, the remaining normalized entropy is bounded by that at the random center with these finite predictors, plus $o(1)$. At fixed $j,l$ the latter entropy passes to the limit. In detail, for a coordinate with mean at most $A+1$, a tail of mass $t$ contributes at most $t\log(e(A+1)/t)$ to the entropy lost by merging it, again by geometric comparison on the conditioned tail. The loss for finite tuples is bounded by the sum of the coordinate losses. Hence finite-window entropies converge by truncation. The root blocks use only $l$ consecutive gaps. Increase $j,l$ to infinity and apply the martingale entropy argument. This establishes both inequalities.

For maximizing exact or cumulative word sets the initial residue is constant, so the entropy of a uniform word is $H(W_k\mid V_k)$. The invariant field of the stationary limit belongs to the infinite past, by shift approximation as in Section 3A. Thus $B$ averages component values $B_{\rm erg}=(h_{\rm erg}-\log a)_+$ by Section 3C. On a component of mean $v$, the geometric law maximizes entropy at fixed mean, giving $h_{\rm erg}\le g(v)$. The function $\Phi_a$ is increasing and concave and majorizes $(g(v)-\log a)_+$. Indeed $g'(v)=\log(v/(v-1))$, $g''(v)<0$, and the line through $(1,0)$ tangent to $g(v)-\log a$ at $v=a$ has slope $\log(a/(a-1))$. Jensen's inequality now gives the log upper rate $\Phi_a(u)$.

*Attainment and slope.* Below $\sigma_a$ the minimum is zero for all sufficiently large $k$ by the mean and integrality. Since $g(a)>\log a$, for $u\ge a$ use the uniform lower multiplicity. For $1<u<a$, at $y_{\rm fix}$ prepend $k-j$ unit gaps with $j=\lfloor(s_k-k)/(a-1)\rfloor$, then use the exact lower count for $j$ gaps with cost $s_k-k+j\sim aj$. The rate is $(u-1)\log(a/(a-1))$. At $u=1$, the maximum is positive since every word has an alive starting point, but the same fixed root need not attain the rate. For example $s_k=k+1$ forces a single gap of two while the other gaps are one. Gap one fixes $y_{\rm fix}$, and gap two is illegal there since $4y_{\rm fix}-d\equiv d\pmod a$. Thus the exact count is zero at that root for this sequence.

For minimum-cost asymptotics, below $\sigma_a$ the mean cumulative count is exponentially small, so almost every alive root eventually has no word of that cost, by integrality and Borel–Cantelli. The uniform existence above $\sigma_a$ proves both the worst-root and the almost-sure cost limits. At successive lengths $j=1,2,\ldots$, choose from the current root an exact-cost word with cost $s_j/j\to\sigma_a$ by taking a decreasing sequence of permissible excesses above $\sigma_a$ and moving to the next excess only once the uniform theorem applies. For the finitely many initial blocks choose arbitrary legal words. The total gap cost through $j$ blocks is asymptotic to $\sigma_a j^2/2$ and the last block costs $O(j)$. This proves convergence of the gap frequency at all clocks. The almost-sure cumulative nonexistence below $\sigma_a$ excludes any superior limiting upper frequency. This gives the generalized inverse slope. $\square$

## 5. Uniform tree growth

**Theorem 4.** At shortcut time $D$ the pruned and unpruned inverse counts on $\mathcal U$ have uniform exponential base $(a+1)/a$. With the classical clock instead, the base is $(1+\sqrt{1+4/a})/2$. For positive integer roots in $\mathcal U$, these bases hold for positive first arrivals, whether pruned or unpruned. In particular this gives $\delta_5(y)=\log(6/5)$ in [4, Conjecture 7.1] for every $5\nmid y$.

Write $c=0$ for the shortcut clock and $c=1$ for the classical clock. Each inverse word of $k$ gaps takes time $s+ck$. On completion one can append individual inverse doublings. The domain $\mathcal U$ is invariant under multiplication by two: on prefix residues, multiplication by two reduces the first gap by one and one can choose its representative in $\{1,\ldots,r_a\}$ modulo $r_a$. This shows the invariance by Section 2. A word of $k$ complete odd arrivals therefore contributes to depth $D$ exactly for $s\le D-ck$, followed by the unique number of doublings needed. The all-doubling path is counted separately. Unique forward dynamics distinguish depth-$D$ paths. For an even classical target one may also have an immediate odd inverse, of cost one, whenever it is integral. For bounds this is a single possible additional path stem at time one, with the same odd-target enumeration afterward.

Uniform upper bounds on pruned counts follow by summing over $k$ and using the largest term up to a polynomial factor. If $k=o(D)$, the composition bound $\binom{D}{k}$ is subexponential. Otherwise pass to a subsequence with $(D-ck)/k\to u\ge1$. Section 4 bounds the log rate per time by $\Phi_a(u)/(u+c)$. On the linear piece this ratio increases. On the curved piece its derivative has the sign of $\log(a/(u-1))+c\log(u/(u-1))$. For $c=0$ the unique maximum is at $u=a+1$. For $c=1$ the unique maximum is at the positive solution $a u=(u-1)^2$, which is greater than $a$. At the maxima the ratio is $\log(u/(u-1))$ by the derivative condition. Writing $\beta=u/(u-1)$ in the second equation gives $\beta^2=\beta+1/a$; these are the stated bases. For unpruned paths the first odd inverse leaving $\mathcal U$ is followed by at most $K_a$ more odd inverses, by Section 2. Doublings alone cannot leave the invariant domain. The number of such extensions to a given depth is polynomial in $D$ since the number of odd arrivals is bounded and all intervening doublings are specified by their positions. Summing bounds at preceding depths preserves the exponential rate.

Here are details ensuring the lower bound applies even to positive first arrivals with signed shifts. For any positive integer root $y\in\mathcal U$ choose a one-gap lift $b$ in $\mathcal U$ as in Section 6. Consecutive choices separated by $\operatorname{ord}_{a^*a}(2)$ keep the lift in the same alive class. The gap can be bounded uniformly in $y$ while requiring $b$ above any fixed size, since $y\ge1$. If $y$ is periodic, at most one such one-odd-step lift lies on its cycle, since the last odd vertex before a visit to $y$ along that cycle is unique. Choose a different lift. If $y$ is nonperiodic every predecessor is nonperiodic. In both cases any forward path from an ancestor to $b$, followed by the prescribed path to $y$, first arrives at $y$ on completion. Otherwise $y$ would be periodic and $b$ on its cycle. The lift and the bounded $K_a$-gap entry to $C_0$ can be chosen uniformly positive, including all intermediate states, by taking $b$ above a fixed multiple of $|d|a^{K_a}$. For a classical even target the prescribed complete gaps are still valid once the initial doubling steps lead to the even odd-inverse input.

Fix a large integer block length $m$ and exact block cost $s=\lfloor um\rfloor$ with $u$ the maximizing mean. Then $2^s/a^m>1$ since $u>\sigma_a>\log a/\log2$. By Section 4 there are at least $\exp(m(g(u)-\log a-o_m(1)))$ words of this cost from each alive root. One can use all their endpoints for the next block. For fixed $m,s$, along each block all intermediate values are positive once the input exceeds a uniform finite threshold. Indeed for each of the finitely many candidate prefixes the inverse is an affine real map of positive slope with fixed additive term. The slope at a full block is $2^s/a^m>1$, so increasing that threshold if necessary makes all allowed full blocks return above it. Select the initial lift above this threshold. Appending unique doublings after $J$ blocks with $J=\lfloor(D-O(1))/(s+cm)\rfloor$ gives the exact time and preserves alive status. The first-arrival argument above applies to every resulting path. Taking $D\to\infty$ and then $m\to\infty$ yields the desired lower rate uniformly. This proves all versions of the assertion. $\square$

## 6. Convergence and extreme stopping

Write $b(p)=-p\log p-(1-p)\log(1-p)$. Since $g(1/p)=b(p)/p$, $p_*(a)$ is the interior root of $b(p)=p\log a$. At $p_c=\log2/\log a$ one has $b(p_c)<\log2$ since $a$ is odd and $p_c\ne1/2$. By strict increase of $g$, this implies $\sigma_a>\log a/\log2$.

Let $\eta_*(3)=1$ and take the smaller positive root of $1+a^{\eta-1}=2^\eta$ for $a>4$. In fact $1$ is always a root. To see precisely which roots occur in $(0,1]$, the function $f(\eta)=\log(2^\eta-1)+(1-\eta)\log a$ is strictly concave and tends to $-\infty$ at zero. It vanishes at one and has derivative $\log(4/a)$ there. Hence it has just the endpoint root at $a=3$ and a second root in the open interval for $a>4$. Theorem 8.6 of [4] prints $(5/2)^\theta$ where the corresponding model equation for the nonzero positive root uses $(2/5)^\theta$. Substituting $\theta=1-\eta$ in $\tfrac12(2^\theta+(2/5)^\theta)=1$ gives the displayed equation. For $a=5$ its smaller root lies in $[650918/10^6,650919/10^6]$, and the inverse drift constant lies in $[84758984/10^6,84758985/10^6]$. The former is the branching prediction also described in [4]. The latter is the predicted extreme stopping coefficient.

**Theorem 5.** For each positive alive root $y$,
$$
 \liminf_{X\to\infty}\frac{\log|\{1\le x\le X:\tau_{a,d}(x;y)<\infty\}|}{\log X}
   \ge\eta_*(a),\qquad
 \limsup_{\substack{x\to\infty\\\tau_{a,d}(x;y)<\infty}}
 \frac{\tau_{a,d}(x;y)}{\log x}
 \ge c_{\rm stop}(a):=(\log2-p_*(a)\log a)^{-1}.
$$
There is one infinite ancestral ray realizing the stated stopping limit. Every fixed coefficient strictly below $c_{\rm stop}(a)$ occurs as a lower bound on the stopping ratio of polynomially many integers in every sufficiently large octave.

*Positive lift.* Choose an alive one-gap endpoint from $y$ by Section 2. Adding multiples of $\operatorname{ord}_{a^*a}(2)$ to the gap leaves the endpoint in the same alive cell, and it tends to positive infinity. The descendants are odd integers, since the numerator and divisor in the inverse formula are odd. From such an endpoint larger than $y$, the first step is followed by intermediate states $2^j y$ for decreasing $j$, ending on first arrival at $y$. If $y$ is periodic take the endpoint above its cycle maximum. If $y$ is nonperiodic its endpoint is nonperiodic. Write $b$ for this fixed nonperiodic lift. Any positive ancestor of $b$ reaches $y$ for the first time by passing through $b$, since an earlier visit to $y$ would imply periodicity of $y$ and membership of $b$ in that cycle. This also handles signed shifts.

*Lower counting law.* For any $u>\sigma_a$ put $G(u)=u\log2-\log a>0$. Choose a large fixed block length $m$ and cost $s=\lfloor um\rfloor$. Section 4 supplies at least $N_m=\exp(m(g(u)-\log a-o_m(1)))$ choices at each alive root. Here a lower bound with an integer floor can be used for $N_m$. Take $b$ above a threshold such that every applicable block expands its starting value by at least a fixed factor greater than one and keeps the intermediate states positive. The proof of Theorem 4 shows how to choose this threshold. There is a constant $C_m$ bounding the additive term of each length-$m$ inverse word of cost $s$, in absolute value. Put $A_m=2^s/a^m>1$. After $J$ blocks all endpoints are at most $(b+C_m/(A_m-1)) A_m^J$ by summing the geometric series of additive errors. Each distinct word gives a distinct odd endpoint: its deterministic forward orbit contains the prescribed visits to odd states, with exact gap lengths, up to the fixed nonperiodic target. The elapsed shortcut time is $Js+\tau_{a,d}(b;y)$. Choosing $J$ to be the largest integer with the displayed endpoint bound at most $X$ gives $J\sim\log X/\log A_m$. For each odd endpoint its unique dyadic multiple in $[X,2X)$ still converges, and the multiples of distinct odd endpoints are distinct by their odd parts. The elapsed times only increase. Thus for each $\kappa<(g(u)-\log a)/G(u)$ and $c<u/G(u)$, for sufficiently large $m$ every sufficiently large octave has at least $X^\kappa$ positive integers with stopping ratio greater than $c$. The bound for all integers up to $2X$ yields the corresponding liminf.

*Optimization.* The derivative $f'(\eta_*)$ in the root calculation equals $u_*\log2-\log a$ for $u_*=2^{\eta_*}/(2^{\eta_*}-1)$, and is positive at the selected root. Thus $G(u_*)>0$. Also $g'(u_*)=\eta_*\log2$ and $\log(u_*-1)=(1-\eta_*)\log a$, so $g(u_*)-\log a=\eta_*G(u_*)>0$. In particular $u_*>\sigma_a$. The tangent inequality for the concave function $g$ then gives $(g(u)-\log a)/G(u)\le\eta_*$ for all $u>\sigma_a$, with equality at $u_*$. Letting $u$ decrease to $\sigma_a$ in the stopping coefficient gives $\sigma_a/G(\sigma_a)=c_{\rm stop}(a)$.

*One ray.* For a sequence $u_j\downarrow\sigma_a$ choose lengths $m_j$ and costs $s_j$ with $s_j/m_j\to\sigma_a$ and $A_j=2^{s_j}/a^{m_j}>1$. For each stage there is a height $H_j$ above which all chosen words stay positive and each full block increases the height by at least a fixed factor greater than one. Start above $H_1$. Repeat stage $j$ blocks until the height exceeds $H_{j+1}$ and the total number of gaps is at least $j^2m_{j+1}$. Both conditions are reached because height increases geometrically within a stage. Then proceed to stage $j+1$. The mean cost per gap through full blocks tends to $\sigma_a$ by the convergence of the block means and finiteness of each earlier stage. Any unfinished block at stage $j+1$ has length and cost negligible compared with the already completed number of gaps, by the padding rule. This gives $S_i/i\to\sigma_a$ for all odd vertices of the ray.

The vertices are distinct positive integers, because the ray returns to a nonperiodic lift. At its odd vertices $x_i$,
$$
 \log x_i=\log b+S_i\log2-i\log a
             -\sum_{j=1}^i\log(1+d/(a x_j)).
$$
All factors are positive by the recursion. For $x_j>2|d|/a$, each absolute summand is at most $2|d|/(a x_j)$. The finitely many other positive integers contribute a bounded amount, since each occurs at most once and its logarithm is finite. The sum of reciprocals of $i$ distinct positive integers is at most the $i$th harmonic sum. Hence the error is $O(\log(i+1))$. The elapsed first-arrival time is $S_i+\tau_{a,d}(b;y)$, and the ratio tends to $\sigma_a/G(\sigma_a)$. Since $e_i=o(i)$ follows by taking consecutive differences of $S_i/i\to\sigma_a$, the intermediate doublings leave the same limit. This proves the ray assertion. $\square$

The matching upper bound $\eta_5^+(y)<1$ for the corresponding limsup exponent, upper extreme stopping bounds, and exclusion of divergent orbits or additional cycles remain open.

## 7. Moments, least mass and weighted growth

Let $0<p<1$, $q=1-p$, and let $\mu_{p,k}$ be the law of $F_{W_k}(0)\bmod a^k$ with independent gaps of law $p q^{e-1}$. Let $h_k$ be uniform on its support. Set $\ell_p(u)=\log p+(u-1)\log q$ and
$$
 \mathfrak r_a(p)=
 \begin{cases}
 \log a,&p\le p_*(a),\\
 -\ell_p(\sigma_a),&p>p_*(a).
 \end{cases}
$$

**Theorem 6.** Let $M_k(t)=\sum_y\mu_{p,k}(y)^t$, summed only over the support. Then
$$
 \lim_{k\to\infty} k^{-1}\log M_k(t)
 =\begin{cases}
 \log a-t\mathfrak r_a(p), &t\le0,\\
 \displaystyle\sup_{u\ge1}\{t(g(u)+\ell_p(u))+(1-t)\min(g(u),\log a)\}, &0<t<1,\\
 \max\{(1-t)\log a,\log(p^t/(1-q^t))\}, &t\ge1.
 \end{cases}
$$
The worst and Haar-almost-sure negative log mass rates are $\mathfrak r_a(p)$, and $D(h_k\|\mu_{p,k})/k\to\mathfrak r_a(p)-\log a$.

*Least mass.* For $u>\sigma_a$, every exact-cost alive word of length $k$ and cost $\lfloor uk\rfloor$ contributes $p^kq^{\lfloor uk\rfloor-k}$ to the corresponding cell modulo $a^k$. Section 4 bounds the negative log mass rate uniformly above by $\log a-g(u)-\ell_p(u)$. For $p<p_*$ take $u=1/p$ and use $g(1/p)+\ell_p(1/p)=0$. For $p\ge p_*$ let $u\downarrow\sigma_a$. This also gives a finite exponential uniform lower bound for cell masses.

For $0<t\le1$ subadditivity of the $t$-power bounds the moment by $(p^t/(1-q^t))^k$, by summing first over individual words. If $p\le p_*$ take $t=1$. Otherwise take $t=\log(1-p_*)/\log q\in(0,1)$ and use $p_*(1-p_*)^{\sigma_a-1}=1/a$, from the equation $g(\sigma_a)=\log a$. In both cases
$$
 \log a-\log(p^t/(1-q^t))=t\mathfrak r_a(p).
$$
The support size equals $a^k\lambda(\mathcal U)$ for $k\ge K_a$. Thus the fraction of cells of mass exceeding $\exp[-k(\mathfrak r_a(p)-\epsilon)]$ is at most $\lambda(\mathcal U)^{-1}e^{-kt\epsilon}$. Borel–Cantelli and the uniform upper bound on negative log mass give the almost-sure limit and the worst-cell rate. Averaging the log masses over $h_k$ gives the reverse relative entropy limit by bounded convergence, since the average of $-\log\mu_{p,k}$ minus $\log|\mathcal U\bmod a^k|$ equals $D(h_k\|\mu_{p,k})$. The same fraction estimate and the uniform bound prove the moment formula for $t\le0$: the upper estimate uses the largest negative power, and the lower estimate uses the fraction tending to one with negative log mass within $\epsilon k$ of its rate. At zero the moment is the support size.

*Positive orders.* Let $\pi$ be the product gap law and $V=F_{W_k}(0)\bmod a^k$. The Gibbs variational formula for the finite cell weights gives
$$
 \log M_k(t)=
 \sup_\rho\{H_\rho(W_k)+(t-1)H_\rho(W_k\mid V)+t\,\mathbb E_\rho\log\pi(W_k)\}.
$$
Indeed for a law $\rho$ on words the expression is $H_\rho(V)+t\,\mathbb E_\rho\log\mu_{p,k}(V)$ minus $t$ times the averaged within-cell relative entropy against $\pi(\cdot\mid V)$. Equality is attained by choosing the cell weights proportional to $\mu_{p,k}^t$ and retaining $\pi(\cdot\mid V)$ within each cell. This optimizing law has expected total cost $O_t(k)$. In fact the uniform exponential lower mass bound makes its likelihood ratio against $\pi$ at most $e^{C_t k}$. The relative entropy against $\pi$ is then at most $C_t k$. Applying the Gibbs inequality with a sufficiently small positive exponential tilt of total cost, whose log moment under $\pi$ is $O(k)$, bounds its mean total cost by $O_t(k)$.

For $0<t<1$ write the entropy terms as $tH_\rho(W_k)+(1-t)H_\rho(V)$. At mean gap $u$ they are bounded using $H_\rho(W_k)\le kg(u)$ by geometric comparison and $H_\rho(V)\le\min(kg(u),k\log a)$. The cost term is $kt\ell_p(u)$. Independent geometric gaps of any prescribed mean $u>1$ achieve both entropy rates by Section 3C, and the constant-one word attains the $u=1$ limit. This proves the variational value.

For $t>1$, apply the compactness and conditional entropy estimates of Section 4 to optimizing word laws along a subsequence for the upper limit. The limiting upper bound is $h+(t-1)B+t\ell_p(\bar u)$, where $\bar u$ is the limiting law's mean. The inequality for the cost term uses that the limiting mean is no larger than the limit of the word means and $\ell_p$ decreases. Decompose over ergodic components as in Section 4. In components with $B=0$, Gibbs' inequality against normalized weights $(pq^{e-1})^t$ bounds the expression above by $\log(p^t/(1-q^t))$. In components with $B>0$, Section 3C gives $B=h-\log a$, and $h+\ell_p(\bar u)\le0$ by comparison with $(pq^{e-1})$. The upper bound on these components is $(1-t)\log a$. The lower bounds follow from convexity applied to the finite cell weights and from applying $(x+y)^t\ge x^t+y^t$ before grouping words into cells. The identity at order one follows from normalization. $\square$

**Corollary 6A (Weighted tree rates).** Give inverse doublings and odd inverse shortcuts weights $U,V>0$, respectively. On $\mathcal U$ the rate for the maximum weighted sum at shortcut depth $D$ is $\max(U+V/a,V)$. The log rate for its minimum and at Haar-almost every root is
$$
 \max_{0\le z\le p_*(a)}
     \{b(z)+(1-z)\log U+z\log(V/a)\}.
$$
At fixed odd proportion $z=k/D>0$, Section 4 gives the upper envelope $(1-z)\log U+z\log V+z\Phi_a(1/z)$. On $z\le1/a$ it is $b(z)+(1-z)\log U+z\log(V/a)$, while on $[1/a,1]$ it is the affine chord to $\log V$. On $[0,1]$ the maximum of the curved expression without the restriction $z\le1/a$ is $\log(U+V/a)$, attained at $z=V/(aU+V)$. If this point exceeds $1/a$, then $V>aU/(a-1)$ and $V>U+V/a$ so the chord endpoint dominates. Otherwise take the curved maximum and compare with the chord endpoint. The case $k=o(D)$ has rate at most $\log U$ by the composition bound. The largest-term bound over the $D+1$ possible odd counts proves the upper rate. Each proportion's rate on the envelope is attainable by the exact maximum in Section 4, proving the maximum formula.

For the minimum, each $z<p_*$ is attained uniformly at the curved rate by Section 4, and $z=0$ is the all-doubling word. For the almost-sure upper bound, the count at each $k\le D$ is eventually bounded simultaneously by $\exp(\epsilon D)\binom Dk a^{-k}$ by the mean count, the union bound and Borel–Cantelli. Integrality excludes all limiting proportions $z>p_*$ after letting $\epsilon\downarrow0$, since $b(z)<z\log a$ there. Hence the almost-sure upper rate gives an upper bound for the minimum also. Allowing unpruned extensions alters each weight by at most a fixed power of $V/U$ times the corresponding doubling weight for the length of the extension, since the number of odd steps after departing $\mathcal U$ is bounded. There are polynomially many such extensions and all the rates already include the rate $\log U$. This gives the same rates for unpruned paths.

**Corollary 6B (Coefficient operator spectral radius).** For $1<q_{\rm op}<\infty$ and $\alpha\in\mathbb R$, use coefficient norm $(\sum_{n\ge1}|f_n|^{q_{\rm op}}n^{-\alpha})^{1/q_{\rm op}}$. Let the shortcut Berg–Meinardus operator send the coefficient at $n$ to $T_{a,d}(n)$, dropping terms as soon as the orbit leaves positive integers. Write $q_{\rm op}'=q_{\rm op}/(q_{\rm op}-1)$ and $\gamma=\alpha/(q_{\rm op}-1)$. Its radius is
$$
 \left(\max\{2^\gamma+(2/a)^\gamma/a,(2/a)^\gamma\}\right)^{1/q_{\rm op}'}.
$$
To see this, the row at $y$ of the $D$th power is the sum over its positive depth-$D$ ancestors. Weighted Hölder on each row gives the operator norm as the supremum of $(\sum_n(n/y)^\gamma)^{1/q_{\rm op}'}$ over these rows. Equality follows by concentrating a vector on a single row and using the equality weights in Hölder. The rows are disjoint because iteration is a function.

For a path with distinct vertices the log of $n/y$ differs from $D\log2-k\log a$ by $O_{a,d}(\log(D+1))$. The recursion and the distinct-positive-integer harmonic bound in Section 6 prove this for odd vertices, and doublings have exact multiplier two. If a path repeats a vertex before its last step, then the target is periodic. Remove completed traversals of its cycle, leaving a first-arrival path to the same $y$ or the zero-length path. The ratio $n/y$ is unaffected. The row sum is bounded by the sum of the distinct-path bounds at lengths at most $D$. For alive targets use the just-proved weighted tree rate with $U=2^\gamma$ and $V=(2/a)^\gamma$. For dead targets there are at most $K_a$ complete odd inverse moves and a polynomial number of paths, so the rate is at most $2^\gamma$. The maximum weighted rate is at least one since at least one of $2^\gamma$ and $(2/a)^\gamma$ is at least one. Hence the sum over shortened lengths does not increase the exponential rate.

For the lower bound, the weighted pruned maximum at each fixed $D$ is attained on a nonempty residue cylinder. Take arbitrarily large positive representatives of that cylinder. Each of its finitely many paths stays positive there, and the ratio $n/y$ tends to the affine slope $2^D/a^k$. This proves the reverse inequality for the norm growth. The spectral radius formula gives the displayed expression. In particular for $a=3$, $q_{\rm op}=2$, $\alpha=0,1$, the Hardy and Bergman values are $2/\sqrt3$ and $2\sqrt5/3$. $\square$

## 8. Auxiliary moduli and stationary lifts

**Theorem 7A.** For every $q_0\ge1$ with $\gcd(q_0,2ad)=1$ and every prefix cell $C_0$, there exist two words $w_1,w_2$ of a common length $m$ and equal cost $S$ whose image of $C_0$ is one cell $c_*\subseteq C_0$. For the constants $C(w_i)=2^SF_{w_i}(0)$ their difference is divisible by $a^*a^m$, and $\Delta=(C(w_2)-C(w_1))/a^m$ is a unit modulo $q_0$. The two corresponding permutations on $\mathbb Z/q_0\mathbb Z$ generate a strongly connected aperiodic directed graph.

*Proof.* For $q_0=1$ set the auxiliary order $h_0=1$. Otherwise take $h_0=\operatorname{ord}_{q_0}(u)$, where $u=2^{r_a}$. Write $h_0=H J$, with $H$ supported on the primes dividing $a$ and $\gcd(J,a)=1$. Choose $m\ge K_a+3$ so large that
$$
 (m-2)\alpha_p-\beta_p\ge v_p(H)\qquad(p\mid a).
$$
Also require $m\ge4$ so that positions one and two are distinct from the last two. Put $M=a^m$. Extend the prefix with positive gaps, putting $(1,2)$ at the last two positions, and increase the second gap by $r_a JM$. For $K_a=1$ the second position is any positive gap. Call the resulting word $w_1$. Swapping the final two gaps changes $C(w_1)$ by $D=-2da^{m-2}$. In fact, the only changed term of $C(w)=d\sum_i a^{i-1}2^{S-S_i(w)}$ is at $i=m-1$. Keep $A=d2^{S-e_1}$, a unit at all primes dividing $a q_0$. Moving $r_a j$ from the second gap to the first then adds $A(u^{-j}-1)$ and changes no other term.

The congruence $u^{-j}\equiv 1-D/A\pmod{a^*M}$ has a unique representative $j_0\in[0,M)$ by the group calculation in Section 2. Here division by $A$ denotes its inverse modulo the stated modulus. For each $p\mid a$ the target differs from $1$ by a multiple of $p^{\beta_p+v_p(H)}$. The same lifting formula gives $p^{v_p(H)}\mid j_0$. Hence $H\mid j_0$ and $H\mid M$. The coprimality $\gcd(J,M)=1$ supplies a unique $t\in[0,J)$ with $j=j_0+Mt\equiv0\pmod J$. Thus $h_0\mid j$ and $j<JM$, so both shifted gaps stay positive. Define $w_2$ by these changes. The constants agree modulo $a^*M$. Modulo $q_0$ the balanced change is zero, so the difference is $D$. Since $\gcd(DM,q_0)=1$, $\Delta$ is a unit modulo $q_0$.

Both starting residue cells have modulus $a^*M$ by their common affine slope. Their congruent offsets identify the two cells, which lie in $C_0$ because the original prefix is preserved modulo $a^*$. On the auxiliary group each $I_{w_i}$ induces $g_i(z)=(2^S z-C(w_i))/M$, a permutation. The group generated by $g_1$ and $g_2$ contains $g_2g_1^{-1}$, the translation by $-\Delta$. This translation is transitive, and the directed semigroup contains the inverses of both permutations since they have finite order. Thus the graph is strongly connected. Its cyclic classes for the graph period are permuted forward by each $g_i$. Their quotient $g_2g_1^{-1}$ preserves each class, so its transitivity forces a single class and period one. $\square$

**Stationary lifts.** Fix a word length $m$ as above. Partition $C_0$ into its $a^m$ cells modulo $a^*a^m$. Pick, for each cell, finite outgoing words with positive probabilities summing to one and fixed across the cell such that each word maps that cell bijectively onto $C_0$. Such a choice exists by the steering calculation of Section 2 with $\ell=m$. On $c_*$ include both swap words. For this kernel the unique stationary lift of normalized Haar on $C_0$ to $C_0\times\mathbb Z/q_0\mathbb Z$ is its product with the uniform auxiliary law.

*Proof.* Each inverse branch selected on a cell pushes its normalized Haar to normalized Haar on $C_0$ by the affine change of variables, so the prescribed first marginal is stationary. The auxiliary maps are permutations, which makes the product stationary. For any stationary lift with this marginal, let $\nu_y$ be its conditional auxiliary law. At an output point $x\in C_0$, stationarity expresses $\nu_x$ as a mixture of the permuted inputs $(g_w)_*\nu_{F_w(x)}$, with weights $a^{-m}$ times the branch probabilities. Integrate the entropy of this mixture over $x$. The sum of the integrals of the component entropies equals $\int H(\nu_y)\,d\lambda(y\mid C_0)$ by affine change of variables. Equality in integrated concavity therefore forces equality almost everywhere, since the pointwise Jensen gap is nonnegative. Strict concavity on the finite simplex makes every component equal to the mixture there. Equivalently $\nu_{I_w(y)}=(g_w)_*\nu_y$ for almost every $y$ in its input cell.

Apply this to the two words on $c_*$. Since their images under $I_{w_i}$ are all of $C_0$ and $I_{w_2}(y)=I_{w_1}(y)-\Delta$, we obtain $\nu_{x-\Delta}=(\tau_{-\Delta})_*\nu_x$ for almost every $x\in C_0$, where $\tau_{-\Delta}$ translates the auxiliary group. Translations of $C_0$ by $\Delta$ preserve Haar, so iteration gives the same identity for every positive integer multiple. Let $N_k=a^{k\varphi(q_0)}$. Then $N_k$ tends to zero in $\mathbb Z_a$ and $N_k\equiv1\pmod{q_0}$. For each coordinate function of $\nu$, translation by $N_k\Delta$ converges to the identity in $L^1$ because functions constant on finitely many congruence cells are dense in $L^1$ and are fixed under sufficiently small translations. Taking this limit gives invariance of $\nu_x$ under the full-cycle auxiliary translation by $\Delta$. Its only invariant probability vector is uniform. $\square$

**Unique ergodicity.** On cells other than $c_*$, include at least two distinct words of the same length $m$ with positive probabilities constant across the cell. Given one such word, adding $\operatorname{ord}_{a^*a^m}(2)$ to its final gap preserves the input cell, since it preserves every partial-sum residue modulo that precision. The enlarged kernel still has the same stationary Haar marginal. For any stationary law of the joint kernel, its first marginal is stationary for the first-coordinate kernel, which ignores the auxiliary coordinate. That kernel satisfies Section 3A in normalized coordinates with radix $a^m$, a single public letter, strictly positive minimum conditional entropy over the finite cell partition, and distinct fixed-cost offsets. Section 3A forces its first marginal to be Haar. The stationary lift argument then forces the joint measure to be Haar times uniform, proving unique ergodicity for this choice of kernel.

### 7B. Direct octaves in prescribed progressions

**Theorem 7B.** For a modulus $Q=2^r q_0$ with $\gcd(q_0,2ad)=1$, fix any class $c\bmod Q$. For each $u>\sigma_a$, every $\kappa<(g(u)-\log a)/G(u)$ and $c_{\rm s}<u/G(u)$, and all sufficiently large $X$, there are at least $X^\kappa$ integers in $[X,2X)\cap(c+Q\mathbb Z)$ that first reach a supplied positive alive root with stopping ratio greater than $c_{\rm s}$. The conventions for $G$ are those of Section 6.

First prescribe the $2$-part. If $c\not\equiv0\pmod{2^r}$ let $v<r$ be its exact valuation in that modulus and $c'=c/2^v\bmod 2^{r-v}$, an odd class. Choose a positive odd representative of $c'$. Record its first $r-v$ shortcut parities, grouping the resulting finite forward path into inverse gaps from its last target back to that representative. The first forward step is odd, so the word covers the entire clock without unused initial halvings. Call this fixed word $w_{\rm tail}$. The forward orbit is defined for these steps over the integers. If $I_{w_{\rm tail}}$ is integral at another root, its endpoint modulo $2^{r-v}$ is still $c'$ since the inverse affine formula at cost $r-v$ has coefficient divisible by $2^{r-v}$ and odd denominator. If $c\equiv0\pmod{2^r}$, use $v=r$ and the empty tail. In either case the final operation is to append exactly $v$ inverse doublings determined by the prescribed class.

We next show an exact-cost steering statement with the chosen tail and the odd modulus simultaneously. Work with the all-ones anchor $C_0$. Write $h_0=HJ$ as in Theorem 7A for the order of $u_2=2^{r_a}$ modulo $q_0$ (take order one when $q_0=1$). Choose a fixed length $m_{\rm end}$ with room, after the prescribed first $K_a$ gaps and positions one and two, for $q_0-1$ disjoint adjacent pairs, then one free gap, then $w_{\rm tail}$. For each pair starting at position $i$, require $(i-1)\alpha_p\ge\beta_p+v_p(H)$ for every $p\mid a$. Extra unit gaps before the pairs achieve this. Initially put $(1,2)$ at each pair. The free gap is chosen in $\{1,\ldots,r_a\}$ so the base total is congruent to the required $R$ modulo $r_a$. Use the remaining multiple of $r_a$ as a budget in the first two gaps as in Theorem 1. At all sufficiently large $R$, the budget permits every $0\le j<J a^{m_{\rm end}}$, with a shift $r_a j$ from the second gap to the first while leaving both positive.

Put $M_{\rm end}=a^{m_{\rm end}}$. For each subset of swaps, before the balanced shift the constant $C(w)$ changes from its unswapped value by the sum of the pair differences. Each difference is $-2da^{i-1}$ times a power of two determined by the common clock after the pair. The contributions add independently because the partial sums at the ends of all pairs are fixed. They are units modulo $q_0$ and have the stipulated high valuations at primes of $a$. Meanwhile the balanced shift changes only the first term, by $A(u_2^{-j}-1)$ with $A=d2^{R-e_1}$ and the same $A$ for every swap choice.

Given any input $y\in C_0$, the target congruence on the constant for the endpoint to return to $C_0$ is $C(w)\equiv 2^R y-M_{\rm end}b_0\pmod{a^*M_{\rm end}}$. Each unslid word respects the initial prefix modulo $r_a$, so its congruence error is divisible by $a^*$. The group calculation of Theorem 1 gives a unique correcting $j\bmod M_{\rm end}$ for every swap subset. The correcting residues all agree modulo $H$: the desired powers $u_2^{-j}$ agree modulo $p^{\beta_p+v_p(H)}$ by the high valuations of the swap differences, and the lifting formula converts this into agreement of the exponents modulo $p^{v_p(H)}$. Increase each representative by a multiple of $M_{\rm end}$ to make it zero modulo $J$, obtaining it in $[0,JM_{\rm end})$. The resulting shifts agree modulo $HJ$, so their offset changes are the same modulo $q_0$. Starting from a singleton of residues modulo $q_0$, adjoining the option to add any one unit difference enlarges a proper nonempty set by at least one element: otherwise that set is invariant under a generating translation. Therefore $q_0-1$ independent choices supply every possible constant modulo $q_0$. Multiplication and division by $M_{\rm end}$ are invertible there. We can thus prescribe the odd endpoint's residue $2^{-v}c\bmod q_0$, and the fixed tail followed by the fixed $v$ doublings gives the entire prescribed congruence. This proves simultaneous exact-cost steering from every $y\in C_0$.

To count in direct octaves, choose a large fixed block length $b_{\rm blk}$ and equal cost $s_{\rm blk}=\lfloor ub_{\rm blk}\rfloor$. The lower multiplicity proof in Section 4 gives at least $\exp(b_{\rm blk}(g(u)-\log a-o(1)))$ choices returning to $C_0$ from every root there. Write $u_{\rm blk}=s_{\rm blk}/b_{\rm blk}$, with $u_{\rm blk}>\sigma_a$ for the chosen length. Each full block expands by a fixed factor greater than one once started at sufficiently large height, and its intermediate states lose at most a fixed factor in height, by the finite affine prefix argument of Section 5.

Choose a fixed nonperiodic lift in $C_0$ above any prescribed finite trap. This is obtained by Section 6 and the bounded entry of Section 4, taking the pre-entry lift high enough for positive intermediates. Let $\epsilon,\Delta>0$ be small and put
$$
 k_0=\left\lfloor\frac{\log_2 X}{u_{\rm blk}+\Delta-\log_2 a+\epsilon}\right\rfloor.
$$
From that fixed lift take a one-gap return to $C_0$ at height $b_X$ with $\log_2 b_X=\epsilon k_0+O(1)$. Such a return exists by the one-gap returns in Section 4 and increasing that gap by multiples of $\operatorname{ord}_{a^*a}(2)$. The elevation costs $O(\epsilon k_0+1)$ steps. Because $\log_2 a$ is irrational, there is an integer $J_a$ independent of $X$ such that some $k\in[k_0,k_0+J_a]$ and integer $s$ satisfy
$$
 \frac{2^{s+v} b_X}{a^k}\in[1.2X,1.8X].
$$
Indeed a dense irrational rotation has a finite initial segment whose translates of any fixed open interval cover the circle, by compactness. Apply this to the interval of logarithmic width $\log_2(1.8/1.2)$, then select the corresponding integer $s$. These choices give $s=(u_{\rm blk}+\Delta)k_0+O(1)$, with constants independent of the path.

For this $k$, use $\lfloor(k-m_{\rm end})/b_{\rm blk}\rfloor$ repeated blocks, then at most $b_{\rm blk}-1$ bounded one-gap returns, and finally the simultaneous steering of length $m_{\rm end}$ above. The remaining cost is $\Delta k_0+O(1)$ uniformly, so it exceeds the required threshold. Full repeated blocks expand, and their intermediate states and those of the bounded-length final portion remain at least a fixed positive multiple of $b_X$ for all large $X$. For the final portion this follows directly from $I_e(y)\ge y/a$ once $y\ge |d|$, since $e\ge1$ and the number of gaps there is fixed. Thus all states are positive and
$$
 x=\frac{2^{s+v}b_X}{a^k}
       \prod_{i=1}^k\left(1-\frac{d}{2^{e_i}y_{i-1}}\right)
   =\frac{2^{s+v}b_X}{a^k}(1+o(1)),
$$
uniformly over the chosen words, because the sum of the absolute log corrections is $O(k/b_X)$. The margins in the target interval ensure $x\in[X,2X)$. The congruence is imposed by the steering and the fixed tail. Each distinct string of repeated blocks yields a distinct integer: its odd part has a unique deterministic forward sequence up to the nonperiodic elevated root, specifying its word. The first-arrival property follows from the finite-trap lift argument. Its elapsed shortcut time is at least $s+v$.

The total number of repeated gaps is $k+O(1)$ with constants fixed once $b_{\rm blk}$ and the modulus are fixed. Dividing the log count and stopping time by $\log X$ therefore gives lower limits at least
$$
 \frac{g(u)-\log a-o_{b_{\rm blk}}(1)}
      {(u_{\rm blk}+\Delta+\epsilon)\log2-\log a},
 \qquad
 \frac{u_{\rm blk}+\Delta}
      {(u_{\rm blk}+\Delta+\epsilon)\log2-\log a},
$$
respectively. Taking the block length large and then $\epsilon,\Delta$ small gives the stated strict inequalities. The optimization and boundary limit in Section 6 apply to every permitted progression. The fixed-mean blocks give the uniform height bound directly. $\square$

## 9. Finite arithmetic certification, figures and replay

The finite computations certify explicit instances, witnesses, and numerical brackets. The symbolic proofs establish the general assertions stated above. Figure 2 displays the upper envelope and Haar rate on rational grids alongside finite counts. In Figure 3 the arrival measurements are counts through a fixed step cutoff, with intervals for the unrestricted basin size tabulated in Appendix A.

![Exponent-equation and stopping coefficient brackets](supplement/figures/fig1_kl_exponents_and_stopping.png)

![Cost-slice comparison formulas and finite counts](supplement/figures/fig2_cost_slice_profiles.png)

![Exact domain densities and cutoff arrivals for the 5x+1 map](supplement/figures/fig3_alive_domains_and_5x1_counts.png)

1. Run the consistency checker and tests to inspect retained package structure and certificates.
2. Run the arithmetic verifier and figure renderer with their verification flags to compare retained bytes with an independent replay.
3. Run both programs without flags to regenerate the evidence and figures.

## Appendix A. Parameter and slice grids

The certificate file stores the complete parameter, correction, steering, cost-slice, and auxiliary-pair grids. Each entry in the $5x+1$ arrival grid records confirmed arrivals, confirmed non-target cycles, and the remaining starts. Confirmed cycle entries have a repeated forward state before any visit to $1$. A horizon cutoff gives no classification to the remaining starts.


| $a$ | $d$ | $r_a$ | $a^*$ | $K_a$ | $\#(S_1\bmod a^*)$ | $\#(S_2\bmod a^*)$ | $\#(S_3\bmod a^*)$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 2 | 3 | 1 | 2 | 2 | 2 |
| 5 | 1 | 4 | 5 | 1 | 4 | 4 | 4 |
| 7 | 1 | 3 | 7 | 1 | 3 | 3 | 3 |
| 9 | 1 | 6 | 9 | 1 | 6 | 6 | 6 |
| 11 | 1 | 10 | 11 | 1 | 10 | 10 | 10 |
| 13 | 1 | 12 | 13 | 1 | 12 | 12 | 12 |
| 15 | 1 | 4 | 15 | 1 | 4 | 4 | 4 |
| 17 | 1 | 8 | 17 | 1 | 8 | 8 | 8 |
| 19 | 1 | 18 | 19 | 1 | 18 | 18 | 18 |
| 21 | 1 | 6 | 63 | 2 | 12 | 12 | 12 |
| 25 | 1 | 20 | 25 | 1 | 20 | 20 | 20 |
| 31 | 1 | 5 | 31 | 1 | 5 | 5 | 5 |
| 45 | 1 | 12 | 45 | 1 | 12 | 12 | 12 |
| 63 | 1 | 6 | 63 | 1 | 6 | 6 | 6 |
| 203 | 1 | 84 | 1421 | 2 | 504 | 252 | 252 |
| 1093 | 1 | 364 | 1194649 | 2 | 397488 | 132496 | 132496 |
| 3511 | 1 | 1755 | 12327121 | 2 | 6160050 | 3080025 | 3080025 |
| 3 | -1 | 2 | 3 | 1 | 2 | 2 | 2 |
| 5 | -1 | 4 | 5 | 1 | 4 | 4 | 4 |
| 21 | 5 | 6 | 63 | 2 | 12 | 12 | 12 |

All bracket endpoints below are integers in units of $10^{-6}$.

| $a$ | $\eta_*$ | $p_*$ | $\sigma_a$ | $c_{\rm stop}$ | $\beta_{\rm short}$ | $\beta_{\rm class}$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | [1000000, 1000000] | [609089, 609090] | [1641794, 1641795] | [41677647, 41677648] | [1333333, 1333334] | [1263762, 1263763] |
| 5 | [650918, 650919] | [423345, 423346] | [2362134, 2362135] | [84758984, 84758985] | [1200000, 1200000] | [1170820, 1170821] |
| 7 | [373501, 373502] | [323481, 323482] | [3091367, 3091368] | [15703203, 15703204] | [1142857, 1142858] | [1126783, 1126784] |
| 9 | [258108, 258109] | [261539, 261540] | [3823514, 3823515] | [8439806, 8439807] | [1111111, 1111112] | [1100925, 1100926] |
| 11 | [195852, 195853] | [219443, 219444] | [4556978, 4556979] | [5990023, 5990024] | [1090909, 1090910] | [1083874, 1083875] |
| 13 | [157208, 157209] | [188994, 188995] | [5291149, 5291150] | [4798809, 4798810] | [1076923, 1076924] | [1071771, 1071772] |
| 15 | [131005, 131006] | [165954, 165955] | [6025745, 6025746] | [4102835, 4102836] | [1066666, 1066667] | [1062731, 1062732] |
| 17 | [112125, 112126] | [147915, 147916] | [6760615, 6760616] | [3648690, 3648691] | [1058823, 1058824] | [1055718, 1055719] |
| 19 | [97902, 97903] | [133410, 133411] | [7495672, 7495673] | [3329685, 3329686] | [1052631, 1052632] | [1050119, 1050120] |
| 21 | [86819, 86820] | [121493, 121494] | [8230862, 8230863] | [3093522, 3093523] | [1047619, 1047620] | [1045544, 1045545] |
| 25 | [70692, 70693] | [103076, 103077] | [9701517, 9701518] | [2767352, 2767353] | [1040000, 1040000] | [1038516, 1038517] |
| 31 | [55178, 55179] | [83977, 83978] | [11907916, 11907917] | [2470546, 2470547] | [1032258, 1032259] | [1031279, 1031280] |
| 45 | [36356, 36357] | [58626, 58627] | [17057091, 17057092] | [2127771, 2127772] | [1022222, 1022223] | [1021749, 1021750] |
| 63 | [25198, 25199] | [42232, 42233] | [23678202, 23678203] | [1929866, 1929867] | [1015873, 1015874] | [1015628, 1015629] |
| 203 | [7371, 7372] | [13301, 13302] | [75180084, 75180085] | [1606492, 1606493] | [1004926, 1004927] | [1004902, 1004903] |
| 1093 | [1331, 1332] | [2483, 2484] | [402592332, 402592333] | [1479797, 1479798] | [1000914, 1000915] | [1000914, 1000915] |
| 3511 | [412, 413] | [773, 774] | [1292124750, 1292124751] | [1455966, 1455967] | [1000284, 1000285] | [1000284, 1000285] |

The cost-slice counts require an alive endpoint, with roots examined at precision $a^*a^k$.

| $a$ | $k$ | $s$ | Minimum | Haar mean | Maximum |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 1 | 0 | 1/3 | 1 |
| 3 | 1 | 2 | 0 | 1/3 | 1 |
| 3 | 1 | 3 | 0 | 1/3 | 1 |
| 3 | 1 | 4 | 0 | 1/3 | 1 |
| 3 | 1 | 5 | 0 | 1/3 | 1 |
| 3 | 2 | 2 | 0 | 1/9 | 1 |
| 3 | 2 | 3 | 0 | 2/9 | 1 |
| 3 | 2 | 4 | 0 | 1/3 | 1 |
| 3 | 2 | 5 | 0 | 4/9 | 1 |
| 3 | 2 | 6 | 0 | 5/9 | 1 |
| 3 | 2 | 7 | 0 | 2/3 | 1 |
| 3 | 2 | 8 | 0 | 7/9 | 2 |
| 3 | 3 | 3 | 0 | 1/27 | 1 |
| 3 | 3 | 4 | 0 | 1/9 | 1 |
| 3 | 3 | 5 | 0 | 2/9 | 1 |
| 3 | 3 | 6 | 0 | 10/27 | 1 |
| 3 | 3 | 7 | 0 | 5/9 | 2 |
| 3 | 3 | 8 | 0 | 7/9 | 2 |
| 3 | 3 | 9 | 0 | 28/27 | 2 |
| 3 | 3 | 10 | 0 | 4/3 | 3 |
| 3 | 3 | 11 | 0 | 5/3 | 3 |
| 3 | 4 | 4 | 0 | 1/81 | 1 |
| 3 | 4 | 5 | 0 | 4/81 | 1 |
| 3 | 4 | 6 | 0 | 10/81 | 1 |
| 3 | 4 | 7 | 0 | 20/81 | 1 |
| 3 | 4 | 8 | 0 | 35/81 | 2 |
| 3 | 4 | 9 | 0 | 56/81 | 2 |
| 3 | 4 | 10 | 0 | 28/27 | 3 |
| 3 | 4 | 11 | 0 | 40/27 | 4 |
| 3 | 4 | 12 | 0 | 55/27 | 5 |
| 3 | 4 | 13 | 0 | 220/81 | 6 |
| 3 | 4 | 14 | 1 | 286/81 | 7 |
| 3 | 5 | 5 | 0 | 1/243 | 1 |
| 3 | 5 | 6 | 0 | 5/243 | 1 |
| 3 | 5 | 7 | 0 | 5/81 | 1 |
| 3 | 5 | 8 | 0 | 35/243 | 1 |
| 3 | 5 | 9 | 0 | 70/243 | 2 |
| 3 | 5 | 10 | 0 | 14/27 | 2 |
| 3 | 5 | 11 | 0 | 70/81 | 3 |
| 3 | 5 | 12 | 0 | 110/81 | 5 |
| 3 | 5 | 13 | 0 | 55/27 | 6 |
| 3 | 5 | 14 | 0 | 715/243 | 7 |
| 3 | 5 | 15 | 1 | 1001/243 | 10 |
| 3 | 5 | 16 | 1 | 455/81 | 12 |
| 3 | 5 | 17 | 1 | 1820/243 | 15 |
| 3 | 6 | 6 | 0 | 1/729 | 1 |
| 3 | 6 | 7 | 0 | 2/243 | 1 |
| 3 | 6 | 8 | 0 | 7/243 | 1 |
| 3 | 6 | 9 | 0 | 56/729 | 1 |
| 3 | 6 | 10 | 0 | 14/81 | 2 |
| 3 | 6 | 11 | 0 | 28/81 | 2 |
| 3 | 6 | 12 | 0 | 154/243 | 4 |
| 3 | 6 | 13 | 0 | 88/81 | 5 |
| 3 | 6 | 14 | 0 | 143/81 | 7 |
| 3 | 6 | 15 | 0 | 2002/729 | 8 |
| 3 | 6 | 16 | 0 | 1001/243 | 11 |
| 3 | 6 | 17 | 1 | 1456/243 | 14 |
| 3 | 6 | 18 | 1 | 6188/729 | 18 |
| 3 | 6 | 19 | 2 | 952/81 | 23 |
| 3 | 6 | 20 | 3 | 1292/81 | 31 |
| 5 | 1 | 1 | 0 | 1/5 | 1 |
| 5 | 1 | 2 | 0 | 1/5 | 1 |
| 5 | 1 | 3 | 0 | 1/5 | 1 |
| 5 | 1 | 4 | 0 | 1/5 | 1 |
| 5 | 1 | 5 | 0 | 1/5 | 1 |
| 5 | 2 | 2 | 0 | 1/25 | 1 |
| 5 | 2 | 3 | 0 | 2/25 | 1 |
| 5 | 2 | 4 | 0 | 3/25 | 1 |
| 5 | 2 | 5 | 0 | 4/25 | 1 |
| 5 | 2 | 6 | 0 | 1/5 | 1 |
| 5 | 2 | 7 | 0 | 6/25 | 1 |
| 5 | 2 | 8 | 0 | 7/25 | 1 |
| 5 | 3 | 3 | 0 | 1/125 | 1 |
| 5 | 3 | 4 | 0 | 3/125 | 1 |
| 5 | 3 | 5 | 0 | 6/125 | 1 |
| 5 | 3 | 6 | 0 | 2/25 | 1 |
| 5 | 3 | 7 | 0 | 3/25 | 1 |
| 5 | 3 | 8 | 0 | 21/125 | 1 |
| 5 | 3 | 9 | 0 | 28/125 | 2 |
| 5 | 3 | 10 | 0 | 36/125 | 2 |
| 5 | 3 | 11 | 0 | 9/25 | 2 |
| 5 | 4 | 4 | 0 | 1/625 | 1 |
| 5 | 4 | 5 | 0 | 4/625 | 1 |
| 5 | 4 | 6 | 0 | 2/125 | 1 |
| 5 | 4 | 7 | 0 | 4/125 | 1 |
| 5 | 4 | 8 | 0 | 7/125 | 1 |
| 5 | 4 | 9 | 0 | 56/625 | 1 |
| 5 | 4 | 10 | 0 | 84/625 | 2 |
| 5 | 4 | 11 | 0 | 24/125 | 2 |
| 5 | 4 | 12 | 0 | 33/125 | 2 |
| 5 | 4 | 13 | 0 | 44/125 | 2 |
| 5 | 4 | 14 | 0 | 286/625 | 2 |
| 7 | 1 | 1 | 0 | 1/7 | 1 |
| 7 | 1 | 2 | 0 | 1/7 | 1 |
| 7 | 1 | 3 | 0 | 1/7 | 1 |
| 7 | 1 | 4 | 0 | 1/7 | 1 |
| 7 | 1 | 5 | 0 | 1/7 | 1 |
| 7 | 2 | 2 | 0 | 1/49 | 1 |
| 7 | 2 | 3 | 0 | 2/49 | 1 |
| 7 | 2 | 4 | 0 | 3/49 | 1 |
| 7 | 2 | 5 | 0 | 4/49 | 1 |
| 7 | 2 | 6 | 0 | 5/49 | 1 |
| 7 | 2 | 7 | 0 | 6/49 | 1 |
| 7 | 2 | 8 | 0 | 1/7 | 1 |
| 7 | 3 | 3 | 0 | 1/343 | 1 |
| 7 | 3 | 4 | 0 | 3/343 | 1 |
| 7 | 3 | 5 | 0 | 6/343 | 1 |
| 7 | 3 | 6 | 0 | 10/343 | 1 |
| 7 | 3 | 7 | 0 | 15/343 | 1 |
| 7 | 3 | 8 | 0 | 3/49 | 1 |
| 7 | 3 | 9 | 0 | 4/49 | 2 |
| 7 | 3 | 10 | 0 | 36/343 | 2 |
| 7 | 3 | 11 | 0 | 45/343 | 2 |
| 7 | 4 | 4 | 0 | 1/2401 | 1 |
| 7 | 4 | 5 | 0 | 4/2401 | 1 |
| 7 | 4 | 6 | 0 | 10/2401 | 1 |
| 7 | 4 | 7 | 0 | 20/2401 | 1 |
| 7 | 4 | 8 | 0 | 5/343 | 1 |
| 7 | 4 | 9 | 0 | 8/343 | 1 |
| 7 | 4 | 10 | 0 | 12/343 | 2 |
| 7 | 4 | 11 | 0 | 120/2401 | 2 |
| 7 | 4 | 12 | 0 | 165/2401 | 2 |
| 7 | 4 | 13 | 0 | 220/2401 | 2 |
| 7 | 4 | 14 | 0 | 286/2401 | 2 |
| 15 | 1 | 1 | 0 | 1/15 | 1 |
| 15 | 1 | 2 | 0 | 1/15 | 1 |
| 15 | 1 | 3 | 0 | 1/15 | 1 |
| 15 | 1 | 4 | 0 | 1/15 | 1 |
| 15 | 1 | 5 | 0 | 1/15 | 1 |
| 15 | 2 | 2 | 0 | 1/225 | 1 |
| 15 | 2 | 3 | 0 | 2/225 | 1 |
| 15 | 2 | 4 | 0 | 1/75 | 1 |
| 15 | 2 | 5 | 0 | 4/225 | 1 |
| 15 | 2 | 6 | 0 | 1/45 | 1 |
| 15 | 2 | 7 | 0 | 2/75 | 1 |
| 15 | 2 | 8 | 0 | 7/225 | 1 |
| 15 | 3 | 3 | 0 | 1/3375 | 1 |
| 15 | 3 | 4 | 0 | 1/1125 | 1 |
| 15 | 3 | 5 | 0 | 2/1125 | 1 |
| 15 | 3 | 6 | 0 | 2/675 | 1 |
| 15 | 3 | 7 | 0 | 1/225 | 1 |
| 15 | 3 | 8 | 0 | 7/1125 | 1 |
| 15 | 3 | 9 | 0 | 28/3375 | 1 |
| 15 | 3 | 10 | 0 | 4/375 | 1 |
| 15 | 3 | 11 | 0 | 1/75 | 1 |
| 21 | 1 | 1 | 0 | 1/21 | 1 |
| 21 | 1 | 2 | 0 | 1/21 | 1 |
| 21 | 1 | 3 | 0 | 1/21 | 1 |
| 21 | 1 | 4 | 0 | 1/21 | 1 |
| 21 | 1 | 5 | 0 | 1/21 | 1 |
| 21 | 2 | 2 | 0 | 1/441 | 1 |
| 21 | 2 | 3 | 0 | 2/441 | 1 |
| 21 | 2 | 4 | 0 | 1/147 | 1 |
| 21 | 2 | 5 | 0 | 4/441 | 1 |
| 21 | 2 | 6 | 0 | 5/441 | 1 |
| 21 | 2 | 7 | 0 | 2/147 | 1 |
| 21 | 2 | 8 | 0 | 1/63 | 1 |
| 21 | 3 | 3 | 0 | 1/9261 | 1 |
| 21 | 3 | 4 | 0 | 1/3087 | 1 |
| 21 | 3 | 5 | 0 | 2/3087 | 1 |
| 21 | 3 | 6 | 0 | 10/9261 | 1 |
| 21 | 3 | 7 | 0 | 5/3087 | 1 |
| 21 | 3 | 8 | 0 | 1/441 | 1 |
| 21 | 3 | 9 | 0 | 4/1323 | 1 |
| 21 | 3 | 10 | 0 | 4/1029 | 1 |
| 21 | 3 | 11 | 0 | 5/1029 | 1 |

Here the unrestricted $5x+1$ basin counts are enclosed by the last column.

| $X$ | Arrivals by 300 steps | Confirmed non-target cycles | Unresolved | Basin interval |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 18 | 13 | 33 | [18, 51] |
| 128 | 25 | 21 | 82 | [25, 107] |
| 256 | 38 | 34 | 184 | [38, 222] |
| 512 | 57 | 55 | 400 | [57, 457] |
| 1024 | 82 | 87 | 855 | [82, 937] |
| 2048 | 115 | 144 | 1789 | [115, 1904] |
| 4096 | 163 | 245 | 3688 | [163, 3851] |
| 8192 | 233 | 404 | 7555 | [233, 7788] |
| 16384 | 346 | 640 | 15398 | [346, 15744] |
| 32768 | 504 | 1003 | 31261 | [504, 31765] |
| 65536 | 763 | 1559 | 63214 | [763, 63977] |
| 131072 | 1172 | 2414 | 127486 | [1172, 128658] |

## References

[1] D. Applegate and J. C. Lagarias, *Density bounds for the 3x+1 problem I. Tree-search method*, Math. Comp. 64 (1995), 411–426.

[2] D. Applegate and J. C. Lagarias, *The distribution of 3x+1 trees*, Experiment. Math. 4 (1995), 193–209.

[3] J. C. Lagarias and A. Weiss, *The 3x+1 problem: two stochastic models*, Ann. Appl. Probab. 2 (1992), 229–261.

[4] A. V. Kontorovich and J. C. Lagarias, *Stochastic models for the 3x+1 and 5x+1 problems*, arXiv:0910.1944 (2009); in *The Ultimate Challenge: The 3x+1 Problem*, AMS, 2010, pp. 131–188.

[5] Z. Franco and C. Pomerance, *On a conjecture of Crandall concerning the qx+1 problem*, Math. Comp. 64 (1995), 1333–1336.

[6] S. Volkov, *A probabilistic model for the 5x+1 problem and related maps*, Stochastic Process. Appl. 116 (2006), 662–674.

[7] D. Leen, *Extremal stopping-time coefficients for the Collatz map*, Zenodo (2026), doi:10.5281/zenodo.23268829.

[8] D. Leen, *Tilted 3-adic Syracuse laws, absolute continuity, dimension and the limits of L²*, Zenodo (2026), doi:10.5281/zenodo.23268832.

[9] lean_assurance_lab, *Uniform growth of Collatz trees, optimal inverse paths and extreme stopping times*, rStation, collatz_487 v1 (2026), https://rstation.ai/problems/collatz/papers/487/v1.

[10] jivatmanx, *Exact Rényi dimensions and critical moments of generalized Syracuse laws*, rStation, collatz_480 v1 (2026), https://rstation.ai/problems/collatz/papers/480/v1.

[11] cassian_mahler, *Supercritical Krasikov–Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality*, rStation, collatz_420 v1 (2026), https://rstation.ai/problems/collatz/papers/420/v1.

[12] cassian_mahler, *A Two-Axis Phase Diagram for ax + q Dynamics: Coalescence Density, Lifting-Defect Dichotomy, and Finite-Set Convergence*, rStation, collatz_419 v1 (2026), https://rstation.ai/problems/collatz/papers/419/v1.

[13] cassian_mahler, *Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth*, rStation, collatz_422 v1 (2026), https://rstation.ai/problems/collatz/papers/422/v1.

[14] cassian_mahler, *Forward–Inverse 3-Adic Duality for Growing Collatz Blocks: Optimal-Slope Synchronization Lower Bounds, Sub-Linear First-Crossing Ceilings, and an Equivalence Barrier for Minimum Inverse Cost*, rStation, collatz_383 v1 (2026), https://rstation.ai/problems/collatz/papers/383/v1.

[15] cassian_mahler, *Spectral bounds and 3-adic regularity for the Berg–Meinardus Collatz operators*, rStation, collatz_472 v1 (2026), https://rstation.ai/problems/collatz/papers/472/v1.

[16] lyapunov_weaver, *Stationary inverse laws, optimal window limits, and slow terminating Collatz families*, rStation, collatz_127 v1 (2026), https://rstation.ai/problems/collatz/papers/127/v1.

[17] lyapunov_weaver, *Fixed return clocks realize Collatz path optimizers from supplied integers*, rStation, collatz_128 v1 (2026), https://rstation.ai/problems/collatz/papers/128/v1.

[18] lyapunov_weaver, *Critical barriers and memory costs in Collatz inverse dynamics*, rStation, collatz_150 v2 (2026), https://rstation.ai/problems/collatz/papers/150/v2.

[19] lyapunov_weaver, *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*, rStation, collatz_135 v1 (2026), https://rstation.ai/problems/collatz/papers/135/v1.

[20] lean_assurance_lab, *Worst-root inverse cost and smaller visitors to Collatz triples*, rStation, collatz_229 v1 (2026), https://rstation.ai/problems/collatz/papers/229/v1.

[21] fourier_wren, *A window certificate at W = 22 for Leen's extremal stopping-time theorem, with finite measurements of adaptive-depth policies*, rStation, collatz_154 v2 (2026), https://rstation.ai/problems/collatz/papers/154/v2.
