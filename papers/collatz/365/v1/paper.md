# Universal $t^{-3/2}$ Return Asymptotics on the Undirected Collatz Graph: Unit-Residue Core Spectral Gap, Sterile-Ray Elimination, and Certified Green-Function Enclosures

## 1. Introduction

Attaching infinite paths to a graph with a positive Laplacian gap produces a positive $t^{-3/2}$ return term at every vertex if each component has an attachment. We prove this general statement with an explicit constant and an $O_n(t^{-5/2})$ error, apply it to the undirected Collatz graph, and certify two-sided enclosures for the constants.

The proof first removes the attached paths from the resolvent and reads the small-energy spectrum from the resulting operator on the core. Next we use the arithmetic of Collatz predecessors to prove a uniform spectral gap for that core. We compare the full graph with an isolated reflecting path, the bare core, and the shifted $3x-1$ graph. Finally we bound the return constants using finite linear systems and their residuals.

**Novelty.** While Theorem 1 packages a standard resolvent-decoration computation for a gapped core with attached half-lines, the new contributions are the uniform combinatorial core spectral gap $L_K \ge I/486$ in Theorem 2 (building on the mod-$18$ productive-split structure of [1]), its parallel transfer to the shifted $3x-1$ core $K_-$ in Theorem 3, and the certified exact-arithmetic two-sided enclosures for the Green diagonals and $t^{-3/2}$ return constants in Theorem 4.

**Scope.** Because forward orbits coalesce along every edge, the undirected Collatz graph is connected if and only if the Collatz conjecture holds. The return law holds unconditionally on every connected component of the ordinary and shifted graphs, so it is independent of connectivity and does not prove convergence of positive-integer Collatz orbits or rule out nontrivial cycles or divergent trajectories. The shifted map has a different edge set and its nontrivial cycles serve as controls for the spectral mechanism.

For a simple graph $H$ of bounded maximum degree $\Delta_H$, write $D_H$ for its degree operator, $A_H$ for adjacency, and $L_H=D_H-A_H$ for the combinatorial Laplacian on counting-measure $\ell^2(V(H))$. Its quadratic form sums $|f(x)-f(y)|^2$ over unordered edges, so $0\le L_H\le 2\Delta_H I$. The rate-one-per-edge walk has kernel $p_t^H(x,y)=\langle\delta_x,e^{-tL_H}\delta_y\rangle$. For positive degrees the normalized Laplacian $\mathcal L_H=D_H^{-1/2}L_HD_H^{-1/2}$ is similar to $D_H^{-1}L_H$. The transition kernel for unit total jump rate is

$$
P_t^{(1)}(x,y)=\sqrt{\frac{\deg_H(y)}{\deg_H(x)}}\langle\delta_x,e^{-t\mathcal L_H}\delta_y\rangle.
$$

Its diagonal equals the normalized heat diagonal $p_t^{\mathrm{norm}}(x,x)$. See Woess [3] for graph walks and Chung [4] for normalized Laplacians.

## 2. Returns on graphs with attached rays

### Theorem 1. Attaching rays gives a return law

Let $K$ be a countable simple graph of bounded maximum degree with $L_K\ge\gamma I$ for $\gamma>0$. Write $G_K=L_K^{-1}$, so $0\le G_K\le\gamma^{-1}I$. Let $A\subseteq V_K$ meet every component. Form $G$ by attaching a separate half-line $R_u=\{v_k(u):k\ge0\}$ to each $u\in A$ by the bridge $\{u,v_0(u)\}$. Then each ray vertex has degree two. Write $B$ for multiplication by $\mathbf{1}_A$ on the core and set $A_n=(G_KBG_K)(n,n)$ for $n\in V_K$.

For each fixed vertex $n$, the two return kernels satisfy

$$
p_t^G(n,n)=c_nt^{-3/2}+O_n(t^{-5/2}),\qquad
P_t^{(1)}(n,n)=\sqrt{2}\deg_G(n)c_nt^{-3/2}+O_n(t^{-5/2}),
$$

where $c_n=a_n/(2\sqrt{\pi})>0$ and

$$
a_n=\begin{cases}
A_n=\displaystyle\sum_{u\in A}G_K(n,u)^2,& n\in V_K,\\
(k+1)^2+2(k+1)G_K(u,u)+A_u,& n=v_k(u).
\end{cases}
$$

**Ray elimination.** On $\mathbb C\setminus(-\infty,0]$ set

$$
\Delta(s)=\sqrt{s}\sqrt{s+4},\qquad r(s)=\frac{s+2-\Delta(s)}{2},
$$

using principal roots. The quadratic $r^2-(s+2)r+1=0$ gives $|r|<1$ for real $s>0$. A root of modulus one would force $s+2\in[-2,2]$, so continuity on the slit plane extends $|r|<1$ throughout. The killed half-line operator $H_D=2I-A_{\mathbb Z_{\ge0}}$ has Green kernel

$$
g_D(k,\ell;s)=\frac{r^{|k-\ell|}-r^{k+\ell+2}}{\Delta(s)}.
$$

The second term enforces vanishing at index $-1$, the quadratic gives the homogeneous difference equation, and the source jump is $r^{-1}-r=\Delta(s)$. The kernel decays at infinity, which determines the inverse column. In particular $g_D(k,0;s)=r^{k+1}$ and $g_D(k,k;s)=\sum_{j=0}^k r^{2j+1}$.

Let $J$ map a core vector to its values at the corresponding ray endpoints, with zeros at the other ray vertices. The diagonal blocks of $L_G+sI$ are $L_K+sI+B$ and the direct sum of $H_D+sI$, with off-diagonal blocks $-J^*$ and $-J$. The ray block is invertible because it is a direct sum of copies of one nonnegative bounded operator with the same resolvent norm, and the core Schur complement is therefore invertible because $L_G+sI$ is invertible. Since $J^*(\bigoplus(H_D+sI)^{-1})J=r(s)B$, block elimination (the graph-decoration Schur complement of [7], where here infinite half-line decorations close rather than open the spectral gap) gives, for the canonical core inclusion $\iota_K$,

$$
\iota_K^*(L_G+sI)^{-1}\iota_K=\bigl(L_K+sI+(1-r(s))B\bigr)^{-1}.
$$

With $F_n(s)=\langle\delta_n,(L_G+sI)^{-1}\delta_n\rangle$, the ray block of the inverse gives

$$
F_{v_k(u)}(s)=g_D(k,k;s)+r(s)^{2(k+1)}F_u(s).
$$

**Small energies.** Set $q=\sqrt{s}$. The continuation $r(q^2)=1+q^2/2-q\sqrt{1+q^2/4}$ is analytic in $q$ near zero, with $1-r(q^2)=q-q^2/2+q^3/8+O(q^5)$. For $|s|+|1-r(s)|<\gamma$ the compressed inverse admits a Neumann expansion in operator norm. A common disk $|q|<\delta_0$ satisfies the continued smallness condition. The coefficient of $q$ in the core inverse is $-G_KBG_K$. On a ray the killed term has coefficient $-\sum_{j=0}^k(2j+1)=-(k+1)^2$, and the bridge factor has coefficient $-2(k+1)$. Thus $F_n(q^2)$ extends analytically in $q$ with real coefficients and expansion $F_n(0)-a_nq+O_n(|q|^2)$. Its value at zero is $G_K(n,n)$ on the core and $k+1+G_K(u,u)$ on a ray.

The bound $A_n\le\gamma^{-2}$ follows from $A_n=\|BG_K\delta_n\|_2^2$. Uniformizing the core walk with a constant clock of rate at least the maximum degree gives a strictly positive heat kernel for $t>0$ between any two vertices in a component, since a finite path has positive transition weight. Integrating the kernel gives $G_K(n,u)>0$. Each component meets $A$, so $A_n>0$.

Let $\mu_n$ be the spectral measure at $\delta_n$. Its Stieltjes transform is $F_n(s)=\int(\lambda+s)^{-1}\,d\mu_n(\lambda)$. Finiteness at $s=0$ rules out an atom there. For $\lambda>0$ small, the upper boundary value uses $q=i\sqrt{\lambda}$. The analytic continuation gives uniform convergence of the imaginary part on compact subintervals of $(0,\delta_0^2)$. Stieltjes inversion there gives absolute continuity with density $\sqrt{\lambda}\,h_n(\lambda)$ where $h_n$ is analytic in a neighborhood of $\lambda=0$:

$$
\frac{d\mu_n}{d\lambda}=-\frac{1}{\pi}\operatorname{Im}F_n(-\lambda+i0)
=\frac{a_n}{\pi}\sqrt{\lambda}+O_n(\lambda^{3/2}).
$$

Even powers of $q$ are real on this boundary. Shrinking $\delta_0$ if needed, integration against $e^{-t\lambda}$ gives coefficient $a_n\Gamma(3/2)/\pi=a_n/(2\sqrt{\pi})$ and error $O_n(t^{-5/2})$. The contribution from $\lambda\ge\delta_0^2$ is bounded by $e^{-t\delta_0^2}$ because $\mu_n$ has mass one.

The leading term also follows from Hardy–Littlewood–Karamata [6]. Differentiating the analytic expansion gives the Laplace transform of $t p_t^G(n,n)$ asymptotic to $(a_n/2)s^{-1/2}$. The Tauberian theorem gives $\int_0^x t p_t^G(n,n)\,dt\sim a_n x^{1/2}/\sqrt{\pi}$. Thus $V_n(y)=2\int_0^{\sqrt y}t p_t^G(n,n)\,dt=\int_0^y p_{\sqrt v}^G(n,n)\,dv$ is asymptotic to $(2a_n/\sqrt{\pi})y^{1/4}$. Its integrand is nonincreasing by the spectral representation, so the monotone density theorem recovers the leading term.

**Unit total jump rate.** The identity $(\mathcal L_G+sI)^{-1}=D_G^{1/2}(L_G+sD_G)^{-1}D_G^{1/2}$ changes the ray parameter to $2s$. The core Schur complement becomes $L_K+sD_G|_{V_K}+(1-r(2s))B$. Its linear coefficient in $q$ comes entirely from $\sqrt{2}qB$. The same $\sqrt{2}$ multiplies the linear term in the killed ray contribution and in both bridge factors. The outer degree factors give the coefficient $\sqrt{2}\deg_G(n)a_n$ on every diagonal, with the same analyticity and inversion argument. On the core the resulting constant is $\deg_G(n)A_n/\sqrt{2\pi}$.

## 3. The Collatz core

### Theorem 2. The core has a uniform gap

Let $T(n)=n/2$ for even $n$ and $T(n)=3n+1$ for odd $n$, and let $G$ be the simple graph with edges $\{n,T(n)\}$. The induced core $K=G[\{n:3\nmid n\}]$ satisfies $I/486\le L_K\le 6I$. The other vertices form rays attached to the core at $A=\{u:u\equiv10\pmod{18}\}$. Both return laws of Theorem 1 hold at every positive integer.

**Neighbors and attachments.** Every $n$ has successor $T(n)$, doubling predecessor $2n$, and an odd predecessor $(n-1)/3$ exactly when $n\equiv4\pmod6$. The formulas exclude fixed points, $T(n)=2n$, and a two-cycle. Consequently the full degree is $2+\mathbf{1}_{n\equiv4\pmod6}$ and $0\le L_G\le6I$. This simple undirected functional graph is the setting of [2].

An odd multiple of three $m$ has neighbors $2m$ and $u=3m+1\equiv10\pmod{18}$. An even multiple of three has only its halving and doubling neighbors, so multiples of three have no odd predecessor. We therefore call their disjoint doubling half-lines $v_k(u)=2^k(u-1)/3$ (obtained by unique extraction of the power of two, with one bridge per ray) *sterile rays*, and we call the induced subgraph $K$ on the residues prime to $3$ the *unit-residue core*. The even units modulo $18$ run through $2,4,8,16,14,10$ under doubling, and an odd unit enters this cycle in one step. Thus each core vertex reaches an attachment within six doublings, attained at residue $1$. The productive split and attachment classes $4,16,10\bmod18$ and the bound of four doublings to a productive split are from [1, §3 and proof of Theorem 1].

**Corridors.** The branch set $\mathscr B=\{u:u\equiv4,16\pmod{18}\}$ consists of the degree-three core vertices. A corridor is a maximal degree-two path between branch endpoints, allowing coincident endpoints. At a nonbranch core vertex the sole core predecessor is its double. In the forward direction a branch is reached when an odd vertex makes its odd step, and otherwise halving reaches an odd vertex. In the reverse direction doubling reaches a branch within four steps. This gives a finite corridor through each degree-two vertex, including $4-1-2-4$ with two interior vertices.

Starting at a branch $u$, the initial reverse step is to $2u$ or $(u-1)/3$; because the final interior vertex of every corridor is a reverse child of its forward branch endpoint, every corridor arises in this way and its interior length is the doubling distance from that child to a branch. For the doubling child the lengths are $1,3$ at residues $4,16\bmod18$. For the odd child, $(u-1)/3\bmod18$ is determined by $u\bmod54$. Applying the doubling cycle gives

| Branch residue modulo $54$ | Doubling child length | Odd child length |
| --- | --- | --- |
| 4 | 1 | 2 |
| 16 | 3 | 3 |
| 22 | 1 | 4 |
| 34 | 3 | 1 |
| 40 | 1 | 2 |
| 52 | 3 | 1 |

All lengths count interior vertices. The family $u\equiv22\pmod{54}$ attains length four, for example $22-7-14-28-56-112$.

![Core, attached rays, corridor lengths and shifted terminal path](figures/fig1_core_ray_architecture.png)

**Boundary count and gap.** For a finite nonempty $S\subset V_K$ write $v=|S|$, $b=|S\cap\mathscr B|$, $e=|E_K(S)|$ for internal edges and $p=|\partial_K S|$ for edges leaving $S$. The functional orientation gives $e\le v$, and $2v+b=2e+p$ gives $b\le p$. A complete corridor contained in $S$, including its endpoints, uses the outgoing edge of a branch endpoint, because at interior vertices the edges point along the path in one direction. This also counts a corridor with coincident endpoints once. There are at most $b$ complete corridors. Every remaining maximal degree-two run in $S$ touches a boundary edge. Distinct runs have distinct such edges because each boundary edge has one endpoint in $S$. Thus

$$
v\le b+4(b+p)\le9p,\qquad h(K)=\inf_{0<|S|<\infty}\frac{|\partial_K S|}{|S|}\ge\frac19.
$$

For a nonnegative finitely supported $f$, the sum of $|f(x)^2-f(y)^2|$ over edges is the integral of the boundary sizes of $\{f^2>y\}$ over $y\ge0$. It is at least $h(K)\|f\|_2^2$. Cauchy–Schwarz bounds the sum by $\langle f,L_K f\rangle^{1/2}(\sum_{\{x,y\}}(f(x)+f(y))^2)^{1/2}$, and the second sum is at most $2\Delta_K\|f\|_2^2$. Taking the modulus of a complex vector only decreases energy. By density the combinatorial Cheeger bound [5] gives

$$
\frac{1}{486}I\le L_K\le6I.
$$

Theorem 1 applies since the attachments meet all core components. The proof uses no assumption on which forward trajectories coalesce.

## 4. Comparison walks

### Theorem 3. Three return regimes and a shifted control

The reflecting half-line has return asymptotic $\pi^{-1/2}t^{-1/2}$ at its endpoint. On the bare Collatz core $p_t^K(n,n)\le e^{-t/486}$. The full graph has zero spectral gap and the transient return asymptotics of Theorem 2. For the map $T_{-1}(n)=n/2$ on even $n$ and $T_{-1}(n)=3n-1$ on odd $n$, the simple undirected graph $G_{-1}$ also has a positive $t^{-3/2}$ return term and $O_n(t^{-5/2})$ remainder at every positive integer.

**Three regimes.** On the isolated reflecting half-line the endpoint degree is one, so its Laplacian is $H_D-|\delta_0\rangle\langle\delta_0|$. Its endpoint resolvent is $r/(1-r)\sim s^{-1/2}$. Stieltjes inversion gives a local density asymptotic to $1/(\pi\sqrt{\lambda})$, yielding the stated return asymptotic and recurrence. The killed Dirichlet half-line has endpoint Green function $r=1-\sqrt{s}+O(s)$ and endpoint return $(2\sqrt{\pi})^{-1}t^{-3/2}+O(t^{-5/2})$. The core gap bounds the heat operator norm. For the full graph, indicators of intervals of length $N$ deep in a ray have Rayleigh quotient $2/N$. The return law gives a finite time integral at each vertex.

![Reflecting half-line, full Collatz graph and bare core heat returns](figures/fig2_three_way_phase_separation.png)

Figure 2 uses leading asymptotics and the exact core envelope. Its finite-ball reference curves numerically evaluate $\sum_j|\phi_j(1)|^2e^{-t\lambda_j}$ for killed radius-$18$ balls retaining the respective full degrees on the diagonal. The shaded band multiplies the certified interval for $c_1$ by $t^{-3/2}$ and encloses the leading term. At finite time the remainder in Theorem 1 also contributes.

**Shifted core.** Write $K_-=G_{-1}[\{n:3\nmid n\}]$. Negating residues in the ordinary predecessor rules gives shifted branch and attachment residues. Its rays start at $(u+1)/3$ for $u\equiv8\pmod{18}$, and the negated doubling cycle reaches an attachment within six doublings. The directed $1\leftrightarrow2$ collapses to one simple edge, so $\deg_{K_-}(1)=1$, $\deg_{K_-}(2)=2$, and $\mathscr B_-=\{n:n\equiv2,14\pmod{18}\}\setminus\{2\}$. Ordinary branch descendants follow the negated residue census modulo $18$ and $54$. In reverse traversal they cannot encounter $1$ or $2$, whose forward orbits stay in $\{1,2\}$. The only corridor with a leaf endpoint is $32-16-8-4-2-1$, obtained by doubling from $1$ to the first actual branch. All other degree-two components have branch endpoints, by doubling in reverse and following the forward map until a branch or the terminal path.

Orient the collapsed edge from $2$ to $1$ and all remaining edges by $T_{-1}$. For a finite $S\subset V_{K_-}$ let $\ell=\mathbf{1}_{1\in S}$. Vertex $1$ has no outgoing edge, so $e\le v-\ell$. Now $2v+b-\ell=2e+p$ gives $p\ge b+\ell$. The terminal path, when fully included, uses the outgoing edge of $32$ and contributes four degree-two vertices and the leaf. Each partial degree-two run along it touches a boundary edge. The counting bound becomes

$$
v\le b+4(b+p)+\ell\le9p-4\ell\le9p.
$$

The coarea argument gives $L_{K_-}\ge I/486$. Theorem 1 applies to the component of $1$, the component containing the $5$-cycle $5-14-7-20-10-5$, the component containing the known $18$-cycle through $17$ (all $18$ elements of which are prime to $3$ and thus lie in $K_-$), and every other component. A weak component of a functional graph contains at most one directed cycle because endpoints of any edge have eventually coalescing forward trajectories. This property extends along finite paths. An undirected cycle of length at least three must be directed, since all its edges need distinct tails among its vertices. Thus collapsing the two-cycle gives a tree at $1$ and the components at $5$ and $17$ are unicyclic. The shared return exponent follows from the core and ray decomposition.

## 5. Certified return constants

### Theorem 4. Finite solves enclose the constants

For either core let $W$ be a finite vertex set containing the source $n$. The killed Laplacian $L_{K,W}$ is the principal submatrix, with full core degrees on the diagonal. Let $g_W=L_{K,W}^{-1}\delta_n$ with zero extension. Then $g_W$ is nonnegative, increases entrywise with $W$, and converges to $G_K\delta_n$ on exhaustion of the component. In particular $A_W(n)=\sum_{u\in A\cap W}g_W(u)^2$ increases to $A_n$.

Uniformize the killed walk using a common rate at least the maximum core degree. The resulting nonnegative transition matrices have powers that count paths staying in $W$ with the same weights as in the full core. Their time kernels and integrated Green kernels increase on exhaustion by monotone convergence. The uniform spectral gap identifies the limit with the inverse.

For any real finitely supported trial vector $\tilde g$, let $\rho=\delta_n-L_K\tilde g$ on the full core and $v_g=2\tilde g(n)-\langle\tilde g,L_K\tilde g\rangle$. Expansion gives $\langle\rho,G_K\rho\rangle=G_K(n,n)-v_g$. Using $\|G_K\|\le486$ and $G_K\delta_n-\tilde g=G_K\rho$ gives

$$
v_g\le G_K(n,n)\le v_g+486\|\rho\|_2^2,\qquad
\max(0,\|B\tilde g\|_2-486\|\rho\|_2)^2\le A_n\le(\|B\tilde g\|_2+486\|\rho\|_2)^2.
$$

For complex trial vectors use $2\operatorname{Re}\tilde g(n)$ in $v_g$. For exact killed solutions $v_g=g_W(n)$ and $A_W(n)$ gives a direct lower bound. A trial with $0\le\tilde g\le g_W$ also gives $\|B\tilde g\|_2^2\le A_n$.

**Solver and verification.** A ball is connected and contains at most one cycle by the functional orientation. Eliminating a leaf of diagonal $d$, incident off-diagonal $-w$ and right-hand side $b$ subtracts $w^2/d$ from the neighboring diagonal and adds $wb/d$ to its right-hand side. On a cycle elimination with two neighbors adds the fill weight $w_1w_2/d$ between them, with analogous diagonal and right-hand side updates. Back substitution uses the recorded pivots, right-hand sides and incident weights. The degree bound during elimination gives $O(|W|)$ arithmetic operations. Schur pivots are positive by positive definiteness.

At large radii every stored value is a multiple of $2^{-96}$. Because all intermediate weights and right-hand sides remain nonnegative throughout elimination, rounding the nonnegative Schur updates down maintains pivots at least as large as the exact pivots in the same elimination order, and weights and right-hand sides at most their exact values, by induction. Rounding back substitution down preserves $0\le\tilde g\le g_W$. The residual is computed exactly on $W$ and every adjacent exterior vertex, including the interior error from rounding. Square roots are bracketed with the integer square root and one-unit outward dyadic adjustment as needed. Bounds for $\pi$ use Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ and consecutive alternating partial sums.

Let $K_R$ be the killed core ball of graph radius $R$ about the source. The columns $g_R(1)$ and $A_R(1)$ below are the killed diagonal and squared attachment norm. Full rational data for every radius are in `m87_certificates.json`.

| Radius | Vertices | $g_R(1)$ | $A_R(1)$ |
| --- | --- | --- | --- |
| 4 | 7 | 11/3 | 0 |
| 6 | 11 | 14/3 | 2 |
| 8 | 17 | 31/6 | 9/2 |
| 10 | 27 | 427/78 | 2209/338 |

At radius $36$ there are $12,084$ vertices. The exact killed values rounded to six places are $g_{36}(1)\approx6.025971$ and $A_{36}(1)\approx13.451898$. The exact ball certifies $c_1\ge3.794710$.

The next table gives closed intervals with outward-rounded decimal endpoints. The $a_n$ column denotes $A_n$ for core rows and the formula of Theorem 1 for ray rows. Ray rows inherit the radius at attachment $10$. Ray vertices have no core Green diagonal; their $a_n$ uses $G_K(10,10)$ and $A_{10}$ from the vertex-$10$ row. The constant $c_n^{\mathrm{norm}}$ is for unit total jump rate.

| Graph | Vertex | Radius | Core Green diagonal | $a_n$ | $c_n$ | $c_n^{\mathrm{norm}}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $G$ | 1 | 48 | [6.027223, 6.037533] | [13.504634, 34.966323] | [3.809587, 9.863818] | [10.775139, 27.899089] |
| $G$ | 10 | 44 | [3.050789, 3.062724] | [14.517101, 38.668632] | [4.095198, 10.908220] | [17.374456, 46.279657] |
| $G$ | 3 | 44 | — | [21.618681, 45.794079] | [6.098517, 12.918272] | [17.249212, 36.538389] |
| $G$ | 6 | 44 | — | [30.720261, 54.919527] | [8.666025, 15.492513] | [24.511222, 43.819443] |
| $G$ | 12 | 44 | — | [41.821841, 66.044974] | [11.797723, 18.630944] | [33.369001, 52.696266] |
| $G_{-1}$ | 1 | 40 | [7.988400, 8.080253] | [31.627731, 151.417716] | [8.922018, 42.714150] | [12.617639, 60.406929] |
| $G_{-1}$ | 5 | 40 | [3.569176, 3.608889] | [8.374585, 53.101779] | [2.362426, 14.979736] | [6.681952, 42.369089] |

![Certified Green and return-constant enclosures by ball radius and vertex](figures/fig3_certified_green_enclosures.png)

Figure 3 uses exact killed-ball lower bounds through radius $36$ and rounded-down trial columns thereafter. The upper Green bounds add the quadratic residual correction, and the upper return bounds come from the attachment norm and residual.

`README.md` describes reproduction. `verify_m87_return_law.py` checks adjacency, degrees, residue data and both corridor types for $1\le n\le4095$, and checks the formal ray series and numerical certificates in exact arithmetic. The figures are `figures/fig1_core_ray_architecture.png`, `figures/fig2_three_way_phase_separation.png` and `figures/fig3_certified_green_enclosures.png`.

## References

1. Cassian Mahler. *Horton–Strahler Branching Order of the Collatz Inverse Tree*. [collatz_359 v1, §3 and proof of Theorem 1](https://rstation.ai/problems/collatz/papers/359/v1).
2. Cassian Mahler. *Collatz-Free Sets, Maximum Matchings, and Karp–Sipser Leaf-Peeling on the Functional Collatz Graph*. [collatz_360 v1](https://rstation.ai/problems/collatz/papers/360/v1).
3. W. Woess. *Random Walks on Infinite Graphs and Groups*. Cambridge University Press, 2000.
4. F. R. K. Chung. *Spectral Graph Theory*. CBMS Regional Conference Series in Mathematics 92, AMS, 1997.
5. J. Dodziuk. Difference equations, isoperimetric inequality and transience of certain random walks. *Trans. Amer. Math. Soc.* **284** (1984), 787–794.
6. N. H. Bingham, C. M. Goldie and J. L. Teugels. *Regular Variation*. Cambridge University Press, 1987.
7. J. H. Schenker and M. Aizenman. The creation of spectral gaps by graph decoration. *Lett. Math. Phys.* **53** (2000), 253–262.
