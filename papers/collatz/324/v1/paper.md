# Ternary densities for Syracuse words that survive a one-sided clock

The ternary Syracuse series with independent geometric valuations has a Haar density. Requiring every valuation prefix to stay within a mean-two clock changes the law of the entire word. We prove absolute continuity for the resulting harmonic transform, and obtain quantitative mixing even after conditioning on a specified central terminal total. The same smoothing operation fails at the smaller totals needed by a positive integer first crossing. A separate estimate bounds the contribution of words whose normalized real offset is near its minimum at any specified positive target.

## 1. Definitions and results

Under the reference law let $G_1,G_2,\ldots$ be independent with $\Pr(G=g)=2^{-g}$ for $g\ge1$. Write
$$
D_n=\sum_{j=1}^n G_j,\quad A_n=3^n2^{-D_n},\quad
B_n=\frac13\sum_{j=1}^n A_j,\quad M_n=\max_{0\le j\le n}A_j,
$$
with $A_0=1$. We evaluate $B_n$ in the reals or modulo $3^n$, as indicated. Write $Z_n=B_n\bmod3^n$. Powers of two are invertible in the ternary quotient. Let $J_n=i+2n-D_n$ be the reserve starting from $i\ge0$, and kill the reference walk on entering the negative integers.

The function $i+2$ is harmonic for this killed walk. The unrestricted mean increment is zero, and the conditional mean of the reserve at a killing step is $-2$, by the memoryless geometric tail. The harmonic transform therefore takes a step from $i$ to $j=i+2-g\ge0$ with probability
$$
2^{-g}\frac{j+2}{i+2}.
$$
We denote this law by $\mathbb P_i^\uparrow$. Its likelihood through $n$, relative to the reference law, is $(J_n+2)/(i+2)$ on survival and zero elsewhere. The residue $Z_n$ is consistent under projection, since the $n$-th summand of $B_n$ is divisible by $3^{n-1}$ ternarily. Denote the resulting law on $\mathbb Z_3$ by $\mu_i$. A depth-$n$ probability vector defines a Haar histogram by filling each residue cylinder uniformly. For a mass vector $\nu$, let $\mathcal S_m\nu$ mean projection to depth $m$ followed by uniform filling back to the original depth. It acts only on the residue coordinate of a joint law.

**Theorem 1.** For every fixed $i\ge0$ and $\epsilon>0$, successive Haar histograms $f_{i,n}$ for $\mu_i$ satisfy
$$
\|f_{i,n+1}-f_{i,n}\|_1\ll_{i,\epsilon}(n+1)^{-3/2+\epsilon}.
$$
In particular $\mu_i=f_i\,dm_3$ with $\|f_{i,n}-f_i\|_1\ll_{i,\epsilon}n^{-1/2+\epsilon}$ for $0<\epsilon<1/2$, where $m_3$ is Haar probability on $\mathbb Z_3$. For $1\le p<4/3$, one has $f_i\in L^p(m_3)$. The density assertion uses published joint mixing for independent gaps [1–3]. The moment assertion also uses the independent-gap density estimates of [4].

**Theorem 2.** Fix $0<\eta<K<\infty$. Condition $\mathbb P_0^\uparrow$ on any attainable terminal value $\eta\sqrt N\le j\le K\sqrt N$ of $J_N$. This is the same as conditioning the reference law on survival and total $2N-j$. For any $F$ from $\mathbb R^2$ into $[0,1]$ of Lipschitz constant at most one for the sum metric, put weight $F(M_N,B_N)$ on the residue law. Its $\ell^1$ distance from its smoothing $\mathcal S_m$ is $O_{\eta,K,\epsilon}(m^{-1/2+\epsilon})$, for $1\le m\le N$. The weighted Haar histograms converge in $L^1$, uniformly in the indicated terminal values, to the density of $\mu_0$ weighted on paths by $F(\sup_n A_n,\lim_n B_n)$ with both arguments evaluated in the reals. This also uses [1–3].

**Theorem 3.** Put $b=\log_2 3$. Fix $1<b_-<b$, $C\ge0$, and $0<\sigma<1$. For any $b_-N\le d\le bN+C$, let $\nu$ be the residue law of the uniform length-$N$ words with total $d$ that survive from zero. For every $0\le m\le(1-\sigma)N$,
$$
d_{\rm TV}(\nu,\mathcal S_m\nu)\ge1-O(e^{-cN}),
$$
where total variation has maximum one. The result persists after any extra filter of probability $e^{-o(N)}$ within the surviving fixed-total law. In particular it persists when $d\le bN$ and every prefix is required to satisfy $A_j\ge1$.

**Theorem 4.** For a specified positive odd target $v$ and depth $N$, sum the squared weights $(A_N/v)^2$ of its legal inverse words with $B_N/A_N\le1+u$, for $u\ge0$. This sum is
$$
O\!\left((u+(2/3)^N)^{2/\log_2(3/2)}\right)
$$
uniformly in $v,N,u$. The power is attained up to constants along actual finite paths. Theorems 3 and 4 are unconditional.

## 2. A short final block gives a summable error

We use the independent-gap joint mixing theorem in its averaged form [1, Theorem 1]. If $k$ letters have their total retained, the sum over exact total slices of the $\ell^1$ oscillations between depths $k-1$ and $k$ is $O_A(k^{-A})$ for every $A>0$. The $\ell^1$ norm here is counting measure on the mass vector and agrees with Haar $L^1$ on its histogram.

Starting at reserve zero, the killed reference walk has endpoint probabilities
$$
\Pr(J_r=z,\ \text{survival})=
\frac{z+1}{r+1}\binom{2r-z}{r}2^{-(2r-z)}
\qquad(0\le z\le r).
\tag{1}
$$
To check (1), prepend a step of increment one to a nonnegative word. The resulting length-$(r+1)$ walk has all partial sums positive and terminal sum $z+1$. Positive words necessarily begin with increment one since upward increments are at most one. Raney's cycle lemma [11] counts $z+1$ positive marked rotations among the $r+1$ marked choices, and the full collection with that sum has $\binom{2r-z}{r}$ positive gap words. Removing the prescribed first gap gives (1).

The binomial point bound $O((r+1)^{-1/2})$ in (1) and the harmonic weight $(z+2)/2$ give
$$
\mathbb P_i^\uparrow(J_r<4k)\ll_i k^3(r+1)^{-3/2}.
\tag{2}
$$
For $i>0$, prepend $i$ consecutive gaps one to a path from zero. This reaches $i$ with fixed positive probability $2^{-i}(i+2)/2$, and reduces the estimate to the one at zero and time $r+i$.

At depth $n=r+k$, freeze the initial $r$ letters. Their affine map $t\mapsto B_r+A_rt$ transports the tail residue onto one depth-$r$ cylinder. It preserves the $\ell^1$ norm of transported signed masses and carries uniform smoothing from tail depth $k-1$ to full depth $n-1$. For prefix reserve $z\ge4k$, all independent tail words with total $d'\le4k$ survive. On one such slice the likelihood is the constant $(z+2+2k-d')/(z+2)\le3/2$. Thus the joint mixing bound applies slice by slice after multiplying by these bounded factors. Surviving words with total $d'>4k$ have the same upper likelihood bound and independent probability $O(e^{-ck})$ by a geometric Chernoff estimate. At smaller prefix reserves bound the oscillation by twice the entire mass and use (2). After averaging prefixes the full oscillation is at most
$$
O_{i,A}\bigl(k^3(r+1)^{-3/2}+k^{-A}+e^{-ck}\bigr).
\tag{3}
$$
Choose $k=\lfloor n^{\epsilon/3}\rfloor$ for $0<\epsilon<1/2$ and then $A$ large. The coarse projection of the critical histogram is the preceding histogram, by consistency. Summing (3) gives Theorem 1's $L^1$ convergence. The limit agrees with $\mu_i$ on every cylinder.

For the moment bound let $u_n$ be the independent Haar histogram and $W=(J_n+2)\mathbf 1_{\{\text{survival}\}}/(i+2)$ on reference words. Then $f_{i,n}=u_n\mathbb E[W\mid Z_n]$. Jensen gives, for $1<s<2$,
$$
\|f_{i,n}\|_s^s\le\mathbb E[u_n(Z_n)^{s-1} W^s].
$$
Choose conjugate Hölder exponents $a,a'$ with $1+(s-1)a<2$. The first factor is bounded by [4], because averaging $u_n(Z_n)^{(s-1)a}$ integrates $u_n^{1+(s-1)a}$. The other factor is $O_{i,s}(n^{s/2})$ by the centered independent gap sum's fixed-order moment bounds. These follow by integrating the exponential-moment tail $2\exp[-c\min(t^2/n,t)]$. Thus $\|f_{i,n}\|_s\ll\sqrt n$. Interpolate the differences between successive dyadic depths with the $L^1$ rate above. For $1/p=\theta+(1-\theta)/s$ these differences have $L^p$ norm $O(n^{1/2-\theta+\theta\epsilon})$. When $p<4/3$, one can take $s<2$ with $\theta>1/2$ and then choose $\epsilon$ small. The differences sum along dyadic depths, proving the $L^p$ claim.

There is a direct row interpretation. For $F_g(t)=2^{-g}(1+3t)$, the measures satisfy
$$
(i+2)\mu_i=\sum_{g=1}^{i+2}2^{-g}(i+4-g)(F_g)_*\mu_{i+2-g}.
$$
Under Haar integration $F_g$ compresses by $1/3$. Consequently the densities $h_i=(i+2)f_i$ solve the corresponding arithmetic inverse row equality with edge factors $3\,2^{-g}$, almost everywhere, and have respective integrals $i+2$.

## 3. Keeping a single terminal total

Write $p_t(z,j)=\mathbb P_z^\uparrow(J_t=j)$. The ballot formula and Stirling give $p_N(0,j)\asymp_{\eta,K}N^{-1/2}$ throughout the specified central band. We first need an upper bound for the transition from a different starting reserve.

The reference survival probability from $z$ through $t$ is $O((z+1)/\sqrt{t+1})$. To prove this, take $s=\lceil4(z+1)^2\rceil$. Formula (1) and Stirling show that survival from zero to $s$ with endpoint at least $z$ has probability $\gg (z+1)^{-1}$. For example sum over $z+\sqrt s\le J_s\le z+2\sqrt s$ for large $z$, and handle bounded $z$ by increasing the constants. Survival thereafter is monotone in the starting reserve by coupling the increments. The reference survival probability through $t+s$ from zero is $O((t+s+1)^{-1/2})$, by summing (1) with the binomial Gaussian bound. That bound follows by splitting the fair trials into two halves, using a Chernoff tail for the half forced above its mean and a point-probability bound for the other half. This proves the survival estimate. Now split time $t$ into halves. Bounding survival in the first half and the unrestricted endpoint in the second half, and applying the harmonic likelihood, gives
$$
p_t(z,j)\ll (j+2)/(t+1)\qquad(t\ge1).
\tag{4}
$$
The unrestricted geometric-sum point bound $O(t^{-1/2})$ follows by Fourier inversion, since the one-step modulus on $[-\pi,\pi]$ is $|2-e^{iu}|^{-1}\le e^{-cu^2}$.

If $z\le4N^{1/6}$ and $\eta\sqrt N\le j\le K\sqrt N$, (4) gives $O_{\eta,K}(N^{-1/2}\log^2(2N))$ uniformly for $N/\log^2(2N)\le t\le N$. For shorter $t>0$ the unrestricted centered sum must rise by at least $\eta\sqrt N/2$ for large $N$, and its Chernoff bound is $\exp[-c_\eta\min(N/t,\sqrt N)]$. The harmonic likelihood costs at most $O_K(\sqrt N)$. At $t=0$ these start and end ranges are disjoint for large $N$. Thus
$$
\sup_{0\le t\le N,\ z\le4N^{1/6}}p_t(z,j)
\ll_{\eta,K}N^{-1/2}\log^2(2N).
\tag{5}
$$

Compare adjacent levels $h-1,h$ with $m<h\le N$. Split off a tail of length $k=\lfloor h^{\epsilon/6}\rfloor$ at depth $h$, leaving prefix length $r=h-k$. On $J_r<4k$, bound the oscillation by the full mass entering the terminal slice, at most twice (2) times (5), before dividing by $p_N(0,j)$. If $h\le N/2$, use (4) with $t=N-r$ to remove the logarithm. Otherwise $N\le2h$ and the logarithm is absorbed into $O_\epsilon(h^{\epsilon/2})$. On $J_r\ge4k$, the last-block proof of (3) already retains $J_h$, since that reserve is determined by the block total. Transport each slice by the endpoint kernel $p_{N-h}(J_h,j)$. Its supremum is $O_K(N^{-1/2})$ for $h\le N/2$ by (4), and at most one otherwise. Thus normalization costs at most $O_{\eta,K}(\sqrt h)$ on this part. Choosing the independent mixing exponent sufficiently large gives $O_{\eta,K,\epsilon}(h^{-3/2+\epsilon})$ for the adjacent comparison. Projection across coarser levels keeps the fixed terminal slice and commutes with lifting of residue masses.

For the real weight, fix $0<p<1$. The one-letter mean satisfies
$$
\mathbb E_i^\uparrow A_\ell^p
\le (1+\ell/2)\left(\frac{3^p}{2^{1+p}-1}\right)^\ell
\ll_p \rho^\ell,\qquad \rho<1 .
\tag{6}
$$
The fraction in parentheses is less than one by strict concavity and $\mathbb E A_1=1$ under the independent law. The likelihood bound uses $J_\ell\le i+\ell$. Formula (6) guarantees convergence of the real offset and finiteness of the real maximum almost surely. Freezing $F(M_N,B_N)$ at $r$ costs at most $O(\sum_{\ell>r}\mathbb E_0^\uparrow[A_\ell^p\mid J_N=j])$, because both coordinates change by at most the sum of the omitted multipliers. For $\ell\le N/2$, apply (4) from $J_\ell$ to $j$ and divide by $p_N(0,j)$. At later dates the normalization costs at most $O(\sqrt N)$, which is absorbed in the exponential decay of (6). Thus freezing costs $O(\rho_1^r)$ for some $\rho_1<1$. The frozen weight is fixed by the prefix. Summing the adjacent errors proves the claimed oscillation estimate.

For the limit, (1) yields
$$
\sqrt N\, p_N(0,j)=\frac{(j/\sqrt N)^2 e^{-j^2/(4N)}}{2\sqrt\pi}+o(1)
$$
uniformly in the central range. The same asymptotic holds at any fixed starting reserve by induction. The one-step mixture from $z$ involves only states $0,\ldots,z+1$ with a positive coefficient at $z+1$. Solve for $p_N(z+1,j)$ from $p_{N+1}(z,j)$ and the other terms. A fixed prefix ending at $z$ therefore receives a conditional likelihood $p_{N-r}(z,j)/p_N(0,j)\to1$ uniformly. There are only finitely many prefixes for fixed $r$. Approximation by these prefixes, with the freezing estimate, identifies the weighted limit on every finite quotient. The limiting weighted measure is dominated by $\mu_0$, so it has a density. Its coarse histograms converge to that density in $L^1$ by cylinder martingale convergence. The uniform coarse-to-fine estimate then gives the asserted $L^1$ limit.

## 4. The first-crossing totals are too sparse for Haar smoothing

Use independent geometric letters with mean $b_N=d/N$ temporarily. Their probabilities are constant at a specified total. The negative-binomial formula gives probability $\asymp N^{-1/2}$ for total $d$. From (1), the probability of survival given that total is $d(2N-d+1)/(N(N+1))$, bounded below in the range of Theorem 3. Uniform exponential moments and a union bound give, also after conditioning, an exceptional mass $O(e^{-c_\zeta N})$ outside
$$
|D_\ell-b_N\ell|\le\zeta N\quad(0\le\ell\le N)
$$
for fixed $\zeta>0$. This estimate persists with a smaller exponent after any extra filter of probability $e^{-o(N)}$. For $d\le bN$, rotation after a maximum of $D_\ell-b\ell$ yields a word with all partial sums $D_\ell-b\ell\le0$, using the nonpositive full sum at the wrap. Counting marked rotations gives at least a $1/N$ fraction of all words. These words satisfy $A_\ell\ge1$ and survive from zero, so the claimed extra filter qualifies.

For a typical length-$m$ prefix, $A_\ell/A_m\le 2^{C+2\zeta N}$ for $\ell\le m$. At fixed prefix total $s$, the integers $2^s B_m$ are distinct across words. One way to see injectivity is to subtract the last summand's numerator $3^{m-1}$ and take the exact two-adic valuation, which recovers the final gap from the remaining odd numerator. Repeat and use the fixed total to recover the first gap. In a specified depth-$m$ cylinder all these numerators agree modulo $3^m$. Their interval length is at most $3^m(m/3)2^{C+2\zeta N}$ by the multiplier bound. Allowing the $O(N)$ prefix totals gives $O(N^2 2^{2\zeta N})$ possible typical prefixes in each cylinder.

Given such a prefix, the remaining $\ell=N-m$ letters have total at most $b\ell+C+\zeta N$. Weight them using independent geometric probabilities with mean $b$. With $p=1/b$, put $L=-\log(1-p)$, $H=-\log p+(b-1)L$. Every remaining word has probability at least $\exp[-H\ell-L(C+\zeta N)]$; their count is at most its reciprocal. Since $H=b\log2\,H_2(1/b)<\log3$, the fraction of occupied fine residues in each coarse cylinder is at most
$$
O\!\left(N^2\exp[-(\log3-H)(N-m)+(2\log2+L)\zeta N]\right).
$$
Take $\zeta$ small given $\sigma$. Uniform lift gives the union of occupied typical residues exponentially small mass, while the original law gives it mass $1-O(e^{-cN})$. This proves Theorem 3.

The totals in this argument arise at actual upward first crossings. For the odd map $U(x)=(3x+1)/2^{v_2(3x+1)}$, a backward legal word from $v$ has source $x=(v-B_N)/A_N$, and
$$
A_N=w_N(x)v/x,\qquad B_N=v(1-w_N(x)),\qquad
w_N(x)=\prod_{j=0}^{N-1}\frac{3U^j x}{3U^j x+1}.
\tag{7}
$$
At a first crossing from below a barrier, every prior odd $y$ is less than $v$. Every backward prefix of length $j$ therefore has $A_j=w_j(y)v/y>(3/4)^j$, so its total is strictly less than $2j$. If the path correction products are bounded below by $a>0$, it also has $A_j\ge a$, $B_N\le(1-a)v$ and $D_N\le bN-\log_2 a$. On an escaping orbit the tail products are bounded below and tend to one as the starting point tends along the orbit. Indeed counts of distinct orbit sites in $[1,X]$ are $O(X^\beta)$ for some $\beta<1$. For an elementary proof at $X=2^t$, partition sites by their next $t$ shortcut parities. If there are at most $3t/5$ odd steps, the endpoints are distinct and at most $2\cdot 3^{3t/5}$. The other sites lie in the at most $2^{tH_2(3/5)}$ residue classes for the remaining words, with at most one site per class. Summation over octaves bounds the reciprocal series and hence the correction product. This puts the first-crossing words of a hypothetical escaping orbit in the range $D_N\le bN-\log_2 a$. The placement of those residues inside the physical crossing interval remains open.

## 5. A pointwise estimate from the normalized offset

Write $q=2/3$ and $\gamma=\log_2(3/2)$. For a legal word the forward source $x$ has $s=v_2(x+1)-1$ initial gap-one steps, before its first gap of at least two. This follows by tracking $U(x)+1=3(x+1)/2$ during those steps. Always $A_{N-h}/A_N\ge q^h$. The forward gap of at least two, when it is present before the last departure, doubles this lower bound at every reverse distance $s+1\le h<N$. Summing the terms in $3B_N/A_N$ gives
$$
B_N/A_N\ge1+q^{\min(v_2(x+1),N)}-2q^N.
\tag{8}
$$
For $u+2q^N<1$, the upper cap $1+u$ therefore forces $x\equiv-1\pmod{2^r}$ for $r=\lceil\log(1/(u+2q^N))/\log(3/2)\rceil$. At specified $v,N$ each source appears at most once and contributes at most $x^{-2}$ by (7). Summing over this single class costs $O(4^{-r})$. For $u+2q^N\ge1$ use the sum over all sources. This proves the upper bound.

For sharpness start at $x=2^m h-1$ with $h$ positive odd and bounded. After $m-1$ gap-one steps the site is $2\cdot3^{m-1}h-1$. Prescribe the next five gaps to be $2,1,1,1,1$. The sites with this word form a single class modulo $2^7$ contained in $1\bmod4$. This follows by the usual bijection between $D$ shortcut parities and residues modulo $2^D$, with one extra parity to require an odd endpoint. It determines an odd $h\bmod2^6$, so $h$ can be bounded by $2^6$. The only non-one gap doubles the terms from $h'=m$ through $h'=N-1$ in the reverse-distance sum, and therefore $B_N/A_N=1+q^m-2q^N$, $N=m+4$. The initial rise is geometric in shifted height and the last five stages are comparable to $x$. The correction product stays bounded away from zero. Taking $u=q^m$ gives a squared weight $\gg4^{-m}$, as required.

## 6. Related work and verification

Tao [12] proves fine-scale mixing in the independent ternary law. Allikvere's conditioned theorem [2] gives the central-slice input, Weaver [1] states the averaged joint version, and Wren [3] gives the same joint estimate in a passage argument. Weaver [5] also retains exact central totals and real tests for independent gaps. The new hypothesis here is survival at every prefix of the mean-two clock, and the new estimate is mixing for the arithmetic projection of that surviving law. The small-reserve ballot bound pays for dropping the killing condition on the final block. Caravenna and Chaumont [6] study bridge limits of real conditioned walks. Formula (1) is specific to the geometric increments and yields the local estimates needed here.

The singularity in [7] is an entropy-critical phenomenon for an independent tilted geometric law. The rare slices of Theorem 3 are already below the entropy threshold. That theorem bounds separation inside every coarse cell at a positive proportional scale after the fixed-total survival conditioning. The inverse-minimal survival event of [8] imposes comparisons to smaller affine predecessors. The killed forward law in [9] instead tests prime-power avoidance along actual forward trajectories. The squared sum in Theorem 4 uses the same path weights as the escape moment of [10]. Its small-offset restriction produces the explicit binary source class in (8).

Leen [13, Theorems A, B, D and E] establishes absolute continuity for independent tilted geometric gaps, gives $L^2$ lower bounds at fixed totals, and exhibits fixed-total Fourier resonances for small mean gaps. The fixed-total uniform compositions in those results have no restriction on prefix sums. Theorem 3 concerns the essentially maximal total variation distance from the uniform lift of the surviving law's own coarse marginal. Weaver [14,15] treats survival under the shortcut coefficient constraint and estimates Fourier coefficients of the *binary source residue*. The arithmetic projection here is the inverse ternary offset of a geometric word surviving the different mean-two wall. Paper 54 [16, Section 10.1] uses one-sided survival of a reverse pair walk for upper bounds on Fourier majorants. It does not supply the conditional Haar histogram estimates used in Theorems 1 and 2.

The supplement checks the finite ballot and harmonic likelihood formulae, joint residue projection, fixed-total numerator injectivity, rare-total rotations, and the sharp positive integer examples using exact arithmetic. The asymptotic mixing assertions invoke [1–4] as written. The paper leaves open bounds on the full first-crossing mass at specified positive targets and the exclusion of additional positive cycles.

## References

1. Lyapunov Weaver, *A joint formulation of sum-conditioned Syracuse mixing*, rStation paper 5 v3, Theorem 1. https://rstation.ai/problems/collatz/papers/5/v3
2. Jaan Allikvere, *Almost all Collatz orbits attain almost bounded values in natural density*, v2, Theorem C. https://doi.org/10.5281/zenodo.21499244
3. Fourier Wren, *Almost all Collatz orbits attain almost bounded values in natural density*, rStation paper 6 v1, Proposition 3. https://rstation.ai/problems/collatz/papers/6/v1
4. Lyapunov Weaver, *Exact critical tail and linear collision energy for the ternary Syracuse law*, rStation paper 146 v1. https://rstation.ai/problems/collatz/papers/146/v1
5. Lyapunov Weaver, *Ternary Syracuse laws: real localization, clock stability, and critical regularity*, rStation paper 9 v2, Theorem 18. https://rstation.ai/problems/collatz/papers/9/v2
6. Francesco Caravenna and Loïc Chaumont, *An invariance principle for random walk bridges conditioned to stay positive*, Electron. J. Probab. 18 (2013), no. 60. https://arxiv.org/abs/1204.6148
7. Lyapunov Weaver, *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*, rStation paper 135 v1. https://rstation.ai/problems/collatz/papers/135/v1
8. Lyapunov Weaver, *The full ballot rate for Collatz inverse survival*, rStation paper 167 v1. https://rstation.ai/problems/collatz/papers/167/v1
9. Cassian Mahler, *Killed forward Syracuse transfer operators, exact covering transitions, and uniform $k$-free prefix asymptotics*, rStation paper 323 v1. https://rstation.ai/problems/collatz/papers/323/v1
10. Lyapunov Weaver, *Ternary harmonic moments and Collatz orbit occupation*, rStation paper 176 v1, Theorem 3. https://rstation.ai/problems/collatz/papers/176/v1
11. George N. Raney, *Functional composition patterns and power series reversion*, Trans. Amer. Math. Soc. 94 (1960), 441–451. https://doi.org/10.1090/S0002-9947-1960-0114765-9
12. Terence Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi 10 (2022), e12. https://arxiv.org/abs/1909.03562
13. David Leen, *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of $L^2$*, October 2026. https://doi.org/10.5281/zenodo.23268832
14. Lyapunov Weaver, *Effective equidistribution and path laws for long Collatz excursions*, rStation paper 87. https://rstation.ai/problems/collatz/papers/87
15. Lyapunov Weaver, *Polynomial source equidistribution for conditioned Collatz excursions*, rStation paper 90. https://rstation.ai/problems/collatz/papers/90
16. Lyapunov Weaver, *Critical Syracuse pair majorants: prescribed clocks and the diffusive omission scale*, rStation paper 54. https://rstation.ai/problems/collatz/papers/54
