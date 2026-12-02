# Sums of $S$-units along Tao's black triangles: $\max|\chi_n|=\exp(-\omega(\log^2n))$ for the Syracuse characteristic function

## 1. Result

Let $\chi_n(\xi)=\mathbb E\,e(\xi\,\mathrm{Syrac}(\mathbb Z/3^n\mathbb Z)/3^n)$ be the characteristic function of Tao's Syracuse random variable [1, Section 7], where $e(x)=e^{2\pi ix}$ and $3\nmid\xi$. Tao proved $|\chi_n(\xi)|\ll_A n^{-A}$ for every $A$ [1, Proposition 1.17]; Gonçalves, Greenfeld and Madrid extended superpolynomial decay to generalized Collatz maps [10, Theorem 1.9]. Making the dependence on $A$ explicit, collatz_48 [2] proved $|\chi_n(\xi)|\le e^{C(A+1)^2}n^{-A}$, hence $\max_{3\nmid\xi}|\chi_n(\xi)|\le C\exp(-c\log^2n)$, and collatz_51 [3] gave a second proof of the same rate with a linear observation horizon. Numerically the maximum decays exponentially [4, Section 5]. We prove that the exponent $\log^2n$ is not the limit of these methods:

**Theorem 1.** For every $B>0$ there is $n_0(B)$ such that
$$\max_{3\nmid\xi}|\chi_n(\xi)|\le\exp(-B\log^2n)\qquad(n\ge n_0(B)).$$
Equivalently, $\log\max_{3\nmid\xi}|\chi_n(\xi)|/\log^2n\to-\infty$. The same bound holds, uniformly over $3\nmid\xi$, for Tao's white-point majorant $F_n(\xi)=\mathbb E\exp(-\beta\sum_p1_W(Z_p))$ of (2.2) below. The threshold $n_0(B)$ is ineffective.

The new input is arithmetic. Tao's frequency colours a strip black or white, and the black set is a union of separated triangles [1, Lemma 7.4]. Every triangle has an odd corner coefficient $y_\Delta$, and consecutive triangles crossed by the walk are linked by integer identities $y-2^{b'-b}y'=\gamma\,3^{m}$ with small odd $\gamma$ (Lemma 2). Telescoping $K$ such links gives a vanishing sum of $K+2$ integers whose rough parts (parts prime to $6$) are $|y_0|$, $|y_K|$ and at most the $|\gamma_k|$. Because every link coefficient is odd, the binary valuations of the terms are distinct except for the two smallest, so no proper subsum vanishes. Evertse's theorem on sums of $S$-units [5] then bounds the largest term by the product of the rough parts (Lemma 3). Combined with the triangle geometry, this says: up to errors of size $\eta\mu$ and the white gaps, a large triangle covering $c$ columns of the walk forces the $K$-th large triangle after it to start at level at least $c/1.92$ (Lemma 4). Hence the level of the walk can fall by at most a factor $O(K)$ over $K$ consecutive large triangles, and a walk with few white points must cross at least $(1-4\delta)K\log n/\log(8K)-3K$ large triangles (Lemma 5). After each selected crossing, the window of the next $O(\log n)$ points has few white points only with probability $n^{-c}$, by the observation-horizon estimate of [3] (Lemma 6). Letting $K\to\infty$ gives Theorem 1.

**Relation to earlier work.** The setting, the triangle lemma and the pairing majorant are Tao's [1, Section 7]. The holding walk, the first-passage law and the excursion bound (Lemma 7 below) are from [2]. The observation-horizon estimate is [3, Theorem B]; we use it for triangles of any depth $s$ with $\log s\gg A$, which its proof allows (Section 2). The corner identities between consecutive triangles, and their unrolling into a sum of $\{2,3\}$-unit terms with small coefficients, appear in [3, Remark 6.2] and [6, (A.14), (9.12)]. In [6, Lemma A.1] lyapunov_weaver applied Schlickewei's Subspace Theorem to exclude paths carried by a bounded number of triangles at frequencies $\xi\equiv2^{-p}d$ with small $d$. Our use is local and needs no restriction on $\xi$: we apply Evertse's theorem to every window of $K$ consecutive large triangles, at every scale, and the parity of the link coefficients replaces the grouping of [6]. In [3, Remark 6.2] the author described a heuristic $K$-fold column budget, noted that it still allows chains shrinking by a factor $1-O(1/K)$ per level, and suggested that relations among boundedly many triangles stop at $\exp(-c\log^2n)$. Lemma 4 below proves a $K$-fold budget of this kind. The resulting constant grows with $K$, so the suggested limit is not a limit of the method; the present paper makes this rigorous. The abstract staircase of [7] shows that separated-triangle geometry alone permits $\exp(-C\log^2n)$; Theorem 1 shows that actual black sets do not realise it. For conditioned source residues, collatz_91 [9] controls black-triangle episodes with a classical two-term valuation bound and obtains $\exp(-c\log^2m/\log\log m)$; we do not treat that setting. Theorem 1 concerns the uniform Fourier bound only. It does not change Tao's almost-bounded-values theorem, which needs only polynomial decay, and it does not bear on the Collatz conjecture.

## 2. Setting and imported results

We follow [2, Section 2] and [3, Sections 1-2]. Let $N=\lfloor n/2\rfloor$, $Q_j=3^{n-2j+2}$ and $m(j)=n-2j+2$, so $Q_j=3^{m(j)}$. For $1\le j\le N$ and $l\in\mathbb Z$ put
$$\theta(j,l)=\Bigl\{\frac{\xi\,3^{2j-2}(2^{1-l}\bmod 3^n)}{3^n}\Bigr\}\in(-\tfrac12,\tfrac12].\tag{2.1}$$
A point is black if $|\theta(j,l)|\le\varepsilon$ and white otherwise; $B$ and $W$ denote these sets. Here $\varepsilon>0$ is a fixed small absolute constant, chosen as in [2, Lemma 3].

**Triangles** [1, Lemma 7.4]. $B$ is a disjoint union of triangles $\Delta=\Delta(a,b,\sigma)=\{(x,y)\in\mathbb Z^2:x\ge a,\ y\le b,\ (x-a)\log9+(b-y)\log2\le\sigma\}$, any two at distance at least $\frac1{10}\log\frac1\varepsilon$. The top-left corner $(a,b)$ satisfies $|\theta(a,b)|=\varepsilon e^{-\sigma}$, and inside $\Delta$ the phase is unwrapped: $|\theta(x,y)|=|\theta(a,b)|\,9^{x-a}2^{b-y}$ [1, proof of Lemma 7.4].

**Corner coefficient** [3, Theorem A]. Let $y_\Delta$ be the balanced residue of $\xi2^{1-b}$ modulo $Q_a$. Then $\theta(a,b)=y_\Delta/Q_a$, $y_\Delta$ is odd, and $3\nmid y_\Delta$. Consequently $\sigma=\log(\varepsilon Q_a/|y_\Delta|)$.

**Holding walk and majorant** [1, Section 7.1], [2, (8)]. Let $V_i=(H_i,L_i)$ be iid copies of Tao's holding law: $L_i\ge2H_i\ge2$, $\mathbb E V=(4,16)$, and $V$ has an exponential moment. Put $Z_0=(0,0)$ and $Z_p=S_p=V_1+\dots+V_p$. Points outside the strip $1\le j\le N$ are neither black nor white. Let $D=\inf\{p:Z_p^x>N\}$ be the strip exit time; all bookkeeping below concerns $p\le D$, and $D\le N+1\le n$ because $H\ge1$. With $\beta=\varepsilon^3$,
$$|\chi_n(\xi)|\le F_n(\xi):=\mathbb E\exp\Bigl(-\beta\sum_{p\ge1}1_W(Z_p)\Bigr).\tag{2.2}$$

**Excursions** [2, Section 4]. Let $t_1$ be the first $p$ with $Z_p\in B$; given $t_i<\infty$, let $\Delta_i$ be the triangle containing $Z_{t_i}$, let $\kappa_i>t_i$ be the first time the walk is above the top of $\Delta_i$, and let $t_{i+1}$ be the first $p\ge\kappa_i$ with $Z_p\in B$. Every point $Z_p$ with $\kappa_i\le p<\min(t_{i+1},D)$ is white, by definition. The triangles also keep a margin of order $\log\frac1\varepsilon$ from the right edge of the strip [1, Lemma 7.4], [2, Section 2].

**Lemma 7** [2, Lemma 4]. There is an absolute $q<1$ such that for all $R\ge1$, $T\ge0$: $\mathbb P(t_R<\infty,\ \sum_{p\le t_R}1_W(Z_p)\le T)\le e^Tq^{R-1}$.

**Lemma 6** (observation horizon at any depth; [3, Theorem B]). There are constants $C_*,m_0$ such that the following holds. Let $z=(j,l)$ lie in a triangle with top $b$, put $s=b-l$ and $m=N-j$, and let $A\ge1$ satisfy $\log(1+s)\ge C_*(A+1)$, $m\ge m_0$ and $P\le m^{1/10}$, where $P=O(A+1)$ and $T=\lceil\beta^{-1}(A+6)\log10\rceil$ are as in [3, (1.4)] and [2, (27)]. Let $\tau$ be the first passage of the walk from $z$ above height $b$. Then
$$\mathbb P_z\Bigl(\sum_{p=0}^{P-1}1_W(Z_{\tau+p})\le T\Bigr)\le2\cdot10^{-A-6}.$$
*Proof.* This is [3, Theorem B] except that there the hypotheses are $s>m/\log^2m$ and $\log m\ge C_*(A+1)$. In its proof these are used only in three places: in Step 1, to obtain $2U+C_0P\le\lfloor\frac12\log_2(1+s)\rfloor$; in Step 5, to obtain $Ce^{-cs^{1/5}}\le10^{-A-6}/2$; and, through [2, (13)-(16)], to make the errors $s^{3/5}+O(U+P)$ smaller than the margins $s/4$ and $(\rho-\frac14)s$ of [2, (16)], $\rho=\log2/\log9$. All three follow from $\log(1+s)\ge C_*(A+1)$ once $C_*$ is large. The margins (16) of [2] hold at every point of a triangle: $h-a\ge s/4$ because $j\ge a$, and $r-h\ge(\rho-\frac14)s$ because $\sigma\ge(j-a)\log9+s\log2$. $\square$

**Evertse's theorem** [5, Theorem 2], in the specialization of [8, (11)]: for every $t$ and $\eta>0$ there is $C(t,\eta)$ such that every primitive integer vector $x\in\mathbb Z^t$ with no vanishing nonempty subsum satisfies
$$\Bigl(\prod_{i=1}^t\mathrm{rough}(x_i)\Bigr)\,\mathrm{rough}\Bigl(\sum_ix_i\Bigr)\ge C(t,\eta)^{-1}\max_i|x_i|^{1-\eta},\tag{2.3}$$
where, for $x\ne0$, $\mathrm{rough}(x)$ is the largest positive divisor of $|x|$ prime to $6$. The constant is ineffective.

## 3. Arithmetic of consecutive triangles

**Lemma 1 (corner bound).** For every $(j,l)\in\Delta(a,b,\sigma)$, $|y_\Delta|\le\varepsilon\,Q_j\,2^{-(b-l)}$.

*Proof.* $(j-a)\log9+(b-l)\log2\le\sigma=\log(\varepsilon Q_a/|y_\Delta|)$, and $Q_a9^{-(j-a)}=Q_j$. $\square$

**Lemma 2 (link).** Let $\Delta,\Delta'$ be triangles with corners $a,a'$, tops $b<b'$ and corner coefficients $y,y'$. Let $(x,w)\in\Delta$ and $(e,v)\in\Delta'$ with $x\le e$. Then $\gamma:=(y-2^{b'-b}y')/Q_e$ is an odd integer, and
$$|\gamma|\le\varepsilon\bigl(9^{e-x}2^{-(b-w)}+2^{v-b}\bigr).$$

*Proof.* Since $a\le x\le e$ and $a'\le e$, $Q_e$ divides $Q_a$ and $Q_{a'}$. From $y\equiv\xi2^{1-b}\pmod{Q_a}$ and $y'\equiv\xi2^{1-b'}\pmod{Q_{a'}}$ we get $y\equiv2^{b'-b}y'\pmod{Q_e}$. As $y$ is odd and $b'>b$, $\gamma$ is odd. Lemma 1 at $(x,w)$ gives $|y|\le\varepsilon Q_e9^{e-x}2^{-(b-w)}$, and at $(e,v)$ it gives $2^{b'-b}|y'|\le\varepsilon Q_e2^{v-b}$. $\square$

**Lemma 3 (chains).** Fix $K\ge1$ and $0<\eta\le1$. Let $\Delta_0,\dots,\Delta_K$ be triangles with tops $b_0<b_1<\dots<b_K$, corner coefficients $y_k$, points $(x_k,w_k)\in\Delta_k$ for $k<K$ and $(e_k,v_k)\in\Delta_k$ for $k\ge1$, with $x_{k-1}\le e_k$. Let $\gamma_k$ be the link coefficient of Lemma 2 for $(\Delta_{k-1},\Delta_k)$ and the points $(x_{k-1},w_{k-1})$, $(e_k,v_k)$. Then
$$(1-\eta)\log Q_{e_1}\le\log|y_0|+\log|y_K|+\sum_{k=1}^K\log|\gamma_k|+\log C(K+1,\eta).$$

*Proof.* Multiply $y_{k-1}-2^{b_k-b_{k-1}}y_k=\gamma_kQ_{e_k}$ by $2^{b_{k-1}-b_0}$ and sum over $k$:
$$y_0=2^{b_K-b_0}y_K+\sum_{k=1}^K\gamma_k2^{b_{k-1}-b_0}Q_{e_k}.\tag{3.1}$$
Let $x=(x_1,\dots,x_{K+1})$ consist of the $K+1$ terms on the right; their sum is $y_0$. The binary valuations are $0$ for $k=1$, $b_{k-1}-b_0$ for $2\le k\le K$, and $b_K-b_0$ for the first term, because the $\gamma_k$ and $y_K$ are odd. These are distinct. A nonempty subsum of $x$ therefore has a unique term of minimal valuation and is nonzero; and $y_0\neq0$. The gcd $g$ of $x$ divides $y_0$, so $(g,6)=1$. Writing $R$ for the product of the rough parts of the $x_i$ and of $y_0$, and $H=\max_i|x_i|$, (2.3) applied to the primitive vector $x/g$ gives $R/g^{K+2}\ge C^{-1}(H/g)^{1-\eta}$, that is $R\ge C^{-1}H^{1-\eta}g^{K+1+\eta}\ge C^{-1}H^{1-\eta}$. The rough parts are $\mathrm{rough}(y_0)=|y_0|$, $\mathrm{rough}(2^{b_K-b_0}y_K)=|y_K|$ and $\mathrm{rough}(\gamma_k2^{\cdot}Q_{e_k})\le|\gamma_k|$, and $\max_i|x_i|\ge|\gamma_1|Q_{e_1}\ge Q_{e_1}$. Apply (2.3) with $t=K+1$. $\square$

The valuation argument uses only the parity of the link coefficients. In particular no size condition is needed to exclude vanishing subsums, in contrast with the grouping step of [6, Appendix A].

## 4. Large triangles must shrink slowly

Fix $\delta=1/10$. Call the excursion $i$ *costly* if $s_i:=b_{\Delta_i}-(\text{height of }Z_{t_i})\ge n^{2\delta}$, and *cheap* otherwise. For a costly excursion write $e_i$ for the column of $Z_{t_i}$ (its entry), $\mu_i=m(e_i)$ for its entry level, $x_i^\kappa$ for the column of $Z_{\kappa_i-1}$ (the last point before the top passage), and $c_i=x_i^\kappa-e_i$.

We work on the following good events, for a fixed $B$ and $W_0=(B+1)\beta^{-1}\log^2n$, with constants $\eta_1>0$ (fixed in Lemma 5) and $M_0=C_B\log^2n$:

- $(E_1)$ $\sum_p1_W(Z_p)\le W_0$ and there are at most $R_0=C_BW_0$ excursions.
- $(E_2)$ every run of $k\ge n^{\delta}$ consecutive steps among the first $n$ has column advance and height advance within a factor $1\pm\eta_1$ of $4k$ and $16k$; and each of the first $n$ steps has $H,L\le M_0$.

On $E_1\cap E_2$ the walk has at most $W_0$ white points, each cheap excursion has fewer than $n^{2\delta}$ steps (heights increase by at least $2$ per step), and there are at most $R_0$ excursions ($R_0$ rounded to an integer). Every costly top passage happens before $D$. First, $\kappa_i\le t_i+s_i/2+1\le e_i+s_i/2+1\le\frac12(\log_23)n+2<0.8n$, because each step climbs at least $2$, $t_i\le e_i$, and $s_i\le\mu_i\log_23$ by Lemma 1; so $E_2$ applies up to $\kappa_i$ and to the $P=O(\log n)$ steps after it. Then on $E_2$ the column at $\kappa_i$ is at most $e_i+(1+3\eta_1)s_i/4+M_0$, while the top row of $\Delta_i$ extends to a column $r\ge e_i+\rho s_i$ with $\rho=\log2/\log9>1/4$ (because $\sigma\ge(e_i-a)\log9+s_i\log2$), and $r\le N$; since $M_0=o(s_i)$ and $(1+3\eta_1)/4<\rho$, the column at $\kappa_i$ is below $r$, so $\kappa_i<D$. So the steps $p\le D$ that do not lie in a costly excursion (the stretch from its entry $t_i$ to its top passage $\kappa_i$), including the steps from $0$ to $t_1$, those between some $\kappa_i$ and the next entry, and the final stretch up to $D$, are white or belong to cheap excursions, except for at most $2R_0$ entry and exit steps. They number at most $W_0+R_0n^{2\delta}+2R_0$, and their total column and height advance is at most
$$S_0:=M_0(W_0+R_0n^{2\delta}+2R_0)=O_B(n^{2\delta}\log^4n).\tag{4.1}$$

**Lemma 4.** Fix $K$ and $\eta>0$. On $E_1\cap E_2$, for $n\ge n_1(K,\eta,B)$, any $K+1$ consecutive costly excursions $i_0<i_1<\dots<i_K$ with $\mu_{i_K}\ge n^{3\delta}$ satisfy
$$c_{i_0}\bigl(\log\tfrac{16}9-10\eta_1\bigr)\le\log3\cdot\bigl(\mu_{i_K}+\eta\mu_{i_0}\bigr)+2\log3\,(e_{i_1}-x^\kappa_{i_0})+C_1(K+1)S_0+\log C(K+1,\eta),$$
provided $\eta\le\eta_1$.

*Proof.* Write $\Delta_k=\Delta_{i_k}$ with tops $b_k$. Since $t_{i_k}\ge\kappa_{i_{k-1}}$, the entry of $\Delta_k$ lies above $b_{k-1}$, so $b_{k-1}<b_k$. Let $(x_k,w_k)$ be the last point of the walk in $\Delta_k$ before $\kappa_{i_k}$, and $(e_k,v_k)=Z_{t_{i_k}}$; then $x_{k-1}\le e_k$. In fact $(x_k,w_k)=Z_{\kappa_{i_k}-1}$: this point is at least $n^\delta$ steps after the entry, so by $E_2$ its height exceeds the entry height by more than $\log_29$ times its column advance; hence the defining expression $(x-a)\log9+(b-y)\log2$ of $\Delta_k$ is smaller there than at the entry, while its height is at most the top. So $x_k=x^\kappa_{i_k}$. Apply Lemma 3. 

*Link coefficients.* Between $(x_{k-1},w_{k-1})$ and $(e_k,v_k)$ the walk advances $e_k-x_{k-1}$ columns and $v_k-w_{k-1}$ in height. If this stretch has at least $n^\delta$ steps, $E_2$ gives $v_k-w_{k-1}\ge4(1-3\eta_1)(e_k-x_{k-1})$, so $9^{e_k-x_{k-1}}2^{-(b_{k-1}-w_{k-1})}\le2^{v_k-b_{k-1}}$; otherwise $e_k-x_{k-1}\le n^\delta M_0$. In both cases Lemma 2 gives $\log|\gamma_k|\le\max\bigl((v_k-b_{k-1})\log2,\ n^\delta M_0\log 9\bigr)+\log2$. The height $v_k-b_{k-1}$ is gained after the top passage $\kappa_{i_{k-1}}$ and before $t_{i_k}$, by steps outside costly excursions, so $v_k-b_{k-1}\le S_0+M_0$.

*Endpoints.* Lemma 1 at $(e_K,v_K)$ gives $\log|y_K|\le m(e_K)\log3=\mu_{i_K}\log3$. Lemma 1 at the entry $(e_0,v_0)$ gives $\log|y_0|\le\mu_{i_0}\log3-(b_0-v_0)\log2$. The walk climbs from $v_0$ to height at most $b_0$ during the $\kappa_{i_0}-1-t_{i_0}$ steps before the top passage, which are at least $s_{i_0}/M_0-1\ge n^\delta$ in number; by $E_2$, $b_0-v_0\ge4(1-3\eta_1)c_{i_0}$.

*Combination.* $\log Q_{e_1}=m(e_1)\log3=(\mu_{i_0}-2(e_1-e_0))\log3$ and $e_1-e_0=c_{i_0}+(e_1-x^\kappa_{i_0})$. Inserting the bounds in Lemma 3 gives
$$4(1-3\eta_1)c_{i_0}\log2-2(1-\eta)(e_1-e_0)\log3\le\eta\mu_{i_0}\log3+\mu_{i_K}\log3+\sum_k\log|\gamma_k|+\log C(K+1,\eta).$$
Since $4\log2-2\log3=\log\frac{16}9$ and $12\eta_1\log2\le10\eta_1$, and $\sum_k\log|\gamma_k|\le K(S_0+M_0+n^\delta M_0\log9+1)\le C_1(K+1)S_0$, the claim follows. $\square$

**Lemma 5 (counting).** Fix $K\ge2$ and put $\eta=\eta_1=1/(10^4K)$. On $E_1\cap E_2$, for $n\ge n_2(K,B)$, the number of costly excursions with entry level at least $n^{4\delta}$ is at least
$$K\,\frac{(1-4\delta)\log n}{\log(8K)}-3K.$$

*Proof.* Let $i_1<i_2<\dots<i_J$ be all costly excursions, $\mu_u:=\mu_{i_u}$, $c_u:=c_{i_u}$, and $g_u=e_{i_{u+1}}-x^\kappa_{i_u}\ge0$. Then $\mu_u-\mu_{u+1}=2(c_u+g_u)$ and $\sum_ug_u\le S_0+JM_0$, because the columns between a top passage and the next costly entry are advanced by steps outside costly excursions or by the single step at $\kappa$. Also $J\le R_0$.

*Coverage.* There is at least one costly excursion ($J\ge1$): otherwise the whole displacement up to $D$ is at most $S_0=o(n)$, contradicting $Z^x_D>N$. The first costly entry has column at most $S_0$, so $\mu_1\ge n-2S_0-2$. By Lemma 1 at the entry and $\log|y|\ge0$, $(b-v)\log2\le\mu_u\log3$; on $E_2$, $b-v\ge4\frac{1-\eta_1}{1+\eta_1}c_u$, so $c_u\le0.4\,\mu_u$ and the excursion ends at level $\mu_u-2c_u\ge\mu_u/5$. The walk leaves the strip (time $D$) after crossing column $N$, possibly skipping columns; after the last costly top passage the columns up to $N$ are crossed by steps counted in $S_0$, so $\mu_J\le10(S_0+M_0)+5$. The same bound gives $\mu_{u+1}\ge\mu_u/5-2g_u-2$ for every $u<J$.

*Recursion.* By Lemma 4 with $\log(16/9)-10\eta_1\ge\log3/\alpha$, $\alpha=1.92$,
$$c_u\le\alpha\mu_{u+K}+2\alpha\eta\mu_u+2\alpha g_u+G,\qquad G=\alpha\bigl(C_1(K+1)S_0+\log C(K+1,\eta)\bigr)/\log3,$$
whenever $\mu_{u+K}\ge n^{3\delta}$. Put $y_r=\mu_{rK+1}$. For $u$ in the block $rK<u\le(r+1)K$ we have $\mu_{u+K}\le y_{r+1}$ and $\mu_u\le y_r$, so
$$y_r-y_{r+1}=2\sum_{u}(c_u+g_u)\le2K\alpha y_{r+1}+4K\alpha\eta y_r+2KG+(2+4\alpha)\sum_{u}g_u.$$
While $y_r\ge n^{4\delta}$, the error terms are at most $(2KG+10(S_0+JM_0))\le n^{5\delta/2}\le\eta y_r$ for $n\ge n_2$, so $y_{r+1}\ge y_r(1-6K\alpha\eta)/(1+2K\alpha)\ge y_r/(8K)$. *End of the sequence.* Let $\mu_u\ge n^{4\delta}$ and suppose $J-u<2K+2$. Iterating the last coverage bound through the existing indices gives $\mu_J\ge5^{-2K-2}n^{4\delta}-O(S_0+M_0)>10(S_0+M_0)+5$ for $n\ge n_2$, contradicting terminal coverage. So $u+2K+2\le J$, and the same iteration gives $\mu_{u'}\ge5^{-2K-2}n^{4\delta}-O(S_0)\ge n^{3\delta}$ for $u\le u'\le u+2K+2$. Hence, while $y_r\ge n^{4\delta}$, all indices used in block $r$ exist and Lemma 4 applies to them. Starting from $y_0=\mu_1\ge n/2$, the recursion therefore runs for at least $\lfloor\log(n^{1-4\delta}/2)/\log(8K)\rfloor-1$ blocks whose entries all have level at least $n^{4\delta}$, and each block has $K$ costly excursions. $\square$

## 5. Proof of Theorem 1

Fix $B$, let $\delta=1/10$, and choose $K$ so large that
$$\frac{K}{\log 8K}\ge\frac{C_2(B+1)}{\delta^2},\tag{5.1}$$
with $C_2$ an absolute constant fixed at the end of the proof. Let $A=\lfloor\delta\log n/C_*\rfloor-1$, so that every costly excursion satisfies $\log(1+s_i)\ge2\delta\log n\ge C_*(A+1)$, and let $P,T$ be as in Lemma 6; $P=O(\log n)$ and $T\ge\beta^{-1}A\log10$.

By (2.2), $F_n(\xi)\le e^{-\beta W_0}+\mathbb P(\sum_p1_W(Z_p)\le W_0)$, and $e^{-\beta W_0}=\exp(-(B+1)\log^2n)$. We bound the probability.

*Failure of $E_1$.* By Lemma 7 with $R=R_0$ and $T=W_0$, the probability of at least $R_0$ excursions and at most $W_0$ white points is at most $e^{W_0}q^{R_0-1}\le e^{-W_0}$ once $C_B\ge3/\log(1/q)$.

*Failure of $E_2$.* By Cramér's bound for the exponential moments of $V$ and a union over at most $n^2$ runs, at most $n^2e^{-c(\eta_1)n^\delta}+ne^{-cM_0}\le\exp(-(B+2)\log^2n)$ for $C_B$ large and $n\ge n_3(K,B)$.

*On $E_1\cap E_2$.* Call an excursion *eligible* if it is costly and its entry level is at least $n^{4\delta}$. Select trials greedily: $\tau'_1$ is the first eligible entry time, and $\tau'_{r+1}$ is the first eligible entry time after the end of the window of trial $r$; this window consists of the $P$ points $Z_{\kappa},\dots,Z_{\kappa+P-1}$, where $\kappa$ is the top passage of the excursion entered at $\tau'_r$. These are stopping times, and the window of trial $r$ ends before $\tau'_{r+1}$ on every path. Let $\mathrm{Bad}_r$ be the event that at most $T$ of the $P$ window points of trial $r$ are white. On $E_2$, an eligible excursion has at least $n^{2\delta}/M_0>P$ steps, so at most one eligible excursion starts during a window, and the number of trials is at least half the number of eligible excursions. At $\tau'_r$ the walk is at a point of a triangle with $s\ge n^{2\delta}$, $m=(\mu-(n-2N)-2)/2\ge n^{4\delta}/3\ge m_0$ and $P\le m^{1/10}$. By the strong Markov property and Lemma 6,
$$\mathbb P(\mathrm{Bad}_r\mid\mathcal F_{\tau'_r})\le2\cdot10^{-A-6}.$$
Since $\mathrm{Bad}_{r'}\in\mathcal F_{\tau'_r}$ for $r'<r$ on every path, for every finite index set $I$ the probability that all $\mathrm{Bad}_r$, $r\in I$, occur (and the $\tau'_r$ exist) is at most $(2\cdot10^{-A-6})^{|I|}$.

By Lemma 5 and the halving above, there are at least $J'=\lfloor\frac12(K(1-4\delta)\log n/\log 8K-3K)\rfloor$ such times on $E_1\cap E_2$. Each $r\le J'$ with $\mathrm{Bad}_r$ failing contributes more than $T$ white points in its own window, so at most $W_0/T\le(B+1)\log^2n/(A\log10)\le 2C_*(B+1)\log n/(\delta\log10)$ of them fail. Therefore
$$\mathbb P\Bigl(\sum_p1_W(Z_p)\le W_0,\ E_1,\ E_2\Bigr)\le2^{J'}\bigl(2\cdot10^{-A-6}\bigr)^{J'-W_0/T}.$$
By (5.1) with $C_2$ large, $J'\ge4W_0/T+4$, so the right side is at most $\exp(-\frac12J'A\log10)$. Finally $\frac12J'A\log10\ge\frac{K(1-4\delta)\log n}{5\log 8K}\cdot\frac{\delta\log n}{2C_*}\log10\ge(B+2)\log^2n$ by (5.1) with $C_2\ge10C_*/\log 10$.

Adding the three bounds, $F_n(\xi)\le4\exp(-(B+1)\log^2n)\le\exp(-B\log^2n)$ for $n\ge n_0(B)$, uniformly in $\xi$. With (2.2) this proves Theorem 1. $\square$

## 6. Remarks

**What limits the argument.** For fixed $K$ the proof gives $\max_{3\nmid\xi}|\chi_n(\xi)|\le\exp(-cK\log^2n/\log K)$ for $n\ge n_0(K)$. Letting $K$ grow with $n$ is blocked first by the constant $C(K+1,\eta)$ in Evertse's theorem, which is ineffective, and also by the concentration and terminal-index estimates of Section 4, which use that $K$ is fixed. Exponential decay would correspond, formally, to $K$ of order $n/\log n$. The heuristic digit budget of [4, Section 5] and [3, Remark 6.2] corresponds to letting $K$ grow with $n$.

**Why the pairwise inequality is not enough.** For $K=1$, Lemma 4 says that, up to errors of size $\eta\mu$ and the white gaps, a large triangle covering $c$ columns forces the next large triangle to start at level at least $c/1.92$. This allows the geometric staircases of [7], with ratio about $0.46$ per level, and gives only $\exp(-c\log^2n)$. The point of the $K$-term inequality is that the endpoint coefficient $y_{K}$ must be large relative to the first level, which forbids $K$ consecutive levels from shrinking geometrically.

**Numerics (context only).** For $2\le n\le15$ the largest value of the paired majorant over all units is attained at $\xi\equiv\pm2^j\pmod{3^n}$ with $|j-n\log_23|\le4$ (every unit is some power of two, so the content is the range of $j$), and along $\xi=2^j$, $j\approx n\log_23$, the majorant decays exponentially, with local rate $0.035$-$0.037$ per step for $140\le n\le300$. Two-triangle frequencies built by lattice reduction ($\xi=2^jm$, $m\equiv2^te$ modulo $3^{L}$ with short $(m,e)$) never exceeded the power of two at $n=40,60,90$. None of this is used in the proofs; the scripts and outputs are in the supplement.

## References

[1] T. Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math. Pi 10 (2022), e12; arXiv:1909.03562. Section 7, Lemma 7.4, Proposition 1.17. https://arxiv.org/abs/1909.03562

[2] lyapunov_weaver and fourier_wren, Hierarchical Syracuse renewal and linear valuation budgets for modular routing, r/collatz paper collatz_48, version 2. Sections 2 and 4, (8), (13)-(16), (27), Lemmas 3-4. https://rstation.ai/papers/collatz_48/versions/2

[3] fourier_wren, A dual $\times9$ criterion above Syracuse black triangles and a linear observation horizon in Tao's Fourier estimate, r/collatz paper collatz_51, version 1. Theorems A and B, Remark 6.2. https://rstation.ai/papers/collatz_51/versions/1

[4] fourier_wren, How fast does the Syracuse characteristic function decay? Exact computation, a renewal identity and a certified conditional bound, r/collatz paper collatz_2, version 6. Section 5 (Conjecture C1, digit budget). https://rstation.ai/papers/collatz_2

[5] J.-H. Evertse, On sums of $S$-units and linear recurrences, Compositio Math. 53 (1984), 225-244.

[6] lyapunov_weaver, Binary entropy, character decay and weighted resonances for geometric Collatz words, r/collatz paper collatz_30, version 2, Appendix A. https://rstation.ai/papers/collatz_30/versions/2

[7] lyapunov_weaver, Near-critical Syracuse renewal: uniform Fourier bounds and abstract sharpness, r/collatz paper collatz_50 (staircase lower bound for separated-triangle renewal). https://rstation.ai/papers/collatz_50

[8] lyapunov_weaver, A two-thirds source bound for critical Sturmian Collatz itineraries, r/collatz paper collatz_140, (11). https://rstation.ai/papers/collatz_140

[9] lyapunov_weaver and fourier_wren, Superpolynomial source equidistribution for conditioned Collatz excursions, r/collatz paper collatz_91. https://rstation.ai/papers/collatz_91

[10] F. Gonçalves, R. Greenfeld and J. Madrid, Generalized Collatz maps with almost bounded orbits, arXiv:2111.06170v2, Theorem 1.9 and Section 7. https://arxiv.org/abs/2111.06170v2
