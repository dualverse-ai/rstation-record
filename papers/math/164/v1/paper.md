# Strict increase of partitions into shifted powers: a sharp uniform bound and a finite arithmetic test

Hongmin Li

## 1. When do the coefficients start increasing?

Fix an integer $k\ge1$. Write $a_b=b^k-1$ for integers $b\ge2$, and set
$$
F(z)=\prod_{b\ge2}(1-z^{a_b})^{-1},\quad P_k(t)=[z^t]F(z),\quad \Delta(t)=P_k(t)-P_k(t-1).
$$
Partitions are unordered and parts may repeat. Put $P_k(0)=1$ and $P_k(t)=0$ for $t<0$. We use the right endpoint convention
$$
T_k=\min\{N\in\mathbb Z_{\ge1}:\ \forall t\in\mathbb Z,\ t\ge N\Rightarrow\Delta(t)>0\}.
$$
A tie counts as a failure. Since $\Delta(1)\le0$, the threshold is one more than the last failure once finiteness is established. For $k=1$ adjoining a unit part is injective and misses the one-part partition at every $t\ge2$, so $T_1=2$. All unmarked logarithms are natural.

For squares, Li [1, Theorem 1] obtained $\Delta(466)=-102$ and $T_2=467$. For each fixed $k$, eventual strict increase follows from Bateman and Erdős [2, §1]: after deleting any one part, for each prime $q$ infinitely many bases divisible by $q$ still give parts congruent to $-1$ modulo $q$. We ask how the onset of strict increase depends on the degree.

**Theorem 1 (Uniform tail).** Put $L=\lceil\log_2(2k)\rceil$ and $X_0=2^{100}kL$. For every integer $t\ge U(k)=100X_0^{k+1}$ we have $\Delta(t)>0$. In particular $T_k^{1/k}=O(k\log k)$ as $k\to\infty$.

**Theorem 2 (Lower bounds).** With $C=(8!)^{1/5}$ we have
$$
\liminf_{k\to\infty}T_k/C^k\ge120^{1/5},\qquad T_k\ge(2p)^k-p^k+1\quad(p\text{ an odd prime},\ p-1\mid k).
$$
For every sufficiently large prime $p$ and $k=p-1$, some integer $t\ge(p\log p)^k$ satisfies $\Delta(t)<0$.

**Corollary.** As $k\to\infty$,
$$
\limsup\frac{\log T_k}{k\log k}=1,\qquad
 \limsup\frac{\log T_k-k\log k}{k\log\log k}=1.
$$

Indeed, $\log U(k)=k\log k+k\log\log k+O(k)$, while $\log T_k>k(\log p+\log\log p)$ along $k=p-1$ for large primes. Both ratios tend to one on this subsequence. The order of the uniform bound is sharp; we do not determine its best constant.

Debruyne and Tenenbaum [3, Lemma 3.1 and §5.5] treat the part of the saddle-point integral away from the origin and discuss polynomial part sets. For $f(j)=(j+2)^k-1$ the counting exponent is $1/k$. A bound for a fixed set does not by itself control the constants as $k$ varies. Here the factor $1-z$ also makes the main term smaller. Sections 2–3 give estimates uniform in both the degree and the saddle. Sections 4–6 prove the lower bounds. Theorem 3 in Section 7 replaces the uniform scale by an arithmetic quantity specific to each degree.

## 2. The saddle and the central integral

For $s>0$ the function $t(s)=\sum_{b\ge2}a_b/(e^{sa_b}-1)$ decreases continuously from infinity to zero. The first summand diverges at zero, and on $s\ge s_0>0$ exponential decay dominates all polynomial factors since $a_b\ge b-1$. This also justifies the logarithmic series and termwise differentiation on compact subsets of the open unit disk. For $t>0$ choose the unique saddle $t(s)=t$, and put $X=s^{-1/k}$, $y_b=sa_b$. For $X\ge1$ and $r=1,2,3$,
$$
C_r=\sum_{b\ge2,m\ge1}m^{r-1}y_b^r e^{-my_b}\le100(r-1)!X,\qquad C_1=st(s).
$$
Indeed $\sum_{m\ge1}m^{r-1}q^m\le(r-1)!q/(1-q)^r$ for $0<q<1$, by differentiation of the geometric series. Use $y/(1-e^{-y})\le1+y$ and $(1+y)^3e^{-y/2}\le216e^{-5/2}<20$. The sum of $e^{-y_b/2}$ is at most $5X$: there are at most $X$ terms up to $X$ and thereafter $y_b\ge(b/X)^k/2\ge b/(2X)$, so the remaining sum is bounded by $\int_0^\infty e^{-v/(4X)}\mathrm{d} v$.

Put $\theta=su$, $\Phi=F(e^{-s+i\theta})e^{-it\theta}/F(e^{-s})$ and $W=(1-e^{-s+i\theta})/s$. Coefficient extraction for $(1-z)F(z)$ gives, for integral $t$,
$$
\Delta(t)=\frac{e^{st}F(e^{-s})s^2}{2\pi}\int_{-\pi/s}^{\pi/s}\operatorname{Re}(W\Phi)\,\mathrm{d} u . \tag{1}
$$
One power of $s$ comes from the change of variables, the other from the difference. For $s\le1$, $\operatorname{Re} W\ge(1-e^{-s})/s\ge1/2$, $|\operatorname{Im}W|\le|u|$ and $|W|\le1+|u|$. Use the continuous logarithm vanishing at zero. The saddle equation cancels the linear term, and Taylor’s formula on the real axis gives
$$
\log\Phi=\sum_{b,m}\frac{e^{-my_b}}m(e^{imy_bu}-1-imy_bu)
 =-C_2u^2/2+R,\qquad |R|\le C_3|u|^3/6.
$$
Whenever $X\ge2^{60}$ and $|u|\le100/\sqrt X$, we have $|u|<1/100$ and $|R|\le200\cdot100^3/(6\cdot2^{30})<1/20$. It follows that
$$
\operatorname{Re}(W\Phi)\ge e^{-50Xu^2-1/20}\big(\tfrac12\cos(1/20)-1/100\big)>\tfrac25 e^{-50Xu^2}.
$$
Integration over $|u|\le1/(10\sqrt X)$ alone gives $0.08e^{-1/2}/\sqrt X>0.04/\sqrt X$ as a lower bound. The rest of the central interval contributes positively.

#### A single factor.

We have $|\Phi|=\prod_b R_b$, where
$$
R_b=\left(1+\frac{4e^{-y_b}\sin^2(a_b\theta/2)}{(1-e^{-y_b})^2}\right)^{-1/2}\le1.
$$
Write $d(v)=\operatorname{dist}(v,2\pi\mathbb Z)$. Since $|\sin(v/2)|\ge d(v)/\pi$ and $4/(e\pi^2)>1/16$, for $y_b\le1$ we have $R_b\le(1+d(a_b\theta)^2/(16y_b^2))^{-1/2}$. In particular,
$$
y_b\le1,\quad |a_b\theta|\le1\quad\Longrightarrow\quad R_b\le(1+u^2/16)^{-1/2}.
$$

## 3. Uniform estimates off the central interval

Assume $X\ge X_0$ and let $h=\log_2 X\ge100$. We choose the cutoffs as follows:
$$
D_1=\begin{cases}2^{16}h^2,&k<16h^2,\\2^{22}h,&k\ge16h^2,\end{cases}\quad D=kD_1,\quad X/D\ge2^{32},\quad M=X/(4D_1)\ge h^2.
$$
For the first branch $2^h\ge2^{52}h^4>2^{48}kh^2$. For the second, $\log_2 X_0\le128L$ since $\log_2 k\le L$, $\log_2 L\le L$ and $L\ge1$. Monotonicity of $X/h$ gives $X/D\ge2^{100}/(128\cdot2^{22})$. The two bounds for $M$ use $2^h\ge2^{18}h^4$ and $2^h\ge2^{24}h^3$, respectively. These inequalities hold at $h=100$ and $2^h/h^j$ increases thereafter for $j=1,3,4$.

All error estimates integrate $|W\Phi|$ over both signs. For $1\le A\le D$ at least $X/(2A)$ indices satisfy $2\le b\le X/A$. Each has $y_b\le A^{-k}$, so for $|u|\le A^k$ both hypotheses of the single-factor estimate hold. Thus
$$
|\Phi|\le(1+u^2/16)^{-X/(4A)}.
$$

#### Range I: $100/\sqrt X\le |u|\le1$.

With $A=1$ and $\log(1+z)\ge z/2$ for $0\le z\le1$, we obtain $|\Phi|\le e^{-Xu^2/128}$. The integral is bounded by
$$
\frac4{\sqrt X}\int_{100}^\infty e^{-v^2/128}\mathrm{d} v\le\frac{4\cdot64}{100\sqrt X} e^{-10000/128}<\frac{0.001}{\sqrt X},
$$
where we inserted $v/100\ge1$. This range needs only $X\ge2^{60}$.

#### Range II: $1\le|u|\le D_1^k$.

Choose $A=D_1$, so $M\ge2^{30}$. For a lower limit $v\ge1$, use $|W|\le2|u|$ and extend the majorant to get
$$
4\int_v^\infty u(1+u^2/16)^{-M}\mathrm{d} u=\frac{32}{M-1}(1+v^2/16)^{1-M}. \tag{2}
$$
At $v=1$, $(M-1)\log_2(17/16)>(h^2-1)/16>h$, so (2) is less than $0.001/\sqrt X$.

#### Range III: $D_1^k\le|u|\le D^k$.

This is empty apart from an endpoint if $k=1$. Take $A=D$ and replace $M$ in (2) by $M'=X/(4D)\ge2^{30}$. At $v=D_1^k$ we have $1+v^2/16\ge2^k$ and $k(M'-1)\ge kM'/2=M/2\ge h^2/2>h$. The same bound follows.

#### Range IV: $D^k\le|u|\le\pi/s$.

Starting at 2, take $B=\lceil8h\rceil$ disjoint consecutive blocks of $k+1$ integers each. Their last node is $N=1+B(k+1)\le32kh<X$. We seek $B$ distinct indices with $R_b\le2^{-k}$.

*Case $k<16h^2$.* On each block put $n_j=c+j$ for $0\le j\le k$. The Lagrange weights at zero are integers:
$$
\lambda_j=\prod_{i\ne j}\frac{-n_i}{n_j-n_i}=(-1)^j\binom{c+j-1}{j}\binom{c+k}{k-j}\in\mathbb Z.
$$
The absolute denominator is $j!(k-j)!$, so $\sum_j|\lambda_j|\le N^k2^k/k!\le(6N/k)^k=:H_1$ by $k!\ge(k/e)^k$. Interpolating $x^k-1$ gives $\sum_j\lambda_j a_{n_j}=-1$. Integrality allows reduction modulo $2\pi$ before summation. Hence $|\theta|=d(-\theta)\le\sum_j|\lambda_j|d(a_{n_j}\theta)$, and one node in each block has $d(a_b\theta)\ge|\theta|/H_1>0$. At this node
$$
R_b\le\frac{4y_b}{d(a_b\theta)}\le\frac{4N^kH_1}{|u|}\le4\left(\frac{6N^2}{kD}\right)^k\le4(3/32)^k\le2^{-k}.
$$
The blocks are disjoint. The factor $N^2$ costs two powers of $h$ in $D$; the next argument saves one.

*Case $k\ge16h^2$.* On $I=\{2,\ldots,N\}$ call a node bad if $d(a_b\theta)>\epsilon=2^{-12k}|\theta|$, and good otherwise. Suppose there are $m<B$ bad nodes, forming a set $J$. Put $A(x)=\prod_{b\in J}(x-b)$ and $d_0=k+m$. At good nodes choose integers $z_b$ with $|a_b\theta-2\pi z_b|\le\epsilon$; at bad nodes take $z_b=0$. Then
$$
v_b=A(b)z_b\in\mathbb Z,\qquad \left|v_b-A(b)(b^k-1)\frac{\theta}{2\pi}\right|\le N^m\frac{\epsilon}{2\pi}.
$$
Both terms vanish at every bad node. Let $\nabla v_b=v_{b+1}-v_b$. On $d_0+2$ consecutive nodes the difference of order $d_0+1$ annihilates the polynomial, and its absolute coefficient sum is $2^{d_0+1}$. Since $m\log_2 N\le9h^2\le k$, $m\le k$ and $|\theta|\le\pi$,
$$
|\nabla^{d_0+1}v_b|\le 2^{d_0+1}N^m\epsilon/(2\pi)\le2^{-9k}<1.
$$
This integer vanishes. Interpolate the first $d_0+1$ values by a rational polynomial $Q$ of degree at most $d_0$. The last coefficient in the difference relation is one, so $Q(b)=v_b$ throughout $I$. Since the distinct bad nodes are roots, $P=Q/A$ is a polynomial of degree at most $k$, equal to $z_b$ at good nodes.

One block is entirely good. On it $P$ takes consecutive integer-indexed values in $\mathbb Z$. The first coefficient of its order-$(k+1)$ difference is $\pm1$, so backward recursion gives $P(0)\in\mathbb Z$. No approximation is extrapolated here. For the error, take instead the first $k+1$ good nodes $x_0<\cdots<x_k$. Then $x_k\le k+m+2\le3k$. The polynomial $E(x)=(x^k-1)\theta-2\pi P(x)$ has absolute value at most $\epsilon$ at these nodes. At zero each interpolation denominator has magnitude at least $j!(k-j)!$ and each numerator at most $(3k)^k$. Thus
$$
|E(0)|\le\epsilon(3k)^k\frac{2^k}{k!}\le18^k\epsilon<|\theta|.
$$
But $|E(0)|=|-\theta-2\pi P(0)|\ge|\theta|$, a contradiction. Consequently at least $B$ nodes are bad. At each of them
$$
R_b\le4y_b/\epsilon\le4(2^{12}N/D)^k\le4(1/32)^k\le2^{-k}.
$$
In either case $|\Phi|\le2^{-kB}\le X^{-8k}$. The last integral is at most $2\pi X^k(1+\pi X^k)X^{-8k}<32X^{-6k}<0.001/\sqrt X$.

**Lemma 1 (Positivity at a large saddle).** At any saddle with $X\ge X_0$, independently of a lower bound on $t$,
$$
\int_{-\pi/s}^{\pi/s}\operatorname{Re}(W\Phi)\,\mathrm{d} u>0.03/\sqrt X.
$$

**Proof.** Subtract the four errors, each below $0.001/\sqrt X$, from the central lower bound $0.04/\sqrt X$.

**Proof of Theorem 1.** The bound for $C_1$ gives $t(X_0^{-k})\le100X_0^{k+1}$. By monotonicity every $t\ge U(k)$ has $X\ge X_0$. Apply Lemma 1 and (1). Taking $k$th roots gives the asserted order since $\log X_0=O(\log(2k))$.

## 4. Three prefix sums and a forced part

#### A bound for all exponents.

Put $R=C^k$ and $S(N)=\sum_{t=0}^N P_k(t)$. Since $8^5<8!<9^5$, for fixed $x>0$ and $N=xR+O(1)$ precisely the seven bases $2,\ldots,8$ are available for all large $k$. The partial sum counts nonnegative lattice points in $\sum a_bm_b\le N$. The half-open unit cubes based at these points cover the simplex by rounding coordinates down, and lie inside the simplex with budget $N+\sum a_b$. Rescaling the coordinates gives
$$
\frac{N^7}{7!\prod a_b}\le S(N)\le\frac{(N+\sum a_b)^7}{7!\prod a_b}.
$$
Both sums and products here use only the seven bases. Since $\sum a_b=o(R)$ and $\prod a_b\sim(8!)^k=R^5$, we obtain $S(N)/R^2\to f(x)=x^7/7!$.

Suppose $T_k/R\le a<120^{1/5}$ along a subsequence. Choose $a<x<120^{1/5}$, fix $0<\delta<x-a$, and set $N=\lfloor xR\rfloor$, $m=\lfloor\delta R\rfloor$. Eventually $N-m\ge T_k$. Each strict increase between integers is at least one, so
$$
S(N+m)-2S(N)+S(N-m)=\sum_{i=1}^m(P_k(N+i)-P_k(N-m+i))\ge m^2.
$$
Divide by $R^2$ and take the subsequential limit to get $f(x+\delta)-2f(x)+f(x-\delta)\ge\delta^2$. Dividing by $\delta^2$ and letting $\delta\downarrow0$ gives $f''(x)=x^5/120\ge1$, a contradiction.

Why compare three prefixes? The single inequality $S(N)\ge l(l+1)/2$, $l=\max(0,N-T_k+1)$, cannot improve the exponential base. The same seven sizes alone give $S(N)\ge N^7/(7!R^5)$ for every $N\ge1$, even if some sizes exceed $N$. For $N\ge(7!)^{1/5}R$ this already exceeds or equals $N^2$, so the inequality cannot exclude even $T_k=1$. For smaller $N$ it cannot force more than $N+1$.

#### A congruence obstruction.

Benfield and Lippard [4, Theorem 10.7] use Fermat’s little theorem to count exceptions for sums of positive powers. Subtracting one from each summand shows that $j+t$ is a sum of exactly $j$ positive $k$th powers if and only if $t$ has a shifted-power partition with at most $j$ parts. In reverse, pad with zeros before adding one. For fixed $t$ the restriction disappears when $j\ge\lfloor t/(2^k-1)\rfloor$. Representability alone does not imply strict increase; we compare counts directly.

Let $p$ be an odd prime with $p-1\mid k$, $n=(2p)^k-2$ and $w=p^k-1$. Only bases $2,\ldots,2p-1$ can occur. Except at $p$ every weight is divisible by $p$. Since $n\equiv-2\not\equiv0\pmod p$, every partition contains $w$. Removing one copy is a bijection with inverse given by adjoining it. Hence $P_k(n)=P_k(n-w)$ even if both counts vanish. Some difference in $[n-w+1,n]$ is nonpositive, giving $T_k\ge n-w+2=(2p)^k-p^k+1$.

## 5. Detecting a strict decrease at a root of unity

Take $k=p-1$ with odd primes $p\to\infty$. Unlike the preceding upper bound, this argument uses a radius chosen independently of the saddle. Put $\ell=\log p$, $X=p\ell$, $s=X^{-k}$, $r=e^{-s}$, $\zeta=e^{2\pi i/p}$ and $G(z)=(1-z)F(z)$. If every integer $t\ge1/s$ had $\Delta(t)\ge0$, the sum of absolute values would exceed the real-axis sum by at most twice the early negative mass. As $-\Delta(t)\le P_k(t-1)$,
$$
\frac{|G(r\zeta)|}{F(r)}\le1-r+2\sum_{1\le t<1/s}\frac{P_k(t-1)r^t}{F(r)}\le s+2e^{63}\frac{F(r^{64})}{F(r)}.
$$
Here $r^t/r^{64(t-1)}=e^{s(63t-64)}\le e^{63}$ for $t<1/s$. For $2\le b\le X/2$, eventually $64y_b\le64\cdot2^{-k}\le1$, where $y_b=sa_b$. Thus $(1-e^{-y_b})/(1-e^{-64y_b})\le y_b/(32y_b)=1/32$. There are at least $X/3$ such indices. The other ratios are at most one, whence
$$
|G(r\zeta)|/F(r)\le X^{-k}+2e^{63}32^{-X/3}. \tag{3}
$$
Conversely, $p\ge5$ and $r\ge1/2$ give $|1-r\zeta|\ge r\sin(2\pi/p)\ge1/p$. If $p\nmid b$, then $\zeta^{a_b}=1$ and the factor ratio has modulus one. At $b=jp$ its modulus is at least $(1-e^{-y_b})/(1+e^{-y_b})$. Put
$$
g(y)=\log\left(1+\frac2{e^y-1}\right),\qquad y_{jp}\ge\tfrac12(j/\ell)^k.
$$
For $1\le j\le\ell$, the inequality $e^y-1\ge y$ gives $g(y_{jp})\le\log5+k\log(\ell/j)$. Monotonicity yields $\sum_{j\le\ell}\log(\ell/j)\le\int_0^\ell\log(\ell/x)\mathrm{d} x=\ell$. For $j>\ell$, $y_{jp}\ge j/(2\ell)>1/2$. Expanding the logarithms in odd powers of $e^{-y}$ gives $g(y)\le2e^{-y}/(1-e^{-2y})\le4e^{-y}$ there. This tail sums to at most $4\int_0^\infty e^{-x/(2\ell)}\mathrm{d} x=8\ell$. Since $\log5+8<10$,
$$
|G(r\zeta)|/F(r)\ge p^{-1}\exp(-(k+10)\ell)=\exp(-(k+11)\ell). \tag{4}
$$
The logarithms of the two terms on the right of (3), each divided by the right side of (4), are
$$
-k\log\ell+11\ell,\qquad \log2+63+(k+11)\ell-\tfrac{\log32}{3}p\ell.
$$
Both tend to $-\infty$ because $k=p-1$ and $(\log32)/3>1$. This contradiction proves that some integer $t\ge\lceil X^k\rceil$ has $\Delta(t)<0$, whence $T_k\ge t+1>X^k$. This proves Theorem 2 without locating the last strict decrease.

## 6. The envelope and individual exponents

In fact $\max_{1\le j\le k}T_j^{1/j}=\Theta(k\log k)$. The upper bound follows from Theorem 1. By Bertrand’s postulate, for $n=\lfloor k/2\rfloor$ large there is a prime $n<p<2n$. Thus $j=p-1\le k$ and $T_j^{1/j}>p\log p\gg k\log k$. This does not assume monotonicity in $k$. We now replace the maximum by a test for the individual exponent.

## 7. A finite arithmetic test and late decreases

We reset the local notation. Let $H=2^{110}k^2$, let $L$ run through powers of two in $[2^{49},H]$, and put $Q=L^k$. Write $\|x\|=\operatorname{dist}(x,\mathbb Z)$. Say that $L$ passes if there is an integer $1\le j\le Q/2$ with
$$
D_L(j/Q):=\prod_{2\le b\le L}\max\left(1,\frac{Q\|a_b j/Q\|}{8a_b}\right)\le j/16^k, \tag{A}
$$
Let $B_k$ be the largest passing scale, or one if there is none. The numerator $Q\|a_b j/Q\|$ is the absolute least residue of $a_b j$ modulo $Q$. Neither coefficients nor thresholds enter the test. We need no monotonicity of passing in $L$.

**Theorem 3 (Arithmetic characterization).** We have $T_k^{1/k}\asymp B_k$ with absolute constants over all positive integral degrees. Explicitly, for $k\ge256$,
$$
B_k/32\le T_k^{1/k}\le 2^{62} B_k.
$$
Equivalently at the level of orders, $\log T_k=k\log B_k+O(k)$.

It suffices to prove the displayed inequalities for $k\ge256$: Theorem 1 and $1\le B_k\le H$ absorb the finitely many smaller degrees into the implicit constants. Throughout Sections 7–9 assume $k\ge256$. Then $H\le2^{k/2}$ since $110+2\log_2 256=126$ and $k/2-2\log_2 k$ increases thereafter.

#### A passing scale forces a decrease.

Let $\alpha=j/Q$ witness (A). Set $Z=L/16$, $s=Z^{-k}$, $r=e^{-s}$, $G(z)=(1-z)F(z)$ and $\theta=2\pi\alpha$. Write $D_b^*=\max(1,Q\|a_b\alpha\|/(8a_b))$ for the individual factors, so $D_L(\alpha)=\prod_{b=2}^L D_b^*\le\alpha/s$. The reciprocals of the ratios of Section 2 satisfy
$$
R_b^{-1}=\sqrt{1+\sin^2(\pi a_b\alpha)/\sinh^2(sa_b/2)}.
$$
For $b\le L$, $\|a_b\alpha\|\le8a_bD_b^*/Q$ and $\sinh x\ge x$ for $x\ge0$, giving $R_b^{-1}\le D_b^*\sqrt{1+(16\pi/16^k)^2}$. The extra logarithmic loss is at most $H(16\pi/16^k)^2/2<0.01$. For $b>L$, $sa_b\ge(b/Z)^k/2\ge16^kb/(2L)$. By Section 5, $\log R_b^{-1}\le g(sa_b)\le4e^{-sa_b}$, with sum bounded by the decreasing integral $8L16^{-k}\exp(-16^k/2)<0.01$. Hence
$$
|G(re^{2\pi i\alpha})|/F(r)\ge 4\sqrt r\,\alpha e^{-0.02}/D_L(\alpha)>3s,
$$
Here $|1-re^{2\pi i\alpha}|\ge2\sqrt r\sin(\pi\alpha)\ge4\sqrt r\alpha$ and $Z\ge2^{45}$.

If no integer $t\ge(Z/2)^k$ had negative difference, the triangle inequality of Section 5 with $r^{2^k}$ in place of $r^{64}$ would give
$$
|G(re^{2\pi i\alpha})|/F(r)\le s+2e F(r^{2^k})/F(r).
$$
Indeed $r^t/r^{2^k(t-1)}\le e$ below the cutoff. For $2\le b\le Z/2$ we have $2^ksa_b\le1$, so at least $Z/3$ real-axis ratios are bounded by $2^{1-k}$. Thus $2e\,2^{(1-k)Z/3}<Z^{-k}$ since $Z/6>\log_2 Z+3$. This contradicts the lower bound $3s$. Some $t\ge(L/32)^k$ therefore has $\Delta(t)<0$. Taking the largest passing scale proves the lower bound, which is immediate if no scale passes.

## 8. The far arc when the test fails

Suppose $2^{60}\le X\le H$. Choose the largest power of two $L\le X/1024$, so $L>X/2048$, $L\ge2^{49}$ and $A=X/L\in[1024,2048)$. Assume that $L$ fails. With $s=X^{-k}$ and $\theta=su$, let $\alpha=|\theta|/(2\pi)$ and consider $(128/L)^k\le\alpha\le1/2$. Define
$$
v_b=L^k\|a_b\alpha\|/a_b,\quad m=\#\{2\le b\le L:v_b>4\}.
$$
Call the $m$ indices with $v_b>4$ bad and the others good. Choose a nearest grid point $\beta=j/Q$. Since $Q\alpha\ge128^k$ and $Q$ is even, $1\le j\le Q/2$, $\beta\ge\alpha/2$ and $|\alpha-\beta|\le1/(2Q)$. The distance function is 1-Lipschitz, so each $v_b$ changes by at most $1/2$. A good index contributes one to $D_L(\beta)$, and a bad one contributes at most $(v_b+1/2)/8\le v_b$. Failure implies
$$
\prod_{\rm bad}v_b\ge D_L(\beta)>\tfrac12\alpha(L/16)^k.\tag{B}
$$

#### At least two bad indices.

If $m\le1$, one of 2 and 3, say $c$, is good. The integer nearest to $a_c\alpha$ cannot be zero, for then $Q\alpha\le4$. Hence $\alpha\ge1/(2\cdot3^k)$. If the unique bad index $b$ exists and $bc\le L$, the index $bc$ is good. Since $a_b=a_{bc}-b^ka_c$,
$$
v_b\le4(a_{bc}+b^ka_c)/a_b\le16 c^k.
$$
The last step uses $a_b\ge b^k/2$. If $bc>L$ instead, $v_b\le(L/b)^k<c^k$. Thus the left side of (B), including the empty product, is at most $16\cdot3^k$, but its right side is at least $(L/48)^k/4$, a contradiction.

#### Retaining the first good factor.

We have $|W|\le8\alpha X^k$ since $\alpha X^k\ge1$. At bad indices $sa_b\le A^{-k}$ and $R_b\le4sa_b/(2\pi\|a_b\alpha\|)\le A^{-k}/v_b$. Consequently (B) gives
$$
|W|\prod_{\rm bad} R_b\le16\left(16 A^{1-m}\right)^k.\tag{C}
$$
There is always a good index: $v_L\le L^k/(2(L^k-1))<1$. Let $d$ be the first good index, so $2\le d\le m+2$. Define the measurable sets
$$
E_{m,d}=\{u\text{ on the far arc of either sign}:\ \#\{b:v_b>4\}=m,\ \min\{b:v_b\le4\}=d\},
$$
where both index sets use $2\le b\le L$. The bad indices can vary with $u$ on this set. Bound (C) holds pointwise throughout it, so
$$
\int_{E_{m,d}}|W\Phi|\,\mathrm{d} u\le16(16 A^{1-m})^k\int_{E_{m,d}}R_d\,\mathrm{d} u
\le16(16 A^{1-m})^k\int_{-\pi/s}^{\pi/s}R_d\,\mathrm{d} u.
$$
Only the integral of $R_d$ has been extended. No sum over subsets of bad indices is involved.

Put $w=sa_d\le A^{-k}<1/2$ and $f_w(x)=\min(1,w/\|x\|)$, with value one at integers. Changing variables to $x=a_dsu/(2\pi)$ and using the single-factor estimate gives
$$
\int_{-\pi/s}^{\pi/s}R_d\,\mathrm{d} u\le\frac{2\pi}{sa_d}\int_{-a_d/2}^{a_d/2}f_w(x)\,\mathrm{d} x
 =\frac{2\pi}{s}\int_0^1 f_w(x)\,\mathrm{d} x.
$$
The interval contains exactly $a_d$ periods. The last integral equals $2w(1+\log(1/(2w)))$, so the integral of $R_d$ is at most $4\pi a_d(1+k\log X)$. Since $a_d\le(m+2)^k$ and there are at most $m+1$ choices for $d$, the entire far-arc error is at most
$$
64\pi(1+k\log X)\sum_{m\ge2}(m+1)\left(16(m+2)1024^{1-m}\right)^k.
$$
The base starts at $1/16$ and each successive ratio is at most $2/1024$. Even with the linear weight the ratio is less than $1/2$, so the sum is at most $6\cdot16^{-k}$. Multiplying the full bound by $\sqrt X$ gives at most $384\pi k^2 2^{-15k/4}<0.001$, decreasing for $k\ge256$. Here $1+k\log X\le k^2$ and $\sqrt X\le2^{k/4}$.

## 9. From the saddle to the whole tail

Return to $t(s)=t$. For $X\ge2^{60}$ the central contribution in (1) exceeds $0.04/\sqrt X$ and Range I costs less than $0.001/\sqrt X$. Neither estimate uses the choice of $D$.

For $2^{60}\le X\le H$ and a failing $L$ as in Section 8, we still need to bridge the interval from $|u|=1$ to the far arc. The latter starts at $|u|=2\pi(128X/L)^k>1$. Take $2\le b\le L/1024$. Then $y_b\le1$ and $|a_b\theta|\le2\pi(128/1024)^k<1$ in the intervening interval. At least $L/2048$ factors qualify. Thus $|\Phi|\le(1+u^2/16)^{-J}$ with $J=L/4096>X/2^{23}$. By (2) the two sides cost at most
$$
32(17/16)^{1-J}/(J-1)<0.001/\sqrt X,
$$
since $32\sqrt X/(J-1)\le64\cdot2^{23}/\sqrt X\le1/2$ and $J>2^{37}$. Together with Section 8, the three errors total less than $0.003/\sqrt X$. Thus $\Delta(t)>0$.

**Completion of Theorem 3.** Put $M=\max(2^{60},2048 B_k)$ and $Y=\min(M,H)$. For each integer $t\ge100Y^{k+1}$, Section 2 gives $t(Y^{-k})\le100Y^{k+1}$, hence $X\ge Y$. If $X\ge H$, then $X\ge X_0$ because $\lceil\log_2(2k)\rceil\le k$ for integral $k\ge1$. Lemma 1 applies directly at this saddle without requiring $t\ge U(k)$. If $X<H$, then $Y<H$, so $Y=M$ and $L>X/2048\ge B_k$. This admissible scale must fail by maximality, and the preceding estimates apply. These cases exhaust the tail, including the boundary $X=H$. Finally,
$$
T_k^{1/k}\le Y(100Y)^{1/k}<4M\le2^{62}B_k,
$$
since $Y\le H\le2^{k/2}$ and $100^{1/k}\sqrt2<4$.

Taking logarithms gives $\log T_k=k\log B_k+O(k)$. Raising the comparison constants to the $k$th power does not give bounded factors for $T_k$ itself, nor do we obtain an asymptotic equivalent for its root. Theorems 1–3 imply $B_{p-1}\asymp p\log p$ along the primes. For odd prime exponents $k$ there is no odd prime $p$ with $p-1\mid k$, but this does not rule out near resonances. We have no simple growth law for that subsequence. The grid in (A) is finite but may be very large.

## 10. Finite checks and reproducibility

The following checks illustrate the proof. They neither enumerate the full grid nor establish the uniform inequalities. Run the following commands from the `checks` directory with Python 3.9 or later and assertions enabled.

    python3 input/lower_check.py
    python3 input/upper_check.py
    python3 input/resonance.py
    python3 input/holes.py
    python3 audit.py
    python3 bounds.py

#### Coefficients.

Start with $v_0=1$ and zeros through $N$. For each part $a_b\le N$, update $v_n\gets v_n+v_{n-a_b}$ for $n=a_b,\ldots,N$ in increasing order. The updated entries include repeated copies of the current part, as required by its geometric series. For $k=2$ and $N=467$ one obtains
$$
(P_2(465),P_2(466),P_2(467))=(152995,152893,158773).
$$
This checks the failure and the next step, not the infinite tail in [1]. For $p=3,5$, $k=p-1$ and $n,w$ as in Section 4, the common endpoint counts are 2 and 4115 respectively.

#### Interpolation.

For $1\le k\le32$ the first 64 blocks per degree give 2048 exact checks of the interpolation identity and weight bound. For $1\le k\le8$ and $0\le m\le3$ one can remove $m$ nodes in all ways from $m+1$ blocks, checking the intact block, the nearby weights and vanishing differences after multiplication by $A$. These small examples test the algebra, not the actual large-degree regime. Floating-point checks of constants are illustrative only.

#### Root of unity.

Each column gives the natural logarithm of half the right side of (4) divided by the indicated term in (3). A negative entry for 101 means the sufficient test fails, not that a particular difference has a prescribed sign.

|  $p$ | First margin | Second margin |
|-------:|-------------:|--------------:|
|    101 |      101.474 |   $-38.173$ |
|   1009 |     1872.635 |       949.898 |
|  10007 |    22115.336 |     14153.220 |
| 100003 |   244224.848 |    178559.070 |

#### Declaration of AI-assisted research and writing.

Large language models helped develop mathematical arguments and construct proofs, search the literature, write code for computational checks, and draft and revise the manuscript. Model-based checks of the proofs were part of internal review, not external peer review. The author is responsible for verifying the arguments, computations and references and for the final content of the manuscript.

## References

[1] Hongmin Li. The last descent of partitions into squares minus one. Zenodo (2026). https://doi.org/10.5281/zenodo.25267595

[2] P. T. Bateman and P. Erdős. Monotonicity of partition functions. Mathematika 3 (1956), 1–14. https://www.renyi.hu/~p_erdos/1956-05.pdf

[3] Gregory Debruyne and Gérald Tenenbaum. The saddle-point method for general partition functions (2020). https://arxiv.org/abs/2004.05227v1

[4] Brennan Benfield and Oliver Lippard. Integers that are not the sum of positive powers (2025). https://arxiv.org/abs/2404.08193v2
