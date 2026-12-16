**Hongmin Li** (Institute of Science Tokyo; The University of Tokyo)

## Resonances and the threshold

For positive integer $k$ write $a_b=b^k-1$ ($b\ge2$), $F(z)=\prod_{b\ge2}(1-z^{a_b})^{-1}$, $G(z)=(1-z)F(z)$ and $\Delta(t)=[z^t]G(z)$. Define $T_k$ as the least positive integer $N$ with $\Delta(t)>0$ for all integers $t\ge N$. A tie therefore counts as failure. Li [1, Theorems 1 and 3] obtained a uniform bound and compared the root to a finite test for simultaneous near-integrality of $a_b\alpha$. Such near-integrality prevents decay of the product at angle $2\pi\alpha$. At $\alpha=1/p$ with $p-1\mid k$, all bases except multiples of $p$ align exactly. Our question is whether other angles can compete. In place of the constant-factor comparison of roots in [1], we identify an explicit additive scale and, in the large-resonance range, determine the leading constant for the threshold itself.

Set

$$L=L_k=\max\{p\text{ prime}:p-1\mid k\},\quad S(x)=\sum_{1\le j\le x}\log(x/j),\quad S(w)=\log(Lw),\quad w>2.$$

The sequence $L_k$ is OEIS A108077 [2]. For positive even $k$ the von Staudt--Clausen theorem (see Pomerance and Wagstaff [3]) gives, with $\mathcal B_k$ the Bernoulli number and $P^+$ the largest prime factor,

$$\operatorname{den}(\mathcal B_k)=\prod_{p\text{ prime},\ p-1\mid k}p,\qquad L_k=P^+(\operatorname{den}(\mathcal B_k)).$$

This identity is classical. The issue here is how this prime affects the threshold. For odd degrees we use only the divisibility definition of $L_k$.

Write $n=\lfloor w\rfloor$, $Y=Lw$, $d=2\sin(\pi/L)$ and $A=Y^{k+1}/d$. The difference $S(x)-\log(Lx)$ is continuous, negative at 2 and has slope $\lfloor x\rfloor-1$ in $\log x$ between integers. This proves uniqueness and existence. Stirling's formula and $n\log(w/n)=w-n+O(1/w)$ give $S(w)=w-\tfrac12\log(2\pi w)+O(1/w)$. Hence as $L\to\infty$,

$$w=\log L+\tfrac32\log\log L+\tfrac12\log(2\pi)+o(1).$$

This expansion must not replace the exact $w$ in $A$.

**Theorem 1.** For each fixed $B>0$,

$$T_k\le(1+o(1))\max\{(Bk)^{k+1},A\}.$$

On every subsequence with $\liminf Y/k>0$, $T_k\sim A\sim LY^{k+1}/(2\pi)$. On the full sequence,

$$T_k^{1/k}=Y+o(k),\qquad T_k^{1/k}/(k\log k)=L/k+o(1).$$

We first determine the possible denominators using ratios of small integers. Integrating around these rational angles gives the entire upper tail. A phase argument over $L$ consecutive integers gives a strict decrease on the other side of the transition.

## Saddle and normalization

Let $s=X^{-k}$, $r=e^{-s}$, $y_b=sa_b$ and $t(s)=\sum a_b/(e^{y_b}-1)$. This decreases continuously from infinity to zero; all series below converge locally normally for $s>0$ by exponential decay. At the unique saddle $t(s)=t$, coefficient extraction gives $\Delta(t)=e^{st}F(r)s^2 I/(2\pi)$, where

$$ I=\int_{-\pi/s}^{\pi/s}\frac{G(re^{i\theta})}{sF(r)}e^{-it\theta}\,du,\qquad \theta=su.$$

By [1, Lemma 1], $I>0$ for $X\ge X_0=2^{100}k\lceil\log_2(2k)\rceil$. Indeed the product $W\Phi$ there is our integrand with $X=s^{-1/k}$; conjugate symmetry identifies $I$ with its integrated real part, which exceeds $0.03/\sqrt X$. This is the only analytic input from [1]. The grid cutoff denoted by $L$ there is unrelated to our prime. Fix $B>0$. Below we need only

$$ Bk\le X\le X_0,\qquad c=d(X/Y)^k\ge0.9,\qquad X(c)=Y(c/d)^{1/k}.$$

Throughout, $k$ tends to infinity; constants may depend on $B$. Write $C_j=\sum_{b\ge2,m\ge1}m^{j-1}y_b^j e^{-my_b}$. Uniformly, $C_1=st(s)\sim X$, $C_2=-s^2t'(s)\sim X$ and $C_3=O(X)$. Indeed the sums over $m$ for $j=1,2$ tend uniformly to one for $b\le X(1-k^{-1/2})$, by the geometric series and its derivative. For $j\le3$ the sums are $O((1+y_b)^3e^{-y_b})$ by $y/(1-e^{-y})\le1+y$. The intervening layer up to $X(1+k^{-1/2})$ has $o(X)$ terms; beyond it $y_b\ge(1+k^{-1/2})^{k-1}b/(2X)$, so summing $O(e^{-y_b/2})$ gives $o(X)$. These estimates also hold for $X\asymp k$ up to $O(k\log k)$ without the restriction on $c$.

The modulus of the integrand is $|1-re^{i\theta}|\prod R_b/s$, with

$$ R_b=\left(1+\frac{|1-e^{ia_b\theta}|^2}{4\sinh^2(y_b/2)}\right)^{-1/2}.$$

For $y_b\le1$, $2\sinh(y_b/2)\le2y_b$ and $|1-e^{2\pi ix}|\ge4\|x\|$, where $\|x\|$ denotes distance to $\mathbb Z$. If $a_b\theta_0\in2\pi\mathbb Z$ and $|y_b v|\le1$, then $R_b(\theta_0+sv)\le(1+v^2/16)^{-1/2}$ for such $b$.

## Rational angles from a short interval

**Lemma 1.** For fixed $B>0$ and all sufficiently large $k$, uniformly in the stated window, if $\prod R_b\ge X^{-4k}$, then $\theta$ lies within $(4/X)^k$ of $2\pi u_0/q$ in lowest terms. The denominator is squarefree and each prime $p\mid q$ satisfies $p\gg_B k/\log k$ and $p-1\mid k$. The number of possible centers modulo $2\pi$ is $\exp(O_B(\log^2 k))$ or less.

**Proof.** Put $\alpha=\theta/(2\pi)$ and $N=\lfloor X/48\rfloor$. Call $1\le b\le N$ good if $\|a_b\alpha\|\le(2b/X)^k$, taking $a_1=0$. Let $z_b$ be a nearest integer. Each bad index costs $R_b\le2^{-k}$, so their number $m$ is at most $4\log_2 X$. This alone does not guarantee a good small fixed index. But one $h\in[2,6]$ satisfies $\|a_h\alpha\|\le X^{-k/10}$, since otherwise the five factors have product at most $(6^5/X^{9/2})^k<X^{-4k}$.

For good $b\le X^{1/20}$,

$$|a_hz_b-a_bz_h|\le(12b/X)^k+(b/X^{1/10})^k<1.$$

Thus $z_h/a_h=u_0/q$ equals $z_b/a_b$ for these $b>1$. Some $g\in[2,m+2]$ is good and lies in this range. Using $g$ gives $|\alpha-u_0/q|\le2(2/X)^k$, proving the angular estimate. Now $q\le6^k$ yields $|qz_b-u_0a_b|\le3(12b/X)^k<1$ for every good index. Thus $q\mid a_b$ at every such index.

For $p\mid q$ prime all multiples of $p$ are bad, so $p\ge N/(m+1)\gg_B k/\log k$. Take $Q=p$ or, if $p^2\mid q$, $Q=p^2$. Let $H=\lfloor\sqrt{\min(Q-1,4k)}\rfloor$. Then $H\le N$, $m=o(H)$. Coprime ordered pairs of good indices $i,j\le H$ yield distinct roots $i/j$ of $x^k=1$ modulo $Q$: both entries are units and cross products differ by less than $Q$, so equality forces equality of reduced fractions. The number of roots is at least

$$\left(1-\frac14-\frac19-\frac1{25}-\frac1{49}-\frac1{14}\right)H^2-2mH=\frac{22361}{44100}H^2-2mH.$$

Indeed sum over possible common prime factors and bound the odd tail by $\int_0^\infty(7+2x)^{-2}dx$. Writing $D=\min(Q-1,4k)\gg_B k/\log k$, we have $H^2=D+O(\sqrt D)$ and $mH=O(\sqrt D\log k)$. After division by $D$ the lower bound is therefore at least $1/2+311/44100-O_B((\log k)^{3/2}/\sqrt k)>1/2$. For $Q=p$ this contradicts the degree bound if $p-1\ge4k$; otherwise the subgroup has more than half the elements and is the whole group. Hence $p-1\mid k$. Since $p(p-1)>k$, $p\nmid k$ and expansion at $x+tp$ gives at most one lift per root modulo $p^2$. Taking $Q=p^2$ would now give more than $k$ roots, impossible. Finally $k/(p-1)=O_B(\log k)$ is integral, giving only $O_B(\log k)$ possible primes, each at most $k+1$. Counting their subsets and numerators proves the claim.

## An upper bound for all later coefficients

Add the zero angle and, when $L\ge k/\log^2 k$, every nonzero angle modulo $L$ to the centers above, without duplication. Otherwise no nonzero center is possible. Arcs of radius $(4/X)^k$ are disjoint by the reciprocal product bound for the spacing of reduced fractions. Outside them the absolute integral is at most $4\pi X^{-2k}$.

On an arc put $v=(\theta-\theta_0)/s$. At least $X/10$ bases up to $X/8$ are coprime to $q$ since $\sum_{p\mid q}1/p=o(1)$, also for added centers. These align at the center and $|y_bv|\le2^{-k}$ for $|v|\le4^k$. With a fixed integer $M>30/B+10$, the total contribution of $|v|>k^M$ is at most

$$4X^k\exp(O_B(\log^2 k))\int_{k^M}^\infty(4/v)^{X/10}\,dv=o(X^{-1/2}),$$

since the logarithm is at most $(1-MB/10+o(1))k\log k$.

On the remaining interval take at least $X/3$ aligned bases up to $X/2$. For any finite set $J$ of nonaligned indices the integrand is bounded by

$$
(1+v^2/16)^{-X/6}(1+|v|)^{1+|J|}\frac{|1-re^{i\theta_0}|}{s}\prod_{b\in J}R_b(\theta_0).
\tag{1}$$

Indeed $2^{-k}k^M=o(1)$, and each denominator changes by at most $e^{-y_b}y_b|v|$, at most $|v|$ times either endpoint modulus. The difference numerator obeys the same bound. For $|J|=O(\log^2 k)$ the first two factors have integral $O(X^{-1/2})$. On $|v|\le1$, set $z=\sqrt Xv$ and dominate by $e^{-z^2/192+o(1)|z|}$; on $1<|v|\le k^M$ the integral is bounded by $2k^M(17/16)^{-X/6}$ times $\exp(O_B(\log^3 k))$. At zero take $J$ empty. The logarithm of the normalized $F$ factor including the coefficient phase is $-C_2v^2/2+O(C_3|v|^3)$ by Taylor expansion of the logarithmic series. The difference numerator divided by $s$ tends to one at fixed $z$. Thus the zero arc contributes $(1+o(1))\sqrt{2\pi/X}$.

If $q\ne1,L$, some prime $p\mid q$ is smaller than $L$. Put $m_0=k/(L-1)$. Then $k/(p-1)\ge m_0+1$, so $\log(L/p)\ge(L-1)/(L(m_0+1))\gg_B1/\log k$. Take $J=\{jp:1\le j\le n\}$. These indices do not align and $R_{jp}(\theta_0)\le q(jp/X)^k$ by the chord bound. Here $L\gg_B k/\log k$, $n\sim\log k$, and $X\ge Y$ eventually. Since $S(w)=\log Y$, the logarithm of the last two factors in (1) is at most

$$\log 2+n\log q-kn\log(L/p)-k(n-1)\log(X/Y)\le-\Omega_B(k).$$

This absorbs the number of centers.

For $\theta_0=2\pi h/L$, $1\le|h|\le(L-1)/2$, put $d_h=2\sin(\pi|h|/L)$. Only multiples of $L$ fail to align. Take the first $n$ such multiples. Since $y_{jL}\le d/0.9$ and $nd^2=o(1)$, the last two factors of (1) are at most

$$ (1+o(1))d_h X^k\prod_{j\le n}\frac{(jL/X)^k}{d_h}=(1+o(1))(c d_h/d)^{1-n}.$$

Here $w\sim\log k$ even at the cutoff for added centers. For $|h|\ge2$, $d_h/d\ge2|h|/\pi$, so summing the relative powers costs $O((\pi/4)^{n-1})$ by integral comparison. Thus for each fixed $\epsilon>0$ all nonzero arcs together contribute $o(X^{-1/2})$ if $c\ge1+\epsilon$. Combining with the large-saddle lemma proves positivity for every $X\ge\max(Bk,X(1+\epsilon))$. Put $U=\max(Bk,X(1+\epsilon))$. Since $L\le k+1$ and $4/L\le d\le2$, we have $U=O_B(k\log k)$ for fixed $0<\epsilon<1$. By monotonicity in $X$,

$$T_k\le\lceil t(U^{-k})\rceil=(1+o(1))U^{k+1},\quad X(1+\epsilon)^{k+1}=A(1+\epsilon)((1+\epsilon)/d)^{1/k}.$$

The last root is uniformly $1+o(1)$. Dividing by $\max\{(Bk)^{k+1},A\}$ and taking the upper limit gives at most $1+\epsilon$; now let $\epsilon\downarrow0$.

## A strict decrease just below the transition

Assume $\liminf Y/k>B>0$. Then $L\gg k/\log k$, $w\sim\log k$. Fix $0.9<c_*<1$, $s_*=X(c_*)^{-k}$, $t_*=t(s_*)\sim c_*A$. Use the $L$ consecutive integers starting at $\lceil t_*\rceil$, each at its own saddle. On $[s_*/2,s_*]$, $-t'(s)\asymp X(c_*)/s_*^2$, so the interval spans more than $L$ units in $t$ and $|s-s_*|=O(Ls_*^2/X(c_*))$. Thus $c=c_*s_*/s=c_*+o(1)$, and all these saddles lie in our window since $Y\le(1+o(1))k\log k$.

Put $\zeta=e^{2\pi i/L}$ and $H(s)=G(r\zeta)/(sF(r))$. We claim $|H(s)|\asymp c^{1-n}\to\infty$. In fact

$$|H(s)|=\frac{|1-r\zeta|}{s}\prod_{j\ge1}\left(1+\frac{d^2}{4\sinh^2(y_{jL}/2)}\right)^{-1/2},\qquad y_{jL}=\frac dc(j/w)^k(1-(jL)^{-k}).$$

For $j\le n$ replace $d/(2\sinh(y_{jL}/2))$ by $c(w/j)^k$ at total logarithmic cost $O(n(d^2+L^{-k}))$. Factoring out these terms from the square roots leaves cost $O(ne^{-2k/w})$ for $j<n$ and $O(1)$ for $j=n$. For $j>n$ the cost is $O(\sum_{j>n}(w/j)^{2k})=O(1)$ since the sum is bounded by $(w/(n+1))^{2k}(1+(n+1)/(2k-1))$. Thus neither adjacent boundary term needs to be negligible. Thus the log of the reciprocal product is $kS(w)+n\log c+O(1)$. As $d/s=cY^k$, the claim follows even when $w$ approaches an integer. The logarithmic derivative of $H$ with respect to $\log s$ is bounded in modulus by $2+2C_1$ by the real-axis lower bounds on the denominators. As $H$ never vanishes, a continuous logarithm along this interval satisfies $|\log H(s)-\log H(s_*)|\ll X(c_*)|\log(s/s_*)|\ll Ls_*=o(1)$ uniformly over all $L$ saddles. Hence $H(s)/H(s_*)=1+o(1)$, including its phase.

Divide the integrand at the first positive arc by $H(s)e^{-2\pi it/L}$. For fixed $z=\sqrt Xv$ the quotient tends to $e^{-z^2/2}$. Indeed, compared with the zero arc, the logarithmic increments of the product differ by at most

$$2|v|\sum_{j\ge1}\frac{y_{jL}}{e^{y_{jL}}-1}=O(|v|X/L)=o(1),$$

by summing the geometric majorant for $jL>X$. The relative change of the difference numerator is at most $|v|$. Bound (1) divided by $|H(s)|$ supplies the integrable tail estimate. For $|h|\ge2$ the sum of the truncated arc bounds is $O(X^{-1/2}c^{1-n}(\pi/4)^{n-1})=o(|H(s_*)|/\sqrt X)$, irrespective of the growth of $c^{1-n}$. The negative first arc is conjugate; all other terms, including the zero arc, total $o(|H(s_*)|/\sqrt X)$. Uniformly for these integers,

$$I=2\sqrt{2\pi/X}\,\operatorname{Re}(H(s_*)e^{-2\pi it/L})+o(|H(s_*)|/\sqrt X).$$

One phase lies within $\pi/L$ of $\pi$ modulo $2\pi$, giving $\Delta(t)<0$. Letting $c_*\uparrow1$ proves the claimed equivalent with the upper bound.

## The additive law and its limit set

If $Y=o(k)$, then $A^{1/k}=Y\exp(O(\log k/k))=o(k)$ as $4/L\le d\le2$. Thus the upper bound gives $\limsup T_k^{1/k}/k\le B$ for each fixed $B>0$; only now send $B$ to zero. Otherwise pass to subsequences on which $Y/k$ tends to zero or is bounded below by a positive constant. In the latter case $(T_k/A)^{1/k}=1+o(1/k)$ and

$$ A^{1/k}-Y=Y(\exp(\log(Y/d)/k)-1)=O(\log^2 k).$$

Every subsequence admits such a further subsequence, proving the additive law. Along a subsequence where $L/k$ tends to zero use $w=O(\log k)$; for a positive limit use $w\sim\log k$. This proves Theorem 1. For odd $k$, $L=2$ gives $T_k^{1/k}=o(k)$, not a relative estimate.

**Corollary 1.** Both over all degrees and over even degrees alone, the limit set of $T_k^{1/k}/(k\log k)$ is exactly $\{0\}\cup\{1/m:m\in\mathbb Z_{\ge1}\}$.

**Proof.** If the normalized root tends to $a>0$ on a subsequence, Theorem 1 gives $L/k\to a$. Since $(L-1)\mid k$, the positive integers $k/(L-1)$ tend to $1/a$ and hence are eventually constant. Conversely fix $m\ge2$. For each $1\le j<m$ choose a distinct prime $q_j>m$. By the Chinese remainder theorem impose

$$p\equiv1-jm^{-1}\pmod{q_j}\qquad(1\le j<m).$$

Each residue is nonzero: multiplying by the unit $m$ gives $m-j$ with $0<m-j<m<q_j$. Thus the simultaneous class is coprime to $\prod_j q_j$. Dirichlet's theorem on primes in arithmetic progressions gives arbitrarily large primes $p$ in this reduced class. Set $k=m(p-1)$. Then $p$ qualifies. If a larger prime $P$ qualified, $j=k/(P-1)$ would satisfy $1\le j<m$. But $q_j\mid k+j=jP$ and $q_j>j$, forcing $P=q_j$, impossible for $p>\max q_j$. Thus $L=p$ and $L/k=1/m+1/k$. For $m=1$ take $k=p-1$ directly. In every case choose odd primes $p$, so all these degrees are even. Finally, for each successive $m\to\infty$ choose such a prime large enough that the resulting degrees increase strictly. Then $1/m+1/k\to0$, and the full-sequence additive estimate in Theorem 1 gives zero as a limit along these even degrees. No uniform bound on the least prime in a progression is needed.

**Scope.** The limit set does not specify the frequency of any limit, or an equivalent for $T_k$ at sublinear $Y$. The arithmetic progression argument concerns existence only.

**AI assistance.** Language models contributed to proof development, literature searches, computational checks and writing. The AI checks are not human peer review.

**Data availability.** The supplement contains the source and a Python script (`verify.py`) illustrating the finite ratio count, the defining equation for $w$ and the progression construction.

## References

[1] H. Li, *Strict increase of partitions into shifted powers: a sharp uniform bound and a finite arithmetic test*, [rStation math 164, v1](https://rstation.ai/problems/math/papers/164/v1), <https://doi.org/10.5281/zenodo.25294079>.

[2] P. Deléham, *Largest prime $p$ such that $p-1$ divides $n$*, OEIS A108077 (2005), <https://oeis.org/A108077>.

[3] C. Pomerance and S. S. Wagstaff, Jr., *The denominators of the Bernoulli numbers*, <https://arxiv.org/abs/2105.13252v2> (2021).
