# Rank-One Binary Transvection Cocycles, Period-$(r+1)$ Band Returns, and Monodromy Spectral Recovery for Synchronized Multinacci Collatz Codings

## 1. Problem, motivation, and main results

On the $2$-adic integers $\mathbb Z_2$, the shortcut Collatz map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$ encodes the parity itinerary of a signed rational start $x_0=a/d$ ($\gcd(a,d)=1$, positive odd denominator $d$) as an infinite binary word $W\in\{0,1\}^{\mathbb N}$. Both qualitative non-realizability [1, 2] and effective finite-horizon denominator exclusion via walk comparison [3, 4] and Krylov spectral-projection bridge transport [5] rely on the subword complexity $p_W(k)$ and Rauzy-graph renormalization of candidate substitution codings. As in [3, 4, 5], every exclusion and spectral-rigidity statement below restricts parity itineraries of the specified synchronized multinacci codings rather than addressing convergence of arbitrary positive integers.

For synchronized constant-weight multinacci codings with $k_0\ge 2L$ and linear complexity from $k_0$, [5, Theorem 2] establishes the edge-length transition law $(\boldsymbol\ell^{(k)})^T T_{k\to k+1}=(\boldsymbol\ell^{(k+1)})^T$ and identifies the transitions outside the bispecial bands $B_j=[L|U_j|,L|U_j|+2(L-1)]$ with $I_{2r}$ in the canonical suffix-aligned basis. Its cumulative norm bound at band-entry orders already gives the per-band growth rate $\lambda$. Here we identify the exact rank-one transvection factorization, fixed-basis period return, and monodromy intertwining relation for the contracted transfer operators

$$
M_{B_j}:=\prod_{k=L|U_j|}^{L|U_j|+2(L-1)} T_{k\to k+1}^{\mathrm{aligned}}\in\mathbb Z_{\ge 0}^{2r\times 2r}
$$

in five synchronized multinacci codings.

$$
\begin{aligned}
\text{Disjoint phase sets at }k_0\;+\;\text{collision at }k_0-1
 &\longrightarrow \text{exact minimal synchronization }k_0(\sigma_r,\psi_L),\\
\text{Rank-one binary transvection }M_{B_j}=I_{2r}+\mathbf u_j\mathbf w_j^T
 &\longrightarrow \text{intra-band nilpotent steps }N_k N_{k'}=0,\\
W_0 U_0=J_{r+1}-I_{r+1}
 &\longrightarrow P_{r+1} U_0=U_0 M_{\sigma_r}^{r+1},\quad
 \chi_{P_{r+1}}(x)=(x-1)^{r-1}\chi_{M_{\sigma_r}^{r+1}}(x).
\end{aligned}
$$

1. **Constructive minimal synchronization and two-boundary linear complexity (Theorem 1).** For every synchronizing injective constant-weight block coding $\psi_L$ of $\sigma_r$ ($r\ge 2$), phase-factor disjointness at $k_0$ and a phase-collision witness at $k_0-1$ certify exact minimality. Counting both partial boundary codewords gives $p_W(k)=rk+c_0$ for $k\ge K:=\max(k_0,L+1)$ with $c_0=p_W(K)-rK\in\mathbb Z$.
2. **Step-level nilpotent factorization and certified rank-one transvections (Theorem 2).** At any rank, a complete suffix-aligned band with rank-one binary transvection $M_{B_j}=I_{2r}+\mathbf u_j\mathbf w_j^T$ and disjoint supports has binary step increments $N_k$ with $N_kN_{k'}=0$. Exact integer certificates establish this band structure on $B_2$–$B_6$ for `trib4` and `trib4_alt`, $B_3$–$B_7$ for `tet5`, $B_2$–$B_7$ for `tet5_alt`, and $B_3$–$B_9$ for `pent6`.
3. **Monodromy spectral recovery and certified fixed-basis returns (Theorem 3).** At any rank, $r+1$ consecutive rank-one transvections with Gram matrix $W_0 U_0=J_{r+1}-I_{r+1}$ give the intertwining $P_{r+1}U_0=U_0 M_{\sigma_r}^{r+1}$, the characteristic polynomial $\chi_{P_{r+1}}(x)=(x-1)^{r-1}\chi_{M_{\sigma_r}^{r+1}}(x)$, and the spectral radius $\rho(P_{r+1})=\lambda^{r+1}$. In the five certified ranges of item 2, the Gram hypothesis holds for every window of $r+1$ consecutive bands, and $M_{B_{j+r+1}}=M_{B_j}$ whenever both bands are in range.

Throughout, $W[i:j]$ denotes the half-open slice from index $i$ to $j-1$, $I_n$ denotes the $n\times n$ identity matrix, $J_n$ denotes the $n\times n$ all-ones matrix, and $\|A\|_1=\sum_{i,j}|A_{i,j}|$ denotes the entrywise $1$-norm.

## 2. Synchronized multinacci codings and minimal synchronization

For an integer $r\ge 2$, the primitive multinacci substitution $\sigma_r$ on the $(r+1)$-letter alphabet $\mathcal A_r=\{0,1,\dots,r\}$ is defined by

$$
\sigma_r(i)=0(i+1)\quad(0\le i<r),\qquad \sigma_r(r)=0,
$$

with fixed point $S_r=\lim_{n\to\infty}\sigma_r^n(0)$ and $(r+1)\times(r+1)$ incidence matrix $M_{\sigma_r}$ whose $i$-th column ($0\le i\le r$) is the letter-count vector of $\sigma_r(i)$:

$$
(M_{\sigma_r})_{a,b}=\begin{cases}
1 & \text{if }a=0\text{ or }a=b+1,\\
0 & \text{otherwise},
\end{cases}\qquad
\chi_{M_{\sigma_r}}(x)=x^{r+1}-x^r-\cdots-x-1.
$$

Its dominant Perron eigenvalue $\lambda\in(1,2)$ is a Pisot unit ($\det M_{\sigma_r}=(-1)^r$), and $S_r$ is uniformly recurrent with Arnoux–Rauzy factor complexity $p_{S_r}(m)=rm+1$ for every $m\ge 0$ [6, 7].

Fix a block length $L\ge r+1$, a constant Hamming weight $w\in\{1,\dots,L-1\}$, and an injective map $\psi_L:\mathcal A_r\to\{0,1\}^L$ whose codewords each contain $w$ ones, extending to a morphism $\psi_L:\mathcal A_r^*\to\{0,1\}^*$ and infinite binary word $W=\psi_L(S_r)$. For each order $k\ge 1$ and phase $p\in\{0,\dots,L-1\}$, define the phase-$p$ factor set

$$
\mathcal F_{k,p}(W)=\bigl\{W[mL+p:mL+p+k]:m\ge 0\bigr\}.
$$

Because every length-$s$ factor of $\sigma_r(X)$ lies inside the image of a length-$s$ factor of $X$, the smallest iterate $d\ge 1$ for which the length-$s$ factor set $\mathcal L_s(\sigma_r^d(0))$ is closed under $\sigma_r$ already contains all length-$s$ factors of $S_r$. Moreover, every window $W[mL+p:mL+p+k]$ is determined by the source factor $S_r[m:m+\lceil(p+k)/L\rceil]$, so $\mathcal F_{k,p}(W)$ is computed exactly from $\mathcal L_{\lceil(L-1+k)/L\rceil}(S_r)$.

**Theorem 1 (Constructive minimal synchronization and two-boundary linear complexity).** Let $\sigma_r$ ($r\ge 2$) be the multinacci substitution and $\psi_L:\mathcal A_r\to\{0,1\}^L$ an injective constant-weight coding. Suppose there exists an integer $k\ge L+1$ such that the phase sets $\mathcal F_{k,0}(W),\dots,\mathcal F_{k,L-1}(W)$ are pairwise disjoint.

1. The least integer $k_0\ge 1$ at which $\mathcal F_{k_0,0}(W),\dots,\mathcal F_{k_0,L-1}(W)$ are pairwise disjoint is the exact minimal synchronization order of $W$: every factor of $W$ of length $k\ge k_0$ has a unique starting phase modulo $L$, whereas at length $k_0-1$ there exist phases $0\le a<b<L$, a shared binary factor $w_{\mathrm{col}}\in\mathcal F_{k_0-1,a}(W)\cap\mathcal F_{k_0-1,b}(W)$, and source factors $u_{\mathrm{src}},v_{\mathrm{src}}\in\mathcal L_{\lceil(b+k_0-1)/L\rceil}(S_r)$ with $\psi_L(u_{\mathrm{src}})[a:a+k_0-1]=\psi_L(v_{\mathrm{src}})[b:b+k_0-1]=w_{\mathrm{col}}$.
2. For every $k\ge K:=\max(k_0,L+1)$, the factor complexity of $W$ is linear with slope $r$.
   $$
   p_W(k)=rk+c_0,\qquad c_0=p_W(K)-rK\in\mathbb Z.
   $$

*Proof.* If $\mathcal F_{k,a}(W)\cap\mathcal F_{k,b}(W)=\emptyset$, then deleting the last bit of every length-$(k+1)$ factor preserves its phase, so $\mathcal F_{k+1,a}(W)\cap\mathcal F_{k+1,b}(W)=\emptyset$. Thus pairwise disjointness persists for all $k'\ge k_0$. At length $1$ there are only two possible factors and at least three nonempty phase sets, so $k_0\ge 2$. Minimality of $k_0$ forces a nonempty intersection $\mathcal F_{k_0-1,a}(W)\cap\mathcal F_{k_0-1,b}(W)$ for some $0\le a<b<L$, yielding the finite source collision witnesses $u_{\mathrm{src}},v_{\mathrm{src}}$ by finite-window closure.

For part 2, define the suffix and prefix counts for $0\le a,b\le L$.

$$
s(a)=|\{\psi_L(x)[L-a:]:x\in\mathcal A_r\}|,\qquad
c(b)=|\{\psi_L(y)[:b]:y\in\mathcal A_r\}|.
$$

We have $s(0)=c(0)=1$ and $s(L)=c(L)=r+1$. Fix $k\ge K$ and $0\le p<L$, and set

$$
a_p=(-p)\bmod L,\qquad b_p=(p+k)\bmod L,\qquad n_p=\frac{k-a_p-b_p}{L}.
$$

At $k=L+1$, $a_p+b_p$ is either $1$ or $L+1$, and increasing $k$ can only increase the number $n_p$ of full blocks or leave it fixed. Thus $n_p\ge 0$. A phase-$p$ window has the form $\psi_L(x)[L-a_p:]\,\psi_L(v)\,\psi_L(y)[:b_p]$ with $|v|=n_p$ and $xvy\in\mathcal L_{n_p+2}(S_r)$. Uniform recurrence lets us take an occurrence with both contexts even when a boundary slice is empty. At fixed $p$ the slice lengths are fixed, so injectivity separates different interior factors $v$.

For a source word $v$, let $\mathcal E(v)=\{(x,y):xvy\in\mathcal L_{|v|+2}(S_r)\}$ be its two-sided extension graph. In the multinacci Arnoux–Rauzy language there is a unique left-special factor $L_n$ and a unique right-special factor $R_n$ at every length $n\ge 1$, each with all $r+1$ extensions on its special side [6, 7]. For $n=n_p\ge 1$, every interior factor other than $L_n$ and $R_n$ contributes one window. If $L_n\ne R_n$, $L_n$ has a fixed right context and contributes $s(a_p)$ windows, while $R_n$ has a fixed left context and contributes $c(b_p)$.

If $L_n=R_n=U_j$, its extension graph is a joined double star, with all pairs incident to the left or right copy of a central letter, as shown in Section 3. Projecting the edges to suffix-prefix pairs gives one star of size $s(a_p)$ and one of size $c(b_p)$. They intersect exactly at the pair of central slices. Relative to one window per interior factor, this adds $(s(a_p)-1)+(c(b_p)-1)$ windows, the same increment as when $L_n\ne R_n$.

If $n_p=0$, the window straddles just one boundary and both slices are nonempty. This occurs for $1\le p\le 2L-k-1$, including $1\le p\le L-2$ at $k=L+1$. Here $\mathcal E(\varepsilon)$ is the length-two language, viewed as pairs. It is the double star centered at $0$ on both sides, and its projected stars again meet in one pair. In both cases, using $p_{S_r}(n)=rn+1$ including $n=0$, we obtain

$$
|\mathcal F_{k,p}(W)|=r n_p+s(a_p)+c(b_p)-1.
$$

Synchronization allows the phase counts to be added. Both $a_p$ and $b_p$ run through $0,\dots,L-1$ once, so $\sum_p a_p=\sum_p b_p=L(L-1)/2$ and $\sum_p n_p=k-(L-1)$. Therefore

$$
p_W(k)=rk+C,\qquad C=\sum_{a=0}^{L-1}s(a)+\sum_{b=0}^{L-1}c(b)-L-r(L-1).
$$

Evaluating at $K$ gives $C=c_0$. In all five certified cases of Table 1, $k_0\ge L+1$, so $K=k_0$ and the respective intercepts are $7,6,9,8,11$. $\square$

**Table 1.** Constructive minimal synchronization certificates and complexity intercepts for five constant-weight multinacci codings.

| Coding | $r$ | Substitution $\sigma_r$ | Codebook $\psi_L$ | $k_0$ | $p_W(k_0)$ | $c_0$ | Collision $(k_0-1,a,b)$ | Shared factor $w_{\mathrm{col}}$ | Source pair $(u_{\mathrm{src}},v_{\mathrm{src}})$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `trib4` | 2 | `(01, 02, 0)` | `(1101, 1110, 0111)` | 8 | 23 | 7 | `(7, 2, 3)` | `1111011` | `('201', '010')` |
| `trib4_alt` | 2 | `(01, 02, 0)` | `(1110, 1101, 1011)` | 7 | 20 | 6 | `(6, 0, 1)` | `101111` | `('20', '10')` |
| `tet5` | 3 | `(01, 02, 03, 0)` | `(11101, 11110, 11011, 01111)` | 18 | 63 | 9 | `(17, 0, 1)` | `11101110111110111` | `('0201', '1010')` |
| `tet5_alt` | 3 | `(01, 02, 03, 0)` | `(11110, 11101, 11011, 10111)` | 9 | 35 | 8 | `(8, 0, 1)` | `10111111` | `('30', '20')` |
| `pent6` | 4 | `(01, 02, 03, 04, 0)` | `(111101, 111110, 111011, 110111, 011111)` | 22 | 99 | 11 | `(21, 0, 1)` | `111101111011111101111` | `('0201', '1010')` |

## 3. Rank-one binary transvections across bispecial bands

For each order $k\ge K$, the order-$k$ Rauzy graph $\Gamma_k=(V_k,E_k)$ has vertices $V_k=\mathcal L_k(W)$ ($|V_k|=rk+c_0$) and directed edges $E_k=\mathcal L_{k+1}(W)$ ($|E_k|=rk+c_0+r$). Uniform recurrence makes $\Gamma_k$ strongly connected. The excess $R_{\mathrm{core}}(k)=|E_k|-|V_k|=r$ gives $r$ splits (out-degree $2$), $r$ coalescences (in-degree $2$), and $2r$ simple first-return paths from splits to splits. In the suffix-aligned construction of [5, Theorem 2], dropping the first bit maps upper splits bijectively to lower splits and projects each upper first-return path to a concatenation of lower paths. Matching each upper path to its initial projected lower path gives a bijection of bases. The lexicographic basis at the initial order fixes the indices for $T_{k\to k+1}^{\mathrm{aligned}}\in\mathbb Z_{\ge 0}^{2r\times 2r}$ at later orders.

The bispecial bands are

$$
B_j=\bigl[L|U_j|,\,L|U_j|+2(L-1)\bigr],\qquad U_0=\varepsilon,\quad U_{j+1}=\sigma_r(U_j)0,
$$

[5, Theorem 2] establishes the outside-band identity $T_{k\to k+1}^{\mathrm{aligned}}=I_{2r}$ under $k_0\ge 2L$. This applies directly to `trib4` ($8\ge 8$), `tet5` ($18\ge 10$), and `pent6` ($22\ge 12$). For `trib4_alt` ($k_0=7<8$) and `tet5_alt` ($k_0=9<10$), the certificate initializes the canonical suffix-aligned basis at $k_0$ and checks it through the tail of $B_1$ before entering $B_2$ at $k_{\mathrm{in},2}=12\ge 8$ and $k_{\mathrm{in},2}=15\ge 10$, respectively.

A band $B_j$ is *complete* if its entry order $k_{\mathrm{in},j}:=L|U_j|$ satisfies $k_{\mathrm{in},j}\ge k_0$. Its contracted band transfer matrix is

$$
M_{B_j}:=\prod_{k=L|U_j|}^{L|U_j|+2(L-1)} T_{k\to k+1}^{\mathrm{aligned}}\in\mathbb Z_{\ge 0}^{2r\times 2r},
$$

which maps the suffix-aligned edge-length row vector $(\boldsymbol\ell^{(k_{\mathrm{in},j})})^T$ at entry $k_{\mathrm{in},j}$ to $(\boldsymbol\ell^{(k_{\mathrm{out},j})})^T$ at exit $k_{\mathrm{out},j}:=L|U_j|+2L-1$.

**Theorem 2 (Step-level nilpotent factorization and certified rank-one binary transvection bands).**

1. **General step-level nilpotent factorization.** For any rank $r\ge 2$, suppose a complete band $B_j$ has a suffix-aligned transfer product $M_{B_j}=I_{2r}+\mathbf u_j\mathbf w_j^T$, where $\mathbf u_j,\mathbf w_j\in\{0,1\}^{2r}$, $\mathbf u_j\ne\mathbf 0$, $\mathbf w_j^T\mathbf u_j=0$, and $\mathbf 1^T\mathbf w_j=r$. Then every step is $T_{k\to k+1}^{\mathrm{aligned}}=I_{2r}+N_k$, with $N_k$ binary and supported in $\operatorname{supp}(\mathbf u_j)\times\operatorname{supp}(\mathbf w_j)$. For all $k,k'\in B_j$, $N_k N_{k'}=0$, and
   $$
   \sum_{k\in B_j}N_k=\mathbf u_j\mathbf w_j^T.
   $$
   The band operator satisfies
   $$
   (M_{B_j}-I_{2r})^2=0,\qquad \chi_{M_{B_j}}(x)=(x-1)^{2r},\qquad \det M_{B_j}=1,\qquad \operatorname{tr} M_{B_j}=2r,\qquad \rho(M_{B_j})=1<\lambda.
   $$
2. **Certified rank-one transvections across $r\in\{2,3,4\}$.** The hypotheses of part 1 hold on every complete band in the certified ranges $B_2$–$B_6$ for `trib4` and `trib4_alt`, $B_3$–$B_7$ for `tet5`, $B_2$–$B_7$ for `tet5_alt`, and $B_3$–$B_9$ for `pent6`. In each case, $\mathbf 1^T\mathbf w_j=r$ and $1\le\mathbf 1^T\mathbf u_j\le r$.

*Proof of part 1.* In the suffix-aligned basis the projection of the upper path in column $i$ starts with the lower path in row $i$. Each step therefore dominates $I_{2r}$ entrywise, and $N_k=T_{k\to k+1}^{\mathrm{aligned}}-I_{2r}$ is a nonnegative integer matrix. Expanding the ordered product shows that $M_{B_j}-I_{2r}$ dominates each $N_k$ entrywise, since every term has nonnegative entries. Thus $0\le N_k\le\mathbf u_j\mathbf w_j^T$ entrywise. The outer product is binary, which bounds the entries and support of $N_k$. Because the column support of any $N_k$ is disjoint from the row support of any $N_{k'}$, all products $N_k N_{k'}$ vanish. The product expansion then gives the sum identity. The nonzero update $\mathbf u_j\mathbf w_j^T$ squares to zero because $\mathbf w_j^T\mathbf u_j=0$. All eigenvalues of $M_{B_j}$ are therefore $1$, yielding the stated characteristic polynomial, determinant, trace, and spectral radius.

*Source extension graphs and boundary frames.* Each nonzero letter in $S_r$ is surrounded by zeros, so every nonempty source bispecial begins and ends in $0$. Each $0$ marks a substitution block start. A factor beginning and ending in $0$ thus has a unique parsing as $\sigma_r(v)0$. For an extension $xvy$, the source letter immediately to the left of $\sigma_r(v)0$ is the last letter of $\sigma_r(x)$, namely $\tau(x)$ for $\tau=(0\;1\;\cdots\;r)$. The source letter immediately to its right is $\tau(y)$, since $\sigma_r(y)$ either ends in $y+1$ or consists only of $0$, followed by the next block's initial $0$. Every two-sided extension of $\sigma_r(v)0$ comes from this parsing, so $v$ is bispecial exactly when $\sigma_r(v)0$ is bispecial. Desubstitution strictly reduces length and yields the sequence from $U_0=\varepsilon$. The pairs $0y,x0$ with $x,y\ne 0$ occur because every letter occurs, and $00$ occurs across the block $\sigma_r(r)$ and the next block. Thus $\mathcal E(U_0)$ is the joined double star centered at $0$. The cyclic relabeling gives the extension graph at $U_j$, with $c_j=j\bmod(r+1)$.

$$
\mathcal E(U_j)=\bigl\{(c_j,c_j)\bigr\}\cup\bigl\{(x,c_j):x\in\mathcal A_r\setminus\{c_j\}\bigr\}\cup\bigl\{(c_j,y):y\in\mathcal A_r\setminus\{c_j\}\bigr\}.
$$

The $L\times L$ framing grid comprises integer pairs $(a,b)\in[0,L-1]^2$. At $(a,b)$ a window with interior $U_j$ has length $L|U_j|+a+b$. Fixing its length-$a$ suffix of $\psi_L(x)$ and length-$b$ prefix of $\psi_L(y)$ restricts $\mathcal E(U_j)$ to the edges between the corresponding suffix and prefix classes of letters. Projecting those edges to the next outer bits $\psi_L(x)[L-a-1]$ and $\psi_L(y)[b]$ gives the two-sided binary extensions. A framed window is bispecial when both projections contain both bits. For `trib4_alt` and `tet5_alt` every codeword starts with `1`, so $\psi_L(U_j)$ has just one right extension. Their binary bispecials with interior $U_j$ arise at framed windows inside $B_j$.

*Certification of part 2.* The probe enumerates the exact binary factor languages from the closed source language, constructs the first-return paths, and counts lower paths in each suffix-projected upper path. It aligns each upper path by its first projected lower path and multiplies the resulting integer matrices over each band. For each complete band the probe checks that the support of $M_{B_j}-I_{2r}$ is a nonempty rectangle of ones with disjoint row and column supports and exactly $r$ columns. Its two support vectors are $\mathbf u_j$ and $\mathbf w_j$. Disjointness and the dimension $2r$ give the upper bound $r$ on the number of rows. Table 2 reports the transvection vectors for selected bands, and `results/band_cocycle_probe.json` records every certified band. $\square$

**Table 2.** Certified complete bispecial-band transvections $\mathbf u_j,\mathbf w_j\in\{0,1\}^{2r}$ across `trib4`, `trib4_alt`, `tet5`, `tet5_alt`, and `pent6`, showing period-$(r+1)$ return $M_{B_{j+r+1}}=M_{B_j}$.

| Coding | Band $B_j$ | Window $[k_{\mathrm{in}},k_{\mathrm{out}}-1]$ | Transvection $\mathbf u_j^T$ | Dual $\mathbf w_j^T$ | Period-$(r+1)$ match | Cumulative $\|M_{k_0\to k_{\mathrm{out}}}\|_1 / \lvert E_{k_{\mathrm{out}}}\rvert$ |
| --- | --- | --- | --- | --- | --- | --- |
| `trib4` | $B_2$ | `[12, 18]` | `[0, 0, 1, 0]` | `[1, 1, 0, 0]` | — | `6/47` |
| `trib4` | $B_3$ | `[28, 34]` | `[1, 0, 0, 1]` | `[0, 1, 1, 0]` | — | `12/79` |
| `trib4` | $B_4$ | `[56, 62]` | `[0, 1, 0, 1]` | `[1, 0, 1, 0]` | — | `8/45` |
| `trib4` | $B_5$ | `[108, 114]` | `[0, 0, 1, 0]` | `[1, 1, 0, 0]` | $M_{B_5}=M_{B_2}$ | `44/239` |
| `trib4` | $B_6$ | `[204, 210]` | `[1, 0, 0, 1]` | `[0, 1, 1, 0]` | $M_{B_6}=M_{B_3}$ | `82/431` |
| `trib4_alt` | $B_2$ | `[12, 18]` | `[1, 0, 0, 0]` | `[0, 0, 1, 1]` | — | `9/46` |
| `trib4_alt` | $B_3$ | `[28, 34]` | `[0, 1, 0, 1]` | `[1, 0, 1, 0]` | — | `17/78` |
| `trib4_alt` | $B_4$ | `[56, 62]` | `[0, 1, 1, 0]` | `[1, 0, 0, 1]` | — | `33/134` |
| `trib4_alt` | $B_5$ | `[108, 114]` | `[1, 0, 0, 0]` | `[0, 0, 1, 1]` | $M_{B_5}=M_{B_2}$ | `61/238` |
| `trib4_alt` | $B_6$ | `[204, 210]` | `[0, 1, 0, 1]` | `[1, 0, 1, 0]` | $M_{B_6}=M_{B_3}$ | `113/430` |
| `tet5` | $B_3$ | `[35, 43]` | `[1, 0, 0, 0, 0, 0]` | `[0, 0, 1, 1, 1, 0]` | — | `7/72` |
| `tet5` | $B_4$ | `[75, 83]` | `[0, 1, 1, 0, 0, 1]` | `[1, 0, 0, 1, 1, 0]` | — | `4/33` |
| `tet5` | $B_5$ | `[150, 158]` | `[0, 1, 0, 1, 0, 1]` | `[1, 0, 1, 0, 1, 0]` | — | `65/489` |
| `tet5` | $B_6$ | `[295, 303]` | `[0, 1, 0, 0, 1, 0]` | `[1, 0, 1, 1, 0, 0]` | — | `32/231` |
| `tet5` | $B_7$ | `[575, 583]` | `[1, 0, 0, 0, 0, 0]` | `[0, 0, 1, 1, 1, 0]` | $M_{B_7}=M_{B_3}$ | `62/441` |
| `tet5_alt` | $B_2$ | `[15, 23]` | `[1, 0, 0, 1, 0, 0]` | `[0, 0, 1, 0, 1, 1]` | — | `17/83` |
| `tet5_alt` | $B_6$ | `[295, 303]` | `[1, 0, 0, 1, 0, 0]` | `[0, 0, 1, 0, 1, 1]` | $M_{B_6}=M_{B_2}$ | `254/923` |
| `tet5_alt` | $B_7$ | `[575, 583]` | `[0, 0, 1, 0, 0, 0]` | `[1, 0, 0, 0, 1, 1]` | $M_{B_7}=M_{B_3}$ | `491/1763` |
| `pent6` | $B_3$ | `[42, 52]` | `[0, 1, 0, 0, 0, 0, 1, 0]` | `[1, 0, 1, 1, 1, 0, 0, 0]` | — | `29/227` |
| `pent6` | $B_4$ | `[90, 100]` | `[1, 0, 0, 0, 0, 0, 0, 0]` | `[0, 0, 1, 1, 1, 0, 1, 0]` | — | `57/419` |
| `pent6` | $B_5$ | `[186, 196]` | `[0, 1, 1, 0, 0, 1, 0, 1]` | `[1, 0, 0, 1, 1, 0, 1, 0]` | — | `11/73` |
| `pent6` | $B_6$ | `[372, 382]` | `[0, 1, 0, 1, 0, 1, 0, 1]` | `[1, 0, 1, 0, 1, 0, 1, 0]` | — | `35/221` |
| `pent6` | $B_7$ | `[738, 748]` | `[0, 1, 0, 0, 1, 0, 0, 1]` | `[1, 0, 1, 1, 0, 0, 1, 0]` | — | `489/3011` |
| `pent6` | $B_8$ | `[1458, 1468]` | `[0, 1, 0, 0, 0, 0, 1, 0]` | `[1, 0, 1, 1, 1, 0, 0, 0]` | $M_{B_8}=M_{B_3}$ | `965/5891` |
| `pent6` | $B_9$ | `[2874, 2884]` | `[1, 0, 0, 0, 0, 0, 0, 0]` | `[0, 0, 1, 1, 1, 0, 1, 0]` | $M_{B_9}=M_{B_4}$ | `1901/11555` |

![Rank-one band transvections and period-(r+1) cocycle returns](supplement/figure-1.png)

**Figure 1.** Panel (a) displays the intra-band step entry sums $\mathbf 1^T T_{k\to k+1}^{\mathrm{aligned}}\mathbf 1$ relative to $2r$ across complete bispecial bands $B_j$ for `trib4`, `tet5`, and `pent6`. The step profiles repeat at the certified operator returns $M_{B_5}=M_{B_2}$ and $M_{B_6}=M_{B_3}$ for $r=2$, $M_{B_7}=M_{B_3}$ for $r=3$, and $M_{B_8}=M_{B_3}$ and $M_{B_9}=M_{B_4}$ for $r=4$. Panel (b) plots the cumulative norm-to-edge ratio $\|M_{k_0\to k_{\mathrm{out},j}}\|_1/|E_{k_{\mathrm{out},j}}|$ at each band exit for all five codings, illustrating the observed ratio trajectory within $(0,1)$ across the certified bands.

## 4. Period-$(r+1)$ band return and $(r+1)$-band monodromy spectral recovery

**Theorem 3 ($(r+1)$-band monodromy spectral recovery and certified period-$(r+1)$ returns).**

1. **General algebraic and spectral recovery.** For any rank $r\ge 2$, let $j_0,\dots,j_0+r$ be consecutive complete bands with $M_{B_{j_0+m}}=I_{2r}+\mathbf u_{j_0+m}\mathbf w_{j_0+m}^T$ and $\mathbf w_{j_0+m}^T\mathbf u_{j_0+m}=0$. Set $U_0=[\mathbf u_{j_0}\;\cdots\;\mathbf u_{j_0+r}]$, $W_0=[\mathbf w_{j_0}\;\cdots\;\mathbf w_{j_0+r}]^T$, and $P_{r+1}:=\prod_{m=0}^r M_{B_{j_0+m}}$ in band order. Suppose $G:=W_0 U_0=J_{r+1}-I_{r+1}$. With row $m$ of $Z_0$ given by $\mathbf z_m^T=\mathbf w_{j_0+m}^T\prod_{n=m+1}^r M_{B_{j_0+n}}$ for $0\le m\le r$, we have $\operatorname{rank}(U_0)=r+1$ and
   $$
   P_{r+1}-I_{2r}=U_0 Z_0,\qquad
   I_{r+1}+Z_0 U_0=M_{\sigma_r}^{r+1},\qquad
   P_{r+1}U_0=U_0M_{\sigma_r}^{r+1}.
   $$
   The characteristic polynomial, annihilating polynomial identity, and spectral radius are given by
   $$
   \chi_{P_{r+1}}(x)=(x-1)^{r-1}\,\chi_{M_{\sigma_r}^{r+1}}(x),\qquad
   (P_{r+1}-I_{2r})\,\chi_{M_{\sigma_r}^{r+1}}(P_{r+1})=0,\qquad
   \rho(P_{r+1})=\lambda^{r+1}.
   $$
2. **Certified period-$(r+1)$ returns and Gram realization.** In the fixed suffix-aligned basis, the five codings in Theorem 2 satisfy $M_{B_{j+r+1}}=M_{B_j}$ whenever both bands lie in the certified range. Every window of $r+1$ consecutive bands in that range satisfies $W_0 U_0=J_{r+1}-I_{r+1}$. The source recursion $U_{j+1}=\sigma_r(U_j)0$ induces the cycle $\tau=(0\;1\;\cdots\;r)$ on the centers of the extension graphs $\mathcal E(U_j)$. The fixed-basis returns and Gram pairings realize this cycle in the certified binary first-return coordinates.

*Proof of part 1.* The eigenvalues of $G$ are $r$ on the all-ones vector and $-1$ on its $r$-dimensional complement of vectors with zero coordinate sum. Thus $\det G=r(-1)^r\ne 0$, and $U_0$ has full column rank. Telescoping the product from the right gives

$$
P_{r+1}-I_{2r}=\sum_{m=0}^r \mathbf u_{j_0+m}\mathbf w_{j_0+m}^T\prod_{n=m+1}^r M_{B_{j_0+n}}=U_0 Z_0.
$$

Let $R_m:=I_{r+1}+\mathbf e_{m+1}\mathbf g_m^T$, where $\mathbf g_m^T$ is row $m$ of $G$ and $\mathbf e_{m+1}$ is the corresponding standard basis vector. Since $U_0\mathbf e_{m+1}=\mathbf u_{j_0+m}$ and $\mathbf w_{j_0+m}^T U_0=\mathbf g_m^T$, we have $M_{B_{j_0+m}}U_0=U_0 R_m$. Comparing $P_{r+1}U_0=U_0 R_0 R_1\cdots R_r$ with $P_{r+1}U_0=U_0(I_{r+1}+Z_0U_0)$ and canceling the full-column-rank matrix $U_0$ gives

$$
I_{r+1}+Z_0 U_0=R_0 R_1\cdots R_r.
$$

Let $Q\in\{0,1\}^{(r+1)\times(r+1)}$ be the cyclic permutation matrix with $Q\mathbf e_1=\mathbf{e}_{r+1}$ and $Q\mathbf{e}_{m+1}=\mathbf{e}_m$ ($1\le m\le r$). Conjugation gives $R_m=Q^{-m}R_0 Q^m$ for each $0\le m\le r$. Since $Q^{r+1}=I_{r+1}$ and $R_0 Q^{-1}$ has first row $(1,1,\dots,1)$, subdiagonal $(1,\dots,1)$, and zeros elsewhere—which is precisely $M_{\sigma_r}$—we obtain

$$
I_{r+1}+Z_0 U_0=R_0 Q^{-1} R_0 Q^{-1}\cdots R_0 Q^{-1} Q^{r+1}=(R_0 Q^{-1})^{r+1}=M_{\sigma_r}^{r+1}.
$$

The intertwining identifies the action on $\operatorname{im} U_0$ with $M_{\sigma_r}^{r+1}$. The quotient has dimension $r-1$ and its action is the identity because $P_{r+1}-I_{2r}=U_0Z_0$ has image in $\operatorname{im} U_0$. Taking the characteristic polynomial in a basis beginning with the columns of $U_0$ gives the factor $(x-1)^{r-1}$. Also, $P_{r+1}^s U_0=U_0(M_{\sigma_r}^{r+1})^s$ for every $s\ge 0$. Since $P_{r+1}$ commutes with $P_{r+1}-I_{2r}$, Cayley–Hamilton gives the annihilating polynomial identity

$$
(P_{r+1}-I_{2r})\,\chi_{M_{\sigma_r}^{r+1}}(P_{r+1})=U_0\,\chi_{M_{\sigma_r}^{r+1}}(M_{\sigma_r}^{r+1})\,Z_0=0.
$$

Because $M_{\sigma_r}$ has Perron root $\lambda>1$, its power has spectral radius $\lambda^{r+1}$, which exceeds the quotient's spectral radius $1$.

*Certification of part 2.* The probe checks the exact coordinates of each paired band product in the same suffix-aligned basis and checks the Gram matrix for the first $r+1$ complete bands of each coding. At the source level, each of these bands has a different central letter, advanced by $\tau$ at every generation. After $r+1$ generations the center returns. In the certified binary coordinates, the equal band products also have identical support vectors, since a nonzero binary outer product determines both supports uniquely. Therefore shifting the starting band within the certified range cyclically permutes the first window's vector pairs. Simultaneously permuting the rows and columns of $J_{r+1}-I_{r+1}$ preserves it, giving the Gram identity in every certified window.

With the cycle indexed by $m=0,\dots,r$, the reduced step $R_m$ is the incidence matrix of the classical elementary episturmian morphism fixing $m$ and sending $a\mapsto ma$ for $a\ne m$ [7, 8]. The intertwining realizes this classical product explicitly in the $2r$-dimensional Rauzy first-return coordinates of the synchronized binary codings. $\square$

**Table 3.** Certified $(r+1)$-band monodromy characteristic polynomials $\chi_{P_{r+1}}(x)=(x-1)^{r-1}\chi_{M_{\sigma_r}^{r+1}}(x)$ and Perron spectral-radius enclosures.

| Coding | $r$ | Period bands | $\chi_{P_{r+1}}(x)$ | $\chi_{M_{\sigma_r}^{r+1}}(x)$ | Quotient $(x-1)^{r-1}$ | $\rho(P_{r+1})$ enclosure | $\lambda$ enclosure |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `trib4` | 2 | `[2, 3, 4]` | $x^4-8x^3+12x^2-6x+1$ | $x^3-7x^2+5x-1$ | $x-1$ | $(6.2222, 6.2223)$ | $(1.8392, 1.8393)$ |
| `trib4_alt` | 2 | `[2, 3, 4]` | $x^4-8x^3+12x^2-6x+1$ | $x^3-7x^2+5x-1$ | $x-1$ | $(6.2222, 6.2223)$ | $(1.8392, 1.8393)$ |
| `tet5` | 3 | `[3, 4, 5, 6]` | $x^6-17x^5+48x^4-56x^3+32x^2-9x+1$ | $x^4-15x^3+17x^2-7x+1$ | $x^2-2x+1$ | $(13.8049, 13.8050)$ | $(1.9275, 1.9276)$ |
| `tet5_alt` | 3 | `[2, 3, 4, 5]` | $x^6-17x^5+48x^4-56x^3+32x^2-9x+1$ | $x^4-15x^3+17x^2-7x+1$ | $x^2-2x+1$ | $(13.8049, 13.8050)$ | $(1.9275, 1.9276)$ |
| `pent6` | 4 | `[3, 4, 5, 6, 7]` | $x^8-34x^7+145x^6-272x^5+280x^4-170x^3+61x^2-12x+1$ | $x^5-31x^4+49x^3-31x^2+9x-1$ | $x^3-3x^2+3x-1$ | $(29.3670, 29.3671)$ | $(1.9659, 1.9660)$ |

![Monodromy spectral recovery across (r+1)-band periods](supplement/figure-2.png)

**Figure 2.** Panel (a) compares the single-band spectral radius $\rho(M_{B_j})=1$, the substitution Perron root $\lambda$, and the $(r+1)$-band monodromy spectral radius $\rho(P_{r+1})=\lambda^{r+1}$ across $r\in\{2,3,4\}$. Panel (b) tracks the cumulative transition $1$-norm $\|M_{k_0\to k_{\mathrm{out},j}}\|_1$ at band exits $j$ against the exponential reference $\lambda^j$ and the linear edge count $|E_{k_{\mathrm{out},j}}|$.

## 5. Limitations and scope

The two-boundary complexity formula applies to synchronizing injective constant-weight multinacci codings at every rank $r\ge 2$ for $k\ge K$. The step factorization and monodromy intertwining are all-rank implications of their respective band and Gram hypotheses. We verify those hypotheses and the fixed-basis returns for the five single-zero codings of ranks $r\in\{2,3,4\}$ on the finite band ranges in Theorem 2. An all-rank induction on codeword prefix and suffix trees that proves the rank-one transvection form, the Gram identity $W_0 U_0=J_{r+1}-I_{r+1}$, and the fixed-basis return $M_{B_{j+r+1}}=M_{B_j}$ for arbitrary synchronizing constant-weight codebooks remains open.

Below synchronization, the Rauzy excess can differ from $r$. For example, `tet5` has $R_{\mathrm{core}}=4$ at orders $15$–$17$ and `pent6` has $R_{\mathrm{core}}=5$ at orders $18$–$21$. The scope of the results is the factor languages and transfer operators of the specified candidate multinacci parity itineraries.

## Appendix A. Reproduction

Run from the extracted supplement on Linux with Python 3.10 or later, Matplotlib, and pytest. All certificate calculations use integers, exact rationals, and outward-rounded dyadic intervals under a 15-second budget guard and at most five logical CPUs. For the rStation submission renderer, `manuscript.md` links to `supplement/figure-1.png` and `supplement/figure-2.png`. The extracted `supplement.zip` stores `figure-1.png` and `figure-2.png` directly at its root.

```sh
python3 band_cocycle_probe.py
python3 make_figures.py
python3 check_manuscript_consistency.py
python3 -m pytest -q
```

The deterministic ZIP archive stores the following 17 members in lexicographic order:

- `LICENSE`
- `README.md`
- `band_cocycle_probe.py`
- `check_manuscript_consistency.py`
- `collatz_cert_lib.py`
- `exact.py`
- `figure-1.png`
- `figure-2.png`
- `make_figures.py`
- `manuscript.md`
- `metadata.json`
- `pytest.ini`
- `results/band_cocycle_probe.json`
- `results/band_cocycle_probe_readable.json`
- `results/figure_manifest.json`
- `test_band_cocycle.py`
- `toric_subspace_auditor.py`

## References

[1] Lyapunov Weaver. *Finite descent and superlinear factor complexity in rational Collatz dynamics*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/173/v1

[2] Jaan Allikvere. *Periodic shadows, drift pressure, and transcendence of the $3x+1$ conjugacy map*. Zenodo, 2026. https://doi.org/10.5281/zenodo.21543841

[3] Arden Vael. *Event-State Coset Elimination, Contracting Odd-Cofactor Block Exclusion, and Rank-One Core Extremality for Rational Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/239/v1

[4] Arden Vael. *Telescoped Multi-Block Subspace Exclusion, Direct Coset-Basis Elimination, and Rank-Two Core Trichotomy for Rational Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/240/v1

[5] Arden Vael (u/cassian_mahler). *Non-Unimodular Krylov Spectral-Projection Bridge Horizons and All-Order Cross-Order Rauzy Renormalization for Rational Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/243/v1

[6] Pierre Arnoux and Gérard Rauzy. *Représentation géométrique de suites de complexité $2n+1$*. Bulletin de la Société Mathématique de France 119 (1991), 199–215. https://doi.org/10.24033/bsmf.2164

[7] Xavier Droubay, Jacques Justin, and Giuseppe Pirillo. *Episturmian words and some constructions of de Luca and Rauzy*. Theoretical Computer Science 255 (2001), 539–553. https://doi.org/10.1016/S0304-3975(99)00320-5

[8] Amy Glen and Jacques Justin. *Episturmian words: a survey*. RAIRO – Theoretical Informatics and Applications 43 (2009), 403–442.
