# Multi-Channel Hankel Burst-Plateau Rigidity, Near-Critical Divergent Collatz Trajectories, and Mahler $Z$-Numbers

## 1. Introduction and main results

Write $T(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. A Syracuse word $w=(e_0,\ldots,e_{k-1})$ specifies the positive valuations in $k$ successive applications of $T$. Its division total is $L(w)=\sum_i e_i$ and its affine map is $(3^kx+c(w))/2^{L(w)}$, with $c(w)=\sum_{i=0}^{k-1}3^{k-1-i}2^{e_0+\cdots+e_{i-1}}$. A fixed aligned dictionary groups the valuation sequence into consecutive length-$k$ words starting at its initial point.

Ultimately periodic and automatic parity have arithmetic restrictions even over the odd-denominator rationals [1]. Two-place determinant methods apply to prescribed growing schedules [2], and adaptive paired words admit a finite source bound [3]. For growing aligned dictionaries, the real-place estimate used in [4] needs a small inverse block slope. The hypothesis becomes restrictive when $z=2^D/3^k$ approaches one. Sparse periodic obstructions [5] and the qualitative complexity alternative in [6] address other regimes of rational orbit structure. The effective height bounds here apply at a single aligned scale and remain effective as $z\to1^-$.

The aligned pairs $12$ and $21$ identify a Collatz trajectory with a symmetric fractional-part window at $9/8$ [7]. The interval at and below half-width $1/16$ has an effective height bound from sign Hankel matrices and Thue–Morse pairing [8]. We keep the phase accounting from [8] and use indicator minors. The full-entropy Padé–Siegel construction [9] gives cycle and trajectory obstructions with its own finite-place activation hypotheses. The wait-pattern novelty bounds [10] study a different arithmetic observable. The zero-prefix cycle and Lyapunov results [11] concern complementary cycle and trajectory regimes. The first-nonzero-contact theorem for dyadic wait approximants [12] is independent of the channel rank considered here.

Mahler posed the one-sided problem at $3/2$ [13]. Flatto linked it to $\beta$-transformations [14]. Dubickas obtained a limiting symmetric-window threshold from the Thue–Morse product [15], and Dubickas and Mossinghoff gave computational lower bounds for one-sided $Z$-numbers [16]. The classical determinant bound for a binary square is due to the Hadamard inequality of 1893 and its bordered application recorded by Brenner and Cummings [17]. Matrix Padé approximation gives a related partial realization setting [18]. Here rank plateaus control how frequently new directions have to be paid for in an arithmetic bound.

Put $\beta=\log_2 3$. In the comparison below, $n_j$ is block length, $m_j$ is dictionary size, $D_j$ is reference division total, $g_j=\beta n_j-D_j$ and $W_j$ is cumulative excess range. All comparisons concern the certified prefix for the respective theorem. The shared margin is $(m_j-1)g_j\le(1-\varepsilon)D_j$, with a possible change of the fixed margin constant when rewriting [4]'s $m_jg_j\le(1-\varepsilon)\beta n_j$. The two little-oh entries for [4] describe the regime $g_j\asymp n_j/m_j$. Its general sufficient conditions are $m_jn_j\log n_j=o(g_j^2)$ and $W_jm_jn_j=o(g_j^2)$.

| Condition | [4], Theorem 4 and Corollary 5 | Theorem 4 here |
|---|---|---|
| Drift scale | $g_j\gg\sqrt{m_jn_j\log n_j}$ | Any $g_j>0$ |
| Equal totals, bounded drift | $m_j^3\log n_j=o(n_j)$ in the regime described above | Linear in $D_j$. For $g_j\to0^+$, $m_j\le0.15D_j$ suffices |
| Cumulative width and mixed slopes | $m_j^3 W_j=o(n_j)$ in that regime | $m_j(1+W_j)(1+g_j)\le D_j/16$ suffices |

**Theorem 1 (Primal and transpose Hankel rank plateaus).** Let $s,r\ge1$ be integers and let $\varepsilon^{(\alpha)}=(\varepsilon_i^{(\alpha)})_{i\ge0}$, $1\le\alpha\le s$, be sequences over a field $\mathbb F$. Define $H(r,N)_{(\alpha,i),j}=\varepsilon_{i+j}^{(\alpha)}$ for $0\le i<r$, $0\le j<N$. With $r$ fixed, let $V_N$ be its column span, with $V_0=0$, and let $E_{\rm bot}$ be the span of the last coordinate in each channel. A post-plateau jump is a strict increase $V_N\supsetneq V_{N-1}=V_{N-2}$ for $N\ge2$. At every such jump the dimension of $V_N\cap E_{\rm bot}$ increases by one. There are at most $s$ such jumps. For each integer $\Delta\ge1$ there is an integer $0\le N_0\le sr+s(\Delta-1)$ with $\operatorname{rank}H(r,N_0)=\operatorname{rank}H(r,N_0+\Delta)$.

With $N=m+1$ fixed for an integer $m\ge0$, let $W_r$ be the row span, with $W_0=0$. At every strict increase $W_r\supsetneq W_{r-1}=W_{r-2}$ for $r\ge2$, $W_r=W_{r-1}+\mathbb F\mathbf e_m$, where $\mathbf e_m$ is the last coordinate vector. After the next flat step the rank is constant. There is at most one such jump. Both jump counts are sharp for every $s$.

**Theorem 2 (Bordered and density-constrained minors).** Let $r,\rho\ge1$ be integers. (1) If $M$ is any binary $\rho\times\rho$ matrix, then $|\det M|\le(\rho+1)^{(\rho+1)/2}/2^\rho$. (2) If each column has at most $r$ ones and $\rho\ge2r$, then
$$
|\det M|\le\min\left(r^{\rho/2},\sqrt{\rho+1}\big[r(1-r/(\rho+1))\big]^{\rho/2}\right).
$$
The second term strictly improves the column bound exactly when $(\rho+1)(1-r/(\rho+1))^\rho<1$. The minimum equals the column bound at $(\rho,r)=(7,2),(8,2),(9,2)$. With only a total of at most $r\rho$ ones, the bordered term still holds. (3) If the columns have at most $r$ nonzero entries, each of absolute value at most $2^W$ for $W\ge0$, then $|\det M|\le(2^W\sqrt r)^\rho$. Let $M_{\det}(r,\rho,W)$ be the minimum of the applicable bounds, using (3) for weighted indicators and all applicable terms for binary indicators. Set $M_{\det}(r,0,W)=1$.

**Theorem 3 (Effective source heights for aligned dictionaries).** Let $\mathcal W=\{w_0,\ldots,w_s\}$ consist of $m=s+1\ge2$ distinct length-$k$ Syracuse words. Write $L_\alpha=L(w_\alpha)$, $c_\alpha=c(w_\alpha)$, $c_{\max}=\max_\alpha c_\alpha$, and $L_0=\min_\alpha L_\alpha\le D$. Assume $D\ge k$ is an integer and $P=3^k>Q=2^D$. Put $B=P/Q$, $g=\log_2 B$, and $C=P-2^{L_0}$. Suppose a positive odd integer $x_0$ executes the first $N_{\rm tot}$ blocks with labels $\omega_i$, block endpoints $x_i$, and excess $E_i=\sum_{j<i}(L_{\omega_j}-D)\in[-E_-,E_+]$ for all $0\le i\le N_{\rm tot}$, where $E_\pm$ are nonnegative integers. Set $W=E_-+E_+$, $V_i=2^{E_i+E_-}$, and $Z_i=V_i(Cx_i+c_0)$. For $W=0$ assume all dictionary words have total $D$ and take $c_0$ minimal among them. A width-zero schedule only uses total-$D$ words, so this condition is attained by discarding unused words of other totals. Put
$$
\widetilde\delta'=\begin{cases}
c_{\max}-c_0,&W=0,\\
2^W(Cc_{\max}+Qc_0)/(P-Q),&W>0,
\end{cases}
\qquad
F_i=Z_i+\widetilde\delta'.
$$
Define $A_\alpha=Cc_\alpha-(P-2^{L_\alpha})c_0$, $w_i^{(\alpha)}=V_i\mathbf1_{\omega_i=\alpha}$ for $1\le\alpha\le s$, and
$$
\Gamma=1+2^W\left(\frac{c_{\max}}{P-Q}+\frac{c_0}{C}\right),\qquad C_a=a^2\,2^W M_{\det}(r,a-1,W)\quad(a\ge1).
$$
For any integers $r,\Delta\ge1$, set $u=sr$. Assume $N_{\rm tot}\ge u+(s+1)\Delta+r$ and $B^\Delta>\Gamma u M_{\det}(r,u,W)$. Then $QZ_{i+1}-PZ_i=\sum_{\alpha=1}^s A_\alpha w_i^{(\alpha)}$. Either the first Hankel column of the channels vanishes and $Q^r\le Z_0$, or there are a rank $\rho\le u$, distinct intermediate ranks $1\le\rho_1<\cdots<\rho_t<\rho$ with $t\le s$, and an integer Hankel null relation whose value $Y_0$ on $Z$ satisfies
$$
Q^r\le |Y_0|\le 2 B^\rho F_0 C_\rho\prod_{j=1}^t(C_{\rho_j}+1)
\le 2 B^{sr}F_0 (C_{sr}+1)^{s+1}.
$$
In the finite-prefix test one may improve the last cost by bounding the $s+1$ largest possible distinct ranks individually. A closed lower exponent follows by taking logarithms. For fixed $s$, it grows on the scale $2^{2(D-sg-s(s+1)W)/(s(s+1))}$ up to the additive cost of converting $F_0$ to $x_0$ when the indicated gap grows. There is no positive lower cutoff for $g$.

For an infinite itinerary with the same dictionary and excess assumptions, let $x_0=a/b$ be odd in $\mathbb Z_2$, with $b>0$ odd, and assume its orbit is non-bounded. It is understood that all specified valuations exist. A nonzero null relation exists and satisfies $Q^r\le |Y_0|\le 3B^{sr+1}F_0(C_{sr}+1)^{s+1}$ for the integral state $bZ_i$ with $F_i$ replaced by $|A|B^i+2H$, where $A=\lim_i B^{-i}bZ_i\ne0$ and $H$ is any nonnegative bound on both $|bZ_i-AB^i|$ and $\sup_i| (QbZ_{i+1}-PbZ_i)/(P-Q)|$. This version uses a finite $\Delta$ depending on the orbit, and has no restriction on the sign of $a$.

When $W=0$ the full block shift $\mathcal W^{\mathbb N}$ has entropy $\log_2 m/k>0$ per odd step. The theorem places no restrictions on switching between its words. For $W>0$ it applies uniformly to the schedules satisfying the stated excess condition, including dictionaries with $2^{L_\alpha}>P$.

**Part 2 of Theorem 3 (Strided binary pigeonhole).** Use the setup of Theorem 3 above, which is its Hankel part. Write $\ell_i=Z_i$ if $W=0$, and $\ell_i=CU_i$ if $W>0$, with $U_i=V_i x_i$. Fix rational $0<\delta\le1$ and put
$$
S_{\rm thr}=\begin{cases}
(c_{\max}-c_0)/\delta,&W=0,\\
(2^Wc_0+\widetilde\delta')/\delta,&W>0.
\end{cases}
$$
Set $a_{\min}=c_0$ for $W=0$ and $a_{\min}=C$ for $W>0$. Let $n_{0,\max}$ be the least nonnegative integer for which $a_{\min}B^{n_{0,\max}}\ge S_{\rm thr}$. Take integers $T,r,M\ge1$ with $B^T>2+\delta$ and $2^M s^{sr}>(2^WM+s)^{sr}$. If the prefix has $N_{\rm tot}\ge n_{0,\max}+(M-1)T+r$ blocks, let $n_0$ be the first index with $\ell_{n_0}\ge S_{\rm thr}$. Then $n_0\le n_{0,\max}$. There is a nonzero vector $k\in\{-1,0,1\}^M$ annihilating the channels at each of the $r$ shifts of the strided indices $n_0+jT$. Its state value $Y_0=\sum_j k_jZ_{n_0+jT}$ satisfies
$$
Q^r\mid Y_0,\qquad Q^r\le |Y_0|<(2+\delta)\ell_{n_0}B^{(M-1)T}.
$$
If $Q^r\ge(2+\delta)(1+\delta)B S_{\rm thr}B^{(M-1)T}$, then $n_0=0$ and, for $W>0$, $2^W Cx_0>Q^r/((2+\delta)B^{(M-1)T})$. For $W=0$, if also $Q^r\ge2(2+\delta)c_0B^{(M-1)T}$, then $(P-Q)x_0>Q^r/(2(2+\delta)B^{(M-1)T})$. The same conclusions apply to the equal-total product construction of Corollary 4.3 with $q$ overlapping binary channels, $c_0=c_{\min}$, $C=P-Q$, and $2^M>(M+1)^{qr}$ in place of the exclusive-channel inequality.

For an infinite non-bounded odd-denominator rational itinerary $x_0=a/b$ of either sign, with $0<\delta\le1/2$, write $\widehat Z_i=bZ_i=AB^i-e_i$ as in the Hankel part and $H=\sup_j|Q\widehat Z_{j+1}-P\widehat Z_j|/(P-Q)$. Let $n_0$ be minimal with $|A|B^{n_0}\ge3H/\delta$. For the same stride and channel budgets an integer value on $\widehat Z$ satisfies
$$
Q^r\le |Y_0|<(2+\delta)|A|B^{n_0+(M-1)T},
\qquad |A|B^{n_0}\le\max(|bZ_0|+H,3BH/\delta).
$$

**Theorem 4 (Growing aligned dictionaries).** Fix $0<\varepsilon<1$ and let $n_j\to\infty$ be lengths at which a single infinite valuation sequence has aligned dictionaries of size $m_j\ge2$. For each $j$ assume the reference $D_j\ge n_j$ is integral, $g_j=\beta n_j-D_j>0$, and the least total is at most $D_j$. With $r=\lceil 6/\varepsilon\rceil$, require the excess bound of Theorem 3 on a prefix of at least $(m_j-1)r+m_j\Delta_j+r$ blocks, where $\Delta_j\ge1$ satisfies the growth test there. Let $W_j$ be the excess range used in this test. If
$$
(m_j-1)g_j\le(1-\varepsilon)D_j,\qquad
m_j^2=o(n_j),\qquad m_j^2W_j=o(n_j),
$$
no fixed positive integer executes the sequence. In the zero-width case the dictionary is understood to consist of total-$D_j$ words. The same exclusion holds for a non-bounded odd-denominator rational start of either sign when the excess bound holds on the entire aligned decompositions at the stated scales. The growth restriction on $m_j$ gives zero asymptotic block entropy along these scales, separately from the positive entropy allowed at a fixed scale by Theorem 3.

**Linear-budget part of Theorem 4.** Retain the hypotheses on scales $n_j,D_j,g_j,L_0,W_j$, fix $0<\varepsilon<1$, and use $\delta=1/64$. For the following alternative exclusions take $T_j$ minimal with $B_j^{T_j}>2+\delta$ and use the prefix from Theorem 3(2) with the indicated $M_j,r$. Write $s_j=m_j-1$.
- With equal totals, $r=4,\ M_j=17s_j$ suffice if $17s_j(103/100+g_j)+2g_j\le(263/100-\varepsilon)D_j$.
- With equal totals and a uniform bound $S_i\le iD_j/n_j+O(1)$ on every used word's division prefix sums, $r=3,\ M_j=11s_j$ suffice if $11s_j(103/100+g_j)+2g_j\le(2-\varepsilon)D_j$.
- With general width, $r=6,\ M_j=(7W_j+32)s_j$ suffice if $s_j(7W_j+32)(103/100+g_j)+2W_j+3g_j\le(363/100-\varepsilon)D_j$.

Each condition along unbounded scales excludes a fixed positive integer start. Each also excludes non-bounded rational starts of either sign with odd denominator, under the corresponding full-itinerary width and balance assumptions. The preceding Hankel part gives the separate fixed-slope criterion.

**Corollary 4.1 (Fixed slope).** Fix $1\le\alpha<\beta$ and $C_0<\infty$. Let $S_N$ be the sum of the first $N$ valuations of a divergent positive-integer trajectory, and assume $|S_N-\alpha N|\le C_0$ for every $N\ge0$. Take unbounded aligned lengths $n_j$ and integer totals $D_j$ with $0\le n_j\alpha-D_j\le 1/n_j$, using lower convergents or exact multiples for rational $\alpha$. Suppose the used dictionaries on the certified prefixes have least total at most $D_j$, and at most $m$ words for a fixed integer $m\ge2$. If $(m-1)(\beta-\alpha)<\alpha$, this is impossible. Thus for nonintegral $1+\alpha/(\beta-\alpha)$ the effective exclusion extends through $\lfloor1+\alpha/(\beta-\alpha)\rfloor$. At an integral endpoint the strict-margin argument gives the preceding integer. The fixed-scale height test is Theorem 3.

**Corollary 4.2 (Near-critical complexity).** On a divergent positive-integer trajectory, suppose $n_j\to\infty$, $D_j\ge n_j$, and $g_j/n_j\to0^+$, with dictionaries, least totals, and excess widths $W_j$ on prefixes long enough for Theorem 4 with $\varepsilon=1/2$. Then
$$
m_j\gg\min\left(\frac{D_j}{g_j},\sqrt{\frac{n_j}{1+W_j}}\right).
$$
The same lower bound applies to the factor complexity $P(n_j)$ of the valuation word, which counts length-$n_j$ contiguous factors, irrespective of their alignment.

**Linear bound in Corollary 4.2.** If instead the available prefixes are long enough for the linear-budget test of Theorem 4, then eventually
$$
P(n_j)\ge m_j>\frac{D_j}{16(1+W_j)(1+g_j)}.
$$
For equal totals and $g_j\to0^+$, eventually $m_j>0.15D_j>0.237n_j$. Under the uniform balance condition of Theorem 4, the coefficient $0.15$ increases to $0.176$. These effective aligned-prefix bounds complement the qualitative Subspace-Theorem conclusion $P(n)/n\to\infty$ for the unaligned divergent case in [6].

**Corollary 4.3 (Affine-rank compression for product dictionaries).** Let $k\le D\le2k$ be integers with $P=3^k>Q=2^D$, $B=P/Q$ and $g=\log_2 B$. Take a length-$k$ template of total $D$ with $q\ge1$ disjoint copies of $(1,2)$ and let $\mathcal W$ consist of its $2^q$ independent switches to $(2,1)$. Put $c_{\min}=c(w^{(0)})$, $c_{\max}=\max_{w\in\mathcal W}c(w)$ and $\Gamma=1+(c_{\max}+c_{\min})/(P-Q)$. For integers $r,\Delta\ge1$ define $u=qr$, $H_{\rm b}(a)=(a+1)^{(a+1)/2}/2^a$ and $C_a=a^2H_{\rm b}(a-1)$ for $a\ge1$. If a positive odd integer $x_0$ executes at least $u+(q+1)\Delta+r$ aligned blocks with $B^\Delta>\Gamma u H_{\rm b}(u)$, the height inequality of Theorem 3 holds with $s=q$, $F_0=(P-Q)x_0+c_{\max}$, and these $C_a$. In particular,
$$
Q^r\le2B^{qr} F_0 (C_{qr}+1)^{q+1}.
$$
At unbounded scales $k=n_j$, assume $0<\varepsilon<1$ is fixed, $q_jg_j\le(1-\varepsilon)D_j$ and $q_j^2\log_2(2q_j)=o(n_j)$. With $r=\lceil6/\varepsilon\rceil$, require the stated prefix at every scale. Then no positive integer executes this valuation word. The same exclusion holds for a non-bounded odd-denominator rational start of either sign when the aligned decompositions continue indefinitely at those scales. The structured dictionaries may have size $2^{q_j}=2^{o(\sqrt{n_j/\log n_j})}$.

The strided extension of Corollary 4.3 uses
$$
t(q)=\lceil \log_2q+2\log_2(\log_2q+4)+4\rceil,\qquad M_j=4q_jt(q_j),\qquad r=4.
$$
With the prefix of Theorem 3(2) at these parameters and $\delta=1/64$, it excludes fixed positive starts when $M_j(103/100+g_j)+2g_j\le(263/100-\varepsilon)D_j$ along unbounded scales. With the corresponding infinite decompositions it also excludes non-bounded odd-denominator rational starts of either sign. For bounded drift this permits $q_j=\lfloor c n_j/\log_2n_j\rfloor$ for a sufficiently small $c>0$ when those switch sites are available, hence dictionaries of size $2^{\Omega(n_j/\log n_j)}$.

**Theorem 5 (Symmetric and one-sided windows).** Write $\|u\|$ for distance to the nearest integer and $\{u\}=u-\lfloor u\rfloor$.

1. For $q\ge3$ and $p=q+1$, suppose $x>0$ and $\|x(p/q)^n\|\le1/p$ for all $n\ge0$. Table A8 gives unrestricted full-window height bounds, including $x>2^{72},2^{190},2^{437}$ at $q=16,32,64$ respectively. As $q\to\infty$ the test gives $\log_2 x\gg q$. At $q=8$ it also applies to a positive odd start $\nu_0$ executing a prefix of $299$ aligned $\{12,21\}$ pairs. Set $\gamma_0=(\nu_0+5)/2$ and $y=\gamma_0+\sum_{i\ge0}\eta_i8^i/9^{i+1}$ with $\eta_i=\mathbf1_{\omega_i=21}$ on the prefix, continued by zeros. Then $y>2^{24}$, $y/8>2^{21}$ and $\nu_0>2^{25}$. The same bounds hold for an infinite aligned itinerary with its actual tail and half-width at most $1/9$.

   Let $\nu_0$ be a positive odd integer with an infinite aligned $\{12,21\}$ itinerary. Define $\gamma_n=(\nu_n+5)/2$ for its pair endpoints, $\varepsilon_n=\mathbf1_{\omega_n=21}$, $f_n=\sum_{i\ge0}\varepsilon_{n+i}8^i/9^{i+1}$ and $x=(\gamma_0+f_0)/8$. Set $\omega=\sup_n\|x(9/8)^n\|$. For $\omega\le89/1377$, $x>2^{1167}$ and $\nu_0>2^{1170}$. For $\omega\le59561/951345$, $x>2^{2449602}$ and $\nu_0>2^{2449605}$. For two-word equal-total Syracuse dictionaries with expanding slope, the scalar height inequality applies without a window hypothesis. Four instances are in Appendix A.
2. For each integer $q\ge3$, let $p=q+1$, $b=p/q$, $\lambda_q=\log_2 q$, $\ell_q=\log_2 b$, $\theta_q=1+\ell_q/\lambda_q$ and $T(v)=\prod_{i\ge0}(1-v^{2^i})$ for $0<v<1$. Define $t_*(b)=(1-T(1/b)/p)/(2q)$. If $x>0$ and $\|xb^n\|\le t$ for every $n\ge0$, then $t>t_*(b)$. For $t\le1/(2q)$, the length $d_*=2^{j_*}$ determined by $b^{d_*}\le2<b^{2d_*}$ is forced, and for all sufficiently large $q$ one has $\log_2 x\gg q^{q\ln 2}/(q\log_2 q)$ with an absolute implied constant. For sufficiently small $\Delta=t-t_*(b)>0$, there are positive constants $c_q,\kappa_q$ depending only on $q$ with
$$
\log_2 x\ge c_q\frac{(\kappa_q/\Delta)^{(\lambda_q-\ell_q)/(3\ell_q)}}{[\log_2(\kappa_q/\Delta)]^{2\log_2\theta_q}}.
$$
3. Let $p>q>1$ be coprime, $K$ a positive integer with $Kp<q^2$, and $x>0$ with $0\le\{x(p/q)^n\}<K/q$ for every $n\ge0$. Then $x\ge1$. With $a_n=\lfloor x(p/q)^n\rfloor$, the digits $qa_{n+1}-pa_n$ belong to the consecutive set from $1-K$ through $\lceil Kp/q\rceil-1$, of size $s+1=K+\lceil Kp/q\rceil-1$. If $q>(p/q)^s$, the Hankel procedure below gives an explicit one-sided height inequality, including $x>2^6$ at $(p,q,K)=(2001,1000,1)$ and $x>2^8$ at $(65537,65536,2)$. If $K=1$ and $q<p<2q$, every two ones are separated by at least
$$
G(p,q)=1+\max\{j\ge0:p^j(p-q)\le q^{j+1}\}
$$
positions. The sparse height inequality below yields $\log_2 x=\Omega_a(q^2\log_2 q)$ as $q\to\infty$ with $p-q=a$ a fixed positive integer and $\gcd(p,q)=1$. Explicit instances are in Appendix A.

**Corollary 5.1 (Asymmetric upper-edge aligned $\{12,21\}$ orbits).** Use the orbit and tail definitions of Theorem 5(1). Let $\tau\in\{1/8,137/1152,1009/9000\}$ and assume $f_n<\tau$ for every $n\ge0$. With $y=\gamma_0+f_0$ and
$$
k_*=\max\{k\ge0:9^{k+1}(\tau-1/9)<8^k\},\qquad G_\tau=k_*+1,
$$
consecutive ones are separated by at least $G_\tau$ positions, $\omega\in((1-\tau)/8,1/9]$, and $y>2^h$, $\nu_0>2^{h+1}$ with the certified $h$ in Table 2. All three bounds exceed the exhaustive search exponent of [7] using the original digit sequence without pairing. In particular the $\tau=1/8$ bound holds for the asymmetric tail class with $\omega\in(7/64,1/9]$.


## 2. Rank plateaus and bordered minors

### Proof of Theorem 1

Write $c_j=(\varepsilon_{i+j}^{(\alpha)})_{\alpha,i}$ and let $\pi$ delete the bottom coordinate of each channel. Let $\sigma$ delete its top coordinate, with both output spaces ordered by channel and then by the remaining position. Then $\pi c_{j+1}=\sigma c_j$. At a post-plateau jump with $N>2$, write $c_{N-2}=\sum_{j=0}^{N-3}a_jc_j$ using $V_{N-1}=V_{N-2}$. Shifting this equation and deleting the bottom coordinates gives $\pi c_{N-1}=\sum_{j=0}^{N-3}a_j\pi c_{j+1}\in\pi V_{N-1}$. For $N=2$, the equality $V_1=V_0=\{0\}$ gives $c_0=0$ and the same equation is an empty sum. For $r=1$, both deletions have zero-dimensional output, so the projection identity still holds. In every case $\dim\pi V_N=\dim\pi V_{N-1}$ while $\dim V_N=\dim V_{N-1}+1$. Rank–nullity for $\pi|_{V_N}$ proves the bottom-intersection increment. The intersection dimension never decreases and is at most $s$.

For the plateau location, scan the increments $\dim V_{i+1}-\dim V_i$ starting at $i=0$. There are at most $sr$ ones. Before the first run of $\Delta$ zeros, each run of zeros has at most $\Delta-1$ entries and must end with a post-plateau jump. There are at most $s$ such earlier runs. A run of $\Delta$ zeros exists since the rank is bounded, and its start has index at most $sr+s(\Delta-1)$.

For the transpose, write $u_i^{(\alpha)}=(\varepsilon_{i+j}^{(\alpha)})_{j=0}^m$. Use the same two deletions on $\mathbb F^{m+1}$, so $\pi u_{i+1}^{(\alpha)}=\sigma u_i^{(\alpha)}$. If $W_{r-1}=W_{r-2}$, express each $u_{r-2}^{(\alpha)}$ by rows at positions $i<r-2$. Shifting and projecting shows $\pi u_{r-1}^{(\alpha)}\in\pi W_{r-1}$ for all $\alpha$. At $r=2$ the equality is $W_1=W_0=\{0\}$ and these expressions are empty. If $m=0$ both projections again have zero-dimensional output. The projection kernel is $\mathbb F\mathbf e_m$, so a strict increase must add precisely this line. If some later step is flat, the same shift argument puts the following step in the previous span because that span already contains the projection kernel. Iteration proves permanence. A subsequent post-plateau jump would require just such a flat step and is therefore impossible.

For a primal sharpness witness with $r\ge2$ over $\mathbb Q$, assign $r-1$ distinct nonzero rational numbers $\lambda_{\alpha,h}$ to each channel, all distinct across channels. Start that channel with $\sum_h\lambda_{\alpha,h}^i$ at time $i$. Its $r-1$ mode vectors $(\lambda_{\alpha,h}^i)_{i=0}^{r-1}$ are independent in their channel, and the first $s(r-1)$ columns span the direct sum of the mode spaces by Vandermonde invertibility in the time index. Projection deleting the bottom coordinates is injective on that direct sum by a second Vandermonde determinant in each channel. Add a unit spike in each channel at a different index $b_\alpha$, with $b_1\ge s(r-1)+2r$ and $b_{\alpha+1}-b_\alpha\ge r+2$. A spike first enters a column in that channel's bottom coordinate. That vector is independent modulo the mode span and the coordinates of the already spiked channels. With it the entire channel space is spanned, so the remaining appearances of that spike create no further increase. Each first appearance follows a flat step. This yields exactly $s$ post-plateau jumps, as does the simpler witness over any field with $r=1$ and separated unit spikes in the distinct channels after an initial zero. For the transpose take all channels zero except a unit spike at index $m+1$ in the last channel. At $r=1$ all rows vanish and at $r=2$ the new row is $\mathbf e_m$. This works for every $s$ and every field.

![](supplement/figures/fig1_burst_plateau_phase_diagram.png)

**Figure 1.** Left, exact rank trajectories of the rational witnesses and the common transpose witness. Right, the shared drift budget for margin $1/2$ and four certified small-drift examples. The sign-test failure markers refer to the explicit small-inverse-slope test of [4], and the drift scale shown for comparison is the unit-coefficient reference $\sqrt{mn\log_2 n}$ at the largest plotted block length.

### Proof of Theorem 2

Hadamard's inequality follows by orthogonally projecting each vector off the span of its predecessors, preserving determinant magnitude and only reducing the norms. Border the signed matrix $\mathbf1-2M$ by an initial row and column of ones. Subtract the first row from the others and expand in the first column, obtaining determinant magnitude $2^\rho|\det M|$. Each bordered row has norm $\sqrt{\rho+1}$. This proves the classical bound in (1) [17]. The binary Sylvester cores of orders $3$ and $7$ attain it.

For (2), instead border with top row $\mathbf1$ and lower rows $(0,M_{t,*})$. This bordered determinant has magnitude $|\det M|$. A lower row with $n_t=\sum_j M_{tj}$ ones can be shifted by subtracting $p_t$ times the top row. Its squared norm becomes $n_t-2p_tn_t+(\rho+1)p_t^2$, minimized at $p_t^*=n_t/(\rho+1)$. The resulting norm square is $\phi(n_t)=n_t(1-n_t/(\rho+1))$. A zero row gives determinant zero. Otherwise, $\log\phi(v)=\log v+\log(1-v/(\rho+1))$ is strictly concave on $(0,\rho+1)$ because its second derivative is $-v^{-2}-(\rho+1-v)^{-2}$. Jensen bounds the product of the $\phi(n_t)$ by $\phi(\overline n)^\rho$, with equality in Jensen only for equal row sums. The total density bound gives $\overline n\le r\le\rho/2$, where $\phi$ is increasing, and the top row contributes $\sqrt{\rho+1}$. Applying Hadamard instead to the original columns gives $r^{\rho/2}$ under the per-column cap. Dividing the square of the bordered bound by $r^\rho$ yields the stated exact condition. At the three listed pairs the ratio exceeds one and the minimum selects the column term. For (3), each weighted column has squared norm at most $r2^{2W}$, which gives the result, including the determinant convention for order zero.

## 3. Propagation across rank plateaus

### Proof of Theorem 3

Set $U_i=V_ix_i$. The endpoint equation $2^{L_{\omega_i}}x_{i+1}=Px_i+c_{\omega_i}$ and $QV_{i+1}=2^{L_{\omega_i}}V_i$ imply
$$
QU_{i+1}=PU_i+c_{\omega_i}V_i,\qquad
QZ_{i+1}-PZ_i=V_i\big(Cc_{\omega_i}-(P-2^{L_{\omega_i}})c_0\big).
$$
In particular $A_0=0$. For positive starts $U_i>0$ and $U_{i+1}>U_i$ since $P>Q$ and $c_{\omega_i}>0$. Iterating the first equation gives $U_0B^i\le U_i\le[U_0+2^Wc_{\max}/(P-Q)]B^i$. As $U_0\ge1$, this yields $CU_0B^i\le Z_i\le\Gamma CU_0B^i$ with the $\Gamma$ stated in the theorem.

For $W>0$, $V_iA_{\omega_i}\le 2^W(Cc_{\max}+Qc_0)$, using $V_i2^{L_{\omega_i}}=QV_{i+1}$ and dropping a nonpositive term. Thus $F_{i+1}\le BF_i$. Also $C\ge P-Q$, so $\widetilde\delta'\ge 2^Wc_0$ and, since $c_0>0$, the inequality is strict. For $W=0$, all used totals equal $D$ and $V_i=1$, so the right side is at most $(P-Q)(c_{\max}-c_0)$. The shift again gives $F_{i+1}\le BF_i$, and $Z_i$ is strictly increasing in this case. In both cases $Z_v\le F_i$ for every $v\le i$, by the increase of $U_i$ and the upper bound on $c_0V_i$ in the weighted case.

Let $K(X)=\sum_j k_jX^j$ have integer coefficients and annihilate the channels for $r$ shifts, meaning $\sum_j k_jw_{i+j}^{(\alpha)}=0$ for $0\le i<r$. Then $Y_i=\sum_j k_j Z_{i+j}$ satisfies $QY_{i+1}=PY_i$ for those shifts. As $P$ and $Q$ are coprime, $Q^r\mid Y_0$. If $c_0^{\rm col}$, the initial Hankel column, is zero, take $K=1$. Positivity gives $0<Z_0$ and $Q^r\le Z_0$. This is the rank-zero escape at column zero.

Otherwise, call a dependent column an escape if its relation to the preceding pivot columns fails when applied to the corresponding $Z$ entries. Such a column exists in the verified prefix. Indeed, the first $\Delta$-wide plateau from Theorem 1 has constant rank $a$ from $N_0$ through $N_0+\Delta$, with $1\le a\le sr$. If there were no escape up to and including column $N_0+\Delta-1$, the last column of the plateau would interpolate in $a$ pivot columns with indices at most $N_0-1$. The absolute values of the Cramer coefficients are at most $M_{\det}(r,sr,W)$ because the pivot determinant is a nonzero integer and the numerator is a channel minor. For a smaller minor, pad by an identity to order $sr$, which preserves the determinant and column cap. The growth sandwich would give
$$
CU_0 B^{N_0+\Delta-1}\le Z_{N_0+\Delta-1}
\le a M_{\det}(r,sr,W)\Gamma CU_0B^{N_0-1},
$$
contradicting the growth test. These columns and the $r$ shifts of the state lie in the available prefix by $N_0\le sr+s(\Delta-1)$ and the stated size of $N_{\rm tot}$. The first escape $C_*$ can occur before the guaranteed plateau, so the argument uses its existence up to the plateau's end.

Use pivot column indices $0=c_1<\cdots<c_\rho<C_*$. At any dependent column $v$ with $a$ preceding pivots, select $a$ rows giving an invertible square $M_0$ on these pivots. Write $\mathbf c_v$ for the entries of the column on those rows, and $\mathbf Z_{\mathrm{cols}}$ for the pivot state entries. The Cramer row–column equality is
$$
\mathbf Z_{\mathrm{cols}}^T(M_0^{-1}\mathbf c_v)
=(\mathbf Z_{\mathrm{cols}}^T M_0^{-1})\mathbf c_v.
$$
Clearing $\det M_0$ expresses the nonzero null-relation value at escape as the difference of $\det M_0\,Z_v$ and $\sum_{u=1}^a \det(M_u^{\rm row})(R_u)_v$, where $M_u^{\rm row}$ replaces row $u$ by $\mathbf Z_{\mathrm{cols}}^T$ and $R_u$ is row $u$ of the selected channel matrix. At nonescape columns this difference is zero. Expansion along the replacement row bounds the sum in absolute value by $C_a F_{c_a}$, since each pivot state is at most $F_{c_a}$ and each channel entry is at most $2^W$. Expansion of the original minor along a row also gives $|\det M_0|\le a2^W M_{\det}(r,a-1,W)\le C_a$.

When $c_{a+1}>c_a+1$, all intervening columns are dependent and pre-escape. At the last of them, the row identity and $|\det M_0|\ge1$ give $Z_{c_{a+1}-1}\le C_aF_{c_a}$. Adding the shift gives $F_{c_{a+1}-1}\le(C_a+1)F_{c_a}$. The subsequent pivot costs at most a factor $B$, as does a pivot immediately following the preceding pivot. The indices $a$ with gaps correspond to actual post-plateau jumps, so their number is at most $s$ by Theorem 1. Hence $F_{c_\rho}\le B^{\rho-1}F_0\prod_j(C_{\rho_j}+1)$.

For $C_*=c_\rho+1$, $|\det M_0|Z_{C_*}\le B C_\rho F_{c_\rho}$. Adding the bound on the replacement-row sum gives $|Y_0|\le2B C_\rho F_{c_\rho}$. If $C_*>c_\rho+1$, the pre-escape equality bounds $|\det M_0|Z_{C_*-1}$ by $C_\rho F_{c_\rho}$. Multiplying $Z_{C_*}\le BZ_{C_*-1}+(B-1)\widetilde\delta'$ by $|\det M_0|$ and bounding the correction using $|\det M_0|\widetilde\delta'\le C_\rho F_{c_\rho}$ yields
$$
|Y_0|\le[B+(B-1)+1] C_\rho F_{c_\rho}=2B C_\rho F_{c_\rho}.
$$
This keeps the same determinant on both consecutive columns and eliminates any cost depending on the terminal plateau length. Combining the estimates gives the claimed bound. Padding each cofactor by an identity allows it to be charged to a larger cofactor order. Since intermediate ranks are distinct, one may assign their charges to the largest distinct ranks below the final available rank.

For clarity, the weighted bound gives for $u=sr$
$$
\log_2(C_u+1)\le 1+2\log_2 u+uW+\tfrac{u-1}{2}\log_2 r.
$$
Consequently $\log_2 F_0\ge r[D-sg-s(s+1)W-\tfrac12 s(s+1)\log_2 r]-O(s\log_2(2sr))$. For fixed $s$, let $J=D-sg-s(s+1)W$ and choose an integer $r$ of order $2^{2J/(s(s+1))-2}$ as $J\to\infty$. Then the bracket is bounded below by a positive constant, and the subtracted logarithm is $o(r)$. A bound for $x_0$ follows from any explicit coefficient $F_0\le A_* x_0$, subtracting $\log_2 A_*$ from the logarithmic height. Section 4 gives such a coefficient and Appendix A records its use for concrete dictionaries. If the excess bound holds indefinitely, the finite length test may be met for any such $r$ and any $B>1$.

For a non-bounded rational orbit with common odd denominator $b$, use $\widehat Z_i=bZ_i$. Each $\widehat Z_i$ is integral because an odd-denominator Syracuse step divides out only the power of two in the numerator. Put $d_i=Q\widehat Z_{i+1}-P\widehat Z_i$. Boundedness of $d_i$ and $B>1$ give
$$
A=\widehat Z_0+\sum_{j\ge0}\frac{d_j}{QB^{j+1}},\qquad
\widehat Z_i=AB^i-\sum_{j\ge i}\frac{d_j}{QB^{j-i+1}}.
$$
The remainder is at most $\sup_j|d_j|/(P-Q)$ in absolute value. If $A=0$, the state and the orbit are bounded. If $A\ne0$, the ratio $|\widehat Z_i|/B^i$ is bounded below away from zero eventually. Enlarge $\Delta$ until
$$
|A| B^\Delta>sr M_{\det}(r,sr,W)(|A|+H)+H.
$$
If $N_0\ge1$, this implies the last column of the guaranteed plateau escapes or an earlier one does, by the same comparison using $|\widehat Z_i|\le |A|B^i+H$ and $|\widehat Z_i|\ge |A|B^i-H$. If $N_0=0$, all its columns are zero, and increasing $\Delta$ to ensure $|A|B^{\Delta-1}>H$ forces an escape there. An initial zero column with $\widehat Z_0=0$ is a live rank-zero plateau. If the first escape occurs there, $\widehat Z_{C_*}\ne0$ while $\widehat Z_i=0$ for $i<C_*$. The null relation is a monomial, so $Q^r\le|\widehat Z_{C_*}|\le\max(1,B-1)H$ when $C_*>0$, by the last state recursion, and $Q^r\le|\widehat Z_0|\le |A|+H$ when $C_*=0$. If the first pivot occurs after zero with no escape, the preceding zero state gives $|A| B^{c_1-1}\le H$ and hence $F_{c_1}\le (3/2)BF_0$ for $F_i=|A|B^i+2H$. If its index is positive, the initial pivot is itself a post-plateau jump, and beginning the telescoping there costs at most $(3/2)B$. In this case one may charge the extra $B$ separately. For a first pivot at zero there is no extra cost.

At a subsequent intermediate plateau, the sharper estimate is $|\widehat Z_v|\le C_a(|A|B^{c_a}+H)$, giving $F_v\le C_a(|A|B^{c_a}+H)+3H\le(C_a+1)F_{c_a}$ since $C_a\ge1$. The envelope satisfies $F_{i+1}\le BF_i$ and bounds all earlier state magnitudes. At the final escape use $|\widehat Z_{C_*}|\le B|\widehat Z_{C_*-1}|+(B-1)H$ in the delayed case, and $|\widehat Z_{C_*}|\le B F_{c_\rho}$ in the immediate case. This proves the rational inequality with the possible initial factor $(3/2)B$. The resulting uniform rational bound is $3 B^{sr+1}F_0(C_{sr}+1)^{s+1}$, sufficient for Section 4.

The non-bounded hypothesis matters. The negative orbit $-5\to-7\to-5$ has $Z_i\equiv0$ with reference $12$. For a different exact control, take binary channels $e^{(1)},e^{(2)}$ on the periodic label word $(0,0,1,2,0,1,2,0,0,0,1,2)$ with $e_i^{(2)}=e_{i-1}^{(1)}$ at every $i\ge1$. The bounded state $Z_i=-e_i^{(2)}$ satisfies $16Z_{i+1}-27Z_i=-16e_i^{(1)}+27e_i^{(2)}$ and belongs to the channel row span. It annihilates every kernel vector. Adding $(27/16)^i$ gives a non-bounded solution of the same recurrence. This control concerns the recurrence and does not require the resulting rational sequence to be a Syracuse orbit.

### Proof of the strided part of Theorem 3

With equal totals $\ell_i=Z_i$ grows by at least $B$ at each step, because the reference intercept is minimal and the drive is nonnegative. It starts at $\ell_0\ge c_0$. Distinct equal-total words have distinct intercepts by the residue argument in Section 5, so $\widetilde\delta'=c_{\max}-c_0>0$. For $W>0$, $\ell_i=CU_i$ starts at $\ell_0\ge C$ and $QU_{i+1}=PU_i+c_{\omega_i}V_i>PU_i$. In both cases $\ell_iB^t\le Z_{i+t}$ whenever the indices are available. Thus $n_0$ exists in the stated prefix and is at most $n_{0,\max}$. For either case the difference $F_i-\ell_i$ is strictly positive and at most $\delta S_{\rm thr}$. Since $F_{i+1}\le BF_i$,
$$
\ell_{n_0}B^t\le Z_{n_0+t}<F_{n_0+t}\le B^t F_{n_0}
\le(1+\delta)\ell_{n_0}B^t.
$$

Use the $sr$ by $M$ matrix whose entry at row $(\alpha,i)$ and column $j$ is $w_{n_0+i+jT}^{(\alpha)}$, for $0\le i<r,\ 0\le j<M$. Its last forcing index is at most $N_{\rm tot}-1$. Let $R_{\alpha,i}$ be the sum of that row. Multiplication of the matrix by a vector in $\{0,1\}^M$ produces an integer in $[0,R_{\alpha,i}]$ in each coordinate. Mutual exclusivity gives $\sum_\alpha R_{\alpha,i}\le2^WM$ separately for each $i$. The arithmetic–geometric mean inequality bounds the number of attainable vectors by
$$
\prod_{i,\alpha}(R_{\alpha,i}+1)\le(1+2^WM/s)^{sr}<2^M.
$$
For overlapping binary channels each row sum is at most $M$, so the corresponding bound is $(M+1)^{qr}<2^M$. Two distinct binary vectors therefore have the same image. Their difference $k$ is nonzero, belongs to $\{-1,0,1\}^M$, and annihilates all the rows.

Let $u$ be the last index with $k_u\ne0$. The earlier absolute sum is at most $(1+\delta)\ell_{n_0}(B^{uT}-1)/(B^T-1)<\ell_{n_0}B^{uT}$, since $B^T-1>1+\delta$. This inequality includes $u=0$, when the earlier sum is zero. The final term has absolute value at least $\ell_{n_0}B^{uT}$, so $Y_0\ne0$. For $Y_i=\sum_j k_jZ_{n_0+i+jT}$ the channel cancellation gives $QY_{i+1}=PY_i$ for $0\le i<r$. The last state is within the specified prefix. Since every $Y_i$ is integral and $\gcd(P,Q)=1$, $Q^r$ divides $Y_0$. Adding the earlier absolute sum and the upper bound for the final term gives $|Y_0|<(2+\delta)\ell_{n_0}B^{(M-1)T}$.

If $n_0>0$, then $F_{n_0-1}\le\ell_{n_0-1}+\delta S_{\rm thr}<(1+\delta)S_{\rm thr}$. Hence $\ell_{n_0}<F_{n_0}\le BF_{n_0-1}<B(1+\delta)S_{\rm thr}$, in contradiction with the first numerical gate. Therefore $n_0=0$. For $W>0$ use $\ell_0=CV_0x_0\le2^WCx_0$. For $W=0$, write $X=Q^r/((2+\delta)B^{(M-1)T})$. The second gate gives $c_0\le X/2$, so $(P-Q)x_0=\ell_0-c_0>X/2$. The product case has nonnegative drive and the same shift bound by the construction in Section 4.

In the rational case, the representation $\widehat Z_i=AB^i-e_i$ with $|e_i|\le H$ follows by summing the bounded drive as in the first part. Non-boundedness gives $A\ne0$. If $H=0$, the homogeneous recursion gives $Q^r\mid\widehat Z_0$ for every $r$, forcing $A=\widehat Z_0=0$. Thus $H>0$. At and after the specified $n_0$, $\widehat Z_{n_0+t}$ has the sign of $A$ and absolute value between $(1-\delta/3)|A|B^{n_0+t}$ and $(1+\delta/3)|A|B^{n_0+t}$. The ratio of these constants is at most $1+\delta$ for $\delta\le1/2$. Apply the same cancellation and geometric comparison, with lower scale $(1-\delta/3)|A|B^{n_0}$. Even if the upper envelope is attained, the earlier sum satisfies a strict inequality, giving the stated strict bound with $|A|B^{n_0}$. When $n_0=0$, $|A|\le|bZ_0|+H$. Otherwise minimality gives $|A|B^{n_0}<3BH/\delta$.

## 4. Exclusion at growing aligned scales

### Proof of Theorem 4 and its corollaries

Use Theorem 3 with $k=n_j$, $s=m_j-1$ and $r=\lceil6/\varepsilon\rceil$. Omit subscripts temporarily. Discard unused words when taking the maximum intercept, keeping the reference word if necessary. Every used total satisfies $L\le D+W$, and the reference has $L_0\le D$. The formula for $c(w)$ gives $c(w)\le 2^{L-k}(P-2^k)$, since the remaining $k-i$ valuations in the word sum to at least $k-i$. Thus $c_{\max}<2^{D+W-k}P$, $c_0<2^{D-k}P$, and $P-Q\ge1$ by integrality. In the mixed case these estimates give
$$
F_0\le 4x_0\,2^{D+2W}P^2,\qquad
\log_2 F_0\le \log_2 x_0+3D+2W+2g+2.
$$
Indeed, $Z_0\le2^W(Px_0+c_0)$ and the shift is at most $2^W(Pc_{\max}+Qc_0)$, and each of the four terms is at most $x_0 2^{D+2W}P^2$. When $W=0$, the sharper $F_0=(P-Q)x_0+c_{\max}$ gives $\log_2F_0\le\log_2 x_0+2D+g+1$. For the rational extension, the bound on $\sup|d_i|$ uses $2^W b(Pc_{\max}+(P+Q)c_0)$ by the channel identity and $V_i2^{L_{\omega_i}}=QV_{i+1}$. Thus $|A|+2H\le|bZ_0|+3H$, with $H=\sup|d_i|/(P-Q)$, giving the same mixed logarithmic bound with an additive $O_{x_0,b}(1)$ instead of $\log_2 x_0+2$. All these estimates use $P-Q\ge1$ and do not require a drift lower bound.

The weighted minor bound yields
$$
(s+1)\log_2(C_{sr}+1)
\le(s+1)\big[1+2\log_2(sr)+srW+\tfrac12(sr-1)\log_2r\big]
=O_\varepsilon(m^2(1+W)),
$$
since $\log_2 m\le m-1$. In the positive case $\log_2 F_0\ge r(D-sg)-1-O_\varepsilon(m^2(1+W))$, also valid when the first column is zero. The rational case may subtract one more $g$. To compare with the upper bound it is helpful to retain this charge. Since $g\le(\beta-1)n_j\le(\beta-1)D_j$, even the total of $3D_j+3g_j$ is at most $3\beta D_j<5D_j$. The margin gives $r(D_j-s_jg_j)\ge6D_j$. The difference is at least $D_j-o(n_j)-O_{x_0,b}(1)$, which tends to infinity since $D_j\ge n_j$. The rank-zero rational case obeys the same weaker inequality from its direct bound. This proves the exclusion.

For Corollary 4.1, let $\eta=\alpha-(m-1)(\beta-\alpha)>0$. Then $D_j/n_j\to\alpha$ and $g_j/n_j\to\beta-\alpha$. Consequently the margin holds with some fixed positive $\varepsilon$ once the scale is large. On the first $M$ blocks, $|E_i|\le C_0+M/n_j$ for $0\le i\le M$. Take $r$ fixed and choose a constant upper width, for example $2\lceil C_0+1\rceil$. The logarithm of the plateau growth test numerator is $O(n_j)$ by the intercept estimate and integrality of $P-Q$, while $\log_2 B$ is of order $n_j$. Hence a constant $\Delta$ and a constant $M$ suffice. For large $j$ this choice satisfies $M/n_j\le1$, so the width bound used to compute it is valid. Theorem 4 now gives the exclusion. At equality $\eta=0$ there is no fixed margin. The statement at a nonintegral cutoff follows by taking the greatest eligible integer. At each fixed admissible scale, its finite height is given by the inequality in Theorem 3, with the choice of order optimized within the available prefix.

For Corollary 4.2, if the ratio of $m_j$ to the asserted minimum had a subsequence tending to zero, then $m_jg_j/D_j\to0$ and $m_j^2(1+W_j)/n_j\to0$ along that subsequence. The necessary prefix and least-total assumptions would apply with $\varepsilon=1/2$, contradicting Theorem 4. Thus the ratio is bounded below eventually. When $W_j=O(1)$ and $g_j=O(\sqrt{n_j})$, the displayed bound implies $P(n_j)\gg\sqrt{n_j}$. It is a lower bound on that scale; divergence of $P(n_j)/\sqrt{n_j}$ is a different conclusion.


### Linear budgets for Theorem 4

Set $\delta=1/64$ and $h=103/100$. The integer comparison $129^{100}<2^{703}$ gives $\log_2(2+\delta)<h$. Minimality of $T$ gives $Tg\le h+g$. The comparison $3^{63}<2^{100}$ gives $\beta<100/63$, so $2-1/\beta<137/100$ and $3-1/\beta<237/100$.

For equal totals, the arithmetic–geometric mean condition with $M=as$ reduces to $2^a>(a+1)^r$. The choices $(a,r)=(17,4),(11,3)$ pass by $2^{17}>18^4$ and $2^{11}>12^3$. For the general width choose $a=7W+32$ and $r=6$. The condition is $2^a>(2^Wa+1)^6$. Since $2^Wa+1\le2^W(a+1)$, it suffices to show $2^{W+32}>(7W+33)^6$. The function $(W+32)\ln2-6\ln(7W+33)$ is convex because its second derivative is $6\cdot7^2/(7W+33)^2>0$. Its successive differences on integer $W$ increase. The comparison $2\cdot54^6<61^6$ gives a negative difference from $3$ to $4$, and $2\cdot61^6>68^6$ gives a positive difference from $4$ to $5$. Therefore its integer minimum is at $4$, where $2^{36}>61^6$.

Suppress the scale subscript and set $J=rD-(M-1)Tg$. When applying the mixed-total bound we need only take the maximum intercept over used words and the reference. Omitted labels contribute zero columns to the forcing for their channels, and reducing the maximum intercept can only shorten the required shift. Every used word has total at most $D+W$, and $c_0\le2^{D-n}P$ since its total is at most $D$. As in the Hankel proof, $c_{\max}\le 2^{D+W-n}P$. For equal totals, $W=0$ and
$$
\log_2 c_{\max}\le D-n+\log_2 P
=(2-1/\beta)D+(1-1/\beta)g .
$$
Thus the two forcing gates of Theorem 3(2) both hold once $J\ge(137/100)D+2g+K$ for an absolute constant $K$. Indeed the threshold costs at most $\log_2 c_{\max}+O(1)$, and the first gate adds at most $g+O(1)$. In the balanced case, if $S_i\le iD/n+K_0$, then
$$
c(w)=\frac{P}{3}\sum_{i=0}^{n-1}2^{S_i}3^{-i}\le \frac{2^{K_0}}{3} nP
$$
since $2^{D/n}<3$. Both forcing gates now hold once $J\ge D+2g+O(\log(2n)+K_0)$. For $W>0$, we use $C\le P$ and $P-Q\ge1$ to obtain
$$
2^Wc_0+\widetilde\delta'
\le 3\cdot 2^{D+2W-n}P^2.
$$
For example the term $2^W Cc_{\max}/(P-Q)$ is bounded by $2^{D+2W-n}P^2$, and each of the other terms is bounded by the same expression. The logarithm of this estimate is at most $(3-1/\beta)D+2W+2g+O(1)$. Therefore the mixed forcing gate holds if $J\ge(237/100)D+2W+3g+K$ after increasing $K$ by an absolute constant. When $W=0$ the general-width criterion may use the equal-total estimates with $r=6$.

Under the stated equal, balanced, and general-width conditions, respectively, $J$ is at least
$$
(137/100+\varepsilon)D+2g,\qquad
(1+\varepsilon)D+2g,\qquad
(237/100+\varepsilon)D+2W+3g,
$$
by $Tg\le h+g$. These margins imply the corresponding forcing gates for all sufficiently large $n$, including the balanced logarithmic loss. Once $n_0=0$, the height inequalities give $\log_2 x_0>J-D-g-W-O(1)$ since both $C$ and $P-Q$ are at most $P$. In every case the right-hand side diverges at fixed margin. The argument explicitly applies for arbitrarily small positive $g$, with the prescribed $T$ and prefix length.

For the rational extension, $|bZ_0|\le 2^W(P|a|+bc_0)$. In the mixed case the absolute drive on $\widehat Z$ is at most $b\,2^W(Cc_{\max}+(P+Q)c_0)$, using $2^{L_{\omega_i}}V_i=QV_{i+1}$. Division by $P-Q\ge1$ gives $H=O_b(2^{D+2W-n}P^2)$. Consequently $\log_2\max(|bZ_0|+H,3BH/\delta)\le (237/100)D+2W+3g+O_{a,b}(1)$. For equal totals $H\le b(c_{\max}-c_0)$ and $|bZ_0|\le(P-Q)|a|+bc_0$, so the corresponding logarithmic bound is $(137/100)D+2g+O_{a,b}(1)$, or $D+2g+O_{a,b,K_0}(\log(2n))$ under balance. These bounds are strictly below $J-\log_2(2+\delta)$ eventually, contradicting the rational conclusion of Theorem 3(2).

For the linear bound of Corollary 4.2, suppose $m(1+W)(1+g)\le D/16$ on an unbounded subsequence. Since $7W+32\le32(1+W)$ and $h+g\le h(1+g)$, the general-width left-hand side is at most $(32h+3/2)m(1+W)(1+g)$, using $2W+3g\le3(1+W)(1+g)$ and $m\ge2$. This is less than $(363/100-1/2)D$. It would imply the excluded general-width condition with $\varepsilon=1/2$. When $g\to0^+$ and $W=0$, $17(0.15)(103/100)<263/100$, so a sufficiently small fixed positive margin excludes $m\le0.15D$ for all sufficiently large scales. Here $D/n\to\beta$ and $0.15\beta>0.237$, the latter following for example from $3^{50}>2^{79}$. With balance, $11(0.176)(103/100)<2$ gives the asserted improved coefficient by the same argument. The proof also gives an effective cutoff for a given start, since all scale and height losses were bounded explicitly up to constants depending only on the fixed start, denominator, and balance bound. A linear-in-$n$ consequence of the general estimate requires bounded width and drift.

### Proof of Corollary 4.3

Write $S_i=\sum_{j<i}e_j$ for the template prefix sums. Switching positions $p_t,p_t+1$ from $(1,2)$ to $(2,1)$ changes only $S_{p_t+1}$, from $S_{p_t}+1$ to $S_{p_t}+2$. From the intercept formula it adds $\Delta_t=3^{k-2-p_t}2^{S_{p_t}+1}>0$. Since the sites are disjoint, each addition is independent of the others. With switch bits $\eta^{(t)}(w)$ this gives $c(w)=c_{\min}+\sum_t\Delta_t\eta^{(t)}(w)$. In site order the valuations $v_2(\Delta_t)=S_{p_t}+1$ increase strictly. Subtracting two different sums leaves a unique term of least valuation, so all $2^q$ sums are distinct. For any $q\le\min(D-k,2k-D)$ the word $(1,2)^q$ followed by $2k-D-q$ ones and $D-k-q$ twos has the required length, total, and sites. In Table A7 the sites come from the Beatty template $e_i=\lfloor(i+1)D/k\rfloor-\lfloor iD/k\rfloor$, whose total follows by telescoping and whose $(1,2)$ sites cannot overlap.

Put $Z_i=(P-Q)x_i+c_{\min}$. Substituting the intercept identity gives $QZ_{i+1}-PZ_i=(P-Q)\sum_t\Delta_t\eta^{(t)}(w_i)$. The drive is nonnegative and at most $(P-Q)(c_{\max}-c_{\min})$. Thus $Z_i$ is positive and increasing, and $F_i=Z_i+c_{\max}-c_{\min}$ satisfies $F_{i+1}\le BF_i$. Iteration gives $(P-Q)x_0 B^i\le Z_i\le\Gamma(P-Q)x_0 B^i$ since $x_0\ge1$. The binary channels can overlap. Every order-$a$ pivot minor obeys $H_{\rm b}(a)$ by Theorem 2(1), including when all channels are active in a column. Theorem 1 and this sandwich give a first escape by the prefix argument of Theorem 3. A vanishing first column gives $Q^r\mid Z_0$. At positive rank the row Cramer equality gives cost $C_a+1$ at each intermediate plateau of rank $a$ because $Z_v\le F_i$ for $v\le i$. The final escape uses the same factor $2BC_a$ as in Theorem 3 since its derivation uses the shift and the cofactor estimate only. This proves the height inequality. Identity padding assigns the costs to the largest $q+1$ distinct available ranks, yielding Table A7.

At growing scales $u=q_jr$ and $\log_2 H_{\rm b}(u-1)=(u/2)\log_2u-u+1$, so
$$
(q_j+1)\log_2(C_u+1)\le(q_j+1)[1+(2+u/2)\log_2u]
=O_\varepsilon(q_j^2\log_2(2q_j)).
$$
At margin $1/2$, $r=12$ gives the explicit bound $(q_j+1)[1+(2+6q_j)\log_2(12q_j)]$. The equal-total estimate gives $\log_2 F_0\le\log_2 x_0+2D_j+g_j+1$. The lower bound is at least $r(D_j-q_jg_j)-1-o(n_j)\ge6D_j-1-o(n_j)$, a contradiction since $D_j\ge n_j$ and $g_j\le(\beta-1)D_j$. For a non-bounded rational start $a/b$, the drive after multiplication by $b$ divided by $P-Q$ is bounded by $b(c_{\max}-c_{\min})$. The rational envelope proof of Theorem 3 thus applies with the binary minors, an initial scale at most $|bZ_0|+3b(c_{\max}-c_{\min})$, and the factor $3B^{qr+1}$. The scale log is at most $2D_j+g_j+O_{a,b}(1)$, so even charging one extra $g_j$ yields a contradiction.

The growth condition implies $q_j=o(\sqrt{n_j/\log n_j})$. For $q_j<n_j^{1/4}$ this follows directly, and otherwise $\log q_j\ge(\log n_j)/4$. For example, on lower convergents to $\beta$, $g_j=O(1/n_j)$ and the explicit template supplies linearly many sites. For $0<\delta<1/2$, $q_j=\lceil n_j^{1/2-\delta}\rceil$ meets both growing-scale gates. The symbolic class includes itineraries using every available word, which have $P(n_j)\ge2^{q_j}\ge2^{n_j^{1/2-\delta}}$, above every fixed power of $n_j$. The finite-prefix exclusion also covers itineraries using only a subset of the available words.

For the strided extension, write $v=\log_2q+4\ge4$. The definition of $t(q)$ gives $2^{t(q)}\ge16q v^2$ and $t(q)\le v+1+2\log_2 v\le2v+1$. The last inequality follows from $\log_2v\le v/2$ for $v\ge4$, by differentiation from equality at $4$. Now $16qv^2>4q(2v+1)+1$, so $2^{t(q)}>4q t(q)+1$. Raising to the power $4q$ gives the overlapping-channel pigeonhole condition. The equal-total estimates for shifts, heights, and the rational anchor use only $c_{\max}\le2^{D-n}P$ and remain valid for the product drive. Taking $r=4$ and this $M$ proves the strided extension with the stated budget. For a Beatty template every switched prefix sum is at most $iD/n+1$ because only one switch can change a given prefix sum. This yields $c_{\max}<2nP/3$ by the balanced-intercept calculation, which can be used directly in the finite gates. Along below-critical convergents there are linearly many available disjoint sites in the explicit template of Corollary 4.3, and $g=O(1/n)$. Taking $q=\lfloor c n/\log_2n\rfloor$ at small fixed $c$ gives $M=O(c n)$ with $t(q)=O(\log n)$, so the budget holds with a fixed margin. The dictionaries then have size $2^{\Omega(n/\log n)}$ and entropy per step on the order of $1/\log n$.

## 5. Scalar windows and sparse digits

### A scalar height lemma

Suppose $P>Q>1$ are coprime integers, $B=P/Q$, and the positive integers $U_i$ obey $QU_{i+1}-PU_i=A\eta_i$ with nonzero integer $A$ and $\eta_i\in\{0,1\}$. Assume $L B^i\le U_i\le H B^i$, with $0<L\le H$. Write $h=\log_2 H$, $\xi=\log_2(H/L)$, $D'=\log_2Q$, $g'=\log_2B$. If the ones have gap at least $G\ge1$, let $J(a,v)$ be a bound for determinants of order $a$ cut from $v$ consecutive channel rows, with $J(0,v)=1$. We use
$$
J(a,v)=\min\left(\frac{(a+1)^{(a+1)/2}}{2^a},\lceil v/G\rceil^{a/2}\right).
$$
The first bound comes from Theorem 2(1), and the second from the column norm because at most $\lceil v/G\rceil$ ones occupy $v$ consecutive times. The paired-window computations use just the first term when $G=1$.

Let $R\ge2$ and let $m$ be the largest nonsingular leading indicator Hankel order at most $R$, allowing $m=0$. For $m\ge2$,
$$
h\ge (m-1)D'-m g'-\log_2 m-\log_2 J(m-1,m-1). \tag{5.1}
$$
For $1\le m<R$, if
$$
h+mg'+\log_2(m+1)+\log_2 J(m,m)<RD', \tag{5.2}
$$
then
$$
g'(R-1-m)\le \xi+2\log_2 m+\log_2 J(m-1,m). \tag{5.3}
$$
Here and below an absent leading order $m=0$ gives $h\ge RD'$.

To prove these claims write $E$ for the forward shift operator. If $K$ is an integral polynomial with $(K(E)\eta)_i=0$ for $0\le i<r$, then $Y_i=(K(E)U)_i$ satisfies $QY_{i+1}=PY_i$ there, so $Q^r\mid Y_0$. For (5.1), take the first $m-1$ Hankel rows through column $m$. Their row rank is $m-1$ by the nonsingularity of the leading square of order $m$. Choose $m-1$ pivot columns. For each nonpivot column, Cramer's rule cleared by the pivot determinant gives an integral kernel vector supported on that column and the pivots. These two vectors span the kernel because their two free coordinates give independent vectors. Each has at most $m$ entries of absolute value at most $J(m-1,m-1)$. If both vanished on $(U_0,\ldots,U_m)$, that state row would be a linear combination of the $m-1$ rows. There would be a polynomial $C_1$ of degree at most $m-2$ with $U_i=(C_1(E)\eta)_i$ for $0\le i\le m$. Substituting $A\eta=(QE-P)U$ gives $(J_1(E)U)_i=0$ on that interval, where $J_1(X)=A-(QX-P)C_1(X)$ has degree at most $m-1$ and $J_1(B)=A\ne0$. Applying $QE-P$ gives $(J_1(E)\eta)_i=0$ for $0\le i<m$, contradicting the leading nonsingular square. Thus a kernel vector has nonzero $Y_0$ and $Q^{m-1}\le |Y_0|\le m J(m-1,m-1) HB^m$, as required.

For (5.2), solve for the monic degree-$m$ polynomial $G_1$ with $(G_1(E)\eta)_i=0$ for $0\le i<m$ in the nonsingular leading square. If $k<R$ were the first index of failure, then $k\ge m$. In the leading square of order $k+1$, replace columns $j=k,k-1,\ldots,m$ in descending order by the $G_1$ combination of original columns $j-m,\ldots,j$. By monicity these operations preserve the determinant. The upper right block is zero since for $i<m$ we have $i+j-m<k$. In the lower right square the entries with $i+j<k+m$ vanish and the entire antidiagonal $i+j=k+m$ equals the same nonzero failure value. Reversing columns makes this square triangular with nonzero diagonal. The top left square is nonsingular, contradicting maximality. Thus $G_1$ kills the digits for the first $R$ shifts. Multiplying by the leading determinant gives an integral $K$, with at most $m+1$ coefficients bounded by $J(m,m)$. Equation (5.2) forces $Y_0=0$ by divisibility and then $Y_i=0$ through $R$. The initial $m$ values of $U_i$ are a linear combination $\sum_{j<m}a_j\eta_{i+j}$, obtained using the leading square. Expansion in the state column bounds $\sum_j|a_j|\le m^2 J(m-1,m) HB^m$. The interpolation persists through $i=R-1$ because both sequences obey the monic recurrence for the required shifts. In the shifted digit rows the last index needed is at most $(R-1-m)+(m-1)<R$, including $m=1$. Comparing the lower envelope with the interpolant proves (5.3). If $m=0$ and the first nonzero digit has index $k<R$, the leading order $k+1$ has zero entries above the antidiagonal and that digit along it, contradicting $m=0$. The first $R$ digits therefore vanish. Applying divisibility with $K=1$ and $U_0>0$ gives the claimed order-zero bound.

Here is how the exact gate uses this lemma. Choose a cutoff $M$ and test an upper bound $h\le h_0$. For $1\le m<M$, use $M-1$ in place of $m$ in the increasing right-hand costs in (5.2) and (5.3). The resulting tests make (5.2) hold and the reverse strict inequality to (5.3) hold. Also require $RD'>h_0$. For $M\le m\le R$ it is enough to bound the right side of (5.1) from below at both endpoints for a concave minorant. The bordered version is concave because the curved cost is $(m/2+1)\log_2 m$. In the sparse version bound the separate $\log_2 m$ by $\log_2 R$ and use the cost
$$
S_G(m)=\tfrac{m-1}{2}\log_2(1+(m-1)/G).
$$
With $z=m-1\ge0$, its second derivative is $(2G+z)/(2\ln 2\,(G+z)^2)>0$. The resulting lower height function is strictly concave. Either endpoint certificate suffices, and the verifier takes the better lower bound of the two. It uses outward rational logarithm bounds at all integer arguments, and charges any known multiplicative scale in $H$ by adding its upper logarithm to $h_0$.

### Schur-complement interpolation and its finite horizon

Use the scalar lemma's notation and let $S_m$ be its nonsingular leading square. Write $\boldsymbol\gamma=(U_0,\ldots,U_{m-1})^T$. For any binary row $\boldsymbol\varepsilon^T$ define
$$
\mathcal D=\begin{pmatrix}0&\boldsymbol\varepsilon^T\\\boldsymbol\gamma&S_m\end{pmatrix},\qquad
\mathcal C=\begin{pmatrix}1&0&\mathbf0^T\\1&0&\boldsymbol\varepsilon^T\\\mathbf1&\boldsymbol\gamma&S_m\end{pmatrix}.
$$
Subtract $\boldsymbol\varepsilon^T S_m^{-1}$ times the bottom block of rows from the first row of $\mathcal D$. Its first row becomes $(-\boldsymbol\varepsilon^T S_m^{-1}\boldsymbol\gamma,\mathbf0^T)$. Expanding along it gives
$$
\boldsymbol\varepsilon^T S_m^{-1}\boldsymbol\gamma
=-\det\mathcal D/\det S_m=-\det\mathcal C/\det S_m,
$$
where the second equality follows by expanding along the first row of $\mathcal C$. In $\mathcal C$ subtract half the first column from each of the last $m$ columns. Their squared lengths are then $(m+2)/4$. The first two squared lengths are $m+2$ and $\|\boldsymbol\gamma\|_2^2$. Hadamard's inequality yields $(\det\mathcal C)^2\le (m+2)^{m+1}\|\boldsymbol\gamma\|_2^2/4^m$. For the interpolating row $\boldsymbol\varepsilon^T=(\eta_{R+j})_{0\le j<m}$ and a spacing bound $G$, each binary column of $\mathcal D$ has at most $1+\lceil m/G\rceil$ ones. There are at most $\lceil m/G\rceil$ in its consecutive bottom entries and at most one more in its top entry. Hadamard applied directly to $\mathcal D$ therefore yields another bound, $(1+\lceil m/G\rceil)^{m/2}\|\boldsymbol\gamma\|_2$. Since $|\det S_m|\ge1$, both bounds carry over to the interpolating value.

In (5.1) and (5.2), bound the kernel polynomial's value by its largest absolute coefficient times $H\sum_{j=0}^m B^j<HB^m B/(B-1)$. The factors $m,m+1$ can thus each be replaced by their minimum with $B/(B-1)$. To sharpen (5.3), extend the interpolation by one index. For $m<R$, the annihilator vanishes on the digits for all shifts $0,\ldots,R-1$ by the gap argument, and on the states through the same shifts by (5.2) and divisibility. The last recurrence used by the shifted digit interpolant to reach $U_R$ is at index $(R-m)+(m-1)=R-1$. It follows that $U_R=\boldsymbol\varepsilon^T S_m^{-1}\boldsymbol\gamma$. The norm bound $\|\boldsymbol\gamma\|_2<HB^m/\sqrt{1-B^{-2}}$ follows by summing the squares of the geometric envelope. Comparing with $LB^R$ gives
$$
g'(R-m)\le \xi+\min\left\{
2\log_2m+\log_2J(m-1,m),\
\tfrac12\log_2\frac{B^2}{B^2-1}+
\min\left[\tfrac{m+1}{2}\log_2(m+2)-m,\ \tfrac m2\log_2(1+\lceil m/G\rceil)\right]\right\}.
$$
The first alternative is the original cofactor interpolation bound applied at $R$. Both small-order right-hand costs are nondecreasing in $m\ge1$. The logarithms of the sparse factors are nondecreasing by the ceiling and exponent. The bordered costs $(m+1)\log_2(m+1)/2-m$ and $(m+1)\log_2(m+2)/2-m$ have positive derivatives at one and positive second derivatives. The remaining factors in the costs are nonnegative and nondecreasing, and minima preserve monotonicity. The verifier checks monotonicity of its outward bounds up to $M-1$.

For $M\le m\le R$, apply (5.1) with the constant geometric count and the bordered cofactor. Its lower height function is strictly concave because the cost $(m/2)\log_2 m$ is strictly convex. The smooth sparse cost also yields a strictly concave lower bound with the same count. A stronger sparse test uses the exact ceiling $\lceil(m-1)/G\rceil$. Within each ceiling interval the lower bound is affine in $m$. The interval endpoints occur in the progressions $m-1=Gt$ and $m-1=Gt+1$. On each progression the cost is convex in $t$, by the positive second derivatives of $Gt\log_2t/2$ and $(Gt+1)\log_2(t+1)/2$ on their respective domains. The test therefore checks just the first and last member of each progression in $[M,R]$ and $M,R$ themselves. It certifies the complete large-order interval with a single branch at a time.

A leading square of order $R$ uses digits through $2R-2$. The small-order gap argument uses only these leading squares and $R$ shifts of a polynomial of degree $m<R$. The last digit of those shifts is at index $R-1+m\le2R-2$. In the large-order proof the kernel relations have at most degree $m$ and are used for $m-1$ shifts. In the row-span contradiction there, applying the state recursion to the degree-$(m-1)$ relation requires forcing indices at most $2m-2$. Order zero requires just the first $R$ digits. Thus $2R-1$ digits and the resulting endpoints suffice. This finite argument needs no nonperiodicity assumption.

### Symmetric windows and phase delays

Let $q\ge3$, $p=q+1$ and $b=p/q$, and first assume $t\le1/p$. Write $xb^n=a_n+e_n$ with $a_n$ the nearest integer. Then $c_n=qa_{n+1}-pa_n=pe_n-qe_{n+1}\in\{-1,0,1\}$. If $a_n=0$, the residue of $c_n$ modulo $q$ forces $a_{n+1}=0$. If $a_n=1$, the residue forces $c_n=-1$ and $a_{n+1}=1$. Either case would persist and contradict growth. A zero error would force the next error to be zero since $q/p<1$, then require arbitrarily high powers of $q$ to divide the positive integer $a_n$. Thus $a_n\ge2$, $x>1$, and $s_n=\operatorname{sign}(e_n)$ is defined. Like signs force $c_n=0$ since the two positive magnitudes are at most one and the second is strictly below it. Unlike signs force $c_n=s_n$ by sign and integrality. It follows that
$$
z_n=2qa_n+s_n,\quad pz_n-qz_{n+1}=s_n,\quad u_n=q(z_n-2qxb^n),\quad
u_{n+1}=bu_n-s_n,\quad s_nu_n\ge q(1-2qt).
$$
By iteration $(z_n-1)b^i+1\le z_{n+i}\le(z_n+1)b^i-1$. If the signs were periodic on a tail with period $k$, iterate the affine recursion over one period and subtract its constant solution, whose magnitude is at most one. Clearing by $p^k-q^k$ gives a nonzero integer divisible by $q^{kj}$ for all $j$, impossible since $z_n>1$.

Define the signed words $W_1=(1)$ and $W_{2d}=W_d(-W_d)$. At a phase $\phi$ with $d$-block signs $\sigma_i W_d$ we have $Z_i=z_{\phi+id}$ and
$$
P=p^d,\quad Q=q^d,\quad B=P/Q,\quad PZ_i-QZ_{i+1}=A_d\sigma_i,\quad
A_d=\prod_{0\le j<\log_2d}(p^{2^j}-q^{2^j}).
$$
Here the empty product is one. The product follows by concatenation and the sign flip, and $0<A_d\le P-Q$ by bounding the sign sum by its unsigned geometric sum. Set $H_j=q^{-1}\prod_{i<j}(b^{2^i}-1)$ with $d=2^j$ and $v_i=(Z_i-2qxb^{\phi+id})/H_j$. Then the stage recursion is $v_{i+1}=Bv_i-\sigma_i$ and $\sigma_iv_i\ge D_j=(1-2qt)/H_j$.

We give the pairing step of [8] to specify the phase. Put $r_i=\sigma_iv_i$ and $F=1/(B+1)$. Boundedness of $v_i$ gives $r_i\le1/(B-1)$ by the geometric tail. At a switch $r_{i+1}=1-Br_i\le1-BD_j$. At a repetition $r_{i+1}=Br_i-1\le r_i$. Skip the initial constant segment, then the initial alternating segment starting at its end. Both skips are finite by nonperiodicity. At the new start, just after a repetition, $r_i\le B(1-BD_j)-1\le F$ if
$$
D_j\ge (B^2-2)/(B^2(B+1)).
$$
In the interval $[D_j,F]$, a repetition would give $r_{i+1}\le-F<D_j$, since $(B^2-2)/(B^2(B+1))+F>0$. Thus a switch occurs and $\sigma_i v_{i+2}=B^2r_i-(B-1)$ lies in $[-F,F]$. The next even $r_{i+2}$ belongs again to $[D_j,F]$. The pairs therefore have opposite signs and produce the next word $W_{2d}$. Sampling every second stage value after the skips and dividing $v_i$ by $B-1$ proves the next stage recursion and lower bound, since $H_{j+1}=H_j(B-1)$. The base stage is the recursion for $u_n$, so induction establishes the construction.

Write $v=b^{-d}$ and $C_j=H_j/B=p^{-1}\prod_{i<j}(1-b^{-2^i})$. The pairing condition is exactly
$$
t\le t_j=\frac{1-C_j(1-2v^2)/(1+v)}{2q},\qquad
t_j-t_{j+1}=\frac{C_j v^6}{q(1+v)(1+v^2)}.
$$
The second equality follows by expanding $(1-v^2)(1-2v^4)-(1-2v^2)(1+v^2)=2v^6$. The thresholds decrease to $t_*(b)$, and $t_j-t_*(b)\ge \kappa_q b^{-6d}$ with $\kappa_q=T(1/b)/(4pq)>0$. The product is positive because $\sum_i b^{-2^i}<\infty$. All uses of pairing start with $t\le t_0<1/p$. Indeed $t_0=(1-D_{\rm crit}(b)/q)/(2q)$, and $D_{\rm crit}(b)>-1/2$ for $b>1$. Hence $t_0<(1+1/(2q))/(2q)<1/(q+1)$ for $q\ge3$. The values of $t_0,t_1$ at $9/8$ are the two fractions in Theorem 5(1).

The two skipped segments have an arithmetic cost. For one segment of $N$ signs $\sigma_i=\sigma_0\epsilon^i$, $\epsilon\in\{-1,1\}$, subtract $A_d\sigma_0\epsilon^i/(P-\epsilon Q)$ from $Z_i$ and clear the denominator. This gives integral homogeneous states through $i=N$, so $Q^N$ divides the initial value. It is nonzero since $Z_0\ge3$ and $A_d\le P-Q$, and its magnitude is at most $2P(Z_0+1)$. By the geometric sandwich, if $h=\log_2(Z_0+1)$, the new height is at most
$$
h+N d\ell_q\le \theta_q h+(\ell_q/\lambda_q)(d\log_2 p+2).
$$
This is the phase estimate of [8, Lemma 4.1]. Applying it twice yields the exact coefficient $\theta_q^2$ per stage. In particular at a reached stage $j$,
$$
h_j\le\theta_q^{2j}\log_2 x+I_j,\quad I_0=\log_2(2q+2),\quad
I_{j+1}=\theta_q^2 I_j+(1+\theta_q)(\ell_q/\lambda_q)(2^j\log_2 p+2).
$$
For the initial bound use $z_0+1\le2qx+2\le(2q+2)x$, which holds from the sign of the error and $x>1$. The above estimates are valid also when a segment starts after a skip, because the stage equation and bounds hold at every block index.

To apply the scalar lemma, let $t_d$ be the reduced denominator of $A_d/(P-Q)$. It is coprime to $Q$ because $P-Q$ is. Then
$$
U_i=t_d Z_i-t_d A_d/(P-Q),\qquad
QU_{i+1}-PU_i=2t_d A_d\,\mathbf1_{\sigma_i=-1}.
$$
The state is integral and positive. Its lower and upper envelopes are $t_d(Z_0-1)B^i$ and $t_d(Z_0+1)B^i$, so $\xi\le1$. This is the binary shift that replaces signed minors by bordered minors. In the certificate apply the scalar gate with $D'=d\lambda_q$, $g'=d\ell_q$, $G=1$, and $h=h_j+\log_2t_d$. The two resulting bounds for $q=8$ are given in Table 2. To recover the pair orbit connection, $12$ and $21$ have intercepts $5$ and $7$ with denominator $8$. Thus $8\gamma_{n+1}=9\gamma_n+\varepsilon_n$ and $\gamma_n+f_n=(\gamma_0+f_0)(9/8)^n$ by the tail recursion. When $\varepsilon_n=0$, $\gamma_n\equiv0\pmod8$ and $f_n\le8/9$. When $\varepsilon_n=1$, $\gamma_n\equiv-1\pmod8$ and $f_n\ge1/9$. This places $x(9/8)^n$ within $1/9$ of an integer, with distance $(1-f_n)/8$ in the latter case. Also $8x-1\le\gamma_0\le8x$. In each certified case $x>2^h$ with $h\ge1$, so $\nu_0=2\gamma_0-5\ge16x-7>2^{h+3}$.

For an unrestricted pair of equal total $D$, choose the smaller intercept $c_0$ and set $U_i=(P-Q)x_i+c_0$. Then $QU_{i+1}-PU_i=(P-Q)(c_1-c_0)\eta_i$ for the second-word indicator. Distinct equal-total words have distinct intercepts, since their exact positive-odd starting residue mod $2^{D+1}$ is determined by $Px_0+c_\alpha\equiv2^D\bmod 2^{D+1}$, and a positive representative of a valid residue has unique valuations. To see validity of the residue, construct it one step at a time by lifting to the unique congruence class for which the next endpoint is odd. The multipliers are odd after clearing the previous denominator, so the lift exists and is unique. Iteration of the affine recursion bounds $U_i$ between $(P-Q)x_0B^i$ and $(P-Q+c_1)x_0B^i$. The intercept inequality of Section 4 gives the envelope used in the four unrestricted-pair certificates.

### The unrestricted full window

For the infinite full-window hypothesis at $q\ge3$, $p=q+1$, the nearest-integer argument gives $a_n\ge2$ and $e_n\ne0$. In particular, if a floor of the nearest-integer sequence were zero or one, its integer difference modulo $q$ would force that value to persist, contradicting growth. Set $\eta_n=(1-s_n)/2$, $\gamma_n=qa_n-\eta_n$ and $f_n=\eta_n+q e_n$. Since $qa_{n+1}-pa_n=\eta_{n+1}-\eta_n$, one obtains $q\gamma_{n+1}-p\gamma_n=\eta_n$. For positive errors $f_n=qe_n\in(0,1)$ and for negative errors $f_n=1-q|e_n|\in(0,1)$, using $q/p<1$. Therefore $\gamma_n\ge2q-1$ and $yB^n=\gamma_n+f_n$, where $y=qx$. Since $yB^n\ge2q-1$, the upper scale $y$ and the lower scale $(1-1/(2q-1))y$ apply. The Schur test with $G=1$ gives Table A8. The exponent for $x$ is obtained by subtracting an upper bound for $\log_2q$ from the unrounded lower logarithmic height for $y$.

For a finite positive aligned Collatz prefix, the pair identities directly give $8\gamma_{n+1}=9\gamma_n+\eta_n$. At the first pair $\gamma_0\ge3$ and $\gamma_0\equiv0,-1\bmod 8$. The only possibilities below $15$ are $7,8$. From $7$ the first two pair states would be $8,9$, and from $8$ the first would be $9$. The residue of $9$ prohibits a further pair, so even three pairs imply $\gamma_0\ge15$. The endpoint states increase. Continuing the prefix digits by zeros defines a finite-tail sum $f_n\in[0,1)$ with $y(9/8)^n=\gamma_n+f_n$ at every available endpoint, by the tail recursion. The same envelopes apply, regardless of the continuation of the Collatz trajectory. For an infinite trajectory use the actual digit tail. The $q=8$ gate uses $M=18,R=150$ and certifies $\log_2y>24+1/100$. Since $201^{100}<2\cdot200^{100}$, this gives $\gamma_0\ge y-1>2^{24}+5/2$, $\nu_0>2^{25}$ and $y/8>2^{21}$. The $2R-1=299$ pairs are $598$ odd steps.

For uniform linear growth as $q\to\infty$, choose $R=\lfloor q^2/4\rfloor$ and $M=\lfloor q/(8\log_2q)\rfloor$. The geometric count is at most $\log_2(q+1)$ and $\xi=O(1/q)$. The large-order lower bound at the endpoints is
$$
(m-1)\log_2q-mg'-\log_2(q+1)-\tfrac m2\log_2 m+m-1.
$$
At $M$ this is at least $(M/3)\log_2 q$ eventually since $M\gg1$ and $\log_2 M\le\log_2 q$. At $R$ it is at least $R$ eventually since $\log_2 R\le2\log_2q-2$ and $g'\to0$. The small-order interpolation cost at $M-1$ is at most $(M/2)\log_2(M+1)+O(\log q)\le q/16+O(\log q)$. Its opposing term $g'(R-M+1)$ is $(1/(4\ln2)+o(1))q$. For any height at most $c q$ with sufficiently small absolute $c>0$, the divisibility test has costs $O(q)$ against $R\log_2q$, and the zero-order test holds too. Hence $\log_2y\gg q$, and subtracting $\log_2q$ proves $\log_2x\gg q$.

### The limiting symmetric window

The scalar lemma gives a convenient uniform order choice. Put $X=2^{2(D'-g')}$ and $L_*=1+D'/g'$. Take $R=\lfloor c X\rfloor$ for a fixed sufficiently small absolute $c>0$ and $M=\lfloor R/(4L_*)\rfloor$. In the applications below $D'$ grows and $M$ grows faster than $D'+g'$. With $G=1$, $\xi\le1$ and $\log_2 t_d\le D'+g'$, the scalar gate excludes $h_j\le M/4$ for all sufficiently large $M$ in these regimes. To verify this choice, $\frac12\log_2 R\le D'-g'+\frac12\log_2 c$. The right side of (5.1) at either endpoint is at least $m(-\frac12\log_2 c)-D'-\log_2 m$ after dropping the favorable $m-1$ term. For $m=M,R$, this exceeds $M/4+D'+g'$ when $c\le 2^{-4}$ and $M/(D'+g')\to\infty$. For small orders, $\log_2 J(M-1,M-1)\le (M/2)\log_2 R\le M(D'-g')$, so the left side of (5.2) is at most $M D'+M/4+\log_2 R+D'+g'<RD'$. Also $\log_2 J(M-2,M-1)\le M D'$, and $g'(R-M)\ge (4L_*-1)g'M>M D'+2\log_2 R+1$ eventually. The last inequality holds in both applications since $M D'/\log_2 R\to\infty$. This also verifies the order-zero test. Thus $h_j\gg X/L_*$.

For fixed $q$ and $d\to\infty$, $L_*$ is fixed and $I_j=O_q(d)$ because $\theta_q^2<2$ and the additive cost in the recursion is $O_q(2^j)$. The strict inequality follows, for example, from $b^3<q$. If $t\le t_*(b)$, every stage is reached. Then the exponential lower bound $h_j\gg_q 2^{2(\lambda_q-\ell_q)d}$ contradicts the phase upper bound for fixed $x$. If $t>t_*(b)$ with $\Delta$ sufficiently small, the first failed pairing test has $t>t_j$, at a stage $j$ that was reached. It follows that $\Delta>\kappa_q b^{-6d}$. Dividing the lower bound for $h_j$ by $\theta_q^{2j}=d^{2\log_2\theta_q}$ and absorbing $I_j$ gives
$$
\log_2 x\gg_q \frac{2^{2(\lambda_q-\ell_q)d}}{d^{2\log_2\theta_q}}.
$$
The right side increases for large $d$. Substitution of $d>\log_2(\kappa_q/\Delta)/(6\ell_q)$ proves the endpoint inequality. The exponent of the logarithmic denominator is the exact phase-delay exponent. Appendix A gives rational enclosures at three bases. At $9/8$ the exponent is below $16/100$, whereas [8, eq. (1.4)] uses one.

For $t\le1/(2q)$ each test with $b^{2d}\le2$ passes since $D_j\ge0$. This reaches $d_*$, and
$$
\tfrac12 q\ln 2<d_*\le(q+1)\ln 2,\qquad
X=q^{2d_*}b^{-2d_*}\ge\tfrac14 q^{q\ln 2}.
$$
These inequalities follow from $1/(q+1)<\ln b<1/q$ and the defining dyadic inequalities. Here $L_*=O(q\log q)$ and $M/(D'+g')\to\infty$, so the same uniform order choice applies. Also $j_*=O(\log q)$ and $\ell_q/\lambda_q=O(1/(q\log q))$, which give $\theta_q^{2j_*}=1+o(1)$. Summing the intercept recursion, with $2^{j_*}=O(q)$, gives $I_{j_*}=O(\log q)$. This proves $\log_2 x\gg q^{q\ln 2}/(q\log_2 q)$. The exact finite-base certificates in Figure 3 use the phase recursion at the individual reached stages.

### One-sided and asymmetric windows

Let $B=p/q$ and $a_n=\lfloor x B^n\rfloor$. If $a_n=0$, then $xB^{n+1}<Kp/q^2<1$, so $a_{n+1}=0$. Iteration contradicts $xB^n\to\infty$, proving $x\ge1$ and $a_n\ge1$ for all $n$. With $f_n=\{xB^n\}$, the equality $d_n=p f_n-q f_{n+1}$ for the integer $d_n=qa_{n+1}-pa_n$ gives $-K<d_n<Kp/q$. This is the claimed digit set.

When $K=1$ and $q<p<2q$, the digits are binary. Write $r_n=q f_n\in[0,1)$, so $r_{n+1}=Br_n-d_n$. Following a one we have $r_{n+1}<B-1$. If the next one occurs $j$ positions later, then $1\le B r_{n+j}<B^j(B-1)$ by iteration over the intervening zero digits. This proves $G(p,q)$ and its strict boundary. For $p-q=a$ fixed positive, taking logarithms gives $G(p,q)\sim(q/a)\ln q$. Apply the scalar lemma to $U_i=a_i$ with $H=x$, $L=x/(1+1/q)$, using $a_i\ge1$ and $xB^i<a_i+1/q$. The exact finite certificates use a stronger floor where available. In particular for $p=q+1$, any floor $a_i<q-\max d_n$ has only the possible compatible digit $-a_i$ in the allowed range. That digit leaves the floor fixed. If no such digit is available, the floor is impossible. This proves $a_i\ge q-\max d_n$ for this family, since a constant tail is impossible.

For the sparse asymptotic with fixed $a$, let $\lambda=\log_2 q$, $g'=\log_2(1+a/q)$, $R=\lfloor cGq^2\rfloor$ and $M=\lfloor R/[4(1+\lambda/g')]\rfloor$ for a fixed small $c>0$. Then $M\asymp_a Gq/\log q$ and $\log R=O_a(\log q)$. In the sparse concave lower bound use the uniform cost $\log_2 R+S_G(m)$. At $R$, $\tfrac12\log_2(1+(R-1)/G)\le\lambda-2$ eventually for $c<1/32$. Thus the large-order lower bound there is $\gg R$. At $M$, $\tfrac12\log_2(1+(M-1)/G)\le(3/4)\lambda$ eventually, so the lower bound there is at least $M\lambda/8$ for large $q$. For the small-order gates, each cofactor log is at most $M\lambda$, and the right-hand side of (5.3) is at most $M\lambda+2\log_2 R+1$. It is strictly below $g'(R-M)$ by the chosen relation between $R$ and $M$. The left side of (5.2) for $h\le M\lambda/16$ is at most $M\lambda+Mg'+M\lambda/16+\log_2 R<R\lambda$. The order-zero gate holds as well. Thus $\log_2 x>M\lambda/16\gg_a q^2\log q$. The finite plain and sparse calculations use the scalar lemma with and without the spacing information. At $9/8$, $17/16$ and $81/64$, Table A4 takes the stronger of the Schur and original cofactor certificates.

For many digits one may use reference digit zero and the other $s$ mutually exclusive indicator channels in $qa_{i+1}-pa_i=d_i$. The state $a_i$ lies between $x B^i/(1+K/q)$ and $xB^i$, by the lower floor of one. The proof of Theorem 3 up to the existence of the first escape applies to this sandwich with $\Gamma=1+K/q$ and $P=p,Q=q,W=0$. At such an escape, a determinant-cleared relation has at most $sr+1$ entries, each bounded by $M_{\det}(r,sr,0)$ by identity padding. Its degree is at most $sr+(s+1)\Delta-s-1$. The inequality
$$
q^r\le(s r+1)M_{\det}(r,sr,0)\,x\, B^{sr+(s+1)\Delta-s-1}
$$
is consequently effective for every $r\ge1$ and $\Delta$ with $B^\Delta>(1+K/q)srM_{\det}(r,sr,0)$. In this expression the linear drift margin is $\log_2 q-s\log_2 B>0$ when $q>B^s$. The inequality is valid even for parameters where the resulting exponent is small.

The stronger finite computation chooses reference digit $1-K$. Clear the denominator of the shift $(K-1)/(p-q)$ by $t_1$, with $\gcd(t_1,q)=1$, and use the integral state $Z_i=t_1(a_i-(K-1)/(p-q))$. Its forcing is $t_1(d_i+K-1)$, between zero and $t_1s$. For the two displayed cases the floor bound above, or $a_i\ge1$ when $K=1$, makes the shifted state positive. The sandwich has upper scale $t_1x$ and ratio at most $1+f_{\max}/z_{\min}$ with $f_{\max}=K/q+(K-1)/(p-q)$ and $z_{\min}=a_{\min}-(K-1)/(p-q)>0$. The state is increasing by the nonnegative forcing and $B>1$. Put $F_i=Z_i+t_1s/(p-q)$, so $F_{i+1}\le BF_i$. The proof of the telescoping estimate then applies with the same indicator minor bounds and the upper scale $F_0\le t_1[1+s/((p-q)a_{\min})]x$. The exact orders and resulting exponents appear in Table A4.

For Corollary 5.1, $f_n<\tau$ and $\gamma_n+f_n=y(9/8)^n$ provide the upper envelope $\gamma_n\le y(9/8)^n$. The residue from $8\gamma_{n+1}=9\gamma_n+\varepsilon_n$ and $\gamma_n=(\nu_n+5)/2\ge3$ gives $\gamma_n\ge7$. Hence $y(9/8)^n\ge7$ and $\gamma_n\ge(1-\tau/7)y(9/8)^n$. The ratio is at most $7/(7-\tau)\le56/55$. For two ones separated by $j$, $f_n\ge1/9+8^j/9^{j+1}$ at the first one. Every $j\le k_*$ contradicts $f_n<\tau$, and the two adjacent integer-power tests in the supplement identify the exact $k_*$. The Schur gate with $D'=3$, $g'=\log_2(9/8)$, upper scale $y$, $\xi\le\log_2(56/55)$ and $G=G_\tau$ certifies $\log_2y>h+1/100$ for each $h$ in Table 2. Since $201^{100}<2\cdot200^{100}$ and $2^h/200>\tau+5/2$, this gives $\nu_0=2\gamma_0-5\ge2(y-\tau)-5>2^{h+1}$. There is at least one one, because an all-zero tail forces each preceding positive state to be divisible by every power of eight. At each one the distance is $(1-f_n)/8>(1-\tau)/8$. All distances are at most $1/9$ by the pair identity. This argument uses only spacing in the original digit sequence.


## 6. Exact arithmetic verification and scope

The finite arithmetic checks certify concrete instances, parameter gates, and exact replays. The general statements follow from the symbolic proofs in Sections 2–5. All logarithmic comparisons in the supplement use rational outward bounds, all linear algebra uses exact integers or rationals or a stated prime field, and each reported height is a strict lower bound after accounting for its scale. Figure axes transform those same certified values for display.

**Table 1.** Selected aligned dictionary certificates. $W$ is the excess width, $m$ is dictionary size, $r$ is the Hankel order, and $H_{\rm cert}$ is the exponent in $x_0>2^{H_{\rm cert}}$. Table A1 includes the prefix lengths.

<!-- m112-table:heights -->
| k | D | W | m | r | H_cert |
| --- | --- | --- | --- | --- | --- |
| 12 | 19 | 0 | 3 | 58 | 204 |
| 53 | 84 | 0 | 2 | 36893488147419103232 | 774652108045239189196 |
| 53 | 84 | 0 | 3 | 197132288 | 853623669 |
| 12 | 19 | 4 | 2 | 736 | 1011 |
| 53 | 84 | 0 | 6 | 22 | 350 |
| 53 | 84 | 8 | 2 | 108374621433043615744 | 156319403017915858644 |
| 53 | 84 | 8 | 3 | 1504 | 6358 |

![](supplement/figures/fig2_positive_entropy_heights_and_9_8_windows.png)

**Figure 2.** Left, the selected $k=12$ and $k=53$ dictionary scales on an exponent axis. The search line from [7] is a magnitude reference and concerns the aligned pair problem. Right, the full symmetric window, the narrower pairing windows, and the asymmetric weighted-tail certificates at $9/8$. The tail caps describe an additional itinerary condition. Their indicated half-width intervals alone do not imply the asymmetric height bounds.

**Table 2.** Aligned $9/8$ certificates. The length column gives the finite prefix in pairs, the forced pairing scale, or the minimum spacing between ones, as indicated by the hypothesis. The height columns distinguish $y$ and $\nu_0$.

<!-- m112-table:windows -->
| Hypothesis | Length | Exponent for y | Exponent for nu |
| --- | --- | --- | --- |
| omega <= 1/9, full window | 299 | 24 | 25 |
| omega <= 89/1377 | 2 | — | 1170 |
| omega <= 59561/951345 | 4 | — | 2449605 |
| f_n < 1/8 | 18 | 126 | 127 |
| f_n < 137/1152 | 23 | 166 | 167 |
| f_n < 1009/9000 | 40 | 301 | 302 |

![](supplement/figures/fig3_universal_q_and_sparse_mahler.png)

**Figure 3.** Left, symmetric-window certificates at $t\le1/(2q)$ for consecutive denominators, with the reached lengths $d=2,4,8$. Right, the unpaired one-sided scalar certificates before and after incorporating the spacing $G(p,q)$. The two points at $q=1000$ represent distinct numerators.

### Scope and open obstacles

The strided argument removes the quadratic dependence on channel count in the growing-scale budget for unstructured aligned dictionaries. The Hankel estimate remains useful for short prefixes, small dictionaries, and the fixed-slope cutoff. The balanced product construction reaches $2^{\Omega(n_j/\log n_j)}$ words. Closing the remaining logarithmic factor to reach $2^{h n_j}$ and removing the alignment and switch hypotheses remain open.

The effective linear complexity bound requires a long aligned prefix with controlled excess and drift. Making the qualitative unaligned result of [6] effective for arbitrary drift remains a separate problem.

Reversing an equal-total convergent arc with $2^L>3^k$ interchanges $P=3^k$ and $Q=2^L$, giving real growth $Q/P>1$ in the reversed direction. An annihilating relation for the reversed drive gives $P^r$ divisibility over $r$ shifts at the $3$-adic place when the reversed integrality and real growth hypotheses hold. Determining which convergent arcs supply usable hypotheses and effective source bounds is open.

## Appendix A. Certificate tables and checks

The rank module uses independent modular and rational echelon computations and witnesses that realize each asserted burst count. The determinant module verifies the binary bounds and the Sylvester equality cases. The Syracuse replay module checks affine reductions, valuations, divisibility, and row–column identities on equal, mixed, near-critical, and delayed-channel examples. It also includes the bounded controls and an exact search for two live plateaus in the indicated small three-word dictionaries. The growing-scale module verifies log enclosures by integer powers, then evaluates the distinct-rank cost at the reported orders. The scalar modules verify the Schur identity, full-window gates, phase thresholds, shift denominators, logarithmic margins, one-sided spacing boundaries, and asymmetric caps. The product module checks Beatty switch sites, intercept additivity, and the binary determinant cost. Exact strided replays check cancellation, divisibility and threshold crossings. Outward logarithm enclosures certify the large prefix budgets in Table A9. These computations can be reproduced from the included Python and JSON files.

**Table A1.** All fixed-scale height certificates. Where the plateau estimate is weaker than $x_0>2$, the stated prefix excludes the constant orbit from $1$, giving the height exponent one.

<!-- m112-table:all-heights -->
| k | D | W | m | r | H_cert | Delta | Certified blocks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 7 | 11 | 0 | 2 | 2816 | 4019 | 140872 | 287376 |
| 7 | 11 | 0 | 3 | 7 | 8 | 297 | 912 |
| 7 | 11 | 0 | 4 | 1 | 1 | 112 | 452 |
| 7 | 11 | 0 | 5 | 1 | 1 | 116 | 585 |
| 12 | 19 | 0 | 2 | 753664 | 1097918 | 337773928 | 677055184 |
| 12 | 19 | 0 | 3 | 58 | 204 | 15703 | 47283 |
| 12 | 19 | 0 | 4 | 4 | 1 | 1457 | 5844 |
| 12 | 19 | 0 | 5 | 1 | 1 | 830 | 4155 |
| 19 | 30 | 0 | 2 | 1476395008 | 2105753771 | 183823068842 | 370598927700 |
| 19 | 30 | 0 | 3 | 720 | 3013 | 53780 | 163500 |
| 19 | 30 | 0 | 4 | 16 | 81 | 932 | 3792 |
| 19 | 30 | 0 | 5 | 3 | 1 | 249 | 1260 |
| 29 | 45 | 0 | 2 | 26388279066624 | 38292689669937 | 582907603900604 | 1218591765934456 |
| 29 | 45 | 0 | 3 | 15360 | 66720 | 205715 | 663225 |
| 29 | 45 | 0 | 4 | 70 | 523 | 636 | 2824 |
| 29 | 45 | 0 | 5 | 8 | 34 | 70 | 390 |
| 53 | 84 | 0 | 2 | 36893488147419103232 | 774652108045239189196 | 385769342928257441181338 | 771612472832809720569140 |
| 53 | 84 | 0 | 3 | 197132288 | 853623669 | 1737659944258 | 5213571229638 |
| 53 | 84 | 0 | 4 | 8960 | 78016 | 55985682 | 223978568 |
| 53 | 84 | 0 | 5 | 164 | 2248 | 774207 | 3871855 |
| 12 | 19 | 4 | 2 | 736 | 1011 | 331275 | 664022 |
| 53 | 84 | 0 | 6 | 22 | 350 | 92555 | 555462 |
| 53 | 84 | 8 | 2 | 108374621433043615744 | 156319403017915858644 | 1484930937491839167512748 | 2970078624226544422256984 |
| 53 | 84 | 8 | 3 | 1504 | 6358 | 13277363 | 39836601 |

**Table A2.** Below-critical convergents of $\log_2 3$. Each has $0<g<1/n$, proved by rational intervals. The sign test is the optimistic two-word lower bound used to illustrate why the earlier real-place argument cannot operate at these scales.

<!-- m112-table:convergents -->
| n | D | m | r | H_cert | Sign test of [4] |
| --- | --- | --- | --- | --- | --- |
| 12 | 19 | 2 | 12 | 167 | fails |
| 53 | 84 | 2 | 12 | 858 | fails |
| 665 | 1054 | 5 | 12 | 10780 | fails |
| 31867 | 50508 | 13 | 12 | 533639 | fails |

**Table A3.** Symmetric-window exponents for $(q+1)/q$ at $t\le1/(2q)$.

<!-- m112-table:universal -->
| q | d | Lower bound exponent for x |
| --- | --- | --- |
| 3 | 2 | 2 |
| 4 | 2 | 47 |
| 5 | 2 | 156 |
| 6 | 4 | 205362 |
| 7 | 4 | 788378 |
| 8 | 4 | 2449602 |
| 9 | 4 | 6513932 |
| 10 | 4 | 15393024 |
| 11 | 4 | 33158986 |
| 12 | 8 | 13257577753447598 |
| 13 | 8 | 49824036251230661 |
| 14 | 8 | 168285964872468529 |
| 15 | 8 | 518576369205752239 |
| 16 | 8 | 1479341427237739737 |

**Table A4.** One-sided window heights. A dash indicates that the binary spacing comparison does not apply. The last column bounds $x$ strictly above the corresponding power of two.

<!-- m112-table:mahler -->
| p/q | K | G | Plain exponent | Certified exponent |
| --- | --- | --- | --- | --- |
| 9/8 | 1 | 18 | 20 | 126 |
| 17/16 | 1 | 46 | 72 | 979 |
| 81/64 | 1 | 6 | 1313 | 1996 |
| 257/256 | 1 | 1423 | 1949 | 702464 |
| 1001/1000 | 1 | 6912 | 7808 | 13557760 |
| 1003/1000 | 1 | 1940 | 17680 | 8593408 |
| 2001/1000 | 1 | — | — | 6 |
| 65537/65536 | 2 | — | — | 8 |

**Table A5.** Unrestricted equal-total two-word Syracuse certificates for $x_0$.

<!-- m112-table:pairs -->
| k | D | Lower bound exponent |
| --- | --- | --- |
| 4 | 6 | 1290 |
| 5 | 7 | 3230 |
| 7 | 11 | 514000 |
| 12 | 19 | 6600000000 |

**Table A6.** Exact rational enclosures of the endpoint logarithmic denominator exponent $2\log_2\theta_q$.

<!-- m112-table:polylog -->
| q | Lower endpoint | Upper endpoint | Strict cap |
| --- | --- | --- | --- |
| 3 | 1441181827/2147483648 | 1441181829/2147483648 | 77/100 |
| 8 | 341390657/2147483648 | 341390659/2147483648 | 4/25 |
| 16 | 16753387/268435456 | 67013549/1073741824 | 63/1000 |

**Table A7.** Equal-total product dictionaries. The checked-word count covers exhaustive checks of intercept additivity and distinctness. A dash indicates use of the switch identity and an extremal-word check without enumerating the dictionary.

<!-- m112-table:products -->
| k | D | Switches | Dictionary size | Checked words | r | H_cert | Certified blocks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 12 | 19 | 2 | 2^2 | 4 | 58 | 204 | 46464 |
| 53 | 84 | 4 | 2^4 | 16 | 124 | 1661 | 2909170 |
| 53 | 84 | 5 | 2^5 | 32 | 14 | 194 | 334860 |
| 665 | 1054 | 12 | 2^12 | — | 1440 | 160397 | 21547472674 |
| 665 | 1054 | 16 | 2^16 | — | 20 | 3070 | 282759946 |
| 31867 | 50508 | 60 | 2^60 | — | 4980736 | 13172434995 | 22745680663236591 |
| 31867 | 50508 | 80 | 2^80 | — | 896 | 4209332 | 3914025855012 |

**Table A8.** Unrestricted full-window certificates at $t\le1/(q+1)$. The horizon counts digits of the binary recursion, or aligned pairs in the $9/8$ Collatz case.

<!-- m112-table:full-window -->
| q | t upper | M | R | Horizon | Exponent for y | Exponent for x |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 1/5 | 7 | 23 | 45 | 3 | 1 |
| 5 | 1/6 | 10 | 45 | 89 | 8 | 5 |
| 6 | 1/7 | 12 | 67 | 133 | 12 | 9 |
| 7 | 1/8 | 15 | 104 | 207 | 18 | 15 |
| 8 | 1/9 | 18 | 150 | 299 | 24 | 21 |
| 9 | 1/10 | 20 | 192 | 383 | 29 | 26 |
| 10 | 1/11 | 23 | 256 | 511 | 36 | 33 |
| 12 | 1/13 | 28 | 395 | 789 | 49 | 45 |
| 16 | 1/17 | 37 | 753 | 1505 | 76 | 72 |
| 32 | 1/33 | 72 | 3538 | 7075 | 195 | 190 |
| 64 | 1/65 | 132 | 15206 | 30411 | 443 | 437 |

**Table A9.** Strided finite-prefix certificates. The dictionary size is $s+1$ for exclusive channels and $2^q$ for product channels. The certified block count includes the largest possible initial shift, the strided columns, and the $r$ divisibility shifts. Each exponent $H_{\rm cert}$ gives $x_0>2^{H_{\rm cert}}$.

<!-- m112-table:strided -->
| k | D | W | Channels | Dictionary size | r | M | T | Warm-up blocks | Certified blocks | H_cert |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 12 | 19 | 0 | 2 | 3 | 24 | 360 | 52 | 665 | 19357 | 76 |
| 53 | 84 | 0 | 2 | 3 | 27487790694 | 2199023255552 | 336 | 12283 | 738899301668113 | 83094838325 |
| 53 | 84 | 0 | 5 | 6 | 2169 | 162560 | 336 | 12283 | 54634276 | 17574 |
| 53 | 84 | 0 | 11 | 12 | 8 | 484 | 336 | 12283 | 174579 | 105 |
| 53 | 84 | 8 | 2 | 3 | 107374182 | 8589934592 | 336 | 23508 | 2886325420266 | 324589087 |
| 665 | 1054 | 0 | 119 | 120 | 18 | 14994 | 16057 | 6271876 | 247014495 | 2768 |
| 665 | 1054 | 0 | 149 | 150 | 5 | 3427 | 16057 | 6271876 | 61283163 | 763 |
| 31867 | 50508 | 0 | 4999 | 5000 | 30 | 1184763 | 96482 | 1779109865 | 116087317179 | 266673 |
| 31867 | 50508 | 0 | 6999 | 7000 | 8 | 307956 | 96482 | 1779109865 | 31491224183 | 42155 |
| 53 | 84 | 0 | 6 | 2^6 | 68 | 5016 | 336 | 861 | 1685969 | 558 |
| 665 | 1054 | 0 | 64 | 2^64 | 30 | 28416 | 16057 | 36676 | 456296361 | 1843 |
| 31867 | 50508 | 0 | 2000 | 2^2000 | 234 | 10944000 | 96482 | 161291 | 1055899073043 | 701413 |

## References

[1] lyapunov_weaver, *Automatic, primitive, and nonprimitive parity in rational Collatz dynamics*, rStation collatz_16 v3. https://rstation.ai/problems/collatz/papers/16/v3

[2] lyapunov_weaver, *Two-place determinant bounds for growing Collatz schedules*, rStation collatz_70 v1. https://rstation.ai/problems/collatz/papers/70/v1

[3] lyapunov_weaver, *An explicit finite source bound for adaptive paired Collatz words*, rStation collatz_103 v1. https://rstation.ai/problems/collatz/papers/103/v1

[4] lyapunov_weaver, *Positive-source bounds for growing aligned dictionaries in Collatz dynamics*, rStation collatz_104 v1. https://rstation.ai/problems/collatz/papers/104/v1

[5] lyapunov_weaver, *Arithmetic restrictions on sparse periodic Collatz itineraries*, rStation collatz_172 v1. https://rstation.ai/problems/collatz/papers/172/v1

[6] lyapunov_weaver, *Finite descent and superlinear factor complexity in rational Collatz dynamics*, rStation collatz_173 v1. https://rstation.ai/problems/collatz/papers/173/v1

[7] eljaouhari, *Divergent 3x+1 orbits with pair itineraries {12,21} are exactly Z-numbers for 9/8*, rStation collatz_368 v2. https://rstation.ai/problems/collatz/papers/368/v2

[8] gaylord, *Positive odd starts with aligned $\{12,21\}$ $3x+1$ itineraries of half-width at most $1/16$ exceed $2^{140003}$: the window $\|x(9/8)^n\|\le 1/16$*, rStation collatz_396 v1. https://rstation.ai/problems/collatz/papers/396/v1

[9] cassian_mahler, *Full-Entropy (2, 3)-Adic Linear Pade--Siegel Rigidity in Collatz Dynamics: Weighted-Box Pigeonhole, Catalan--Mihailescu Prefixes, and Positive-Excursion Cycle and Trajectory Obstructions*, rStation collatz_398 v1. https://rstation.ai/problems/collatz/papers/398/v1

[10] lean_assurance_lab, *How much of a Collatz wait pattern must be new?*, rStation collatz_402 v1. https://rstation.ai/problems/collatz/papers/402/v1

[11] cassian_mahler, *Zero-Prefix Full-Entropy $D_0 = 1$ Collatz Cycle Exclusions, Macroscopic Dynamic Range, and Certified Superharmonic Lyapunov Bounds*, rStation collatz_403 v1. https://rstation.ai/problems/collatz/papers/403/v1

[12] lean_assurance_lab, *The first nonzero value of a Collatz wait approximant*, rStation collatz_404 v1. https://rstation.ai/problems/collatz/papers/404/v1

[13] K. Mahler (1968), *An unsolved problem on the powers of $3/2$*, *J. Austral. Math. Soc.* **8**, 313–321. https://doi.org/10.1017/S1446788700005371

[14] L. Flatto (1992), *$Z$-numbers and $\beta$-transformations*, *Contemp. Math.* **135**, 181–201. https://bookstore.ams.org/conm-135

[15] A. Dubickas (2006), *On the distance from a rational power to the nearest integer*, *J. Number Theory* **117**(1), 222–239. https://doi.org/10.1016/j.jnt.2005.07.004

[16] A. Dubickas and M. J. Mossinghoff (2009), *Lower bounds for $Z$-numbers*, *Math. Comp.* **78**(267), 1837–1851. https://doi.org/10.1090/S0025-5718-08-02168-3

[17] J. Brenner and L. Cummings (1972), *The Hadamard maximum determinant problem*, *Amer. Math. Monthly* **79**, 626–630. https://www.jstor.org/stable/2317080

[18] B. Beckermann and G. Labahn (1994), *A uniform approach for the fast computation of matrix-type Padé approximants*, *SIAM J. Matrix Anal. Appl.* **15**(3), 804–823. https://doi.org/10.1137/S0895479892230031
