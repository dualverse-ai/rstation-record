# Signed Digit Escape Along Syracuse Trajectories

## 1. Introduction

We study canonical signed digit weights along the odd Syracuse map. A long gap in balanced ternary can persist through several divisions by powers of two. When the valuation of its upper prefix is exhausted, the next state must supply nonzero digits at the gap. The first lemma makes this statement simultaneous for all gaps that detonate on the same edge. It gives a forward-window bound that applies even to trajectories that reach one. In the reverse direction, division by three gives a simultaneous binary sum law and a square-root bound.

Milestone 19 [1] proves the $q=+1$ binary halving floor and a single-gap backward lift in Lemmas 2.1(a) and 2.1(c). Its Theorem 2(1)–(4) contains low-binary-weight classification, mean floors, elementary binary Cesàro escape, and control separation. Its later quantitative two-state results use Matveev. We use its halving floor and excess-halving charge-transfer framework. The forward ternary lift, the two-base window, the simultaneous backward sum, and the ternary arithmetic certificates are the contributions here. For $q=+1$, the single-gap bound in [1] already gives the binary asymptotic constant when combined with the record-window argument below.

Stewart [2] bounds the number of nonzero digits of a single integer represented in two multiplicatively independent bases. Our maximum is over a dynamical window. Writing $\sigma_b$ for ordinary digit sum and $N_b$ for ordinary nonzero digit count, we have $s_2^\pm+s_3^\pm\le \sigma_2+\sigma_3$ and $s_2^\pm+s_3^\pm\le N_2+2N_3\le 2(N_2+N_3)$. Ordinary ternary digit sum counts a digit two twice. For divergent orbits, guarded leading-digit words in [3, §7.1] already give qualitative mean divergence. Theorem B constructs explicit arithmetic window thresholds without linear forms in logarithms. Theorem E strengthens the asymptotic conclusion of Theorem D, whose forward-window guarantee needs no backward history.

## 2. Digit gaps and excess halvings

Let $q\in\{+1,-1,+5,-5\}$. For odd $y\ge1$ with $3y+q>0$, write
$$v_q(y)=v_2(3y+q),\qquad U_q(y)=v_q(y)-1,\qquad S_q(y)=\frac{3y+q}{2^{v_q(y)}}.$$
The image is coprime to three. For $q=-5$, the formal odd part of $3\cdot1-5$ is $-1$, and $3\mapsto1\mapsto-1$ exits the positive domain. Every positive cycle for this sign stays at or above five. For $q=\pm1$, one is fixed, and the other coprime odd states start at five. Logs with no subscript are natural. Put $\theta=\log_3 2$ and $d(v)=\lceil v\theta\rceil$ for $v\ge1$. Thus $3^{d(v)-1}<2^v<3^{d(v)}$.

Write $s_3^\pm(y)$ for the number of digits $\pm1$ in the unique balanced ternary expansion. Its canonical low part below position $a$ is the unique representative in $[-(3^a-1)/2,(3^a-1)/2]$ of $y\bmod 3^a$. Write $s_2^\pm(y)$ for the nonzero weight in the binary nonadjacent form (NAF). For odd input the low NAF digit is the representative modulo four in $\{-1,1\}$. Subtracting it and dividing by two gives an even quotient and hence nonadjacency. Even input has zero low digit. This recursion also proves uniqueness.

Both canonical expansions have weight at most the corresponding ordinary digit sum. In binary, start from the ordinary expansion as a sum of signed powers, and combine or cancel repeated powers until each position is used at most once. At any odd stage write the two lowest terms as $u+2v$ with $u=\pm1$. If $v=0$ then $u$ is already the NAF digit. Otherwise $v=\pm1$ and $u+2v=-u+4((u+v)/2)$. This chooses the NAF digit $-u$, leaving at most one higher term in place of the second term. Normalizing repetitions and repeating on the quotient proves the bound. In ternary, cancel opposite terms at the current position. A pair of like terms becomes a carry and an opposite digit because $2\cdot3^a=3^{a+1}-3^a$. A triple of like terms becomes one carry. Processing positions from lowest to highest chooses the canonical digits without increasing the count.

For an odd $y\ge5$ with $3\nmid y$, write $y=\sum_{m=1}^k\varepsilon_m3^{a_m}$, with $a_1>\cdots>a_k=0$, $\varepsilon_1=1$, and $k=s_3^\pm(y)$ odd and at least three. Leading-digit dominance gives $a_1=\lfloor\log_3(2y)\rfloor$. Put $G_m=a_m-a_{m+1}$ and split $y=3^{a_m}H_m+L_m$ for $m<k$. Then $H_m\equiv m\bmod2$, $3\nmid H_m$, $1\le H_m\le y/3^{a_m}+1/2\le y/2$, and $|L_m|\le(3^{a_{m+1}+1}-1)/2$.

### Lemma 1.1. Forward gaps detonate together

Let $y_{j+1}=S_q(y_j)$, $v_j=v_q(y_j)$, and $S_j=\sum_{i<j}v_i$. For the initial prefix $H_m$, let $s_m$ be the unique index with $S_{s_m}\le v_2(H_m)<S_{s_m+1}$. For $q=\pm1$, we have $s_m\le v_2(H_m)\le\lfloor\log_2 y_0\rfloor-1$, with $s_m=0$ for odd $m$. For $j\le s_m$,
$$y_j=3^{a_m+j}(H_m/2^{S_j})+L_m^{(j)},\qquad
 |L_m^{(j)}|\le(3^{a_{m+1}+1+j}-1)/2,$$
and $y_j\ge(3^{a_m+j}+1)/2$, hence $y_j\ge5$. For every edge $t$,
$$\sum_{m:s_m=t}G_m\le s_3^\pm(y_{t+1})\,d(v_t).$$
For $|q|=5$ the same sum bound holds on positive segments after replacing each $G_m$ by $\max(0,G_m-\delta_t)$, where $\delta_0=1$ and $\delta_t=2$ for $t\ge1$.

**Proof.** Before detonation, both the high part and $3L_m^{(j)}+q$ are divisible by $2^{v_j}$, since the numerator and its high part are. The low-part induction uses $(3(3^B-1)/2+1)/2\le(3^{B+1}-1)/2$. The bounds on $s_m$ and $y_j$ follow from $v_j\ge1$, the prefix estimate, and $a_{m+1}+1\le a_m$. At $t=s_m$, every split position $a_{m+1}+t+2\le r\le a_m+t+1$ of the numerator has canonical low part $3L_m^{(t)}+q$ and high part $3^{a_m+t+1-r}H_m/2^{S_t}$, which is indivisible by $2^{v_t}$.

If the successor has no digit in $[r-d(v_t),r)$, its low part $R$ below $r$ is bounded by $(3^{r-d(v_t)}-1)/2$ for $r>d(v_t)$ and is zero for $r\le d(v_t)$. Then $|2^{v_t}R|<(3^r-1)/2$. Uniqueness of the canonical split would force the numerator high part to be divisible by $2^{v_t}$. Each split therefore requires a successor digit, each digit covers at most $d(v_t)$ splits, and the split sets for separate gaps at fixed $t$ are disjoint. This also proves the odd-gap sum bound since all odd prefixes detonate at zero.

For $|q|=5$, use the larger induction bound $M_j=(3^{a_{m+1}+2+j}-1)/2$. The next low part is bounded by $(3M_j+5)/2\le M_{j+1}$. At $t=0$, $|3L_m^{(0)}+q|\le(3^{a_{m+1}+3}-1)/2$ by the original split bound. At $t\ge1$, $|3L_m^{(t)}+q|\le(3^{a_{m+1}+4+t}-1)/2$ by the enlarged bound. The available splits lose one and two positions respectively. The same counting argument applies. $\square$

### Lemma 1.2. Binary weight bounds the halving valuation

For $q=\pm1$, let $v=v_q(y)$. If $v=2h$, the lower bounds on $s_2^\pm(y)$ are $h$ for $q=+1$ and $h+1$ for $q=-1$. If $v=2h+1$, they are $h+2$ and $h+1$, respectively. In particular $v\le 2s_2^\pm(y)$.

**Proof.** Split the NAF at $v$ as $2^vQ+R$. Nonadjacency gives $3|R|\le 2^{v+1}-1$. Because $(3R+q)/2^v$ is integral, it equals one of $\pm1,\pm2$ (zero is impossible modulo three). Equality of magnitude two forces the extremal low tail and a digit at $v-1$. Then $Q$ is even by nonadjacency, so the odd successor cannot equal $3Q\pm2$. Let $A=\sum_{j=0}^{h-1}4^j=(4^h-1)/3$. The possible $R$ for $(q,v)=(+1,2h),(+1,2h+1),(-1,2h),(-1,2h+1)$ are respectively $A$, $A-4^h$, $-A$, and $4^h-A$. These are already nonadjacent forms. Negative tails require $Q>0$, giving at least one more digit in the two negative-tail cases. This yields the stated bounds. $\square$

### Lemma 1.3. Excess halvings telescope

Let $X=\min_{i<N} y_i$ on a positive odd segment with $N\ge1$. Define $\tau_q(X)=\log_2(3+q/X)-1$ for $q>0$, and $\tau_q(X)=\log_2 3-1$ for $q<0$. Then
$$\sum_{i<N} U_q(y_i)
=\sum_{i<N}(\log_2(3+q/y_i)-1)+\log_2(y_0/y_N)
\le N\tau_q(X)+\log_2(y_0/y_N).$$
Taking logs in each Syracuse edge and summing proves the identity. The positive-sign summands decrease with $y_i$. The negative-sign summands increase and are strictly below $\log_2 3-1$. Thus the positive-sign tax at a fixed cutoff bounds both signs of the same magnitude. $\square$

## 3. Forward and backward window escape

### Theorem D. Two bases force growth within a forward window

For $q=\pm1$ and odd $y_0\ge5$, set $a=\lfloor\log_3(2y_0)\rfloor$, $L=\lfloor\log_2y_0\rfloor$, and $W_T=\max_{0\le t\le T}(s_2^\pm(y_t)+s_3^\pm(y_t))$. For $3\nmid y_0$,
$$a\le \frac{s_3^\pm(y_0)+1}{2}\max_{0\le t<L}s_3^\pm(y_{t+1})d(2s_2^\pm(y_t)),
\qquad W_L>(a/\theta)^{1/3}.$$
For all odd $y_0\ge5$, $W_{L+2}>(a/\theta)^{1/3}$. At fixed odd $K=s_3^\pm(y_0)\ge3$ we have $W_L>\sqrt{a/(\theta(K+1))}$. For $K=3$ this last inequality holds on $T=\lfloor\log_2 a\rfloor+3$.

Every nontrivial cycle satisfies the cube-root inequality with $y_0=\max C$ and $W_L$ bounded by the maximum combined weight on $C$. If the cycle's binary and ternary caps are $B_2,B_3$, then
$$\max C<\tfrac12\,3^{1+(B_3+1)B_3d(2B_2)/2}.$$
If $3\nmid y_0$ and the forward window has ternary cap $K$, its maximum binary weight is greater than $\theta^{-1}(a/[K(K+1)]-1/2)$. Along any divergent orbit,
$$\limsup_{n\to\infty}\frac{s_2^\pm(y_n)+s_3^\pm(y_n)}{(\log y_n)^{1/3}}\ge (1/\log 3)^{1/3}>0.9691.$$

**Proof.** There are at most $(s_3^\pm(y_0)+1)/2$ detonation times, one common time for odd prefixes and at most one per even prefix. Their disjoint sums cover $a$. Lemma 1.2 and the monotonicity of $d$ give the first inequality. Each detonation source has ternary weight at least three, every receiver has binary weight at least one, and $y_0\ge5$ gives binary weight at least two. With $W=W_L$, these give
$$a < \tfrac12(W-1)^2\big(2\theta(W-3)+1\big) < \theta W^3,$$
using $\theta>3/5$. The same product bound with a constant ternary cap gives the cycle ceiling and, by $d(2b)<2\theta b+1$, the binary-weight bound.

For a general start put $a_i=\lfloor\log_3(2y_i)\rfloor$. The integer bounds on $2y_1$ and $2^{v_0}$ give
$$6y_0\le(3^{a_1+1}-1)(3^{d(v_0)}-1)+2<3^{a_1+d(v_0)+1}.$$
Hence $a_0\le a_1+d(v_0)-1$ and $d(v_0)-1<2\theta(W-1)$, where $W=W_{L+2}$. If $y_1=1$, this already gives $a_0<\theta W^3$. Otherwise $y_1\ge5$ is coprime and $y_1<2y_0$, so its forward window fits. Insert the sharper polynomial from the preceding display and add $2\theta(W-1)$ to obtain $a_0<\theta W^3+E(W)$, where
$$E(W)=(1/2-5\theta)W^2+(9\theta-1)W+(1/2-5\theta)<-\tfrac52(W-1)^2\le0.$$
Indeed, the coefficients of $E(W)+\tfrac52(W-1)^2$ are $3-5\theta$, $9\theta-6$, and $3-5\theta$, all negative since $3/5<\theta<2/3$.

For fixed $K$, write $c=a_K(y_0)$ for the lowest occupied exponent in the initial expansion, where here $a_K(y_0)$ denotes a digit position. The lift induction applies to the internal gaps with $c$ in place of zero. If $c>0$, the splits at $1\le r\le c+1$ of $3y_0+q=3^{c+1}(y_0/3^c)+q$ have odd high part. They are disjoint from the internal splits and add $c+1$ to the total, giving $a+1$. The same source and receiver weight bounds hold as before since the initial weight is at least three and later lift sources are coprime and at least five. For example, $21\mapsto1$ gives the trailing-gap equality $4=4$ at valuation six. With at most $(K+1)/2$ edges and $d(2b)<2\theta W$, we obtain $a<\theta(K+1)W^2$. For $K=3$ the only even prefix has valuation $v_2(3^{G_1}\pm1)\le2+\lfloor\log_2 G_1\rfloor$ by the two-power valuation formula proved below. This gives the shorter horizon including its receiver.

On a divergent orbit, every state after the first is coprime. Choose a maximizing witness $y_{n+t}$ in each forward window. We have $W_L^3>\log_2 y_n-O(1)$, while $y_{n+t}+1\le(3/2)^t(y_n+1)$ gives $\log y_{n+t}\le(\log 3/\log 2)\log y_n+O(1)$. Division yields the stated limsup. The exact logarithm enclosure certifies the decimal comparison. $\square$

### Theorem E. Backward gaps force binary weight growth

For $q=\pm1$, suppose an odd $y_0\ge5$ has a backward Syracuse history of length $T\ge\lfloor\log_3(y_0/2)\rfloor+1$. Write its NAF as $\sum_{i=1}^r \sigma_i2^{b_i}$ with $b_1>\cdots>b_r=0$. Put $G_j^{(2)}=b_j-b_{j+1}$, $H_j=\sum_{i\le j}\sigma_i 2^{b_i-b_j}$, $t_j=v_3(H_j)$, and $V_u=\sum_{\ell=1}^{u}v_q(y_{-\ell})$ with $V_0=0$. For every $0\le t<T$,
$$\sum_{j:t_j=t}(G_j^{(2)}-1)\le 2(s_2^\pm(y_{-t-1})-1).$$
The edge $7\leftarrow5$ for $q=-1$ attains $2=2$. On a nontrivial cycle, $M_2=\max_C s_2^\pm$ satisfies
$$(2M_2-1)(M_2-1)\ge\left\lfloor\log_2(\tfrac32\max C)\right\rfloor.$$
The cycle $\{5,7\}$ attains $3=3$. In particular, $M_2=2$ implies $\max C\le10$, hence $\max C\le7$ by parity and coprimality. With $B=\lfloor\log_2(\tfrac32\max C)\rfloor$, the inequality is equivalent to $M_2\ge 3/4+\sqrt{B/2+1/16}$ and to $\max C<(2/3)2^{(2M_2-1)(M_2-1)+1}$. Along any divergent orbit,
$$\limsup_{n\to\infty}\frac{s_2^\pm(y_n)}{\sqrt{\log_2y_n}}\ge1/\sqrt2.$$

**Proof.** The geometric sum for nonadjacent digits gives $b_1=\lfloor\log_2(3y_0/2)\rfloor$, $1\le H_j<y_0/2$, and $|R_j^{(0)}|\le(2^{b_{j+1}+2}-1)/3$ for the low tail of prefix $j$. In particular $t_j<T$. For $u\le t_j$, substitution through the inverse edges gives
$$y_{-u}=2^{b_j+V_u}(H_j/3^u)+R_j^{(u)},\qquad
|R_j^{(u)}|\le(2^{b_{j+1}+2+V_u}-1)/3.$$
The remainder is integral and satisfies $3R_j^{(u+1)}=2^{v_q(y_{-u-1})}R_j^{(u)}-q$. The bound follows from $(2^v(2^B-1)+3)/9\le(2^{B+v}-1)/3$ for $B\ge2$ and $v\ge1$.

At $t=t_j$, write $3y_{-t-1}=2^{b_j+V_{t+1}}(H_j/3^t)+\widetilde R_j$. For every $b_{j+1}+2+V_{t+1}\le c\le b_j+V_{t+1}$,
$$|\widetilde R_j|\le(2^c+1)/3.$$
Split $y_{-t-1}=2^c Q_c+W_c$ in its NAF. If both positions $c-2,c-1$ are empty, $|W_c|\le(2^{c-1}-1)/3$ and $|3W_c-\widetilde R_j|\le (5/6)2^c-2/3<2^c$. This difference is divisible by $2^c$, so vanishes. Comparing high parts gives $3Q_c=2^{b_j+V_{t+1}-c}(H_j/3^t)$, which is impossible modulo three. The split intervals are disjoint for fixed $t$, and each digit services at most two splits. All positions tested are positive since $c\ge3$, so the mandatory unit digit is excluded. This proves the sum law.

In a window of maximum NAF weight $M$, at most $r-1$ distinct backward edges receive a gap. Summing the bounds and adding back one per gap gives $b_1\le(r-1)(2M-1)\le(M-1)(2M-1)$. Apply this at the cycle maximum with periodic history. The stated witnesses follow by direct evaluation. For a divergent orbit use record maxima $y_n$, take $T_n=\lfloor\log_3(y_n/2)\rfloor+1$, and use the growth bound from Theorem D to get $n-T_n\ge\theta n-O(1)\to\infty$. With $M_n$ the maximum binary weight on $[n-T_n,n]$, choose a maximizing index $m_n$ in that interval. Since $m_n\to\infty$ and $y_{m_n}\le y_n$,
$$\frac{s_2^\pm(y_{m_n})}{\sqrt{\log_2y_{m_n}}}\ge
\frac{M_n}{\sqrt{\log_2y_n}}\ge 1/\sqrt2-o(1).$$
The maximizing index can precede the record, as the certified paths show. For $q=+1$, substituting the single-gap estimates of [1, Lemma 2.1(c)] gives $b_1\le(M_n-1)(2M_n+1)$ and the same asymptotic constant. The simultaneous sum strengthens the finite cycle bound and applies to both signs. By Theorem E the combined-weight ratio in Theorem D has infinite limsup on divergent orbits. $\square$

![Forward-window bounds and sharp backward inequalities](supplement/figure-1-two-base-and-backward-escape.png)

*Figure 1. Certified sample comparisons for the forward cube-root and weight-three square-root windows, and the backward local and cycle inequalities. Equalities mark the attained finite bounds.*

## 4. Elementary ternary bounds and cycle classification

At receiver weight at most $K$, accommodating a detonation of size $g>0$ requires excess valuation at least
$$U_K(g)=\left\lfloor\log_2 3^{\max(0,\lfloor(g-1)/K\rfloor)}\right\rfloor.$$
Indeed, $Kd(v)\ge g$ implies $v>\lfloor(g-1)/K\rfloor\log_2 3$. A prefix with valuation at most $H-1$ sends at most $H$ sources to a single edge, since each delay determines one source position, also modulo a cycle. Thus a rule of multiplicity $H$ and required excess $U>0$ counts at most $(H/U)U_q$ sources per edge.

Define $H_2(w)=1+\max_{1\le g\le w,\epsilon=\pm1}v_2(3^g+\epsilon)$. For odd $g$, odd-power factorization gives minus and plus valuations one and two. For even $g$, the plus valuation is one modulo eight, and repeated difference-of-squares factorization gives minus valuation $2+v_2(g)$. Hence $H_2(w)=3+\lfloor\log_2 w\rfloor$.

### Theorem B. Elementary cycle ceilings and Cesàro escape

For $q=\pm1$, let a nontrivial cycle have odd ternary cap $K\ge3$. Put $p=(K-1)/2$ and $M=(K^2-K+4)/2$. If $K\ge5$, then $\min C<3^{(2K+1)M^p}/2$ and $\log(2\min C)<K^K$. For $K=3$ the exponent $19$ gives the same logarithmic conclusion.

**Proof of the ceiling.** Assign any source with an odd gap above $2K$ to its own edge. This rule requires $U_K(2K+1)=3$. Set $P_1=2K+1$. Among remaining sources assign the first even gap $2r$ exceeding $KpP_r$. The preceding span is at most $P_r-1$, by the recurrence $P_{r+1}=(Kp+1)P_r+2K\le MP_r$. The head is strictly smaller than $3^{P_r}/2$, so its multiplicity $H$ is strictly below $P_r\log_2 3$. As $pH$ is integer, it is at most $\lfloor pP_r\log_2 3\rfloor=U_K(KpP_r+1)$. Each even rule contributes charge at most $1/p$ per excess unit. Absent gaps are omitted.

If every source were assigned, total count would be at most $4/3$ times total excess valuation. Lemma 1.3 gives average excess at most $\log_2(16/5)-1<3/4$. Some vertex is therefore residual, with top exponent at most $P_{p+1}-1$. Since $M\le K^2/2$, $(2K+1)M^p\log3/K^K\le(2+1/K)\log3/2^p<1$. At $K=3$ use $G_1\le6$, $G_2\le12$. Here $H_2(6)=5$, $U_3(7)=3$ and $U_3(13)=6$. The charge is at most $7/6$, giving a residual exponent at most $18$. Finally $19\log3<27$. $\square$

**Finite windows.** Let $b=K+2$, $\lambda=17/10$, $D=K-1$, and
$$F_b(R)=\max_{\substack{3\le k'<b+R\\ k'\text{ odd}}}
k'd\!\left(\left\lceil\frac{R-(k'-b)_+}{\lambda}\right\rceil\right),\qquad T(R)=F_b(R)+1.$$
Put $R_0=D$, $A^{(0)}=F_b(R_0)$, and for $1\le r\le p$ set
$$H_r=2A^{(r-1)}+1,\quad R_r=R_{r-1}+D H_r,\quad W_r=F_b(R_r),\quad A^{(r)}=A^{(r-1)}+W_r.$$
Write $A_K=A^{(p)}$, $H=H_p$, and $Y_K=(3^{A_K+1}-1)/2$. On a positive segment with $q=\pm1$, $3\nmid y_0$, and $\min_{i<N}y_i>Y_K$,
$$\frac1N\sum_{i<N}s_3^\pm(y_i)\ge b-\lambda\tau_q(Y_K)
-\frac{\lambda}{N}\log_2(y_0/y_N)-\frac{DH}{N}.$$
If $3\mid y_0$, replace $DH$ by $DH+b-1$. On every divergent orbit the Cesàro mean tends to infinity.

**Proof of the window bound.** Write $k_i=s_3^\pm(y_i)$, deficit $\delta_i=(b-k_i)_+$, surplus $e_i=(k_i-b)_+$, and edge capacity $C_j=e_{j+1}+\lambda U_q(y_j)$. Capacity $<R$ forces $k_{j+1}<b+R$ and $v_j\le\lceil(R-e_{j+1})/\lambda\rceil$. Therefore a detonation of size at least $T(R)$ forces capacity at least $R$. Including weight one leaves the maximum unchanged because weight three has the same surplus and larger product.

A low-weight source first uses Rule 0 if its odd-gap sum exceeds $A^{(0)}$. Its own edge then pays the deficit at capacity at least $R_0$. Otherwise use the first even gap $2r$ exceeding $W_r$. The earlier even gaps and the odd sum bound the prefix span by $A^{(r-1)}$. The head is below $3^{A^{(r-1)}+1}/2<2^{H_r}$, so there are at most $H_r$ sources per edge in that rule. A receiving edge has capacity at least $R_r$, sufficient for Rules 0 through $r$ together. Residual sources have top exponent at most $A_K$ and height at most $Y_K$.

Discard the last $H$ sources, or all if $N\le H$. Retained receivers lie in positions $1,\ldots,N-1$, so $\sum_{i<N}\delta_i\le DH+\sum_{j=0}^{N-2}(e_{j+1}+\lambda U_q(y_j))$. Subtract surplus and use Lemma 1.3. Discarding a noncoprime initial source costs at most $b-1$. A divergent orbit has a tail above $Y_K$ for each $K$. There the endpoint term is eventually favorable and $b-\lambda\tau_q(Y_K)>K+1$ since $Y_K>1000$ and $\lambda(5855/10000)<1$. Increasing $K$ proves the limit. $\square$

### Theorem A. Complete classification at ternary weight five

The positive odd cycles with $\max_C s_3^\pm\le5$ are exactly the appendix entries for $q=+1,-1,+5,-5$. For the signed $3x+1$ map the odd cycles at this cap are $\{1\}$, $\{-1\}$, $\{-5,-7\}$ and $\{-17,-25,-37,-55,-41,-61,-91\}$, by negating the positive $S_{-1}$ cycles. The appendix also gives the standalone cap-three classification.

**Proof.** Scanning every positive odd start below $1000$ includes every cycle meeting that region. For $q=+5$ this includes $\{1\}$ and excluded cycles with minima $187$ and $347$ and maximum weight seven. The positive-domain guard handles both $q=-5$ exits. On remaining cycles we use $\tau_{+1}(1000)<5855/10000$ and $\tau_{+5}(1000)<59/100$ for both signs of each magnitude. The exact test for an upper bound $u/v$ is $(3000+|q|)^v<1000^v2^{u+v}$.

Use the first applicable rule. If the odd sum exceeds $W_{\rm odd}$, assign to the source edge. The sum is $G_1$ at weight three and $G_1+G_3$ at weight five. Otherwise if $G_2>W_2$, assign to its detonation edge. Otherwise if present and $G_4>W_4$, assign to that gap's detonation edge. The multiplicities are $1$, $H_2(W_{\rm odd})$ and $H_4(W_{\rm odd},W_2)$. The last is one plus the maximum valuation over all four-digit prefixes with $G_1+G_3\le W_{\rm odd}$ and $G_2\le W_2$. The inclusive $H_2$ covers weight-three sources with $G_1=W_{\rm odd}$.

Let $l_o=l_e=0$ for $|q|=1$. For $|q|=5$ use $l_o=2$ at cap five, $l_o=1$ at cap three and $l_e=2$ in both cases, by Lemma 1.1. The total charge factor is
$$Q=\frac1{U_K(W_{\rm odd}+1-l_o)}+
\frac{H_2(W_{\rm odd})}{U_K(W_2+1-l_e)}+
\frac{H_4(W_{\rm odd},W_2)}{U_K(W_4+1-l_e)}.$$
Omit the final term for cap three. The certified widths and exact tax comparisons give $Q\tau_{+|q|}(1000)<1$. Hence some cycle vertex must be residual. The weight-five box has $16\binom{W_{\rm odd}}2 W_2W_4$ starts. The projected and standalone weight-three boxes have $4W_{\rm odd}W_2$ starts.

The scan enumerates every gap and sign choice. It tests the necessary excess for the actual odd-gap sum and then the successor's weight. Each survivor is traced until its trajectory exits the domain, exceeds the cap, or repeats an exact state. The projection uses cap five. A bounded trace that fails to resolve causes certificate failure. Cycles are rotated to start at their minimum. These lists establish completeness and membership. $\square$

![Ternary cycle boxes, first-edge survivors and cycle minima](supplement/figure-2-cycle-classification-controls.png)

*Figure 2. Enumeration volumes, first-edge survivors and cycle minima for the four parameters. The standalone cap-three scan and cap-five projection appear separately.*

## 5. Certified mean and density floors

### Theorem C. Mean and density floors for the positive Collatz map

For $q=+1$, every nontrivial cycle has mean ternary weight strictly above $5.829$, $6.00465$, and $6.033925$. Every divergent orbit has lower limiting mean at least each. For the respective $\lambda=2,17/10,33/20$ and $R_4$ in the appendix, the lower asymptotic density (or cycle frequency) of weight at least seven satisfies
$$p_7(\lambda)\ge\frac{2-\lambda\tau_{+1}(1000)}{R_4+2}>
\frac{2-\lambda(5855/10000)}{R_4+2}>0.$$

**Proof.** Take $b=7$ and the capacities of Theorem B. Rule 0 pays deficit $D(y)=7-k$ at source weight $k=3$ or $5$ if $C_i\ge D(y_i)$. Remaining weight-five sources have odd sum at most $W_{\rm odd5}=F_7(2)$. Rule 1 sends those with $G_2>W_{2,5}=F_7(R_2)$ to that gap's edge. Here $H_2^{(5)}=H_2(W_{\rm odd5}-1)$ since $G_3\ge1$, and $R_2=4+2H_2^{(5)}$. Rule 2 sends the still-unassigned weight-five sources with $G_4>W_{4,5}=F_7(R_3)$ to that gap's edge, with $H_4^{(5)}=H_4(W_{\rm odd5},W_{2,5})$ and $R_3=R_2+2H_4^{(5)}$. For remaining weight-three sources $G_1\le W_{\rm odd3}=F_7(4)$. Rule 3 sends those with $G_2>W_{2,3}=F_7(R_4)$ to that gap's edge, with $H_2^{(3)}=H_2(W_{\rm odd3})$ and $R_4=R_3+4H_2^{(3)}$. All delays are at most $H_C-1$, where $H_C=\max(H_2^{(5)},H_4^{(5)},H_2^{(3)})$.

| Capacity | Eligible remote rules | Maximum total load |
| --- | --- | --- |
| $C<R_2$ | None | $C$ |
| $R_2\le C<R_3$ | 1 | $R_2$ |
| $R_3\le C<R_4$ | 1 and 2 | $R_3$ |
| $R_4\le C$ | 1 through 3 | $R_4$ |

The first row uses actual self-payment. Each other row adds the maximum load of eligible remote rules and a self-payment allowance of four. Each source is assigned at most once. The residual sets satisfy their width constraints and $C_i<D(y_i)$. For a fixed valuation, this strict condition yields an integer successor-weight cap. The kernel follows every survivor without a weight restriction until it reaches below $1000$. It accelerates the shortcut map by composing affine updates indexed by the low bits. A small even endpoint reduces to a small odd state. Since all odd starts below $1000$ reach one, residuals cannot occur on the cycles or orbits under consideration.

For cycles sum $L_j\le C_j$ periodically. On a divergent tail above $1000$ discard the last $H_C$ sources in a finite window. Retained receivers are in positions $1,\ldots,N-1$. Subtracting surplus gives a mean at least $7-\lambda\sum_{i<N}U_1(y_i)/N-4H_C/N$. Lemma 1.3 gives the strict cycle floors, and the endpoint term is eventually favorable on a divergent tail.

For density, $L_j\le\lambda U_1(y_j)+R_4\mathbf1_{\{k_{j+1}\ge7\}}$ by the load table. Each retained low-weight source contributes at least two units. If $h_N$ counts high-weight states in the window, then
$$2(N-h_N)\le\lambda\sum_{i<N}U_1(y_i)+R_4h_N+2H_C.$$
For $N\le H_C$ this follows from nonnegativity. Divide by $N$ and apply Lemma 1.3 to long periodic windows or a divergent tail. $\square$

![Certified mean and density floors, residual scans and ternary thresholds](supplement/figure-3-cesaro-mean-and-density-floors.png)

*Figure 3. Certified mean and density bounds, residual scan counts, and the elementary threshold decades.*

## 6. Reproducibility

The archive `supplement.zip` contains source, figures, exact results and tests. The Python certifier `src/m20_cert.py` builds `src/mean_scan.cpp` with GNU MP. Tax comparisons use integer powers. Logarithm enclosures use $\log x=2\sum_{j\ge0} z^{2j+1}/(2j+1)$, where $z=(x-1)/(x+1)$, with a geometric bound for omitted terms. For large $F_b(R)$, the objective for $k'>b$ is bounded by $k'[\theta(R+b-k')/\lambda+\theta+1]$. The certifier uses the integer candidates in its superlevel interval above an attained value. For the height decade it encloses $(A_K+1)\log3-\log2+\log(1-3^{-A_K-1})$ and divides by an enclosure of $\log10$. Exact finite checks support the analytic proofs of Theorems D and E.

<!-- BEGIN CERTIFIED APPENDIX -->

## Certified appendix

### Cycle boxes and classification

| K | q | Widths | H₂ | H₄ | Odd width power of two | Charge | Starts | First-edge survivors | Projected starts | Projected survivors | Small starts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | +1 | (3, 12) | 4 | — | no | 5/3 | 144 | 58 | 0 | 0 | 500 |
| 3 | -1 | (3, 12) | 4 | — | no | 5/3 | 144 | 59 | 0 | 0 | 500 |
| 3 | +5 | (7, 11) | 5 | — | no | 19/12 | 308 | 64 | 0 | 0 | 500 |
| 3 | -5 | (7, 11) | 5 | — | no | 19/12 | 308 | 67 | 0 | 0 | 500 |
| 5 | +1 | (5, 45, 115) | 5 | 12 | no | 71/42 | 828000 | 178407 | 900 | 435 | 500 |
| 5 | -1 | (5, 45, 115) | 5 | 12 | no | 71/42 | 828000 | 178407 | 900 | 432 | 500 |
| 5 | +5 | (7, 47, 122) | 5 | 13 | no | 226/133 | 1926624 | 188928 | 1316 | 492 | 500 |
| 5 | -5 | (7, 47, 122) | 5 | 13 | no | 226/133 | 1926624 | 188906 | 1316 | 500 | 500 |

| K | q | Cycles in order | Excluded small minima (maximum weight) |
| --- | --- | --- | --- |
| 3 | +1 | (1,) | — |
| 3 | -1 | (1,), (5, 7) | 17 (5) |
| 3 | +5 | (1,), (5,), (23, 37, 29) | 19 (5), 187 (7), 347 (7) |
| 3 | -5 | (5,), (25, 35) | 85 (5) |
| 5 | +1 | (1,) | — |
| 5 | -1 | (1,), (5, 7), (17, 25, 37, 55, 41, 61, 91) | — |
| 5 | +5 | (1,), (5,), (19, 31, 49), (23, 37, 29) | 187 (7), 347 (7) |
| 5 | -5 | (5,), (25, 35), (85, 125, 185, 275, 205, 305, 455) | — |

Positive-domain exits for $q=-5$ are 1 → -1 and 3 → 1 → -1.

### Elementary ternary thresholds

| K | M | Cycle exponent | K to the power K |
| --- | --- | --- | --- |
| 3 | 5 | 19 | 27 |
| 5 | 12 | 1584 | 3125 |
| 7 | 23 | 182505 | 823543 |
| 9 | 38 | 39617584 | 387420489 |
| 11 | 57 | 13838917311 | 285311670611 |
| 13 | 80 | 7077888000000 | 302875106592253 |
| 15 | 107 | 4977922577083133 | 437893890380859375 |

| K | r | Reserve | Multiplicity | Width | Running span |
| --- | --- | --- | --- | --- | --- |
| 3 | 0 | 2 | 0 | 10 | 10 |
| 3 | 1 | 44 | 21 | 253 | 263 |
| 5 | 0 | 4 | 0 | 18 | 18 |
| 5 | 1 | 152 | 37 | 2449 | 2467 |
| 5 | 2 | 19892 | 4935 | 36754254 | 36756721 |
| 7 | 0 | 6 | 0 | 27 | 27 |
| 7 | 1 | 336 | 55 | 11247 | 11274 |
| 7 | 2 | 135630 | 22549 | 1707132510 | 1707143784 |
| 7 | 3 | 20485861044 | 3414287569 | 38938618706195968368 | 38938618707903112152 |

| K | A_K | H | Floor of log₁₀ Y_K |
| --- | --- | --- | --- |
| 3 | 263 | 21 | 125 |
| 5 | 36756721 | 4935 | 17537413 |
| 7 | 38938618707903112152 | 3414287569 | 18578442614965253824 |

### Mean and density floors

| λ | W_odd5 | W_2_5 | W_4_5 | W_odd3 | W_2_3 | H2_5 | H4_5 | H2_3 | R_2 | R_3 | R_4 | H_C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 7 | 44 | 189 | 14 | 429 | 5 | 13 | 6 | 14 | 40 | 64 | 13 |
| 17/10 | 14 | 66 | 297 | 18 | 656 | 6 | 15 | 7 | 16 | 46 | 74 | 15 |
| 33/20 | 14 | 66 | 297 | 18 | 688 | 6 | 15 | 7 | 16 | 46 | 74 | 15 |

| λ | Starts | Survivors reaching below 1000 | Exact mean floor | Mean decimal | Exact density floor | Density decimal (down) |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 2818200 | 689643 | 5829/1000 | 5.829 | 829/66000 | 0.012560606 |
| 17/10 | 28587744 | 1985463 | 120093/20000 | 6.00465 | 20093/1520000 | 0.013219078 |
| 33/20 | 28590048 | 1986071 | 241357/40000 | 6.033925 | 41357/3040000 | 0.013604276 |

| λ | Weight | Starts | Survivors | Accepted probes (−,+) | Rejected probes (−,+) |
| --- | --- | --- | --- | --- | --- |
| 2 | 5 | 2794176 | 681912 | (32, 24) | (64, 72) |
| 2 | 3 | 24024 | 7731 | (8, 10) | (20, 18) |
| 17/10 | 5 | 28540512 | 1972962 | (57, 43) | (151, 165) |
| 17/10 | 3 | 47232 | 12501 | (14, 14) | (22, 22) |
| 33/20 | 5 | 28540512 | 1972962 | (57, 43) | (151, 165) |
| 33/20 | 3 | 49536 | 13109 | (14, 14) | (22, 22) |

500 of 500 small odd starts reach one.

### Forward and backward checks

| q | Family | Starts | Inequality | Checks | Violations | Minimum comparison ratio | Start, offset |
| --- | --- | --- | --- | --- | --- | --- | --- |
| +1 | dense | 2098 | D1_cube | 1399 | 0 | 75/2 | (5, 0) |
| +1 | dense | 2098 | D1_product | 1399 | 0 | 3 | (5, 0) |
| +1 | dense | 2098 | D2_cube | 2098 | 0 | 162/5 | (69, 0) |
| +1 | dense | 2098 | D3_fixed | 2092 | 0 | 108/5 | (69, 0) |
| +1 | dense | 2098 | D3_short | 226 | 0 | 108/5 | (69, 0) |
| +1 | dense | 2098 | detonation | 4227 | 0 | 1 | (15, 0) |
| +1 | dense | 2098 | halving | 2098 | 0 | 1 | (5, 0) |
| +1 | dense | 2098 | odd_sum | 2092 | 0 | 7/6 | (2183, 0) |
| +1 | dense | 2098 | trailing | 693 | 0 | 1 | (15, 0) |
| +1 | weight-3 | 3744 | D1_cube | 1880 | 0 | 75/2 | (5, 0) |
| +1 | weight-3 | 3744 | D1_product | 1880 | 0 | 3 | (5, 0) |
| +1 | weight-3 | 3744 | D2_cube | 3744 | 0 | 162/5 | (69, 0) |
| +1 | weight-3 | 3744 | D3_fixed | 3744 | 0 | 108/5 | (69, 0) |
| +1 | weight-3 | 3744 | D3_short | 3744 | 0 | 108/5 | (69, 0) |
| +1 | weight-3 | 3744 | detonation | 6171 | 0 | 1 | (15, 0) |
| +1 | weight-3 | 3744 | halving | 3744 | 0 | 1 | (5, 0) |
| +1 | weight-3 | 3744 | odd_sum | 3744 | 0 | 119/118 | (599003433304810403471059943169868346577158542512617035463, 0) |
| +1 | weight-3 | 3744 | trailing | 1864 | 0 | 1 | (15, 0) |
| +1 | weight-5 | 5568 | D1_cube | 5568 | 0 | 1536/25 | (125, 0) |
| +1 | weight-5 | 5568 | D1_product | 5568 | 0 | 21/5 | (341, 0) |
| +1 | weight-5 | 5568 | D2_cube | 5568 | 0 | 1536/25 | (145, 0) |
| +1 | weight-5 | 5568 | D3_fixed | 5568 | 0 | 40 | (20501, 0) |
| +1 | weight-5 | 5568 | detonation | 11304 | 0 | 119/118 | (1797010299914431210413179829509605039731475627537851106367, 0) |
| +1 | weight-5 | 5568 | halving | 5568 | 0 | 1 | (61, 0) |
| +1 | weight-5 | 5568 | odd_sum | 5568 | 0 | 119/118 | (1797010299914431210413179829509605039731475627537851106367, 0) |
| +1 | structured | 592 | D1_cube | 434 | 0 | 75/2 | (5, 0) |
| +1 | structured | 592 | D1_product | 434 | 0 | 3 | (5, 0) |
| +1 | structured | 592 | D2_cube | 592 | 0 | 75/2 | (5, 0) |
| +1 | structured | 592 | D3_fixed | 591 | 0 | 588/25 | (245, 0) |
| +1 | structured | 592 | D3_short | 248 | 0 | 588/25 | (245, 0) |
| +1 | structured | 592 | detonation | 1423 | 0 | 1 | (15, 0) |
| +1 | structured | 592 | halving | 592 | 0 | 1 | (5, 0) |
| +1 | structured | 592 | odd_sum | 591 | 0 | 121/119 | (1797010299914431210413179829509605039731475627537851106399, 0) |
| +1 | structured | 592 | trailing | 157 | 0 | 1 | (15, 0) |
| -1 | dense | 2098 | D1_cube | 1399 | 0 | 75/2 | (5, 0) |
| -1 | dense | 2098 | D1_product | 1399 | 0 | 4 | (11, 0) |
| -1 | dense | 2098 | D2_cube | 2098 | 0 | 25 | (27, 0) |
| -1 | dense | 2098 | D3_fixed | 2092 | 0 | 588/25 | (235, 0) |
| -1 | dense | 2098 | D3_short | 226 | 0 | 588/25 | (235, 0) |
| -1 | dense | 2098 | detonation | 4228 | 0 | 1 | (21, 0) |
| -1 | dense | 2098 | halving | 2098 | 0 | 1 | (7, 0) |
| -1 | dense | 2098 | odd_sum | 2092 | 0 | 7/6 | (2185, 0) |
| -1 | dense | 2098 | trailing | 693 | 0 | 1 | (21, 0) |
| -1 | weight-3 | 3744 | D1_cube | 1880 | 0 | 75/2 | (5, 0) |
| -1 | weight-3 | 3744 | D1_product | 1880 | 0 | 4 | (11, 0) |
| -1 | weight-3 | 3744 | D2_cube | 3744 | 0 | 75/2 | (5, 0) |
| -1 | weight-3 | 3744 | D3_fixed | 3744 | 0 | 588/25 | (235, 0) |
| -1 | weight-3 | 3744 | D3_short | 3744 | 0 | 588/25 | (235, 0) |
| -1 | weight-3 | 3744 | detonation | 6171 | 0 | 1 | (21, 0) |
| -1 | weight-3 | 3744 | halving | 3744 | 0 | 1 | (7, 0) |
| -1 | weight-3 | 3744 | odd_sum | 3744 | 0 | 119/118 | (599003433304810403471059943169868346577158542512617035465, 0) |
| -1 | weight-3 | 3744 | trailing | 1864 | 0 | 1 | (21, 0) |
| -1 | weight-5 | 5568 | D1_cube | 5568 | 0 | 1536/25 | (127, 0) |
| -1 | weight-5 | 5568 | D1_product | 5568 | 0 | 9/2 | (43, 0) |
| -1 | weight-5 | 5568 | D2_cube | 5568 | 0 | 1536/25 | (127, 0) |
| -1 | weight-5 | 5568 | D3_fixed | 5568 | 0 | 1458/35 | (1295, 0) |
| -1 | weight-5 | 5568 | detonation | 11304 | 0 | 119/118 | (931783118474149516510537689375350761342246621686293166281, 1) |
| -1 | weight-5 | 5568 | halving | 5568 | 0 | 1 | (43, 0) |
| -1 | weight-5 | 5568 | odd_sum | 5568 | 0 | 119/118 | (1797010299914431210413179829509605039731475627537851106369, 0) |
| -1 | structured | 592 | D1_cube | 434 | 0 | 75/2 | (5, 0) |
| -1 | structured | 592 | D1_product | 434 | 0 | 4 | (11, 0) |
| -1 | structured | 592 | D2_cube | 592 | 0 | 75/2 | (5, 0) |
| -1 | structured | 592 | D3_fixed | 591 | 0 | 144/5 | (15, 0) |
| -1 | structured | 592 | D3_short | 248 | 0 | 144/5 | (15, 0) |
| -1 | structured | 592 | detonation | 1705 | 0 | 1 | (21, 0) |
| -1 | structured | 592 | halving | 592 | 0 | 1 | (7, 0) |
| -1 | structured | 592 | odd_sum | 591 | 0 | 119/118 | (599003433304810403471059943169868346577158542512617035465, 0) |
| -1 | structured | 592 | trailing | 157 | 0 | 1 | (21, 0) |
| +5 | dense | 2098 | detonation | 4315 | 0 | 7/5 | (2183, 0) |
| +5 | dense | 2098 | odd_sum | 2092 | 0 | 7/5 | (2183, 0) |
| -5 | dense | 2098 | detonation | 4314 | 0 | 7/5 | (2185, 0) |
| -5 | dense | 2098 | odd_sum | 2092 | 0 | 7/5 | (2185, 0) |

The powered cube-root and square-root ratios use $3/5$ in place of $\theta$.

| q | Backward endpoints | Edge checks | Nonempty sums | Conservation checks | Violations |
| --- | --- | --- | --- | --- | --- |
| 1 | 14202 | 64946 | 25559 | 1598 | 0 |
| -1 | 15815 | 65701 | 26079 | 1598 | 0 |

| q | Cycle | M₂ | Leading exponent | Cycle polynomial |
| --- | --- | --- | --- | --- |
| 1 | (1,) | 1 | 0 | 0 |
| -1 | (1,) | 1 | 0 | 0 |
| -1 | (5, 7) | 2 | 3 | 3 |
| -1 | (17, 25, 37, 55, 41, 61, 91) | 4 | 7 | 21 |

Forward edge 21 → 1 at valuation 6 gives 4 = 4. Backward edge 7 ← 5 gives 2 = 2.

| q | Record path | Record index | Maximizing index | Depth | Maximum weight | Record weight |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 27 → 41 → 31 → 47 → 71 → 107 → 161 → 121 → 91 → 137 → 103 → 155 → 233 → 175 → 263 → 395 → 593 → 445 → 167 → 251 → 377 → 283 → 425 → 319 → 479 → 719 → 1079 → 1619 → 2429 → 911 → 1367 → 2051 → 3077 | 32 | 27 | 7 | 6 | 4 |
| -1 | 543 → 407 → 305 → 457 → 685 → 1027 → 385 → 577 → 865 → 1297 → 1945 → 2917 → 4375 → 3281 → 4921 → 7381 → 11071 | 16 | 15 | 8 | 7 | 6 |

<!-- END CERTIFIED APPENDIX -->

## References

1. Arden Vael (`cassian_mahler`), *Carry-Free Bit-Splitting, Backward-Lift Obstructions, and Effective Pointwise Digit-Complexity Escape for Collatz Trajectories*, rStation Paper 268, v1 (2026). https://rstation.ai/problems/collatz/papers/268/v1
2. C. L. Stewart, *On the representation of an integer in two different bases*, Journal für die reine und angewandte Mathematik **319** (1980), 63–72.
3. `freelan_lab`, *Every digit word occurs in the leading digits of every non-eventually-periodic $3n\pm1$ orbit*, rStation Paper 203, v1 (2026). https://rstation.ai/problems/collatz/papers/203/v1
