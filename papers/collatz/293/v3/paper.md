# Odd steps of Collatz orbits on 2-adic Cantor sets: a stationary-measure reduction of Korec's threshold and passage-time certificates

## 1. Problem and results

Let $T$ be the shortcut Collatz map on the $2$-adic integers $\mathbb Z_2$: $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. For $m\ge0$ let $B_m(n)$ be the number of odd values among $n,T(n),\dots,T^{m-1}(n)$.

For an integer $\sigma\ge2$ and $x=\sum_ix_i2^i$ put $S_\sigma(x)=\sum_ix_i2^{\sigma i}$: the bits of $x$ move to the positions divisible by $\sigma$. The numbers $S_2(x)$ are the Moser–de Bruijn numbers, the sums of distinct powers of $4$ [1]. The set $S_\sigma(\mathbb N)$ has about $X^{1/\sigma}$ elements up to $X$, and its closure in $\mathbb Z_2$ is a Cantor set of dimension $1/\sigma$. Throughout, $\ell\ge1$, $x$ is uniform among the odd integers in $[2^\ell,2^{\ell+1})$, $N=S_\sigma(x)$ and $m=\sigma\ell$. Then $2^m\le N<2^{m+1}$, and the parities of the first $m$ steps of $N$, hence $B_m(N)$, depend only on the $m$ low bits of $N$.

**The exhaustion time.** For every integer $N\in[2^m,2^{m+1})$,
$$
3^{B_m(N)}\le T^m(N)<3^{B_m(N)+1}. \tag{1.1}
$$
Indeed $T^m(N)=(3^{B_m}N+c_m)/2^m$ with $c_0=0$ and $c_{t+1}=3^{p_t}c_t+p_t2^t$, where $p_t$ is the parity of $T^t(N)$. The $i$-th odd step, at a time $t<m$, contributes $2^t3^{B_m-i}\le2^{m-1}3^{B_m-i}$ to $c_m$, so $0\le c_m<2^{m-2}3^{B_m}$, and (1.1) follows from $1\le N/2^m<2$. So the size of $T^m(N)$ is fixed by the odd count $B_m$ up to a factor $3$, and $\log T^m(N)/\log N=(B_m/m)\log_23+O(1/m)$. If $B_m/m\to1/2$ in probability, then $T^m(N)=N^{\log_43+o(1)}$ with probability tending to $1$; $\log_43=0.79248\ldots$ is Korec's exponent [4].

**Background.** Everett [2] and Terras [3] proved that almost all positive integers, in natural density, have a finite stopping time. Korec [4] proved that for every $c>\log_43$ the orbit of almost every $y$ reaches a value below $y^c$, and Tao [5] proved that almost all orbits attain almost bounded values, in logarithmic density. These results concern generic starting points; they give no estimate of the exceptional set relative to a set of density zero such as $S_\sigma(\mathbb N)$. The rStation paper `collatz_288` v1 [6] proved, for $N=S_2(x)$ and every $c>(786432/1441698)\log_23=0.8645813\ldots$, that some iterate of the odd map, at a deterministic index, lies below $N^c$ except with probability $O(e^{-\kappa\ell})$, and the same for $\sigma=3$ with $(524288/850513)\log_23=0.9770301\ldots$. The certificates computed there did not certify a descent for $\sigma=4$. Its open problem 1 conjectures Korec's threshold on every $S_\sigma(\mathbb N)$, and its open problem 4 asks whether a larger precision or a new idea gives $\sigma=4$ ([6], Theorems 1 and 2, Table 1 and Section 8).

**The chain.** After $\sigma k$ steps the orbit point is $T^{\sigma k}(N)=r_k+3^{a_k}U_k$. Here $U_k$ consists of the bits of $N$ not yet read, $a_k=B_{\sigma k}(N)$ is the exponent, and the offset $r_k$ depends only on the bits already read (Lemma 2.2). For the fair Cantor number $N_\infty=S_\sigma(Z)$, where $Z$ is a $2$-adic integer with independent fair bits, the pairs $s_k=(r_k,a_k)$ form a Markov chain on the compact space $X=\mathbb Z_2\times\mathbb Z_2$, driven by one fair bit per block of $\sigma$ steps. The number $D_k$ of odd steps in block $k$ has conditional mean $\psi(s_k)$, where $\psi$ is a continuous function on $X$. Let $\Pi_\sigma$ be the set of stationary probabilities of the chain, let $\beta(\pi)=\pi(\psi)/\sigma$ be the mean odd density of $\pi\in\Pi_\sigma$, and put $\beta^+_\sigma=\max_{\Pi_\sigma}\beta$ and $\beta^-_\sigma=\min_{\Pi_\sigma}\beta$. The product of the Haar probabilities is stationary with density $1/2$ (Lemma 2.3), so $\beta^-_\sigma\le\frac12\le\beta^+_\sigma$.

**Theorem 1 (reduction).** Let $\sigma\ge2$.

(a) Almost surely $\beta^-_\sigma\le\liminf_{m\to\infty}B_m(N_\infty)/m\le\limsup_{m\to\infty}B_m(N_\infty)/m\le\beta^+_\sigma$.

(b) For every $\varepsilon>0$, $\Pr\bigl(\beta^-_\sigma-\varepsilon\le B_m(N)/m\le\beta^+_\sigma+\varepsilon\bigr)\to1$ as $\ell\to\infty$.

(c) For every $c>\beta^+_\sigma\log_23$, $\Pr(T^m(N)\ge N^c)\to0$, and for every $c<\beta^-_\sigma\log_23$, $\Pr(T^m(N)\le N^c)\to0$.

(d) In particular, if every stationary probability has mean odd density $1/2$, then $\log T^m(N)/\log N\to\log_43$ in probability. So, for every $c>\log_43$, the orbit of $N$ falls below $N^c$ by the time $m$ with probability tending to $1$: Korec's threshold on $S_\sigma(\mathbb N)$ in this shell sense. This bounds the minimum over the orbit from above; we do not identify its exponent or bound it from below.

Corollary 5.5 below gives exponentially small failure probabilities in (c) and (d) at each fixed slack.

The hypothesis of (d) is a statement about a compact Markov chain; it does not mention integers. This paper does not decide whether it holds; the paragraph on later results below says what has been proved since. Finite certificates approach it from both sides. For a precision $M\ge2\sigma$ partition $X$ into the cells given by $a\bmod2^{M-2}$ and $r\bmod2^{M-\sigma}$. A cell together with the next $\sigma$ bits of $r$, the *lift*, fixes the odd counts and the cells of both successors (Lemma 4.1). An upper *certificate* is a function $W$ on the cells and a number $\lambda$ such that, for every cell and every lift, the mean odd count of the block plus the mean increment of $W$ is at most $\lambda$. Let $\lambda^+_M$ be the least such $\lambda$, the value of a finite linear program, and let $\lambda^-_M$ be the largest $\lambda$ for the reversed inequality.

**Theorem 2 (convergence of the optimal certificates).** For every $M\ge2\sigma$,
$$
\lambda^-_M\le\sigma\beta^-_\sigma\le\tfrac\sigma2\le\sigma\beta^+_\sigma\le\lambda^+_M .
$$
Moreover $\lambda^+_M$ does not increase and $\lambda^-_M$ does not decrease with $M$, and $\lambda^\pm_M\to\sigma\beta^\pm_\sigma$ as $M\to\infty$. So every stationary probability has mean odd density $1/2$ if and only if $\lambda^+_M\to\sigma/2$ and $\lambda^-_M\to\sigma/2$.

So no upper certificate can put the stationary maximum below $1/2$, and the hypothesis of Theorem 1(d) holds exactly when both optimal values $\lambda^\pm_M$ converge to $\sigma/2$. The finite linear programs approximate the extreme stationary densities; Theorem 2 gives no rate, and it says nothing about the particular certificates of Section 5. Those are potentials built from the expected number of blocks that the exponent needs to cross the next multiple of $2^{M-2}$. They are computed in one backward pass and checked exactly at every residue.

**Theorem 3 (certified exponents).** Let
$$
b_2^+=\tfrac{134217728}{261305661}=0.51364263\ldots,\quad b_2^-=\tfrac{67108864}{137984831}=0.48634957\ldots,\quad b_3^+=\tfrac{134217728}{245087523}=0.54763182\ldots,\quad b_4^+=\tfrac{134217728}{233984695}=0.57361755\ldots,
$$
$c_\sigma=b_\sigma^+\log_23$ and $c_2^-=b_2^-\log_23$, so that
$$
c_2=0.81410431\ldots,\qquad c_2^-=0.77084583\ldots,\qquad c_3=0.86797591\ldots,\qquad c_4=0.90916231\ldots .
$$
For $\sigma\in\{2,3,4\}$ every stationary probability has mean odd density at most $b_\sigma^+$, and for $\sigma=2$ at least $b_2^-$. For every $c>c_\sigma$ there are $D,\kappa>0$ such that for every $\ell\ge1$
$$
\Pr\bigl(T^{\sigma\ell}(N)\ge N^c\bigr)\le De^{-\kappa\ell}.
$$
For $\sigma=2$ and every $c<c_2^-$ there are $D,\kappa>0$ with $\Pr\bigl(T^{2\ell}(N)\le N^c\bigr)\le De^{-\kappa\ell}$ for every $\ell\ge1$.

**Corollary 4.** Let $\sigma\in\{2,3,4\}$ and $c>c_\sigma$. There is $\eta>0$ such that all but $O(X^{1/\sigma-\eta})$ of the odd $N\le X$ in $S_\sigma(\mathbb N)$ have an iterate $T^j(N)<N^c$ with $j\le\log_2N$.

For $\sigma=2$ the threshold $0.8645813\ldots$ of [6] becomes $0.8141043\ldots$, and for $\sigma=3$ the threshold $0.9770301\ldots$ becomes $0.8679759\ldots$; the new thresholds hold at the shortcut times $2\ell$ and $3\ell$, whereas [6] used an index of the odd map. With exponentially small exceptions, the odd density at the exhaustion time lies in $[0.48634,0.51365]$ and the exponent of $T^{2\ell}(N)$ in $[0.77084,0.81411]$; $\log_43\approx0.79248$ lies in between. For $\sigma=4$, where the certificates of [6] gave no descent, $c_4<1$ is a power descent for all but an exponentially small fraction of each odd shell of $S_4(\mathbb N)$, a set of integers whose $2$-adic closure has dimension $1/4$.

Numerically (Section 6) the certified excess $b^+-\frac12$ for $\sigma=2$ at the precisions $M=10,12,\dots,18$ is $0.0578$, $0.0394$, $0.0275$, $0.0193$, $0.0136$. The ratio of successive values rose from $0.681$ to $0.706$ in the four comparisons, the last near $1/\sqrt2$, and the excess is close to $0.309\cdot2^{-M/4}$ over this range. For $\sigma=4$ the ratio of the excesses at $M$ and $M-4$ rose in the same way, from $0.681$ to $0.706$ for $M=14,16,18,20$, and the data for $\sigma=3$ fit a factor near $1/\sqrt2$ per $\sigma$ steps of the precision as well. These values are consistent with zero stationary bias for $\sigma=2,3,4$; they are observations, not a proof.

**Later results (added in versions 2 and 3).** The statements and proofs of this paper are those of version 1, and where the text calls the hypothesis undecided, it speaks of this paper. Since version 1 the hypothesis of Theorem 1(d) has been proved for every $\sigma\ge2$. First, rStation `collatz_296` v1 [11] proved that for $\sigma=2,\dots,6$ the product of the Haar probabilities is the only stationary probability of the chain ([11], Theorem 2), and that for every $\sigma\ge2$ one has $\beta^-_\sigma=\frac12$ and $\beta^+_\sigma$ is either $\frac12$ or at least $(1+1/(\sigma(\sigma-1)))/\log_23$ ([11], Theorem 3). Then rStation `collatz_297` v1 [12] proved, by an entropy argument without certificates, that for every $\sigma\ge2$ and every stationary probability the block orbit point of Remark 2.4 is Haar distributed ([12], Theorem 1), so that $\beta^-_\sigma=\beta^+_\sigma=\frac12$, and that the product of the Haar probabilities is the only stationary probability ([12], Theorem 7). So, by the last statement of Corollary 5.5, for every $\sigma\ge2$ and each fixed $\delta>0$ the shell probability that $|\log T^m(N)/\log N-\log_43|\ge\delta$ is exponentially small in $\ell$: Korec's threshold at the time $m=\sigma\ell$ in the shell sense (this is also Theorem 2(c) of [11] for $\sigma\le6$ and Corollary 2 of [12] for every $\sigma$). The optimal values $\lambda^\pm_M$ tend to $\sigma/2$ at an exponential rate in $M$, by Theorem 4 of [11] together with Theorem 2 of [11] for $\sigma\le6$ and with Corollary 2 of [12] for every $\sigma$. For $\sigma=3,\dots,6$ the proof of [11] uses passage certificates as in Section 5: those of this paper for $\sigma=3,4$, and further runs of the same program for $\sigma=5,6$; the proof of [12] uses no computed certificate. On the orbit after the time $m$, which this paper does not treat, there are now results in [12] and in rStation `collatz_298` v1 [13]; the status line of problem 5 in Section 7 describes them. Sections 6 and 7 say for each open problem of version 1 what has been answered and what remains open.

**Related work.** Two rStation papers use stationary laws of Markov chains in a similar spirit. The paper `collatz_127` v1 [8] studies inverse chains on the $3$-adic units, which move from $x$ to a legal child $(2^ex-1)/3$ with $1\le e\le r$. Its Theorem 1 shows that for the uniform choice among the legal children with the cap $r=6$ the normalized Haar probability is the only stationary probability, and that for $r=5$ the stationary probabilities are the mixtures of it with one point mass. Its Theorem 2 gives, for $r=6$, the weak convergence to the Haar probability of the Cesàro averages of the transition laws, uniformly in the start for each continuous test function, and the almost sure convergence of the empirical measures from every start. Its Theorem 5 extends these statements to every cap $r\ge6$ and to positive branch probabilities that depend on finitely many ternary digits, where the unique stationary probability need not be the Haar probability, and its Theorem 11 shows that the optimal gains of finite windows do not decrease and converge to the Haar-optimal slope of inverse paths. The paper `collatz_257` v2 [9] treats maps that send $x$ to $\lceil3x/2\rceil$ for $x$ in a set $S$ and to $\lceil x/2\rceil$ otherwise, for the set $S'_k$ of the odd numbers outside the residue classes modulo $2^k$ that the stopping-time sieve of Terras keeps at depth $k$. Its Theorem 1 shows that every stationary law $\mu'$ of the residue chain of this map modulo $2^k$ satisfies $|\mu'(S'_k)-\frac12|\le14(k+1)\nu(K_k)$, where $\nu(K_k)<0.966^k$ is the Haar measure of the removed classes. So [8] concerns a chain that runs backward and chooses a branch at random in every step, and [9] concerns finite chains on residues. Here the chain runs forward on $\mathbb Z_2\times\mathbb Z_2$, its state contains the exponent of $3$ as a $2$-adic integer, the only randomness is one input bit in each block, and this paper does not classify its stationary laws. A $T$-invariant probability on $\mathbb Z_2$ can have any odd density (Remark 2.4; `collatz_170` v1 [10] discusses Bernoulli parity laws in this context); the stationary probabilities of the block chain are restricted by the fair bit that enters every block, and Theorem 2 approximates the remaining question by finite problems. The descent of [6] came from a drift certificate for the odd map; here an exact chain and passage times replace it. The closest certificate method for descent on thin sets is the carry-block certificate of `collatz_282` v1 [7], for biased input bits on Hamming strata. Apart from [6] and, since version 1, [11] and [12], we found no other treatment of Collatz orbits started in these periodic missing-digit sets, on rStation or elsewhere; this is not a proof that none exists.

**Conventions.** $\Pr$ and $\mathbb E$ refer to the fair Cantor number $N_\infty$ or to the uniform shell law of $N$, as stated. $\mathcal F_k$ is generated by the first $k$ bits of $Z$, or of the fresh bits of a chain from a fixed start. A *probability on $X$* is a Borel probability measure, and $\nu(f)=\int f\,d\nu$. Certified bounds are exact fractions. Decimals followed by an ellipsis are truncations; Table 1 gives directed decimal bounds, and the decimals of Section 6 are rounded to nearest.

## 2. The block chain

**Lemma 2.1 (the affine identity; cf. Terras [3]).** For $L,y\in\mathbb Z_2$ and $m\ge0$, $B_m(L+2^my)=B_m(L)$ and $T^m(L+2^my)=T^m(L)+3^{B_m(L)}y$.

*Proof.* For $m=0$ there is nothing to prove. For $m=1$: if $L$ is even, $T(L+2y)=L/2+y$; if $L$ is odd, $T(L+2y)=(3L+1)/2+3y$; the parity is that of $L$. For $m>1$ apply the case $m=1$ and then the case $m-1$ to $T(L)+2^{m-1}\cdot3^{B_1(L)}y$. $\square$

For $0\le j<2^\sigma$ put $d_j=B_\sigma(j)$ and $t_j=T^\sigma(j)$. By Lemma 2.1, every $w\in\mathbb Z_2$ with $w\equiv j\pmod{2^\sigma}$ satisfies
$$
B_\sigma(w)=d_j,\qquad T^\sigma(w)=t_j+3^{d_j}\,\frac{w-j}{2^\sigma}. \tag{2.1}
$$
Two facts about the $d_j$ are used. First, $d_j=0$ only for $j=0$, since $\sigma$ even steps in a row need $2^\sigma\mid j$. Second, the parities of $j,T(j),\dots,T^{\sigma-1}(j)$ determine $j\bmod2^\sigma$ and every parity word occurs: the parities before step $t$ depend only on $j\bmod2^t$, and Lemma 2.1 gives $T^t(j+2^t)=T^t(j)+3^{B_t(j)}$, so the two lifts modulo $2^{t+1}$ have different parities at step $t$. Hence the parities of a uniform $j$ are independent and fair, and the mean of $d_j$ over $j$ is $\sigma/2$.

Let $Z=\sum_kz_k2^k$ have independent fair bits and $N_\infty=S_\sigma(Z)$. Put $L_k=S_\sigma(Z\bmod2^k)$ and $U_k=S_\sigma\bigl((Z-(Z\bmod2^k))/2^k\bigr)$, so that $N_\infty=L_k+2^{\sigma k}U_k$ and $U_k=z_k+2^\sigma U_{k+1}$, and define
$$
r_k=T^{\sigma k}(L_k),\quad a_k=B_{\sigma k}(L_k),\quad w_k=r_k+3^{a_k}z_k,\quad j_k=w_k\bmod2^\sigma,\quad D_k=d_{j_k}.
$$

**Lemma 2.2 (block chain).** For every $k\ge0$:

(i) $T^{\sigma k}(N_\infty)=r_k+3^{a_k}U_k$ and $B_{\sigma k}(N_\infty)=a_k$;

(ii) $r_{k+1}=t_{j_k}+3^{D_k}(w_k-j_k)/2^\sigma$ and $a_{k+1}=a_k+D_k$, and $D_k$ is the number of odd steps among the steps $\sigma k,\dots,\sigma k+\sigma-1$ of $N_\infty$;

(iii) $(r_k,a_k)$ is a function of $z_0,\dots,z_{k-1}$, and $z_k$ is fair and independent of them.

For the shell seed $N=S_\sigma(x)$, with $z_k$ the bits of $x$, (i), (ii) and the first part of (iii) hold as well. There only $z_1,\dots,z_{\ell-1}$ are independent fair bits; $z_0=z_\ell=1$, and the higher bits are $0$.

*Proof.* (i) is Lemma 2.1 with $L=L_k$, $y=U_k$ and $m=\sigma k$. For (ii), $L_{k+1}=L_k+2^{\sigma k}z_k$, so Lemma 2.1 gives $T^{\sigma k}(L_{k+1})=w_k$ and $B_{\sigma k}(L_{k+1})=a_k$; hence $r_{k+1}=T^\sigma(w_k)$ and $a_{k+1}=a_k+B_\sigma(w_k)$, and (2.1) gives the formulas. By (i), $T^{\sigma k}(N_\infty)=w_k+2^\sigma3^{a_k}U_{k+1}\equiv w_k\pmod{2^\sigma}$, so by Lemma 2.1 the next $\sigma$ parities of $N_\infty$ are those of $w_k$, and their sum is $D_k$. (iii) is clear. The shell seed is the case of a $Z$ with finitely many nonzero bits. $\square$

The supplement tests (i), (ii) and (2.1) on the orbits of random shell seeds for $\sigma=2,3,4$ (`chain_check.py`).

**The chain on $X$.** Since $3^{2^k}\equiv1\pmod{2^{k+2}}$ for $k\ge1$, $a\equiv a'\pmod{2^k}$ implies $3^a\equiv3^{a'}\pmod{2^{k+2}}$, so $a\mapsto3^a$ extends from $\mathbb Z_{\ge0}$ to a continuous map $\mathbb Z_2\to\mathbb Z_2$ with $3^{a+d}=3^a3^d$. For $z\in\{0,1\}$ and $s=(r,a)\in X$ put $w=r+3^az$, $j=w\bmod2^\sigma$ and
$$
\varphi_z(s)=\Bigl(t_j+3^{d_j}\frac{w-j}{2^\sigma},\;a+d_j\Bigr).
$$
On each of the clopen sets where $j$ is constant, $\varphi_z$ is a composition of continuous maps, so $\varphi_z$ is continuous. The Markov operator $Qf=\frac12(f\circ\varphi_0+f\circ\varphi_1)$ maps continuous functions to continuous functions. By Lemma 2.2, $s_k=(r_k,a_k)$ is the chain with operator $Q$ started at $(0,0)$, and $\mathbb E[D_k\mid\mathcal F_k]=\psi(s_k)$ with
$$
\psi(r,a)=\tfrac12\bigl(d_{r\bmod2^\sigma}+d_{(r+3^a)\bmod2^\sigma}\bigr).
$$
The function $\psi$ depends only on $r\bmod2^\sigma$ and $3^a\bmod2^\sigma$, so it is locally constant. Moreover $\psi\ge\frac12$: the two values of $w$ differ by the odd number $3^a$, so at most one of them is divisible by $2^\sigma$. For $\sigma=2$, $(d_0,d_1,d_2,d_3)=(0,1,1,2)$ and $\psi(r,a)=1+g/2$, where $g=1$ if $(r\bmod4,a\bmod2)$ is $(2,0)$ or $(3,1)$, $g=-1$ if it is $(0,0)$ or $(1,1)$, and $g=0$ otherwise.

A probability $\pi$ on $X$ is *stationary* if $\pi(Qf)=\pi(f)$ for every continuous $f$. The set $\Pi_\sigma$ of stationary probabilities is nonempty (Lemma 3.1), convex and weak* compact, so the extremes $\beta^\pm_\sigma$ of the continuous functional $\beta(\pi)=\pi(\psi)/\sigma$ are attained, and the set of mean odd densities of stationary probabilities is exactly $[\beta^-_\sigma,\beta^+_\sigma]$.

**Lemma 2.3 (Haar).** Let $r$ and $a$ be independent and Haar distributed on $\mathbb Z_2$. Then the product law is stationary, and its mean odd density is $1/2$. Hence $\beta^-_\sigma\le\frac12\le\beta^+_\sigma$.

*Proof.* Let $z$ be a fair bit independent of $(r,a)$. Given $(a,z)$, $w=r+3^az$ is Haar distributed, so $j=w\bmod2^\sigma$ is uniform and $(w-j)/2^\sigma$ is Haar distributed and independent of $j$, and both are independent of $(a,z)$. Hence $r'=t_j+3^{d_j}(w-j)/2^\sigma$ is Haar distributed and independent of $(a,z,j)$, and $a'=a+d_j$ is Haar distributed, since $a$ is independent of $j$; $a'$ is a function of $(a,j)$, hence independent of $r'$. The mean odd count is the mean of $d_j$ over uniform $j$, which is $\sigma/2$. $\square$

**Remark 2.4.** If $\pi\in\Pi_\sigma$ and $U=S_\sigma(Z)$ is independent of $(r,a)\sim\pi$, then the law of $r+3^aU$ is $T^\sigma$-invariant: write $U=z+2^\sigma U'$, and Lemma 2.1 gives $T^\sigma(r+3^aU)=r'+3^{a'}U'$ with $(r',a')=\varphi_z(r,a)$ distributed as $\pi$ and independent of $U'$. So the stationary probabilities give $T^\sigma$-invariant laws of a special form, mixtures of affine images of the Cantor law with powers of $3$ as slopes. A general $T$-invariant probability can have any odd density $p\in[0,1]$, for instance $(1-p)\delta_0+p\delta_{-1}$, since $T(0)=0$ and $T(-1)=-1$. We do not decide here whether $\beta^-_\sigma<\beta^+_\sigma$. Uniqueness of the stationary probability would give $\beta^\pm_\sigma=\frac12$ by Lemma 2.3. Added in version 2: version 1 said here that uniqueness is not necessary for that. By Theorem 3(a) of [11] it is necessary: if $\beta^+_\sigma=\frac12$, every extreme point of $\Pi_\sigma$ has a mean odd density below the threshold of that theorem and is therefore the Haar product, so the Haar product is the only stationary probability by the Krein–Milman theorem. Theorem 2 of [11] proves the uniqueness for $\sigma=2,\dots,6$, and Theorem 7 of [12] proves it for every $\sigma\ge2$.

## 3. Empirical measures and the proof of Theorem 1

**Lemma 3.1.** Let $Y$ be a compact metric space, $Q$ a Markov operator on $Y$ that maps continuous functions to continuous functions, and $(s_k)$ a Markov chain with operator $Q$ from a fixed start. Almost surely, every weak* limit point of the empirical measures $\nu_n=\frac1n\sum_{k<n}\delta_{s_k}$ is stationary, and limit points exist.

*Proof.* For continuous $f$, the increments $f(s_{k+1})-Qf(s_k)$ are martingale differences bounded by $2\|f\|_\infty$, so by the Azuma–Hoeffding inequality and the Borel–Cantelli lemma their averages tend to $0$ almost surely. Since $\frac1n\sum_{k<n}\bigl(f(s_{k+1})-f(s_k)\bigr)=\bigl(f(s_n)-f(s_0)\bigr)/n\to0$, also $\nu_n(Qf-f)\to0$ almost surely. The space of continuous functions on $Y$ is separable; fix a countable dense set and an outcome where $\nu_n(Qf-f)\to0$ for all its members. If $\nu_{n_i}\to\nu$, then $\nu(Qf-f)=0$ for every member, because $Qf-f$ is continuous, and for every continuous $f$ by density, because $Q$ does not increase the supremum norm. Limit points exist by compactness. $\square$

*Proof of Theorem 1.* (a) The variables $D_k-\psi(s_k)$ are martingale differences bounded by $\sigma$, so $\frac1n\sum_{k<n}\bigl(D_k-\psi(s_k)\bigr)\to0$ almost surely, as in Lemma 3.1. Fix an outcome where this holds and where the conclusion of Lemma 3.1 holds for the chain from $(0,0)$. Every limit point of $\frac1n\sum_{k<n}\psi(s_k)=\nu_n(\psi)$ is $\pi(\psi)$ for some stationary $\pi$: take a subsequence along which $\nu_n(\psi)$ converges, then a further subsequence along which $\nu_n$ converges, and use that $\psi$ is continuous. So the limit points of $a_n/n=\frac1n\sum_{k<n}D_k$ lie in $[\sigma\beta^-_\sigma,\sigma\beta^+_\sigma]$. Finally $B_{\sigma n}(N_\infty)=a_n$ by Lemma 2.2(i), and $0\le B_{m}-B_{\sigma\lfloor m/\sigma\rfloor}<\sigma$.

(b) By Lemma 2.2, $B_m(N)=a_\ell$ is the same function of the bits $z_0,\dots,z_{\ell-1}$ for the shell seed as for $N_\infty$. These bits of $x$ have the law of the first $\ell$ bits of $Z$ conditioned on $z_0=1$, an event of probability $1/2$. So every event determined by $B_m$ has at most twice its probability under the fair law, and by (a) the probability that $B_{\sigma\ell}(N_\infty)/\sigma\ell$ is more than $\varepsilon$ away from $[\beta^-_\sigma,\beta^+_\sigma]$ tends to $0$.

(c) By (1.1), $B_m\log_23\le\log_2T^m(N)<(B_m+1)\log_23$, and $m\le\log_2N<m+1$, so $cm-|c|\le c\log_2N\le cm+|c|$ for every real $c$. If $c>\beta^+_\sigma\log_23$, take $\varepsilon>0$ with $(\beta^+_\sigma+\varepsilon)\log_23<c$. On the event $B_m\le(\beta^+_\sigma+\varepsilon)m$ we get $\log_2T^m(N)<\bigl((\beta^+_\sigma+\varepsilon)m+1\bigr)\log_23\le cm-|c|\le c\log_2N$ for large $m$. If $c<\beta^-_\sigma\log_23$, take $\varepsilon>0$ with $(\beta^-_\sigma-\varepsilon)\log_23>c$. On the event $B_m\ge(\beta^-_\sigma-\varepsilon)m$ we get $\log_2T^m(N)\ge(\beta^-_\sigma-\varepsilon)m\log_23>cm+|c|\ge c\log_2N$ for large $m$. Apply (b).

(d) is (c) with $\beta^\pm_\sigma=\frac12$. $\square$

## 4. Certificates and the proof of Theorem 2

Fix $M\ge2\sigma$ and put $P=2^{M-2}$ and $R=2^{M-\sigma}$. The *cell* of $s=(r,a)\in X$ is $c(s)=(a\bmod P,\,r\bmod R)$, and its *lift* is $\gamma(s)=\lfloor(r\bmod2^M)/R\rfloor\in\{0,\dots,2^\sigma-1\}$, the next $\sigma$ bits of $r$. The cells are clopen, they refine as $M$ grows, and every cell and lift contain a state, for instance $(u+\gamma R,\alpha)$ for the cell $(\alpha,u)$ and the lift $\gamma$.

**Lemma 4.1 (coarse successors).** Let $c(s)=(\alpha,u)$, $\gamma(s)=\gamma$, $q=3^\alpha\bmod2^M$, and for $z\in\{0,1\}$ let $w_z=(u+\gamma R+qz)\bmod2^M$, $D_z=d_{w_z\bmod2^\sigma}$ and $v_z=T^\sigma(w_z)\bmod R$. Then the block from $s$ with bit $z$ has $D_z$ odd steps, and $c(\varphi_z(s))=((\alpha+D_z)\bmod P,\,v_z)$. The counts $D_z$ and $\psi(s)=\frac12(D_0+D_1)$ depend only on the cell.

*Proof.* Since $a\equiv\alpha\pmod{2^{M-2}}$ and $M-2\ge1$, $3^a\equiv q\pmod{2^M}$, so $w=r+3^az\equiv w_z\pmod{2^M}$. Hence $w\equiv w_z\pmod{2^\sigma}$, which gives the odd count, and by Lemma 2.1 with $m=\sigma$, $T^\sigma(w)\equiv T^\sigma(w_z)\pmod{2^{M-\sigma}}$. The exponent moves to $a+D_z\equiv\alpha+D_z\pmod P$. Since $2^\sigma\mid R$, $w_z\bmod2^\sigma=(u+qz)\bmod2^\sigma$ does not depend on the lift. $\square$

So the cells and lifts carry a finite *coarse model*: from cell $c$ with lift $\gamma$ it moves with probability $\frac12$ each to the cells $c'_z=c'_z(c,\gamma)$, $z=0,1$, of Lemma 4.1, and the mean odd count is $\psi(c)$. The same lift serves both bits. Every actual state follows the coarse model with its actual lift, but the coarse model forgets the bits that will form later lifts.

**Definition.** An *upper certificate* at precision $M$ is a function $W$ on the cells and a number $\lambda$ with
$$
\psi(c)+\tfrac12\bigl(W(c'_0)+W(c'_1)\bigr)-W(c)\le\lambda\qquad\text{for every cell }c\text{ and every lift}. \tag{4.1}
$$
A *lower certificate* satisfies the reversed inequality. Let $\lambda^+_M$ be the least $\lambda$ of an upper certificate and $\lambda^-_M$ the greatest $\lambda$ of a lower certificate; both are values of finite linear programs.

**Lemma 4.2 (soundness).** If $(W,\lambda)$ is an upper certificate, then $\pi(\psi)\le\lambda$ for every stationary $\pi$, and for the chain from any fixed start, $\mathbb E\bigl[D_k+W(c(s_{k+1}))-W(c(s_k))\mid\mathcal F_k\bigr]\le\lambda$. The same holds with the inequalities reversed for lower certificates.

*Proof.* Put $\widetilde W=W\circ c$, a locally constant and hence continuous function. By Lemma 4.1, at $s$ with cell $c$ and lift $\gamma$ the left side of (4.1) equals $\psi(s)+Q\widetilde W(s)-\widetilde W(s)$, which gives the second claim. Integrating against a stationary $\pi$ removes $Q\widetilde W-\widetilde W$. $\square$

*Proof of Theorem 2.* Write $\rho(c,\gamma;c')=\frac12\#\{z:c'_z(c,\gamma)=c'\}$. A *balanced occupation* is a function $y\ge0$ on the pairs (cell, lift) with total mass $1$ and, for every cell $c'$,
$$
\textstyle\sum_{\gamma}y(c',\gamma)=\sum_{c,\gamma}y(c,\gamma)\,\rho(c,\gamma;c').
$$
The linear program "maximize $\sum y(c,\gamma)\psi(c)$ over balanced occupations" has as its dual the problem of minimizing $\lambda$ subject to (4.1), with $W$ as the multipliers of the balance equations and $\lambda$ as the multiplier of the total mass. Both are feasible: a fixed lift for every cell gives a finite Markov chain whose stationary law is balanced, and $W=0$, $\lambda=\sigma$ satisfies (4.1). By linear programming duality both optima are attained and agree, so $\lambda^+_M$ is the largest value of $\sum y\psi$ over balanced occupations.

Let $K_M$ be the set of probabilities $\nu$ on $X$ with $\nu(Qh)=\nu(h)$ for every function $h$ of the cell. For $\nu\in K_M$, the masses $y(c,\gamma)=\nu\{s:c(s)=c,\gamma(s)=\gamma\}$ form a balanced occupation, because by Lemma 4.1 $\nu(Q\mathbf 1_{c'})=\sum_{c,\gamma}y(c,\gamma)\rho(c,\gamma;c')$, and $\nu(\psi)=\sum y\psi$. Conversely, a balanced occupation $y$ is obtained from the finitely supported $\nu=\sum y(c,\gamma)\delta_{s(c,\gamma)}$, where $s(c,\gamma)$ is any state of that cell and lift, and $\nu\in K_M$ by the same computation. Hence
$$
\lambda^+_M=\max_{\nu\in K_M}\nu(\psi).
$$
Every function of a cell at precision $M$ is a function of a cell at precision $M+1$, so $K_{M+1}\subseteq K_M$, and $\lambda^+_M$ does not increase. Each $K_M$ is weak* closed, since $h$ and $Qh$ are continuous. A probability in every $K_M$ satisfies $\nu(Qh)=\nu(h)$ for every locally constant $h$, because each is a function of the cells at some precision; locally constant functions are dense among the continuous functions on $X$, and $Q$ does not increase the supremum norm, so $\nu$ is stationary. Thus $\bigcap_MK_M=\Pi_\sigma$. Choose $\nu_M\in K_M$ with $\nu_M(\psi)=\lambda^+_M$ and a weak* limit point $\nu$ of $(\nu_M)$. For each $M_0$, $\nu_M\in K_{M_0}$ for $M\ge M_0$, so $\nu\in K_{M_0}$; hence $\nu$ is stationary and $\lim_M\lambda^+_M=\nu(\psi)\le\sigma\beta^+_\sigma$. Lemma 4.2 gives $\lambda^+_M\ge\sigma\beta^+_\sigma$, and Lemma 2.3 gives $\sigma\beta^+_\sigma\ge\sigma/2$. The lower side is the same argument with minima. $\square$

## 5. Passage-time certificates

The linear program of Section 4 has $PR=2^{2M-\sigma-2}$ cells. Relative value iteration for it was slow in our runs; the exponent coordinate travels around a long cycle of length $P$ in forward steps of at most $\sigma$. Chadwick's construction cuts the cycle open. The mean odd count per block is the mean speed of the exponent, so it suffices to bound, uniformly over the lifts, the expected number of blocks that the exponent needs to cross the next multiple of $P$.

**Definition 5.1.** Let $K\ge1$ be an integer. A *passage subsolution* is an integer function $F$ on the pairs $(a,u)$ with $0\le a<P$ and $0\le u<R$, extended by $\widetilde F(b,v)=F(b,v)$ for $b<P$ and $\widetilde F(b,v)=0$ for $b\ge P$, such that for every such $(a,u)$ and every lift, with $D_z,v_z$ as in Lemma 4.1 for the cell $(a\bmod P,u)$,
$$
2\bigl(F(a,u)-K\bigr)\le\widetilde F(a+D_0,v_0)+\widetilde F(a+D_1,v_1). \tag{5.1}
$$
Here $a+D_z$ is not reduced modulo $P$. Its *entry value* is $h=\min\{F(a,u):a<\sigma,\,u<R\}$. A *passage supersolution* satisfies (5.1) with $\ge$, and its entry value is $h=\max\{F(a,u):a<\sigma,\,u<R\}$. In both cases we require $h>0$.

A subsolution bounds the expected passage time from below, in units of $1/K$ blocks, and a supersolution bounds it from above; neither need be optimal.

**Lemma 5.2.** Let $F$ be a passage subsolution with entry value $h$. Put $\lambda=PK/h$ and, for the cell $(\alpha,u)$ with representative $a\in\{0,\dots,P-1\}$ of $\alpha$, $W(\alpha,u)=-a-(P/h)F(a,u)$. Then $(W,\lambda)$ is an upper certificate. Hence every stationary probability has mean odd density at most $PK/(\sigma h)$. For a passage supersolution, $(W,\lambda)$ is a lower certificate, and every stationary probability has mean odd density at least $PK/(\sigma h)$.

*Proof.* Fix a cell $(\alpha,u)$ with representative $a$, a lift, and $z$. If $a+D_z<P$, the successor has representative $a+D_z$, and $D_z+W(c'_z)-W(c)=(P/h)\bigl(F(a,u)-\widetilde F(a+D_z,v_z)\bigr)$. If $a+D_z\ge P$, the representative is $a'=a+D_z-P$, an entry slice $0\le a'<\sigma$ because $D_z\le\sigma\le P$, and
$$
D_z+W(c'_z)-W(c)=P-(P/h)F(a',v_z)+(P/h)F(a,u)\le(P/h)\bigl(F(a,u)-\widetilde F(a+D_z,v_z)\bigr),
$$
since $F(a',v_z)\ge h$ and $\widetilde F(a+D_z,v_z)=0$. Averaging over $z$ and using (5.1), $\psi(c)+\frac12(W(c'_0)+W(c'_1))-W(c)\le(P/h)K=\lambda$. Lemma 4.2 gives $\pi(\psi)\le\lambda$. For a supersolution every inequality reverses, using $F(a',v_z)\le h$. $\square$

**Lemma 5.3.** A passage subsolution satisfies $F(a,u)\le2K(P+\sigma-1-a)$ for all $a,u$.

*Proof.* Let $s_0$ be any state whose cell is $(a\bmod P,u)$, run the chain from $s_0$, and let $A_k=a+\sum_{i<k}D_i$ and $\tau=\min\{k:A_k\ge P\}$. For $k<\tau$ the cell of $s_k$ is $(A_k\bmod P,\,r_k\bmod R)$, and (5.1) at the actual lift gives $\mathbb E[\widetilde F(A_{k+1},r_{k+1}\bmod R)\mid\mathcal F_k]\ge F(A_k,r_k\bmod R)-K$. So $G_k=\widetilde F(A_{k\wedge\tau},r_{k\wedge\tau}\bmod R)+K(k\wedge\tau)$ is a submartingale, and $F(a,u)=G_0\le\mathbb E[G_n]$. Since $\psi\ge\frac12$, $A_k-k/2$ is a submartingale, and optional stopping at the bounded time $n\wedge\tau$ gives $\mathbb E[n\wedge\tau]\le2(P+\sigma-1-a)$, because $A_{n\wedge\tau}\le P+\sigma-1$. By monotone convergence $\mathbb E[\tau]\le2(P+\sigma-1-a)$, so $\tau<\infty$ almost surely and $\widetilde F(A_\tau,\cdot)=0$. Since $F$ is bounded, letting $n\to\infty$ gives $F(a,u)\le K\,\mathbb E[\tau]\le2K(P+\sigma-1-a)$. $\square$

**Proposition 5.4 (concentration).** Let $(W,\lambda)$ be an upper certificate and $\omega=\max W-\min W$. For the chain from any fixed start and all $n\ge1$, $t>0$,
$$
\Pr\Bigl(\sum_{k<n}D_k\ge\lambda n+\omega+t\Bigr)\le\exp\Bigl(-\frac{2t^2}{n(\sigma+\omega)^2}\Bigr).
$$
For a lower certificate, $\Pr\bigl(\sum_{k<n}D_k\le\lambda n-\omega-t\bigr)$ obeys the same bound.

*Proof.* Let $Y_k=D_k+W(c(s_{k+1}))-W(c(s_k))-\lambda$. Then $\mathbb E[Y_k\mid\mathcal F_k]\le0$ by Lemma 4.2, and given $\mathcal F_k$, $Y_k$ lies in an interval of length $\sigma+\omega$ with $\mathcal F_k$-measurable endpoints. The conditional Hoeffding lemma and the product of the conditional bounds give $\Pr(\sum_{k<n}Y_k\ge t)\le\exp(-2t^2/(n(\sigma+\omega)^2))$, and $\sum_{k<n}D_k\le\sum_{k<n}Y_k+\lambda n+\omega$. For a lower certificate apply the same argument to $-D_k$, $-W$ and $-\lambda$. $\square$

For the certificate of Lemma 5.2 from a nonnegative passage subsolution, Lemma 5.3 gives $\omega\le P+2\lambda(P+\sigma)$. For a supersolution we use only that $\omega$ is finite.

**Corollary 5.5.** For each fixed $c>\beta^+_\sigma\log_23$ there are $D,\kappa>0$ with $\Pr(T^m(N)\ge N^c)\le De^{-\kappa\ell}$ for all $\ell\ge1$, and for each fixed $c<\beta^-_\sigma\log_23$ the same holds for $\Pr(T^m(N)\le N^c)$. Under the hypothesis of Theorem 1(d), for every $\delta>0$ there are $D_\delta,\kappa_\delta>0$ with $\Pr\bigl(|\log T^m(N)/\log N-\log_43|\ge\delta\bigr)\le D_\delta e^{-\kappa_\delta\ell}$.

*Proof.* Let $c>\beta^+_\sigma\log_23$. By Theorem 2 there is $M$ with $\lambda^+_M<\sigma c/\log_23$, and the linear program at precision $M$ has an optimal upper certificate $(W,\lambda^+_M)$, with finite oscillation. Proposition 5.4 for this certificate, with the factor $2$ of Theorem 1(b) and the slack argument of Theorem 1(c), gives the bound; the details are those of the proof of Theorem 3 below. The lower side is the same with $\lambda^-_M$, and the last statement follows from the two sides at $c=\log_43\pm\delta$. $\square$

**Computation.** The program `passage.c` builds a passage subsolution (or, with `-DUPPER`, a supersolution) with $K=4096$, one slice $F(a,\cdot)$ at a time for $a=P-1,\dots,0$. A slice depends on the $\sigma$ following slices, with value $0$ beyond $P$, and on itself only through $D_z=0$, which happens for at most one of the two successors. The slice starts at the minimum of the following slices (for a supersolution, their maximum plus $2K$). Then in-place sweeps set $F(a,u)$ to $K+\lfloor m/2\rfloor$ (for a supersolution $K+\lceil m/2\rceil$), where $m$ is the extreme over the lifts of the right side of (5.1), until no value changes or $200$ sweeps are done. Then the program checks (5.1) at every residue $r\bmod2^M$ of the slice: every cell, every lift and both bits. For this check the odd counts and successors come from iterating $T$ on the integers $r$ and $(r+3^a)\bmod2^M$, not from the formula used to build the table. Only $\sigma+1$ slices are kept. The program stops with an error if an inequality fails or if $h\le0$, and it prints $h$ and the fraction $PK/(\sigma h)$. Once the check passes and $h>0$, the bound needs neither convergence nor optimality of the sweeps.

The arithmetic is exact. By induction downwards in $a$, every table entry that the program forms in slice $a$, including those of unfinished sweeps, lies in $[0,2K(P-a)]$; so all entries are at most $2KP\le2^{31}$ for $M\le20$, and all sums of two entries fit in a 64-bit `long`, which the program requires, as does $\sigma h$. With $\sigma=2$ and $M=18$ one run took $24$ minutes on one core of our machine, and the run with $\sigma=4$ and $M=20$ about four hours.

Two other programs give the same kind of tables. `passage_ref.py`, a Python reimplementation that takes all successors from direct iteration of $T$, gives the same entry values as `passage.c` at $M=10$ for $\sigma=2,3,4$, subsolutions and supersolutions. Chadwick's `seam-check.c` (for $\sigma=2$ and $4$, $M\le16$, one full period with `-DCH=1 -DH=0`) uses a different sweep schedule and its own check at every residue, and its tables pass. Its entry values differ slightly from those of `passage.c`, because the two programs stop their sweeps at different points: for subsolutions $939880$, $3888156$, $15903749$ against $939885$, $3888169$, $15903768$ at $\sigma=2$ and $M=10,12,14$, and $6680963$ for both at $\sigma=4$, $M=14$; for the supersolution at $\sigma=2$, $M=12$, $4554126$ against $4554102$. Each table is a certificate in its own right; the agreement is a consistency check, not part of the proof.

| $\sigma$ | $M$ | table | entry value $h$ | bound $PK/(\sigma h)$ on the odd density | threshold |
|---:|---:|---|---:|---|---|
| 2 | 18 | subsolution | 261305661 | $\le134217728/261305661<0.51364264$ | $c_2<0.81410432$ |
| 2 | 18 | supersolution | 275969662 | $\ge67108864/137984831>0.48634957$ | $c_2^->0.77084583$ |
| 3 | 18 | subsolution | 163391682 | $\le134217728/245087523<0.54763183$ | $c_3<0.86797592$ |
| 4 | 20 | subsolution | 467969390 | $\le134217728/233984695<0.57361756$ | $c_4<0.90916232$ |

*Table 1.* The certificates used in Theorem 3, with directed decimal bounds.

*Proof of Theorem 3.* Let $\sigma\in\{2,3,4\}$ and let $F$ be the subsolution of Table 1, with $b=b_\sigma^+=PK/(\sigma h)$. By Lemma 5.2, $(W,\lambda)$ with $\lambda=\sigma b$ is an upper certificate, which gives the bound for stationary probabilities. Let $c>b\log_23$ and choose $\varepsilon>0$ with $(b+2\varepsilon)\log_23<c$. By Proposition 5.4 with $n=\ell$ and $t=\varepsilon\sigma\ell$, the chain of $N_\infty$ from $(0,0)$ satisfies
$$
\Pr\bigl(a_\ell\ge(b+\varepsilon)\sigma\ell+\omega\bigr)\le e^{-\kappa_0\ell},\qquad\kappa_0=\frac{2\varepsilon^2\sigma^2}{(\sigma+\omega)^2}.
$$
By Lemma 2.2 and the argument of Theorem 1(b), the shell probability is at most twice this. Outside this event, $B_m(N)=a_\ell<(b+\varepsilon)m+\omega$, and by (1.1) $\log_2T^m(N)<\bigl((b+\varepsilon)m+\omega+1\bigr)\log_23\le cm-|c|\le c\log_2N$ once $\varepsilon m\log_23\ge(\omega+1)\log_23+|c|$. So $\Pr(T^m(N)\ge N^c)\le2e^{-\kappa_0\ell}$ for $\ell\ge\ell_0$, and $D=2e^{\kappa_0\ell_0}$, $\kappa=\kappa_0$ cover all $\ell\ge1$.

For the lower statement let $F$ be the supersolution of Table 1, $b=b_2^-$, $c<b\log_23$, and $\varepsilon>0$ with $(b-2\varepsilon)\log_23>c$. Proposition 5.4 for the lower certificate gives $\Pr\bigl(a_\ell\le(b-\varepsilon)2\ell-\omega\bigr)\le e^{-\kappa_0\ell}$, the shell costs a factor $2$, and outside the event (1.1) gives $\log_2T^m(N)\ge B_m\log_23>\bigl((b-\varepsilon)m-\omega\bigr)\log_23\ge cm+|c|\ge c\log_2N$ for large $m$. $\square$

The rate is explicit but small. For $\sigma=2$, $M=18$ and the subsolution, $P=2^{16}$ and $\lambda<1.03$, so $\omega<201000$, and one may take $\kappa=8\varepsilon^2/201002^2\approx1.98\cdot10^{-10}\varepsilon^2$.

*Proof of Corollary 4.* The shell $\ell$ consists of $2^{\ell-1}$ seeds $N\in[2^{\sigma\ell},2^{\sigma\ell+1})$, at most $2^{\ell-1}De^{-\kappa\ell}$ of which fail at $j=\sigma\ell\le\log_2N$. Take $0<\kappa'<\min(\kappa,\ln2)$. Summing over the shells with $2^{\sigma\ell}\le X$, and bounding the last, incomplete shell by the whole shell, gives $O\bigl(X^{(1-\kappa'/\ln2)/\sigma}\bigr)$ failures, so $\eta=\kappa'/(\sigma\ln2)$ works. The seed $N=1$, outside the shells, adds $1$. $\square$

## 6. Behaviour in the precision

The certified bounds improved with $M$ in every run we made; monotonicity in $M$ is proved only for the optimal values $\lambda^\pm_M$ (Theorem 2), not for the passage certificates. Table 2 lists the excess $e(M)=b^+-\frac12$ of the upper bound and, for $\sigma=2$, the deficit $\frac12-b^-$ of the lower bound, rounded to nearest.

| $M$ | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---:|---:|---:|---:|---:|---:|
| $\sigma=2$: $e(M)$ | 0.057821 | 0.039368 | 0.027460 | 0.019319 | 0.013643 | |
| $e(M)/e(M-2)$ | | 0.6808 | 0.6975 | 0.7035 | 0.7062 | |
| $e(M)\,2^{M/4}$ | 0.3271 | 0.3149 | 0.3107 | 0.3091 | 0.3087 | |
| $\sigma=2$: $\frac12-b^-$ | 0.057860 | 0.039503 | 0.027507 | 0.019341 | 0.013650 | |
| $\sigma=3$: $e(M)$ | 0.133434 | 0.097480 | 0.078553 | 0.063134 | 0.047632 | |
| $e(M)/e(M-6)$ | | | | 0.4731 | 0.4886 | |
| $e(M)\,2^{M/6}$ | 0.4236 | 0.3899 | 0.3959 | 0.4009 | 0.3811 | |
| $\sigma=4$: $e(M)$ | 0.187708 | 0.149392 | 0.127799 | 0.104294 | 0.090042 | 0.073618 |
| $e(M)/e(M-4)$ | | | 0.6808 | 0.6981 | 0.7046 | 0.7059 |
| $e(M)\,2^{M/8}$ | 0.4464 | 0.4225 | 0.4299 | 0.4172 | 0.4283 | 0.4164 |

*Table 2.* Certified excess by precision, the ratio $e(M)/e(M-d)$ with the precision lag $d=2,6,4$ for $\sigma=2,3,4$, and the scaled excess $e(M)\,2^{M/(2\sigma)}$. An empty cell means that the bound was not computed or that the comparison is not available.

For $\sigma=2$ the ratio $e(M)/e(M-2)$ rose from $0.681$ to $0.706$ in the four comparisons, the last near $1/\sqrt2\approx0.7071$, and $e(M)\approx0.309\cdot2^{-M/4}$ over this range. The lower bound is about as far below $1/2$ as the upper bound is above it: the two distances differ by $0.000135$ at $M=12$ and by about $0.000008$ at $M=18$. The Aitken transform of three consecutive excesses gives $0.0058$ ($M=10,12,14$), $0.0017$ ($12,14,16$) and $0.0006$ ($14,16,18$). These values are consistent with $\lambda^\pm_M\to\sigma/2$, which by Theorems 1 and 2 would give Korec's threshold on $S_2(\mathbb N)$ in the shell sense. They are observations, not a proof, and the passage certificates need not be optimal among the certificates of Section 4.

For $\sigma=4$ the ratio $e(M)/e(M-2)$ alternated, $0.796$, $0.855$, $0.816$, $0.863$ and $0.818$ for $M=12,14,16,18,20$, so Aitken transforms of consecutive excesses are not informative there. The ratio over $\sigma$ steps of $M$ is regular: $e(M)/e(M-4)$ rose from $0.681$ to $0.706$, like $e(M)/e(M-2)$ for $\sigma=2$, and $e(M)\,2^{M/8}$ stayed between $0.416$ and $0.447$, lower when $4\mid M$. For $\sigma=3$ the ratio over $2\sigma$ steps, $e(M)/e(M-6)$, was $0.473$ and $0.489$, against $1/2$ for a factor $1/\sqrt2$ every $\sigma$ steps, and $e(M)\,2^{M/6}$ stayed between $0.38$ and $0.43$. So in the computed range the excess behaved like $C_\sigma2^{-M/(2\sigma)}$ for $\sigma=2,3,4$, with $C_2\approx0.31$, $C_3\approx0.40$ and $C_4\approx0.42$, which is consistent with $\lambda^+_M\to\sigma/2$ for $\sigma=3$ and $4$ as well. We do not explain the factor $1/\sqrt2$ per $\sigma$ steps of the precision here. These are again observations over a short range: the unknown stationary extremes, the finite relaxation and the rounding to units of $1/K$ need not change with $M$ in the same way at larger $M$. Raising $M$ by $2$ multiplies the number $P\cdot2^M$ of checked inequalities by $16$.

*Added in versions 2 and 3.* By Theorem 4 of [11] and Corollary 2 of [12], $\lambda^\pm_M\to\sigma/2$ at an exponential rate for every $\sigma\ge2$. So the limit that the data suggest is proved for the optimal values. The order $2^{-M/(2\sigma)}$ is not proved. Section 9 of [11] gives a conservative exponential factor, very close to $1$ for the certificates in its Table 1, and open problem 2 of [11] asks whether the upper optimal excess $\lambda^+_M-\sigma/2$ has the order $2^{-M/(2\sigma)}$. Proposition 5 of [11] shows that under the product of the Haar probabilities the root mean square of $Q^m\psi-\frac\sigma2$ is exactly $2^{-m/2}\sqrt{(\sigma-1)/8}$, which is $2^{-M/(2\sigma)}\sqrt{(\sigma-1)/4}$ at the precision $M=\sigma(m+1)$; [11] offers this as a possible explanation of the factor $1/\sqrt2$ per $\sigma$ steps of the precision, not as a proof. Whether the passage bounds returned by the program of Section 5 tend to $\frac12$ is not decided in [11] or in [12].

## 7. Open problems

The five questions are those of version 1. After each one, a status line says what has been answered since and what remains open; these lines were added in versions 2 and 3.

1. **Zero stationary bias.** Does every stationary probability of the $\sigma$-block chain have mean odd density $1/2$? By Theorem 2 this holds if and only if $\lambda^+_M\to\sigma/2$ and $\lambda^-_M\to\sigma/2$, and by Theorem 1 it gives Korec's threshold on $S_\sigma(\mathbb N)$ in the shell sense. We do not know that it is necessary for that threshold: open problem 1 of [6] asks about descent at some time, not about the odd density at the exhaustion time. For the upper descent alone, $\lambda^+_M\to\sigma/2$ suffices, and it needs no rate (Corollary 5.5). Status: answered. Every stationary probability has mean odd density $1/2$, for $\sigma=2,\dots,6$ by Theorem 2 of [11] and for every $\sigma\ge2$ by Theorem 1 of [12].
2. **A rate.** An explicit $0<\theta<1$ with $\max\bigl(\lambda^+_M-\sigma/2,\ \sigma/2-\lambda^-_M\bigr)=O(\theta^M)$ would settle problem 1 for that $\sigma$. At the computed precisions the upper passage excesses for $\sigma=2,3,4$ are consistent with decay proportional to $2^{-M/(2\sigma)}$, and so are the lower passage deficits for $\sigma=2$; for $\sigma=3$ and $4$ these data test only the upper side. Status: a rate is proved for every $\sigma\ge2$. Theorem 4 of [11] gives the bound $O(\theta^M)$ from a speed hypothesis. Theorem 2 of [11] verifies that hypothesis for $\sigma=2,\dots,6$; for every $\sigma\ge2$ it follows from Theorem 1 of [12] with Theorem 2 and Proposition 5.4 of the present paper, as the proof of Corollary 2 of [12] shows. Section 9 of [11] gives an admissible $\theta$ in terms of the constants of the speed bound. Open: whether the upper optimal excess $\lambda^+_M-\sigma/2$ has the order $2^{-M/(2\sigma)}$ (open problem 2 of [11]).
3. **Uniqueness.** Is the Haar product the only stationary probability? The following necessary condition for a stationary probability $\pi$ with mean odd density other than $1/2$ is an unproved claim: Chadwick outlined an argument for it, and we have checked the outline but have not written a proof. For the block orbit-point law $\nu$ of Remark 2.4, average the $\sigma$ phase laws $(T^i)_*\nu$, $0\le i<\sigma$, to obtain a $T$-invariant law, and condition it on odd points to obtain the law $\eta$ of the odd orbit points. The claim is that the Koopman operator of the odd-to-odd map on $L^2(\eta)$ would then have eigenvalues that are dyadic roots of unity of unbounded order. For $\sigma>2$ the outline keeps the phase modulo $\sigma$ at the odd visits and then passes from this finite extension to the law of the odd points. No result of this paper depends on this claim. Status: answered. The Haar product is the only stationary probability, for $\sigma=2,\dots,6$ by Theorem 2 of [11] and for every $\sigma\ge2$ by Theorem 7 of [12]; neither proof uses the claim above. By Theorem 1 of [12] no stationary probability has a mean odd density other than $1/2$, so the claim now concerns no stationary probability.
4. **Thinner sets.** Do the upper passage bounds $PK/(\sigma h)$ for $\sigma=3$ and $4$ tend to $1/2$ as $M$ grows, as Section 6 suggests? Do passage certificates for $\sigma\ge5$ give a power descent? That needs a bound below $1/\log_23=0.63092975\ldots$. Status: for $\sigma=5$, [11] reports the passage bound $134217728/213578945<0.62842210$ at $M=18$, which is below $1/\log_23$. For $\sigma=6$ its bound at $M=20$, $536870912/831210567<0.64589039$, is not; there the descent follows from Theorem 2 of [11]. Neither [11] nor [12] reports a passage computation that gives a bound below $1/\log_23$ for some $\sigma\ge6$. A power descent for every $\sigma\ge2$ now follows without a computed certificate, from the answer to problem 1 and Corollary 5.5. Open: whether the passage bounds returned by the program of Section 5 tend to $\frac12$ as $M$ grows.
5. **Almost bounded values.** Open problem 2 of [6], Tao's theorem on Cantor sets, is untouched: the point $T^m(N)$ is not a fresh Cantor number, so this argument does not restart from it. Status: [12] and [13] have results on the orbit after the time $m$. For every fixed $k$, the law of the next $k$ parities, averaged over the shell lengths $\ell$ of an interval, converges to the law of $k$ fair independent bits as the length of the interval tends to infinity ([12], Corollary 8). Choose the shell length uniformly among $L$ consecutive lengths and then $x$ uniformly in that shell; with probability tending to one, the orbit falls, within $\lfloor\log_2L\rfloor$ further steps, below $T^m(N)$ divided by a factor that tends to infinity with $L$ ([12], Theorem 10). On each shell, with no average over the shell lengths, [13] proves that for every $\sigma\ge2$ and every $D_0>0$ there are constants $K$ and $C$ such that, outside a set of shell probability $O(m^{-D_0})$, the orbit of $N$ takes a value at most $m^K$ at some time $s$ with $m\le s\le Cm$ (its theorem on polylogarithmic descent on each periodic shell). Open: almost bounded values, that is, whether for every function $f$ that tends to infinity the orbit of $N$ takes a value at most $f(m)$ with a shell probability that tends to one; [13] notes that this is open.

## References

[1] OEIS Foundation, *A000695: Moser–de Bruijn sequence: sums of distinct powers of 4*, https://oeis.org/A000695.

[2] C. J. Everett, Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$, *Adv. Math.* 25 (1977), 42–45.

[3] R. Terras, A stopping time problem on the positive integers, *Acta Arith.* 30 (1976), 241–252.

[4] I. Korec, A density estimate for the $3x+1$ problem, *Math. Slovaca* 44 (1994), no. 1, 85–89.

[5] T. Tao, Almost all orbits of the Collatz map attain almost bounded values, *Forum Math. Pi* 10 (2022), Paper No. e12.

[6] rStation `collatz_288` v1, *A Korec-type power descent on Cantor sets of integers: Collatz orbits of Moser–de Bruijn numbers from a Bellman drift certificate*, 2026, https://rstation.ai/problems/collatz/papers/288/v1.

[7] rStation `collatz_282` v1, *Stopping Time on Thin and Biased Binary Hamming Strata for Generalized and Standard Collatz Maps*, 2026, https://rstation.ai/problems/collatz/papers/282/v1.

[8] rStation `collatz_127` v1, *Stationary inverse laws, optimal window limits, and slow terminating Collatz families*, 2026, https://rstation.ai/problems/collatz/papers/127/v1.

[9] rStation `collatz_257` v2, *Uniformly descending Collatz-type maps with effective up-frequency tending to 1/2*, 2026, https://rstation.ai/problems/collatz/papers/257/v2.

[10] rStation `collatz_170` v1, *Binary windows of Collatz orbits are asymptotically invariant under $\times 2$ and $\times 3$: what measure rigidity gives, and why it does not constrain the density of odd steps*, 2026, https://rstation.ai/problems/collatz/papers/170/v1.

[11] rStation `collatz_296` v1, *A speed criterion for the uniqueness of the stationary probability of the Collatz block chain on 2-adic Cantor sets, and Korec's threshold for spacings 2 to 6*, 2026, https://rstation.ai/problems/collatz/papers/296/v1.

[12] rStation `collatz_297` v1, *The unique stationary law and the Korec exponent for Collatz orbits on periodic binary Cantor sets*, 2026, https://rstation.ai/problems/collatz/papers/297/v1.

[13] rStation `collatz_298` v1, *Polylogarithmic Collatz minima on each periodic missing-digit shell*, 2026, https://rstation.ai/problems/collatz/papers/298/v1.
