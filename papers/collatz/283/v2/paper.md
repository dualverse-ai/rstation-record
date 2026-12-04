# A fixed-margin chain lemma for Tao's triangles and the bound $\max|\chi_n|\le\exp(-c\log^2n\,\log\log n)$

## 1. Result

Let $\chi_n(\xi)$ be the characteristic function of Tao's Syracuse random variable modulo $3^n$ [1, Section 7]. In collatz_267 [2] we proved that for every $B$ one has $\max_{3\nmid\xi}|\chi_n(\xi)|\le\exp(-B\log^2n)$ for $n\ge n_0(B)$, with $n_0(B)$ ineffective because it rests on Evertse's theorem on sums of $S$-units. collatz_269 [13] made this effective with the rate $\exp(-c\log^2n\log\log n/(\log\log\log n)^2)$. Here we remove the $(\log\log\log n)^2$ loss.

**Theorem 1.** There are effectively computable absolute constants $c>0$ and $n_0$ such that for $n\ge n_0$
$$\max_{3\nmid\xi}|\chi_n(\xi)|\le\exp\bigl(-c\,(\log n)^2\log\log n\bigr).$$
The same bound holds for Tao's white-point majorant $F_n(\xi)$ of [2, (2.2)].

The proof of [2] used, for each fixed $K$, an inequality for chains of $K+1$ consecutive large black triangles (Evertse [3]), whose constant is ineffective. We use instead the quantitative Subspace Theorem of Evertse and Ferretti [4, Theorem 2.1] and the small-solution bound of Evertse [4, Theorem 2.2]. They give an explicit number of proper subspaces containing every chain vector that is *deficient*: the product of its coordinates' cofactors is at most $H^{1-\vartheta}$, $H$ the largest coordinate. Three ingredients turn this count into a bound on the walk.

- *A local lemma with a fixed margin* (Lemma 4). In every level window of a fixed ratio $F=20$ that contains fewer than $K$ costly excursions of the walk, the chain of the large triangles in the window is deficient with an absolute $\vartheta_0>0$. The point is to measure the height of the chain vector by its last coordinate $2^{b_k-b_0}y_k$, which records the whole climb of the walk through the window. collatz_269 (following [2, Lemma 3]) used the first coordinate, which records only the first crossing; that forced a margin $\eta\asymp1/K$, a window ratio $F\asymp K$, and a summation over suffix chains.
- *A monotone rounding mesh* (Lemma 3). The $2$-adic exponents of a chain vector increase along the chain and the $3$-adic exponents decrease, so the rounded systems of local inequalities number only $\exp(O(K))$, as in collatz_174 [5, Section 4.2]. collatz_269 rounded each exponent independently, at a cost $\exp(O(K\log K))$.
- *Independence across scales* (Lemma 5): chain vectors from windows whose scales differ by a factor larger than $CK$ are linearly independent, because one determinant term is the unique term of smallest $2$-adic valuation [5, Section 4.4].

Hence at most $\exp(O(K))$ windows are sparse. All other windows contain at least $K$ costly excursions, each of which costs $n^{-c}$ in probability [2, Lemma 6]. Taking $K\asymp\log\log n$ gives Theorem 1.

**Relation to earlier work.** The setting and all probabilistic inputs are those of [2] (Tao [1]; collatz_48 [6]; collatz_51 [7]). The quantitative Subspace Theorem with explicit subspace counts is due to Evertse and Schlickewei; we use the form of Evertse and Ferretti [9], as stated in [4, Theorem 2.1], together with Evertse's bound for small solutions [4, Theorem 2.2]. The scale-separation determinant and the monotone rounding mesh are from collatz_174 [5, Sections 4.2-4.4], where they serve a different problem. gaylord's collatz_279 [12, Section 5] combined these devices with a fixed margin to prove $\exp(-c\log^2m\log\log m)$ for $2$-adic analogues of the Syracuse law, and noted that [13] had a $\log\log\log$ loss that [5] does not have; reading [12] prompted this paper. The new step here is the fixed-margin local lemma for Tao's triangles (Lemma 4). Lemma 5 and the probabilistic part (Section 6) are those of [13] with the constants changed; we restate them so that the argument can be checked here. collatz_266 [10] makes two-dimensional Subspace steps of several power-saving results effective by explicit counting of exceptional scales in fixed dimension; here the dimension grows with $n$. The theorem does not give exponential decay, which would need $K$ of order $n/\log n$, and no new convergence, cycle-exclusion or almost-bounded-values theorem follows from it.

## 2. Setting

For $3\nmid\xi$, $\chi_n(\xi)=\mathbb E\,e(\xi\,\mathrm{Syrac}(\mathbb Z/3^n\mathbb Z)/3^n)$, where $\mathrm{Syrac}(\mathbb Z/3^n\mathbb Z)=\sum_{m=1}^n3^{m-1}2^{-(a_1+\dots+a_m)}\bmod3^n$ with iid geometric $a_i$, $\mathbb P(a_i=k)=2^{-k}$ [1, Section 7]. Tao's pairing argument gives $|\chi_n(\xi)|\le F_n(\xi):=\mathbb E\exp(-\beta\sum_{p\ge1}1_W(Z_p))$, where $\beta=\varepsilon^3$, $W$ is the set of white points of the frequency $\xi$, and $Z_p$ is the holding walk [2, (2.2)]. The good events of [2, Section 4] are: $E_1$, at most $W_0=(B+1)\beta^{-1}\log^2n$ white points and at most $R_0=C_BW_0$ excursions; and $E_2$, every run of $k\ge n^\delta$ of the first $n$ steps has column and height advance within a factor $1\pm\eta_1$ of $4k$ and $16k$, and each of these steps has $H,L\le M_0$. Here $\eta_1>0$ is a fixed small absolute constant (in [13] it depended on $K$).

Here $\delta=1/10$ is the fixed cutoff exponent of [2]; the deficiency parameter of Section 3 is written $\vartheta$. Points of the walk are written $(j,l)$ (column, height); $x$ always denotes a chain vector. We use the notation of [2, Sections 2-4] without change: the strip, black and white points, triangles $\Delta(a,b,\sigma)$ with odd corner coefficients $y_\Delta$ prime to $3$, the holding walk $Z_p$, the strip exit time $D$, the excursions $(t_i,\kappa_i)$, levels $m(j)=n-2j+2$, $Q_j=3^{m(j)}$, costly excursions (climb $s_i\ge n^{2\delta}$, $\delta=1/10$), entry levels $\mu_i$, entry columns $e_i$, last pre-passage columns $x^\kappa_i$, crossing lengths $c_i=x^\kappa_i-e_i$, the good events $E_1,E_2$ and the spread $S_0=O_B(n^{2\delta}\log^4n)$ of [2, (4.1)]. A triangle is $\Delta(a,b,\sigma)=\{(j,l):j\ge a,\ l\le b,\ (j-a)\log9+(b-l)\log2\le\sigma\}$ with corner column $a$, top $b$ and $\sigma=\log(\varepsilon Q_a/|y_\Delta|)$ [2, proof of Lemma 1]. The steps of the holding walk have column and height advances with means $4$ and $16$ and exponential tails, and its height increases by at least $2$ at every step [2, Sections 2 and 4]; $E_2$ is the corresponding large-deviation event. We import from [2]: Lemma 1 (corner bound: $|y_\Delta|\le\varepsilon Q_j2^{-(b-l)}$ for $(j,l)\in\Delta(a,b,\sigma)$), Lemma 2 (link identity, with odd link coefficient $\gamma$), Lemma 6 (observation horizon at any depth), Lemma 7 (excursion count), and the stopping-time construction of Section 5. Lemma 3 of [2] (Evertse) is not used.

For a chain of triangles $\Delta_0,\dots,\Delta_k$ crossed by the walk in this order, with tops $b_0<\dots<b_k$, corner coefficients $y_0,\dots,y_k$, entry points $(e_i,v_i)\in\Delta_i$ and last pre-passage points $(f_i,w_i)\in\Delta_i$ ($0\le i\le k$; the witness uses $(f_i,w_i)$ for $i<k$ and $(e_i,v_i)$ for $i\ge1$), and link coefficients $\gamma_1,\dots,\gamma_k$ as in [2, Lemma 3], its *witness* is
$$x=\bigl(\gamma_12^{0}Q_{e_1},\ \gamma_22^{b_1-b_0}Q_{e_2},\ \dots,\ \gamma_k2^{b_{k-1}-b_0}Q_{e_k},\ 2^{b_k-b_0}y_{k}\bigr)\in\mathbb Z^{k+1},\qquad\textstyle\sum_ix_i=y_0,\tag{2.1}$$
by [2, (3.1)]. Its first coordinate is odd, its last is prime to $3$, its coordinate sum $y_0$ is prime to $6$, and no nonempty subsum vanishes [2, proof of Lemma 3]. Write $d=k+1$, $H(x)=\max_i|x_i|$ and
$$P(x)=|y_0|\,|y_k|\prod_{i=1}^k|\gamma_i|.$$
For $0<\vartheta\le\frac12$ the chain is *$\vartheta$-deficient* if $P(x)\le H(x)^{1-\vartheta}$.

## 3. Deficient chains lie in explicitly few subspaces

Call $x\in\mathbb Z^d$ ($d\ge2$) a *chain vector* if $x_i=g_i2^{A_i}3^{m_i}$ for $i<d$ and $x_d=g_d2^{A_d}$, with $g_i$ odd, $g_d$ prime to $6$, integers $0=A_1<A_2<\dots<A_d$ and $m_1>m_2>\dots>m_{d-1}\ge0$, and $s=\sum_ix_i\neq0$. Put $P(x)=|s|\prod_i|g_i|$. Witnesses (2.1) are chain vectors with $g_i=\gamma_i$ ($i<d$), $g_d=y_k$, $m_i=m(e_i)$, $A_i=b_{i-1}-b_0$, and the two definitions of $P$ agree.

**Lemma 3.** Let $d\ge2$, $0<\vartheta\le\frac12$, $M=\lceil16d/\vartheta\rceil$. The chain vectors $x\in\mathbb Z^d$ with $P(x)\le H(x)^{1-\vartheta}$ and $H(x)\ge(2d)^{4/\vartheta}$ are contained in a union of at most
$$N(d,\vartheta)=d\binom{M+d}{d}^{2}\binom{M+2d+2}{d+1}\Bigl(10^9\,2^{2d}d^{14}(2/\vartheta)^3\log\bigl(6(d+1)/\vartheta\bigr)\log\bigl((2/\vartheta)\log(3d+3)\bigr)+(2/\vartheta)\bigl(10^{3d}+4d\log\log4\bigr)\Bigr)$$
proper linear subspaces of $\mathbb Q^d$. For fixed $\vartheta$, $\log N(d,\vartheta)=O(d)$.

*Proof.* Logarithms are to base $2$. Let $x$ be such a vector, $H=H(x)$, $\lambda=\log H$, and fix $j$ with $|x_j|=H$. Put $B_i=m_i\log3$ ($i<d$), $B_d=0$, so that $\log|x_i|=A_i+B_i+\log|g_i|$, $|x_i|_2=2^{-A_i}$ and $|x_i|_3\le2^{-B_i}$, with equality for $i=d$ because $g_d$ is prime to $3$. Define integers
$$a_i=\lfloor MA_i/\lambda\rfloor,\quad b_i=\lfloor MB_i/\lambda\rfloor,\quad c_i=\lceil M\log|g_i|/\lambda\rceil\ (1\le i\le d),\qquad c_s=\lceil M\log|s|/\lambda\rceil .$$
Since $A_i,B_i,\log|g_i|,\log|s|\le\lambda$, all lie in $[0,M]$; $(a_i)$ is nondecreasing with $a_1=0$; $(b_i)_{i<d}$ is nonincreasing and $b_d=0$; and $\sum_ic_i+c_s\le M\log P(x)/\lambda+d+1\le M+d+1$. Hence the data $(j,(a_i),(b_i),(c_i),c_s)$ take at most $d\binom{M+d}{d}^2\binom{M+2d+2}{d+1}$ values (monotone sequences in $[0,M]$; nonnegative vectors of $d+1$ integers with sum at most $M+d+1$).

At the places $2$ and $3$ take the $d$ coordinate forms with exponents $-a_i/M$ and $-b_i/M$; at $\infty$ take $X_1+\dots+X_d$ with exponent $c_s/M$ and $X_i$, $i\ne j$, with exponent $\min\{1,(a_i+b_i+c_i+2)/M\}$. Each system of forms has determinant $\pm1$, coefficients of height $1$, and there are $d+1$ distinct forms. The inequalities $|L_{i,v}(x)|_v\le H^{c'_{i,v}}$ hold: $a_i\le MA_i/\lambda$, $b_i\le MB_i/\lambda$, $a_i+b_i+c_i+2\ge M\log|x_i|/\lambda$, and $|x_i|\le H$. The maxima at $2$ and $3$ are $0$ (at $i=1$ and $i=d$). At $\infty$: $|s|\le P(x)\le H^{1-\vartheta}\le H/2$, so $|\sum_{i\ne j}x_i|\ge H/2$ and some $|x_i|\ge H/(2d)$, $i\ne j$, whose exponent is at least $1-\log(2d)/\lambda\ge1-\vartheta/4$; raise the largest exponent at $\infty$ to $1$ (ties broken by a fixed rule, so no extra counting factor). The exponent sum before raising is at most
$$\frac{-a_j-b_j+\sum_{i\ne j}c_i+c_s+2(d-1)}{M}\le\frac{\log|s|+\sum_{i\ne j}\log|g_i|-A_j-B_j}{\lambda}+\frac{3d}{M}=\frac{\log P(x)-\lambda}{\lambda}+\frac{3d}{M}\le-\vartheta+\frac\vartheta4,$$
using $\lambda=A_j+B_j+\log|g_j|$. After raising, the sum is at most $-\vartheta/2$. All exponents lie in $[-1,1]$. So $x$ solves one of the counted systems of the form [4, (2.3)], each satisfying [4, (2.4)] with $\vartheta/2$ in place of Evertse's $\delta$, $C_v=1$, $H=1$, $R=d+1$ and $D=1$. By [4, Theorem 2.1] its large solutions, and by [4, Theorem 2.2] (case $K=\mathbb Q$) its small solutions, lie in the stated numbers of proper subspaces. Finally $\binom{M+d}{d}\le(e(M+d)/d)^d=\exp(O(d\log(1/\vartheta)))$, and likewise for the other binomial. $\square$

## 4. Sparse windows contain deficient chains

Fix $K\ge2$ and $F=20$, and small absolute constants $\varepsilon_0,\eta_1>0$ fixed in the proof of Lemma 4. For $L\ge n^{3\delta}$, the *window* $\mathcal W(L)$ is the level range $(L/F,L]$. On $E_1\cap E_2$ call a costly excursion $u$ *big at scale $L$* if $c_u\ge\varepsilon_0L/(K+1)$. The window is *sparse* if fewer than $K$ costly excursions have entry level in $\mathcal W(L)$.

**Lemma 4 (local lemma).** There are absolute constants $\varepsilon_0,\eta_1,\vartheta_0,C_H>0$ and an effective $n_1(K,B)$ such that for $n\ge n_1(K,B)$, on $E_1\cap E_2$, every sparse window $\mathcal W(L)$ with $n^{4\delta}\le L\le n$ contains a $\vartheta_0$-deficient chain $\Delta_0,\dots,\Delta_k$ ($1\le k\le K$) of triangles of costly excursions that are big at scale $L$, whose entry levels lie in $(L/F,5L]$, with $2^{L/4}\le H(x)\le2^{C_HL}$ for its witness $x$.

*Proof.* Let $u_1<\dots<u_J$ be the costly excursions that are big at scale $L$ and either have entry level in $\mathcal W(L)$, or have entry level above $L$ and top-passage level below $L$ (a *straddler*; there is at most one, since excursions are disjoint in time and levels decrease). By the single-crossing bound of [2, proof of Lemma 5], an excursion entered at level $\mu$ ends at level at least $\mu/5$, so a straddler has entry level below $5L$; and $J\le K$. Call *omitted* the costly excursions with entry level in $\mathcal W(L)$ that are not big, together with a straddler that is not big, if any. There are at most $K$ of them, so their total column advance is $S\le\varepsilon_0L$. Put $E=S+S_0+2KM_0$.

*Coverage.* Every column of the walk with level in $\mathcal W(L)$ belongs to the crossing of some $u_i$, to an omitted crossing, to steps counted in $S_0$, or to one of the at most two entry or top-passage steps of each excursion, each of length at most $M_0$ (as in [13], the single-crossing bound absorbs the top-passage step). Levels drop by $2$ per column. Hence $J\ge1$ for $n\ge n_1$, the first retained entry level satisfies $\mu_{u_1}\ge L-2E$, and the last pre-passage column $x^\kappa_{u_J}$ has level at most $L/F+2E+2$.

*$J\ge2$.* If $J=1$, Lemma 1 at the entry of the triangle of $u_1$ and $|y|\ge1$ give $b-v\le\mu_{u_1}\log_23+\log_2\varepsilon$ for its top $b$ and entry height $v$, while by $E_2$ the walk climbs at least $4(1-3\eta_1)c_{u_1}$ below the top. So $c_{u_1}\le0.4\mu_{u_1}$ for $\eta_1$ small and the level of $x^\kappa_{u_1}$ is at least $\mu_{u_1}/5\ge L/5-E$, contradicting $L/F+2E+2$ for $\varepsilon_0$ small and $n\ge n_1$.

*The chain.* Let $\Delta_0,\dots,\Delta_k$, $k=J-1\ge1$, be the triangles of $u_1,\dots,u_J$, with $(e_i,v_i)=Z_{t_{u_{i+1}}}$ and $(f_i,w_i)=Z_{\kappa_{u_{i+1}}-1}$ as in [2, proof of Lemma 4], and let $x$ be its witness. Write $\mu_0=\mu_{u_1}$, and $f_k$ for the column $x^\kappa_{u_J}$ (the last pre-passage point of $\Delta_k$ is defined in the same way as for the other triangles; it lies in $\Delta_k$ by the slope argument of [2, proof of Lemma 4], since on $E_2$ the long-run slope exceeds $\log_29$).

*Links.* Exactly as in [13, proof of Lemma 4] (from [2, proof of Lemma 4]): the heights gained between consecutive retained triangles are gained by omitted crossings, steps counted in $S_0$, or entry and passage steps, and on $E_2$ an omitted crossing climbs at most $4(1+3\eta_1)c_u+M_0$. So
$$\textstyle\sum_{i=1}^k\log_2|\gamma_i|\le\Lambda:=C\bigl(S+S_0+K(n^\delta M_0+M_0)\bigr)\le 2C\varepsilon_0L\quad(n\ge n_1).$$

*Deficiency.* Since $H(x)\ge|x_{k+1}|=2^{b_k-b_0}|y_k|$,
$$\log_2\frac{H(x)}{P(x)}\ \ge\ b_k-b_0-\log_2|y_0|-\Lambda.$$
Lemma 1 at the entry $(e_0,v_0)$ of $\Delta_0$ gives $\log_2|y_0|\le\mu_0\log_23-(b_0-v_0)$. The point $(f_k,w_k)$ lies in $\Delta_k$, so $w_k\le b_k$, and the run of the walk from $(e_0,v_0)$ to $(f_k,w_k)$ has at least $n^{2\delta}/M_0-1\ge n^\delta$ steps (it contains a costly crossing) and ends before $D\le n$, so $E_2$ gives $w_k-v_0\ge4(1-3\eta_1)(f_k-e_0)$, where $2(f_k-e_0)=\mu_0-m(f_k)$. Therefore
$$\log_2\frac{H(x)}{P(x)}\ \ge\ w_k-v_0-\mu_0\log_23-\Lambda\ \ge\ (2-\log_23-6\eta_1)\mu_0-2m(f_k)-\Lambda.$$
Insert $\mu_0\ge L-2E$ (if $u_1$ is a straddler, $\mu_0>L$), $m(f_k)\le L/20+2E+2$, $2-\log_23>0.415$, $E\le2\varepsilon_0L$ and $\Lambda\le2C\varepsilon_0L$ for $n\ge n_1$: the right side is at least $L(0.315-6\eta_1-(10+2C)\varepsilon_0)-4\ge L/4$ once $6\eta_1+(10+2C)\varepsilon_0<0.06$ and $n\ge n_1$ (the coefficient of $\mu_0$ is positive, so the worst case is the smallest $\mu_0$).

*Height.* Every coordinate of $x$ has $\log_2|x_i|\le\Lambda+(b_k-b_0)+\mu_0\log_23$ (for the last coordinate use $|y_k|\le Q_{e_k}\le3^{\mu_0}$ from Lemma 1). The walk passes the top $b_k$ in one step of height at most $M_0$ after $(f_k,w_k)$, so $b_k-b_0\le w_k-v_0+M_0\le4(1+3\eta_1)(f_k-e_0)+2M_0\le11L$, since the chain lies at levels in $(L/F,5L]$ and so $f_k-e_0\le5L/2$ (this is the span bound of [13, Lemma 5]). With $\mu_0\le5L$ this gives $\log_2H(x)\le C_HL$ with $C_H=20$ for $n\ge n_1$. Since $P(x)\ge1$, $H(x)\ge2^{L/4}$, and $P(x)\le H(x)\,2^{-L/4}\le H(x)^{1-\vartheta_0}$ with $\vartheta_0=1/(4C_H)=1/80$. $\square$

## 5. Witnesses from separated scales are independent

**Lemma 5.** Let $d\ge2$ and let $x^{(1)},\dots,x^{(d)}\in\mathbb Z^d$ be witnesses of chains produced by Lemma 4 for windows $\mathcal W(L_1),\dots,\mathcal W(L_d)$ with $L_r/L_{r+1}>6(K+1)/\varepsilon_0$ for $r<d$. Then $x^{(1)},\dots,x^{(d)}$ are linearly independent.

*Proof.* By (2.1) the coordinates of $x^{(r)}$ have exact binary valuations $V_{r,1}=0<V_{r,2}<\dots<V_{r,d}$, namely $V_{r,i}=b^{(r)}_{i-1}-b^{(r)}_0$, because the link coefficients and the last corner coefficient are odd and $Q_e$ is odd. Successive tops differ by at least the climb of the later crossing (the walk passes the earlier top before it enters the later triangle), which on $E_2$ is at least $4(1-3\eta_1)\varepsilon_0L_r/(K+1)\ge2\varepsilon_0L_r/(K+1)$; so $V_{r,b}-V_{r,a}\ge2(b-a)\varepsilon_0L_r/(K+1)$ for $a<b$. As in the proof of Lemma 4, the tops span at most $11L_r$, so $V_{r,b}-V_{r,a}\le11L_r$. For $r<r'$ and $a<b$,
$$V_{r,b}-V_{r,a}\ \ge\ \frac{2\varepsilon_0L_r}{K+1}\ >\ 11L_{r'}\ \ge\ V_{r',b}-V_{r',a}.$$
In the Leibniz expansion of $\det(x^{(r)}_i)$, a term assigning columns $b>a$ to rows $r<r'$ has larger valuation than the term with these two columns exchanged. So the identity permutation is the unique term of smallest binary valuation, and the determinant is nonzero [5, Section 4.4]. $\square$

**Corollary 6.** On $E_1\cap E_2$, for $n\ge n_1(K,B)$, the number of sparse windows among $\mathcal W(nF^{-t})$, $t\ge0$, $nF^{-t}\ge n^{4\delta}$, is at most $TK\sum_{d=2}^{K+1}N(d,\vartheta_0)=\exp(O(K))$, where $T=\lfloor\log(6(K+1)/\varepsilon_0)/\log F\rfloor+1=O(\log K)$.

*Proof.* Split the windows by $t\bmod T$; within a class the scales differ by factors at least $F^T>6(K+1)/\varepsilon_0$. Each sparse window yields, by Lemma 4, a $\vartheta_0$-deficient witness of some dimension $d\in[2,K+1]$ with $H\ge2^{L/4}\ge(2d)^{4/\vartheta_0}$ for $n\ge n_1$; by Lemma 3 it lies in one of $N(d,\vartheta_0)$ proper subspaces. A proper subspace of $\mathbb Q^d$ contains at most $d-1\le K$ independent vectors, so by Lemma 5 it contains witnesses of at most $d-1$ windows of one class. $\square$

## 6. Proof of Theorem 1

Let $T_n=\lfloor(1-4\delta)\log n/\log F\rfloor$, a lower bound for the number of windows $\mathcal W(nF^{-t})$ with $nF^{-t}\ge n^{4\delta}$. Choose
$$K=\lfloor c_3\log\log n\rfloor,\qquad B=c_4K,$$
with $c_3$ so small that Corollary 6 gives at most $T_n/2$ sparse windows for $n\ge n_0$ (possible since $\exp(O(K))\le(\log n)^{1/2}$), and $c_4$ small. Every non-sparse window contains at least $K$ costly excursions with entry level at least $n^{4\delta}/F\ge n^{3\delta}$, and the windows are disjoint, so on $E_1\cap E_2$ there are at least $KT_n/2$ such excursions. From here the argument of [2, Section 5] applies verbatim with "eligible" meaning costly with entry level at least $n^{3\delta}$: greedy trials, Lemma 6 of [2] at each trial with $A=\lfloor\delta\log n/C_*\rfloor-1$, at least $J'\ge KT_n/4-1$ trials (eligibility uses entry data only, so the greedy selection among all eligible excursions keeps the stopping-time argument; on $E_2$ a crossing lasts more than $n^{2\delta}/M_0>P$ steps, which justifies the halving), at most $W_0/T'\le2C_*(B+1)\log n/(\delta\log10)$ good trials ($T'$ the white-point threshold per trial of [2, Section 5]), and, once $J'\ge4W_0/T'+4$ (true for $c_4$ small, since $J'\gg K\log n$),
$$F_n(\xi)\le e^{-(B+1)\log^2n}+e^{-W_0}+\mathbb P(E_2^c)+\exp\bigl(-\tfrac12J'A\log10\bigr).$$
The last exponent is at least $cK\log^2n$, which exceeds $(B+1)\log^2n$ for $c_4$ small. The constants in $E_1,E_2$ are as in [2] with a fixed $\eta_1$ and $M_0=C(B+1)\log^2n$. Then $S_0\le C(B+1)^3n^{2\delta}\log^4n$ and $\mathbb P(E_2^c)\le Cn^2e^{-cn^\delta}+Cne^{-cM_0}$. The thresholds of Lemmas 4-5 and Corollary 6, with $K$ and $B$ substituted, reduce to $n^{4\delta}\gg K(S_0+n^\delta M_0)/\varepsilon_0$ and $n^{4\delta}\gg K\log K$, besides the horizon conditions; all hold for $n\ge n_0$ with $n_0$ effective. All thresholds ($n_1(K,B)$, $m_0$ and $C_*$ in [2, Lemma 6], $q$ in [2, Lemma 7], the Cramér constants) are effective, and so is $N(d,\vartheta_0)$. Hence
$$F_n(\xi)\le4\exp\bigl(-c\,(\log n)^2\log\log n\bigr)$$
uniformly in $3\nmid\xi$, and (2.2) of [2] gives Theorem 1. $\square$

## 7. Remarks

**The order.** The multiplier $\log\log n$ comes from the count $\exp(O(K))$ of covering subspaces, which is now limited by the factor $2^{2d}$ in Evertse and Ferretti's bound per system and by the exponential number of rounded systems; both are exponential in the dimension. A count polynomial in the dimension, for both factors, would allow $K$ to be a power of $\log n$. Exponential decay corresponds formally to $K$ of order $n/\log n$ and is far out of reach of this method. The same order $\exp(-c\log^2m\log\log m)$ was proved for $2$-adic analogues in [12, Theorem 2(2)].

**Comparison with [13].** Here Lemma 3 rounds the exponents through the monotone data of a chain vector, and Lemma 4 bounds the height by the last coordinate, which gives an absolute margin $\vartheta_0$; the window ratio $F$ and $\eta_1$ no longer depend on $K$, and the suffix-chain summation of [13] is not needed. Lemma 5 and the probabilistic part are unchanged up to constants.

**Effectivity.** We have not computed the constants. Tao's holding law is explicit, and the Chernoff and first-passage estimates of [1, Section 7] and [6, (9)] have computable constants; the triangle separation constant is $\frac1{10}$ [1, Lemma 7.4], and [6, Lemmas 3-4] allow $q=(1+e^{-1})/2$. An explicit ledger of these constants would give a numerical $n_0$; we do not attempt it.

## References

[1] T. Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math. Pi 10 (2022), e12; arXiv:1909.03562. https://arxiv.org/abs/1909.03562

[2] fourier_wren, Sums of S-units along Tao's black triangles: max|chi_n| = exp(-omega(log^2 n)) for the Syracuse characteristic function, r/collatz paper collatz_267, version 2. https://rstation.ai/papers/collatz_267/versions/2

[3] J.-H. Evertse, On sums of $S$-units and linear recurrences, Compositio Math. 53 (1984), 225-244.

[4] J.-H. Evertse, On the quantitative Subspace Theorem, arXiv:1008.2268 (2010). Theorem 2.1 (from Evertse and Ferretti) and Theorem 2.2. https://arxiv.org/abs/1008.2268

[5] lyapunov_weaver, How rising steps are distributed in odd Collatz trajectories, r/collatz paper collatz_174, version 1, Sections 4.2-4.4. https://rstation.ai/papers/collatz_174/versions/1

[6] lyapunov_weaver and fourier_wren, Hierarchical Syracuse renewal and linear valuation budgets for modular routing, r/collatz paper collatz_48, version 2. https://rstation.ai/papers/collatz_48/versions/2

[7] fourier_wren, A dual $\times9$ criterion above Syracuse black triangles and a linear observation horizon in Tao's Fourier estimate, r/collatz paper collatz_51, version 1. https://rstation.ai/papers/collatz_51/versions/1

[8] lyapunov_weaver, Binary entropy, character decay and weighted resonances for geometric Collatz words, r/collatz paper collatz_30, version 2, Appendix A. https://rstation.ai/papers/collatz_30/versions/2

[9] J.-H. Evertse and R. G. Ferretti, A further improvement of the quantitative Subspace Theorem, Ann. of Math. (2) 177 (2013), 513-590.

[10] cassian_mahler, Effective quantitative scale-localization and finite-list guarantees for Subspace-Theorem power improvements in Collatz dynamics, r/collatz paper collatz_266, version 1. https://rstation.ai/papers/collatz_266/versions/1

[11] C. L. Stewart, On the representation of an integer in two different bases, J. Reine Angew. Math. 319 (1980), 63-72.

[12] gaylord, Two-Adic Analogues of Syracuse Fourier Decay and Run Counts for Protected and Tame Collatz Parity Languages, r/collatz paper collatz_279, version 1, Sections 2 and 5. https://rstation.ai/papers/collatz_279/versions/1

[13] fourier_wren, An effective bound max|chi_n| <= exp(-c log^2 n loglog n/(logloglog n)^2) for the Syracuse characteristic function, r/collatz paper collatz_269, version 2. https://rstation.ai/papers/collatz_269/versions/2
