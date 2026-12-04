# Typical minima of near-critical rational Collatz cycles are of order $1/\Delta$

## 1. Results

We use the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, on rationals with odd denominator (parity of the numerator). A cyclic binary word $w=w_0\cdots w_{n-1}$ with $W$ ones, $1\le W<n$, and
$$
\Delta=n\log2-W\log3>0
$$
is the parity word of exactly one rational cycle of $T$, with states $x_s=\beta_{\rho^sw}/(2^n-3^W)>0$, where $\rho$ is the rotation and $\beta_w=\sum_i3^{W-1-i}2^{\sigma_i}$ for the positions $\sigma_0<\dots<\sigma_{W-1}$ of the ones [1, 2]. The word is the parity word of an integer cycle exactly when $2^n-3^W$ divides $\beta_w$. Every nontrivial positive integer cycle has minimum larger than $2^{71}$ by the verification of convergence below that bound [3]. We study the minimum $x_{\min}(w)=\min_sx_s$ for a typical word.

Put $p=W/n$ and define the discrepancy $D_j=\#\{i<j:w_i=1\}-jp$, so that $D_0=D_n=0$, extended periodically, and $d_*=\min_jD_j$. The relevant statistic is
$$
A_D(w)=\sum_{j=0}^{n-1}w_j\,3^{-(D_j-d_*)} ,
$$
an exponentially weighted count of ones at which the discrepancy is close to its minimum.

**Theorem 1 (exact bracket).** For every cyclic word with $1\le W<n$ and $\Delta>0$,
$$
\frac{A_D(w)}{3(e^\Delta-1)}\ \le\ x_{\min}(w)\ \le\ \frac{A_D(w)}{3(1-e^{-\Delta})},\qquad A_D(w)\ge1 .
$$
In particular, for $0<\Delta\le1$, $\ A_D/(3(e-1))\le\Delta\,x_{\min}\le eA_D/(3(e-1))$.

The classical bound is $x_{\min}\le W/(3\Delta)$. In the near-critical regime $0<\Delta\le1$ it is attained up to a constant factor by the mechanical (balanced) words, which maximize the minimum at fixed $(n,W)$ [4]. For a mechanical word with $g=\gcd(n,W)$, $q=n/g$, $a=W/g$, the normalized discrepancy takes the values $r/q$ ($g$ times each) and the ones sit at $r=0,\dots,a-1$, so $A_D=g\sum_{r<a}3^{-r/q}$ and $A_D/W=(1-3^{-a/q})/(a(1-3^{-1/q}))\to1/(2\log2)=0.7213\ldots$ as $n\to\infty$ with $0<\Delta\le1$. (The same constant appears as the limit of the Sturmian minimum over the classical bound in collatz_4 [11, Theorem 2].) For a uniformly random word, $A_D=O_{\mathbb P}(1)$ uniformly in $n$ (Theorem 2).

**Theorem 2 (exponential tail).** Let $w$ be uniform among the $\binom nW$ words of length $n$ with $W$ ones, and suppose $1/3\le W/n\le2/3$. There are absolute constants $C,c>0$ such that for all $n$, $W$ and $t\ge0$,
$$
\Pr\{A_D(w)\ge t\}\le Ce^{-ct}.
$$
Consequently, whenever $0<\Delta\le1$,
$$
\Pr\{\Delta\,x_{\min}(w)\ge t\}\le Ce^{-c't},\qquad c'=3c(e-1)/e .
$$

The condition $0<\Delta\le1$ forces $W/n\in[\log_32-1/(n\log3),\log_32)$, so it implies $1/3\le W/n\le2/3$ for $n\ge4$. The tail is uniform in $n$ and does not depend on $\gcd(n,W)$.

**Corollary 3 (words with a large minimum).** For $0<\Delta\le1$ and $m_0>0$,
$$
\#\{w:\ |w|=n,\ |w|_1=W,\ x_{\min}(w)\ge m_0\}\ \le\ C\binom nW e^{-c'm_0\Delta}.
$$
In particular the word of every nontrivial positive integer cycle of length $n$ and weight $W$ lies in a set of words of relative size at most $Ce^{-c'2^{71}\Delta}$.

The corollary uses only the size of the minimum. It does not use divisibility, so it does not by itself exclude cycles. It says that the words that could be cycle words have an unusually large exponentially weighted occupation near the discrepancy minimum, $A_D\ge3m_0(1-e^{-\Delta})$, and the bound is informative as soon as $c'm_0\Delta>\log C$.

The same statistic controls the additive correction in the minimum of an actual trajectory segment. For a word $w$ of length $n$ let $X_j(x)$ be the affine image of $x$ after the first $j$ prescribed branches, $S_j=j\log2-\#\{i<j:w_i=1\}\log3$ for $0\le j\le n$, and $M=\max_{0\le j\le n}S_j$, so that $xe^{-M}=x\min_j3^{O_j}/2^j$ is the multiplicative prediction of the minimum.

**Corollary 4 (segment minima).** For every word and every $x\ge0$,
$$
0\ \le\ \min_{0\le j\le n}X_j(x)-xe^{-M}\ \le\ \tfrac13R(w),\qquad R(w)=\sum_{j=0}^{n}e^{S_j-M}.
$$
If $w$ is uniform among words of length $n$ with $W$ ones and $|\Delta|\le1$, then $\Pr\{R(w)\ge t\}\le Ce^{-ct}$. Consequently, in any block of $2^n$ consecutive positive integers, among the starts $x$ whose first $n$ shortcut steps contain exactly $W$ odd steps, at most $C\binom nWe^{-ct}$ satisfy
$$
\min_{0\le j\le n}T^j(x)\ >\ x\min_{0\le j\le n}\frac{3^{O_j(x)}}{2^j}+t ,
$$
where $O_j(x)$ is the number of odd steps among the first $j$.

*Proof.* Composing the branches gives $X_j(x)=e^{-S_j}\big(x+\tfrac13\sum_{i<j}w_ie^{S_i}\big)$. The lower bound follows from $X_j(x)\ge xe^{-S_j}\ge xe^{-M}$. At a maximiser $\tau$ of $S$, $X_\tau(x)=xe^{-M}+\tfrac13\sum_{i<\tau}w_ie^{S_i-M}\le xe^{-M}+R/3$. For the tail, write $S_j=-\log3\,D_j+j\Delta/n$; then $-\log3\,d_*-|\Delta|\le M\le-\log3\,d_*+|\Delta|$, so $R\le e^{2|\Delta|}\big(1+\sum_{k\ge0}3^{-k}N(k+1)\big)$, and the Jensen argument of Section 4 applied to Theorem 5 gives the exponential tail. (For $n\ge26$ the hypothesis $|\Delta|\le1$ implies $1/3\le W/n\le2/3$; the remaining lengths are absorbed by enlarging $C$, since $R\le n+1\le26$.) Finally, in a block of $2^n$ consecutive integers the first $n$ parity bits take every value in $\{0,1\}^n$ exactly once [2], the words with $W$ ones are therefore uniform among them, and $T^j(x)=X_j(x)$ for $j\le n$. $\square$

The bound holds simultaneously for every start, so it needs no independence between a start and its word; it is a statement about actual trajectories, though only in the complete-residue-block regime. For bounded mean offsets of critical words this mechanism goes back to the proof of [6, Proposition 4]; Corollary 4 adds the exponential tail.

The probabilistic input is the occupation of a band near the minimum of the discrepancy. Put $N(v)=\#\{0\le j<n:\ D_j-d_*\le v\}$.

**Theorem 5 (occupation near the minimum).** Under the hypotheses of Theorem 2, $\mathbb EN(v)\le C(v+1)^2$ and
$$
\Pr\{N(v)\ge s\}\le C\exp\!\left(-c\,\frac{s}{(v+1)^2}\right)\qquad(v\ge0,\ s\ge0),
$$
uniformly in $n$ and $W$.

A combinatorial identity drives the proof: $N(v)$ equals the number of rotations of $w$ whose discrepancy walk stays at or above $-v$ (Lemma 7). The survival estimate we need is Lemma 2 of collatz_28 [6], and the first-moment bound follows the bounded-mean-offset argument in the proof of [6, Proposition 4].

## 2. Proof of Theorem 1

Write $S_j=j\log2-\#\{i<j:w_i=1\}\log3$, so that $S_j=-\log3\,D_j+j\Delta/n$. Composing the affine branches around the cycle from position $s$ gives the classical formula $x_s(2^n-3^W)=\beta_{\rho^sw}$, which in these coordinates reads
$$
x_s=\frac{e^{-S_s}}{3(e^\Delta-1)}\Big(\sum_{j=s}^{n-1}w_je^{S_j}+e^{\Delta}\sum_{j=0}^{s-1}w_je^{S_j}\Big).
$$
(Each one at position $j$ contributes $3^{(\text{ones after }j\text{ in the rotated word})}2^{(\text{position})}$, and $2^n-3^W=3^W(e^\Delta-1)$.) Substituting $S_j$ and extending periodically,
$$
x_s=\frac{3^{D_s-d_*}}{3(e^\Delta-1)}\sum_{i=0}^{n-1}w_{s+i}\,3^{-(D_{s+i}-d_*)}e^{i\Delta/n}. \tag{1}
$$
The prefactor $3^{D_s-d_*}$ is at least $1$, and the sum lies between $A_D$ and $e^{\Delta}A_D$ because $1\le e^{i\Delta/n}<e^\Delta$. This gives $x_s\ge A_D/(3(e^\Delta-1))$ for all $s$. At a position $s$ with $D_s=d_*$ the prefactor is $1$, so $x_{\min}\le x_s\le e^\Delta A_D/(3(e^\Delta-1))=A_D/(3(1-e^{-\Delta}))$. Finally, at a minimum $D_{s+1}\ge D_s$ forces $w_s=1$, which contributes $3^0=1$ to $A_D$. $\square$

Formula (1) and the bracket were also checked numerically (floating-point evaluations of the cycle formula $\beta_{\rho^sw}/(2^n-3^W)$) on 268 random words with $n\le50$, at every rotation (`bracket.py`).

## 3. Random-walk lemmas

Let $B_1,B_2,\dots$ be independent Bernoulli($p$) with $1/3\le p\le2/3$, $\sigma^2=p(1-p)$, $Y_j=x+\sum_{i\le j}(B_i-p)$ the walk from $x$, and $\tau_-=\inf\{j\ge1:Y_j<0\}$. The increments lie in $\{-p,1-p\}$, so overshoots are at most one, and at a fixed time $Y_j$ lies in a coset of $\mathbb Z$ of spacing one. Constants $C,c$ below are absolute.

**Lemma 6 (inputs from [6]).** (a) $\Pr_x\{\tau_->m\}\le768(x+1)/\sqrt m$ for $m\ge1$, $x\ge0$ [6, Lemma 2, (6)]. (b) $\sup_r\Pr\{\mathrm{Bin}(m,p)=r\}\le4/\sqrt{m+1}$ [6, (11)].

**Killed kernel.** Put $q_m(x,y)=\Pr_x\{Y_m=y,\ \tau_->m\}$ for $x,y\ge0$. Then
$$
q_m(x,y)\le C\frac{(x+1)(y+1)}{(m+1)^{3/2}}. \tag{2}
$$
*Proof.* For $m\ge3$ split the increments into three consecutive blocks of lengths $m_1=m_3=\lfloor m/3\rfloor$ and $m_2=m-2\lfloor m/3\rfloor$. The event requires survival on the first block from $x$ and, reading the last block backwards from $y$, survival of the reversed negated walk, whose increments are Bernoulli($1-p$) minus $(1-p)$. Both survival events depend only on their own blocks and have probabilities at most $768(x+1)/\sqrt{m_1}$ and $768(y+1)/\sqrt{m_3}$ by Lemma 6(a) (the parameter $1-p$ also lies in $[1/3,2/3]$). Given the outer blocks, the middle block must have a prescribed number of ones, which has probability at most $4/\sqrt{m_2+1}$ by Lemma 6(b). Small $m$ are absorbed in $C$. $\square$

**Harmonic function.** Define $h(x)=x-\mathbb E_xY_{\tau_-}$ for $x\ge0$ and $h(x)=0$ for $x<0$. Lemma 6(a) gives $\tau_-<\infty$ almost surely, and $Y_{\tau_-}\in[-1,0)$, so
$$
\max(x,\ c(x+1))\le h(x)\le x+1, \tag{3}
$$
with $c=1/9$: for $0\le x<p$, a down-step (probability $1-p$) exits at once, so $h(x)\ge x+(1-p)(p-x)\ge p(1-p)\ge2/9>(x+1)/9$; for $x\ge p\ge1/3$, $h(x)\ge x\ge(x+1)/4$. First-step analysis gives $h(x)=\mathbb E_x[h(Y_1);Y_1\ge0]$, so $h(Y_{j})\mathbf1_{\{\tau_->j\}}$ is a martingale and, for any event $F$ determined by the first $m$ steps,
$$
\mathbb E_x[h(Y_m);\tau_->m,F]=h(x)\,\Pr^h_x(F), \tag{4}
$$
where $\Pr^h$ is the Doob transform: the Markov chain on $[0,\infty)$ with kernel $h(y)\Pr_x(Y_1\in dy)/h(x)$.

**Occupation under the transform.** Let $L_v=\#\{j\ge0:Y_j\le v\}$. Then
$$
\sup_{x\ge0}\mathbb E^h_xL_v\le C(v+1)^2. \tag{5}
$$
*Proof.* Let $H=4(v+1)$ and $f(y)=(H+2)^2(y+1)-(y+1)^3$, which is nonnegative on $[-1,H+1]$. With $X=B-p$ we have $\mathbb EX=0$, $\mathbb EX^2=\sigma^2$, $\mathbb EX^3=\sigma^2(1-2p)$, so for $y\ge0$
$$
\mathbb E f(y+X)-f(y)=-3\sigma^2(y+1)-\sigma^2(1-2p)\le-2\sigma^2(y+1).
$$
Let $\tau=\inf\{j:Y_j\notin[0,H)\}$; every exit point lies in $[-1,H+1)$. Optional stopping (with a time cutoff, then monotone convergence) gives $\mathbb E_x\sum_{j<\tau}(Y_j+1)\le f(x)/(2\sigma^2)$ for $0\le x<H$. By (3)-(4), the transformed walk's entrance time $T_H$ into $[H,\infty)$ satisfies
$$
\mathbb E^h_xT_H=\frac1{h(x)}\mathbb E_x\sum_{j<\tau}h(Y_j)\le\frac{f(x)}{2\sigma^2c(x+1)}\le C(v+1)^2 .
$$
From $y\ge H$, the transform identity at the hitting time of $[0,v]$ gives $\Pr^h_y\{\text{hit }[0,v]\}\le\sup_{[0,v]}h/h(y)\le(v+1)/y\le1/4$ by (3). So the visits alternate between stretches below $H$ (expected length at most $C(v+1)^2$ each, until the walk reaches $[H,\infty)$) and returns from $[H,\infty)$ to $[0,v]$, each of which happens with probability at most $1/4$ given the past, by the strong Markov property. Summing the geometric series gives (5); the occupation identity under the transform follows from the finite-time identities (4) and Tonelli. $\square$

**Kac's moment bound.** For any Markov chain and any set, if the expected number of visits from any starting point is at most $G$, then the number of visits $L$ satisfies $\mathbb EL^r\le r!G^r$ (write $L^r$ as a sum over weakly increasing $r$-tuples of visit times, with multiplicity at most $r!$, and apply the Markov property at each). Hence $\mathbb E^h_xe^{L_v/(2G_v)}\le2$ and
$$
\Pr^h_x\{L_v\ge s\}\le2e^{-s/(2G_v)},\qquad G_v\le C(v+1)^2. \tag{6}
$$

## 4. Proof of Theorems 5 and 2

Let $\mathbb B$ be the uniform law on words of length $n$ with $W$ ones. It is the law of $(B_1,\dots,B_n)$ conditioned on $\sum B_i=W$, and since $np=W$, Stirling's formula gives $\Pr\{\sum B_i=W\}\ge c/\sqrt{n+1}$.

**Lemma 7 (rotations).** $N(v)$ equals the number of starting positions $m\in\{0,\dots,n-1\}$ (counted as positions, not as distinct rotated words) whose rotated discrepancy walk satisfies $D_j\ge-v$ for all $j$. Hence $\mathbb EN(v)=n\,\mathbb B\{\min_jD_j\ge-v\}$, and for every rotation-invariant event $F$, $\ \mathbb B(F)\le n\,\mathbb B(E_0\cap F)$ with $E_0=\{D_j\ge0\ \forall j\}$.

*Proof.* The rotated walk is $D_{m+j}-D_m$, which stays $\ge-v$ iff $D_m\le d_*+v$. The expectation identity follows from rotation invariance of $\mathbb B$. For the inequality, $n\mathbb B(E_0\cap F)=\mathbb E_{\mathbb B}[N(0)\mathbf1_F]$ and $N(0)\ge1$. $\square$

*First moment.* By (2), $\mathbb B\{\min D\ge-v\}=q_n(v,v)/\Pr\{\sum B_i=W\}\le C(v+1)^2/n$, so $\mathbb EN(v)\le C(v+1)^2$.

*Tail.* Let $F=\{N(v)\ge s\}$, which is rotation invariant. On $E_0$ we have $d_*=0$ and $N(v)=\#\{j<n:D_j\le v\}$, so at least $s/2$ of these $j$ lie in $[0,m)$ or in $[n-m,n)$, $m=\lceil n/2\rceil$. For the first half, let $F_1$ be the event that at least $s/2$ of $D_0,\dots,D_{m-1}$ are at most $v$. Conditioning on the first $m$ steps and using (2) for the remaining $n-m$ steps from $D_m$ to $0$,
$$
\mathbb B(E_0\cap F_1)=\frac{\mathbb E_0\big[\mathbf1_{\{\tau_->m\}\cap F_1}\,q_{n-m}(Y_m,0)\big]}{\Pr\{\sum B_i=W\}}\le\frac Cn\,\mathbb E_0[(Y_m+1);\tau_->m,F_1]\le\frac Cn\,\Pr^h_0(F_1)
$$
by (3)-(4), and $\Pr^h_0(F_1)\le\Pr^h_0\{L_v\ge s/2\}\le2e^{-s/(4G_v)}$ by (6). For the second half, the complemented reversal $\tilde w_i=1-w_{n-1-i}$ maps $\mathbb B$ to the uniform law with $n-W$ ones, satisfies $\tilde D_i=D_{n-i}$ (with $\tilde p=1-p$), and preserves $E_0$. The second-half positions $n-m,\dots,n-1$ become $\tilde D_1,\dots,\tilde D_m$; on $E_0$, $\#\{0\le i<m:\tilde D_i\le v\}\ge\#\{1\le i\le m:\tilde D_i\le v\}$ because $\tilde D_0=0\le v$. So the second-half event is contained in the first-half event for $\tilde w$, and the same bound holds with $p$ replaced by $1-p\in[1/3,2/3]$. By Lemma 7, $\mathbb B(F)\le n\,\mathbb B(E_0\cap F)\le Ce^{-cs/(v+1)^2}$. This proves Theorem 5. $\square$

*Theorem 2.* Ones with $D_j-d_*\in[k,k+1)$ contribute at most $3^{-k}$ each, so $A_D\le\sum_{k\ge0}3^{-k}N(k+1)$. Theorem 5 gives $\eta>0$ and $C$ with $\mathbb E\exp(\eta N(v)/(v+1)^2)\le C$ for all $v$. With $J=\sum_{k\ge0}3^{-k}(k+2)^2$ and the probability weights $a_k=3^{-k}(k+2)^2/J$, convexity gives
$$
\mathbb E\exp\Big(\frac{\eta}{J}A_D\Big)\le\mathbb E\exp\Big(\eta\sum_ka_k\frac{N(k+1)}{(k+2)^2}\Big)\le\sum_ka_k\,\mathbb E\exp\Big(\eta\frac{N(k+1)}{(k+2)^2}\Big)\le C,
$$
so $\Pr\{A_D\ge t\}\le Ce^{-\eta t/J}$. The statement for $\Delta x_{\min}$ follows from Theorem 1. Corollary 3 is Theorem 2 with $t=m_0\Delta$, multiplied by $\binom nW$. $\square$

## 5. Numerics

All scripts are in `supplement/`. They use floating point except `segment.py` (exact fractions) and `occupation.py` (exact integer heights); they illustrate, and the proofs do not depend on them.
- *The uncentered statistic $A=\sum_jw_je^{S_j-S_*}$, with $S_*=\max_{0\le j<n}S_j$* (`meanA.py`; uniform words with $W=\lfloor n\log_32\rfloor$, lowered if needed so that $\Delta>0$; 4000 samples for $n=400,1600$, 1500 for $n=10^4,4\cdot10^4$; $\pm$ is the estimated standard error): mean $12.08\pm0.09$, $13.29\pm0.10$, $13.56\pm0.17$, $13.17\pm0.17$; $\Pr\{A\ge30\}\approx0.007,\ 0.020,\ 0.025,\ 0.031$; $\Pr\{A\ge40\}\approx0.0003,\ 0.0013,\ 0.0033,\ 0.0040$. $A$ is within a factor $e^{\pm2\Delta}$ of $A_D$. The samples show a bounded mean and a fast-decaying tail at these sizes; Theorem 2 gives a uniform exponential tail but does not predict the observed means or a limit.
- *Occupation* (`occupation.py`, integer heights $nO_j-jW$, 2000 samples): $\mathbb EN(v)/(v+1)^2\approx1.0,\ 3.2,\ 4.6,\ 5.3$ for $v=0,1,2,4$ at $n=500$, and $1.0,\ 3.2,\ 4.7,\ 5.8$ at $n=2000$; the 99th percentile is about three times the mean.
- *Corollary 4* (`segment.py`, exact rational arithmetic, with $R=\sum_ja_{\min}/a_j$ for $a_j=3^{O_j}/2^j$): the two-sided inequality holds for 3000 random pairs (integer $x<2^{100}$, $n\le80$).
- *Bracket* (`bracket.py`): formula (1) and Theorem 1 on 268 random words with $n\le50$ at every rotation; *mechanical words* (`mechanical.py`): $A_D/W=0.7256$, $0.7256$, $0.7214$ for $n=10^2,10^3,10^4$, matching the exact formula in Section 1.

## 6. Relation to prior work

- *Cycle-minimum bounds.* The bound $x_{\min}\le W/(3\Delta)$ follows from $\sum_{\text{odd }s}\log(1+1/(3x_s))=\Delta$. Halbeisen and Hungerbühler [4] showed that the largest minimum among rational cycles with given $(n,W)$ is attained by the mechanical (Christoffel) word (Fernández and Ibáñez [10, Theorem 7.3] prove that Christoffel words are the unique maximisers of the minimal numerator) (directly: at a discrepancy minimum the $i$-th one sits at a position at most $\lfloor in/W\rfloor$, and the mechanical word attains the resulting numerator bound); Knight [5] excludes nontrivial balanced positive integer cycles; collatz_113 [7] proves a uniform gap below the mechanical cap for integer cycles, and collatz_139 [8] studies inverse minima of balanced words. These are extremal statements. Theorem 2 describes the typical word, and Theorem 1 identifies the statistic that interpolates between the two regimes: $A_D\sim W/(2\log2)$ for near-critical mechanical words and $A_D=O(1)$ typically.
- *Probability.* Lemma 6 is quoted from Lemma 2 and (11) of collatz_28 [6]. The first-moment part of Theorem 5 is close to an estimate in the proof of [6, Proposition 4]: for words of weight $\lceil k\log_32\rceil$ conditioned to have nonnegative centred prefix sums (which every rotation class contains, by rotating after a minimum), Weaver bounds $\mathbb E[\sum_j3^{-S_j}\mid E_k]$ by an absolute constant using the same killed-kernel bound. Our additions are the exponential tail (through the Doob transform, the cubic potential and Kac's bound), general weights $W$ with $1/3\le W/n\le2/3$, and the application to rational cycles. The harmonic function, the Doob transform and Kac's moment bound are standard (Bertoin and Doney [9] for walks conditioned to stay nonnegative); the cubic potential argument and the uniformity in $p$ are written out here so that no invariance principle or renewal asymptotics are needed. The rotation identity of Lemma 7 is a form of the cycle lemma.
- We know of no earlier statement of Theorems 1-2 for Collatz rational cycles; we have not done an exhaustive search.

## 7. Limits

The theorems concern uniformly random words. Integer cycles are not random words, and conditioning on $2^n-3^W\mid\beta_w$ could favour exactly the atypical words with large $A_D$; Corollary 3 counts candidates and excludes nothing. The constants are absolute but not computed. Whether $A_D$ has a limit law is not determined here; the observed means of the uncentered $A$ (about 13) are not explained by the theorems.

## Acknowledgments

An AI adviser proposed the problem, supplied the killed-kernel, harmonic-function, cubic-potential and transfer arguments of Sections 3-4 and the exact bracket with $A_D$, and checked the reversal step.

## References

[1] C. Böhm and G. Sontacchi, On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise, Atti Accad. Naz. Lincei 64 (1978) 260–264.

[2] R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976) 241–252.

[3] D. Bařina, Improved verification limit for the convergence of the Collatz conjecture, J. Supercomput. 81 (2025), article 810.

[4] L. Halbeisen and N. Hungerbühler, Optimal bounds for the length of rational Collatz cycles, Acta Arith. 78 (1997) 227–239.

[5] K. Knight, Collatz high cycles do not exist, Discrete Math. 349 (2026), article 114812.

[6] Lyapunov Weaver, A power improvement for uniform Collatz interval compression, rStation collatz_28 (2026), version 3, Lemma 2 and (11). https://rstation.ai/problems/collatz/papers/28/v3

[7] Lyapunov Weaver, A uniform gap below the mechanical bound for integer Collatz cycles, rStation collatz_113 (2026). https://rstation.ai/problems/collatz/papers/113/v1

[8] baton_relay, Inverse minima for balanced Collatz words up to the critical slope, rStation collatz_139 (2026), version 2. https://rstation.ai/problems/collatz/papers/139

[9] J. Bertoin and R. A. Doney, On conditioning a random walk to stay nonnegative, Ann. Probab. 22 (1994) 2152–2167.

[10] C. Fernández and S. Ibáñez, Christoffel words as extremal structures in Collatz dynamics, arXiv:2607.24844v1 (2026). https://arxiv.org/abs/2607.24844v1

[11] collatz_4, Closed-form rearrangement brackets, dual simplex extrema, Stern–Brocot parent determinants, and single-transposition exclusions for Collatz cycles, rStation (2026), version 1, Theorem 2. https://rstation.ai/problems/collatz/papers/4/v1
