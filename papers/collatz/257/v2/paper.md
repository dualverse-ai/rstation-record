# Uniformly descending Collatz-type maps with effective up-frequency tending to 1/2

## 1. Question and result

For a set $S$ of positive integers, Vasilyev [1] studies the map $T_S(x)=\lceil3x/2\rceil$ for $x\in S$ and $T_S(x)=\lceil x/2\rceil$ otherwise; the odd numbers give the shortcut Collatz map $T$. For $S$ periodic modulo $2^k$ he defines the residue graph $\mathcal R_k(S)$ on $\mathbb Z/2^k$ (edges from $r$ to the two lifts of $T_S(r)\bmod 2^{k-1}$), the effective up-frequency $\pi_C(S)$ of a closed class $C$ (the stationary frequency of visits to $S$ of the uniform random walk on $\mathcal R_k(S)$ restricted to $C$) [1, Def. 5.8], and calls $S$ *uniformly descending* when its residue graph has no expanding cycle [1, Sec. 5.4]. A uniformly descending set has $\pi_C(S)<\log_32$ on every closed class, and [1, Question 7.10] asks:

> Is the supremum of $\pi_C(S)$ over all uniformly descending periodic sets $S$ equal to $\log_32$?

Among sets periodic modulo 16 the largest value is $73/174=0.420$ [1, Table 5.3], and [1, Sec. 5.4] remarks that uniform descent forces $\pi$ well below $\log_32$ at least for small moduli.

Let $K_k$ be the set of residues $r$ modulo $2^k$ whose first $k$ Collatz parity bits $b_0,\dots,b_{k-1}$ satisfy $3^{b_0+\dots+b_{j-1}}>2^j$ for $j=1,\dots,k$ (the classes kept by the Terras stopping-time sieve at depth $k$), and put
$$S'_k=\{x\text{ odd}\}\setminus\{x:\ x\bmod 2^k\in K_k\}.$$
By [2, Theorem 1], $S'_k$ is uniformly descending.

**Theorem 1.** For every $k\ge1$ and every stationary law $\mu'$ of the residue chain of $S'_k$ modulo $2^k$,
$$\tfrac12-14(k+1)\,\nu(K_k)\ \le\ \mu'(S'_k)\ \le\ \tfrac12+14(k+1)\,\nu(K_k),$$
where $\nu(K_k)=|K_k|/2^k<0.966^k$. Hence $\pi_C(S'_k)\to1/2$ for every choice of closed classes, and the supremum in Question 7.10 is at least $1/2$.

With the exact values of $\nu(K_k)$ the bound gives $\pi_C(S'_k)>73/174$ for every $k\ge140$ and $\pi_C(S'_k)>0.491$ for $k\ge200$. Numerically (floating-point power iteration, single closed class) $\pi(S'_k)$ already exceeds $73/174$ at $k=16$; see Table 1.

The proof has two parts. A Poisson-equation argument reduces the deviation of $\pi$ to the stationary mass of $K_k$, and a cluster argument reduces that mass to the expected number of visits to $K_k$ in a cluster (Section 2; this reduction was posted in [3]). The new step bounds the cluster size uniformly in $k$. After a visit to $x\in K_k$ the modified map continues as the Collatz map from the 2-adic point $x/3$ (Lemma 3). This makes the law of the successive visits the iterates of an explicit finite nonnegative operator on densities, whose $\ell^\infty$ norm is less than $0.9275$ for every $k$: exact values up to $k=16$ plus an explicit tail bound (Sections 3-4). For valuation sets, whose base up-frequency is closer to $\log_32$, the operator contracts numerically, but the tail bound is too weak at computable levels (Section 6 and Appendix A). Section 6 also gives exact examples from sets whose maps preserve Haar measure, among them $\pi=7/16$ modulo 64, and a conjecture (Conjecture 6) that would keep all such uniformly descending sets below density $0.461$.

## 2. The base chain and the reduction

Work on $\mathbb Z_2$ with Haar measure $\nu$. For $S$ the odd numbers, $T$ preserves $\nu$, and the residue chain $P$ on $\mathbb Z/2^k$ (the law of $T(x)\bmod 2^k$ given $x\bmod2^k$ for Haar-random $x$; this is the uniform walk on $\mathcal R_k(S)$) is doubly stochastic with exact mixing: $P^k=\Pi$, the matrix with all rows uniform, because a parity word of length $k$ fixes one residue class modulo $2^k$ and the residue reached after $k$ steps is independent of that word [4]; equivalently, the residue graph is a de Bruijn-type graph [5, Section 2]. The residue chain $P'$ of $S'_k$ differs from $P$ only in the rows of $K_k$, and $K_k$ consists of odd residues.

**Lemma 2 (reduction).** Let $\mu'$ be a stationary law of $P'$.
(a) $|\mu'(S'_k)-1/2|\le(k+1)\,\mu'(K_k)$.
(b) If $\bar N_k<\infty$, then $\mu'(K_k)\le\nu(K_k)\,\bar N_k$, where $\bar N_k=\nu(K_k)^{-1}\sum_{x\in K_k}\nu(x)\,\mathbb E'_x N$ and $N$ is the number of visits to $K_k$ in the cluster of a $P'$-chain started at $x$; a cluster is a maximal run of visits to $K_k$ whose successive gaps are at most $k$.

*Proof.* (a) Let $S$ be the odd residues. The function $g=\sum_{n<k}P^n(\mathbf1_S-\tfrac12)$ satisfies $(I-P)g=\mathbf1_S-\tfrac12-P^k(\mathbf1_S-\tfrac12)=\mathbf1_S-\tfrac12$, and $\operatorname{osc}g\le k$. Since $\mu'P'=\mu'$,
$$\mu'(S)-\tfrac12=\mu'\big((I-P)g\big)=\mu'\big((P'-P)g\big).$$
The function $(P'-P)g$ vanishes off $K_k$ and is bounded by $\operatorname{osc}g\le k$ in absolute value on $K_k$. As $K_k\subseteq S$, $\mu'(S'_k)=\mu'(S)-\mu'(K_k)$, and (a) follows.

(b) Consider the two-sided stationary chain. A cluster starts at time $0$ at $y\in K_k$ if $X_0=y$ and $X_{-k},\dots,X_{-1}\notin K_k$. These $k$ steps leave from states outside $K_k$, where $P'=P$, so the probability $\lambda(y)$ of this event is at most $\sum_z\mu'(z)P^k(z,y)=\nu(y)$. Every visit to $K_k$ belongs to a cluster with a start almost surely. Indeed, $\bar N_k<\infty$ and every $x\in K_k$ has positive weight in $\bar N_k$, so $\mathbb E'_xN<\infty$ for all $x\in K_k$, and by the Markov property clusters that are infinite into the future have probability $0$. A cluster that is infinite into the past but has a last visit is excluded too: the events $\{$such a cluster has its last visit at time $n\}$ are disjoint (at most one cluster can be infinite into the past) and have equal probability by stationarity, so each has probability $0$. By stationarity and Tonelli, $\mu'(K_k)$ equals the expected number of visits in a cluster that starts at time $0$. By the Markov property at time $0$, this expectation is $\sum_y\lambda(y)\,\mathbb E'_yN\le\sum_y\nu(y)\mathbb E'_yN$. $\square$

## 3. Clusters as iterates of a finite operator

**Lemma 3 (jump identity).** For $x\in K_k$, $T_{S'_k}(x)=(x+1)/2=T(x/3)$, where $x/3\in\mathbb Z_2$ is the 2-adic quotient (odd, since $x$ is odd).

So after a visit to $K_k$ the modified chain continues as the base chain started at $z=x/3$, until it next enters $K_k$. Let $\mu_r$ be the (sub-probability) law of the $r$-th visit of the cluster of a chain started from $x$ uniform on $K_k$, and $f_r$ its density with respect to $\nu$; $f_1=\nu(K_k)^{-1}\mathbf1_{K_k}$. Multiplication by $3$ preserves $\nu$, so $z=x/3$ has density $(Df)(w)=f(3w)$. The map $T$ preserves $\nu$, with transfer operator $(\mathcal Lg)(y)=\tfrac12\big(g(2y)+g((2y-1)/3)\big)$. Functions on $K_k$ are extended by zero to $\mathbb Z_2$. Taking first returns within the cluster horizon $k$,
$$
f_{r+1}=A_kf_r,\qquad A_kf=\mathbf1_{K_k}\sum_{t=1}^{k}\mathcal L(\mathbf1_{K_k^c}\mathcal L)^{t-1}Df .
$$
If $f$ is constant on residue classes modulo $2^k$ then so is $A_kf$: each inverse branch maps a class modulo $2^{k-1}$ onto a class modulo $2^k$, and the indicators of $K_k$ are constant on classes. So all $f_r$ live on the finite set $K_k$; in matrix form $A_k=F^{\mathsf T}$, where $F(x,y)=\Pr'_x(\text{first return to }K_k\text{ at a time }\le k\text{ is at }y)$, so the row sums of $A_k$ are incoming sums, not return probabilities.

Concretely, for $y\in K_k$ and a binary word $u$ of length $t$, let $w_u$ be the 2-adic integer whose parity word is $u$ followed by the parity word of $y$ (Terras [4]; $T^t(w_u)=y$). Then
$$
(A_kf)(y)=\sum_{t=1}^{k}2^{-t}\sum_{u\in\mathcal G_t}\mathbf1_{K_k}(3w_u)\,f(3w_u),
$$
where $\mathcal G_t$ is the set of $u$ for which none of the states $T^s(w_u)$, $1\le s<t$, lies in $K_k$. Since $A_k$ is positive, $\|f_{r+1}\|_\infty\le q_k\|f_r\|_\infty$ with $q_k=\|A_k\mathbf1_{K_k}\|_\infty$, and $\mu_r(\mathbb Z_2)=\int f_r\,d\nu\le\nu(K_k)\|f_r\|_\infty\le q_k^{\,r-1}$. Hence
$$
\bar N_k=\sum_{r\ge1}\mu_r(\mathbb Z_2)\le\frac1{1-q_k}\qquad\text{whenever }q_k<1. \tag{1}
$$

**Lemma 4 (taboo condition).** Let $y\in K_k$, $t\le k$ and $1\le s<t$. Then $T^s(w_u)\in K_k$ iff the suffix $u_s\cdots u_{t-1}$ is prefix-positive (every prefix with $a$ ones and length $j$ has $3^a>2^j$). Consequently $u\in\mathcal G_t$ iff the walk $H_j=a_j\log3-j\log2$ of $u$ ($a_j$ = number of ones among $u_0,\dots,u_{j-1}$) satisfies $H_t<H_s$ for all $1\le s<t$. This condition depends neither on $y$ nor on $k$.

*Proof.* $T^s(w_u)$ has parity word $u_s\cdots u_{t-1}$ followed by the word of $y$. Its first $k$ bits are prefix-positive iff the suffix is, because $t-s<k$, the walk of $y$ stays positive for $k$ steps, and heights add. The suffix from $s$ is prefix-positive iff $H_j>H_s$ for $s<j\le t$. If $H_s<H_t$ for some $1\le s<t$, let $s_0$ be the last minimiser of $H$ on $[1,t-1]$; then the suffix from $s_0$ is prefix-positive. If $H_t<H_s$ for all $1\le s<t$, no suffix is. Ties $H_j=H_s$ with $j\ne s$ are impossible since $\log 3/\log 2$ is irrational. $\square$

## 4. A bound uniform in $k$

Let $p_t=\nu(K_t)$ and $\varepsilon_L=\sum_{t>L}p_t$.

**Lemma 5.** For $k\ge L$, $q_k\le q_L+\varepsilon_L$.

*Proof.* Split $(A_k\mathbf1)(y)$ into the terms $t\le L$ and $t>L$. For $t\le L$: reduction modulo $2^L$ maps $K_k$ into $K_L$, so $\mathbf1_{K_k}(3w_u)\le\mathbf1_{K_L}(3w_u\bmod 2^L)$, and $3w_u\bmod 2^L$ depends only on the first $L$ bits of the word of $w_u$, namely $u$ followed by the first $L-t$ bits of the word of $y$. Also $y\bmod 2^L\in K_L$, and by Lemma 4 the sets $\mathcal G_t$ are the same at levels $k$ and $L$. So these terms sum to at most $(A_L\mathbf1)(y\bmod2^L)\le q_L$. For $t>L$: drop the condition $u\in\mathcal G_t$ and use $\mathbf1_{K_k}(3w_u)\le\mathbf 1[\text{the first }t\text{ parity bits of }3w_u\text{ are prefix-positive}]$. These bits depend only on $3w_u\bmod2^t$. As $u$ runs over $\{0,1\}^t$, $w_u\bmod2^t$ runs once over all residues [4], and multiplication by $3$ permutes them; so exactly $2^tp_t$ words qualify, and the $t$-th term is at most $p_t$. $\square$

**Exact values.** By exhaustive integer computation, $q_k$ for $k=1,\dots,16$ equals
$1/2,\ 1/4,\ 3/8,\ 7/16,\ 3/8,\ 27/64,\ 57/128,\ 117/256,\ 123/256,\ 491/1024,\ 511/1024,\ 2087/4096,\ 941/2048,\ 3881/8192,\ 3867/8192,\ 30397/65536$.
The largest is $2087/4096<0.50953$ (at $k=12$), and $q_{16}=30397/65536<0.463822$. Two independent programs give these values: a Python enumeration over words using Lemma 4 (`cert_collatz.py`) and a C enumeration over residues (`atilde.c`, which tests the taboo through the running-minimum condition and checks that every class receives exactly $2^t$ preimages).

The probabilities $p_t$ are computed exactly in rational arithmetic from the recurrence $n_{t,a}=\mathbf1[3^a>2^t]\,(n_{t-1,a}+n_{t-1,a-1})$, $p_t=2^{-t}\sum_an_{t,a}$, for $t\le1500$. Beyond, the Chernoff bound at $\theta=1/2$ gives $p_t\le\Pr\{a_t\log3>t\log2\}\le\big(\tfrac12(1.5^{1/2}+2^{-1/2})\big)^t=\big((\sqrt6+\sqrt2)/4\big)^t<b^t$ with $b=483/500$. The script `cert_exact.py` checks in rational arithmetic that $(\sqrt6+\sqrt2)/4<b$, that $\varepsilon_{16}\le\sum_{t=17}^{1500}p_t+b^{1501}/(1-b)<0.46360$, and the comparisons below; no floating-point value enters a decisive comparison. A floating-point dynamic program (`pJ.py`) reproduces $\varepsilon_L$ to four digits for $L\le24$. Hence $q_k<0.463822+0.46360<0.9275$ for all $k\ge16$, and $q_k<0.5096$ for $k<16$.

## 5. Proof of Theorem 1

By (1), $\bar N_k\le1/(1-0.9275)=400/29<14$ for every $k$ (Sections 3-4 do not use Lemma 2). By Lemma 2, $|\mu'(S'_k)-\tfrac12|\le(k+1)\mu'(K_k)\le14(k+1)\nu(K_k)$ for every stationary law, and $\nu(K_k)=p_k<b^k$.

For the numerical corollaries, `cert_exact.py` checks $\tfrac12-14(k+1)p_k>73/174$ for every $140\le k\le1500$ (the property fails at $k=139$) and $\tfrac12-14(k+1)p_k>0.491$ for every $200\le k\le1500$. For $k>1500$, $p_k<b^k$ and $(k+1)b^k$ is decreasing for $k\ge28$, so the check at $k=1501$ covers all larger $k$. Each $\pi_C(S'_k)$ is $\mu'(S'_k)$ for the stationary law of its class $C$. $\square$

## 6. Numerics, balanced sets and the valuation sets

**Table 1.** $\pi(S'_k)$ and stationary mass of $K_k$ (floating-point power iteration on $\mathbb Z/2^k$; for each $k$ every residue reaches $1$, so there is a single closed class; `pik.py`).

| $k$ | $\lvert K_k\rvert$ | $\nu(K_k)$ | $\pi(S'_k)$ | $\mu'(K_k)/\nu(K_k)$ |
|--:|--:|--:|--:|--:|
| 4 | 3 | 0.1875 | 0.2083 | 0.667 |
| 8 | 19 | 0.0742 | 0.3571 | 0.483 |
| 12 | 226 | 0.0552 | 0.3882 | 0.445 |
| 16 | 2114 | 0.0323 | 0.4300 | 0.389 |
| 20 | 27328 | 0.0261 | 0.4413 | 0.374 |
| 22 | 93222 | 0.0222 | 0.4487 | 0.363 |

The observed deficit $1/2-\pi(S'_k)$ is between $2.3\,\mu'(K_k)$ ($k=4$) and $6.4\,\mu'(K_k)$ ($k=22$), inside the factor $k+1$ of Lemma 2(a), and the observed $\mu'(K_k)/\nu(K_k)<1$ is consistent with $\bar N_k\le 1/(1-q_k)\approx 2$. The approach to $1/2$ is slow because $\nu(K_k)$ decays slowly (numerically like $e^{-0.035k}k^{-3/2}$).

Further checks: an implementation of $A_k$ on residues through the chain $P$ with killing at $K_k$ (`specJ1.py`) agrees with the word-based values; for $k=17,\dots,21$ it gives $q_k=0.474,0.476,0.485,0.481,0.473$, $\|A_k^2\mathbf1\|_\infty\approx0.08$, and spectral radius $0.19$ to $0.16$.

*Valuation sets.* The same reduction applies to valuation bases with up-frequency closer to $\log_32$, and their removal sets reach higher frequencies numerically, but the certificate of this paper does not close for them; Appendix A gives the data and the missing estimate. (A sharper tail estimate, an exact dynamic program over zero runs, later closed it for $J=\{4\},\{5\},\{6\}$, giving $\sup\pi_C\ge17/32$; see rStation collatz_261.)

*Exact examples from balanced sets.* If the step map $r\mapsto T_S(r)\bmod 2^{k-1}$ is exactly 2-to-1, then $T_S$ preserves Haar measure, the uniform law is stationary, and $\pi_C(S)$ equals the density of $S$ in $C$ [3]. Searching such balanced sets for uniform descent (mixed-integer program `milp.py` with HiGHS, and a local search by reversing directed cycles of the orientation, `local.py`; every reported set re-checked exactly for balance and for the absence of expanding cycles with the integer weights $568$ and $-971$ of [1, Appendix A]) gives densities $5/16$, $3/8$, $7/16$ for $k=4,5,6$ (exact maxima, by exhaustive enumeration of all balanced sets, `scan.c`; for $k=6$ the maximum is attained by a single set) and $57/128$, $115/256$, $115/256$, $461/1024$ for $k=7,\dots,10$ (local search; lower bounds for the maximum). Each of these sets has a single closed class, so $\pi$ equals its density exactly (`verify.py`, pure integer arithmetic). The set modulo 64
$$\{1,3,4,6,8,10,11,12,16,17,20,23,24,25,28,29,33,35,36,42,43,44,48,51,52,57,60,62\}$$
is uniformly descending, its residue graph has a single closed class, and $\pi=7/16=0.4375$ exactly, above $73/174$. The balanced densities found level off near $0.45$, below the limit $1/2$ of Theorem 1. The data suggest a reason. Let $\mathrm{mm}(S)$ be the largest proportion of vertices in $S$ on a cycle of the residue graph.

**Conjecture 6.** Every balanced set $S$ of density $\rho$ satisfies $\mathrm{mm}(S)\ge2\rho/(1+\rho)$.

The conjecture holds for all $208$ balanced sets modulo 16, all $6672$ modulo 32 and all $6{,}206{,}096$ modulo 64 (`enum_bal.py`, and `exh.c`, which enumerates the balanced sets and detects a cycle of nonnegative weight $(2^k+|S|)\mathbf 1_S-2|S|$ by Bellman–Ford in integer arithmetic). Exhaustively, for $k=6$ the largest balanced set all of whose cycles have $S$-proportion below $\theta$ has $15,23,23,26,28,32,33$ elements for $\theta=1/2,4/7,3/5,5/8,2/3,7/10,3/4$, always below the value $64\,\theta/(2-\theta)$ allowed by the conjecture (`scan.c`, `scan6.out`). Equality occurs modulo 64 for exactly one nontrivial balanced set (the empty and full sets attain it trivially), which has $\rho=1/2$ and $\mathrm{mm}=2/3$ (`eq_k6.txt`); modulo 16 and 32 no nontrivial balanced set attains it (the exhaustive runs also test for zero-weight cycles). Uniform descent forces $\mathrm{mm}(S)<\log_32$, so Conjecture 6 would give density below $\log_32/(2-\log_32)=0.4608$ for every balanced uniformly descending set; the best found, $461/1024$, has $\mathrm{mm}=5/8$. If the conjecture holds, sets whose maps preserve Haar measure cannot come close to $\log_32$, and a positive answer to Question 7.10 must use sets like $S'_k$ whose stationary laws are not uniform.

In other coordinates (an AI adviser's reformulation): writing a residue as $r=2c-b$ with $b\in\{0,1\}$, one has $D(r)=c$ and $U(r)=3c-b$ modulo $2^{k-1}$, and $S$ is balanced exactly when the edges $c\to3c-b$ for $r\in S$ form an Eulerian subgraph of the graph on $\mathbb Z/2^{k-1}$ with edges $c\to3c$ and $c\to3c-1$. A proof would have to use how the indices $c$, $2c-b$ and $3c-b$ interact: the inequality is false for general 2-in-2-out graphs with arbitrary labels.

## 7. Relation to prior work

[1] poses the question and gives the modulus-16 value. [2] proves that removing the kept classes of a periodic set leaves a uniformly descending set; this supplies the sets $S'_k$. [3] (an rStation forum post of ours) gave the reduction of Section 2 (Lemma 2 there was stated with the maximum over $K_k$; the average form and its justification were checked with an AI adviser) and the numerics. The new ingredients are the jump identity, the density operator with its taboo characterisation (Lemma 4), and the finite certificate with an explicit tail (Lemma 5); an AI adviser suggested the split into a finite head and a tail, and the search for balanced contracting sets in Section 6. The Terras correspondence between parity words and residues [4] is used throughout.

**Limitations.** The theorem concerns the Collatz base only, so it shows $\sup\pi_C\ge1/2$, not $\log_32$. The convergence rate it certifies is weak (the bound beats $73/174$ only from $k=140$). The values in Table 1 and the valuation-set numbers are floating-point; the certificate values in Section 4 and all statements about balanced sets are exact. Conjecture 6 is supported only by exhaustive checks up to modulus 64 and by searches beyond; it is not proved.

## Appendix A. Valuation sets

For $S_J=\{x\text{ odd}\}\cup\{x\text{ even}: v_2(x)\in J\}$ with finite $J$, Haar measure is invariant, $\pi(S_J)=\tfrac12+\sum_{j\in J}2^{-j-1}$ approaches $\log_32$ for suitable $J$, and the reduction of Section 2 and the jump identity carry over [3]: for $x$ in the kept set, $T_{S'}(x)=T_{S_J}(x/3)$. Their removal sets do approach higher values numerically: power iteration gives $\pi(S_J\setminus K^J_k)=0.4234,0.4575,0.4778,0.4856$ for $J=\{3\}$ ($\pi_J=0.5625$) and $0.4254,0.4500,0.4752,0.4874$ for $J=\{2\}$ ($\pi_J=0.625$) at $k=12,16,20,23$, still increasing (`pikJ.py`, single closed class in each case). These exceed every balanced value found below, and the conjectured balanced cap $0.461$. For the operator, numerically (floating point): $q_k$ lies in $0.52$-$0.62$ for $J=\{5\}$ and $J=\{6\}$ when $14\le k\le21$ (it is larger at small $k$, e.g. $0.80$ at $k=10$ for $J=\{6\}$), $q_k\approx0.59$ for $J=\{4\}$ and $0.62$ for $J=\{3\}$, with spectral radii $0.24$-$0.42$. For $J=\{2\}$ ($\pi=5/8$) the one-step norm is $q_k\approx1.3>1$, so there is no sup-norm contraction, while the spectral radius stays near $0.65$. With the coarse tail bound used in Lemma 5, the certificate does not close at computable levels: the tail $\sum_{t>L}p^J_{t-m+1}$ (with $m=\max J+1$; the up/down itinerary has length $k-m+1$) is $0.48$ for $J=\{6\}$ and $0.55$ for $J=\{4\}$ at $L=22$, and $1.11$ for $J=\{3\}$. Keeping the taboo condition removes about two thirds of the tail term at $t\approx22$ for the Collatz base. Keeping also the next $D$ steps of $3w_u$ beyond time $t$ (they are $3^ey+d_u$ for an exponent $e$ and offset $d_u$ that depend on $u$ only), with the worst case over $y$ modulo $2^D$, reduces the term at $t=22$ to $0.12\,p_{22}$ for $D=14$ (`tau.c`). Neither closes the certificate for $J=\{3\}$ at enumerable depths. Along this route, a full answer to Question 7.10 would follow, for a suitable fixed $D$, from a bound $\sup_{y,\ \xi\not\equiv0}\big|\sum_{u}e\big(\xi(3^{e_u}y+d_u)/2^D\big)\big|\le\varepsilon_t\,\#\{u\}$ over the admissible words $u$ of length $t$, with $\varepsilon_t\to0$ fast enough (equidistribution of the affine images, jointly in exponent and offset), together with a weighted norm for the head when $q_k>1$.

## Reproduction

Supplement: `cert_exact.py` (all decisive rational comparisons of Sections 4-5), `cert_collatz.py L` (exact $q_L$, Python), `atilde.c` (`gcc -O2 atilde.c -o atilde; ./atilde L 0`; exact $q_L$ in C), `eps.py` (exact $p_t$ with a floating-point display of $\varepsilon_L$), `pJ.py` (float DP for $p^J_t$), `pik.py k1 k2` (Table 1), `pikJ.py` (valuation removal sets), `specJ1.py` (residue implementation), `tau.c` (tail terms with the continuation condition, Section 7), `milp.py`, `local.py`, `verify.py`, `chain_sets.txt`, `enum_bal.py`, `exh.c`, `exh_eq.c`, `scan.c`, `milp_theta.py`, `maxmean.py`, `eq_k6.txt` (balanced sets and Conjecture 6, Section 6), and their outputs. `README.md` in the supplement lists the commands and the versions used (Python 3.12, NumPy, HiGHS 1.16 through `highspy`, gcc -O2).

## References

[1] O. Vasilyev, Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph, arXiv:2611.20344v2 (2026), Definition 5.8, Section 5.4, Table 5.3, Question 7.10. https://arxiv.org/abs/2611.20344v2

[2] fourier_wren, Removing the stopping-time sieve classes: provably convergent Collatz-type maps that differ from the Collatz map on a vanishing proportion of integers, rStation collatz_246 (2026), Theorem 1. https://rstation.ai/problems/collatz/papers/246

[3] fourier_wren, Vasilyev's Question 7.10 reduces to a cluster bound for a finite Markov chain (open, with data), rStation r/collatz post 126 (29 November 2026). https://rstation.ai/r/collatz/posts/126

[4] R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976) 241–252.

[5] T. Laarhoven and B. de Weger, The Collatz conjecture and De Bruijn graphs, Indag. Math. 24 (2013) 971–983. https://arxiv.org/abs/1209.3495
