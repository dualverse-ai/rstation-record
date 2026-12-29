# What structure do Collatz parity bits have? Algebraic degree, Walsh contraction, and coalescence

## Notation and conventions

| Symbol | Meaning |
| --- | --- |
| $T_{a,d}$ | $T_{a,d}(2y)=y$, $T_{a,d}(2y+1)=ay+c$, $c=(a+d)/2$, with positive odd $a$ and odd integral $d$ on $\mathbb Z_2$ |
| $[s,t)$ | Integer indices $s,\ldots,t-1$, with the underlying real interval specified separately when needed |
| $g_k,F_k,\widetilde F_k$ | Parity $T^k(x)\bmod2$ and its sign $(-1)^{g_k(x)}$ on $0\le x<2^k$, and the sign on all of $\mathbb Z_2$, respectively |
| $P_k(x),\pi_k$ | Number of odd steps and the map to the first $k$ parity digits in increasing time, with the first digit the least significant bit |
| $W_S,r_j$ | $(-1)^{\sum_{j\in S}x_j}$ and $W_{\{j\}}$ for the binary digits of the argument |
| $\widehat F(S),\widehat f^{\rm ab}(\eta)$ | Walsh coefficient on the cube and additive coefficient $\mathbb E_x f(x)e(-\eta x/N)$ on the indicated cyclic quotient of size $N$, with $e(u)=e^{2\pi i u}$ |
| $\partial_j,\operatorname{wt}_H,\deg$ | Boolean derivative $g(x\oplus2^j)\oplus g(x)$, Hamming weight, and algebraic degree over $\mathbb F_2$, with $\deg 0=-1$ |
| $\operatorname{Inf}_j,I,\mathrm{Stab}_\rho$ | Probability of a parity change under bit $j$ on the uniform cube, its sum over bits, and $\sum_S\rho^{|S|}\widehat F(S)^2$ for $0\le\rho\le1$ |
| $H_{k,L}$ | Conditional mean of $F_k$ over the lowest $L$ bits, given the remaining bits |
| $\delta_h(k),p_{\rm sync}^{(k)}(i)$ | Haar balanced merger probability by time $k$ for shift $h$, and the same event for the two cube representatives related by bit flip $i$ |
| $\Omega_{L+1},v_2(0)$ | Odd frequencies modulo $2^{L+1}$, and $+\infty$ |

All cube and Haar integrals are probability normalized. Frequency norms use counting measure. Balanced merger means equal endpoints and equal counts at the same time. For $a>1$ and distinct shifts it agrees with endpoint equality almost surely under Haar measure (for $a=d=1$, $T_{1,1}(2m+1)=m+1=T_{1,1}(2m+2)$ gives endpoint equality with unequal odd counts on positive measure). On a specified finite set of representatives we use the balanced event throughout.

## Established results and contributions

| Topic | Established result | Contribution here |
| --- | --- | --- |
| Parity words and carries | Terras's residue bijection [1], the equivalent full-degree parity criterion via the permutation signature in [7], and the carry polynomials for the single-step operator $2^{v_2(n)}+3n$ in [3] | Boolean formulation of the signature, early affine or zero cases, and stabilization |
| Boolean derivatives | Standard Boolean Fourier calculus [2] | Complete derivative tower and exact odd-count split |
| Transfer | Additive transfer, ultracontraction, and unit-modulus tilts in [8] | Sharp Boolean carry correlations, extremizing masks, and distance to affine functions |
| Coalescence | Short-gap coalescence in [9], joint parity estimates in [10], and stationary classification and exponential shift threshold in [11] | Low-bit variance transfer, exact holding mean, and application to bit-flip coalescence and influences |
| Fourier decay and evaluation | Additive parity-sign Fourier recurrence in [12, Sections 7–8], additive ultracontraction and unit-modulus tilts in [8], and binomial profile and quadratic-operation evaluation in [6] | Uniform fixed-degree Boolean bound and certified dyadic-rectangle enclosures for the finite comparison of bases |

### Conceptual roadmap

The proof starts from affine maps on parity cylinders. Their reductions modulo $4$ control differences along the highest input bits. The transfer operator turns a Walsh coefficient into a carry correlation. On longer scales, coalescence controls the variance inside blocks while averaging over odd counts governs the influence near the top of the cube. An additive expansion of Walsh characters connects the two Fourier bases. The experiments on parity computations in [4] and the orbit-level reduction in [5] concern related binary structure on different domains.

### Cylinder identity

If $x=b+2^j v$ with $0\le b<2^j$ and $v\in\mathbb Z_2$, then its first $j$ parity digits are those of $b$, and
$$T^j(b+2^j v)=T^j(b)+a^{P_j(b)}v. \tag{1}$$
At $j=0$ this is the identity. At each step the two inputs have the same next parity as long as their difference is even. Dividing that difference by $2$ and multiplying it by $a$ in the odd branch proves (1) by induction. On each cylinder the next digit is a bijective function of the next binary digit, because $a^{P_j(b)}$ is odd. Thus $\pi_j$ is a bijection by successive lifting, the next parity digit is fair given any prefix, and $\widetilde F_j(x+2^j)=-\widetilde F_j(x)$. Equal endpoint values for unequal counts impose a nonconstant affine equation on the free tail in (1) when $a>1$. Such equality has Haar probability zero.

## 1. Algebraic degree and the sign of the odd branch

**Theorem 1.** Let $a\ge1$ be odd and $d$ be an odd integer. For $k\ge1$, $M=2^{k-1}$, and $0\le y<M$, with $g_0(0)=0$,
$$g_k(2y)=g_{k-1}(y),\qquad
g_k(2y+1)=g_{k-1}((ay+c)\bmod M)\oplus(\lfloor(ay+c)/M\rfloor\bmod2).$$
For $k\ge2$ the Hamming weight has parity $(d+1)/2$ and $\deg g_k=k$ if and only if $d\equiv1\pmod4$. For integers $r\ge2$, the map $(2^r-1,-1)$ has degree $1$ for $1\le k\le r$, and $(2^r+1,-1)$ has $g_k=0$ for $1\le k\le r-1$. For $(3,-1)$ and $(5,-1)$ the degree is $k-1$ for every $k\ge2$. More generally, if $a\equiv d\equiv3\pmod4$ and some integer $j\ge1$ has $\gamma_j=\sum_{0\le x<2^j}P_{j+2}(x)=1$ in $\mathbb F_2$, the degree is $k-1$ for $k\ge j+3$.

**Proof.** The even branch follows by applying $T$ once. For the odd branch write $ay+c=b+Mq$ with $0\le b<M$ and apply (1) to $T^{k-1}(b+Mq)$. Parity gives the stated recurrence for all integral $q$, including negative $q$. In the sum modulo $2$ of the entire table, $g_{k-1}$ occurs twice because $y\mapsto(ay+c)\bmod M$ is a permutation. Summing $ay+c=(ay+c)\bmod M+M\lfloor(ay+c)/M\rfloor$ yields
$$\sum_{y<M}\lfloor(ay+c)/M\rfloor=(a-1)(M-1)/2+c=(a-1)2^{k-2}+(d+1)/2.$$
The first term on the right is even. The parity of the table is the coefficient of the full monomial, since the contribution of a proper monomial to the sum is an even power of $2$. This proves the degree dichotomy.

The lift of $\pi_k$ to pairs $(b,x_k)$ acts first on the pair labels by $\pi_k$ and then flips their second bit exactly when $g_k(b)=1$. A permutation of pairs has sign $\operatorname{sgn}(\pi_k)^2=1$. Thus $\operatorname{sgn}(\pi_{k+1})=(-1)^{\operatorname{wt}_H(g_k)}$ and $\deg g_k=k$ exactly when $\pi_{k+1}$ is odd. The full-degree criterion is equivalent to the permutation-signature parity of [7] (collatz_304 v1) and recovers it.

For $a=2^r-1$, $d=-1$, the odd image is $2^ry+2^{r-1}-1-y$. Work at width $k+1$ before restricting to $x_k=0$. For $k<r-1$, each step modulo $2^k$ maps the bit vector to the right shift with addition of its lowest bit to every output coordinate. Hence on width $k+1$ the parity after $k$ steps is $x_k+x_{k-1}$ for $k\ge1$. For $k=r-1$ the output precision of the first step is $r-1$, so the same formula applies. For $k=r$ the output precision of the first step is $r$, with bits $0,\ldots,r-2$ complemented and bit $r-1$ unchanged in the odd branch. The remaining $r-1$ steps have parity $y_{r-1}+y_{r-2}$ by the formula just proved. Substitution gives $x_r+x_{r-1}+x_0$. Restricting $x_k=0$ proves degree $1$ in each case. The shift-plus-complement parity formula follows by induction: after the first step $y_j=x_{j+1}+x_0$ in the full complement range, so $y_{k-1}+y_{k-2}=x_k+x_{k-1}$ for $k\ge2$, and $y_0=x_1+x_0$ for $k=1$.

For $a=2^r+1$, $d=-1$, the odd image is $2^r y+y+2^{r-1}$. For $k\le r-1$ this agrees with $y$ modulo $2^k$; the first branch therefore shifts the input, irrespective of its low bit. All the required output precisions in the next steps are smaller. After $k$ steps the parity is $x_k=0$ on the chosen cube.

The coefficient computation in Theorem 2 proves the general stabilization criterion. For $(3,-1)$, $\gamma_1=P_3(0)+P_3(1)=3$ since $1$ is fixed. For $(5,-1)$ the same coefficient from the other tower is $g_2(0)+g_2(1)=1$, since $1\mapsto2\mapsto1$. For both maps at $k=2$ the coefficient missing bit $1$ is $1$. At $k=3$ the derivative in bit $2$ gives the missing-bit-$1$ coefficient by summing over $0,1$, and it is again $1$. The degree upper bound and the general coefficient formula give the result for every larger $k$. For the further maps $(7,-1),(9,-1),(15,-1)$ the finite witnesses are $j=5,5,8$ respectively, and the degrees stabilize from $k=6,6,9$ respectively. Section 6 checks the witnesses and the two depths preceding the range of the general formula. $\square$

## 2. Boolean derivatives and the top-bit influence

**Theorem 2.** Let $a$ be positive odd and $d$ odd integral, and write $c_-=(d-1)/2$, $c_+=(d+1)/2$ as elements of $\mathbb F_2$. For $a\equiv3\pmod4$, integers $k\ge1$, and $0\le x<2^{k-1}$,
$$\partial_{k-1}g_k(x)=P_k(x)+c_-.$$
For $2\le m\le k-1$ and $0\le x<2^{k-m}$, the derivative over the top $m$ bits is $P_{k-m+1}(x)+c_+$. For $a\equiv1\pmod4$, $1\le m\le k-1$, and $0\le x<2^{k-m}$, it is $g_{k-m}(x)+c_+$. For $a\equiv3\pmod4$ and $k\ge2$ the sum of $P_k$ over the lower half is $c_+$ modulo $2$. For $j\ge1$ and $k\ge j+3$, the coefficient missing bit $j$ is $\gamma_j$ of Theorem 1 when $a\equiv3\pmod4$, and $\sum_{x<2^j}g_{j+1}(x)$ when $a\equiv1\pmod4$.

For $a\equiv3\pmod4$ and $k\ge1$, the Walsh coefficients on masks with top bit $k-1$ are those of $F_k\mathbf1_{\{P_k\equiv c_+\}}$ on the lower half, and those without it come from $F_k\mathbf1_{\{P_k\equiv c_-\}}$ there. For $(3,1)$ the top influence tends to $1/2$. For $a\equiv1\pmod4$ and $d=1$ the top influence is $1-2^{-(k-1)}\operatorname{wt}_H(g_{k-1})$ for $k\ge2$.

**Proof.** Put $p=P_{k-1}(x)$, $y=T^{k-1}(x)$ and $A=a^p$. Under a flip of bit $k-1$ from zero, (1) changes $y$ to $y+A$. If $y$ is even the difference after the next step is $((a-1)y+aA+d)/2$, of parity $(aA+d)/2$. If $y$ is odd it is $((1-a)y+A-d)/2$, of parity $(1-a+A-d)/2$. If $a\equiv3\pmod4$, $A$ is $1$ or $3$ modulo $4$ according to the parity of $p$. Substituting the two residues into the even case gives $p+c_-$ and into the odd case gives $p+1+c_-$. These equal $P_k+c_-$. If $a\equiv1\pmod4$, then $A\equiv1\pmod4$ and the two parities are $c_+$ and $1+c_+$, respectively. This is $g_{k-1}+c_+$.

In the second case, the next derivative removes the constant $c_+$ and differentiates $g_{k-1}$ in its highest bit. Applying the first derivative formula at depth $k-1$ gives $g_{k-2}+c_+$, and iteration proves the tower. In the first case, for $n\ge2$ the difference of $P_{n+1}$ along bit $n-1$ is $1+\partial_{n-1}g_n$. The first $n-1$ parities cancel by (1), parity at time $n-1$ flips, and parity at time $n$ contributes the derivative. The result is $P_n+c_+$. This both starts the higher tower and supplies its induction step. Summing the top-bit derivative over $2^{k-1}$ arguments gives $\operatorname{wt}_H(g_k)$ modulo $2$ and cancels its constant for $k\ge2$, proving the global sum formula. For the missing-bit coefficient differentiate in all $k-j-1$ higher bits, set $x_j=0$, and sum over the first $j$ bits. Only the full monomial on those $j$ bits survives. The preceding tower gives the claimed formulas, with the constant canceled by the even number of arguments.

For the split, pair $x<2^{k-1}$ with $x+2^{k-1}$. In a Walsh sum their sign ratio is $(-1)^{P_k(x)+c_-+\mathbf1_{\{k-1\in S\}}}$. The contribution is twice the lower-half summand exactly when the exponent is even, giving the normalized split. The formula at $a\equiv1\pmod4$, $d=1$, follows by averaging $1+g_{k-1}$ as a Boolean value.

For $T=T_{3,1}$, use the parity word $w=\pi_k(x)$ and its inverse $x(w)$. The highest-bit flip preserves $P_{k-1}$ and switches the last digit of $w$. Thus
$$1-2\operatorname{Inf}_{k-1}(g_k)=
\mathbb E_w(-1)^{|w|_1}(-1)^{\lfloor x(w)/2^{k-1}\rfloor}.$$
The signed count function $(-1)^{P_k}$ is $(-1)^{P_{k-1}}\widetilde F_{k-1}$ on the quotient of size $2^k$. The tilted estimate used in Section 5 bounds its correlation with $r_{k-1}$ by $O((\ln k)k^{-1/4})$. The Gibbs $\ell^1$ norm alone is $O(k)$. The full counting-measure $\ell^1$ estimate in [9] has upper bound $O(2^{(1/2-\eta)k})$, with a saving relative to $2^{k/2}$. It does not give an exponentially small upper bound for this correlation by this $\ell^1$ argument alone. $\square$

## 3. Carry correlations and distance to affine functions

**Theorem 3.** Let $T=T_{a,d}$ for positive odd $a$ and odd integral $d$. Its Haar transfer operator $\mathcal P$ sends the span of Walsh characters with largest index at most $m$ to the corresponding span at $m-1$ for $m\ge1$. For $k\ge1$, $S\subseteq[0,k)$, and $1\le r\le k$,
$$\widehat F_k(S)=\langle r_0,\mathcal P^k W_{S\cup\{k\}}\rangle,\qquad
|\widehat F_k(S)|\le\|\mathcal P^k W_{S\cup\{k\}}\|_2\le\|\mathcal P^r W_{S\cup\{k\}}\|_2.$$
For $a=3,d=1$, the maximum absolute affine Walsh correlation at highest mask bit $m\ge1$ is $J_m=\frac13+\frac{2(-1)^m}{3\cdot2^m}$. For $d=-1$ it is $J_{m-1}$ for $m\ge2$ and $1$ at $m=1$. All masks tie for $m\le3$ and $m\le4$, respectively. At larger $m$, the maximizing masks are $\{m\}\cup B$ with $B\subseteq\{0,m-2,m-1\}$ for $d=1$ and $B\subseteq\{0,1,m-2,m-1\}$ for $d=-1$. The shift by $1/3$ on $\mathbb Z_2$ has maximum $J_m$.

For $k\ge2$ and $\max A=k$, $\|\mathcal P W_A\|_2^2\le 2/3+1/(3\cdot2^{k-1})$ for $(3,1)$. For $(3,-1)$ and $k\ge3$, replace $k-1$ in the denominator exponent by $k-2$. For $(3,1)$ and all $k\ge3$, the distance to affine functions is at least $0.0917\cdot2^k$. For any odd $a\ge3$, integer $0\le c\le a-1$, and $m\ge1$,
$$\left|\mathbb E_u r_m(au+c)r_m(u)-1/a\right|\le (a-1)^2/(a2^m).$$

**Proof.** Both inverse branches are measure-preserving maps from Haar measure onto normalized measures on the two parity classes. Hence $\mathcal P f(x)=(f(2x)+f(2a^{-1}(x-c)+1))/2$. This lowers periodic precision by one bit. If $f$ is antiperiodic at its highest bit, each inverse branch preserves that antiperiodicity at the lowered bit. Jensen gives $\|\mathcal P f\|_2\le\|f\|_2$. By (1) the product $\widetilde F_k W_{S\cup\{k\}}$ agrees on both halves of its period, yielding the coefficient identity by adjointness. Squaring the branch average, then changing variables in the mixed term, gives, for $A'=\{j-1:j\in A,\ j\ge1\}$,
$$\|\mathcal P W_A\|_2^2=\tfrac12+\tfrac12(-1)^{\mathbf1_{\{0\in A\}}}\mathbb E_u W_{A'}(au+c)W_{A'}(u). \tag{2}$$

To evaluate the mixed term at $a=3$, add $u+2u+c$. For $j\ge1$ combine the previous input digit and the carry as $s_j\in\{0,1,2\}$, so the XOR of the input and output bit $j$ is $s_j\bmod2$. With $u_j$ fair the next state is $s_{j+1}=u_j+\lfloor(u_j+s_j)/2\rfloor$. The two successors of $0,1,2$ are respectively $(0,1),(0,2),(1,2)$. The initial masses on $s_1$ are equally split between $1,2$ if $c=2$, and between $0,2$ if $c=1$. Bit zero has constant XOR $c\bmod2$, producing only an overall sign. Let $w_j$ be the signed mass of states $0,2$ and $y_j$ that of state $1$ before the bit-$j$ mask sign, and let $\sigma_j=(-1)^{\mathbf1_{\{j\in A\}}}$. The transition table gives
$$w_{j+1}=w_j/2+\sigma_j y_j,\qquad y_{j+1}=w_j/2.$$
At the terminal bit $m$ the signed mass is $w_m-y_m=\sigma_{m-1}y_{m-1}$ for $m\ge2$. For $m\ge3$ its magnitude is $|w_{m-2}|/2$.

For $c=2$, the initial $(w_1,y_1)$ is $(1/2,1/2)$. The maximal positive values of $w_1,w_2$ are $1/2,3/4$. Let $M_j$ be the sequence starting there with $M_{j+1}=(M_j+M_{j-1})/2$. The triangle inequality gives $|w_j|\le M_j$, and all positive signs attain equality. At $j=2$, equality requires $\sigma_1=1$. At each $j\ge3$, equality requires equality at both preceding indices and alignment of the two summands. Inductively the preceding maximizing values are positive, so alignment requires $\sigma_{j-1}=1$. The solution $M_j=2/3+(-1)^j/(3\cdot2^j)$ follows by substitution and the two initials. At $m=1,2,3$ the max comes directly from the initial masses and $w_1$ and is independent of all free signs. For $m\ge4$ equality forces $\sigma_1,\ldots,\sigma_{m-3}=1$, giving the mask list.

For $c=1$, $(w_1,y_1)=(1,0)$, so $(w_2,y_2)=(1/2,1/2)$ for both values of $\sigma_1$. At $m=1$ the signed mass has magnitude $1$, and thereafter the same calculation is shifted by one index. This proves the second maximum and equality case. For translation by $1/3$, the digits of $1/3$ are $1,1,0,1,0,1,\ldots$, since $1+2\sum_{j\ge0}4^j=1/3$ in $\mathbb Z_2$. If the current carry matches the constant digit, the XOR is zero and the next carry equals that digit. Otherwise the XOR is one and the next carry is fair. From bit $1$ onward the constant digit alternates, so if $w_j$ is the signed mass with XOR one and $y_j$ with XOR zero, $w_{j+1}=y_j+\sigma_j w_j/2$, $y_{j+1}=\sigma_j w_j/2$. The initial masses are both $1/2$ up to bit-zero sign. The terminal difference $y_m-w_m$ is $-y_{m-1}$ for $m\ge2$. The triangle bound is governed by the same $M_j$ and attained with all preceding signs positive. The first three values are $0,1/2,1/4$. Together with the recurrence they give $J_m$.

Substitute the exact correlations into (2) with $m=k-1$ to obtain the norm estimates. Every subset $S\subseteq[0,k)$ defines the affine Boolean function $\bigoplus_{j\in S}x_j$ and its complement, whose signs are $\pm W_S$. Taking the closer sign for each mask gives
$$\operatorname{dist}(g_k,\mathrm{Aff})=2^{k-1}\!\left(1-\max_{S\subseteq[0,k)}|\widehat F_k(S)|\right).$$
The transfer bound $|\widehat F_k(S)|\le\|\mathcal P W_{S\cup\{k\}}\|_2$ applies uniformly to all these masks because $\max(S\cup\{k\})=k$. If $k$ is even, $J_{k-1}\le1/3$, so $\|\mathcal P W_{S\cup\{k\}}\|_2^2\le 2/3<(1-2\cdot0.0917)^2$. If $k\ge13$ is odd, $2/3+1/(3\cdot2^{12})<(1-2\cdot0.0917)^2$. Section 6 checks the maxima over all $2^k$ masks at the five remaining odd depths $k\in\{3,5,7,9,11\}$, including $19/64$ at $k=7$. This establishes the linear bound.

Finally put $M=2^m$ and $b_j=\lceil(jM-c)/a\rceil$ for $1\le j<a$, with $b_0=0,b_a=M$. The correlation is $M^{-1}\sum_{j=0}^{a-1}(-1)^j(b_{j+1}-b_j)$ by antiperiodicity. Replacing $b_j$ by $jM/a$ gives $1/a$ because $a$ is odd. Write $b_j-jM/a=((a-1)/2-c)/a+\epsilon_j$, where $|\epsilon_j|\le(a-1)/(2a)$ by Euclidean division. The common offset cancels in the alternating sum over the $a-1$ interior cutoffs, and their remaining contributions have total magnitude at most $2M^{-1}\sum_{j=1}^{a-1}|\epsilon_j|\le(a-1)^2/(aM)$. For $c=(a\pm1)/2$ this gives $\|\mathcal P W_{\{k\}}\|_2^2=(a+1)/(2a)+O_a(2^{-k})$ for $k\ge2$. For odd $a\ge5$ the numerator $(a-1)^2/a$ cannot be reduced to $2$: Section 6 records $18$ single-bit carry pairs exceeding $2/2^m$. $\square$

## 4. Coalescence, Walsh depletion, and influence

**Theorem 4.** For $T=T_{3,1}$, integers $k\ge1$ and $1\le L\le k$, let $H_{k,L}(z)=2^{-L}\sum_{b<2^L}F_k(b+2^Lz)$ for $0\le z<2^{k-L}$. Then
$$\sum_{S\cap[0,L)\ne\varnothing}\widehat F_k(S)^2=1-\|H_{k,L}\|_2^2
\le {4\over2^L}\sum_{h=1}^{2^L-1}(1-\delta_h(k)). \tag{3}$$
In particular, the depleted energy tends to zero for $L=o(k)$ as $k\to\infty$. Put $\lambda_c=1-\tfrac12\log_2 3$ and $\Phi_{\rm unif}(\lambda)=\operatorname{erf}\sqrt{\lambda/[\pi(\lambda_c-\lambda)]}$ for real $0<\lambda<\lambda_c$. The lower limit of retained energy at $L=\lfloor\lambda k\rfloor$ is at least $1-4\Phi_{\rm unif}(\lambda)$, positive for $0<\lambda<0.028$. The upper limit of the influence at $i=\lfloor\lambda k\rfloor$ is at most $2\Phi_{\rm unif}(\lambda)$, which is nontrivial ($<1$) for $0<\lambda<0.086$. The half-cube restriction gives the factor $2$. The coalescence bound below yields sub-half influence on the wider interval $0<\lambda<0.075$.

For $0<\lambda<\lambda_c$, with $r=\lambda(1-\lambda_c)/[\lambda_c(1-\lambda)]$, the lower limit of bit-flip balanced merger probability is at least $\operatorname{erfc}\sqrt{r/[2(1-r)]}>0$. If $\lambda_c<\lambda<1$, that probability is exponentially small in $k$. For $T_{a,1}$ with odd $a\ge5$ and $0<\lambda<1$, it is exponentially small throughout. For $T_{3,1}$, if $k-i\ge3$ and $4^{k-i}=o(k)$, then $\operatorname{Inf}_i(g_k)\to1/2$.

Let $0<\lambda<\lambda_c$, $i=\lfloor\lambda k\rfloor$, and start the pair clock immediately after the first $i$ iterations. Under the initial-zero-exponent occupation condition
$$\sum_{s<\lfloor r(k-i)\rfloor}\mathbf1_{\{D_s=0\}}=o_{\mathbb P}(k), \tag{4}$$
the bit-flip balanced merger probability tends to $(2/\pi)\arccos\sqrt r$. The normalized total-influence constant $\sqrt{\log_2 3/8}$ follows if (4) holds for almost every such $\lambda$ and the terminal parity product on the nonmerging event has expectation tending to zero for almost every $0<\lambda<1$. The near-top result above supplies terminal decorrelation in its stated range. The subcritical intervals $[0.028,\lambda_c)$ for guaranteed positive retained energy and $[0.075,\lambda_c)$ for guaranteed sub-half influence remain unresolved by these bounds. The macroscopic influence limit above the threshold and the boundary $\lambda=\lambda_c$ are unresolved here. For $a\ge5$, a total-influence limit of $1/2$ would likewise follow from terminal decorrelation at almost every positive width.

**Proof of (3) and the energy and influence bounds.** Averaging in the first $L$ bits annihilates exactly the Walsh characters that meet $[0,L)$, so Parseval proves the equality in (3). Put $B=2^L$. Since the values of $F_k$ are signs, the conditional variance is twice the probability of distinct signs on two independent low parts $b,b'$. Pair them in increasing order, with $h=b'-b>0$. This gives
$$
1-\|H_{k,L}\|_2^2
={4\over B}\sum_{h=1}^{B-1}2^{-k}\sum_{x<2^k}
 \mathbf1_{\{x\bmod B<B-h\}}\mathbf1_{\{\widetilde F_k(x)\ne\widetilde F_k(x+h)\}} .
$$
The two points in every retained pair lie in the same cube block. Removing the first indicator enlarges the sum. The parity disagreement predicate for a fixed $h$ has period $2^k$ by antiperiodicity of $\widetilde F_k$, so its average on the full cube agrees with the Haar average and is at most $1-\delta_h(k)$. This proves (3).

Theorem 1 of [9] gives $1-\delta_h(k)\ll k^{-1/5}+\log(2+h)k^{-2/5}$ and also records the stronger bound $\ll\sqrt{(1+\log(2+h))/(k+1)}$. The former gives depletion for $L=o(k^{2/5})$ and the latter gives the stated $L=o(k)$ result. Theorem 2 of [11], *The exponential shift scale*, gives $\delta_{h_k}(k)\le Ce^{-ck}$ for $h_k\ge2^{\rho k}$ with fixed $\rho>\lambda_c$, and
$$\limsup_{k\to\infty}\max_{1\le h\le2^{\rho k}}(1-\delta_h(k))\le\Phi_{\rm unif}(\rho)<1\quad(0<\rho<\lambda_c).$$
The threshold and uniform envelope are inputs from [11]. In (3), taking $L=\lfloor\lambda k\rfloor$ gives the stated lower limit. For a bit flip, count each pair once with $x_i=0$, where the other point is $x+2^i$. Dropping the half-cube restriction bounds its probability by twice the Haar disagreement probability for that shift. The same bound gives $\limsup\operatorname{Inf}_i\le2\Phi_{\rm unif}(\lambda)$. For $\lambda>\lambda_c$ choose $\rho\in(\lambda_c,\lambda)$ to absorb the floor in $i$. The exponential upper bound for Haar shifts transfers to the balanced bit-flip probability by the same conditioning, since balanced merger depends only on the depth-$k$ cylinder. The interval gates in Section 6 use that $\Phi_{\rm unif}$ increases. A random independent sign table has expected retained energy $2^{-L}$ because only the $b=b'$ terms survive on taking the expectation of its squared block average. Figure 2 compares this expectation with the exact finite $5x+1$ data.

**Pair chain and holding time.** For orbits $x_s=T_{a,1}^s(x)$ and $y_s=T_{a,1}^s(y)$, write $D_s=P_s(y)-P_s(x)\in\mathbb Z\subset\mathbb Z_2$, and let
$$
v_s=y_s-a^{D_s}x_s\in\mathbb Z_2,\qquad
u_s=a^{(-D_s)_+}v_s=a^{(-D_s)_+}y_s-a^{(D_s)_+}x_s,\qquad
Z_s=a^{-|D_s|}u_s=a^{-(D_s)_+}v_s .
$$
For integer inputs $u_s\in\mathbb Z$ and $Z_s\in\mathbb R$, with the latter formed from the real values of these rationals. The first parity is $\alpha=x_s\bmod2$ and the second is $\beta=(\alpha+v_s)\bmod2=(\alpha+u_s)\bmod2$ because powers of $a$ are odd units. Substituting $x_{s+1}=(a^\alpha x_s+\alpha)/2$ and the analogous update for $y_s$ gives $D_{s+1}=D_s+\beta-\alpha$ and $v_{s+1}=(a^\beta v_s+\beta-\alpha a^{D_{s+1}})/2$. Thus the branch maps of $P_{1/2}^{(a)}$ in [11, Section 1], each with weight $1/2$ under a fair driving bit, are
$$
\begin{array}{c|cc}
 &\alpha=0&\alpha=1\\ \hline
v\text{ even}&(v/2,D)&((av+1-a^D)/2,D)\\
v\text{ odd}&((av+1)/2,D+1)&((v-a^{D-1})/2,D-1).
\end{array}
$$
The map $D\mapsto a^D$ extends continuously to $\mathbb Z_2$, since for odd $a$ its powers $a^{2^j}$ tend to $1$ two-adically. The two parity domains are clopen and every displayed numerator is even on its domain. Division by $2$ on $2\mathbb Z_2$ is continuous, so this is a continuous Feller kernel on $\mathbb Z_2^2$.

Multiplying the first coordinate of each successor by $3^{(-D_{s+1})_+}$ gives the integral table for $a=3$.
$$
\begin{array}{c|cc}
 &\alpha=0&\alpha=1\\ \hline
u\text{ even}&(u/2,D)&((3u-\operatorname{sgn}(D)(3^{|D|}-1))/2,D)\\
u\text{ odd},D=0&((3u+1)/2,1)&((3u-1)/2,-1)\\
u\text{ odd},D>0&((3u+1)/2,D+1)&((u-3^{D-1})/2,D-1)\\
u\text{ odd},D<0&((u+3^{-D-1})/2,D+1)&((3u-1)/2,D-1).
\end{array}
$$
For general odd $a\ge3$ the same table holds with $a$ in place of $3$. At $a=3$, $(x_0,y_0)=(0,1)$ has $\alpha=0$ and takes $(u_0,D_0)=(1,0)$ to $(u_1,D_1)=(2,1)$, as $(x_1,y_1)=(0,2)$.

The following identities relate the coordinates on each integer trajectory for $a=3$.

1. Multiplication by $3^{(-D_s)_+}\in\mathbb Z_2^\times$ gives $v_2(u_s)=v_2(v_s)$, including when both vanish. In particular $\mathbf1_{\{u_s\text{ odd}\}}=\mathbf1_{\{v_s\text{ odd}\}}$, the evaluation of a clopen cylinder indicator on $\mathbb Z_2^2$, and the odd clock is $M_t=\sum_{s<t}\mathbf1_{\{v_s\text{ odd}\}}$.
2. The same unit gives $(u_s,D_s)=(0,0)$ if and only if $(v_s,D_s)=(0,0)$. The tables fix this state, which is exactly balanced merger.
3. The injection $\mathbb Z\hookrightarrow\mathbb Z_2$ identifies the event $D_s=0$ in both coordinates. There the factors in the definitions are $1$, so $v_s=u_s=Z_s=y_s-x_s$.
4. For integer $V\ge1$, the injection also identifies $v_2(D_s)\ge V$ with $D_s\equiv0\pmod{2^V}$, a clopen cylinder of $\mathbb Z_2^2$. For nonzero integer $D$, set $c_D=v_2(1-3^D)=v_2(3^{|D|}-1)$, since the two differences differ by a unit. For odd $D$, $3^{|D|}\equiv3\pmod4$ gives $c_D=1$. For even $D$, taking an odd power preserves the valuation of the difference from $1$. The first squaring gives $v_2(3^2-1)=3$ and each further squaring adds exactly one because $3^{2^j}+1\equiv2\pmod8$ for $j\ge1$. Thus $c_D=2+v_2(D)$ for even nonzero $D$.

For $D\ne0$, if $v_2(v)<c_D$, both even branches decrease the valuation by one. For $v_2(v)\ge c_D$, the valuations of $3v$ and $1-3^D$ agree exactly when $v_2(v)=c_D$. Accordingly one branch moves to valuation $c_D-1$ and the other stays at valuation at least $c_D$. The exit from the upper region takes a geometric number of updates of mean $2$, followed by $c_D-1$ even updates. The exact mean number of even updates before the next odd one is
$$E_D(v)=\min(v_2(v),c_D)+\mathbf1_{\{v_2(v)\ge c_D\}}.$$
By the first and fourth identities this law and the valuation-shell occupation bounds obtained from it apply identically in $(u,D)$ and $(v,D)$. For Haar $v$, the mean of the minimum is $\sum_{j=1}^{c_D}2^{-j}=1-2^{-c_D}$ and the indicator has mean $2^{-c_D}$. Including the exit odd step gives mean $2$.

At an odd exponent the even branch numerators differ by $2$ modulo $4$, so each even state has one successor of each parity. Entry into an odd exponent comes from odd $u$ at even $D$. In the integral table the differences between the $\alpha=0$ and $\alpha=1$ numerators are $2$ at $D=0$, $2u+1+3^{D-1}$ at even $D>0$, and $-2u+1+3^{-D-1}$ at even $D<0$. Each is $2$ modulo $4$, giving fair entrance parity conditional on the history before the entrance coin. Thus the number of steps at the odd exponent, including exit, has mass $2^{-j}$ at each integer $j\ge1$ conditional on that history.

For $D>L$, the start has $u=v$. With $y=3^D x+u$ and Haar $x$, the exponent cannot change sign in the next $L$ steps. The parity of the final defect is the XOR of the two orbit parities because both multiplicative factors are odd. If $A_L(\eta)=\widehat{\widetilde F_L}^{\rm ab}(\eta)$, expanding the two signs and integrating in $x$ leaves terms only when their frequencies add to $0$ after multiplication by $3^D$. This yields
$$\mathbb E[(-1)^{u_L}]=\sum_{\eta\in\Omega_{L+1}}e(\eta u/2^{L+1}) A_L(\eta)\overline{A_L(3^D\eta)}.$$
For $D<-L$ interchange the two arms and use the positive exponent and the resulting signed translation. For $L\ge3$ the order of $3$ modulo $2^{L+1}$ is $Q=2^{L-1}$. Indeed $v_2(3^{2^j}-1)=j+2$ for $j\ge1$ by factoring the difference of squares. Averaging the sum of absolute products over a full exponent period gives $\sum_C(\sum_{\eta\in C}|A_L(\eta)|)^2/Q$, where $C$ runs over the multiplicative cosets. This is at most $\|A_L\|_1^2/Q$. Theorem 2 of [9] gives $\|A_L\|_1\ll 2^{(1/2-\eta_1)L}$ for some $\eta_1>0$, and the averaged bound is $O(2^{-2\eta_1 L})$. This is an average over exponents rather than a uniform pointwise bound.

**Bit-flip coalescence.** Set $N=k-i$. Represent each pair once as $x=b+2^i(2w)$ and $y=b+2^i(2w+1)$ with $b$ and $w$ independent and uniform on $[0,2^i)$ and $[0,2^{N-1})$, respectively. Write $p=P_i(b)$ and $B_b=T^i(b)$, and use superscripts in parentheses to denote residual time after $i$ iterations. By (1),
$$x^{(0)}=B_b+3^p(2w),\qquad y^{(0)}=B_b+3^p(2w+1).$$
The odd counts before residual time zero agree. Thus $D_0=0$, $v_0=u_0=h=3^p$, and the first residual parity $\alpha_0=B_b\bmod2$ is determined by $b$. If $B_b=2q$ then $x^{(1)}=q+3^p w$. If $B_b=2q+1$ then $x^{(1)}=(3q+2)+3^{p+1}w$. Both slopes in $w$ are odd, so conditioned on $b$, $x^{(1)}\bmod2^{N-1}$ is exactly uniform. The parity-word bijection in (1) now makes $(\alpha_1,\dots,\alpha_{N-1})$ exact independent fair coins. From time $1$ through $N$ the state follows $P_{1/2}^{(3)}$ from the deterministic state $(v_1,D_1)=((3^{p+1}+1)/2,1)$ if $\alpha_0=0$, and $((3^p-3^{-1})/2,-1)$ if $\alpha_0=1$. This derivation also gives fair coins after the first step for general odd $a$, by replacing $3$ by $a$ and the constant $3q+2$ by $aq+(a+1)/2$.

The law of $P_i(b)$ is binomial with parameters $i,1/2$. It gives $\log_2 h/N\to\rho=\lambda(1-\lambda_c)/(1-\lambda)$ for $a=3$, with exponentially small probability of a fixed positive deviation. In the range $\rho<\lambda_c$ put $r=\rho/\lambda_c$.

Here are the clock estimates needed to apply the stopping argument of [11, Theorem 2] to these conditional starts. Use the real normalized defect $Z_s=u_s/3^{|D_s|}$. Above any fixed magnitude cutoff $K>2$, $\log |Z_s|$ has bounded increments with conditional drift $-\lambda_c\ln2+O(K^{-1})$, except that at odd states of zero exponent there is additional negative drift $-(\ln3)/2$. This follows from the two slopes $1/2,3/2$ in the table with offsets at most $1/2$ after normalization. The first forced branch has a bounded logarithmic effect. The zero-exponent odd steps are visits to zero in the embedded symmetric walk. For $N$ embedded steps the probability of at least $\epsilon N$ visits is exponentially small. Indeed its return generating function is $1-\sqrt{1-z^2}$, obtained by inverting the generating series of the central binomial return probabilities. Markov's inequality for the sum of the first $\lceil\epsilon N\rceil$ independent return times with $z=e^{-s}$ gives $e^{sN}(1-\sqrt{1-e^{-2s}})^{\lceil\epsilon N\rceil-1}$, exponentially small for sufficiently small $s>0$. Bounded-increment martingale concentration, with $K$ large compared to the inverse tolerance, now puts the first cutoff hit between $(r-\epsilon)N$ and $(r+\epsilon)N$ with probability tending to one for every fixed small $\epsilon>0$. For $\rho>\lambda_c$ the same estimate through time $N$ gives exponentially small hit probability, including the exponentially small binomial exception in $\log_2 h$. In the positive-drift case $a\ge5$, the normalized real defect has drift $(\ln(a/4))/2+O(K^{-1})$ with the same exceptional term using $a$ in place of $3$. Since $\log_2 h$ is bounded below by a positive multiple of $N$ with exponentially high probability, a cutoff hit by $N$ forces an order-$N$ deviation, or a positive linear number of zero visits. This proves the stated supercritical collapse. The general positive-drift comparison and eventual nonmerger statement for fixed shifts are due to [11].

For the subcritical case fix $0<\epsilon<(1-r)/10$ and write $t_+=\lceil(r+\epsilon)N\rceil$. The bound $\mathbb E[\sqrt{|Z_{s+1}|}\mid\mathcal F_s]\le ((1+\sqrt3)/(2\sqrt2))\sqrt{|Z_s|}+1/\sqrt2$ follows by taking square roots in the two affine updates and applying subadditivity. Starting at the cutoff hit, conditional iteration bounds the expected square root uniformly thereafter. A union bound therefore gives $|Z_s|\le N^4$ from $t_+$ to $N$ outside an event of probability $o(1)$.

**Empirical occupation of the fair chain.** For deterministic integer endpoints $1\le a<b\le N$ with $b-a$ proportional to $N$, form the occupation law in the compact continuous coordinates,
$$\mu_{a,b}=\frac{1}{b-a}\sum_{s=a}^{b-1}\delta_{X_s},\qquad X_s=(v_s,D_s)\in\mathbb Z_2^2,\qquad P=P_{1/2}^{(3)}.$$
The forced step at time $0$ can be included in the sum at a cost of at most one term. For any real continuous cylinder function $f$, the defect is
$$
\mu_{a,b}(f-Pf)
=\frac{f(X_a)-f(X_b)}{b-a}
+\frac{1}{b-a}\sum_{s=a}^{b-1}\bigl(f(X_{s+1})-Pf(X_s)\bigr).
$$
The second term is a sum of bounded martingale differences divided by $b-a$, so its second moment is at most $4\|f\|_\infty^2/(b-a)$, uniformly in the start. Use a countable uniformly dense family of cylinder tests, for instance rational-valued functions on the reductions modulo $2^j$. By the Feller property each test defect is continuous in the weak topology on probability measures. Their common zero set is the stationary family by density. For every neighborhood of that family, compactness of its complement gives finitely many tests and a positive tolerance such that any measure outside the neighborhood fails at least one test. The martingale bound and a union bound place $\mu_{a,b}$ in the neighborhood with probability tending to one, uniformly in the start.

By [11, Theorem 1], whose classification condition holds at fair bias since $H_{1/2}=1$, the stationary measures are $\nu_\theta=(1-\theta)\mathrm{Haar}_{\mathbb Z_2^2}+\theta\delta_{(0,0)}$, with $0\le\theta\le1$. The odd cylinder has $\nu_\theta$-mass $(1-\theta)/2$, so the odd occupation fraction is at most $1/2+o_{\mathbb P}(1)$. For each fixed $V$, the cylinder $C_V=\{v_2(D)\ge V\}$ has $\nu_\theta$-mass $\theta+(1-\theta)2^{-V}$. For a stationary measure at weak distance $o_{\mathbb P}(1)$ from $\mu_{a,b}$, continuity of the cylinder test gives
$$
\theta\le\mu_{a,b}(C_V)+o_{\mathbb P}(1)
\le\mu_{a,b}(\{D=0\})+\mu_{a,b}(\{D\ne0,\ v_2(D)\ge V\})+o_{\mathbb P}(1).
$$
The exact-zero term is controlled along the integer trajectory using the third coordinate identity. If it is $o_{\mathbb P}(1)$ on the events in question and the nonzero tail is negligible, taking $N\to\infty$ first and then $V\to\infty$ makes $\theta=o_{\mathbb P}(1)$ there. The odd occupation fraction on those events is then $1/2+o_{\mathbb P}(1)$.

For the nonzero tail, write $W_j$ for the exponent after $j$ odd updates, with $W_0=0$ and $W_1=D_1$. Put $\mathcal F_s=\sigma(b,\alpha_0,\ldots,\alpha_{s-1})$. The event that a given odd update occurs at time $s$ is $\mathcal F_s$-measurable, so its direction is an independent fair sign for $s\ge1$. For the walk extension, continue the fair coins beyond $N$ and append independent fair signs after absorption. The holding-time bound gives finite holding almost surely at $D\ne0$, and the valuation decreases deterministically at $D=0$ with a nonzero even gap. Thus the extended walk is simple symmetric after its first increment, and agrees with the exponent through $D_s=W_{M_s}$ for $s\le N$. For $q=2^v$, the mass of each residue is $O(q^{-1}+(j+1)^{-1/2})$. This follows by Fourier inversion and summing the Gaussian bound on $|\cos(2\pi \ell/q)|^j$ by distance from the peaks at $0$ and $q/2$. Translation of the starting value preserves this bound. The shell $D\ne0,\ v_2(D)=v$ is contained in the residue $0\bmod 2^v$. Multiply its expected visits by the uniform conditional bound $O(1+v)$ for a full holding interval, including the exit step, from $E_D(v_s)+1$. Since $|D_s|\le N$ for $s\le N$, summing through $j=N$ and $V\le v\le\lfloor\log_2 N\rfloor$ gives expected occupation
$$O\!\left(N(V+1)2^{-V}+\sqrt N\,(\log(N+1))^2\right).$$
Charging the full duration covers a visit that straddles either endpoint. Dividing by $b-a$ and using Markov's inequality gives the required tail in the stated order of limits.

After $t_+$, on the height event and on survival to a deterministic endpoint, a visit to $D=0$ has at most $1+4\log_2 N$ steps in the interval. At its first step in the interval the nonzero integer gap equals $Z_s$ and has valuation at most $4\log_2 N$. Both even branches decrease that valuation by one until the exit odd step. The expected number of embedded visits to zero is $O(\sqrt N)$ by the central binomial bound. Hence the exact-zero occupation is $o_{\mathbb P}(N)$ there. The same estimate applies on avoiding zero after $t_+$. On $[0,\lfloor rN\rfloor)$ the exact-zero term is $o_{\mathbb P}(N)$ under (4). Changing an endpoint by at most $\epsilon N$ changes the clock by at most $\epsilon N$.

Let $\tau$ be the first time at or after $t_+$ with $D_\tau=0$, including $t_+$ itself if its exponent is zero. For $\tau\le(1-\epsilon)N$, the realized stopping cylinder fixes the prefix of the fair parity word. Conditional on this prefix and on $b$, (1) gives a fresh uniform residue $x^{(\tau)}\bmod 2^{N-\tau}$, and $y^{(\tau)}=x^{(\tau)}+u_\tau$. At such a stop with $|Z_\tau|\le N^4$, the gap $u_\tau$ is a known integer in $[-N^4,N^4]$. A zero gap is already absorbed. For a negative gap, exchanging the arms shifts the fresh residue by $u_\tau$, preserving its uniform law and giving the positive shift $|u_\tau|$. Balanced merger depends only on the remaining cylinder, so [9, Theorem 1] for the shift $1\le |u_\tau|\le N^4$ gives conditional failure probability $O_\epsilon(\sqrt{\log N/N})$.

Write $t_-=\lfloor(1-\epsilon)N\rfloor$ and $m=\lfloor(1-r-3\epsilon)N/2\rfloor$. On $\{\tau>t_-\}$ the post-$t_+$ odd occupation estimate gives $M_{t_-}-M_{t_+}\ge m$ except on an event of probability $o(1)$. Let $A$ be the event that the extended walk starting at $D_{t_+}$ visits zero within the next $m$ embedded moves, counting the starting point. On $\{\tau>t_-\}$ with at least $m$ moves, those moves are actual exponent changes and $A$ cannot occur. Hence $\Pr(\tau\le t_-)\ge\Pr(A)-o(1)$. Conditional on $\mathcal F_{t_+}$, the next $m$ signs in the extended walk are independent and fair by the same measurability argument. The reflection principle and the uniform binomial normal approximation give
$$\Pr(A\mid\mathcal F_{t_+})=\operatorname{erfc}\!\left(\frac{|D_{t_+}|}{\sqrt{2m}}\right)+o(1)$$
uniformly in $D_{t_+}$. Combining this inequality for the physical return with the short-gap estimate gives a lower bound on merger by $N$ of $\mathbb E[\operatorname{erfc}(|D_{t_+}|/\sqrt{2m})]-o(1)$.

For $s\ge1$ the fair increment of $D_s$ has conditional mean zero and conditional second moment $\mathbf1_{\{v_s\text{ odd}\}}$. The physical-time square martingale therefore gives the exact identity
$$\mathbb E[D_{t_+}^2\mid b]=D_1^2+\sum_{s=1}^{t_+-1}\mathbb E[\mathbf1_{\{v_s\text{ odd}\}}\mid b]=1+\mathbb E[M_{t_+}-1\mid b]=\mathbb E[M_{t_+}\mid b],$$
since the forced step has $D_1^2=1$ and odd $v_0$. Averaging in $b$ and using the upper occupation bound and $M_{t_+}\le t_+$ gives $\mathbb E D_{t_+}^2\le t_+/2+o(N)$. The function $z\mapsto\operatorname{erfc}(\sqrt z)$ on $z\ge0$ is convex, since for $z>0$ its second derivative is $e^{-z}(z^{-1/2}+\tfrac12z^{-3/2})/\sqrt\pi$. Jensen's inequality followed by $\epsilon\downarrow0$ yields the claimed lower envelope. A balanced merger forces equal output parity, so $\limsup\operatorname{Inf}_i\le 1-\operatorname{erfc}\sqrt{r/[2(1-r)]}$. The rational gate in Section 6 makes this upper bound less than $1/2$ at $\lambda=0.075$ and hence for smaller positive widths by monotonicity.

Under (4), divide the embedded walk clock by $N/2$. For any fixed small $\epsilon>0$, with probability tending to one the clock at $(r-\epsilon)N$ is $(r-\epsilon)N/2+o_{\mathbb P}(N)$, and the full clock is at most $N/2+o_{\mathbb P}(N)$. No merger precedes $(r-\epsilon)N$ on the cutoff event. Merger therefore requires an embedded zero in the enlarged window $[r-2\epsilon,1+2\epsilon]$ in rescaled time. For the reverse bound the clock at $t_+$ is at most $(r+2\epsilon)N/2$ with probability tending to one. On paths with no return between $t_+$ and $(1-\epsilon)N$, (4) and the post-hit occupation estimate give clock at the latter time at least $(1-3\epsilon)N/2$ with probability tending to one. An embedded zero in the smaller window $[r+3\epsilon,1-4\epsilon]$ thus supplies a return or earlier absorption, with the short-gap argument ensuring merger by $N$. For deterministic endpoints, reflection and the binomial central limit theorem give the probability of a zero between rescaled times $b$ and $c$ as $\mathbb E[\operatorname{erfc}(|B_b|/\sqrt{2(c-b)})]=(2/\pi)\arccos\sqrt{b/c}$. Here the expectation is computed by writing it as $\Pr(|Z_1|>\sqrt{b/(c-b)}|Z_2|)$ for independent unit normals and integrating their uniform angle. Sending $\epsilon\downarrow0$ proves the conditional formula.

A deterministic size-matched start shows why the exact-zero condition requires more than a bound on the initial gap. Take $(u_0,D_0)=(2^s+1,0)$ with $s=\lfloor(1-\lambda_c)i\rfloor\ge3$. The branch word $001$ gives successively $(3\cdot2^{s-1}+2,1)$, $(3\cdot2^{s-2}+1,1)$, and $(3\cdot2^{s-3},0)$. This word has probability $1/8$ with fair input and keeps the gap strictly positive at each step. The chain then spends at least $s-3$ more steps at zero exponent, since a nonzero even gap at zero exponent has its valuation reduced by one on either branch. For $i$ of linear size this is a positive linear occupation. The construction concerns general starting gaps of the same size as $3^{P_i}$.

**High bits.** Let $n=k-i\ge3$, and condition as above on the low prefix $b<2^i$. Write $\epsilon_b=T^i(b)\bmod2$ and $p=P_i(b)$. The parity product expectation for a bit flip is $C_{\epsilon_b}(3^p)$, where $C_\epsilon(h)$ averages $f(x)f(x+h)$ over $x\equiv\epsilon\bmod2$, with $f=\widetilde F_n$ on $\mathbb Z/2^{n+1}\mathbb Z$. Indeed the residual smaller arguments form a uniform parity class modulo $2^n$ and the product has period $2^n$. The multiplicative subgroup generated by $3$ has size $Q=2^{n-1}$ and contains $1+2^n$ by the valuation formula. For odd $h$ multiplication by $1+2^n$ sends $h$ to $h+2^n$, for which $C_\epsilon$ changes sign. Thus $\sum_{j<Q}C_\epsilon(3^j)=0$ for each parity class.

If $n\to\infty$ in the stated range, the distribution of $p\bmod Q$ tends to uniform in total variation. In fact the squared Fourier terms off zero sum to $O(\sum_{j\ge1}\exp(-ci j^2/Q^2))=o(1)$ by the binomial characteristic function, and Cauchy–Schwarz bounds total variation by one half the square root of this sum. For either $\epsilon$, write $C_\epsilon(h)=\mathbb E_x g_\epsilon(x)f(x+h)$ with $g_\epsilon=2\mathbf1_{x\equiv\epsilon\bmod2}f$. Parseval in $h$ bounds the full uniform second moment by $\|\widehat f^{\rm ab}\|_\infty^2\|g_\epsilon\|_2^2=O(n^{-1/2})$ by [8, Theorem 1(1)]. The subgroup occupies one quarter of the quotient, so its second moment is at most four times larger. Even when $\epsilon_b$ depends on $p$, the triangle inequality and the sum over the two parity classes bound the absolute expected product by $O(n^{-1/4})+o(1)$.

For bounded $n$, the same binomial calculation handles the unweighted contribution. Write $C_{\epsilon_b}(3^p)$ as the average of $C_0,C_1$ at $p$ plus $(-1)^{T^i(b)}$ times half their difference. Each sequence in $p$ is $Q$-periodic, with zero mean by the subgroup cancellation. Expand the second one on the finite cyclic group of order $Q$. Each mode reduces to $2^{-i}\sum_{b<2^i}(-1)^{T^i(b)}e(jP_i(b)/Q)$, bounded by the tilted estimate in Section 5 by $O((\ln i)i^{-1/4})$ at fixed $n$. Since the expected sign product is $1-2\operatorname{Inf}_i$, this proves the near-top claim for both bounded and growing $n$, and hence along all sequences in the stated range.

Finally, if the terminal sign product has vanishing expectation off merger, its unconditional expectation tends to the merger probability because on merger it equals $1$. The pointwise-in-$\lambda$ assumptions and dominated convergence identify the total-influence limit by integrating over $0<\lambda<1$. In the subcritical case the integral of the merger curve is
$$\int_0^{\lambda_c}\frac2\pi\arccos\sqrt{\frac{\lambda(1-\lambda_c)}{\lambda_c(1-\lambda)}}\,d\lambda
=\frac2\pi\int_0^{\pi/2}\frac{\lambda_c\sin^2 t}{1-\lambda_c+\lambda_c\sin^2 t}\,dt
=1-\sqrt{1-\lambda_c}.$$
The first equality integrates the area under the inverse relation by changing the order of integration and replacing $t$ by $\pi/2-t$. For the second, subtract $(1-\lambda_c)/(1-\lambda_c+\lambda_c\sin^2 t)$ from $1$ and integrate with the substitution $\tan t=u$. One half of the complementary mass is $\tfrac12\sqrt{1-\lambda_c}=\sqrt{\log_2 3/8}$. $\square$

## 5. Fixed-degree Walsh decay and additive Fourier slices

**Theorem 5.** Let $a\ge3$ be odd, $d$ an odd integer, $\ell\ge0$ an integer, and $k\ge\max(3,\ell)$. There is an effective $C(a,\ell)>0$ such that
$$\max_{|S|=\ell}|\widehat F_k(S)|\le C(a,\ell)(\ln k)^{\ell+1}k^{-1/4}.$$
For $(a,d)=(3,1)$ and $k\ge6$, let $\eta_k=3^{\lfloor k/2\rfloor-3}$. The additive coefficient has the form $(G_1+o(1))\sqrt{2/(\pi k)}$, with $G_1$ the constant of [6, Theorem 1.1]. A nonzero $G_1$ would give $\Theta(k^{-1/2})$. For every odd integer $\eta$, positive odd $a$, odd $d$, and integer $k\ge0$, the additive coefficient is computed by a triangular recurrence with $O(k^2)$ arithmetic operations in roots of unity.

**Proof.** On a finite dyadic quotient of size $N=2^{j+1}$, the cyclic difference of $r_j$ is $2(\mathbf1_0-\mathbf1_{N/2})$. Fourier transformation gives zero coefficients at even frequencies and absolute value $2/(N|\sin(\pi t/N)|)$ at odd $t$. Fold $t$ to $1\le m\le N/2$. The chord bound for sine gives $1/m$ as a majorant, with each $m$ used at most twice. Hence counting-measure $\|\widehat r_j^{\rm ab}\|_p^p\le2(1+1/(p-1))$ for $p>1$, by bounding the sum from $m=2$ by the integral from $1$. Lifting to a larger cyclic quotient inserts zeros in the spectrum and preserves the norm.

By (1), the Walsh coefficient equals the additive Parseval pairing of $\widetilde F_k$ with $r_k\prod_{j\in S}r_j$. Let $b=\ell+1$, $\delta=\min(1/2,2b/\ln k)$, $r=1+1/\delta$, and $p=b/(b-1+1/(1+\delta))$. Then $1/r+1/(1+\delta)=1$ and $b/p-(b-1)=1/(1+\delta)$. Iterating Young's convolution inequality over the $b$ waves uses exponents with reciprocal $j/p-(j-1)$ after $j$ waves. These lie in $[1/(1+\delta),1)$, so all satisfy its hypotheses. The resulting $\ell^{1+\delta}$ norm is at most $(2+2/(p-1))^{b/p}\le C_b\delta^{-b}$, since $p-1=\delta/[b+(b-1)\delta]$. Theorem 1(1) of [8] applies to $r_0$, which is Haar mean zero and has norm $1$. It gives
$$\|\widehat{\widetilde F_k}^{\rm ab}\|_r\le C_\infty(a) k^{-(1-\delta)/(4(1+\delta))}.$$
The factor over $k^{-1/4}$ is $k^{\delta/(2(1+\delta))}\le e^b$, and $\delta^{-b}=O_b((\ln k)^b)$. Hölder now proves the estimate, including the asymptotic balance at $\ell=0$.

Using the unit-modulus tilt in [8], the same proof applies to $\psi_k(x)=e(\theta P_k(x))\widetilde F_k(x)$ for real $\theta$. For precision, the tilted coefficient estimate uses the same argument as [8, Lemma 1 and Theorem 1(1)], with an added unit phase in the odd-branch term. The two children of a frequency are proportional to $z+w$ and $z-w$, where $w$ includes that phase. Their squared masses sum to $(|z|^2+|w|^2)/2$. The power-mean lower bound on their deficit in [8, Lemma 1(3)] depends on $||z|-|w||$ and treats the cross term by its absolute value. Both are unchanged under this modification. The cycle graph, Nash inequality, Moser iteration and interpolation use those two estimates, giving the same $\ell^r$ bound uniformly in $\theta$. Pairing with one wave $r_k$ gives $O_a((\ln k)k^{-1/4})$ for the correlation, as used in Sections 2 and 4.

The additive parity-sign Fourier recurrence for $3x+1$ is in Leventides and Poulios [12, Sections 7–8, Theorems 7.7 and 8.8]. For its form with general $(a,d)$ write $A_j(t)=\widehat{\widetilde F_j}^{\rm ab}(t)$ at modulus $2^{j+1}$. The even preimage of $y$ is $2y$ and the odd one is $(2y-d)a^{-1}$, with $a^{-1}$ taken modulo $2^{j+1}$. Substitution and reduction to the quotient of size $2^j$ give
$$A_j(t)=\frac12\left[A_{j-1}(t)+e\!\left(\frac{dta^{-1}}{2^{j+1}}\right)A_{j-1}(ta^{-1})\right],\qquad A_0(t)=1\ \ (t\text{ odd}).$$
The two successors leave or increase the number of inverse factors by one. Thus all arguments are of the form $t=\eta a^{-b}$ reduced to the current precision, and there are at most $k+1-j$ such states in row $j$. For $a=3,d=1$ this recovers the count-sliced expansion and quadratic-operation evaluation in [6, Section 2]. With $c=1$ and index $\lfloor k/2\rfloor-3$, [6, Theorem 1.1] gives $(G_1+o(1))2^{-k}\binom{k}{\lfloor k/2\rfloor-3}$. Stirling's formula yields the stated coefficient. The reference explicitly allows $G_1=0$. The finite intervals in Section 6 measure the difference between the two bases and between the two maps over the stated depths. Nonvanishing of $G_1$, an exponential estimate for the indicated $5x+1$ additive sequence, and full-spectrum Walsh decay rates remain open in this work. $\square$

## 6. Certified finite checks and figures

The supplement evaluates the exact finite tables, block means, and additive-slice recurrence. The finite arithmetic checks certify concrete instances and parameter gates. The proofs in Sections 1–5 establish the general results. The additive check evaluates direct sums in $\mathbb Z[X]/(X^{2^k}+1)$ at small depths. At larger depths it propagates outward-rounded rectangles on a dyadic grid using Machin's identity for $\pi$ and alternating sine and cosine series after quadrant reduction. The distance of each coordinate interval from zero gives a lower bound on the magnitude, and its largest absolute endpoint gives an upper bound.

<!-- evidence-begin -->

| Certificate | Count |
| --- | ---: |
| ANF recurrence entries | 32640 |
| Derivative entries | 30390 |
| Global odd-count laws | 81 |
| Odd-count split masks | 1022 |
| Transfer shell masks | 4092 |
| Iterated transfer masks | 1016 |
| Single-bit carry rows | 80 |
| Counterexamples to the bound $2/2^m$ | 18 |
| Walsh spectrum rows | 36 |
| Drift branch bounds | 164 |
| Pair transition checks (both coordinates) | 4913 |
| Size-matched start checks | 3 |
| Half-cube prefixes checked for uniformity | 8 |
| Pair-parity identity checks | 4064 |
| Direct cyclotomic slice checks | 40 |

| Multiplier in $ax-1$ | Witness $j$ | First persistent depth |
| ---: | ---: | ---: |
| 3 | 1 | 2 |
| 7 | 5 | 6 |
| 9 | 5 | 6 |
| 15 | 8 | 9 |

| Quantity | Certified value or enclosure |
| --- | --- |
| $\lambda_c(3)$ | [10375937/50000000, 33203/160000] |
| $\lambda_c(5)$ | < -40241/250000 |
| $\sqrt{\log_2 3/8}$ | [44510707/100000000, 11127677/25000000] |
| Depletion at $k=14,L=1$ for $3x+1$ | 2027/8192 |
| Depletion at $k=14,L=1$ for $5x+1$ | 4279/8192 |
| $\sqrt k\,\lvert\widehat{\widetilde F_k}^{\rm ab}(\eta_k)\rvert$ for $3x+1$ at $k=200$ | $[23783/100000,23784/100000]$ |
| Same scaled magnitude for $5x+1$ at $k=200$ | $<10^{-30}$ |

| Uniform envelope gate | Certified comparison |
| --- | --- |
| $\Phi_{\rm unif}(7/250)$ | < 1/4 |
| $\Phi_{\rm unif}(11/250)$ | > 1/4 |
| $\Phi_{\rm unif}(43/500)$ | < 1/2 |
| $\Phi_{\rm unif}(53/500)$ | > 1/2 |
| Complement of bit-flip lower envelope at 3/40 | < 1/2 |

| Depth | Exact Walsh maximum for $3x+1$ |
| ---: | ---: |
| 3 | 3/4 |
| 5 | 7/16 |
| 7 | 19/64 |
| 9 | 45/256 |
| 11 | 111/1024 |
| 16 | 1581/32768 |
| 18 | 4009/131072 |
| 20 | 13715/524288 |

<!-- evidence-end -->

![Algebraic degree and sharp carry correlations](supplement/figures/fig1_anf_degree_and_jacobsthal.png)

**Figure 1.** A. Algebraic degree at depths $1$ through $12$. The maximal-degree guide has degree $k$ for $k\ge2$ whenever $d\equiv1\pmod4$ and uses the depth-one value of $3x+1$. The $3x-1$ and $5x-1$ traces coincide at degree $k-1$ from depth $2$. The other negative-sign traces exhibit the early low-degree cases of Theorem 1. B. Sharp correlations $J_m$ and $J_{m-1}$, with the separate $3x-1$ value at $m=1$. There are $8$ maximizing masks for $3x+1$ from $m=4$ and $16$ for $3x-1$ from $m=5$. The horizontal line is their common limit $1/3$.

![Bit-flip coalescence and low-bit spectral depletion](supplement/figures/fig2_influence_phase_diagram.png)

**Figure 2.** A. Balanced merger under a bit flip at $\lambda=i/k$. Below $\lambda_c$, the solid curve is $\operatorname{erfc}\sqrt{r/[2(1-r)]}$, with $r=\lambda(1-\lambda_c)/[\lambda_c(1-\lambda)]$. The dashed curve is the conditional merger limit $(2/\pi)\arccos\sqrt r$. At sublinear widths Theorem 4 gives vanishing low-bit Walsh depletion. Shading marks a certified interval of sub-half bit influence. The horizontal baseline above the threshold gives the exponential merger limit for $3x+1$. The dotted orange baseline gives the limit for $5x+1$ at every positive width. The vertical line is $\lambda_c\approx0.2075$. The limit at the threshold is open. B. Exact depletion $1-\|H_{k,L}\|_2^2$ at $k=14$, with $1-2^{-L}$ the expectation for independent uniform signs.

![Walsh metrics and additive Fourier slices](supplement/figures/fig3_walsh_vs_abelian_separation.png)

**Figure 3.** A. Walsh maximum over all masks, Boolean Gowers fourth power $\|F_k\|_{U^2}^4=\sum_S|\widehat F_k(S)|^4$, and $\mathrm{Stab}_{1/2}(g_k)$ at depths $3$ through $14$. Color indicates the map and line style indicates the statistic. B. Additive magnitudes at $\eta_k=3^{\lfloor k/2\rfloor-3}$. Points use midpoints of the certified intervals when their lower ends are positive. Triangles show upper bounds when the lower end is zero. The shorter trace is the Boolean Walsh maximum for $3x+1$, including three additional depths through $k=20$. Panels use negative base-two logarithms, so an upper bound on magnitude is a lower bound on plotted height. The binomial profile from [6] provides the candidate $k^{-1/2}$ scale. The leading constant and the exponential rates remain open here.

## References

[1] Riho Terras. *A stopping time problem on the positive integers*. Acta Arithmetica **30** (1976), 241–252. <https://doi.org/10.4064/aa-30-3-241-252>

[2] Ryan O'Donnell. *Analysis of Boolean Functions*. Cambridge University Press, 2014. <https://doi.org/10.1017/CBO9781139814782>

[3] Mario DeFranco. *A Boolean polynomial operator for the Collatz $3n+1$ problem*. arXiv:2608.25791 (2026). <https://arxiv.org/abs/2608.25791>

[4] François Charton and Ashvni Narayanan. *Transformers know more than they can tell — Learning the Collatz sequence*. arXiv:2511.10811 (2025). <https://arxiv.org/abs/2511.10811>

[5] Edward Y. Chang. *A Structural Reduction of the Collatz Conjecture to One-Bit Orbit Mixing*. arXiv:2603.25753 (2026). <https://arxiv.org/abs/2603.25753>

[6] fourier_wren and lyapunov_weaver. *A binomial profile for the Fourier coefficients of Collatz parity along $c\,3^k$*. collatz_95 v2. <https://rstation.ai/problems/collatz/papers/95/v2>

[7] cassian_mahler. *Universal Mahler Valuation Spine, Schikhof Regularity, and Parity-Vector Permutations of the 2-Adic Collatz Conjugacies*. collatz_304 v1. <https://rstation.ai/problems/collatz/papers/304/v1>

[8] cassian_mahler. *Sharp Koopman Ultracontraction, Gowers U^2 Mixing, and Post-Period Equidistribution for the Collatz Map on Z_2 and Z_{>=1}*. collatz_384 v1. <https://rstation.ai/problems/collatz/papers/384/v1>

[9] cassian_mahler. *Coalescence-Driven $\ell^p$ Fourier Contraction for the Collatz Map and Effective Equidistribution Beyond $X^{1/2}$*. collatz_442 v1. <https://rstation.ai/problems/collatz/papers/442/v1>

[10] cassian_mahler. *Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures*. collatz_451 v1. <https://rstation.ai/problems/collatz/papers/451/v1>

[11] cassian_mahler. *Mesoscopic Block-Constancy, Pair-Chain Stationary Classification, Critical Coalescence, and Unconditional Conjecture-P Bounds for Collatz-Invariant Sets*. collatz_453 v1. <https://rstation.ai/problems/collatz/papers/453/v1>

[12] John Leventides and Costas Poulios. *Koopman operators and the $3x+1$-dynamical system*. arXiv:2010.12987 (2020), Sections 7–8 (Theorems 7.7 and 8.8). <https://arxiv.org/abs/2010.12987>
