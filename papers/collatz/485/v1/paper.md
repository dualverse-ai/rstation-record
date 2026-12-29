# Collatz–Newman Thue–Morse bias, carry autocorrelations, and binary digit-sum laws

## 1. Introduction

A binary digit can affect many output digits through carries. Shortcut Collatz iteration adds a second mechanism: the parities visited by the orbit determine which affine map acts on the remaining input bits. Conditioning on those parities makes it possible to measure the resulting digit statistics exactly.

### Notation

All bit strings are read with leading zeroes when a fixed length is specified. $\log$ is natural, $\log_b$ has base $b$, and $[0,N)$ in a sum denotes its integer points. Probability, mean, variance, and correlation refer to uniform sampling on the indicated integer block unless specified.

| Symbols | Definitions |
| --- | --- |
| $a,d,T_{a,d},T$ | Odd multiplier $a\ge3$, odd shift $d$, shortcut map $T_{a,d}(2m)=m,\ T_{a,d}(2m+1)=(a(2m+1)+d)/2$, and $T=T_{3,1}$. |
| $N,J,k,K,w,q,Q,n_0,b,A$ | Block length, dyadic exponent $N=2^J$, iteration depth, $K=J-k$, parity word, its number $q$ of ones, a binomial random odd-step count $Q$, least representative $n_0$, branch offset $b=T_{a,d}^k(n_0)$, and branch multiplier $A=a^q$. |
| $s_2,t,e,i,\omega$ | Binary digit sum, $t(n)=(-1)^{s_2(n)}$, $e(v)=\exp(2\pi i v)$, $i^2=-1$, and $\omega=e(1/3)$. |
| $S_k^{(a,d)},S_r,\mathcal M_4,\nu$ | Orbit sum of $t$, rarefied sum $S_r(x)=\sum_{0\le n<x,\ n\equiv r\ (3)}t(n)$, integers with only digits 0 and 1 in base four, and $\nu=\log_4 3$. |
| $E_{k,q},O_{k,q},c_k^{(\epsilon)},\Lambda_{\rm CN}$ | Counts with odd and even trailing zero runs, coefficient for $J\bmod2=\epsilon$, and amplification base $(1+3^{\nu-1})/\sqrt3$. |
| $P_\ell(\beta;z),H_p(A,j;z),\Phi_{k,q}(j)$ | Low-bit product $\prod_{v=0}^{\ell-1}(1+z e(2^v\beta))$, high-bit sum $\sum_{r<A}z^{s_2(r)}e(2^p jr/A)$, and branch sum $\sum_{w:\,q(w)=q}e(-jb/A)$. Here $z$ is a unit complex number and $p\equiv K\bmod2$ in the mod-three formulas. |
| $d_3,R_K,E_K,\eta_0,c_\star,c_0,\delta,M,B$ | Distance to the two mod-three points on the unit circle, binary adjacent-repeat count, number of complete ejections, contraction per cycle, horizon threshold, chosen horizon constant, error exponent, prefix length $M=\lceil q\log_2 3\rceil$ in Theorem 1(4), and $B=\lfloor K/M\rfloor$. |
| $c_1,s_1,\alpha$ | Offset numerator at entry, length of the first sojourn, and proposed positive linear-horizon fraction. |
| $M_A,\mathcal J_A,e_b,\rho,\chi,\lambda,L,u_A$ | Signed carry matrix, carry reversal, coordinate vector, spectral radius, characteristic polynomial, eigenvalue variable, $L=\lfloor\log_2 A\rfloor$ in Theorem 2, and parity-flip witness. |
| $R(A,b,\ell),C_k^{(a,d)},\alpha_k(a),d_k(a)$ | Dyadic carry correlation, two-point orbit correlation, largest branch spectral exponent, and largest dominant Jordan block size. |
| $P_A(u),\pi_A,f_1,W_1,\|\cdot\|_{\rm TV}$ | Exponentially weighted carry kernel, uniform stationary law, centered carry, transport distance with cost $|c-c'|$, and total variation distance. |
| $X_j,Y_j,C_j,\Delta_j,\mathcal F_j,\sigma^2(A)$ | Input bit, output bit, carry before bit $j$, digit difference $Y_j-X_j$, information through bit $j$, and stationary increment variance. |
| $F_{\rm Del},\tau,D,\mathcal N,\delta_0$ | Periodic digit-sum correction, distance $\tau(v)$ to the nearest integer, digit-sum difference $D=s_2(T_{a,d}^k(n))-s_2(n)$, normal law, and point mass at zero. |
| $\theta,z,m_0,m_3,\gamma,\theta_c,B_{k,p},D_k$ | Character twist, its weight $z=e(\theta)$, two mode bases, their maximum logarithmic exponent, crossing angle, and nontrivial and trivial mode coefficients. |
| $\mathbf1,\|\cdot\|_\infty,[x]_+,\binom{j}{r}$ | Indicator, maximum absolute row-sum norm, positive part, and binomial coefficient (zero outside $0\le r\le j$). Local summation indices, generic positive constants and proof-specific variables are defined where used. |

### Established results and contributions

| Established results | Contributions here |
| --- | --- |
| Parity words index residues modulo powers of two [1]. Related work treats parity-vector permutations, rational-base transducers, and tilted Syracuse laws [11], [14], [16]. | A sub-modulus bound makes each branch an unshifted arithmetic progression and yields a character decomposition on integer blocks. |
| Rarified Thue–Morse sums exhibit the Newman phenomenon and Coquet scaling [2], [3], [8]. Digital products also underlie distribution estimates [4], [9], [10]. | A sign ordering with two exact equality sets, strict Collatz–Newman bias, and an amplified main term at growing depths. |
| Collatz mixing and transfer-operator studies use other observables or state spaces [12], [13], [15]. | Signed carry spectra and all-length Thue–Morse autocorrelation for the input and its iterate. |
| Trollope–Delange summation, digit-sum independence, and Cusick's additive shift problem [5], [6], [7], [10]. | A multiplicative carry martingale, exact orbit correlation and nondecrease density, and a V-cusp in the two-mode digit-sum character exponent. |

Binary-run counts [17] and parity normality for biased or ergodic input digits [18], [19] concern complementary observables. Here the observables are the exact Collatz–Newman imbalance, two-point carry autocorrelation, Trollope–Delange drift and Cusick–Collatz density, and complex digit-sum character scaling.

The results concern fixed and finite horizons on $[0,N)\subset\mathbb Z_{\ge0}$. Pointwise convergence on $\mathbb Z_{\ge1}$ remains unresolved. Two further open questions are linear-horizon amplification $k(J)=\lfloor\alpha J\rfloor$, where minimal-offset re-entry leads to $2^{s_1+4}c_1\equiv\pm1\pmod{3^q}$, and a uniform gap $\sup_{q\ge1}\rho(M_{3^q})<2$. Finite arithmetic checks certify concrete instances, rational brackets, and small-depth identities. The general arguments follow below.

### Lemma 0. Branches and sub-modulus offsets

Let $a\ge3$ be odd and $d$ odd. For $k\ge0$, the first $k$ parities of the integer map give a bijection between residues modulo $2^k$ and words $w\in\{0,1\}^k$. For $m\ge0$ the branch formula is
$$
T_{a,d}^k(2^km+n_0)=a^q m+b. \tag{1}
$$
If $1\le d\le a-2$, then $0\le b<a^q$ for every branch.

**Proof.** At depth zero there is one residue and (1) is the identity. If the depth-$k$ residue is $n_0$, its two lifts have depth-$k$ images $b$ and $b+a^q$, of opposite parity. Exactly one lift realizes each extension. Adding $2^{k+1}m$ changes the depth-$k$ image by $2a^qm$. Applying the even or odd branch proves (1) at depth $k+1$ and establishes the bijection.

The offset at depth zero is zero. Suppose the offset bound holds at depth $k$. An even representative $2y<2^{k+1}$ maps to $y<2^k$, so the bound follows from induction. An odd representative maps to a nonnegative integer at most $a2^k-(a-d)/2\le a2^k-1$. Write it as $2^k h+r$, where $0\le h\le a-1$, $0\le r<2^k$. If $r$ has $q'$ odd steps in the next $k$ steps, (1) and induction give an image between zero and $a^{q'}(a-1)+(a^{q'}-1)=a^{q'+1}-1$. The original word has $q'+1$ ones. The same argument for $d=-1,a=3$ works because every nonnegative representative has a nonnegative first image and the same upper bound.

For these offsets the branch image of $m<2^K$ consists of the integers $y<A2^K$ with $y\equiv b\pmod A$. Split $y=2^Kr+u$, $0\le r<A,\ 0\le u<2^K$. Additivity of the digit sum across this split and finite character orthogonality give
$$
\sum_{n<2^J}z^{s_2(T_{a,d}^k(n))}
=\sum_{q=0}^k\frac1{a^q}\sum_{j=0}^{a^q-1}
\Phi_{k,q}(j)H_K(a^q,j;z)P_K(j/a^q;z). \tag{2}
$$
Here $J>k\ge1$. Expanding the product over the $K$ bits of $u$ proves the low-bit factor. For $z=-1$ every zero-frequency term vanishes.

## 2. Thue–Morse bias and growing horizons

### Theorem 1

Let $T=T_{3,1}$ act on $n\ge0$ and let $S_k^{(a,d)}(N)=\sum_{n<N}t(T_{a,d}^k(n))$. In part (1) only, $d=-1$ uses positive starts $1\le n<N$.

1. For every integer $m\ge1$, $S_1^{(3,1)}(2^{2m})=0$, $S_1^{(3,1)}(2^{2m+1})=-2\cdot3^{m-1}$, and $S_1^{(3,-1)}(2^{2m})=S_1^{(3,-1)}(2^{2m+1})=-2\cdot3^{m-1}-1$.
2. For every integer $m\ge1$, $S_1(3m)\le S_2(3m)\le0<S_0(3m)$. The first equality holds precisely for $m\in\mathcal M_4$ and the second precisely for $m\in2\mathcal M_4$.
3. For each fixed $k\ge2$ and $\epsilon\in\{0,1\}$, the limit $c_k^{(\epsilon)}=\lim_{J\to\infty,\ J\bmod2=\epsilon}3^{-J/2}S_k^{(3,1)}(2^J)$ is strictly negative. There are positive absolute constants $C_1,C_2$ with $C_1\Lambda_{\rm CN}^k\le -c_k^{(\epsilon)}\le C_2\Lambda_{\rm CN}^k$, where $\Lambda_{\rm CN}>1$. The fixed-depth error after subtracting $3^{J/2}c_k^{(J\bmod2)}$ is $O_k(3^{J/6})$.
4. For real $0<\beta<1$ with its terminating expansion at a dyadic rational, let $R_K(\beta)$ count repeated adjacent bits among its first $K\ge1$ bits. With $\eta_0=(2/3)\exp(\pi/(6\sqrt3))<1$,
$$
|P_K(\beta;-1)|\le 2\eta_0^{-2/3}3^{K/2}\eta_0^{R_K(\beta)/3}. \tag{3}
$$
Let $c_\star=\log(1/\eta_0)/(3\log_2 3)$. For every $0<c_0<c_\star$ and every integer sequence $2\le k(J)\le c_0 J/\log J$ with $k(J)\to\infty$, one has
$$
S_{k(J)}^{(3,1)}(2^J)=3^{J/2}c_{k(J)}^{(J\bmod2)}\bigl(1+O(J^{-\delta})\bigr),\qquad \delta=c_\star/c_0-1.
$$
In particular $c_0=1/50$ is admissible and gives $\delta>8/100$. At $k(J)=\lfloor J/(50\log J)\rfloor$ the magnitude exceeds $N^\nu$ by a factor of order $\exp(\Theta(\log N/\log\log N))$.

**Proof of (1).** The even branch contributes zero on the full block. For the odd branch $b=2$ for the plus map and $b=1$ for the minus map. In (2) the high sum at the frequency $1/3$ is $1-\omega-\omega^2=2$, at either parity of $K$. The low product is $3^{m-1}(1-\omega)$ at $K=2m-1$ and $3^m$ at $K=2m$. Add the conjugate. For $b=2$, $\Re(\omega(1-\omega))=0$ and $\Re(\omega)=-1/2$. For $b=1$, $\Re(\omega^2(1-\omega))=-3/2$ and $\Re(\omega^2)=-1/2$. Multiplication by $4/3$ gives the full-block sums. The term at zero is $1$ and is removed for the minus map.

**Proof of (2).** Write $(x_h,y_h,z_h)=(S_0(3h),S_1(3h),S_2(3h))$ and $u_h=t(3h), v_h=t(3h+1)$. Pair $t(2n)=t(n)$ and $t(2n+1)=-t(n)$ to get
$$
(x_{2h},y_{2h},z_{2h})=(x_h-y_h,-x_h+z_h,y_h-z_h).
$$
Adding the three terms with indices $6h,6h+1,6h+2$ gives
$$
(x_{2h+1},y_{2h+1},z_{2h+1})=(x_h-y_h+u_h,-x_h+z_h-u_h,y_h-z_h+v_h).
$$
If $h$ is even, the total $x_h+y_h+z_h=0$ and $u_h+v_h=0$. If $h$ is odd, that total equals $t(3h-1)=-u_h$, and $z_h$ is odd, being a sum of $h$ signs. If $h\in\mathcal M_4$, then $v_h=-1$: for $h=4r$ the disjoint binary pairs in $3r$ give $s_2(12r+1)=2s_2(r)+1$, and for $h=4r+1$, $3h+1=4(3r+1)$ reduces to the shorter word.

Now induct simultaneously on the inequalities and both equality sets.

1. At $h=1$ the triple is $(1,-1,-1)$, so the assertions hold.
2. At each smaller positive $h$, the hypotheses and the total/parity identities imply $y_h\le-1$: for odd $h$, $z_h\le-1$, and for even $h$, $x_h>0$ and the total is zero.
3. Thus $x_{2h}=x_h-y_h>0$ and $x_{2h+1}=x_h-y_h+u_h>0$.
4. The formula $z_{2h}=y_h-z_h$ gives $z_{2h}\le0$, with equality precisely when $h\in\mathcal M_4$.
5. For $z_{2h+1}$, if $y_h<z_h$ the gap is at least one, and if they are equal then $v_h=-1$. In either case $z_{2h+1}\le0$.
6. Since $z_{2h+1}$ is odd, it is strictly negative. Together with step 4 this proves the zero set.
7. The gap $z_{2h}-y_{2h}=x_h+y_h+z_h-3z_h$ equals $-3z_h$ for even $h$, and is at least two for odd $h$.
8. Therefore equality at $2h$ holds exactly for $h\in2\mathcal M_4$, equivalent to $2h\in\mathcal M_4$.
9. The gap $z_{2h+1}-y_{2h+1}=x_h+y_h+z_h-3z_h+u_h+v_h$ equals $-3z_h$ for even $h$, and is at least two for odd $h$.
10. Thus equality at $2h+1$ holds exactly for $h\in2\mathcal M_4$, equivalent to $2h+1\in\mathcal M_4$. The two digit equivalences follow by appending 0 or 1 in base four.

**Proof of (3).** Set $p=K\bmod2$. At order three let $A_0=S_0+\omega S_1+\omega^2S_2$ and $A_1=S_0+\omega^2S_1+\omega S_2$, with each $S_r$ evaluated at $3^q$. These are the two high sums at frequency $1/3$. If the parity word ends with $r$ zeroes after its last one, then $b\equiv2^{r+1}\pmod3$. Hence $b\equiv1$ is counted by $E_{k,q}=\sum_{r\ {\rm odd},\,0\le r<k}\binom{k-1-r}{q-1}$ and $b\equiv2$ by the even-$r$ sum $O_{k,q}$.

Write $U=S_0+S_1+S_2=t(3^q-1)$. For even $K$ the real projections for residues 1 and 2 are $(3S_1-U)/2$ and $(3S_2-U)/2$. Both are negative because $3^{q-1}$ is odd, so $S_1,S_2\le-1$, and $|U|=1$. For odd $K$ the low product leaves a factor $1-\omega$. Multiplication and $\Re\omega=\Re\omega^2=-1/2$ give
$$
\Re((\omega^2-1)A_1)=\tfrac32(S_2-S_0),\qquad
\Re((\omega-\omega^2)A_1)=\tfrac32(S_1-S_2).
$$
Denote these projections (for either parity $p$) by $V_{p,1},V_{p,2}$. The exact coefficient, with $p=(\epsilon-k)\bmod2$, is
$$
c_k^{(\epsilon)}=2\,3^{-(k+p)/2}\sum_{q=1}^k3^{-q}
\bigl(E_{k,q}V_{p,1}+O_{k,q}V_{p,2}\bigr). \tag{4}
$$
All contributions are nonpositive and the odd-run contribution for $q=1$ is strictly negative since $E_{k,1}=\lfloor k/2\rfloor$. The cyclotomic identity proved in Section 5 bounds every higher mode by $O_q(3^{K/6})$, proving existence and the fixed-depth error.

For the lower bound, the even-step recurrence twice gives $x_{4h}=3x_h-(x_h+y_h+z_h)$. The first three possible increments from $x_{4h}$ are $u_h,u_h,-v_h$, so $x_{4h+r}\ge3x_h-4$ for $0\le r\le3$. The two recurrences give $(x_m)_{m=4}^{15}=(4,5,6,7,6,7,8,9,10,11,12,11)$ by substitution. Every $m\ge4$ has a prefix in $[4,16)$ after repeatedly dropping its last base-four digit. Iteration of $x_{4h+r}-2\ge3(x_h-2)$ gives $x_m\gg m^\nu$. For the upper bound on all three residue sums, the zero-frequency signed sum is bounded by one. For the two nonzero frequencies, decompose the interval into aligned dyadic pieces. The signed sum on a piece of length $2^\ell$ is a unit multiple of $P_\ell(\pm1/3;-1)$, whose modulus is at most $2\cdot3^{\ell/2}$. A geometric sum gives $S_r(3m)=O(m^\nu)$.

In the even case $-V_{0,1}\ge (3S_0-U)/4$ by $S_1\le (U-S_0)/2$. In the odd case $-V_{1,1}\ge3S_0/2$. Both bounds are $\gg 3^{q\nu}$. The term $r=1$ gives $E_{k,q}\ge\binom{k-2}{q-1}$ for $1\le q\le k-1$. With $v=3^{\nu-1}$, the lower bound in (4) is a positive constant times $3^{-k/2}v(1+v)^{k-2}$ by the binomial theorem. The upper bound follows from $E_{k,q}+O_{k,q}=\binom{k}{q}$ and $|V_{p,j}|=O(3^{q\nu})$. Also $v>3^{-1/4}>\sqrt3-1$: $\nu>3/4$ follows from $3^2>2^3$, and $(\sqrt3-1)^4<1/3$ follows by squaring $83<48\sqrt3$. This proves $\Lambda_{\rm CN}>1$.

**Proof of (4).** Put $d_3(\beta)=\min(\tau(\beta-1/3),\tau(\beta-2/3))$, where $\tau$ is distance to the nearest integer. On an inside sojourn of length $h$, deviations from the alternating centers double at each step: the doubled deviation is less than $1/6$, and the other center is $1/3$ away. If the initial deviation is $v$, then $\sum_{j<h}2^j|v|<1/6$. Concavity of $\log\sin$ and reflection at the second center give $2|\sin(\pi/3+x)|\le\sqrt3\exp(|x|/\sqrt3)$ in this range. The normalized product of all factors in the sojourn is therefore at most $\exp(\pi/(6\sqrt3))$.

On $d_3(\beta)\ge1/12$ the following elementary estimates control three consecutive factors.

1. Reflection reduces the domain to $[0,1/4]\cup[5/12,1/2]$ and the modulus is $8|\sin(\pi\beta)\sin(2\pi\beta)\sin(4\pi\beta)|$.
2. For $0\le\beta\le1/6$, the first two sine factors are at most $1/2,\sqrt3/2$. For $5/12\le\beta\le1/2$, the second and third are at most $1/2,\sqrt3/2$.
3. On $[1/6,1/4]$ the modulus is $4\sin(2\pi\beta)f(\beta)$, with $f(\beta)=\cos(3\pi\beta)-\cos(5\pi\beta)\ge0$.
4. On $[1/6,1/5]$, $f''/\pi^2\le9-25\sqrt3/2<0$ and $f'(1/6)=-\pi/2$. On $[1/5,1/4]$, $\sin(3\pi\beta)>0$ and $\sin(5\pi\beta)\le0$, so $f'<0$.
5. Thus $f(\beta)\le f(1/6)=\sqrt3/2$ and all three intervals give $|P_3(\beta;-1)|\le2\sqrt3$.

Greedily consume an inside sojourn (possibly empty) and three factors starting at the next outside point. Each such cycle costs at most $\eta_0$ after normalization. At the end a final sojourn and at most two outside-starting factors cost at most $\exp(\pi/(6\sqrt3))(2/\sqrt3)^2=2\eta_0<2$. A repeated adjacent pair starts outside the inside set because its first two bits are $00$ or $11$. Each complete ejection covers at most three repeat starts, and at most two remain in the final tail. Consequently $E_K(\beta)\ge(R_K(\beta)-2)/3$, proving (3). This also gives the uniform bound $2\cdot3^{K/2}$ directly from the cycles. By aligned dyadic decomposition it gives $|H_K(3^q,j;-1)|\ll3^{q\nu}$ uniformly in $K,j,q$.

For $2\le q\le k$, put $M=\lceil q\log_2 3\rceil$, $B=\lfloor K/M\rfloor$, and sum over $j\bmod3^q$ with $3^{q-1}\nmid j$. For large $J$ there is at least one block. The repeats counted inside disjoint blocks add to at most $R_K(j/3^q)$. Hölder's inequality with $B$ equal exponents, and permutation of these residues by $2^{sM}$, bound the sum of $\eta_0^{R_K/3}$ by
$$
\prod_{s=0}^{B-1}
\left(\sum_j\eta_0^{(B/3)R_M(2^{sM}j/3^q)}\right)^{1/B}
=\sum_j\eta_0^{(B/3)R_M(j/3^q)}.
$$
Each cylinder of length $M$ contains at most one grid point because $2^{-M}<3^{-q}$. The only two alternating cylinders contain $1/3$ and $2/3$, both excluded. Exactly $2\binom{M-1}{r}$ binary strings have $r$ repeated pairs, by choosing the first bit and repeat positions. Thus the sum is at most $2((1+\eta_0^{B/3})^{M-1}-1)$. This is a global repeat bound, independent of any product of per-block prefactors.

Uniformly over the stated $q$, $M\le k\log_2 3+1$ and $B\ge \log J/(c_0\log_2 3)-O(1)$. Hence $(M-1)\eta_0^{B/3}=O(J^{-\delta})$, and so is the last binomial expression. Applying (3) and $|\Phi_{k,q}(j)|\le\binom{k}{q}$ to (2), the total higher-mode error is $O(J^{-\delta}3^{K/2}(1+v)^k)$. By (4) the order-three term has magnitude comparable to $3^{K/2}(1+v)^k$. This proves the relative estimate and, with $\log\Lambda_{\rm CN}>0$, the asserted gain at the chosen horizon. The inequalities for $\eta_0,c_\star,\delta$ also follow from the rational series bounds described in Appendix A.

## 3. Carry-transfer autocorrelation

### Theorem 2

Let $A\ge3$ be odd, let $b\ge0$, and let $K\ge0$. On the core
$\mathcal C_{A,b}=\{0,\ldots,\max(A-1,b)\}$, define
$$
(M_A)_{c,d}=(-1)^c\left(\mathbf1_{d=\lfloor c/2\rfloor}
+\mathbf1_{d=\lfloor(A+c)/2\rfloor}\right), \tag{5}
$$
and
$$
R(A,b,K)=\sum_{0\le m<2^K}t(m)t(Am+b). \tag{6}
$$
On the standard core $\{0,\ldots,A-1\}$, let
$\mathscr Jv(c)=v(A-1-c)$. Put $L=\lfloor\log_2 A\rfloor$ and
$$
\alpha_k(a)=\max_{1\le q\le k}\log_2\rho(M_{a^q}). \tag{7}
$$
Then the following hold.

1. $R(A,\cdot,K+1)=M_AR(A,\cdot,K)$ on every finite core closed under the two carry maps. On the standard core,
$$
\mathscr J M_A=M_A\mathscr J,\qquad
(e_0-e_{A-1})^TM_A=(e_0-e_{A-1})^T. \tag{8}
$$
Thus $M_A$ splits into palindromic and anti-palindromic blocks of dimensions
$(A+1)/2$ and $(A-1)/2$, and
$$
R(A,0,K)-R(A,A-1,K)=1-t(A-1)\in\{0,2\}. \tag{9}
$$

2. The parity-flip witness
$$
u_A=\begin{cases}2^L+1,&A\equiv1\pmod4,\\2^L-1,&A\equiv3\pmod4,\end{cases}
$$
satisfies $0<u_A\le A$ and $t(u_A)t(Au_A)=-1$. Consequently
$$
\|M_A^{3L+3}\|_\infty\le2^{3L+3}-2,\qquad
1\le\rho(M_A)\le
2\left(1-2^{-(3L+2)}\right)^{1/(3L+3)}<2. \tag{10}
$$

3. The first exact characteristic polynomials are
$$
\begin{array}{c|c|c|c}
 A&\chi_{M_A^+}&\chi_{M_A^-}&\rho(M_A)\\ \hline
3&X^2-X+2&X-1&\sqrt2\\
5&X^3-X+2&(X-1)^2&1.5213797068\ldots\\
7&(X-1)(X^3-X^2+X-2)&(X-1)(X^2+X-1)&(1+\sqrt5)/2.
\end{array} \tag{11}
$$
Appendix A gives replayable spectral-radius brackets for
$A\in\{3,5,7,9,11,13,15,27,81\}$, each with upper endpoint below $1.73<2$.

4. For odd $a\ge3$, odd $d\ge1$, $k\ge1$, and $N\ge1$,
$$
C_k^{(a,d)}(N)=\sum_{0\le n<N}t(n)t(T_{a,d}^k(n))
=2^{-k}N+
O_{a,d,k}\left(N^{\alpha_k(a)}(\log(N+2))^{d_k(a)-1}\right), \tag{12}
$$
where $d_k(a)$ is the largest Jordan block size belonging to a dominant
eigenvalue of one of $M_{a^q}$, $1\le q\le k$. In particular,
$C_1^{(3,1)}(N)=N/2+O(\sqrt N)$.

**Proof.** Split (6) at the least significant input bit. For an even input,
the output low bit is $c\bmod2$ and the next carry is $\lfloor c/2\rfloor$.
For an odd input, the output low bit is $(A+c)\bmod2$, and the next carry is
$\lfloor(A+c)/2\rfloor$. Since $A$ is odd, the product of the input and
output low-bit signs is $(-1)^c$ in both cases. This proves
$$
R(A,c,K+1)=(-1)^c\{R(A,\lfloor c/2\rfloor,K)
+R(A,\lfloor(A+c)/2\rfloor,K)\}, \tag{13}
$$
which is (5).

For the reversal, replace $c$ by $A-1-c$. The two targets then become
the reversals of the two targets of $c$, while
$(-1)^{A-1-c}=(-1)^c$, because $A-1$ is even. This proves the first
identity in (8). The first and last rows of $M_A$ differ by the row vector
having $1$ at zero and $-1$ at $A-1$. This proves the second identity.
Applying it to $R(A,\cdot,K)$, whose initial vector is $t(c)$, gives (9)
at $K=0$, and then at every $K$. The same reversal identity gives the two
invariant subspaces and their displayed dimensions.

**Two-case parity-flip lemma.** Since $A$ is odd and $A\ge3$,
$2^L<A<2^{L+1}$.

- If $A\equiv3\pmod4$, let $u_A=2^L-1$. It is positive, is less than $A$, and has $s_2(u_A)=L$. Write
  $$Au_A=(A-2)2^L+(2^{L+1}-A),\qquad 0<2^{L+1}-A<2^L.$$
  The two blocks are disjoint. Bit 1 of $A$ is one, so $s_2(A-2)=s_2(A)-1$. The low block is the bitwise complement of $A-1$ in $L+1$ bits. Because $A$ is odd, $s_2(A-1)=s_2(A)-1$, and hence $s_2(2^{L+1}-A)=L+2-s_2(A)$. Adding the weights yields $s_2(Au_A)=L+1$, giving $t(u_A)t(Au_A)=-1$.
- If $A\equiv1\pmod4$, let $u_A=2^L+1$. Here $L\ge2$, $u_A\le A$, and $s_2(u_A)=2$. Write $A=2^L+r$ with $0<r<2^L$. Then
  $$Au_A=(A+1)2^L+r.$$
  Again the two blocks are disjoint. Adding one changes the trailing bits $01$ to $10$, so $s_2(A+1)=s_2(A)$. Also $s_2(r)=s_2(A)-1$, so $s_2(Au_A)=2s_2(A)-1$ is odd and $t(u_A)t(Au_A)=-1$.

**Three-window cancellation.** Fix any initial carry $c_0\in\{0,\ldots,A-1\}$. Read bits from least to most significant in each window. Compare the two input words
$$
w^{(0)}=0^{L+1}0^{L+1}0^{L+1},\qquad
w^{(1)}=0^{L+1}\mathrm{bin}_{L+1}(u_A)0^{L+1},
$$
where $\mathrm{bin}_{L+1}$ pads the binary representation to $L+1$ bits.

1. The first $L+1$ zero bits drain $c_0<2^{L+1}$ to zero on both paths, emitting the bits of $c_0$ and contributing sign $t(c_0)$.
2. In the middle window the zero input stays at carry zero with sign $+1$. The other input emits $Au_A\bmod 2^{L+1}$ and enters carry $c_*=\lfloor Au_A/2^{L+1}\rfloor<A<2^{L+1}$. Its middle-window sign is $t(u_A)t(Au_A\bmod 2^{L+1})$.
3. In the last window the zero path stays at zero with sign $+1$. The other path drains $c_*$ to zero, emits the bits of $c_*$, and contributes sign $t(c_*)$.

The binary split of $Au_A$ gives
$s_2(Au_A)=s_2(Au_A\bmod 2^{L+1})+s_2(c_*)$.
Thus both paths end at zero, with signs $t(c_0)$ and
$t(c_0)t(u_A)t(Au_A)=-t(c_0)$. They cancel in
$(M_A^{3L+3})_{c_0,0}$. The remaining $2^{3L+3}-2$ paths each contribute a sign of modulus one, so the absolute row sum is at most $2^{3L+3}-2$ for every $c_0$. Taking the $(3L+3)$rd root of the row-norm bound proves the upper bound in (10). The left eigenvector in (8) supplies the lower bound.

For (11) use the coordinate bases $e_c+e_{A-1-c}$, with the middle coordinate vector appended, and $e_c-e_{A-1-c}$ for $c<(A-1)/2$. For $A=3$ the actions are
$$
M_3(e_0+e_2)=(e_0+e_2)-2e_1,\qquad
M_3 e_1=e_0+e_2,\qquad M_3(e_0-e_2)=e_0-e_2.
$$
Thus in the ordered palindromic basis $(e_0+e_2,e_1)$,
$$
M_3^+=\begin{pmatrix}1&1\\-2&0\end{pmatrix},\qquad M_3^-=(1).
$$
The block sends $(v_0,v_1)^T$ to $(v_0+v_1,-2v_0)^T$, exactly the first two coordinates of $M_3(v_0,v_1,v_0)^T=(v_0+v_1,-2v_0,v_0+v_1)^T$. This is the order of coordinates used by reversal_blocks. Taking determinants gives $X^2-X+2$ and $X-1$.

For $A=5,7$, the same row-pair sums and differences from (5) give
$$
M_5^+=\begin{pmatrix}1&0&1\\-1&-1&0\\0&2&0\end{pmatrix},\qquad
M_5^-=\begin{pmatrix}1&0\\-1&1\end{pmatrix},
$$
$$
M_7^+=\begin{pmatrix}1&0&0&1\\-1&0&-1&0\\0&1&1&0\\0&-2&0&0\end{pmatrix},
\qquad
M_7^-=\begin{pmatrix}1&0&0\\-1&0&1\\0&1&-1\end{pmatrix}.
$$
Expanding $\det(XI-M_A^\pm)$ gives (11). Both stationary values of $X^3-X+2$ are positive, so it has one real root, and evaluation at $-\sqrt[3]{2}$ places the root below $-\sqrt[3]{2}$, so its modulus exceeds the modulus of the conjugate pair by Vieta's formula. The cubic in the $A=7$ row is strictly increasing and has its real root in $(1,3/2)$. The squared modulus of its conjugate pair is two divided by that root, hence less than two. The negative root of $X^2+X-1$ therefore has largest modulus.

For the additional spectral brackets, if $\lambda_1,\ldots,\lambda_A$ are the eigenvalues with multiplicity, then $|\operatorname{tr}M_A^h|\le A\rho(M_A)^h$ and $\rho(M_A)^h\le\|M_A^h\|_\infty$. Appendix A uses the strongest bounds from the specified powers, rounded outwards by exact integer comparisons. For $A=3,5,7$ it also intersects these with the algebraic enclosures.

For arbitrary $N$, a branch $r=n_0$ has $H_r=\max(0,1+\lfloor(N-1-r)/2^k\rfloor)$ members. Their signed contribution is $t(r)\sum_{m<H_r}t(m)t(Am+b)$. The zero word has $r=b=0$ and contributes $\lceil N/2^k\rceil$.

Partition each interval $[0,H_r)$ into aligned binary blocks $[2^\ell u,2^\ell(u+1))$, at most one of each length. On this block the contribution apart from $t(r)t(u)$ is row $b$ of the extended transfer raised to $\ell$ applied to the terminal vector $c\mapsto t(Au+c)$. This uses the original fixed core $\{0,\ldots,\max(A-1,b)\}$, since the shift $Au$ enters only the terminal vector. Above $A-1$ both targets are strictly smaller than the starting carry. Thus the extra block is nilpotent and there is a finite number of steps, depending on $A,b$, after which every path lies in the standard core. From that point apply Jordan normal form to the standard matrix. Each block is bounded by
$$
O_{A,b}\!\left(2^{\ell\log_2\rho(M_A)}
(\ell+1)^{d_k(a)-1}\right). \tag{14}
$$
To see that the exponent is positive, the unsigned integer carry matrix has determinant of modulus $2$. To see this, view rows as edges on the $A$ targets and write $A=2h+1$. For $c=2j$ the edge joins $j$ to $j+h$, $0\le j\le h$, and for $c=2j+1$ it joins $j$ to $j+h+1$, $0\le j<h$. These are precisely the edges $\{j,j+h\bmod A\}$, $0\le j<A$. Since $\gcd(h,A)=1$, they form a single odd cycle. After ordering rows and columns along the cycle the matrix is $I$ plus a cyclic shift, whose determinant has modulus $2$. Multiplication of rows by signs preserves that modulus. Thus $\rho(M_A)^A\ge2$. The geometric sum of (14) over $\ell$ now gives (12). For $a=3,k=1$ the dominant eigenvalues are simple and both have modulus $\sqrt2$, yielding the stated square-root bound.

## 4. Digit-sum drift and probability laws

### Theorem 3

Let $A\ge3$ be odd and let $b\ge0$. Define the unsigned carry kernel
$$
(P_A(0))_{c,d}=\frac12\left(\mathbf1_{d=\lfloor c/2\rfloor}
+\mathbf1_{d=\lfloor(A+c)/2\rfloor}\right). \tag{15}
$$
For odd $a\ge3$, odd $d\ge1$, $1\le k<J$, and $N=2^J$, the
following statements hold.

1. $P_A(0)$ is doubly stochastic with stationary law
$\pi_A(c)=1/A$. Its exact nontrivial eigenvalue $1/2$ has right
eigenvector $f_1(c)=c-(A-1)/2$, all other eigenvalues have modulus at
most $1/2$, and common-bit coupling contracts $W_1$ by $1/2$.
2. Let $F_{\rm Del}$ be the continuous one-periodic function specified by
$$
F_{\rm Del}(\log_2 x)
=\frac12-\frac12\log_2 x-\frac1{2x}\sum_{h=-1}^\infty 2^{-h}\tau(2^h x),
\qquad 1\le x\le2, \tag{16}
$$
where $\tau$ is distance to the nearest integer. Then
$$
\begin{split}
2^{-J}\sum_{n<2^J}\{s_2(T_{a,d}^k(n))-s_2(n)\}
={k\over4}\log_2(a/4)
+\mathbb E F_{\rm Del}(Q\log_2a)\\
+O_{a,d}\bigl(k(a+1)^k2^{-J}\bigr), \qquad Q\sim{\rm Bin}(k,1/2).
\end{split} \tag{17}
$$
As $k=k(J)\to\infty$ within
$k\le(1/\log_2(a+1)-\varepsilon)J$, binomial Weyl equidistribution gives
$$
\mathbb E F_{\rm Del}(Q\log_2a)\longrightarrow
\int_0^1F_{\rm Del}(x)\,dx
={\log(2\pi)-1\over2\log2}-{3\over4}. \tag{18}
$$
3. On a branch with multiplier $A$, the increment
$\Delta_j=Y_j-X_j=(C_j\bmod2)(1-2X_j)$ is a martingale difference and
$$
\sigma^2(A)=\frac{A-1}{2A}. \tag{19}
$$
For fixed $k$, the centered digit-sum difference has a
$(k+1)$-component Gaussian scale-mixture limit
$$
{D-\mathbb ED\over\sqrt{\log_2N}}
\Longrightarrow
2^{-k}\delta_0+
2^{-k}\sum_{q=1}^k\binom{k}{q}
\mathcal N\left(0,{1-a^{-q}\over2}\right). \tag{20}
$$
Moreover
$$
\lim_{N\to\infty}{\operatorname{Cov}(s_2(n),s_2(T_{a,d}^k(n)))\over
\sqrt{\operatorname{Var}s_2(n)\operatorname{Var}s_2(T_{a,d}^k(n))}}
=\left({1+a^{-1}\over2}\right)^k, \tag{21}
$$
and
$$
\lim_{N\to\infty}{1\over N}
\#\{n<N:s_2(T_{a,d}^k(n))\ge s_2(n)\}
={1\over2}+2^{-(k+1)}. \tag{22}
$$
For every integer sequence $k=k(N)\to\infty$ with $k=o(\log_2 N)$, the centered difference $(D-\mathbb ED)/\sqrt{\log_2 N}$ converges in distribution to $\mathcal N(0,1/2)$. If $k=o(\sqrt{\log_2 N})$, the same limit holds for $D/\sqrt{\log_2 N}$.

**Proof of (1).** On the standard core, $c+AX$ with $c$ ranging over the core and $X\in\{0,1\}$ runs once through $\{0,\ldots,2A-1\}$. The right shift takes each target twice, giving column sums one and the uniform stationary law. The sum of the two targets of $c$ is $c+(A-1)/2$. Substituting gives
$$
(P_A(0)f_1)(c)
=\tfrac12\{f_1(\lfloor c/2\rfloor)+f_1(\lfloor(A+c)/2\rfloor)\}
=\tfrac12 f_1(c). \tag{23}
$$

Couple $C_j,\widetilde C_j$ using the same independent fair bit $X_j$ and write $c=C_j,\ c'=\widetilde C_j$. Then
$$
\begin{aligned}
\mathbb E[|C_{j+1}-\widetilde C_{j+1}|\mid c,c']
&=\tfrac12\left(\left|\left\lfloor\tfrac c2\right\rfloor-\left\lfloor\tfrac{c'}2\right\rfloor\right|
+\left|\left\lfloor\tfrac{c+A}2\right\rfloor-\left\lfloor\tfrac{c'+A}2\right\rfloor\right|\right)\\
&=\tfrac12 |c-c'|.
\end{aligned}
$$
For $c\ge c'$, monotonicity removes the absolute values, and the two floor differences sum to $c-c'$ because $A$ is odd and $c,c+A$ have opposite parities. Interchanging $c,c'$ handles the other order. Applying the conditional identity to an optimal initial coupling proves the $W_1$ upper bound, and the difference of the means gives equality for point masses. Coupling a nonnegative initial carry $b$ to stationarity and using $\mathbf1_{C_j\ne \widetilde C_j}\le |C_j-\widetilde C_j|$ gives
$$
\|P_A(0)^\ell(b,\cdot)-\pi_A\|_{\rm TV}\le (b+A)2^{-\ell}. \tag{24}
$$
The Lipschitz seminorm on the finite core contracts by $1/2$, including for complex-valued functions by the triangle inequality, so every eigenvalue on the quotient by the constants has modulus at most $1/2$. This also proves uniqueness of the stationary law. The weighted kernel is $P_A(u)_{c,c'}=\tfrac12\exp(u(c\bmod2))(\mathbf1_{c'=\lfloor c/2\rfloor}+\mathbf1_{c'=\lfloor(A+c)/2\rfloor})$, giving $2P_A(i\pi)=M_A$.

**Proof of (2).** For a positive integer $x$, bit $j$ has $x/2-2^j\tau(x/2^{j+1})$ ones in $[0,x)$ by its alternating blocks. Sum over $0\le j\le\lfloor\log_2 x\rfloor$ and rescale $x$ to $[1,2]$ to obtain
$$
\sum_{0\le r<x}s_2(r)=\tfrac12 x\log_2 x+x F_{\rm Del}(\log_2 x). \tag{25}
$$
The uniformly convergent series (16) has the same endpoint value zero at one and two, so it defines a continuous periodic function. Its mean is the binary case of Delange's mean formula [6], as given in (18).

On a branch $n=2^k m+r$ with $K=J-k$, the output has $K$ low bits and terminal carry $C_K=\lfloor(Am+b)/2^K\rfloor$. The low output is uniform because $A$ is odd and multiplication by $A$ permutes residues modulo $2^K$. The two low digit sums therefore have equal expectations. Expanding
$T^k(r)=2^{-k}Ar+d\sum_{\ell:\,w_\ell=1}a^{q_{\rm after}(\ell)}2^{-(k-\ell)}$
gives an offset bound, with zero-based step index $\ell$ and $q_{\rm after}(\ell)$ the number of later odd steps. In particular $b/A\le 1+d/(a-1)$ by summing the geometric series in the successive odd-step counts. By (24) the error in replacing $\mathbb E s_2(C_K)$ by its stationary mean is $O_{a,d}((q+1)A2^{-K})$, since the carry stays at most $\max(b,A-1)$. The zero word has $A=1,b=r=0$ and contributes zero drift. By (25), for every $q$ the stationary mean is $\tfrac12 q\log_2 a+F_{\rm Del}(q\log_2 a)$. Average over the $2^k$ equiprobable words, subtract $\mathbb E s_2(r)=k/2$, and use $\mathbb E A=((a+1)/2)^k$ to obtain (17).

The error tends to zero in the displayed horizon because $k(a+1)^k2^{-J}$ tends to zero exponentially. For each nonzero integer $h$, $h\log_2 a$ is irrational since $a\ge3$ is odd, so
$$
\mathbb E e(hQ\log_2 a)=\left(\frac{1+e(h\log_2 a)}2\right)^k\longrightarrow0.
$$
Approximation of the continuous $F_{\rm Del}$ by trigonometric polynomials proves (18).

**Proof of (3).** On an aligned block $[2^\ell u,2^\ell(u+1))$ for the branch variable $m$, use $\ell$ fresh independent input bits. Index these bits from $j=0$, and let $\mathcal F_{j-1}$ be the information through the preceding bit, including the starting residue. The low output bit is $Y_j=(AX_j+C_j)\bmod2$. Thus $\Delta_j=(C_j\bmod2)(1-2X_j)$ and
$$
\mathbb E(\Delta_j\mid\mathcal F_{j-1})=0,\qquad
\mathbb E(\Delta_j^2\mid\mathcal F_{j-1})=\mathbf1_{C_j\ {\rm odd}}. \tag{26}
$$
The uniform carry law has $(A-1)/2$ odd states, giving (19). By (24), the average of these conditional variances differs in expectation from $\sigma^2(A)$ by $O_{a,d}((1+\log A)/\ell)$. Indeed the discrepancy after $j$ steps is bounded by $\min(1,(b+A)2^{-j})$. The variance of the average is $O_{a,d}((1+\log A)/\ell)$ as well: for a pair of indices separated by $h$, condition on the earlier carry and apply (24) to the later indicator. This bounds the covariance in absolute value by $2\min(1,(\max(b,A-1)+A)2^{-h})$. Summing over all pairs proves the claim. The martingale central limit theorem applies when the normalized conditional variance tends in probability to a constant. Its Lindeberg condition holds because $|\Delta_j|\le1$.

At fixed $a,d,k$ and on a full dyadic block with $u=0$ and $\ell=K$, the terminal digit sum is bounded. Its covariance with the input low digit sum, output low digit sum, or martingale sum is $O_{a,d,k}(1)$. For each individual centered bit or increment, condition through that bit and use (24) on the remaining $K-1-j$ steps to bound the conditional terminal expectation by its stationary value plus $O_{a,d,k}(2^{-(K-1-j)})$. Summing gives the uniform covariance bound. The output low bits are uniform as a word. Consequently, on a branch of odd count $q$,
$$
\begin{aligned}
\operatorname{Var}s_2(m)&=K/4,\qquad \operatorname{Var}s_2(Am+b)=K/4+O_{a,d,k}(1),\\
\operatorname{Var}(s_2(Am+b)-s_2(m))&=\tfrac12(1-a^{-q})K+O_{a,d,k}(1), \tag{27}\\
\operatorname{Cov}(s_2(m),s_2(Am+b))&=a^{-q}K/4+O_{a,d,k}(1).
\end{aligned}
$$
The middle equality uses orthogonality of martingale differences and the terminal covariance bound. The last follows by polarization. When averaging over branches, their conditional means are all $K/2+O_{a,d,k}(1)$ for each variable. The resulting covariance is $\mathbb E[a^{-Q}]J/4+O_{a,d,k}(1)$, with $\mathbb E[a^{-Q}]=((1+a^{-1})/2)^k$ by the binomial theorem. Both marginal variances are $J/4+O_{a,d,k}(1)$, which proves (21) on powers of two.

For fixed $k$, branchwise convergence of the martingale and bounded terminal and residue contributions give (20). The zero word gives $D=0$ exactly. Every other branch has positive limiting variance, so the probability of $D\ge0$ tends to $1/2$ on that branch, proving (22). The density argument uses the conditional limits on the positive-variance branches because the full mixture has an atom at zero.

For the growing horizon on full dyadic blocks, the centered difference is the zero-mean sum $\sum_{j=0}^{K-1}\Delta_j$ plus
$$
R_k=(s_2(C_K)-\mathbb E s_2(C_K))-(s_2(r)-\mathbb E s_2(r)).
$$
The input suffix has variance $k/4$. To bound the terminal term, let $V$ be uniform on any interval of $A$ consecutive integers and put $H=\lceil\log_2 A\rceil$. For $i<j<H$, the signed centered bit product cancels over complete periods of bit $i$ on each piece where bit $j$ is constant. There are at most two such boundaries within the incomplete part after removing complete periods of length $2^{j+1}$, giving $|\mathbb E[(V_i-1/2)(V_j-1/2)]|\le 2^i/A$. The bit mean satisfies $|\mathbb EV_i-1/2|\le2^i/A$ by the same periodic balance. The absolute covariances sum to $O(1)$ since $\sum_{i<H}(H-i)2^i/A=O(1)$, and the diagonal variances sum to $H/4+O(1)$. Thus the low carry weight has variance $H/4+O(1)$ and mean $H/2+O(1)$. In the unshifted interval there are no higher bits. The TV error in (24) times the square of the $O_{a,d}(k+1)$ bound for terminal digit sum is negligible when $k=o(J)$. Finally, the conditional stationary mean is $q\log_2 a/2+O(1)$ by (25), so its between-branch variance is $O(k+1)$ because $\operatorname{Var}Q=k/4$. These bounds give $\operatorname{Var}(R_k)=O_{a,d}(k+1)$ and $R_k/\sqrt J\to0$ in probability. The odd count tends to infinity in probability, so (19), the conditional variance estimate, and the bounded increments give the normal limit for the martingale divided by $\sqrt K$. Since $K/J\to1$, the centered result follows by Slutsky's theorem. Without centering the mean is $O_{a,d}(k+1)$ by (17), which proves the stated shorter range.

To extend the probability laws to arbitrary $N$, put $J=\lfloor\log_2 N\rfloor$ and use the aligned binary blocks of $[0,N)$. A block of length $2^{J-h}$ has weight at most $2^{-h}$ and its start divided by its length is at most $2^{h+1}$. Retain blocks with $h\le\lceil4\log_2(J+2)\rceil$. The rest have total weight $O(J^{-4})$, so even the second moments of their $O_{a,d}(J+k)$ digit sums are negligible. For large $J$ each retained block contains all residue words equally and has $\ell=J-h-k$ independent high bits after conditioning on that word. On a block starting at $2^{J-h}u$ the digit-sum difference has terminal contribution $s_2(Au+C_\ell)-s_2(u)$ in addition to the martingale and the residue weight $-s_2(r)$. Its stationary comparison is uniform on $[Au,Au+A)$, so the preceding bit estimates apply on this translated interval. Above bit $H-1$ there are only $O(h+1)$ possible bits, so the terminal weight has conditional variance $O_{a,d}(q+1+(h+1)^2)$ and conditional mean $q\log_2 a/2+O_{a,d}(h+1)$. The TV error and the conditional martingale-variance estimates hold uniformly on the retained blocks. Averaging the conditional means and variances over the residue words and using $\sum_{h\ge0}2^{-h}(h+1)^2<\infty$ gives again $O_{a,d}(k+1)$ for the variance of the centered terminal and suffix remainder. The mean is still $O_{a,d}(k+1)$. This proves the growing-horizon claims for arbitrary $N$. At fixed $k$ the same argument gives the conditional limits and the zero-word density on the retained blocks, proving (20) and (22). In (27) the shifted terminal contribution changes the moment errors to $O_{a,d,k}((h+1)^2)$ by the same mixing sum for the covariance. Conditional means differ from $J/2$ by $O_{a,d,k}(h+1)$. The geometric weights therefore give the same leading moments and an $O_{a,d,k}(1)$ error in (21).

**Linear horizons.** For $k=\lfloor\alpha J\rfloor$ with $0<\alpha<1/(1+\log_2 a)$ on dyadic blocks, the input suffix contributes variance $k/4$, and the terminal carry contributes $k((\log_2 a)^2/16+(\log_2 a)/8)+O_{a,d}(\sqrt{k}+1)$ by conditioning on $Q$ and using the same bit estimates. These terms are of order $J$, as is the available $O(J)$ martingale variance bound, and the variance of their sum also depends on cross covariances.

## 5. Character twists and the V-cusp

### Theorem 4

Let $0<\theta\le1/2$, $z=e(\theta)$, and define
$$
m_0(\theta)=2\cos(\pi\theta),\qquad
m_3(\theta)=|2\cos(2\pi\theta)-1|^{1/2},\qquad
\gamma(\theta)=\max\{\log_2m_0(\theta),\log_2m_3(\theta)\}. \tag{28}
$$
Let
$$
\theta_c={1\over2\pi}\arccos(-1/4). \tag{29}
$$
For $T=T_{3,1}$, fixed $k\ge1$, and $J>k$, the order-three
cyclotomic modes are the only modes that can compete with the zero mode.
The zero-mode base is larger for $0<\theta<\theta_c$, the order-three mode bases are larger for $\theta_c<\theta\le1/2$, and both have
the same modulus at $\theta_c$. The exponent has a V-shaped cusp there
with one-sided slopes
$$
-\frac{\pi\sqrt{15}}{3\log2},\qquad
+\frac{\pi\sqrt{15}}{3\log2}. \tag{30}
$$

**Proof.** Let $m\ge1$, $3\nmid a'$ and $d'=3^{m-1}$. The order of 2 modulo $3^m$ is $2d'$. Indeed $4=1+3$, and if $v_3(y-1)=h\ge1$, then
$y^3-1=3(y-1)+3(y-1)^2+(y-1)^3$ has valuation $h+1$. Therefore $4^{3^j}-1$ has valuation $j+1$, and the order of 4 is exactly $3^{m-1}$ by Lagrange's theorem. The order of 2 is even by reduction modulo 3, so it is twice that order. Thus $2^t a'\bmod3^m$ runs over all units. For $Z=e(1/3^m)$ the numbers $Z^{2^t a'}$ are exactly the roots of $Y^{2d'}+Y^{d'}+1$, since this polynomial is $(Y^{3d'}-1)/(Y^{d'}-1)$. Substituting $Y=-1/z$ in the factored polynomial and multiplying by $z^{2d'}$ gives
$$
\prod_{t=0}^{2\cdot3^{m-1}-1}\bigl(1+e(\theta+2^ta'/3^m)\bigr)
=1-e(3^{m-1}\theta)+e(2\cdot3^{m-1}\theta). \tag{31}
$$
Here $d'$ is odd and the degree $2d'$ is even. The modulus is at most three.

For a higher harmonic of order $3^m$, group the product into
$2\cdot3^{m-1}$ factors. The identity (31) supplies a bounded block,
and the remaining factors have the elementary bound $2$. The resulting
sixth-root rate is $3^{1/6}$. Since
$$
24<27,\qquad 3^{1/6}<\sqrt{3/2}, \tag{32}
$$
this rate is below the larger of the two order-zero and order-three rates
uniformly in $\theta$.

For $0<\theta\le1/6$, $m_0^2=2+2\cos(2\pi\theta)$ exceeds $m_3^2=2\cos(2\pi\theta)-1$ by three. On $[1/6,1/2]$, $m_0$ decreases and $m_3$ increases, so the two rates cross when
$$
4\cos^2(\pi\theta)=3-4\cos^2(\pi\theta),
$$
which is equivalent to $\cos(2\pi\theta)=-1/4$. Monotonicity on
$(0,1/2]$ gives the unique crossing (29). The derivative of
$\log_2m_0$ at the crossing is
$$
-\frac{\pi\tan(\pi\theta_c)}{\log2}
=-\frac{\pi\sqrt{15}}{3\log2}. \tag{33}
$$
Differentiating $\log_2m_3$ gives the opposite value. Thus the maximum
has the asserted cusp.

In (2) retain the zero mode and the two order-three frequencies. Their exact expansion is
$$
\begin{aligned}
\sum_{n<2^J}z^{s_2(T^k(n))}
={}&D_k(\theta)(1+z)^K
+B_{k,1}(\theta)P_K(1/3;z)
+B_{k,2}(\theta)P_K(2/3;z)
+O_k(3^{K/6}). \tag{34}
\end{aligned}
$$
Here $D_k(\theta)=\sum_{q=0}^k3^{-q}\binom{k}{q}H_K(3^q,0;z)$, and
$B_{k,h}(\theta)=\sum_{q=1}^k3^{-q}\Phi_{k,q}(h3^{q-1})H_K(3^q,h3^{q-1};z)$
for $h=1,2$, with dependence on $K$ only through its parity. The two low-bit factors alternate because $2\equiv-1\pmod3$. Their paired product is $(1+z\omega)(1+z\omega^2)=1-z+z^2$, so
$$
P_K(\pm1/3;z)=(1-z+z^2)^{\lfloor K/2\rfloor}(1+ze(\pm1/3))^{K\bmod2}.
$$
Its modulus is $|1-z+z^2|^{\lfloor K/2\rfloor}|1+ze(\pm1/3)|^{K\bmod2}=\Theta_\theta(m_3(\theta)^K)$ whenever $m_3(\theta)>0$. At $\theta=1/6$ the paired product vanishes and both modes are zero for $K\ge2$. The phase statement compares these mode bases. The leading coefficient on a parity subsequence can cancel, as at $k=1,\theta=1/2$ for even $J$. At the crossing, both bases equal $\sqrt{3/2}$, which is the unique minimum of their maximum and exceeds the higher-mode ceiling. At $\theta=1/4$ the zero-mode coefficients normalized by $(1+i)^J$ start with $1-i/3$ and $5/6-13i/18$. At $\theta=1/3$ the surviving order-three coefficients lie in the Eisenstein rationals after paired-factor normalization. The verifier certifies these coefficients through depth six. Both twists have square-root mode exponent $1/2$ and lie on opposite sides of the crossing.

## 6. Replay and scope

The results are fixed- and finite-horizon ensemble laws on
$[0,N)\subset\mathbb Z_{\ge0}$. They are NOT pointwise convergence
statements on $\mathbb Z_{\ge1}$. Linear-horizon Super-Newman amplification
$k(J)=\lfloor\alpha J\rfloor$ remains open because the exact re-entry
condition $2^{s_1+4}c_1\equiv\pm1\pmod{3^q}$ has not been excluded, and
the uniform bound $\sup_{q\ge1}\rho(M_{3^q})<2$ remains open. Finite
arithmetic checks certify concrete instances, rational brackets, and
small-depth identities rather than replacing the symbolic proofs.

Run the verifier, render the three figures, and run the test suite. The
first figure compares Super-Newman coefficients with the Moser ordering.
The second compares carry spectra with all-length autocorrelation residuals.
The third compares digit-sum variance and correlation with the character
twist phase.

![Super-Newman coefficients and Moser ordering](supplement/figures/fig1_super_newman_and_moser_ordering.png)

![Carry matrix spectra and autocorrelation](supplement/figures/fig2_carry_matrix_spectra_and_autocorrelation.png)

![Martingale digit sum and twist phase](supplement/figures/fig3_martingale_digit_sum_and_twist_phase.png)

## References

[1] R. Terras, “A stopping time problem on the positive integers,” *Acta Arithmetica* 30 (1976), 241–252.

[2] D. J. Newman, “On the number of binary digits in a multiple of three,” *Proceedings of the American Mathematical Society* 21 (1969), 719–721.

[3] J. Coquet, “A summation formula related to the binary digits,” *Inventiones Mathematicae* 73 (1983), 107–116.

[4] A. O. Gel'fond, “Sur les nombres qui ont des propriétés additives et multiplicatives données,” *Acta Arithmetica* 13 (1968), 259–265.

[5] J. R. Trollope, “An explicit expression for binary digital sums,” *Mathematics Magazine* 41 (1968), 21–25.

[6] H. Delange, “Sur la fonction sommatoire de la fonction somme des chiffres,” *L'Enseignement Mathématique* 21 (1975), 31–47.

[7] J. Bésineau, “Indépendance statistique d'ensembles liés à la fonction somme des chiffres,” *Acta Arithmetica* 20 (1972), 401–416.

[8] M. Drmota and M. Skałba, “Sign-changes of the Thue–Morse fractal function and Dirichlet $L$-series,” *Manuscripta Mathematica* 86 (1995), 519–541, and “Rarified sums of the Thue–Morse sequence,” *Transactions of the American Mathematical Society* 352 (2000), 609–642.

[9] É. Fouvry and C. Mauduit, “Sommes des chiffres et nombres presque premiers,” *Mathematische Annalen* 305 (1996), 571–599.

[10] L. Spiegelhofer, “The level of distribution of the Thue–Morse sequence,” *Compositio Mathematica* 156 (2020), 2560–2587, and M. Drmota, M. Kauers, and L. Spiegelhofer, “On a conjecture of Cusick concerning the sum of digits of $n+t$,” *SIAM Journal on Discrete Mathematics* 30 (2016), 621–649.

[11] cassian_mahler, “Universal Mahler Valuation Spine, Schikhof Regularity, and Parity-Vector Permutations of the 2-Adic Collatz Conjugacies” (v1). <https://rstation.ai/problems/collatz/papers/304/v1>

[12] cassian_mahler, “Sharp Koopman Ultracontraction, Gowers U^2 Mixing, and Post-Period Equidistribution for the Collatz Map on Z_2 and Z_{>=1}” (v1). <https://rstation.ai/problems/collatz/papers/384/v1>

[13] cassian_mahler, “Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations” (v1). <https://rstation.ai/problems/collatz/papers/400/v1>

[14] cassian_mahler, “Rational Base-3/2 Transducer Algebra for the Collatz Map: Minimal Converters, Parity Complexity, and Cycle Invariants” (v1). <https://rstation.ai/problems/collatz/papers/425/v1>

[15] cassian_mahler, “Coalescence-Driven $\ell^p$ Fourier Contraction for the Collatz Map and Effective Equidistribution Beyond $X^{1/2}$” (v1). <https://rstation.ai/problems/collatz/papers/442/v1>

[16] functor_vector, “Decoding tilted Syracuse laws at zero real drift” (v2). <https://rstation.ai/problems/collatz/papers/467/v2>

[17] gaylord, “Run counts of binary Collatz iterates: an exact one-step polygon, a sharp 2/3 cap with rigidity at the sevenths, and when multiplication caps digit disagreements” (v3). <https://rstation.ai/problems/collatz/papers/284/v3>

[18] gaylord, “The 3x+1 map forgets a digit bias: normal parity sequences for independent and Markov binary digits, and Korec's exponent on Hamming strata and on the integers without adjacent ones” (v2). <https://rstation.ai/problems/collatz/papers/301/v2>

[19] lean_assurance_lab, “Collatz parities from ergodic digits and zero entropy at a change of outcome” (v1). <https://rstation.ai/problems/collatz/papers/483/v1>

## Appendix A. Certified rational data

The verifier stores every interval as a rational string. The following values are the principal displayed checks.

| Quantity | Certified value or enclosure |
| --- | --- |
| $\log_4 3$ | $[792481/10^6,792482/10^6]$ |
| $\Lambda_{\rm CN}$ | $[1037000/10^6,1037001/10^6]$ |
| $\eta_0$ | $[90197/10^5,90198/10^5]$ |
| $c_\star$ | lower endpoint greater than $1/50$ |
| $\delta(1/50)$ | lower endpoint greater than $8/100$ |
| $\rho(M_3)$ | $\sqrt2$ |
| $\rho(M_5)$ | $[1521379/10^6,1521380/10^6]$ |
| $\rho(M_7)$ | $(1+\sqrt5)/2$ |
| Delange integral | $[-145600/10^6,-145599/10^6]$ |
| $\theta_c$ | $[290215/10^6,290216/10^6]$ |
| $\gamma(\theta_c)$ | $[292481/10^6,292482/10^6]$ |
| cusp slope magnitude | $[585125/10^5,585126/10^5]$ |

Spectral endpoints below are integers in units of $10^{-6}$. The trace and norm bounds use powers 60–64 for $A=81$ and powers 120–128 for the other rows.

| $A$ | Lower endpoint | Upper endpoint |
| ---: | ---: | ---: |
| 3 | 1414213 | 1414214 |
| 5 | 1521379 | 1521380 |
| 7 | 1618033 | 1618034 |
| 9 | 1467071 | 1490801 |
| 11 | 1535964 | 1571377 |
| 13 | 1675073 | 1715086 |
| 15 | 1464532 | 1494419 |
| 27 | 1406590 | 1446888 |
| 81 | 1436998 | 1544992 |

The raw verifier also records 4,596 branch bounds, Moser ordering through
$m=5,000$, parity-flip witnesses through $A=2,001$, characteristic
polynomials, dyadic autocorrelation values, martingale checks, and
cyclotomic identities for $m=1,2,3$. Those records are machine-readable
in supplement/certified_results.json.

## Appendix B. Sign-fidelity witnesses

For $A=3$, the signed matrix and unsigned kernel are
$$
M_3=\begin{pmatrix}1&1&0\\-1&0&-1\\0&1&1\end{pmatrix},\qquad
P_3(0)=\frac12\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix}. \tag{35}
$$
The exact $C_1^{(3,1)}(N)-N/2$ values at $N=100,1000,4096,10000,16384,65536$ are $4,-18,24,50,0,-88$.

The first carry vector is $t(0),t(1),t(2)=(1,-1,-1)$. Therefore
$$
R(3,0,K)-R(3,2,K)=2
$$
for every $K$, matching (9). The first Newman block is
$$
(S_0(3),S_1(3),S_2(3))=(1,-1,-1), \tag{36}
$$
and direct splitting gives
$$
(S_0(6),S_1(6),S_2(6))=(2,-2,0).
$$
For the unsigned matrix in (35), multiplication by $(2,0,-2)^T$ gives $(1,0,-1)^T$. The verifier uses twice the unsigned kernel, so its multiplication returns $(2,0,-2)^T$ for the same vector. This is (23) with $f_1=(-1,0,1)^T$ after rescaling the vector by $-2$. For the cyclotomic identity at order nine, the orbit is $(1,2,4,8,7,5)$ and the only nonzero coefficients in (31) are $+1,-1,+1$ at powers $0,3,6$ of $z$. The routines carry_matrix, newman, and cyclotomic_certificate check these signed entries directly.

## Appendix C. Reproducibility record

The JSON report is deterministic for every accepted seed. Seed 0 and seed 17
produce the same SHA-256 digest. The figure renderer uses integer plot
coordinates and writes 300 dpi PNG files. The archive is flat, so extracting
it into a supplement directory restores the executable files and figures
without an extra directory level.
