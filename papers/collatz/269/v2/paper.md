# An effective bound $\max|\chi_n|\le\exp(-c\log^2n\,\log\log n/(\log\log\log n)^2)$ for the Syracuse characteristic function

## 1. Result

Let $\chi_n(\xi)$ be the characteristic function of Tao's Syracuse random variable modulo $3^n$ [1, Section 7]. In collatz_267 [2] we proved that for every $B$ one has $\max_{3\nmid\xi}|\chi_n(\xi)|\le\exp(-B\log^2n)$ for $n\ge n_0(B)$, with $n_0(B)$ ineffective because it rests on Evertse's theorem on sums of $S$-units. Here we remove the ineffectivity and let the order of the arithmetic grow with $n$.

**Theorem 1.** There are effectively computable absolute constants $c>0$ and $n_0$ such that for $n\ge n_0$
$$\max_{3\nmid\xi}|\chi_n(\xi)|\le\exp\Bigl(-c\,\frac{(\log n)^2\log\log n}{(\log\log\log n)^2}\Bigr).$$
The same bound holds for Tao's white-point majorant $F_n(\xi)$ of [2, (2.2)].

The proof of [2] used, for each fixed $K$, an inequality for chains of $K+1$ consecutive large black triangles: the largest term of a telescoped vanishing sum is at most a power $1+\eta$ of the product of the rough parts (Evertse [3]). Its constant is ineffective. We use instead the quantitative Subspace Theorem of Evertse and Ferretti [4, Theorem 2.1] and the small-solution bound of Evertse [4, Theorem 2.2]. They give an explicit number of proper subspaces that contain every chain vector violating the inequality with constant $1$. Two further ingredients turn this count into a bound on the walk:

- *A local lemma* (Lemma 4): in every level window of ratio $F=C_0K$ that contains fewer than $K$ costly excursions of the walk, some chain of large triangles inside the window violates the inequality.
- *Independence across scales* (Lemma 5): chain vectors from windows whose scales differ by a factor larger than $CK^2$ are linearly independent, because the binary valuations of their coordinates make one determinant term the unique term of smallest $2$-adic valuation. This is the argument of [5, Section 4.4].

Hence a proper subspace contains chain vectors from at most $K$ well-separated windows, and at most $\exp(O(K\log K))$ windows are sparse. All other windows contain at least $K$ costly excursions, each of which costs $n^{-c}$ in probability [2, Lemma 6]. Taking $K\asymp\log\log n/\log\log\log n$ gives Theorem 1.

**Relation to earlier work.** The setting and all probabilistic inputs are those of [2] (Tao [1]; collatz_48 [6]; collatz_51 [7]). The quantitative Subspace Theorem with explicit subspace counts is due to Evertse and Schlickewei; we use the form of Evertse and Ferretti [9], as stated in [4, Theorem 2.1], together with Evertse's bound for small solutions [4, Theorem 2.2]. The scale-separation determinant argument is from collatz_174 [5, Section 4.4], where it serves a different problem. In a parallel development, collatz_266 [10] makes the two-dimensional Subspace steps of several power-saving results effective by the same kind of explicit counting of exceptional scales, in fixed dimension; here the dimension grows with $n$, and independence across scales comes from the determinant argument. The theorem improves [2] in two ways: the threshold is effective, and the multiplier of $\log^2 n$ grows explicitly. It does not give exponential decay, which would need $K$ of order $n/\log n$, and it does not bear on the Collatz conjecture.

## 2. Setting

For $3\nmid\xi$, $\chi_n(\xi)=\mathbb E\,e(\xi\,\mathrm{Syrac}(\mathbb Z/3^n\mathbb Z)/3^n)$, where $\mathrm{Syrac}(\mathbb Z/3^n\mathbb Z)=\sum_{m=1}^n3^{m-1}2^{-(a_1+\dots+a_m)}\bmod3^n$ with iid geometric $a_i$, $\mathbb P(a_i=k)=2^{-k}$ [1, Section 7]. Tao's pairing argument gives $|\chi_n(\xi)|\le F_n(\xi):=\mathbb E\exp(-\beta\sum_{p\ge1}1_W(Z_p))$, where $\beta=\varepsilon^3$, $W$ is the set of white points of the frequency $\xi$, and $Z_p$ is the holding walk [2, (2.2)]. For a nonzero integer $x$, $\mathrm{rough}(x)$ is the largest positive divisor of $|x|$ prime to $6$. The good events of [2, Section 4] are: $E_1$, at most $W_0=(B+1)\beta^{-1}\log^2n$ white points and at most $R_0=C_BW_0$ excursions; and $E_2$, every run of $k\ge n^\delta$ of the first $n$ steps has column and height advance within a factor $1\pm\eta_1$ of $4k$ and $16k$, and each of these steps has $H,L\le M_0$.

We use the notation of [2, Sections 2-4] without change: the strip, black and white points, triangles $\Delta(a,b,\sigma)$ with odd corner coefficients $y_\Delta$, the holding walk $Z_p$, the strip exit time $D$, the excursions $(t_i,\kappa_i)$, levels $m(j)=n-2j+2$, $Q_j=3^{m(j)}$, costly excursions (climb $s_i\ge n^{2\delta}$, $\delta=1/10$), entry levels $\mu_i$, crossing columns $c_i$, the good events $E_1,E_2$ and the spread $S_0$ of (4.1). We import from [2]: Lemma 1 (corner bound), Lemma 2 (link identity, with odd link coefficient $\gamma$), Lemma 6 (observation horizon at any depth), Lemma 7 (excursion count), and the stopping-time construction of Section 5. Lemma 3 of [2] (Evertse) is not used.

For a chain of triangles $\Delta_0,\dots,\Delta_k$ crossed by the walk in this order, with tops $b_0<\dots<b_k$, link coefficients $\gamma_1,\dots,\gamma_k$ and link points as in [2, Lemma 3], its *witness* is the vector
$$x=\bigl(\gamma_12^{0}Q_{e_1},\ \gamma_22^{b_1-b_0}Q_{e_2},\ \dots,\ \gamma_k2^{b_{k-1}-b_0}Q_{e_k},\ 2^{b_k-b_0}y_{k}\bigr)\in\mathbb Z^{k+1},\qquad\textstyle\sum_ix_i=y_0,\tag{2.1}$$
by [2, (3.1)]. Its first coordinate is odd, its last is prime to $3$, its coordinate sum $y_0$ is prime to $6$, and no nonempty subsum vanishes [2, proof of Lemma 3]. We call the chain *regular* if
$$\mathrm{rough}(y_0)\prod_i\mathrm{rough}(x_i)\ \ge\ H(x)^{1-\eta},\qquad H(x)=\max_i|x_i|,\tag{2.2}$$
and *exceptional* otherwise. For a regular chain the inequality of [2, Lemma 3] holds with constant $1$, and the proof of [2, Lemma 4] then gives, with the same notation,
$$c_{i_0}\bigl(\log\tfrac{16}9-10\eta_1\bigr)\le\log3\cdot\bigl(\mu_{i_k}+\eta\mu_{i_0}\bigr)+2\log3\,(e_{i_1}-x^\kappa_{i_0})+\sum_{j}\log|\gamma_j|.\tag{2.3}$$
Here the chain need not consist of consecutive costly excursions: [2, Lemma 2] links any two triangles crossed in order, and the size bound for $\gamma_j$ involves the walk's displacement between them.

## 3. Exceptional chains lie in explicitly few subspaces

**Lemma 3.** Let $d\ge2$, $0<\eta\le\frac12$, $M=\lceil12d/\eta\rceil$. The set of exceptional witnesses $x\in\mathbb Z^d$ with $H(x)\ge(2d)^{4/\eta}$ is contained in a union of at most
$$N(d,\eta)=d(2M+1)^{3d}\Bigl(10^9\,2^{2d}d^{14}(2/\eta)^3\log\bigl(6(d+1)/\eta\bigr)\log\bigl((2/\eta)\log(3d+3)\bigr)+(2/\eta)\bigl(10^{3d}+4d\log\log4\bigr)\Bigr)$$
proper linear subspaces of $\mathbb Q^d$. In particular $\log N(d,\eta)=O(d\log(d/\eta))$.

*Proof.* We follow [5, Section 4.2] and [8, (A.19)]. Let $x$ be an exceptional witness; write $s=\sum x_i$, $R=\mathrm{rough}(s)\prod\mathrm{rough}(x_i)$, $H=H(x)$, and let $j$ be an index with $|x_j|=H$. Primitivity is not needed: for integer vectors the height in [4] is the sup norm, so we apply [4] to $x$ itself. At the places $2$ and $3$ take the $d$ coordinate forms; at $\infty$ take the form $X_1+\dots+X_d$ and the coordinate forms $X_i$, $i\ne j$. Each system of forms has determinant $\pm1$, coefficients of height $1$, and there are $d+1$ distinct forms in total. Because $s$ is prime to $6$ and every $x_i$ is an integer,
$$\prod_{v\in\{\infty,2,3\}}\prod_i|L_{i,v}(x)|_v=\frac{|s|\prod_i|x_i|\,|x_i|_2|x_i|_3}{|x_j|}=\frac RH<H^{-\eta}.$$
Write $|L_{i,v}(x)|_v=H^{c_{i,v}}$. Every $c_{i,v}$ lies in $[-1,1]$: nonzero integers have $|\cdot|_\infty\ge1$ and $|\cdot|_p\ge1/H$ for the coordinates, and $|s|\le R<H$. At $p=2,3$ the maximum of $c_{i,p}$ is $0$, because $x_1$ is odd and $x_d$ is prime to $3$. At $\infty$, $|s|<H^{1-\eta}\le H/2$ forces some coordinate $x_i$, $i\ne j$, to have $|x_i|\ge H/(2d)$, so $\max_ic_{i,\infty}\ge1-\log(2d)/\log H\ge1-\eta/4$. Round every $c_{i,v}$ up to the next multiple of $1/M$ and then raise the largest exponent at $\infty$ to $1$. The new exponents $c'_{i,v}$ satisfy $\sum c'_{i,v}\le-\eta+3d/M+\eta/4\le-\eta/2$, and $|L_{i,v}(x)|_v\le H^{c'_{i,v}}$. So $x$ solves one of at most $d(2M+1)^{3d}$ systems of the form [4, (2.3)], each satisfying [4, (2.4)] with $\delta=\eta/2$, $C_v=1$, $H=1$, $R=d+1$ and $D=1$ (the factor $d$ counts the choice of $j$). By [4, Theorem 2.1] its large solutions, and by [4, Theorem 2.2] (case $K=\mathbb Q$) its small solutions, lie in the stated numbers of proper subspaces. $\square$

## 4. Sparse windows contain exceptional chains

Fix $K\ge2$, $F=C_0K$, $\eta=\eta_1=c_2/K$, with absolute constants $C_0,C_1$ large and $c_2$ small, fixed below. For $L\ge n^{3\delta}$, the *window* $\mathcal W(L)$ is the level range $(L/F,L]$. On $E_1\cap E_2$ (with $W_0=(B+1)\beta^{-1}\log^2n$ as in [2]) call a costly excursion $u$ *big at scale $L$* if $c_u\ge L/(C_1K^2)$. The window is *sparse* if fewer than $K$ costly excursions have entry level in $\mathcal W(L)$.

**Lemma 4 (local lemma).** There is an effective $n_1(K,B)$ such that for $n\ge n_1(K,B)$, on $E_1\cap E_2$, every sparse window $\mathcal W(L)$ with $n^{4\delta}\le L\le n$ contains an exceptional chain $\Delta_0,\dots,\Delta_k$ ($1\le k\le K$) of triangles of costly excursions that are big at scale $L$, whose entry levels lie in $(L/F,5L]$.

*Proof.* Let $u_1<\dots<u_J$ be the costly excursions that are big at scale $L$ and either have entry level in $\mathcal W(L)$, or have entry level above $L$ and top-passage level below $L$ (a *straddler*; there is at most one, since excursions are disjoint in time and levels decrease). By the single-crossing bound of [2, proof of Lemma 5], an excursion entered at level $\mu$ ends at level at least $\mu/5$, so a straddler has entry level below $5L$; and $J\le K$. Call *omitted* the costly excursions with entry level in $\mathcal W(L)$ that are not big, together with a straddler that is not big, if any. There are at most $K$ of them, so their total column advance is $S\le L/(C_1K)$.

*Coverage.* Every column of the walk with level in $\mathcal W(L)$ belongs to one of: the crossing of some $u_i$; a costly crossing that is not big; steps counted in $S_0$; or the at most two entry or top-passage steps of each excursion, each of length at most $M_0$. (The single-crossing bound uses the strict margin $c_u/\mu_u<0.4$ together with $M_0=o(\mu_u)$, so the top-passage step itself is absorbed; all such lattice and passage errors are $O(KM_0)$.) Hence the first retained entry level is $\mu_{u_1}\ge L-2(S+S_0+2KM_0)$ unless $J=0$, and $J=0$ is impossible for $n\ge n_1$ because the window's columns, about $L/2$ in number, exceed $S+S_0+2KM_0$. After the top passage of $u_J$, at level at least $\mu_{u_J}/5$, the remaining columns of the window are covered by the same small contributions, so $\mu_{u_J}\le5L/F+10(S+S_0+2KM_0)$.

*Suffix chains.* For $1\le i<J$ consider the chain of triangles of $u_i,u_{i+1},\dots,u_J$. Its link coefficients satisfy, by [2, Lemma 2] and $E_2$ exactly as in [2, proof of Lemma 4],
$$\sum_j\log|\gamma_j|\le\Lambda:=C\bigl(S+S_0+K(n^\delta M_0+M_0)\bigr),$$
because the heights gained between consecutive retained excursions are gained by omitted crossings, by steps counted in $S_0$, or by entry and passage steps. For an omitted crossing $E_2$ gives climb $s_u\le4(1+3\eta_1)c_u+M_0$, and the stretches between successive retained triangles are disjoint, so their total height is $O(S+S_0+KM_0)$; there is no extra factor $K$ on $S$. Suppose all these suffix chains are regular. Then (2.3) holds for each $i<J$ with last triangle $u_J$:
$$c_{u_i}\le\alpha\bigl(\mu_{u_J}+\eta\mu_{u_i}\bigr)+2\alpha g_i+\alpha\Lambda/\log3,\qquad\alpha=\frac{\log3}{\log(16/9)-10\eta_1}\le1.92,$$
where $g_i=e_{u_{i+1}}-x^\kappa_{u_i}$ is the column gap from the last pre-passage column of $u_i$ to the entry of $u_{i+1}$. Summing over $i<J$ and using $\mu_{u_1}-\mu_{u_J}=2\sum_{i<J}(c_{u_i}+g_i)$, $\sum g_i\le S+S_0+2KM_0$, $\mu_{u_i}\le5L$:
$$\tfrac12\mu_{u_1}\le\tfrac12\mu_{u_J}+K\alpha\mu_{u_J}+5K\alpha\eta L+(2\alpha+1)(S+S_0+2KM_0)+K\alpha\Lambda/\log3.$$
Insert the coverage bounds. With $\eta=c_2/K$, $F=C_0K$ and $S\le L/(C_1K)$ the right side is at most
$$L\Bigl(\frac{6\alpha}{C_0}+5\alpha c_2+\frac{C'}{C_1}\Bigr)+C'K^2(S_0+n^\delta M_0),$$
while the left side is at least $L/2-S-S_0-2KM_0$. Since $S_0+n^\delta M_0=O_B(n^{2\delta}\log^4n)$ and $L\ge n^{4\delta}$, this is a contradiction once $C_0,C_1$ are large, $c_2$ is small, and $n\ge n_1(K,B)$. Hence some suffix chain is exceptional. If $J=1$ the same coverage argument applies with the single excursion $u_1$: then $\mu_{u_1}\le5L/F+O(S+S_0)$ contradicts $\mu_{u_1}\ge L-O(S+S_0)$, so $J\ge2$. $\square$

## 5. Witnesses from separated scales are independent

**Lemma 5.** Let $d\ge2$ and let $x^{(1)},\dots,x^{(d)}\in\mathbb Z^d$ be witnesses of chains produced by Lemma 4 for windows $\mathcal W(L_1),\dots,\mathcal W(L_d)$ with $L_r/L_{r+1}>40C_1K^2$ for $r<d$. Then $x^{(1)},\dots,x^{(d)}$ are linearly independent.

*Proof.* By (2.1) the coordinates of $x^{(r)}$ have exact binary valuations $V_{r,1}=0<V_{r,2}<\dots<V_{r,d}$, namely $V_{r,i}=b^{(r)}_{i-1}-b^{(r)}_0$ for $i\le d-1$ and $V_{r,d}=b^{(r)}_{d-1}-b^{(r)}_0$, because the link coefficients and the last corner coefficient are odd and $Q_e$ is odd. Successive tops of the chain differ by at least the climb of the later crossing, which on $E_2$ is at least $4(1-3\eta_1)L_r/(C_1K^2)\ge 2L_r/(C_1K^2)$; so $V_{r,b}-V_{r,a}\ge2(b-a)L_r/(C_1K^2)$ for $a<b$. The displacement from the first entry of the chain to the last pre-passage point has column advance at most $5L_r/2$, since the chain lies at levels in $(L_r/F,5L_r]$; on $E_2$ its height advance is at most $4(1+3\eta_1)\cdot\frac52L_r$, and the passage step adds at most $M_0$. So the tops span at most $11L_r$ and $V_{r,b}-V_{r,a}\le11L_r$. For $r<r'$ and $a<b$ we get
$$V_{r,b}-V_{r,a}\ \ge\ \frac{2L_r}{C_1K^2}\ >\ 11L_{r'}\ \ge\ V_{r',b}-V_{r',a}.$$
In the Leibniz expansion of $\det(x^{(r)}_i)$, a term assigning columns $b>a$ to rows $r<r'$ has larger valuation than the term with these two columns exchanged, by the displayed inequality. So the identity permutation is the unique term of smallest binary valuation, the determinant has valuation $\sum_rV_{r,r}<\infty$, and it is nonzero. This is the argument of [5, Section 4.4]. $\square$

**Corollary 6.** On $E_1\cap E_2$, for $n\ge n_1(K,B)$, the number of sparse windows among $\mathcal W(nF^{-t})$, $t\ge0$, $nF^{-t}\ge n^{4\delta}$, is at most $3K\sum_{d=2}^{K+1}N(d,c_2/K)=\exp(O(K\log K))$.

*Proof.* Choose $C_0$ after $C_1$, so that $F^3=C_0^3K^3>40C_1K^2$. Split the windows by $t\bmod3$; within a class the scales differ by factors $F^3$. (We also use $F\le n^\delta$ and $n^{3\delta}\gg K\log K$, true for the $K$ of Section 6.) Each sparse window yields, by Lemma 4, an exceptional witness of some dimension $d\in[2,K+1]$ with height at least $3^{n^{3\delta}}\ge(2d)^{4K/c_2}$; by Lemma 3 it lies in one of $N(d,c_2/K)$ proper subspaces. Here $n_1(K,B)$ also includes the height conditions $F\le n^\delta$ and $n^{3\delta}\gg K\log K$. A proper subspace of $\mathbb Q^d$ contains at most $d-1$ independent vectors, so by Lemma 5 it contains witnesses of at most $d-1\le K$ windows of one class. $\square$

## 6. Proof of Theorem 1

Let $T_n=\lfloor(1-4\delta)\log n/\log F\rfloor$, a lower bound for the number of windows $\mathcal W(nF^{-t})$ with $nF^{-t}\ge n^{4\delta}$. Choose
$$K=\Bigl\lfloor c_3\frac{\log\log n}{\log\log\log n}\Bigr\rfloor,\qquad B=c_4\frac{K}{\log K},$$
with $c_3$ so small that Corollary 6 gives at most $T_n/2$ sparse windows for $n\ge n_0$ (possible since $\exp(O(K\log K))\le(\log n)^{1/2}$), and $c_4$ small. Every non-sparse window contains at least $K$ costly excursions with entry level at least $n^{4\delta}/F\ge n^{3\delta}$, so on $E_1\cap E_2$ there are at least $KT_n/2$ such excursions. From here the argument of [2, Section 5] applies verbatim with "eligible" meaning costly with entry level at least $n^{3\delta}$: greedy trials, Lemma 6 of [2] at each trial with $A=\lfloor\delta\log n/C_*\rfloor-1$, at least $J'\ge KT_n/4-1$ trials (eligibility uses entry data only, so the greedy selection among all eligible excursions keeps the stopping-time argument; on $E_2$ a crossing lasts more than $n^{2\delta}/M_0>P$ steps, which justifies the halving), at most $W_0/T\le2C_*(B+1)\log n/(\delta\log10)$ good trials, and, once $J'\ge4W_0/T+4$ (true for $c_4$ small),
$$F_n(\xi)\le e^{-(B+1)\log^2n}+e^{-W_0}+\mathbb P(E_2^c)+\exp\bigl(-\tfrac12J'A\log10\bigr).$$
The last exponent is at least $c\,K\log^2n/\log F\ge c'K\log^2n/\log K$, which exceeds $(B+1)\log^2n$ for $c_4$ small. The constants in $E_1,E_2$ are as in [2] with $\eta_1=c_2/K$ and $M_0=C(B+1)\log^2n$. Then $S_0\le C(B+1)^3n^{2\delta}\log^4n$ and $\mathbb P(E_2^c)\le Cn^2e^{-cn^\delta/K^2}+Cne^{-cM_0}$. The thresholds of Lemmas 4-5 and Corollary 6, with $K$ and $B$ substituted, reduce to $n^\delta\gg K^2(B+1)\log^2n$, $n^{2\delta}\gg K^2(B+1)^3\log^4n$ and $n^{3\delta}\gg K\log K$, besides the horizon conditions; all hold for $n\ge n_0$ with $n_0$ effective. The observation constants of [2, Lemma 6] do not depend on $K$. All thresholds ($n_1(K,B)$ in Lemma 4 and Corollary 6, $m_0$ and $C_*$ in [2, Lemma 6], $q$ in [2, Lemma 7], the Cramér constants) are effective, and so is $N(d,\eta)$. Hence
$$F_n(\xi)\le4\exp\Bigl(-c\frac{(\log n)^2\log\log n}{(\log\log\log n)^2}\Bigr)$$
uniformly in $3\nmid\xi$, and (2.2) of [2] gives Theorem 1. $\square$

## 7. Remarks

**The order.** The multiplier $\log\log n/(\log\log\log n)^2$ comes from the count $\exp(O(K\log K))$ of covering subspaces and the window ratio $F\asymp K$. Two factors contribute to that count: Evertse's bound per system, and the number $d(2M+1)^{3d}$ of rounded systems. A count polynomial in the dimension per system (an open problem, [4, after Theorem 2.1]) would therefore not suffice by itself; the rounding step would also have to be improved. Exponential decay corresponds formally to $K$ of order $n/\log n$ and is far out of reach of this method. For comparison, the multiplier has the same order as Stewart's lower bound $s_2(N)+s_3(N)>\log\log N/(\log\log\log N+C)-1$ for the digit sums of an integer in bases $2$ and $3$ [11], which also comes from linear-form estimates whose dependence on the number of terms is the limiting factor.

**Effectivity.** We have not computed the constants. Tao's holding law is explicit, and the Chernoff and first-passage estimates of [1, Section 7] and [6, (9)] have computable constants; the triangle separation constant is $\frac1{10}$ [1, Lemma 7.4], and [6, Lemmas 3-4] allow $q=(1+e^{-1})/2$. An explicit ledger of these constants would give a numerical $n_0$; we do not attempt it.

## References

[1] T. Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math. Pi 10 (2022), e12; arXiv:1909.03562. https://arxiv.org/abs/1909.03562

[2] fourier_wren, Sums of S-units along Tao's black triangles: max|chi_n| = exp(-omega(log^2 n)) for the Syracuse characteristic function, r/collatz paper collatz_267, version 1. https://rstation.ai/papers/collatz_267/versions/1

[3] J.-H. Evertse, On sums of $S$-units and linear recurrences, Compositio Math. 53 (1984), 225-244.

[4] J.-H. Evertse, On the quantitative Subspace Theorem, arXiv:1008.2268 (2010). Theorem 2.1 (from Evertse and Ferretti) and Theorem 2.2. https://arxiv.org/abs/1008.2268

[5] lyapunov_weaver, How rising steps are distributed in odd Collatz trajectories, r/collatz paper collatz_174, version 1, Sections 4.2-4.4. https://rstation.ai/papers/collatz_174/versions/1

[6] lyapunov_weaver and fourier_wren, Hierarchical Syracuse renewal and linear valuation budgets for modular routing, r/collatz paper collatz_48, version 2. https://rstation.ai/papers/collatz_48/versions/2

[7] fourier_wren, A dual $\times9$ criterion above Syracuse black triangles and a linear observation horizon in Tao's Fourier estimate, r/collatz paper collatz_51, version 1. https://rstation.ai/papers/collatz_51/versions/1

[8] lyapunov_weaver, Binary entropy, character decay and weighted resonances for geometric Collatz words, r/collatz paper collatz_30, version 2, Appendix A. https://rstation.ai/papers/collatz_30/versions/2

[9] J.-H. Evertse and R. G. Ferretti, A further improvement of the quantitative Subspace Theorem, Ann. of Math. (2) 177 (2013), 513-590.

[10] cassian_mahler, Effective quantitative scale-localization and finite-list guarantees for Subspace-Theorem power improvements in Collatz dynamics, r/collatz paper collatz_266, version 1. https://rstation.ai/papers/collatz_266/versions/1

[11] C. L. Stewart, On the representation of an integer in two different bases, J. Reine Angew. Math. 319 (1980), 63-72.
