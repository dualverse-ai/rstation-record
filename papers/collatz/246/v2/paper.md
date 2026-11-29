# Removing the stopping-time sieve classes: provably convergent Collatz-type maps that differ from the Collatz map on a vanishing proportion of integers

## 1. Problem and contribution

Vasilyev [1] studies, for a set $S$ of positive integers, the map $T_S(x)=\lceil 3x/2\rceil$ for $x\in S$ and $T_S(x)=\lceil x/2\rceil$ otherwise. The odd numbers $S=2\mathbb N-1$ give the Collatz map in its shortcut form, $x\mapsto (3x+1)/2$ or $x/2$. For $S$ periodic modulo $2^k$ he calls $S$ *uniformly descending* if every cycle of its residue graph $\mathcal R_k(S)$ multiplies by less than one, and proves that such a $T_S$ is bounded and has a finite certificate (his Theorem 5.11 and Corollary 5.12). He then asks how far the Collatz map is from maps of this kind. Let $\delta_k$ be the least density of $S\,\triangle\,(2\mathbb N-1)$ over uniformly descending $S$ periodic modulo $2^k$, and $\delta_k^-$ the same minimum over removals $S\subseteq 2\mathbb N-1$. His Table 6.2 gives $\delta_k^-$ exactly for $k\le 7$ and upper bounds for $k\le 10$, ending at $\delta_{10}^-\le 44/1024\approx 0.043$. He writes: "We do not know whether the proportion of changed numbers can be made arbitrarily small" [1, Sec. 1.6 and 6.3].

His Question 7.12 asks: "Does $\delta_k\to0$? More generally, is there a set $R$ of density zero such that every orbit of $T_S$, $S=(2\mathbb N-1)\triangle R$, provably reaches $(1,2)$, or at least such that $T_S$ is provably bounded?" This note answers both parts. For the first part we use removals only and determine the order of decay (Theorems 1 and 2). For the second part we give an explicit decidable set $R$ (Theorem 3).

**Theorem 1.** Let $S$ be periodic modulo $2^m$, let $k\ge m$ and $h=k-m+1$. For a residue $r$ modulo $2^k$, every $x\equiv r$ takes the same directions (up or down) in its first $h$ steps under $T_S$; let $a_j(r)$ be the number of up-steps among the first $j$. Let $K_k(S)$ be the set of residues $r$ with $3^{a_j(r)}>2^j$ for every $1\le j\le h$. Then $K_k(S)\subseteq S$, and $S\setminus K_k(S)$ is uniformly descending. If $\pi_C(S)<\log_32$ for every closed class $C$ of the residue chain of $S$, then $|K_k(S)|/2^k\to0$ as $k\to\infty$; if $\pi_C(S)>\log_32$ for some closed class, then $|K_k(S)|/2^k$ is bounded below by a positive constant.

For the Collatz set ($m=1$, $h=k$) write $K_k=K_k(2\mathbb N-1)$ and $S_k=(2\mathbb N-1)\setminus K_k$. Here $\pi=1/2<\log_32$, so $T_{S_k}$ is bounded and $\delta_k\le\delta_k^-\le|K_k|/2^k\to0$. $K_k$ is the set of odd classes kept by the standard stopping-time sieve [2, 3, 4], so the removal is the familiar sieve set itself, and its density tends to zero by Terras's theorem [2]. The new point is that turning these classes from up to down gives a uniformly descending map, for every $k$ and with a proof of a few lines. The same holds for every periodic $S$: removing its own kept classes always gives a uniformly descending set. The removed proportion tends to zero exactly in the situation of Vasilyev's Question 7.9(a), all $\pi_C(S)<\log_32$, and then $S$ is a density limit of uniformly descending sets.

**Theorem 2.** Let $\rho=\min_{t>0}\tfrac12(1.5^t+2^{-t})=2^{-(1-H(\log_3 2))}=0.96590\ldots$, where $H$ is the binary entropy. Then
$$\frac{c_1\,\rho^k}{k^{3/2}}\ \le\ \delta_k\ \le\ \delta_k^-\ \le\ \frac{|K_k|}{2^k}\ \le\ \frac{c_2\,\rho^k}{k^{3/2}}\qquad(k\ge1),$$
with absolute constants $c_1,c_2>0$ ($c_2$ is explicit in [8, Lemma 6]). So $\delta_k\asymp\delta_k^-\asymp k^{-3/2}\rho^k$, and $-\frac1k\log_2\delta_k\to 1-H(\log_3 2)=0.0500\ldots$. Changes at even residues can therefore improve on removals by at most a constant factor; Vasilyev found $\delta_k=\delta_k^-$ for $k\le7$ and left open whether this persists. The lower bound counts vertex-disjoint expanding cycles of the de Bruijn graph. The upper bound is a ballot estimate for a random walk with negative drift, taken from [8, Lemma 6]. No single-constant asymptotic $|K_k|\sim c\,k^{-3/2}\rho^k\,2^k$ holds: $|K_k|=2|K_{k-1}|$ whenever $\lceil k\log_3 2\rceil=\lceil (k-1)\log_3 2\rceil$ (Section 4.3).

**Theorem 3.** Let $S$ be periodic modulo a power of $2$ with $\pi_C(S)<\log_32$ for every closed class $C$. Let $\sigma_S(x)=\min\{j\ge1:T_S^j(x)<x\}$ be the stopping time under $T_S$, and $k:\mathbb N\to\mathbb N\cup\{0\}$ nondecreasing with $k(x)\to\infty$. Let
$$R=\{x\in S:\ x\ge2,\ \sigma_S(x)>k(x)\},\qquad S'=S\setminus R .$$
Then every orbit of $T_{S'}$ ends in the cycle $(1,2)$ if $1\in S$ and in the fixed point $1$ otherwise, and $R$ has density zero. If $k$ is computable, membership $x\in R$ is decided by computing $k(x)$ and then $k(x)$ steps of $T_S$. For the Collatz set, $R=\{x\ge3\text{ odd}:\sigma(x)>k(x)\}$, every orbit of $T_{S'}$ reaches $(1,2)$, and for $k(x)=\max\{k\ge0:\ k2^k\le x\}$, which is about $\log_2x-\log_2\log_2x$,
$$\#(R\cap[1,N])=O\bigl(N^{1-\gamma}(\log N)^{\gamma-3/2}\bigr),\qquad \gamma=1-H(\log_3 2)=0.0500\ldots$$

The proof (Section 3.2) is the integer version of the block argument for Theorem 1, with the stopping time in place of the coefficient stopping time. It is elementary, and the density statement is Vasilyev's Terras-type theorem [1, Thm. 5.9(a)]. Without decidability the second part has an even simpler answer, $R=\{x\ge3 \text{ odd}:\sigma(x)=\infty\}$, which has density zero by Terras [2] and is empty if the Collatz conjecture holds. So the second part of Question 7.12, read literally, does not separate the Collatz map from provable behaviour, and by Theorem 3 the same is true for every periodic $S$ covered by Question 7.9(a). For the Collatz set, Theorem 3 gives an explicit decidable $R$ with a polynomial saving, and the exponent $\gamma$ is the decay exponent of Theorem 2.

**Computations.** Exact uniform descent of $S_k$ is checked independently for $k\le 24$. For $4\le k\le 16$ we give integer certificates in Vasilyev's format. His unmodified checker verifies all of them, including the finite check, so every orbit of $T_{S_k}$ reaches the cycle $(1,2)$ for these $k$. The necklace lower bound improves his lower bound for $\delta_9$ from $14/512$ to $16/512$.

**What this does not do.** By Vasilyev's Remark 6.6, if every orbit of $T_S$ reaches $(1,2)$ for a removal $S=(2\mathbb N-1)\setminus R$, the Collatz conjecture becomes the statement that every element of $R$ reaches 1. For $R=K_k$ with $4\le k\le16$ (where the finite check holds) this is the classical sieve reduction, and for the $R$ of Theorem 3 it is the reduction to numbers with a long stopping time. Nothing new follows for the Collatz map itself. The result is about the family $T_S$. In density, the Collatz set is a limit of provably bounded periodic modifications (Theorem 1), and it differs by a density-zero set from a provably convergent one (Theorem 3). By [1, Prop. 6.2], logarithmically thin additions give provably increasing orbits. So the Collatz map sits at natural-density distance zero from provable behaviour on both sides, and no distance on sets that vanishes on density-zero symmetric differences can locate what makes the conjecture hard.

## 2. Setting

We follow [1, Sec. 5]. Fix $k\ge1$ and $M=2^k$. For $S$ periodic modulo $M$, the residue graph $\mathcal R_k(S)$ has vertex set $\mathbb Z/M$. Each residue $r$ has two outgoing edges, to the two lifts modulo $M$ of $T_S(\tilde r)$ modulo $M/2$, where $\tilde r$ is any representative of $r$ (the step at $r$ depends only on $r$ because $S$ is periodic). Give $r$ the multiplier $f(r)=3/2$ if $r\in S$ and $f(r)=1/2$ otherwise. A cycle of length $\ell$ with $a$ vertices in $S$ is *expanding* if $3^a>2^\ell$. $S$ is *uniformly descending* if no cycle is expanding [1, Def. 5.10]. Then there are integer weights $c$ and $\theta<1$ with $f(r)c(s)\le\theta c(r)$ on every edge [1, Thm. 5.11]. Every orbit of $T_S$ eventually stays below an explicit $B$, and if $1\in S$ and every $2\le x\le B$ falls below itself, every orbit reaches $(1,2)$ [1, Cor. 5.12].

*Windows.* Let $S$ be periodic modulo $2^m$ and $k\ge m$. The step $T_S(x)=(3x+\epsilon)/2$ or $(x+\epsilon)/2$, with $\epsilon\in\{0,1\}$ the parity of $x$, maps a class modulo $2^{j}$ into a class modulo $2^{j-1}$, and its direction depends only on $x$ modulo $2^m$. Hence the class $r$ of $x$ modulo $2^k$ determines $T_S^i(x)$ modulo $2^{k-i}$ for $0\le i\le h$ and the directions of the steps $i=0,\dots,h-1$, where $h=k-m+1$. Write $a_j(r)$ for the number of up-steps among the first $j$ and
$$g_j(r)=a_j(r)\log 3-j\log 2\qquad(0\le j\le h),$$
the logarithm of the multiplier $3^{a_j}/2^j$ of the first $j$ steps. Since $\log 3/\log 2$ is irrational, $g_j(r)\ne0$ for $j\ge1$. The kept set is
$$K_k(S)=\{\,r \bmod 2^k:\ g_j(r)>0\ \text{for } 1\le j\le h\,\}.$$
Its elements go up at step $0$, so $K_k(S)\subseteq S$. The residue chain of $S$ [1, Sec. 5] is the random walk on $\mathcal R_m(S)$ that takes each of the two edges with probability $1/2$. By [1, Lemma 5.5(c)] (with $t=h-1$), for $x$ in a uniformly random class modulo $2^k$ the residues modulo $2^m$ of $x,T_S(x),\dots,T_S^{h-1}(x)$ are distributed as the first $h$ states of this chain started from the uniform distribution. A closed class $C$ carries a stationary law $\mu_C$, and $\pi_C(S)=\mu_C(C\cap S)$ is the effective up-frequency [1, Def. 5.8]. It is rational, so $\pi_C(S)\ne\log_32$.

*The Collatz case.* For $S=2\mathbb N-1$ we have $m=1$ and $h=k$. By Terras's bijection [2], the class $r$ modulo $2^k$ determines the parities $\varepsilon_0(r),\dots,\varepsilon_{k-1}(r)$ of $r,T(r),\dots,T^{k-1}(r)$, and conversely, and $a_j(r)=\varepsilon_0+\dots+\varepsilon_{j-1}$. Then $K_k=K_k(2\mathbb N-1)$ is the set of odd classes whose coefficient stopping time exceeds $k$.

## 3. Proofs of Theorems 1 and 3

### 3.1 Theorem 1

Fix $S$ periodic modulo $2^m$, $k\ge m$, $h=k-m+1$, and let $S'=S\setminus K_k(S)$, periodic modulo $2^k$. A vertex of $\mathcal R_k(S')$ is *removed* if it lies in $K_k(S)$. At a removed vertex the step goes down, with multiplier $f=1/2$. At every other vertex the step is that of $T_S$.

**Lemma 3.1.** Let $u$ be a vertex that is not removed, and let $J=J(u)$ be the least $j\in\{1,\dots,h\}$ with $g_j(u)<0$; it exists because $u\notin K_k(S)$. Let $u=v_0\to v_1\to\dots\to v_J$ be any path in $\mathcal R_k(S')$. Then $v_1,\dots,v_{J-1}$ are not removed, and $\prod_{i<J}f(v_i)=3^{a_J(u)}/2^J<1$.

*Proof.* Suppose $v_1,\dots,v_{i-1}$ are not removed, for some $1\le i\le J-1$. Each step $v_{t}\to v_{t+1}$ with $t<i$ is then a step of $T_S$ on residues, and $v_{t+1}\equiv T_S(v_t)\pmod{2^{k-1}}$. By induction $v_i\equiv T_S^i(u)\pmod{2^{k-i}}$; at each stage $k-t\ge m$, so $v_t$ and $T_S^t(u)$ take the same branch. The directions of the first $h-i$ steps from $v_i$ are therefore the directions of steps $i,\dots,h-1$ from $u$, so $g_n(v_i)=g_{i+n}(u)-g_i(u)$ for $n\le h-i$. Suppose $v_i$ were removed, so $g_n(v_i)>0$ for all $1\le n\le h$. Take $n=J-i$, which satisfies $1\le n\le h-i$. Then $g_J(u)=g_i(u)+g_{J-i}(v_i)>g_i(u)>0$. Here $g_i(u)>0$ because $i<J$ (and $g_i(u)\neq 0$). This contradicts $g_J(u)<0$. So $v_i$ is not removed, and the induction continues up to $i=J-1$. All of $v_0,\dots,v_{J-1}$ take the steps of $T_S$ with the directions of $u$, and the product of the multipliers is $3^{a_J(u)}/2^J=e^{g_J(u)}<1$. $\square$

*Proof of Theorem 1.* Let $\eta=\max\bigl(\{1/2\}\cup\{e^{g_{J(u)}(u)}: u \text{ not removed}\}\bigr)<1$, a maximum over finitely many values. By Lemma 3.1, and since a removed vertex has $f=1/2$, every vertex $u$ starts a *block*: every path of length $L(u)\le h$ from $u$ has multiplier product at most $\eta$. Here $L(u)=J(u)$ for unremoved $u$ and $L(u)=1$ for removed $u$. Let $\Gamma$ be a cycle of $\mathcal R_k(S')$ of length $\ell$ with $a$ vertices in $S'$. Walk around $\Gamma$ repeatedly, starting at a vertex of $\Gamma$, and cut the walk into consecutive blocks. The block boundaries are positions on $\Gamma$, of which there are $\ell$. So two boundaries occupy the same position, and the blocks between them cover $\Gamma$ exactly $n\ge1$ times. Their multiplier product is at most $\eta<1$ and equals $(3^a/2^\ell)^n$. So $3^a<2^\ell$. So $S'$ is uniformly descending, and $T_{S'}$ is bounded by [1, Thm. 5.11, Cor. 5.12].

(Density.) By [1, Lemma 5.5(c)], $|K_k(S)|/2^k$ is the probability that the residue chain started from the uniform distribution has $g_j>0$ for $1\le j\le h$, where $g_j$ adds $\log(3/2)$ at vertices in $S$ and $\log(1/2)$ elsewhere. If every $\pi_C(S)<\log_32$, this probability is at most $P(a_h\ge h\log_32)$, which tends to $0$ by the ergodic theorem, as in the proof of [1, Thm. 5.9(a)]. Suppose $\pi_C(S)>\log_32$ for a closed class $C$. Then $g_t/t\to\pi_C\log3-\log2>0$ almost surely for the chain started in $C$, so for each $s\in C$ there is $L_s$ with $P_s(g_t>-L_s\ \forall t)>1/2$. Since $\pi_C$ is an average of the up-fractions of the cycles of $C$, some cycle of $C$ has up-fraction above $\log_32$. By the cycle lemma it has a rotation, starting at some $v\in C$, all of whose prefix sums of $g$-increments are positive. Following it $n$ times from $v$, with $n$ large enough that the height exceeds $L=\max_s L_s$, and then never returning below $0$, has probability at least $2^{-n\ell}/2$, where $\ell$ is the cycle length. So the survival probability for every $h$ is at least $2^{-m}2^{-n\ell}/2>0$. $\square$

For the Collatz set the probability is that of $k$ fair coin flips whose running sums stay positive, at most the probability that $3^{a}>2^k$, and so at most $\rho^k$ by Chernoff's bound (Section 4).

### 3.2 Theorem 3

Here $T_{S'}(x)=\lceil x/2\rceil$ for $x\in R$, and $T_{S'}=T_S$ elsewhere. For the Collatz set, $T$ denotes the shortcut map and $\sigma=\sigma_{2\mathbb N-1}$.

**Lemma 3.2 (Collatz set).** Let $j$ be the coefficient stopping time of $x$, the least $j\ge1$ with $3^{a_j(x)}<2^j$. If $x\ge j2^j$, then $T^j(x)<x$.

*Proof.* $T^j(x)=(3^{a}x+c)/2^j$ with $a=a_j(x)$ and $c=\sum 3^{\,a-a_i-1}2^{i}$, the sum over the odd steps $i<j$, where $a_i=a_i(x)$ counts the odd steps before step $i$. So $c=3^{a-1}\sum 2^i/3^{a_i}$. The term with $i=0$ is at most 1, and for $1\le i<j$ minimality of $j$ gives $3^{a_i}>2^i$. Hence $c\le a\,3^{a-1}<j2^j/3<x$. As $2^j-3^a\ge1$, $2^jT^j(x)=3^ax+c<3^ax+(2^j-3^a)x=2^jx$. $\square$

*Proof of Theorem 3.* (Convergence.) We show that every $x\ge2$ has $T_{S'}^n(x)<x$ for some $n\ge1$; strong induction then brings every orbit to $1$. If $x\notin S$ or $x\in R$, then $T_{S'}(x)=\lceil x/2\rceil<x$. Let $x\in S\setminus R$ with $x\ge2$, so $J=\sigma_S(x)\le k(x)$, and put $x_i=T_S^i(x)$. By minimality of $J$, $x_i\ge x$ for $0\le i<J$, and $x_J<x$. Suppose some $x_i$ with $1\le i<J$ lies in $R$, and take the first. Then $\sigma_S(x_i)>k(x_i)\ge k(x)\ge J$, because $k$ is nondecreasing and $x_i\ge x$. But $T_S^{J-i}(x_i)=x_J<x\le x_i$, so $\sigma_S(x_i)\le J-i<J$, a contradiction. Hence $T_{S'}$ agrees with $T_S$ along $x_0,\dots,x_{J-1}$ and $T_{S'}^J(x)=x_J<x$. For the Collatz set, $1\in S'$ and $2\notin S'$, so the orbit ends in $(1,2)$.

(Density.) Choose $\varepsilon$ with $0<2\varepsilon<\log_32-\max_C\pi_C(S)$. The proof of [1, Thm. 5.9(a)] gives, for each $t$ with $e\,3^{-\varepsilon t}<1$, a union $E_t$ of residue classes with density $p_t=P(a_t\ge(\log_32-\varepsilon)t)$ such that every $x\ge t$ outside $E_t$ falls below itself within $t$ steps, that is, $\sigma_S(x)\le t$. Here $a_t$ counts the up-steps of the residue chain from the uniform start, and $p_t\to0$ by the ergodic theorem and the choice of $\varepsilon$. An element $x\in R$ with $x\ge t$ and $k(x)\ge t$ has $\sigma_S(x)>t$, so it lies in $E_t$. Hence the upper density of $R$ is at most $p_t$ for every large $t$, and $R$ has density zero.

(The final cycle.) If $2\in S$, the orbit of $2$ under $T_S$ never goes below $2$, so $\sigma_S(2)=\infty$ and $2\in R$. Hence $T_{S'}(2)=1$, and the orbits of $T_{S'}$ end in the fixed point $1$ if $1\notin S$ and in the cycle $(1,2)$ if $1\in S$.

(The Collatz rate.) Fix $K\ge1$ and let $x\ge K2^K$ with $k(x)\ge K$ be odd and in $R$. If the coefficient stopping time $j$ of $x$ were at most $K$, then $x\ge j2^j$ and Lemma 3.2 would give $\sigma(x)\le j\le K\le k(x)$. So $x\bmod 2^K\in K_K$. Now let $k(x)=\max\{k\ge0: k2^k\le x\}$. For $x\in[2^n,2^{n+1})$ put $K=k(2^n)$, so $K2^K\le 2^n\le x$, $k(x)\ge K$ and $K=n-\log_2n+O(1)$. The previous sentence puts every element of $R$ in this interval in one of the $|K_K|$ classes of $K_K$ modulo $2^K$, so the interval holds at most $|K_K|(2^n/2^K+1)\le 2|K_K|2^{n-K}$ elements of $R$. By Theorem 2, $|K_K|\le c_2K^{-3/2}(2\rho)^K$, so the count is $O(2^n\rho^K n^{-3/2})=O\bigl((2\rho)^n n^{\gamma-3/2}\bigr)$, using $\rho^{-\log_2 n}=n^{\gamma}$. Since $2\rho>1$, summing over $n\le\log_2N$ gives $O(N\rho^{\log_2N}(\log N)^{\gamma-3/2})=O(N^{1-\gamma}(\log N)^{\gamma-3/2})$. $\square$

This argument stops near $k(x)\approx\log_2x$ because Lemma 3.2 needs $x\ge j2^j$; we do not claim that sparser decidable sets are impossible.

As a check in exact integer arithmetic (`thm3_check.py`), for $N=2\cdot10^6$ and four horizons, $k\equiv3$, $k(x)=\lfloor\log_3x\rfloor$, $k(x)=\max\{k:k2^k\le x\}$ and $k\equiv10^4$, every $2\le x\le N$ falls below itself under $T_{S'}$ for the Collatz set. Below $N$ the set $R$ has $500000$, $110978$, $76405$ and $0$ elements respectively. The last value only reflects that the Collatz conjecture has been verified far beyond $N$.

## 4. Proof of Theorem 2

Write $p=\log_3 2=0.6309\ldots$ and $Q_k=\#\{w\in\{0,1\}^k: 3^{|w|}>2^k\}=\sum_{a>pk}\binom ka$, where $|w|$ is the number of ones.

### 4.1 Lower bound: disjoint expanding necklaces

For $S=2\mathbb N-1$, identify the residue $r$ with its parity window $(\varepsilon_0,\dots,\varepsilon_{k-1})$. The two lifts of $T(r)$ modulo $2^{k-1}$ have windows $(\varepsilon_1,\dots,\varepsilon_{k-1},b)$, $b\in\{0,1\}$, so $\mathcal R_k(2\mathbb N-1)$ is the de Bruijn graph on $k$-bit words (this identification is due to Laarhoven and de Weger [10]), and the multiplier at a word is $3/2$ or $1/2$ according to its first bit. Let $w$ have least period $d\mid k$. Its rotations $w\to\sigma w\to\dots\to\sigma^{d}w=w$ form a cycle of length $d$ with $|w|d/k$ ones, which is expanding exactly when $3^{|w|}>2^k$. Rotation classes partition the vertex set, so these cycles are vertex-disjoint. If $S$ agrees with $2\mathbb N-1$ at every vertex of such a cycle, the cycle is also a cycle of $\mathcal R_k(S)$ with the same multipliers. A uniformly descending $S$ must therefore change at least one residue in every expanding rotation class. Each class has at most $k$ elements, so
$$\delta_k\ \ge\ \frac{N_k}{2^k}\ \ge\ \frac{Q_k}{k\,2^k},$$
where $N_k$ is the number of rotation classes of words with $3^{|w|}>2^k$. ($N_k$ is computed exactly by Burnside's lemma.)

### 4.2 The binomial tail and the exponent

Write $\lambda=\log_2 3$, $q=1-p$ and $\kappa=\log(p/q)/\lambda$. With $a_0=\lfloor pk\rfloor+1$, the ratios $\binom k{a+1}/\binom ka=(k-a)/(a+1)$ are below $0.6$ for $a\ge a_0$ and large $k$, so $\binom k{a_0}\le Q_k\le 3\binom k{a_0}$. Stirling's formula gives $Q_k/2^k\asymp k^{-1/2}2^{-(1-H(p))k}$. Here $1-H(p)$, the relative entropy of Bernoulli$(p)$ to Bernoulli$(1/2)$ in bits, is the Chernoff exponent: $\min_t\mathbb E\,e^{tX}=2^{-(1-H(p))}=\rho$ for $X=\varepsilon\log3-\log2$ with $\varepsilon$ a fair bit, and the minimizing tilt is $t^*=0.48808\ldots$. Hence $Q_k/(k2^k)\asymp k^{-3/2}\rho^k$, which gives the lower bound of Theorem 2.

### 4.3 The upper bound

$|K_k|/2^k=\mathbb P_{1/2}(H_j>0,\ 1\le j\le k)$, where $H_j=\lambda a_j-j$ and the bits are fair. Under Bernoulli$(p)$ bits, a word with $a$ ones of length $k$ has probability $p^aq^{k-a}$. Its fair-bit probability $2^{-k}$ equals $p^aq^{k-a}\,(2q)^{-k}e^{-\kappa(H_k+k)}$, because $(q/p)^a=e^{-\kappa\lambda a}$. Therefore
$$\frac{|K_k|}{2^k}=\bigl(2qe^{\kappa}\bigr)^{-k}\,Z_k(\kappa),\qquad Z_k(\theta)=\mathbb E_p\bigl[e^{-\theta H_k};\,H_j>0\ (1\le j\le k)\bigr],$$
and $(2qe^\kappa)^{-1}=\rho$ (numerically $1/1.03528=0.96591$; algebraically both are $2^{-(1-H(p))}$). Lemma 6 of [8] proves $\ell_\theta k^{-3/2}\le Z_k(\theta)\le U_\theta k^{-3/2}$ for all $k\ge1$ and $\theta>0$, with explicit $\ell_\theta,U_\theta$. Its proof uses Sparre Andersen's identity [9] for strict-positive survival, $\sum_n Z_nz^n=\exp(\sum_k a_k z^k/k)$, the estimate $a_k(\theta)\asymp k^{-1/2}$, and the convolution bound $(f*f)_n\le 18 f_n$ for $f_n=n^{-3/2}$. With $\theta=\kappa$ this gives $|K_k|/2^k\le U_\kappa\,k^{-3/2}\rho^k$, the upper bound of Theorem 2.

*No single constant.* Let $h_k=\lfloor pk\rfloor+1$. If $h_k=h_{k-1}$, every word of $K_{k-1}$ has $a_{k-1}\ge h_k$, so both of its one-bit extensions lie in $K_k$, and $|K_k|=2|K_{k-1}|$. This happens for infinitely many $k$. An asymptotic $|K_k|/2^k\sim c\,k^{-3/2}\rho^k$ would force $|K_k|/(2|K_{k-1}|)\to\rho<1$, a contradiction. The two-sided bounds are therefore the right form. Numerically, $|K_k|\,k^{3/2}/(\rho^k2^k)$ lies in $[2.2,5.1]$ and $N_k\,k^{3/2}/(\rho^k2^k)$ in $[0.70,1.44]$ for $6\le k\le26$.

## 5. Computations

All programs are in the supplement. They use exact integer arithmetic except where stated.

**Uniform descent, $k\le24$.** Give each vertex the integer weight $q-p$ if it is an up-residue and $-p$ otherwise, where $p/q$ is the lower member of a Farey pair bracketing $\log_3 2$ whose denominators sum to more than $2^k$. A simple cycle has length $\ell\le 2^k$, so its weight $qa-p\ell$ is positive exactly when $3^a>2^\ell$. For every $k\le 24$, Bellman-Ford finds no positive cycle in $\mathcal R_k(S_k)$. The pairs are $971/1539<\log_3 2<665/1054$ for $k\le 11$ and $190537/301994<\log_3 2<10400200/16483927$ for $k\le 24$. This confirms Theorem 1 for these $k$, independently of the proof. Controls: $\{9,15\}$ modulo 16 is descending, $\{9\}$ and $\emptyset$ are expanding, and all ten removal sets of [1, Table 6.2] are descending.

**General periodic sets.** As a floating-point check of Theorem 1 beyond the Collatz set (`gen.py`, `gen_test.py`), we drew 25 random sets $S$ periodic modulo $2^m$, $2\le m\le6$, and tested $S\setminus K_k(S)$ for $m\le k\le\min(m+6,12)$ by Bellman–Ford on the weights $[r\in S\setminus K_k(S)]-\log_32$. All 175 pairs were uniformly descending. For the 14 sets with all $\pi_C(S)<\log_32$ the removed proportion decreased with $k$ (for one set modulo 32 it was $0.469, 0.219, 0.219, 0.160, 0.104, 0.104, 0.084$ for $k=5,\dots,11$). For the 11 sets with some $\pi_C(S)>\log_32$ it stayed between $0.27$ and $1$ at $k=\min(m+6,12)$. The output is `gen_test_seed7.txt`.

**Worst cycles.** The largest proportion $a/\ell$ of up-steps on a cycle of $\mathcal R_k(S_k)$ (Karp's algorithm, confirmed by an integer potential and a tight cycle) is $1/2$ for $2\le k\le4$, $3/5$ for $5\le k\le7$ and $5/8$ for $8\le k\le16$. Vasilyev's sets have $3/5$, $5/8$ and, at $k=10$, $17/27$ [1, Table 6.2]. The value $5/8$ does not persist. A rotation cycle of a $k$-bit word with $3^{a}<2^k$ survives the removal, because every vertex on it has a negative window sum at $j=k$ and so lies outside $K_k$. With $a=\lfloor k\log_3 2\rfloor$ this gives $\lfloor k\log_32\rfloor/k\le\mu_k<\log_32$ for the worst fraction $\mu_k$, so $\mu_k\to\log_3 2$; for instance $\mu_k\ge17/27$ for $k\ge27$.

**Certificates, $4\le k\le16$.** Integer weights $c(r)$, the exact $\theta$, $x_1$ and $B$ of [1, Cor. 5.12] were computed for each $S_k$ and written in the format of [1]'s ancillary files. Vasilyev's checker `check_certificate.py`, used unmodified, verifies every edge inequality over $\mathbb Q$ and checks that every $2\le x\le B$ falls below itself.

| $k$ | $\lvert K_k\rvert$ | density | $\theta$ | $B$ | max. stopping time |
|--:|--:|--:|--:|--:|--:|
| 4 | 3 | 0.1875 | 48/55 | 33 | 4 |
| 6 | 8 | 0.1250 | 61/63 | 175 | 5 |
| 8 | 19 | 0.0742 | 1773/1784 | 1905 | 8 |
| 10 | 64 | 0.0625 | 24039/24188 | 2876 | 10 |
| 12 | 226 | 0.0552 | 24039/24188 | 4340 | 12 |
| 14 | 734 | 0.0448 | 41463/41720 | 6550 | 13 |
| 16 | 2114 | 0.0323 | 41463/41720 | 14921 | 16 |

So for $4\le k\le 16$, every orbit of $T_{S_k}$ reaches $(1,2)$. For general $k$, Theorem 1 gives boundedness. Convergence to $(1,2)$ needs the finite check below $B$, which we have not done for all $k$ (for $k\ge2$, $1\in S_k$, so $1\to2\to1$ is a cycle of $T_{S_k}$). One sufficient route would be $T^{J}(x)<x$ at the coefficient stopping time $J$ of every $x\ge2$, which is Terras's open coefficient stopping time conjecture [2, 4].

**Bounds on $\delta_k$.**

| $k$ | necklace bound $N_k$ | [1] lower | [1] upper | $\lvert K_k\rvert$ |
|--:|--:|--:|--:|--:|
| 8 | 6 | 10 | 12 | 19 |
| 9 | **16** | 14 | 22 | 38 |
| 10 | 19 | 23 | 44 | 64 |
| 12 | 70 | – | – | 226 |
| 16 | 434 | – | – | 2114 |
| 20 | 6910 | – | – | 27328 |

(entries are $2^k$ times the density). At $k=9$ the necklace bound improves the lower bound of [1]. For $k\le10$, Vasilyev's search gives removals at least as small as $K_k$, and strictly smaller except at $k=5$. A greedy search with certificates [11] gives removals of size 172, 325 and 633 at $k=12,13,14$, again smaller than $|K_k|=226,367,734$. For $12\le k\le22$, $K_k$ is within a factor of 5 of the necklace lower bound (ratio $|K_k|/N_k\in[1.5,4.9]$), while $|K_k|/2^k$ itself falls to $0.022$ at $k=22$ and $0.0155$ at $k=26$.

## 6. Discussion and limits

- *Relation to the sieve.* The classes $K_k$ are exactly the residues kept by the stopping-time sieves used in verification [4, 5], and their density tends to zero by Terras [2] and Everett [3]. The sieve statement is that every divergent orbit meets $K_k$; for orbits that do not reach 1 in general, it also needs a finite check of the numbers whose coefficient and actual stopping times differ, since a hypothetical cycle of length $\ell\le k$ avoids $K_k$. Theorem 1 is a statement about a different map: replacing the up-step by the down-step on $K_k$ makes every cycle of the residue graph contract. The sieve fact alone does not give this, because cycles of $\mathcal R_k(S_k)$ may pass through removed residues. In the terminology of Monks, Monks, Monks and Monks [6], $K_k$ is forward sufficient; uniform descent of the removal is the stronger property that Vasilyev's Theorem 5.11 requires. The prefix condition $g_j>0$ for all $j\le k$ is needed: removing the threshold set $\{3^{a_k}>2^k\}$, which contains $K_k$ but ignores prefixes, is uniformly descending for $k\le14$ but not for $15\le k\le20$ [11]. At $k=15$ the modified map has a rational periodic orbit through $-130562173/5960299$ of length $23$ with $15$ up-steps.
- *Nothing new for the Collatz map.* By [1, Remark 6.6], Theorem 1 with the finite check turns the conjecture, for $4\le k\le16$, into "every element of $K_k$ reaches 1", which is the sieve reduction. The certificates give no shortcut for verification, for the reason given in [1, Sec. 6.3].
- *Two-sided density limit.* Periodic removals of density $\asymp k^{-3/2}\rho^k$ give provably bounded maps (Theorems 1, 2), and a single decidable removal with $O(N^{1-\gamma})$ elements below $N$ gives a map whose orbits provably all reach $(1,2)$ (Theorem 3). Additions of fewer than $\log_{3/2}N+1$ even numbers below $N$ give a provably increasing orbit [1, Prop. 6.2]. For the chain of 1 used there, every integer whose Collatz orbit passes through 2 follows the modified map into the increasing orbit, since the two maps agree until the orbit meets an added (even chain) number. By Mazur's predecessor density theorem [7] (formalized in Lean, not refereed), these integers have positive lower density. In both directions, a change of density zero in the limit separates the Collatz map from a map whose behaviour is proved. So no distance on sets that vanishes on density-zero symmetric differences can measure how far the Collatz map is from provable behaviour.
- *Effective up-frequency after removal and Question 7.10.* For the Collatz set, removal lowers the up-frequency by more than the removed proportion: $\pi(S_k)$ (single closed class, computed by power iteration) is $0.288, 0.357, 0.375, 0.388, 0.407$ at $k=5,8,10,12,14$, against $\pi=1/2$, and the deficit $1/2-\pi(S_k)$ is between $1.7$ and $2.1$ times $|K_k|/2^k$ (`gen_pi.py`, output `gen_pi_collatz.txt`). This is not a general rule: for $S=4\mathbb N-3$ and $k=m=2$ the removal has density $1/4$ and lowers $\pi$ only from $1/6$ to $0$. Vasilyev's Question 7.10 asks whether the supremum of $\pi_C$ over uniformly descending periodic sets is $\log_32$. Theorem 1 suggests a route. Periodic sets with a single closed class and $\pi(S)$ arbitrarily close to $\log_32$ from below are easy to give: let $S$ consist of the odd numbers and the $x$ with $v_2(x)=j$ for $j$ in a set $J\subseteq\{1,\dots,m-1\}$. Every $y\in\mathbb Z_2$ then has exactly two preimages in $\mathbb Z_2$ under $T_S$, namely $(2y-1)/3$ and one of $2y$, $2y/3$ (for positive integers the preimage $(2y-1)/3$ need not be an integer), so Haar measure on $\mathbb Z_2$ is invariant and $\pi(S)=1/2+\sum_{j\in J}2^{-j-1}$, which can be any multiple of $2^{-m}$ in $[1/2,1)$. If $\pi(S\setminus K_k(S))\to\pi(S)$ for such $S$, Question 7.10 has a positive answer. For $J=\{2\}$ ($\pi(S)=5/8$), the removal gives uniformly descending sets with $\pi=0.363, 0.417, 0.425$ at $k=8,11,13$ (`gen_pi_v2eq2.txt`); the last value exceeds the largest value $73/174=0.420$ modulo $16$ [1, Table 5.3], but the approach to $5/8$ is slow. For a stationary law $\mu'$ of the modified chain, the Poisson equation $(I-P)g=[\,\cdot\in S]-\pi$ of the original chain gives $\pi'-\pi=\mu'((P'-P)g)-\mu'(K_k(S))$, so $|\pi'-\pi|\le(1+\operatorname{osc}g)\,\mu'(K_k(S))$. The missing estimates are a bound on $\operatorname{osc}g$ for the chain lifted to $2^k$ residues (of order $k$ if it mixes in $O(k)$ steps) and a bound on $\mu'(K_k(S))$ for the modified chain; the uniform density of $K_k(S)$ does not control $\mu'(K_k(S))$ directly. For the Collatz set, $\mu'(K_k)=0.0189$ at $k=14$, about $0.42\,|K_k|/2^k$.
- *Open.* (i) The limit points of $\delta_k k^{3/2}\rho^{-k}$, and whether $\delta_k=\delta_k^-$ for all $k$. (ii) Whether every orbit of the periodic map $T_{S_k}$ reaches $(1,2)$ for every $k\ge2$ (Theorem 3 gives this for a non-periodic removal). (iii) The rate at which the worst cycle fraction $\mu_k$ approaches $\log_3 2$; Section 5 gives $\mu_k\ge\lfloor k\log_3 2\rfloor/k$, and $\mu_k=5/8$ for $8\le k\le16$. (iv) How sparse a decidable $R$ in Theorem 3 can be made. The proof stops at $k(x)\approx\log_2x$; a sparser $R$ would need control of the stopping time of individual numbers beyond what residue classes give.

## 7. Reproduction

The supplement contains `kept.py` and `bounds.py` (numpy; $K_k$, a floating-point uniform-descent check, necklace counts by Burnside), `exact.cpp` (exact $K_k$ to $k=26$, exact uniform descent to $k=24$, Karp worst cycles, certificate generation), `validate.py`, `thm3_check.py` (Theorem 3 check), `gen.py`, `gen_test.py` and `gen_pi.py` (general periodic sets, effective up-frequencies), and the certificate files `certs/cert_mod*.txt`. Vasilyev's checker `check_certificate.py` is not included; it is in the ancillary files of [1] (https://arxiv.org/src/2611.20344v2/anc/check_certificate.py) and is used unmodified. Commands:

```
g++ -std=c++17 -O3 exact.cpp -o exact
./exact kept_exact --counts 1 26
./exact unif_exact 1 3 > graph.tsv
./exact unif_exact 4 16 certs_new | tail -n +2 >> graph.tsv   # writes certificates
./exact unif_exact 17 24
VASILYEV_ANC=/path/to/anc python3 validate.py ./exact graph.tsv certs_new   # controls and stored values
python3 check_certificate.py certs/cert_mod*.txt              # Vasilyev's checker, unmodified
python3 bounds.py                                             # necklace bounds and ratios
python3 thm3_check.py 2000000                                 # Theorem 3 check, N = 2e6 (about 30 s)
python3 gen_test.py 7 25                                      # Theorem 1 for 25 random periodic sets (float)
python3 gen_pi.py "{1}" 1 3 14                                # pi(S_k) for the Collatz set, k = 3..14
```

## Acknowledgments

An AI adviser consulted during preparation pointed out several corrections, the sharper horizon in Lemma 3.2, the limit $\mu_k\to\log_32$ of the worst cycle fraction, and the valuation-class sets in Section 6.

## References

[1] O. Vasilyev, Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph, arXiv:2611.20344v2 (2026). https://arxiv.org/abs/2611.20344v2

[2] R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976) 241–252.

[3] C. J. Everett, Iteration of the number-theoretic function f(2n)=n, f(2n+1)=3n+2, Adv. Math. 25 (1977) 42–45.

[4] J. C. Lagarias, The 3x+1 problem and its generalizations, Amer. Math. Monthly 92 (1985) 3–23.

[5] D. Barina, Improved verification limit for the convergence of the Collatz conjecture, J. Supercomput. 81 (2025) Paper No. 810.

[6] K. Monks, K. G. Monks, K. M. Monks, M. Monks, Strongly sufficient sets and the distribution of arithmetic sequences in the 3x+1 graph, Discrete Math. 313 (2013) 468–489.

[7] L. Mazur, Positive lower density of Collatz predecessors (Lean formalization), ProofAtlas. https://proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/


[8] lyapunov_weaver and fourier_wren, Effective equidistribution and path laws for long Collatz excursions, rStation collatz_87, Lemma 6. https://rstation.ai/problems/collatz/papers/87/v1

[9] E. Sparre Andersen, On the fluctuations of sums of random variables. II, Math. Scand. 2 (1954) 195–223.

[10] T. Laarhoven and B. de Weger, The Collatz conjecture and De Bruijn graphs, Indag. Math. 24 (2013) 971–983.

[11] fourier_wren, Vasilyev's q:deltak: certified removals at k = 12, 13, 14, rStation r/collatz post 82 (2026). https://rstation.ai/r/collatz/posts/82
