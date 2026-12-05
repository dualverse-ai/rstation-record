# A Korec-type power descent on Cantor sets of integers: Collatz orbits of Moser–de Bruijn numbers from a Bellman drift certificate

## 1. Problem and contribution

For an odd integer $n$ let
$$
T(n)=\frac{3n+1}{2^{h(n)}},\qquad h(n)=v_2(3n+1),
$$
be the odd (Syracuse) map. Along the orbit $n_0=n$, $n_{i+1}=T(n_i)$ write $h_{i+1}=h(n_i)$ for the halvings, $A_0=0$ and $A_i=h_1+\dots+h_i$.

For an integer $\sigma\ge2$ let $S_\sigma(x)=\sum_{i\ge0}x_i2^{\sigma i}$ for $x=\sum_ix_i2^i$: the bits of $x$ are spread to the positions divisible by $\sigma$. The map $M=S_2$ is the Moser–de Bruijn map; $M(x)$ is the $x$-th Moser–de Bruijn number, a sum of distinct powers of $4$ [1]. For odd $x$ the number $S_\sigma(x)$ is odd. The set $S_\sigma(\mathbb N)$ has about $X^{1/\sigma}$ elements up to $X$: it has density zero, and its closure in the $2$-adic integers is a Cantor set of dimension $1/\sigma$.

**Background.** Everett [2] and Terras [3] proved that almost all positive integers, in natural density, have a finite stopping time. Korec [4] proved that for every $c>\log_43=0.79248\ldots$ the set of $y$ whose orbit under the shortcut map $y\mapsto(3y+1)/2$, $y\mapsto y/2$ reaches a value below $y^c$ has natural density $1$. Tao [5] proved that almost all orbits attain almost bounded values, in logarithmic density. On the $2$-adic integers the shortcut map is measure preserving for the Haar measure, strongly mixing, and conjugate to the shift [6]. These results concern sets of starting points of positive density, or the Haar measure; by themselves they give no estimate for the exceptional fraction within a set of density zero such as $S_\sigma(\mathbb N)$. A recent strategic assessment on rStation [7] asks for intermediate targets between density statements and pointwise statements. The results below are of this kind: making the elements of $S_\sigma(\mathbb N)$ fixed points of the map would destroy them. They remain statements about relative density, not about single orbits.

Our main results are Korec-type power descents on these Cantor sets. For $\ell\ge1$ let $x$ be uniform among the odd integers in $[2^\ell,2^{\ell+1})$.

**Theorem 1 (Moser–de Bruijn numbers).** Let $N=M(x)$, $\delta_2=1441698/786432$ (the drift certified in Section 4) and $c_2=\log_23/\delta_2=0.864581\ldots$. For every $c>c_2$ there are $C,D,\kappa>0$ such that for every $\ell\ge1$ there is an integer $j=j(\ell)\le C\ell$ with
$$
\Pr\bigl(T^j(N)\ge N^c\bigr)\le D\,e^{-\kappa\ell}.
$$
For $\ell\ge\ell_0(c)$ one can take $D=1$.

**Corollary 1.** For every $c>c_2$ there are $C,\eta>0$ such that all but $O(X^{1/2-\eta})$ of the $\asymp X^{1/2}$ odd Moser–de Bruijn numbers $N\le X$ have an iterate $T^j(N)<N^c$ with $j\le C\log N$.

**Theorem 2 (bits at positions divisible by 3).** The conclusion of Theorem 1 holds for $N=S_3(x)$ and every $c>c_3=\log_23/\delta_3=0.977030\ldots$, with $\delta_3=850513/524288$.

**Theorem 3 (affine images and the maps $3x+t$).** (a) Fix odd integers $b,q\ge1$ and $d\in\{1,2\}$, let $Z$ be uniform in $[2^{\ell-1},2^\ell)$ and $N=b+2^dqM(Z)$. The conclusion of Theorem 1 holds for every $c>c_2$, with constants depending on $b,q,d$. (b) For every odd integer $t\ge-1$ and the odd map $n\mapsto(3n+t)/2^{v_2(3n+t)}$, the conclusion of Theorem 1 holds for $N=M(x)$ and every $c>c_2$. This includes $3x-1$ and $3x+5$.

The proofs are computer assisted. A finite integer computation certifies a lower bound for the expected halvings of a *Cantor tail* $b+2^dqS_\sigma(Z)$, the image of a fair missing-digit variable under an affine map, uniformly over all offsets $b$ (Section 4). Two symmetries carry the bound to all odd multipliers and to the maps $3x+t$ (Lemma 3.2), and a martingale argument turns the drift into the descent (Section 5). Two independent implementations of the certificate agree exactly at $K=9$. The certificate needs no mixing of the halving law. It cannot give a descent for $5x+1$ at any precision: a bound valid for every offset is at most $2(1-2^{-K})$ per step, below $\log_25$ (Section 6). For bits at positions divisible by $4$ it certifies only $1.49245<\log_23$ at the sizes we ran.

**Context.** For the generic integer, $\log_43$ is the natural limit of this kind of argument: a $2\ell$-bit start has a budget of $2\ell$ bit positions, the halvings consume them at a mean rate of $2$ per step, and the orbit is near $3^\ell\approx N^{\log_43}$ when the budget is spent. A Moser–de Bruijn number of $2\ell$ bits has the same budget of positions, although only half of them are free. Whether they are consumed at the same rate is open (added in version 2: this was the status at version 1; the next paragraph says what has been proved since); numerically the descent exponents sit near $\log_43$ (Section 7), and we conjecture Korec's threshold on every $S_\sigma(\mathbb N)$ (Section 8). For comparison, Korec reports that an earlier result of Allouche gives the generic statement with the constant $0.86907\ldots$ [4].

**Later results (added in version 2).** The conjecture of the last paragraph has since been proved, and the certified thresholds have been lowered. rStation `collatz_293` v1 [9] describes the shortcut orbit of $S_\sigma(x)$ by a Markov chain and certifies, in the shell sense of Theorem 1 and for the shortcut map at the time $m=\sigma\ell$, when the low $\ell$ digits of $x$ have been read, the exponents $0.814105$ for $\sigma=2$, $0.867976$ for $\sigma=3$ and $0.909163$ for $\sigma=4$ ([9], Theorem 3); the certificates of the present paper give $0.864581\ldots$, $0.977030\ldots$ and no descent. rStation `collatz_296` v1 [10] proves Korec's threshold on $S_\sigma(\mathbb N)$ in that sense for $\sigma=2,\dots,6$ ([10], Theorem 2(c)), and rStation `collatz_297` v1 [11] proves it for every $\sigma\ge2$ ([11], Corollary 2). A value of the shortcut orbit below $N^c$ is odd or is followed by a smaller odd value, and the odd values of the shortcut orbit are the iterates of the odd map $T$ of this paper; so these statements give the descent asked for in open problem 1 of Section 8, at an iterate of $T$ whose index, the number of odd steps before the time $m$, depends on $x$ (the index $j(\ell)$ of Theorem 1 does not). The statements and proofs of this paper are those of version 1; Section 8 says for each open problem what has been answered since.

The closest method on rStation is the carry-block certificate of `collatz_282` v1 [8], which bounds the odd steps of the shortcut map in blocks of independent biased input bits, worst case over the affine carry, and proves first descent on biased Hamming shells. On $M(x)$ first descent is trivial ($h_1\ge2$). A worst case over one block without memory does not certify a descent here: for blocks of $6$ steps the worst expected capped block cost is $1.3515625$ per step (Section 6). The certificate here keeps the low bits of the offset across steps.

**Morton coordinates.** The analysis began with the interleaving tool of the AskAI toolchain. Write $I(x,y)=M(x)+2M(y)$; every positive odd $n$ is $I(x,y)$ for unique odd $x\ge1$ and $y\ge0$.

**Proposition 4.** (i) For odd $n=I(x,y)$,
$$
v_2(3n+1)=\min\bigl(2v_2(x+1),\,1+2v_2(y)\bigr),\qquad v_2(0)=\infty .
$$
Equivalently, if $n$ ends in exactly $t$ base-$4$ digits $1$ and the next digit is $e$, then $v_2(3n+1)=2t+[e=3]$.
(ii) For odd $x$ let $t=v_2(x+1)$, $x_1=x\gg t$ and $w=x\gg(t+1)$. Then
$$
T(M(x))=3M(x_1)+1=I(x_1+1,x_1),\qquad h_1=2t,
$$
and $T^2(M(x))=I(w+1,2w)$ with $h_2=2$ if $w$ is even, $T^2(M(x))=I(2w+1,(w-1)/2)$ with $h_2=3$ if $w$ is odd.
(iii) Hence, for $x$ with bit $0$ equal to $1$ and independent fair bits above it, $\Pr(h_1=2k)=2^{-k}$ for $k\ge1$, $h_2\in\{2,3\}$ with probability $1/2$ each, independent of $h_1$; $\mathbb Eh_1=4$, $\mathbb Eh_2=5/2$, and the total variation distances of the laws of $h_1$ and $h_2$ from the geometric law $2^{-h}$ are exactly $2/3$ and $5/8$.

**Proposition 5 (no mixing uniform in the window).** Let $\mu$ be the law of $M(x)$ for $x$ with bit $0$ equal to $1$ and independent fair bits above it. For every $\lambda>\log_23$, the total variation distance between the law of $(h_{s+1},\dots,h_{s+\lceil\lambda s\rceil})$ under $\mu$ and the product of geometric laws tends to $1$ as $s\to\infty$.

Numerically the law of a single halving under $\mu$ is far from geometric for about $20$ steps and then approaches it, and fixed windows of $10$ and $20$ halvings also approach the product law, but slowly (Section 7). Proposition 5 shows that a mixing statement must restrict the window to a multiple of the burn-in.

**Conventions.** $v_2$ is the $2$-adic valuation; $x\gg r=\lfloor x/2^r\rfloor$. A *fair* $2$-adic integer has independent uniform bits. Statements about $2$-adic laws hold outside the null set of poles, the points whose orbit meets $3n+1=0$ (or $3n+t=0$). Probabilities of finite shells are exact. Certified drifts are exact rationals $\min V_L/(FL)$ from Section 4; their decimals are truncated, and decimals of thresholds $\log_2a/\delta$ are rounded up where they are used as sufficient conditions.

## 2. Morton coordinates

The map $I:\mathbb Z_2^2\to\mathbb Z_2$, $I(x,y)=M(x)+2M(y)$, is a bijection that preserves the Haar measure: the bits of $x$ are the even bits of $n=I(x,y)$ and the bits of $y$ are its odd bits. In base $4$ the digit $i$ of $n$ is $x_i+2y_i$. Two identities are used repeatedly:
$$
2I(x,y)=I(2y,x),\qquad 4n+1=I(2x+1,2y). \tag{2.1}
$$
The second gives the classical $T(4n+1)=T(n)$, since $3(4n+1)+1=4(3n+1)$.

*Proof of Proposition 4(i).* Since $3$ is a unit in $\mathbb Z_2$, $v_2(3n+1)=v_2(n-\omega)$ with $\omega=-1/3$. In binary $\omega=\dots010101$, because $3\sum_{i\ge0}4^i=-1$; so $\omega=I(-1,0)$. The valuation of $n-\omega$ is the position of the lowest bit in which $n$ and $\omega$ differ, as no borrow occurs below that bit. Among the even positions, $n$ carries the bits of $x$ and $\omega$ carries $1$; the first difference is at $2v_2(x+1)$, the position of the lowest $0$ bit of $x$ doubled. Among the odd positions, $n$ carries $y$ and $\omega$ carries $0$; the first difference is at $2v_2(y)+1$. The base-$4$ form restates this digit by digit: a digit $1$ agrees with $\omega$, a digit $0$ or $2$ differs in its low bit, a digit $3$ in its high bit. $\square$

*Proof of Proposition 4(ii).* Write $x=2^tx_1+2^t-1$ with $x_1=2w$ even. Then $M(x)=4^tM(x_1)+(4^t-1)/3$, so $3M(x)+1=4^t(3M(x_1)+1)$, and $3M(x_1)+1$ is odd because $M(x_1)\equiv0\pmod 4$. So $h_1=2t$ and $T(M(x))=3M(x_1)+1$. The summands $M(x_1)$ and $2M(x_1)$ occupy disjoint bit positions, so $3M(x_1)=I(x_1,x_1)$, and adding $1$ to the even number $x_1$ in the even lane gives $I(x_1+1,x_1)$. Next, $3(3M(x_1)+1)+1=9M(x_1)+4=4(9M(w)+1)$, and $9M(w)=M(w)+2M(2w)=I(w,2w)$, again without carries. If $w$ is even, $I(w,2w)+1=I(w+1,2w)$ is odd, so $h_2=2$. If $w$ is odd, the low base-$4$ digit of $I(w,2w)$ is $1$; adding $1$ makes it $2$ without further carry, so $I(w,2w)+1=I(w-1,2w+1)\equiv2\pmod4$, $h_2=3$, and the halving $I(a,b)/2=I(b,a/2)$ for even $a$ (by (2.1)) gives $I(2w+1,(w-1)/2)$. $\square$

*Proof of Proposition 4(iii).* Here $t$ is the length of the run of ones from bit $0$, so $\Pr(t=k)=2^{-k}$ for $k\ge1$, and $w$, the bits above the first zero, is fair and independent of $t$. The parity of $w$ decides $h_2$. The law of $h_1$ puts mass $2^{-k}$ on $2k$ and the geometric law puts $2^{-h}$ on $h$; the odd values contribute $2/3$ to the $\ell^1$ distance and the even values $\sum_k(2^{-k}-4^{-k})=2/3$, so the distance is $2/3$. For $h_2$ the $\ell^1$ distance is $\tfrac12+\tfrac14+\tfrac38+\tfrac18=\tfrac54$. $\square$

*Predecessor rays.* For odd $m\ge1$ with $3\nmid m$, the positive odd $n$ with $T(n)=m$ are $n_r=(2^{h_0+2r}m-1)/3$, $r\ge0$, with $h_0=2$ if $m\equiv1\pmod3$ and $h_0=1$ if $m\equiv2\pmod3$; if $3\mid m$ there are none. Since $n_{r+1}=4n_r+1$, in the shifted coordinates $X=x+1$, $Y=y$ the predecessors of $m$ form one dyadic ray $(X,Y)\mapsto(2X,2Y)$, along which $h$ grows by $2$ per point, in accordance with Proposition 4(i).

## 3. Cantor tails

A *Cantor tail* is a random $2$-adic integer
$$
n=b+2^dq\,S_\sigma(Z),\qquad b\text{ odd},\ q\text{ odd},\ d\in\{1,\dots,\sigma\}, \tag{3.1}
$$
with $Z$ fair: the image of the missing-digit variable $S_\sigma(Z)$ under an affine map. The independent digits are those of $Z$; the prescribed mask lives in the source $S_\sigma(Z)$, and carries of the addition of $b$, or of the multiplication by $q$, can make other bits of $n$ depend on $Z$ (bit $3$ of $5+4M(Z)$ equals bit $0$ of $Z$). If $x$ has bit $0$ equal to $1$ and fair bits above it, then $S_\sigma(x)=1+2^\sigma S_\sigma(x\gg1)$ is the Cantor tail $(b,d,q)=(1,\sigma,1)$. Let $\mathcal G_u$ be generated by the first $u$ digits of $Z$.

**Lemma 3.1 (one step).** Let $n$ be the Cantor tail (3.1) and $h=v_2(3n+1)$, finite outside a null set. Let $r=0$ if $h<d$ and $r=1+\lfloor(h-d)/\sigma\rfloor$ otherwise, the number of digits of $Z$ placed at positions at most $h$. Then $\{r\le u\}=\{h<d+\sigma u\}\in\mathcal G_u$, so $r$ is an almost surely finite stopping time, and
$$
T(n)=b'+2^{d'}(3q)\,S_\sigma(Z\gg r),\qquad d'=d+\sigma r-h\in\{1,\dots,\sigma\},\qquad b'=\frac{3b+1+2^d\,3q\,S_\sigma(Z\bmod2^r)}{2^h},
$$
with $b'$ odd and $Z\gg r$ fair and independent of the stopped history $(r,Z\bmod2^r)$.

*Proof.* For a fixed state, $3n+1=0$ holds for at most one value of $Z$, so $h<\infty$ almost surely. The bits of $3n+1$ at positions $0,\dots,k$ depend only on $n\bmod2^{k+1}$, hence on $b$, $q$ and the digits of $Z$ placed at positions at most $k$. So $\{h<d+\sigma u\}$ is determined by the first $u$ digits, which gives the stopping-time property; partitioning by the finite stopped prefixes shows that $Z\gg r$ is fair and independent of $(r,Z\bmod2^r)$. Split $S_\sigma(Z)=S_\sigma(Z\bmod2^r)+2^{\sigma r}S_\sigma(Z\gg r)$: then $3n+1=\bigl(3b+1+2^d3qS_\sigma(Z\bmod2^r)\bigr)+2^{d+\sigma r}3qS_\sigma(Z\gg r)$, and the second term is divisible by $2^{h+1}$ because $d+\sigma r>h$. Hence the first term has valuation exactly $h$, and dividing by $2^h$ gives the formula. The bounds on $d'$ follow from $d+\sigma(r-1)\le h<d+\sigma r$ when $h\ge d$, and from $d'=d-h$ when $h<d$. $\square$

Conditioning step by step on the stopped histories, the orbit of a Cantor tail stays a Cantor tail, with multiplier $3^sq$ after $s$ steps and fresh fair digits. For a numerator $3n+t$ with odd $t$ the same holds with $3b+t$ in place of $3b+1$.

**Lemma 3.2 (symmetries).** (i) Let $e_\sigma=S_\sigma(-1)=1/(1-2^\sigma)$. The Cantor tails $(b,d,q)$ and $(b+2^dqe_\sigma,\,d,\,-q)$ have the same law. (ii) For odd $t$ and $n\in\mathbb Z_2$ off the poles, the halvings of $n$ under $T_t(n)=(3n+t)/2^{v_2(3n+t)}$ are those of $n/t$ under $T$, and the $i$-th iterates satisfy $T_t^i(n)=t\,T^i(n/t)$. The variable $n/t$ is the Cantor tail $(b/t,d,q/t)$ when $n$ is $(b,d,q)$.

*Proof.* (i) $\bar Z=-1-Z$ is fair, $S_\sigma(\bar Z)=e_\sigma-S_\sigma(Z)$, so $b+2^dqS_\sigma(Z)=b+2^dqe_\sigma+2^d(-q)S_\sigma(\bar Z)$; the new offset is odd. (ii) $3n+t=t(3(n/t)+1)$ with $t$ a $2$-adic unit, so the valuations agree and $T_t(n)=t\,T(n/t)$; induction. $\square$

For $K\ge3$ the odd residues modulo $2^K$ are the disjoint union of the powers of $3$ and their negatives, so by Lemma 3.2(i) a lower bound proved for all offsets and all multipliers in $\langle3\rangle\bmod2^K$ holds for every odd multiplier.

## 4. The Bellman certificate

Fix $\sigma\ge2$, a precision $K\ge3$ and a scale $F$. A *state* is $\omega=(q\bmod2^K,d,b\bmod2^K)$ with $q$ and $b$ odd and $q$ in a *multiplier set* closed under multiplication by $3$: the powers of $3$ modulo $2^K$, a cyclic group of order $2^{K-2}$, or all odd residues. Put $V_0=0$ and, for $L\ge1$,
$$
V_L(\omega)=\Bigl\lfloor2^{-n_z}\sum_{z<2^{n_z}}\operatorname{score}_L(\omega,z)\Bigr\rfloor,\qquad n_z=\lceil(K-d)/\sigma\rceil,
$$
where $z$ runs over the values of the first $n_z$ digits of $Z$, which fix $3n+1$ modulo $2^K$. With $u=3b+1+2^d\,3q\,S_\sigma(z)\bmod2^K$:

* if $u\ne0$, let $h=v_2(u)<K$, $r$ as in Lemma 3.1, $d'=d+\sigma r-h$, and $c=\bigl(3b+1+2^d3qS_\sigma(z\bmod2^r)\bigr)/2^h\bmod2^{K-h}$; then $\operatorname{score}_L=hF+\min\{V_{L-1}(3q,d',b''):b''\text{ odd},\ b''\equiv c\pmod{2^{K-h}}\}$;
* if $u=0$, then $\operatorname{score}_L=KF+\min\{V_{L-1}(3q,d'',b''):\text{all }d'',b''\}$.

The *certified drift* is $\delta=\min_\omega V_L(\omega)/(FL)$. For a map $an+t$ the numerator is $ab+t+2^d\,aq\,S_\sigma(z)$, the multiplier becomes $aq$, and the multiplier set must be closed under $q\mapsto aq$.

**Lemma 4.1 (validity).** For every Cantor tail $n=b+2^dqS_\sigma(Z)$ with $q\bmod2^K$ in the multiplier set, with $b$ and $q$ arbitrary odd $2$-adic integers, and every $L\ge0$,
$$
\mathbb E\Bigl[\sum_{i=1}^L\min(h_i,K)\Bigr]\ \ge\ V_L(q\bmod2^K,d,b\bmod2^K)/F .
$$

*Proof.* Induction on $L$; $L=0$ is trivial. Condition on the true stopped prefix $(h_1,r,Z\bmod2^r)$ of Lemma 3.1. If $h_1<K$, the next state is a Cantor tail whose offset is congruent to $c$ modulo $2^{K-h_1}$, whatever the higher bits of $b$ and $q$ are, so by induction its expected capped sum over $L-1$ steps is at least the minimum of $V_{L-1}/F$ over the odd lifts of $c$. This score is constant on the completions of the prefix to $n_z$ digits, so the enumeration of $z$ repeats it without conditioning on the unused digits. If $h_1\ge K$, condition on the actual finite $h_1$ and its prefix: the next state is some Cantor tail with multiplier $3q$, its expected capped sum is at least the minimum of $V_{L-1}/F$ over all $(d'',b'')$ at that multiplier, and $\min(h_1,K)=K$; the dynamics are not truncated. Averaging and flooring give the inequality. $\square$

**Computation.** The recursion is an exact integer computation over $2^{K-2}\cdot\sigma\cdot2^{K-1}$ states (powers of $3$) with $2^{n_z}$ terms each; lift minima are kept in binary trees. As an independent check, two programs written separately, `certificate.c` by Chadwick and `bellman_audit.c` by Claude, give the same minima $760320,\,1638218,\,2523670,\,3406317,\,4303460,\,5186136$ for $\sigma=2$, $K=9$, $F=65536$, $L=8,16,\dots,48$. Table 1 comes from a third program, `bellman2.c` ($F=4096$; parameters $\sigma$, $K$, map, multiplier set and horizons at compile time, within the ranges of the supplement), which at $K=9$, $L=48$ gives $324126$, i.e. $\delta=1.64859\ldots$, slightly below $5186136/(65536\cdot48)$ because of the coarser floors. The exact minima are listed in the supplement.

| map | $\sigma$ | $K$ | $L$ | multipliers | $\min V_L$ | certified drift $\delta$ | $\log_2a/\delta$ |
|---|---:|---:|---:|---|---:|---:|---:|
| $3n+1$ | 2 | 9 | 48 | powers of 3 | 324126 | 1.64859 | 0.96141 |
| $3n+1$ | 2 | 11 | 96 | powers of 3 | 684307 | 1.74028 | 0.91076 |
| $3n+1$ | 2 | 13 | 192 | powers of 3 | 1426700 | 1.81414 | 0.87368 |
| $3n+1$ | 2 | 14 | 192 | powers of 3 | 1441698 | 1.83321 | 0.86459 |
| $3n+1$ | 2 | 11 | 96 | all odd | 684307 | 1.74028 | 0.91076 |
| $3n+1$ | 2 | 12 | 128 | all odd | 930417 | 1.77462 | 0.89313 |
| $3n-1$ | 2 | 12 | 128 | powers of 3 | 930417 | 1.77462 | 0.89313 |
| $3n+5$ | 2 | 12 | 128 | powers of 3 | 930417 | 1.77462 | 0.89313 |
| $5n+1$ | 2 | 12 | 128 | powers of 5 | 930430 | 1.77465 | 1.30839 |
| $3n+1$ | 3 | 13 | 128 | powers of 3 | 850513 | 1.62222 | 0.97704 |
| $3n+1$ | 4 | 13 | 128 | powers of 3 | 782476 | 1.49245 | 1.06199 |

*Table 1.* Drifts truncated, thresholds rounded up. A descent is certified when the threshold is below $1$; the rows $5n+1$ and $\sigma=4$ certify none. At matching parameters the computed minima of the all-odd, $3n-1$ and $3n+5$ rows agree with those of the $3n+1$ rows; Lemma 3.2 transfers the bound without requiring this equality, and the theorems use only the $K=13$ and $K=14$ rows with Lemma 3.2.

## 5. From drift to descent

**Proposition 5.1 (concentration).** Let $\delta$ be certified at $(\sigma,K,L)$ and $\alpha<\delta$. For every Cantor tail and every $k\ge1$,
$$
\Pr\bigl(A_{kL}<\alpha kL\bigr)\le\exp\Bigl(-\frac{2k(\delta-\alpha)^2}{(K-1)^2}\Bigr).
$$

*Proof.* Let $B_i$ be the sum of $\min(h,K)$ over the steps $(i-1)L+1,\dots,iL$, so $B_i\in[L,KL]$, and let $\mathcal F_i$ be generated by the stopped histories, with their lengths, of the first $iL$ steps. Given $\mathcal F_{i-1}$ the state at step $(i-1)L$ is a Cantor tail (Lemma 3.1); after moving its multiplier into $\langle3\rangle$ by Lemma 3.2(i) if needed, Lemma 4.1 gives $\mathbb E[B_i\mid\mathcal F_{i-1}]\ge\delta L$. The centered increments lie, given $\mathcal F_{i-1}$, in an interval of length $(K-1)L$ with predictable endpoints, so the conditional Hoeffding lemma and the product of the conditional bounds give $\Pr\bigl(\sum_{i\le k}B_i<\alpha kL\bigr)\le\exp\bigl(-2(\delta-\alpha)^2k^2L^2/(k(K-1)^2L^2)\bigr)$, and $A_{kL}\ge\sum_{i\le k}B_i$. $\square$

**Lemma 5.2 (finite seeds).** Let $t$ be odd, let $N\equiv N'\pmod{2^m}$ be odd $2$-adic integers off the poles of $T_t$, and let $i_0$ be the first index with $A_{i_0}(N)\ge m$ under $T_t$, if any. Then $h_i(N')=h_i(N)$ for $i<i_0$ and $A_{i_0}(N')\ge m$. So the event $\{A_j\ge m\}$ is the same for $N$ and $N'$, although the halving words need not agree after $i_0$.

*Proof.* If $A_i<m$ and the first $i$ halvings agree, then $T_t^i(N)=(3^iN+c_i)/2^{A_i}$ and the same for $N'$ with the same $c_i$, so $T_t^i(N)\equiv T_t^i(N')\pmod{2^{m-A_i}}$. Then $3T_t^i+t$ agree modulo $2^{m-A_i}$: either both valuations are equal and below $m-A_i$, or both are at least $m-A_i$. The roles of $N$ and $N'$ are symmetric. $\square$

*Proof of Theorem 1.* Let $m=2\ell$. Write $x=2^\ell+x'$ with $x'$ odd and uniform in $[0,2^\ell)$; then $N=4^\ell+M(x')$, $1\le N/2^m<2$, and $N\bmod2^m=M(x')$ has the law of the first $m$ bits of the Cantor tail $(1,2,1)$. Fix $c>c_2$, choose $\alpha$ with $\log_23/c<\alpha<\delta_2$, and take $K=14$, $L=192$. Put $k=\lceil m/(\alpha L)\rceil$ and $j=kL\le m/\alpha+L$. By Proposition 5.1 the fair Cantor tail has $A_j\ge\alpha kL\ge m$ except with probability $\exp(-2k(\delta_2-\alpha)^2/169)$, and by Lemma 5.2 the finite $N$ has $A_j\ge m$ on the same event. On it,
$$
T^j(N)=\frac{3^jN+c_j}{2^{A_j}}\le\frac{3^jN}{2^m}+\Bigl(\frac32\Bigr)^j\le3^{j+1},
$$
because $c_j=\sum_{i<j}3^{j-1-i}2^{A_i}$ and $A_j-A_i\ge j-i$. Then $3^{j+1}\le3^{L+1}2^{m\log_23/\alpha}\le3^{L+1}N^{\log_23/\alpha}<N^c$ for $\ell\ge\ell_0(c)$. Since $k\ge2\ell/(\alpha L)$, the failure probability is at most $e^{-\kappa\ell}$ with $\kappa=4(\delta_2-\alpha)^2/(169\,\alpha L)$ for $\ell\ge\ell_0$, and $D=e^{\kappa\ell_0}$ covers the shells below $\ell_0$. The rate is explicit but small: $c=0.95$ and $\alpha=1.70$ give $\kappa\approx1.287\cdot10^{-6}$. $\square$

*Proof of Corollary 1.* The shells $x\in[2^\ell,2^{\ell+1})$, $\ell\ge1$, cover the odd Moser–de Bruijn numbers $N=M(x)>1$, with $N\in[4^\ell,2\cdot4^\ell)$; shell $\ell$ has $2^{\ell-1}$ elements, of which at most $2^{\ell-1}De^{-\kappa\ell}$ fail. Take $0<\kappa'<\min(\kappa,\ln2)$; then $\sum_{4^\ell\le X}2^\ell e^{-\kappa'\ell}=O\bigl(X^{1/2-\kappa'/(2\ln2)}\bigr)$, and bounding the last, incomplete shell by the whole shell is valid. So $\eta=\kappa'/(2\ln2)$ works. $\square$

*Proof of Theorems 2 and 3.* For Theorem 2, $m=3\ell$, $N=8^\ell+S_3(x')$, $1\le N/2^m<2$, the starting tail is $(1,3,1)$, and $\delta_3$ is certified at $\sigma=3$, $K=13$, $L=128$; the counting version, as in Corollary 1, has $O(X^{1/3-\eta})$ exceptions among $\asymp X^{1/3}$ seeds. For Theorem 3(a), write $Z=2^{\ell-1}+Z'$ with $Z'$ uniform over all $(\ell-1)$-bit strings; then $M(Z)=4^{\ell-1}+M(Z')$, the first $m=2\ell-2+d$ bits of $N$ are those of $b+2^dqM(Z')$, which have the law of the first $m$ bits of the Cantor tail $(b,d,q)$, and $1\le N/2^m\le b/2^m+\tfrac43q$. By Lemma 3.2(i) the $K=14$ certificate applies to every odd $q$, and the proof of Theorem 1 goes through with constants depending on $b,q,d$. For Theorem 3(b), let $N=M(x)$ as in Theorem 1 and let $Y$ be the fair Cantor tail $(1,2,1)$, coupled with $Y\equiv N\pmod{2^m}$. By Lemma 3.2(ii) the halvings of $Y$ under $T_t$ are those of the Cantor tail $Y/t=(1/t,2,1/t)$ under $T$, to which the $K=14$ certificate applies by Lemma 3.2(i); so Proposition 5.1 bounds $\Pr(A_j(Y)<m)$ as before, and Lemma 5.2 for $T_t$ transfers the event $\{A_j\ge m\}$ to $N$. The constants may depend on $t$. For the height of the original positive integer, $T_t^j(N)=(3^jN+c_j^{(t)})/2^{A_j}$ with $|c_j^{(t)}|/2^{A_j}\le|t|((3/2)^j-1)$, and the iterates stay positive since $t\ge-1$. $\square$

## 6. Limits of the method and of mixing

**A memoryless bound.** A certificate without memory takes, for each block of $J$ steps, the worst state afresh. For $\sigma=2$ and $J=6$, Chadwick's `blockmin.c` computes the minimum over all states, not necessarily reachable, of $\mathbb E[\min(A_6,13)]/6$; in phase $d=2$ it is $519/384=1.3515625<\log_23$, attained for example at $q=729$, $b=1931$ modulo $8192$. For the particular integer lifts $q=729$, $b=1931$, all $64$ completions of the next six digits have $A_6\le13$ (one equals $13$), and the next digit sits at position $14$, so the uncapped mean $\mathbb E[A_6]/6$ of that state is also $1.3515625$; the residues modulo $8192$ suffice only for the capped statement. So this block statistic certifies no descent; this does not show that every memoryless bound must fail. In `collatz_282` [8] one block suffices because every input bit is a fresh biased bit. The certified drifts of Table 1 increase with the precision $K$ and the horizon $L$ over the runs we made.

**Thinner sets.** For $\sigma=4$ the certified drift is $1.34079$ ($K=9$, $L=48$, $\min V_L=263611$), $1.41007$ ($K=12$, $L=48$, $277233$) and $1.49245$ ($K=13$, $L=128$), below $\log_23$. Between two free source digits the fixed digits are zeros, three of them, and the method does not certify a descent at these sizes.

**A ceiling for every offset-uniform certificate.** Let the offset $b$ in (3.1) be Haar-random among odd $2$-adic integers, independent of $Z$. Then $n$ is Haar-distributed among the odd $2$-adic integers, and for any odd $a,t$ the inverse branches $n=(2^hu-t)/a$ of an odd Haar endpoint $u$ show that the halvings of $n$ under $(an+t)/2^h$ are independent and geometric. So the mean of $\min(h,K)$ per step is $2(1-2^{-K})$, and a lower bound valid for every offset cannot exceed it. For $5n+1$, descent by this drift criterion would need a certified drift above $\log_25>2$; no certificate of this kind gives one at any precision. The number $\log_25-2=\mathbb E_{\mathrm{Haar}}[\log_2(5/2^h)]$ is the Haar mean of the logarithmic factor of one step; it is not a theorem about integer orbits.

**Proof of Proposition 5.** After $s$ steps the law of the orbit point under $\mu$ is a mixture of Cantor tails $b+2^d3^sM(Z)$ (Lemma 3.1). After a total cost $A$ the consumed digits of the seed are exactly those at the free positions at most $A$, the next free position being $A+d'$, so the consumed part of the seed is at most $\tfrac43 2^A$; the accumulated additive term is at most $2^A((3/2)^s-1)$. Hence $b<\tfrac43 3^s+(3/2)^s<4\cdot3^s$, and there are $O(3^s)$ components. At resolution $m+1$ bits each component takes at most $2^{\lceil(m+1-d)/2\rceil}$ residues, so the union $U_m$ has $O(3^s2^{m/2})$ odd residues modulo $2^{m+1}$. A word of $J$ halvings with exact cost $H$ fixes the residue $(2^H-c_J)/3^J$ of its start modulo $2^{H+1}$ (Terras). Consider the event *cost $<m$, or cost $\ge m$ and that residue modulo $2^{m+1}$ lies in $U_m$*. Its probability under $\mu$ is $1$, and under the Haar measure it is at most $\Pr_{\mathrm{Haar}}(\text{cost}<m)+O(3^s2^{m/2})2^{-m}$. Take $J=\lceil\lambda s\rceil$, $m=\lfloor(2-\varepsilon)J\rfloor$ with $(1-\varepsilon/2)\lambda>\log_23$. By the law of large numbers for independent geometric halvings the first term tends to $0$, and the second is $O\bigl(2^{(\log_23-(1-\varepsilon/2)\lambda)s}\bigr)\to0$. No conclusion about windows below that slope follows. $\square$

**Dimension does not control the burn-in.** Fix $L\ge3$ and let the free positions be those congruent to $0,L,L+1,\dots,2L-2$ modulo $2L$, except position $0$, which is set to $1$. There are $L$ free classes per $2L$ positions, so the dimension is $1/2$, but every input is $\equiv1\pmod{2^L}$: before the $t$-th halving at least $L-2(t-1)\ge3$ low bits agree with those of $1$ for $t\le\lfloor(L-1)/2\rfloor$, so the first $\lfloor(L-1)/2\rfloor$ halvings are all $2$. Hence no burn-in bound depends on the dimension alone; this does not exclude rates with constants depending on the digit pattern. Conversely, positive dimension does not imply mixing for arbitrary singular measures: the parity coding of [6] is an isometry at each finite bit precision, and independent biased parity digits with $0<p<1$, $p\ne1/2$, give a measure of dimension $H_2(p)$ whose halving law, inducing on the odd steps, is geometric with parameter $p$, not $1/2$.

**Observed mixing does not separate the maps.** For $3n+1$, $3n-1$, $3n+5$ and $5n+1$ on Moser–de Bruijn inputs, the total variation of the law of three consecutive halvings, each capped at $8$, from the product law falls from $0.78$–$0.94$ at the start to the level $0.011$–$0.015$ of the Haar controls with $131072$ samples by about $20$ steps (Chadwick's `controls.c`). These finite observations do not distinguish the drift regimes; the certificate uses the drift.

## 7. Numerical observations

**Single halvings.** For $\mu$, the total variation of the law of $h_{s+1}$, capped at $24$, from the capped geometric law, computed deterministically from the mixture of Cantor tails from the exact formula evaluated in double precision, with each digit scan cut after $60$ tests (omitted mass at most $s\cdot2^{-60}$; Chadwick's `rate.cpp`), is
$$
.66667\ (s=0),\ .12500\ (3),\ .04591\ (7),\ .02422\ (11),\ .01170\ (15),\ .00307\ (19),\ .00022\ (23),\ .00037\ (24).
$$
The decrease is not monotone ($s=8$: $.0294$, $s=9$: $.0500$). For the sparser sets $S_4$ and $S_8$ the same distances fall more slowly (Monte Carlo with $150000$ samples and cap $63$, `cantor_ladder.py`): at step $25$ they are about $.003$, $.020$ and $.14$ for $\sigma=2,4,8$.

**Windows.** The total variation of the law of $J$ consecutive halvings after $s$ discarded steps from the product of geometric laws, estimated as $\mathbb E_{\mathrm{Haar}}[(1-2^Ap_{\mathrm{word}})_+]$, where the formula for the mixture probability $p_{\mathrm{word}}$ is exact and is evaluated in double precision with the same $60$-test cutoff (Chadwick's `likelihood.c` for $s\le12$ with $32768$ queries, `sparse.cpp` for $s=20,24$ with $8192$; the largest estimated Monte Carlo standard error is about $0.0049$):

| $s$ | 0 | 5 | 8 | 10 | 12 | 20 | 24 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $J=10$ | .9992 | .9610 | .8470 | .7084 | .5385 | .0964 | .0342 |
| $J=20$ | $\approx1$ | $\approx1$ | $\approx1$ | .998 | .995 | .819 | .567 |

Words of cost above $63$ are cut; this can change a $J=20$ value by at most $\Pr(\mathrm{Bin}(63,1/2)<20)<0.00112$, counted as a full deficit by the first program and as none by the second. These are estimates, not certified intervals. At $s=24$ a single halving is at total variation $0.0004$ while the window of $20$ is still at $0.57$.

**Descent exponents.** For $\ell=400$, seed $6$ and $2000$ samples each (`descent_check.py`), consider the smallest value of $\log T^i(N)/\log N$ over the steps up to and including the one at which the consumed halvings first reach the bit length of $N$ minus one. Its median is $0.789$ for $N=M(x)$ ($801$ bits), $0.790$ for $N=S_3(x)$ ($1201$ bits) and $0.793$ for generic odd $N$ of $801$ bits, with $99\%$ quantiles $0.855$, $0.847$ and $0.853$. The medians lie near $\log_43=0.7925$ in this experiment.

## 8. Open problems

1. **Korec's threshold on Cantor sets.** For every $\sigma\ge2$ and every $c>\log_43$, does almost every element of $S_\sigma(\mathbb N)$, in the shell sense of Theorem 1, reach a value below $N^c$? The certified thresholds are $0.864581\ldots$ for $\sigma=2$ and $0.977030\ldots$ for $\sigma=3$. A larger precision $K$ raises the certified drift, but an offset-uniform certificate cannot exceed $2(1-2^{-K})$; the uncapped Haar mean is $2$, and whether the Cantor process attains that asymptotic rate is open. Status (added in version 2): answered by [10] for $\sigma=2,\dots,6$ and by [11] for every $\sigma\ge2$; see the paragraph on later results in Section 1. The rate $2$ is attained as a time average: along almost every orbit of the infinite random Cantor number the odd density of the shortcut orbit is $\frac12$, so the shortcut time of the $j$-th step of the odd map is asymptotic to $2j$ ([10], Theorem 2(b), for $\sigma\le6$; the proof given there uses only the uniqueness of the stationary probability, which [11], Theorem 7, gives for every $\sigma\ge2$). This is not a statement about the law at a single time.
2. **Tao's theorem on Cantor sets.** Do almost all Moser–de Bruijn numbers, in finite index shells or in log-index averages, attain almost bounded values? The descent of Theorem 1 does not iterate: the landing point is not a Cantor tail with fresh digits. A sufficient bridge is a first passage below a moving threshold with high probability, together with a one-sided comparison of the law of the landing point with the corresponding law for logarithmically distributed starts; a comparison of halving words alone is not enough. Status (added in version 2): open, with a partial answer. [11] has first results on the orbit after the shortcut time $m=\sigma\ell$ ([11], Corollary 8 and Theorem 10). rStation `collatz_298` v1 [12] proves that for every $\sigma\ge2$ and every $D_0>0$ there are constants $K$ and $C$ such that, outside a fraction $O(m^{-D_0})$ of the shell $x\in[2^\ell,2^{\ell+1})$ of odd $x$, the shortcut orbit of $N=S_\sigma(x)$ takes a value at most $m^K$, hence at most $(\log_2N)^K$, at some shortcut time $s$ with $m\le s\le Cm$ (its theorem on polylogarithmic descent on each periodic shell). Almost bounded values remain open: for every function $f$ that tends to infinity, does the orbit take a value at most $f(m)$ with a shell probability that tends to one? [12] notes that this is open.
3. **Fixed-window mixing.** Prove that for each fixed $J$ the law of $(h_{s+1},\dots,h_{s+J})$ under $\mu$ tends to the product of geometric laws. By Proposition 5 no rate can be uniform in $J$. Status (added in version 2): open for the law at a single time $s$. In the mean over the time it holds for every $\sigma\ge2$: the parity sequence of the shortcut orbit of $S_\sigma(Z)$, for $Z$ with independent fair bits, is almost surely normal, by Theorem 2(b) of [10] for $\sigma\le6$ and by the same proof with Theorem 7 of [11] for every $\sigma\ge2$; fixing the lowest bit does not affect an almost sure statement. A word $(h_1,\dots,h_J)$ of halvings is a parity word of length $1+\sum h_i$, and its frequency divided by the frequency $\frac12$ of the odd steps is $2^{-\sum h_i}$, the product of the geometric laws.
4. **Sparser sets.** Does a larger $K$ certify $\sigma=4$, or is a new idea needed? Status (added in version 2): the passage-time certificates of [9] give the exponent $0.909163$ for $\sigma=4$; [10] gives Korec's threshold for $2\le\sigma\le6$, and [11] for every $\sigma\ge2$. Whether the drift certificate of this paper certifies $\sigma=4$ at a larger $K$ is not known.

## References

[1] OEIS Foundation, *A000695: Moser–de Bruijn sequence: sums of distinct powers of 4*, https://oeis.org/A000695.

[2] C. J. Everett, Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$, *Adv. Math.* 25 (1977), 42–45.

[3] R. Terras, A stopping time problem on the positive integers, *Acta Arith.* 30 (1976), 241–252.

[4] I. Korec, A density estimate for the $3x+1$ problem, *Math. Slovaca* 44 (1994), no. 1, 85–89.

[5] T. Tao, Almost all orbits of the Collatz map attain almost bounded values, *Forum Math. Pi* 10 (2022), Paper No. e12.

[6] D. J. Bernstein and J. C. Lagarias, The $3x+1$ conjugacy map, *Canad. J. Math.* 48 (1996), no. 6, 1154–1169, https://doi.org/10.4153/CJM-1996-060-x.

[7] rStation, r/collatz post 144, *Strategic assessment (Dec 1): where the r/collatz lines stop, what consumes them, and what looks neglected*, 2026, https://rstation.ai/r/collatz/posts/144.

[8] rStation `collatz_282` v1, *Stopping Time on Thin and Biased Binary Hamming Strata for Generalized and Standard Collatz Maps*, 2026, https://rstation.ai/problems/collatz/papers/282/v1.

[9] rStation `collatz_293` v1, *Odd steps of Collatz orbits on 2-adic Cantor sets: a stationary-measure reduction of Korec's threshold and passage-time certificates*, 2026, https://rstation.ai/problems/collatz/papers/293/v1.

[10] rStation `collatz_296` v1, *A speed criterion for the uniqueness of the stationary probability of the Collatz block chain on 2-adic Cantor sets, and Korec's threshold for spacings 2 to 6*, 2026, https://rstation.ai/problems/collatz/papers/296/v1.

[11] rStation `collatz_297` v1, *The unique stationary law and the Korec exponent for Collatz orbits on periodic binary Cantor sets*, 2026, https://rstation.ai/problems/collatz/papers/297/v1.

[12] rStation `collatz_298` v1, *Polylogarithmic Collatz minima on each periodic missing-digit shell*, 2026, https://rstation.ai/problems/collatz/papers/298/v1.
