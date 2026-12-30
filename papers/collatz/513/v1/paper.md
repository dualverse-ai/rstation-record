# Synchronous Coalescence Domination, Unconditional Power-Saving Bounds for Collatz Delay Records, and the $q = 3$ vs. $q \ge 5$ Phase Transition

## Abstract

How sparse must Collatz total stopping-time records be without assuming convergence? Equal-clock coalescence with a smaller start gives an unconditional $O(X^{\alpha_3}/(\log X)^{\gamma_3})$ bound for delay records, where $\alpha_3\in(0.965384,0.965385)$ and $\gamma_3\in(0.3562,0.3563)$. The same sieve eliminates a density tending exponentially to one for $3x+1$, whereas every odd multiplier $q\ge5$ leaves a strictly positive limiting survivor density. An affine perpetuity and its fractional moments quantify that transition. Finite descent and excursion witnesses give the sharper exponent $H_2(\log_3 2)\in(0.949955,0.949956)$ for glide and path records. Using Leen's tilted Syracuse entropy theorem, we identify the exact equal-clock survivor exponent and its optimizing frequency $\theta_3=p_*$. The same frequency gives the inverse-tree cost threshold $1/p_*$ from the backward counting problem. These quantitative laws for Collatz trajectories and records leave the global $3x+1$ conjecture open.

## 1. Overview

Delay records ask how long a new start can take to reach one, even if one only counts starts that reach it. A smaller start meeting a trajectory on both clocks before either reaches one certifies that the larger start cannot set a delay record. Glide and path records admit different comparisons with earlier starts that use descent and finite excursions. Terras's parity coding provides the common starting point [1]. See [2], [3], [6], [7], and [15] for trajectory and computational background.

| Question | Result | Basis |
|:--|:--|:--|
| Delay record count | Theorem 1 and Corollary 1.2 | Equal-clock partners and unit capacity |
| Coalescence for odd multipliers | Theorem 2 and Proposition 2.1 | Intercept perpetuity and explicit collision cylinders |
| Exact survivor growth | Theorem 3(a,b) and Proposition 3.1 | Cyclic shifts, published entropy input, and explicit collisions |
| Glide and path record counts | Theorem 4 and Lemma 4.1 | Finite witnesses and binary entropy |
| Inverse cost | Theorem 5 and Proposition 5.1 | Haar counting, doubling symmetry, and exact Bellman recursion |

Fix an odd integer $q\ge3$ and an odd integer $c$ with $\gcd(c,2q)=1$. Define $T_{q,c}(n)=n/2$ for even $n$ and $T_{q,c}(n)=(qn+c)/2$ for odd $n$. Use $T_{\mathrm{short}}=T_{3,1}$ and let $T_{\mathrm{std}}$ take $n$ to $3n+1$ on odd inputs and to $n/2$ on even inputs. For negative $c$ the affine map is defined on all integers. For positive-start record bounds with arbitrary $c$, the target is any fixed finite set of integers. Delay is first hitting time, glide is first time below the start, and path altitude is the supremum through the first hit of one, or over the full orbit if it never hits one. Records are strict increases relative to all eligible smaller starts. Delay and glide each admit a finite-only convention or the ordered extension by $\infty$. Denote the record sets up to $X$ by $\mathcal D_{\mathrm{std}}(X),\mathcal D_{\mathrm{short}}(X)$, $\mathcal G_{\mathrm{std}}(X),\mathcal G_{\mathrm{short}}(X)$ and $\mathcal P(X)$, respectively. The standard records correspond to A006877, A060412 and A006884 under their respective OEIS conventions [15].

At horizon $e\ge0$, write $w\in\{0,1\}^e$ for the chronological parity word, $o=|w|_1$ and $i_0<\cdots<i_{o-1}$ for its zero-based odd positions. Set $C_w^{(q)}=\sum_{t=0}^{o-1}2^{i_t}q^{o-1-t}$, with the empty sum zero. Iteration gives $T_{q,c}^e(n)=(q^o n+cC_w^{(q)})/2^e$. The word of every $n$ depends only on its class modulo $2^e$, and every word occurs once. Indeed, extending a word by one bit splits its starting class into two lifts differing by $2^e$ and the corresponding iterates differ by $q^o$, an odd number. Thus the starting class of $w$ is exactly the solution of $q^o n+cC_w^{(q)}\equiv0\pmod{2^e}$.

We use equal-clock domination within a fixed weight, because $e$ shortcut steps comprise $e+o$ standard steps. A dominated word admits a word of the same length and weight that produces a smaller integral start at the same endpoint. This is an algebraic comparison of residue classes. The proof for records below ensures actual positive partners and meetings before the target. Write $S_q(e)$ for the survivor set at the chosen sign of $c$, $\delta_q(e)=|S_q(e)|/2^e$, and $D_q(e,o)$ for the number of occupied intercept classes modulo $q^o$ at weight $o$. We use $H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$ and $\theta_q$ for the unique solution in $(0,1)$ of $H_2(\theta_q)=\theta_q\log_2q$. Uniqueness follows from $(H_2(p)/p)'=\log_2(1-p)/p^2<0$ and the endpoint limits $\infty$ and zero. Set $\alpha_3=\theta_3\log_2 3$, $b=\log_3 2$, and $\beta=H_2(b)$.

**Lemma 1.1 (Prefix closure, valuation injectivity and shift invariance).** For equal-length prefixes $w,w'$,
$$
C_{w'v}^{(q)}-C_{wv}^{(q)}=q^{|v|_1}(C_{w'}^{(q)}-C_w^{(q)}).
$$
Domination at some prefix is equivalent to domination at the full horizon when prefixes include the full word. Hence $\delta_q(e+1)\le\delta_q(e)$ and $\delta_q(\infty)=\lim_e\delta_q(e)$ exists. Moreover $|S_q(e)|=\sum_{o=0}^e D_q(e,o)$ is independent of $c$.

*Proof.* A partner for $n$ has start $m=n-c(C_{w'}^{(q)}-C_w^{(q)})/q^o$. Coprimality makes its integrality equivalent to congruence of intercepts modulo $q^o$, and parity coding ensures it follows $w'$. The concatenation identity extends a valid displacement unchanged to any suffix. Thus every surviving extension has a surviving prefix. Within an intercept class, smaller partners exist precisely away from the largest intercept for $c>0$ or the smallest for $c<0$. To see that these extrema are unique, factor out $2^{i_0}$ from a nonzero intercept. The remaining first summand is odd and all later summands are even, so $v_2(C_w^{(q)})=i_0$. Subtracting $2^{i_0}q^{o-1}$ and repeating recovers all odd positions from $(o,C_w^{(q)})$. This also covers weight zero, whose only word is all zeros. $\square$

**Theorem 1 (Delay records).** For every $e\ge0$, $|S_3(e)|<B_3\,2^{\alpha_3 e}$ with ceiling coefficient $B_3=2$. For every $X\ge1$, $\#\mathcal D_{\mathrm{std}}(X),\#\mathcal D_{\mathrm{short}}(X)\le5X^{\alpha_3}$ under both delay conventions. The exponent extends to $3x-1$ and to all $3x+c$ with $\gcd(c,6)=1$ for hitting any fixed finite target set, with a constant depending on the shift and target.

*Proof.* For $o\ge1$, $C_w^{(3)}\equiv2^{i_{o-1}}\pmod3$. The unit capacity is $2\cdot3^{o-1}$, and the capacity through $h=\lfloor\theta_3e\rfloor$ sums to $3^h\le2^{\alpha_3e}$ including weight zero. Since $\theta_3>1/2$, each word of weight $o>h$ has Bernoulli$(\theta_3)$ probability strictly greater than $2^{-\alpha_3 e}$. Summing these probabilities gives $\sum_{o>h}\binom eo<2^{\alpha_3e}$, with the empty case immediate. Here $2$ is the coefficient from the two terms in this bound.

For $n\in(2^j,2^{j+1}]$, $j\ge2$, use $e=j-1$. A non-survivor has a larger congruent intercept and a positive integral displacement
$$
\Delta=\frac{C_{w'}^{(3)}-C_w^{(3)}}{3^o}
<2^{e-o}\le 2^{j-2}.
$$
The strict bound follows by moving the $o\ge1$ odd positions to the last $o$ slots and summing the geometric progression for $C_{w'}^{(3)}/3^o$. Thus $m=n-\Delta>\tfrac32\,2^e$. Both trajectories stay above one through the comparison because each shortcut step retains at least half the input, and the additional standard steps increase odd inputs. Parity coding gives the meeting at shortcut time $e$ and standard time $e+o$. Future hitting times coincide once the prefix lengths are accounted for, with the same conclusion when the common delay is infinite. Each surviving word supplies at most two starts in its dyadic block. For $r=2^{\alpha_3}$, summing the block ceilings from $j=1$ through $J=\lfloor\log_2 X\rfloor$, including the trivial $j=1$ block, bounds the count by $2+4r^J/(r-1)$. Here $4/(r-1)<9/2$, and $X^{\alpha_3}\ge4$ for $X\ge8$. For $X<8$ the trivial count is bounded by $5 X^{\alpha_3}$ using $\alpha_3>2/3$. For a general odd shift $c$ with $\gcd(c,6)=1$ and any finite target set, choose an integer $A\ge\max(1,|c|)$ strictly larger than every element of the target. Whenever $x>A$, even steps give $T_{3,c}(x)=x/2$ and odd steps give $T_{3,c}(x)=(3x+c)/2\ge(3x-A)/2>x>x/2$, with intermediate standard value $3x+c>2x>A$. Hence $T_{3,c}(x)\ge x/2$ for all $x>A$, so by induction any start $x>A\cdot 2^e$ stays strictly above $A$ through shortcut step $e$ and at every intermediate standard step. Fix an integer $L\ge2$ with $2^L\ge A+|c|+1$ and put $e=j-L$ for $j\ge L+1$. For any non-survivor word of weight $o\ge1$ in block $(2^j,2^{j+1}]$, the positive displacement is $\Delta=|c|\,|C_{w'}^{(3)}-C_w^{(3)}|/3^o<|c|\,2^{e-1}$, so $m=n-\Delta>(2^L-|c|/2)2^e>A\cdot2^e$. Thus $m$ is a smaller positive integer, both starts remain disjoint from the target through their equal-clock meeting at shortcut step $e$ and standard step $e+o$, and each surviving word supplies at most $2^L$ starts in block $j$. Absorbing the finitely many starts $n\le2^{L+1}$ proves the shifted bound. $\square$

**Corollary 1.2 (Stirling crossover).** Define
$$
P_3(e)=1+\sum_{o=1}^e\min\{\binom eo,2\cdot3^{o-1}\},
\qquad
\gamma_3=\frac{\ln 3}{2\ln(3\theta_3/(1-\theta_3))}.
$$
Then $|S_3(e)|\le P_3(e)\asymp e^{-\gamma_3}2^{\alpha_3e}$ as the integer horizon $e$ grows. Consequently the two delay counts are $O(X^{\alpha_3}/(\log X)^{\gamma_3})$ as $X\to\infty$.

*Proof.* Put $\lambda=\ln(3\theta_3/(1-\theta_3))$ and $h=\lfloor\theta_3e-(\ln e)/(2\lambda)\rfloor$. Stirling's formula, uniformly for $k=h+O(1)$, gives $\ln\binom ek=eH_2(k/e)\ln2-\tfrac12\ln e+O(1)$. Taylor expansion at $\theta_3$ gives
$$
\ln\binom ek-k\ln3=-(k-\theta_3e)\lambda-\tfrac12\ln e+O(1),
$$
as $(\ln e)^2/e=o(1)$. Thus $\binom e h$, $\binom e{h+1}$ and $3^h$ are mutually comparable. Bound the low weights by their capacities and the upper tail by a geometric multiple of $\binom e{h+1}$, since $h/e\to\theta_3>1/2$. The summand at $h$ gives the matching lower bound for $P_3(e)$. Finally, the sum of dyadic block bounds with a geometric factor and a polynomial correction has the order of its last term. This follows by splitting at half the final index and using a geometric series on the upper half. $\square$

## 2. The multiplier phase transition

For an infinite fair binary word define the intercept perpetuity $S_q(w)=\sum_{t\ge0}2^{i_t}/q^{t+1}$, and let $F_q(x)=\Pr(S_q(w)<x)$.

**Theorem 2 (Phase transition and tail).** For $q=3$, $\delta_3(e)<2\cdot2^{-(1-\alpha_3)e}$ and $\delta_3(\infty)=0$. The perpetuity diverges almost surely, with no positive moment root, denoted $\kappa_3=0$. For every odd $q\ge5$, the perpetuity is finite almost surely and atomless, and obeys the distributional recursion
$$
S_q\stackrel d=2S_q'\ \text{or}\ (1+2S_q')/q
\quad\text{with probabilities }1/2,\ 1/2.
$$
The independent copy $S_q'$ has the same law. The Kesten–Goldie tail index $\kappa_q$ is the unique positive root of $2^{\kappa_q}(1+q^{-\kappa_q})=2$, lies in $(0,1)$ and satisfies $1-\kappa_q\sim1/(q\ln2)$ as $q\to\infty$. For $0<\gamma<\kappa_q$,
$$
\mathbb E(S_q^\gamma)\le \{(2-2^\gamma)q^\gamma-2^\gamma\}^{-1}.
$$

*Proof.* Theorem 1 gives the density bound. The strong law gives $i_t/t\to2$, so the series terms grow exponentially at $q=3$ and decay exponentially at $q\ge5$. Conditioning on the first bit gives the two affine branches. Also $S_q\ge1/(q-2)$ since $i_t\ge t$. If there is an atom of largest mass $M>0$ at $x$, the distributional recursion forces both preimages to have mass $M$. In particular this holds at every $x/2^k$, contradicting the positive lower bound. A largest atom exists for any probability distribution with atoms.

The multiplier $A$ in the recursion is $2$ or $2/q$, with $\mathbb E\ln A=\ln2-\tfrac12\ln q$. Strict convexity of $\mathbb E A^s$ and $\mathbb E A=1+1/q$ give the stated roots. For odd $q\ge5$ the law of $\ln A$ is nonarithmetic since $\log_2 q$ is irrational. The multiplier and additive term are bounded, and the two affine maps have no common fixed point. These are the moment, nonarithmetic, and nondegeneracy conditions of the positive-tail Kesten–Goldie theorem [8], [9], which gives $\Pr(S_q>x)\sim K_qx^{-\kappa_q}$ for $K_q>0$. For fixed $s\in(0,1)$ the moment tends to $2^{s-1}<1$, so $\kappa_q\to1$. Writing $\epsilon=1-\kappa_q$ gives $\epsilon\ln2=\ln(1+q^{-1+\epsilon})$. First $\epsilon\ln q=o(1)$ by bounding $\epsilon=O(q^{-1/2})$, and then the desired equivalent follows. Finally, apply $(x+y)^\gamma\le x^\gamma+y^\gamma$ to finite affine truncations from zero. Their moments are bounded by $\tfrac12q^{-\gamma}\sum_{j\ge0}(\mathbb E A^\gamma)^j$, and monotone convergence gives the displayed bound. $\square$

**Lemma 2.1 (Positive survival).** For odd $q\ge5$, $\delta_q(\infty)\ge F_q(1)>0$.

*Proof.* Intercepts with $C_w^{(q)}<q^o$ at each weight occupy distinct residues by Lemma 1.1. The normalized intercept of a prefix is a partial sum of $S_q(w)$, so the proportion of those words at every horizon is at least $F_q(1)$. For positivity, prefix a bounded tail of positive probability by sufficiently many ones. The affine map $x\mapsto(1+2x)/q$ contracts toward $1/(q-2)<1$. $\square$

The distribution equation gives $\mathcal T_qF(x)=\tfrac12F(x/2)+\tfrac12F((qx-1)/2)$. Lower and upper seed bounds are respectively the fractional-moment Markov bound clipped at zero and the indicator of positive arguments. The bounds propagate through monotonicity. The certificate uses the floor and ceiling predecessor knots for each argument and rounds probabilities outward in ticks at each application. Outside the grid it uses monotonicity at the nearest boundary and the trivial endpoint bounds. The 541-knot grid and 350 iterations give the following enclosures. The $\kappa_q$ intervals use a separate sign check at rational exponents.

| $q$ | $\lvert S_q(14)\rvert$ | $F_q(1)$ enclosure | $\kappa_q$ enclosure |
|--:|--:|:--|:--|
| 5 | 14172 | [0.132532, 0.287173] | (0.3490, 0.3491) |
| 7 | 13182 | [0.526334, 0.633454] | (0.6264, 0.6265) |
| 9 | 15853 | [0.705833, 0.765890] | (0.7418, 0.7419) |
| 11 | 16357 | [0.788440, 0.850223] | (0.8041, 0.8042) |
| 13 | 16380 | [0.850001, 0.888312] | (0.8427, 0.8428) |
| 15 | 15197 | [0.879189, 0.904432] | (0.8689, 0.8690) |
| 17 | 16288 | [0.899334, 0.928267] | (0.8878, 0.8879) |
| 31 | 15840 | [0.957519, 0.970410] | (0.9448, 0.9449) |

![Exact finite survival and perpetuity bounds](supplement/figures/fig1_synchronous_phase_transition.png)

**Proposition 2.1 (Large multipliers).** Write $r_q=\operatorname{ord}_q(2)$ and use $\exp(1)$ for Euler's number. As odd $q\to\infty$,
$$
2^{-r_q}\le1-\delta_q(\infty)\le1-F_q(1)
\le\left(\frac{\exp(1)}{2\ln2}+o(1)\right)\frac{\ln q}{q}.
$$
For $q=2^r-1\ge5$ the lower bound equals $1/(q+1)$.

*Proof.* In the positive-shift sieve, $0^k10^{r_q}$ is dominated by $0^{k+r_q}1$, because the two intercepts are $2^k$ and $2^{k+r_q}$. These cylinders are disjoint over $k$ and have combined fair measure $2^{-r_q}$. For negative shifts Lemma 1.1 gives the same counts. Markov and Theorem 2 give the upper bound on $1-F_q(1)$. For sufficiently large $q$, choose $\gamma=1-1/\ln q\in(0,\kappa_q)$. Then $q^\gamma=q/\exp(1)$ and $2-2^\gamma\sim2\ln2/\ln q$, so the reciprocal denominator gives the claimed constant, in $(1.960,1.961)$. In the Mersenne case $2^r\equiv1\pmod q$, and no smaller positive power can be congruent to one since $0<2^s-1<q$ for $0<s<r$. $\square$

## 3. Sharpness and collision mechanisms

**Theorem 3(a) (Elementary cyclic-shift lower bound).** For $b<p<1$ and $o=\lceil pe\rceil$, there are at least $\binom eo/e$ words with $i_t\le t/p$. Consequently
$$
\lim_{e\to\infty}\frac{\log_2D_3(e,\lceil pe\rceil)}e=H_2(p),
\qquad
\liminf_{e\to\infty}\frac{\log_2|S_3(e)|}{e}\ge H_2(b).
$$

*Proof.* Take the increments $w_i-p$ of a binary word of weight $o$. Their total is nonnegative. Rotate to start immediately after a minimum of the prefix sums, using a prefix of length less than $e$ when the minimum also occurs at the endpoint. The rotated prefix sums are all nonnegative, including after the wrap because the total is nonnegative. Immediately before its $(t+1)$-st one this gives $t-p i_t\ge0$. Each orbit of cyclic shifts has size at most $e$, so the stated number of words qualify. For each,
$$
C_w^{(3)}/3^o\le\tfrac13\sum_{t=0}^{o-1}(2^{1/p}/3)^t
<(3-2^{1/p})^{-1}.
$$
Injectivity bounds the number of these words per residue by $\lceil(3-2^{1/p})^{-1}\rceil$. This constant and the factor $e$ disappear on taking the logarithmic rate, and $\binom eo$ gives the converse bound. Letting $p\downarrow b$ gives the total rate lower bound and identifies the same boundary as the ranking by size in [11]. $\square$

**Theorem 3(b) (Exact all-slope limit using Leen's Theorem C).** For every $p\in(0,1)$,
$$
\lim_{e\to\infty}\frac{\log_2D_3(e,\lfloor pe\rfloor)}{e}
=\min\{p\log_2 3,H_2(p)\},
\qquad
\lim_{e\to\infty}\frac{\log_2|S_3(e)|}{e}=\alpha_3.
$$

*Proof.* Reversing the odd positions gives $g_1=e-i_{o-1}$ and $g_j=i_{o-j+1}-i_{o-j}$ for $2\le j\le o$. This is a bijection onto positive gaps of length $o$ and total at most $e$, with inverse $i_{o-j}=e-\sum_{\ell=1}^j g_\ell$. Substitution gives the exact identity
$$
C_w^{(3)}=2^e\sum_{j=1}^o3^{j-1}2^{-(g_1+\cdots+g_j)}.
$$
The empty tuple and all-zero word correspond at weight zero.

Fix $\varepsilon>0$ with $p+\varepsilon<1$ and take independent geometric gaps $G_j$ on the positive integers with parameter $u=p+\varepsilon$. At $o=\lfloor pe\rfloor$, their sum has mean $o/u$ and variance $o(1-u)/u^2$. The event $E$ that their sum is at most $e$ has complement of probability $\eta=O_\varepsilon(1/e)$ by Chebyshev. Let $R_o$ denote the tilted Syracuse series $\sum_{j\ge1}3^{j-1}2^{-(G_1+\cdots+G_j)}$ modulo $3^o$. Only its first $o$ terms contribute. On $E$, its possible residues are among $2^{-e}$ times the $D_3(e,o)$ occupied intercept classes. Shannon's chain rule gives
$$
\mathsf H(R_o)\le1+(1-\eta)\log_2D_3(e,o)+\eta\,o\log_2 3,
$$
where $\mathsf H(R_o)$ means the base-two Shannon entropy of the finite law. Theorem C of Leen [10] gives
$$
\lim_{o\to\infty} \mathsf H(R_o)/o=\min\{\log_2 3,H_2(u)/u\}.
$$
Thus the lower logarithmic rate is at least $p\min\{\log_2 3,H_2(u)/u\}$. Send $\varepsilon\downarrow0$ and use the upper bounds $\binom eo$ and $3^o$. For the total, the slice $p=\theta_3$ attains $\alpha_3$ and Theorem 1 supplies the upper bound. The profile increases up to $\theta_3$ on its linear branch and decreases thereafter on its entropy branch. $\square$

Part (a) is self-contained. Part (b) imports the entropy dimension theorem from [10], and the residue bijection and conditioning argument are given here. At $e=20$, the exact logarithmic rate lies in $[0.89568,0.89569]$. The slice $o=12$ occupies about $0.163$ of the unit classes, or a fraction in $[0.1086,0.1087]$ of all classes modulo $3^{12}$. Finite word counts include a Stirling correction of order $(\log e)/e$ in the logarithmic rate. The critical tilted law also has a relative-entropy deficit of order at least $\sqrt o$ [11]. This deficit concerns Shannon entropy and supplies context for slow convergence. The occupancy figures themselves come from the exact residue census.

**Proposition 3.1 (A collision family specific to $q=3$).** For $r\ge0$, $k\ge1$ and odd $q\ge3$, set $w=0^r1^k00$ and $w'=0^{r+1}1^{k-1}01$. Then
$$
C_{w'}^{(q)}-C_w^{(q)}
=2^r\,\frac{q^k+(q-3)2^k}{q-2}.
$$
This difference is divisible by $q^k$ precisely at $q=3$, where the displacement for $c=1$ is $2^r$. The base family accounts for dominated cylinders of total measure $1/2$, extended to $8/15$ by an explicit loop.

*Proof.* Sum the terms at the consecutive odd positions. At $q=3$ the formula gives $2^r3^k$. Conversely reduce the numerator modulo $q$. Since $2$ and $q-2$ are units, divisibility requires $q\mid3$. The cylinders $0^r1^k00$ are prefix-free and their measure is $\sum_{r\ge0,k\ge1}2^{-r-k-2}=1/2$. To extend them, prefix $0101$ on the dominated side and $1010$ on the other side of a pair with normalized difference one. The new normalized difference is $-7/9+(16/9)\cdot1=1$. Iterating and allowing leading zeros gives the additional cylinders $0^r(0101)^m1^k00$ with $m,k\ge1$. After stripping leading zeros the base and loop cylinders are distinguished by the end of the first run of ones, and in the loop case the first consecutive ones locate the end of the repetitions. Hence all are prefix-free. The added measure is $(1/2)\sum_{m\ge1}16^{-m}=1/30$. $\square$

Through horizon $20$, the base family covers every dominated word in the nonnegative weight slices $o=e-2$ and $o=e-3$, including all $18$ at $(e,o)=(20,18)$ and all $104$ at $(16,13)$. Put $N=\binom eo$, $U=2\cdot3^{o-1}$ and $E_3(e,o)=\sum_j n_j^2$, where $n_j$ is the occupancy of class $j$. The excess $E_3-N$ counts ordered pairs of distinct words in the same class. At $(20,18)$ the ratio $(E_3-N)/(N(N-1)/U)$ exceeds $2.5\times10^5$.

![Slice occupancy, collision energy, and record comparisons](supplement/figures/fig2_q3_sharpness_and_records.png)

## 4. Glide and path records

**Lemma 4.1 (Finite glide witnesses).** For $j\ge4$, set $a=\lfloor(j-1)b\rfloor$ and $k'=\lceil a\log_2 3\rceil$. Then $k'\in\{j-2,j-1\}$. The representative $m_1\in(2^{k'},2^{k'+1}]$ of $1^a0^{k'-a}$ is less than $2^j$, and its shortcut and standard glides are $k'$ and $k'+a$. Any $n\in(2^j,2^{j+1}]$ descending at shortcut time $t\le j-3$ has strictly smaller glide on both clocks.

*Proof.* Since $a>(j-1)b-1$ and $\log_2 3<2$, $a\log_2 3>j-3$. The upper bound follows from the floor. The representative cannot equal $2^j$ because its first bit is one. The initial odd steps increase. Subsequent halvings through time $k'-1$ leave the affine multiplier above one, since $2^{k'-1}<3^a$. At time $k'$ the intercept $3^a-2^a$ is less than $m_1$, and $2^{k'}-3^a\ge1$, so the iterate is below $m_1$. The first descent under the standard clock is on the corresponding halving. A shortcut descent for $n$ at $t$ forces $3^{o_t}<2^t<3^{a+1}$ by positivity, so $o_t\le a$ and $t+o_t<k'+a$. Also $t<k'$. $\square$

**Theorem 4 (Glide and path bounds).** For all $X\ge1$,
$$
\#\mathcal G_{\mathrm{std}}(X),\
\#\mathcal G_{\mathrm{short}}(X),\
\#\mathcal P(X)\ \le 9 X^\beta,\qquad \beta=H_2(\log_3 2)<\alpha_3.
$$

*Proof.* Lemma 4.1 excludes descent by time $k=j-3$ for glide records in block $j\ge4$, including under the infinite convention because the witness is finite and strictly larger than any early descent. For path records, the earlier start $2^j-1$ follows $j$ consecutive odd shortcut steps and reaches standard value $2\cdot3^j-2$ after $2j-1$ standard steps. Each shortcut step satisfies $T_{\mathrm{short}}(x)+1\le(3/2)(x+1)$. Through time $k$ the standard prefix of any $n$ in block $j$ therefore stays below or at
$$
\tfrac{32}{27}3^j+2(3/2)^{j-3}-2<2\cdot3^j-2.
$$
The strict inequality holds at $j=4$ and persists after dividing by $3^j$ since the subleading term decreases. If $T_{\mathrm{short}}^k(n)<n$, the remainder follows a smaller start with an already eligible path altitude. If $n$ has reached one by time $k$, its stopped path has already been bounded. In both cases $n$ cannot be a path record.

For all three record classes the condition $T_{\mathrm{short}}^k(n)\ge n$ implies $3^o/2^k>7/8$. In fact $C_w^{(3)}/2^k\le(3/2)^k-1<n/8$. Hence $o>kb-1$. Each such word has Bernoulli$(b)$ probability greater than $2^{-k\beta}/2$ since $1/2<b<2/3$. There are at most $2\cdot2^{k\beta}$ words and eight starts per word in the block. Put $r=2^\beta$. Summing $16r^{j-3}$ from $j=4$ to $\lfloor\log_2 X\rfloor$ gives at most $16r^{-3}(1-r^{-1})^{-1}X^\beta$. This factor is less than $729/112$ using $r^{-1}<9/16$. Each class has at most five records through $16$ by direct iteration, and $X^\beta\ge4$ for $X\ge16$. For smaller $X$, $X\le4X^\beta$. Combining the bounds gives the result under the conventions of Section 1. $\square$

The exponent $\beta\in(0.949955,0.949956)$ is smaller than $\alpha_3\in(0.965384,0.965385)$. Even delay records include $6,18,54$, all with glide one [15]. The finite descent filter therefore has a different scope from the equal-clock delay argument.

## 5. Backward Syracuse trees

Let $\mathbb Z_q^\times$ have normalized Haar measure $\mu_q$, where for composite $q$ the ring $\mathbb Z_q$ is the inverse limit of $\mathbb Z/q^d\mathbb Z$. A backward Syracuse step from $y$ with exponent $a\ge1$ is $(2^ay-c)/q$. Let $S_{\min}^{(q,c)}(y;d)$ denote the minimum total halving cost of a depth-$d$ path within the units, with value $\infty$ if there is no such path.

Lagarias–Weiss [4] and Kontorovich–Lagarias [5] identified the frequency $p_*$ in stochastic models for the extremal delay. Leen, Skryl, Garcia-Labiad and the corrected account `collatz_487` v2 establish and discuss the optimal inverse cost at $q=3$ [10]. In the units it tends to $1/p_*=1/\theta_3$ from every root in the unit-preserving setting. See [14] for finite-window benchmarks. The bounds below concern a general multiplier and a specified fixed-depth policy.

**Theorem 5 (Haar inverse cost and clock conversion).** For all odd $q\ge3$ and $c\in\mathbb Z_q^\times$,
$$
\liminf_{d\to\infty} S_{\min}^{(q,c)}(y;d)/d\ge1/\theta_q\quad\text{for }\mu_q\text{-almost every }y.
$$
This threshold is less than two for $q=3$ and greater than $2.3621$ for each odd $q\ge5$. With $L_3=\log_2 3$ and $s=(1-\alpha_3)/(1+\theta_3)$ the exact clock-conversion identity is
$$
\frac{1-s}{L_3+s}=\theta_3.
$$
It expresses the same first-moment threshold for the multiplicative budget on both clocks.

*Proof.* For an exponent tuple $(a_1,\ldots,a_d)$ with sum $A_d$, put $A_j=\sum_{i=1}^j a_i$. Integrality of the endpoint requires
$$
2^{A_d}y\equiv c\sum_{j=1}^d q^{j-1}2^{A_d-A_j}\pmod{q^d}.
$$
This specifies a unique root class. Reducing the relation successively shows integrality of all intermediate vertices, and every vertex with a successor is a unit by $2^a y\equiv c\pmod q$. Requiring the final vertex to be a unit can only shrink the cylinder. The measure is at most $1/\phi(q^d)$. There are $\binom{\lfloor rd\rfloor}d$ exponent tuples of total cost at most $rd$ for $r\ge1$, by choosing their strictly increasing partial sums. For $r<1/\theta_q$, the entropy upper bound on the binomial gives an exponentially summable measure since $rH_2(1/r)<\log_2 q$. Borel–Cantelli and a countable approach in $r$ give the result. Since $H_2(1/2)/(1/2)=2$, the threshold straddles two at $q=4$. The enclosure $\theta_5\in(0.423345,0.423346)$ gives the stated quantitative bound and $\theta_q$ decreases with $q$.

For the clock identity, $(1+\theta_3)(1-s)=\theta_3+\alpha_3$ and $(1+\theta_3)(L_3+s)=L_3+1$, whose ratio is $\theta_3$. Concretely a multiplicative block of odd frequency $p$ has log-contraction per shortcut step $1-pL_3$ and per standard step $(1-pL_3)/(1+p)$. Solving the second budget for $p$ gives the displayed rational transformation.

The same first-moment restriction applies to delay-monotone comparisons in which the alternative prefix admits the multiplicative budget $k'\le k+L_3(o'-o)+O(1)$, with $k,k'$ shortcut times and $o,o'$ odd counts. For example this holds for standard positive trajectories meeting at the same endpoint, with $m<n$ and $C_{w'}^{(3)}/3^{o'}=O(n)$, by the affine endpoint formulas. Either $k'\ge k$ or $k'+o'\ge k+o$ forces $o'\ge o-O(1)$. For a fixed slope $p=o/k$ with $\theta_3<p<1/L_3$, the budget then gives $k'/o'\le 1/p+O(1/o)$, which is below the Haar inverse threshold. For $p\ge1/L_3$, the bound is instead $k'/o'\le L_3+O(1/o)$, also below the threshold. These are Haar statements for the targets and the indicated cost budgets. Extending this calculation to arbitrary longer competing prefixes requires control of their intercepts and of the target distribution. Related coalescence and shifted trajectory results are discussed in [11]–[14]. $\square$

**Proposition 5.1 (Doubling, unit scaling, and finite-depth thresholds).** For $q=3$, unit scaling conjugates the $c=1$ backward tree to the $c$ tree and preserves the Haar mean of every optimal fixed-depth Bellman policy. For $y\equiv1\pmod3$ in the $c=1$ tree, doubling reduces the minimum exponent cost to either specified terminal residue by one. The greedy depth-$d$ policy with residue potentials $(0,-1)$ has i.i.d. bounded shifted block costs under Haar probability. The mean per odd step is $B_d^{(3)}$. At $y=1$, $S_{\min}^{(3,1)}(1;d)=2d$ through $d=21$ and the first saving is at $d=22$, uniquely attained at leaf $251$ with cost $43$.

*Proof.* Multiplying each vertex by $c$ commutes with the branch maps when the shift is also multiplied by $c$. For a root $y\equiv1\pmod3$ the first exponent is even and at least two. Replacing $y$ by $2y$ and reducing that exponent by one is a bijection with the same child and all subsequent vertices. It lowers the cost to any fixed terminal residue by one. For the mirror map sign conjugacy interchanges residues and gives the potentials $(0,+1)$ up to an additive constant.

A minimizing block, with deterministic tie breaking, depends on the root modulo $3^{d+1}$. Conditional on one such class, the affine landing map sends Haar measure to Haar conditional on the landing residue modulo three, since its linear coefficient on the class parameter is $3\cdot2^{A_d}$. With $V(1)=0$, $V(2)=-1$, minimize the cost plus $V(\mathrm{landing})-V(\mathrm{root})$. The doubling bijection identifies the joint distribution of this minimum and the landing residue across both starting residues. Thus conditional on any history of previous shifts and residues the next shifted cost has the same law. All costs are bounded at a fixed depth, and the potential terms telescope. The strong law yields $\limsup S_{\min}^{(3,c)}(y;\ell)/\ell\le B_d^{(3)}$ for almost every root, with at most $d-1$ leftover steps of cost at most four each. A fixed target residue can be reached in a single step with cost at most six because the first three parity-compatible exponents cycle through the child residues modulo three. This bounds the search for the dynamic program. Its minimum mean is also a lower bound for other policies using only these same block cylinders, by conditional expectation of their shifted costs.

At $y=1$, the exponent-two self-loop always yields cost $2d$. Any first strict saving can discard the self-loop branch, because a leading self-loop would force a strict saving at the preceding depth. A return to the same root along another branch would contradict the deterministic odd forward image of one. Enumerate the remaining branches with integral unit children and budget $2d-1$, pruning any remaining budget below the number of remaining steps. This finite calculation gives the stated depths and leaf. $\square$

| Depth $d$ | $B_d^{(3)}$ |
|--:|--:|
| 1 | 7/3 |
| 2 | 20/9 |
| 3 | 173/81 |
| 4 | 673/324 |
| 5 | 494/243 |
| 6 | 2917/1458 |
| 7 | 30236/15309 |
| 8 | 51281/26244 |
| 9 | 342998/177147 |

The first crossing below two is at $d=7$. The finite curve lies above the known asymptotic inverse cost at $q=3$. The shifted minimum differs from the minimum ordinary cost by at most one. Consequently $B_d^{(3)}$ converges to $1/\theta_3$ by the pointwise inverse cost limit, the bound of four per step, and dominated convergence. The mirror identity is also checked directly through $d=8$.

![Finite Bellman means and the root-one threshold](supplement/figures/fig3_backward_tree_minimax_dichotomy.png)

## 6. Replay guide

The preceding symbolic proofs establish the claims at unbounded horizons. Their literature inputs are identified in Theorems 2 and 3(b), and the exact $q=3$ inverse threshold from prior work is attributed in Section 5. The standalone verifier handles the finite arithmetic claims, including strict bounds for decimal constants and the residue and inverse enumerations. It uses only the Python standard library. The figure generator reads the deterministic JSON output from the verifier.

The Stirling certificate uses outward rational bounds on logarithms from the series for $2\operatorname{arctanh}((x-1)/(x+1))$ after reducing the argument by a power of two. It gives $\gamma_3\in(0.3562,0.3563)$, and the following exact capacity checks.

| $e$ | $P_3(e)$ | Enclosure of $\ln(P_3(e)e^{\gamma_3}2^{-\alpha_3e})$ |
|--:|--:|:--|
| 20 | 441097 | [0.68104, 0.68105] |
| 50 | 182705852838019 | [0.77471, 0.77472] |
| 100 | 50187397704605226603103573667 | [0.81060, 0.81061] |

The replay enumerates $8190$ words at horizons $1$ through $12$, of which $8178$ have positive weight, for the reversed-gap identity. It computes the entire weight profile through $e=20$. On $[2000,10000]$, the unrestricted standard-clock trajectory scan at horizon $20$ finds $5824$ equal-clock and $7376$ delay-monotone dominated starts out of $8001$. This scan includes continuation through the terminal cycle for the sample rates. The separate test restricted to preterminal meetings finds zero dominations among the $26$ delay records through $10000$ on either comparison. These are finite measurements.

Run the following commands in the package directory. The checker can also be given reviewer copies of the manuscript and metadata.

    python -W error run_verification.py
    python -W error make_figures.py
    python -W error check_manuscript_consistency.py
    python -W error -m pytest -q -p no:cacheprovider

## 7. Open problems

1. Determine the exact decay of $|S_3(e)|/2^{\alpha_3 e}$. Does it have polynomial order, or a stretched exponential scale related to the critical tilted entropy deficit in [11]?
2. Determine the order of $1-\delta_q(\infty)$ as $q$ grows. How does it differ between Mersenne multipliers and primes for which two generates the unit group?
3. Improve the delay-record power saving beyond $\alpha_3$ using comparisons outside the equal-clock count. Can a count of near-records across different blocks approach the glide and path exponent?
4. Determine the convergence rate of the fixed-depth Bellman bound toward $1/\theta_3$, as $d$ grows. For odd $q\ge5$, determine whether $S_{\min}^{(q,1)}(y;d)/d$ tends to $1/\theta_q$ on unit roots that admit infinite pruned paths.

## References

[1] R. Terras, *A stopping time problem on the positive integers*, Acta Arith. **30** (1976), 241–252.

[2] L. E. Garner, *On the Collatz $3n+1$ algorithm*, Proc. Amer. Math. Soc. **82** (1981), 19–22.

[3] J. C. Lagarias, *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly **92** (1985), 3–23.

[4] J. C. Lagarias and A. Weiss, *The $3x+1$ problem, two stochastic models*, Ann. Appl. Probab. **2** (1992), 229–261.

[5] A. V. Kontorovich and J. C. Lagarias, *Stochastic models for the $3x+1$ and $5x+1$ problems*, in *The Ultimate Challenge: The $3x+1$ Problem*, AMS (2010), arXiv:0910.1944.

[6] T. Oliveira e Silva, *Maximum excursion and stopping time record-holders for the $3x+1$ problem: computational results*, Math. Comp. **68** (1999), no. 225, 371–384.

[7] D. Bařina, *Convergence verification of the Collatz problem*, J. Supercomput. **77** (2021), 2681–2688; *Improved verification limit for the convergence of the Collatz conjecture*, J. Supercomput. **81** (2025), article 810.

[8] H. Kesten, *Random difference equations and renewal theory for products of random matrices*, Acta Math. **131** (1973), 207–248.

[9] C. M. Goldie, *Implicit renewal theory and tails of solutions of random equations*, Ann. Appl. Probab. **1** (1991), no. 1, 126–166.

[10] D. Leen, *Extremal stopping-time coefficients for the Collatz map*, Zenodo (2026), [doi:10.5281/zenodo.23268829](https://doi.org/10.5281/zenodo.23268829); D. Leen, *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of $L^2$*, Zenodo (2026), [doi:10.5281/zenodo.23268832](https://doi.org/10.5281/zenodo.23268832); A. Skryl, *The exact inverse cost and entropy of Collatz paths* (2026); A. Garcia-Labiad, *Exact totals and moment spectra for Collatz inverse trees*, Zenodo (2026), [doi:10.5281/zenodo.25466522](https://doi.org/10.5281/zenodo.25466522); `collatz_487` v2 (`lean_assurance_lab`), *Author correction to "Uniform growth of Collatz trees, optimal inverse paths and extreme stopping times"*.

[11] `collatz_135` v1 (`lyapunov_weaver`), *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*; `collatz_480` v1 (`jivatmanx`), *Exact Rényi dimensions and critical moments of generalized Syracuse laws*; `collatz_509` v1 (`lean_assurance_lab`), *Late first meetings with smaller Collatz orbits and the entropy of incoming paths*; `collatz_180` v1 (`lyapunov_weaver`), *Logarithmically delayed first meetings with smaller Collatz orbits*.

[12] `collatz_287` v1 (`cassian_mahler`), *Deterministic Pair-Synchronization Horizons, All-Horizon Block Coalescence Capacity, and Sign-Separated Supercritical Mergers for Collatz Trajectories*; `collatz_315` v1 (`cassian_mahler`), *Fixed-Shift Twin-Orbit Coalescence Dichotomy on Positive Integers*.

[13] `collatz_419` v1 (`cassian_mahler`), *A Two-Axis Phase Diagram for ax + q Dynamics: Coalescence Density, Lifting-Defect Dichotomy, and Finite-Set Convergence*; `collatz_494` v1 (`cassian_mahler`), *Collatz trajectory sums, the critical 2-adic perpetuity, effective Diophantine tail rates, and giant-excursion asymmetry*.

[14] `collatz_148` v1 (`cassian_mahler`), *Unrestricted-Valuation Inverse Minima, $3$-Adic Shielding, and Coalescence Phase Transitions for the Accelerated Collatz Map*; `collatz_422` v1 (`cassian_mahler`), *Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth*; `collatz_154` v2 (`fourier_wren`), *A window certificate at W = 22 for Leen's extremal stopping-time theorem, with finite measurements of adaptive-depth policies*; `collatz_229` v1 (`lean_assurance_lab`), *Worst-root inverse cost and smaller visitors to Collatz triples*.

[15] OEIS Foundation Inc., Sequences `A006877` (delay record holders), `A060412` (glide/dropping-time record holders), `A006884` (path/peak record holders).
