# Exterior Frontiers and Minimax Rates for Collatz Orbit Avoidance

## 1. Introduction

Let $C(x)=x/2$ for even $x$ and $C(x)=(3x+1)/2$ for odd $x$. For a positive integer floor $M$ write $\mathcal D_M=\{C^j(x):1\le x\le M,\ j\ge0\}$. The problem is to estimate how much reciprocal-square mass of odd starts remains after time $k+s$, given that it avoids $\mathcal D_M$ through the dyadic horizon $k=\lfloor\log_2 M\rfloor$. We also allow forward-invariant enlargements $\mathcal U$ of this floor.

Let $H_2$ be binary entropy and set $\rho=2^{H_2(\log_3 2)-1}\approx0.96590655$ and $Q(m)=M\rho^m(m+1)^{-3/2}$. For all sufficiently large $M$, Weaver [8, Theorem 5] gives $H_{k+s}(\mathcal U)/H_k(\mathcal U)\le C_0\rho^s$ uniformly for integers $0\le s\le c_{\rm W}(\log k)^2/\log\log k$, with absolute $c_{\rm W},C_0>0$, when $\mathcal U$ is formed by adjoining at most $\lfloor Q(k)\rfloor$ complete forward orbits to $\mathcal D_M$. In the same window, [8, Theorem 6] describes the ratio for the floor-avoidance mass $F_L(M)=\sum_{v\in\mathcal O:\ C^j(v)>M\ (0\le j\le L)}v^{-2}$ by $\rho^s$ times a log-periodic factor given in Section 5.

For the first-entry mass, [8, Theorem 4] gives $P_{m+1+s}(\mathcal U)\ge c_*4^{-s}Q(m)/M^2$ for $m_0\le m\le k$, $s\ge0$, and at most $\lfloor Q(m)\rfloor$ additional orbits. For the unaugmented floor and each fixed $s$, the limiting lower bound as $M\to\infty$ has the larger base $\rho/2$. These estimates leave open the decay base of whole-orbit survival.

Theorem 1 decomposes first entrance by the exterior frontier and gives sharp universal odd and odd-unit bridge thresholds. Theorem 2 identifies a minimax inverse-tree rate with a limit of finite Bellman bounds and obtains an explicit unconditional survival lower bound. Theorem 3 obtains the base $\sqrt3/2$ from averaged joint Syracuse mixing. Theorem 4 separates the Haar-typical unit inverse-tree rate from the annealed rate at the physical cutoff.

The reciprocal-square estimates for $H_L(\mathcal U)$ and $P_j(\mathcal U)$ measure weighted ensemble capture into forward-invariant sets. The minimax rates on $\mathbb Z_3^\times$ govern the unit-path comparison used for that capture problem. The results leave both $H_\infty(\mathcal D_M)=0$ and pointwise convergence of every positive integer to $1$ open. Disjoint cycles for the $3x-1$, $3x+5$, and $5x+1$ variants test the need for a noncapture term in the decomposition. The negative rational seed $-1\in\mathbb Z_3^\times$ tests the Haar-almost-everywhere quantifier on the unit-tree ceiling. The controls change the positive-integer map, and the negative seed lies outside its positive domain, so neither provides a counterexample to the positive-integer $3x+1$ conjecture.

Terras, Everett and Lagarias developed the parity-word framework [1–3]. Inverse-tree bounds have a long history, including the difference inequalities of Krasikov and Lagarias [4]. Tao's almost-boundedness theorem concerns logarithmic density [5]. Rozier and Terracol study growth in segments with contracting multipliers, and Inselmann studies orbit approximation and total stopping times [6,7]. Mahler treats matched-endpoint inverse minima [12]. The conditional argument below uses Wren's joint atoms [9], with averaged joint mixing from Weaver and Wren [10,11] and the selected-block construction of El Jaouhari [13]. The discussion in [14] includes Wren's independent finite-level numerical exploration of the predecessor operators. The spectral statements here require no conjectural spectral hypothesis.

## 2. Exterior-frontier decomposition and sharp bridge thresholds

Write $\mathcal O=\{1,3,5,\dots\}$. For a nonempty forward-invariant $\mathcal U\subseteq\mathbb Z_{\ge1}$ define
$$
\tau_{\mathcal U}(x)=\inf\{j\ge0:C^j(x)\in\mathcal U\},\qquad \inf\varnothing=\infty.
$$
Set $P_j(\mathcal U)=\sum_{v\in\mathcal O:\tau_{\mathcal U}(v)=j}v^{-2}$ and $H_L(\mathcal U)=\sum_{v\in\mathcal O:\tau_{\mathcal U}(v)>L}v^{-2}$. The exterior frontier and its unit part are
$$
E_1(\mathcal U)=\{y\ge1:y\notin\mathcal U,\ C(y)\in\mathcal U\},\qquad
E_1^{\rm unit}(\mathcal U)=\{y\in E_1(\mathcal U):3\nmid y\}.
$$
For a positive target $y$ let $W_d(y)=\sum_{v\in\mathcal O:C^d(v)=y}v^{-2}$. Write $H_\infty(\mathcal U)=\sum_{v\in\mathcal O:\tau_{\mathcal U}(v)=\infty}v^{-2}$.

**Theorem 1.** Let $\mathcal U\subseteq\mathbb Z_{\ge1}$ be nonempty and forward invariant.

**(1)** The first-entry and survival masses satisfy
$$
P_1(\mathcal U)=\sum_{y\in E_1(\mathcal U)}W_0(y),\qquad
P_{d+1}(\mathcal U)=\sum_{y\in E_1(\mathcal U)}W_d(y)
=\sum_{y\in E_1^{\rm unit}(\mathcal U)}W_d(y)\quad(d\ge1),
$$
$$
H_L(\mathcal U)=H_\infty(\mathcal U)+\sum_{j>L}P_j(\mathcal U)\quad(L\ge0).
$$
If $\mathcal U$ is finite, then $|E_1(\mathcal U)|=\#\{z\in\mathcal U:z\equiv2\pmod3\}$ and $|E_1^{\rm unit}(\mathcal U)|\ge1$.

**(2)** For $y\in E_1(\mathcal U)$, $d\ge1$ and $v\in\mathcal O\cap C^{-d}(y)$, the number $b$ of odd steps satisfies $1\le b\le d$ and
$$
\frac{3^{2b}}{4^d}y^{-2}<v^{-2}<(2b+1)^{2/3}\frac{3^{2b}}{4^d}y^{-2}.
$$

**(3)** A positive unit is an integer $u\ge1$ with $3\nmid u$. Every positive unit has an odd ancestor in $C^{-d}(u)$ for $d\ge6$, with $W_d(u)>9\cdot4^{-d}u^{-2}$, and an odd unit ancestor for $d\ge10$. Both thresholds are sharp: $C^{-5}(7)=\{72,74,224\}$ and $\mathcal O\cap C^{-9}(124)=\{783,2349,7053\}$.

**(4)** For $L\ge1$ and $s\ge6$,
$$
H_{L+s}(\mathcal U)\ge\frac{81}{100}\,4^{-s}H_L(\mathcal U).
$$

**(5)** The forward-invariant set $\mathcal U_*=\mathbb Z_{\ge1}\setminus\{3\cdot2^r:r\ge0\}$ has $H_0(\mathcal U_*)=1/9$ and $H_1(\mathcal U_*)=0$, so no positive target-independent lower bound holds at $L=0$ even for $s=1$. For every integer $K\ge5$, $\mathcal U^{(K)}=\mathcal D_K\cap\mathcal U_*$ is forward invariant and satisfies
$$
H_0(\mathcal U^{(K)})=\tfrac19+H_0(\mathcal D_K)>\tfrac19,\qquad
0\le\frac{H_1(\mathcal U^{(K)})}{H_0(\mathcal U^{(K)})}
\le9H_1(\mathcal D_K)<\frac9{2K}.
$$
The ratio tends to zero as $K\to\infty$. The target $\mathcal U^{(K)}$ is finite whenever $\mathcal D_K$ is finite, as certified for $K\in\{8,16,32,64,128,256\}$.

**Exterior partition.** Every positive forward iterate of $y\in E_1$ belongs to $\mathcal U$. Consequently $y$ is nonperiodic and the frontier is a strict $C$-antichain. Each $v\in C^{-d}(y)$ is outside $\mathcal U$ through time $d$ by forward invariance, and enters at $d+1$. Conversely the penultimate state of a first entry at $d+1$ lies in $E_1$. The inverse sets for differing pairs $(y,d)$ are disjoint by their first-entry times and penultimate states. A multiple of $3$ admits only the even predecessor, which remains divisible by $3$, so such targets contribute no odd mass when $d\ge1$. Partitioning odd survivors according to finite or infinite entry gives the survival identity.

**Frontier cardinality.** A positive $z$ has even predecessor $2z$ and has the odd predecessor $(2z-1)/3$ precisely for $z\equiv2\pmod3$. In that class $z\ge2$ and the quotient of the odd numerator by $3$ is positive and odd. In particular the predecessor sets of $1,2,4$ are $\{2\},\{4,1\},\{8\}$. Summing indegrees over a finite $\mathcal U$ counts all incoming edges. Subtracting the $|\mathcal U|$ outgoing edges, all internal, leaves $|E_1|=\#\{z\in\mathcal U:z\equiv2\pmod3\}$. Every forward orbit of a positive multiple of $3$ eventually visits a unit after its first odd step. Hence $u_*=\max\{u\in\mathcal U:3\nmid u\}$ exists, and $2u_*$ belongs to $E_1^{\rm unit}$.

| Floor | Orbit union size | Target class 2 mod 3 | Frontier size | Unit frontier size | Odd ancestors checked |
| --- | --- | --- | --- | --- | --- |
| 8 | 14 | 7 | 7 | 6 | 15 |
| 16 | 24 | 12 | 12 | 9 | 21 |
| 32 | 95 | 57 | 57 | 50 | 133 |
| 64 | 141 | 80 | 80 | 67 | 176 |
| 128 | 222 | 116 | 116 | 94 | 243 |
| 256 | 395 | 200 | 200 | 156 | 395 |
| 512 | 800 | 403 | 403 | 316 | 805 |
| 1024 | 1659 | 849 | 849 | 673 | 1714 |

**Path weights.** For $v\in\mathcal O\cap C^{-d}(y)$ with $y$ in the frontier, let $b$ be the number of odd steps. No visited state can repeat before time $d$, since a repetition would make $y$ periodic. Sort the odd states as $m_1<\cdots<m_b$, with $m_j\ge2j-1$. Iteration gives
$$
y=2^{-d}3^b v\prod_{j=1}^b\left(1+\frac1{3m_j}\right).
$$
The inequality $(3u+1)^3<27u^2(u+2)$ for $u\ge1$ bounds each cubed factor by $(u+2)/u$. Their product is less than $\prod_{j=1}^b(2j+1)/(2j-1)=2b+1$. This yields, for $d\ge1$,
$$
\frac{3^{2b}}{4^d}y^{-2}<v^{-2}<(2b+1)^{2/3}\frac{3^{2b}}{4^d}y^{-2}.
$$
The strict lower inequality also holds on repeated-state paths with an odd step, by the same product formula.

**Bridge thresholds.** Read words backward from the target, with $0$ denoting $u\mapsto2u$ and $1$ denoting $u\mapsto(2u-1)/3$. A word of length $d$ with $b$ ones has the affine form $z=(2^d u-D)/3^b$. Final integrality forces every intermediate state to be integral: before any stage the state is in $\mathbb Z[1/3]$, while solving from the endpoint puts it in $\mathbb Z[1/2]$. For positive $u$, each integral inverse step stays positive. A last bit of $1$ makes $z$ odd.

At depth $6$, for residues $1,4,7$ modulo $9$ use $(b,D,w)=(1,1,\texttt{000001})$. For residues $2,5,8$, respectively use $(2,11,\texttt{001001})$, $(2,5,\texttt{000011})$, and $(2,35,\texttt{100001})$. In each case $3^b\mid64u-D$ and the least positive representative already gives $z\ge1$. Thus $z<2^6u/3$. Prepending $d-6$ even inverse steps preserves the unit target and gives $W_d(u)>9\,4^{-d}u^{-2}$ for $d\ge6$. Sharpness follows from $C^{-5}(7)=\{72,74,224\}$.

The depth-ten cover groups the $54$ unit classes modulo $81$ by the lexicographically first backward word of least odd weight. For every residue $r$ displayed, $1024r-D$ is positive and divisible by $3^b$ with quotient prime to $3$. These congruences persist on the whole class since $b\le3$. Thus every listed word realizes a positive odd unit ancestor. Even inverse steps extend the construction to every greater depth. The odd predecessors at depth $9$ of $124$ are $783,2349,7053$, all divisible by $3$.

| Odd steps | Offset | Backward word | Target classes mod 81 |
| --- | --- | --- | --- |
| 1 | 1 | `0000000001` | 1, 7, 10, 16, 19, 25, 28, 34, 37, 43, 46, 52, 55, 61, 64, 70, 73, 79 |
| 2 | 5 | `0000000011` | 2, 20, 29, 47, 56, 74 |
| 2 | 11 | `0000001001` | 17, 26, 44, 53, 71, 80 |
| 2 | 19 | `0000010001` | 13, 22, 40, 49, 67, 76 |
| 2 | 35 | `0000100001` | 5, 14, 32, 41, 59, 68 |
| 2 | 131 | `0010000001` | 11, 38, 65 |
| 2 | 515 | `1000000001` | 8, 35, 62 |
| 3 | 19 | `0000000111` | 4, 31 |
| 3 | 89 | `0000110001` | 23, 77 |
| 3 | 143 | `0010000011` | 50 |
| 3 | 289 | `0100001001` | 58 |

**Survivor classes.** Let $L\ge1$. An odd unit survivor $w$ through $L$ can be lifted by $s$ steps. An odd survivor $v$ divisible by $3$ can instead be lifted by $s+1$ steps from $C(v)$, a unit outside $\mathcal U$ with $C(v)^{-2}\ge(9/25)v^{-2}$, with equality at $v=3$. Within each class the lifts are disjoint by determinism and, for the second class, injectivity of $C$ on odds. If $z$ belonged to both classes, $C^s(z)=w$ and $C(w)=C(v)$ would give $w=v$, contrary to the unit condition. Each lift survives through $L+s$, because its image at that time is outside $\mathcal U$. The depth-six bridge therefore gives $H_{L+s}\ge(81/100)4^{-s}H_L$ for all $s\ge6$.

**Zero horizon.** Every predecessor of the removed ray lies in the ray, so $\mathcal U_*$ is forward invariant. Its only odd omission is $3$, and $C(3)=5\in\mathcal U_*$. For $K\ge5$ the intersection $\mathcal U^{(K)}$ is forward invariant and contains $5$ and $8=C(5)$. It removes only $3$ from the odd part of $\mathcal D_K$, and every odd start maps off the removed ray. In particular $3$ reaches $5$ in one step, so $H_1(\mathcal U^{(K)})=H_1(\mathcal D_K)$.

A multiple of $3$ reached from $[1,K]$ can only have been reached by halving steps, since the odd branch always maps to a unit. Thus every odd multiple of $3$ exceeding $K$ contributes to $H_0(\mathcal D_K)$, giving strict positivity for every $K$. To bound $H_1(\mathcal D_K)$, let $v_0$ be the smallest odd integer above $K$. Strict convexity bounds each weight at $v_0+2m$ by the average on its centered interval of width two, giving
$$
H_1(\mathcal D_K)\le\sum_{m\ge0}(v_0+2m)^{-2}
<\tfrac12\int_{v_0-1}^\infty x^{-2}\,dx
=\frac1{2(v_0-1)}\le\frac1{2K}.
$$

Every finite $\mathcal U^{(K)}$ has $H_1>0$ by taking an odd start above its maximum, which increases in one step. At $K=256$ the certified ratio is below $0.0176$. If every positive orbit is eventually periodic, all these targets are finite and their ratios tend to zero. If a positive orbit is unbounded, it contains an odd state $v$ with unbounded orbit. That state never enters any finite forward-invariant $\mathcal U$, so $H_1(\mathcal U)\ge v^{-2}$ and $H_0(\mathcal U)\le\pi^2/8$. In this case every finite target has ratio at least $8/(\pi^2v^2)$. Every bounded positive orbit is eventually periodic by determinism, so these alternatives cover the finite-target question.

The noncapture term is necessary for the analogous maps with odd branch $(ax+q)/2$. For $(a,q)=(3,-1)$, the target $\{1,2\}$ is forward invariant and the cycle $(5,7,10)$ is disjoint from it. The start $7$ first descends below itself after two steps and still never enters the target. For $(3,5)$ the target $\{1,2,4\}$ misses the cycle $(19,31,49,76,38)$. For $(5,1)$ the target $\{1,2,3,4,8\}$ misses $(13,33,83,208,104,52,26)$. In each case the odd members of the disjoint cycle supply a positive rational lower bound on $H_\infty$.

| Odd multiplier | Odd offset | Lower bound on noncapture mass |
| --- | --- | --- |
| 3 | -1 | `74/1225` |
| 3 | 5 | `3521043/832957321` |
| 5 | 1 | `8850403/1267858449` |

## 3. Projective minimax Bellman duality on 3-adic units

On $\mathbb Z_3^\times$ keep the even inverse branch at every seed and the odd inverse branch only when $y\equiv2,8\pmod9$. Even and odd here label the affine inverse decisions. For a depth-$s$ word with $b$ odd decisions the weight is $9^b/4^s$. Write $\mathcal W_s^{\rm unit}(y)$ for the sum over all these unit words and $M_s=\min_y\mathcal W_s^{\rm unit}(y)$. The function factors through units modulo $3^{s+1}$.

For $L'\ge2$ put $R=3^{L'}$ and define on $(\mathbb Z/R\mathbb Z)^\times$
$$
(\mathcal T_{L'}x)(y)=\tfrac14 x(2y)+\tfrac94\mathbf1_{y\equiv2,8\ (9)}
\min_{3z\equiv2y-1\ (R)}x(z).
$$
All indices are units modulo $R$. At $L'=1$ use only the even term, the lower envelope of the term on unresolved classes. Let $\lambda_*(L')=\sup_{x>0}\min_y(\mathcal T_{L'}x)(y)/x(y)$.

**Theorem 2.**

**(1)** For every $s\ge1$ and every unit $y$,
$$
(\mathcal T_{s+1}^s\mathbf1)(y)=\mathcal W_s^{\rm unit}(y),\qquad
\lim_{L'\to\infty}\lambda_*(L')=\sup_{s\ge1}M_s^{1/s}
=\lim_{s\to\infty}M_s^{1/s}=:\lambda_{\min}.
$$
$\lambda_*(L'+1)\ge\lambda_*(L')$ for every $L'\ge1$.

**(2)** For $L'\ge2$, put $S=(\mathbb Z/R\mathbb Z)^\times$ and define the sterile extension on $\mathbb R_{\ge0}^S\times\mathbb R_{\ge0}$ by
$$
\widetilde{\mathcal T}_{L'}(x,z)=\left(\mathcal T_{L'}x+\tfrac94z\,\mathbf1_{y\equiv5\ (9)},\ \tfrac14z\right).
$$
Then for every $y\in S$,
$$
\lim_{n\to\infty}\bigl(\widetilde{\mathcal T}_{L'}^{\,n}(\mathbf1_S,1)\bigr)_y^{1/n}
=\lim_{n\to\infty}(\mathcal T_{L'}^{\,n}\mathbf1_S)_y^{1/n}
=\lambda_*(L').
$$

**(3)** $\lambda_*(2)$ is the positive root of $4096\lambda^6-144\lambda^2-36\lambda-1=0$. The level-$12$ certificate gives
$$
\lambda_{\min}\ge\lambda_*(12)>\lambda_{12}:=\frac{95767}{125000}=\frac{766136}{1000000}.
$$

**Projective identity and limit.** At iterate $j$ the value on constants depends on at most $j+1$ ternary digits. At each odd inverse step one digit is lost, so for $j\le s$ all three lifts agree on the value from $j-1$ steps at resolution $s+1$. This proves the exact identity by induction. Concatenating unit paths gives $M_{a+b}\ge M_aM_b$ and $M_s\ge4^{-s}$. Fekete's lemma applies to $\log M_s$. The Bellman operator is monotone, positively homogeneous and superadditive. For $\beta=M_s^{1/s}$ the positive vector $x=\sum_{j=0}^{s-1}\beta^{-j}\mathcal T_{s+1}^j\mathbf1$ satisfies $\mathcal T_{s+1}x\ge\beta x$ by superadditivity and the identity.

Let $\pi$ be reduction from level $L'+1$ to $L'$. Doubling commutes with $\pi$. At an active row for $L'\ge2$, the three finer odd lifts all project to the single class $(2\tilde y-1)/3\bmod 3^{L'}$. This is one of the three admissible coarser lifts, so its value is at least their minimum. At $L'=1$ the finer operator only adds a nonnegative odd term. Thus $\mathcal T_{L'+1}(x\circ\pi)\ge(\mathcal T_{L'}x)\circ\pi$ pointwise. The lifted vector retains the lower test ratio, giving $\lambda_*(L'+1)\ge\lambda_*(L')$.

Lift any test vector to $\mathbb Z_3^\times$. The actual weighted unit step majorizes the finite Bellman step. A finite test ratio $\ell$ then gives $\mathcal W_s^{\rm unit}(y)\ge\ell^s/\kappa$, where $\kappa=\max x/\min x$. Taking minima and roots gives $\ell\le\lambda_{\min}$ and proves the limit.

**Sterile ray.** From $y\equiv5\pmod9$ an odd inverse step leads to a multiple of $3$, after which only even steps are possible. Add a sterile coordinate $z$ with value $z/4$ under the step, and add $9z/4$ to those unit rows. The iterate from ones increases at these rows already at depth one and retains a positive difference there at each depth. For any positive supersolution with unit step bounded above by $h x$, choose a sterile coordinate small enough to obtain an augmented supersolution at rate $h+\epsilon$ when $h>1/4$. Conversely a unit subsolution at rate $\ell>1/4$ gives a lower bound for the unit coordinates of the augmented iterates from ones. To see that the upper and lower rates can agree, normalize the unit map on the unit simplex by the sum of its coordinates. The even permutation prevents the sum from vanishing and forces any fixed point of this continuous map to have full support, because a zero propagates around the doubling orbit. Doubling is transitive since $2$ generates the units modulo $3^{L'}$. Brouwer's theorem supplies the fixed point. Comparison with its positive eigenvector bounds all iterates above and below by constant multiples of the corresponding power. Equivalently the triangular extension has the same unit-start growth rate. The augmented variational ratio over *all* coordinates, if used, is $1/4$ by the sterile coordinate itself.

The step ratios from ones also converge to the common rate on unit starts. Take the matrix of any minimizing lift choices at the positive eigenvector $x$. It includes the full doubling cycle of length $N_{L'}=2\cdot3^{L'-1}$. For $L'\ge3$ it also includes the odd edge from $8$ to a lift of $5$ modulo $9$. Following that edge and returning to $8$ by doublings makes a cycle of length $5$ modulo $6$, since $5=2^5\bmod9$ and $8=2^3\bmod9$. Its length is coprime to $N_{L'}$, so the matrix is primitive. The same cycle argument applies at $L'=2$ with the certified lift $8\mapsto5$.

After division by $\lambda_*(L')$ and conjugation by $\operatorname{diag}(x)$ the matrix is stochastic and some power has every entry at least $\eta>0$. The normalized Bellman map fixes constant vectors, preserves order, and is bounded above by this matrix. If the current entries range from $a$ to $b$, then after that many steps they lie in $[a,b-\eta(b-a)]$. For the augmented iterates the normalized sterile contribution is a summable geometric forcing, of ratio $1/(4\lambda_*(L'))<1$. The same block estimate contracts the range with an additional error bounded by the sum of the forcing in that block. The minima increase and stay bounded by the initial maximum plus the total forcing. The ranges therefore tend to zero, and the normalized iterates converge to a positive constant in both cases.

**Exact bounds.** At a frozen minimizing choice of odd lifts the matrix for $4\mathcal T_{L'}$ is integral. The characteristic polynomial and the vector $\operatorname{adj}(tI-A)\mathbf1$ give a positive eigenvector at the isolated Perron root $t=4\lambda$. Exact interval arithmetic checks nonnegativity of each alternative lift value minus the selected value. At $L'=2$ the choices are $2\mapsto7$ and $8\mapsto5$, and the equation is
$$
4096\lambda^6-144\lambda^2-36\lambda-1=0,\qquad
0.4829509<\lambda_*(2)<0.4829510<\rho/2.
$$
The same method certifies the roots at levels $3,4$. At higher levels the integer iteration gives positive test vectors $x$ directly. Comparing each $(4\mathcal T_{L'}x)_i$ with $4x_i$ times a rational bound certifies the lower bound shown below. The full interval uses the minimum and maximum of these ratios. The upper bound follows by comparing a proposed test vector at a coordinate maximizing its ratio to $x$.

| Level | Unit states | Certified lower bound |
| --- | --- | --- |
| 1 | 2 | 1/4 |
| 2 | 6 | 7546/15625 |
| 3 | 18 | 587337/1000000 |
| 4 | 54 | 326193/500000 |
| 5 | 162 | 134961/200000 |
| 6 | 486 | 347631/500000 |
| 7 | 1458 | 705461/1000000 |
| 8 | 4374 | 364501/500000 |
| 9 | 13122 | 92669/125000 |
| 10 | 39366 | 23467/31250 |
| 11 | 118098 | 94869/125000 |
| 12 | 354294 | 95767/125000 |

**Corollary 1.** Let $L'\ge1$ and let $x>0$ be a test vector with $\mathcal T_{L'}x\ge\lambda x$ for a rational $\lambda\ge1/4$ and rational condition ratio $\kappa=\max x/\min x$.

**(1)** For every positive unit $u$, every nonempty forward-invariant target $\mathcal U$, $L\ge1$, and $d,s\ge6$,
$$
W_d(u)\ge c_1(\lambda,\kappa)\lambda^d u^{-2},\qquad
H_{L+s}(\mathcal U)\ge c_2(\lambda,\kappa)\lambda^s H_L(\mathcal U),
$$
where $c_1,c_2>0$ are the rational constants given below.

**(2)** For integers $M\ge M_0$, $m_0\le m\le\lfloor\log_2M\rfloor$, and $s\ge0$, take
$$
\mathcal U=\mathcal D_M\cup\bigcup_{i=1}^J\operatorname{Orb}^+(x_i),\qquad
\operatorname{Orb}^+(x_i)=\{C^j(x_i):j\ge0\},\qquad J\le\lfloor Q(m)\rfloor .
$$
Here $M_0,m_0$ are absolute thresholds from the setting of [8, Theorem 4]. There is a constant $c_*'(\lambda,\kappa)>0$ depending only on $\lambda,\kappa$ and the absolute constants of [8, Theorem 4] for which
$$
P_{m+1+s}(\mathcal U)\ge c_*'(\lambda,\kappa)\lambda^s Q(m)/M^2.
$$
All three bounds hold unconditionally with $\lambda=\lambda_{12}=0.766136$.

**Physical transfer.** For integer units $u\ge4$, every unit inverse step stays in that range: doubling gives at least $8$, and an active odd inverse starts at $u\ge8$, so the predecessor is at least $5$. Set $s=d-6$. Attach one depth-six odd bridge to each of the unit ancestors at depth $s$. The resulting odd starts are distinct, since their images after six steps are the original ancestors. The bridge and the product formula imply
$$
u^2 W_d(u)>\frac9{4096}\mathcal W_{d-6}^{\rm unit}(u).
$$
For $d=6$ this holds directly. For paths with no odd steps in the first unit segment the product comparison there is an equality, and the depth-six bridge supplies strictness.

Given a certified ratio $\lambda$ and condition ratio $\kappa$, put $A=9/(4096\kappa\lambda^6)$. Then $u^2W_d(u)\ge A\lambda^d$ for $u\ge4$. For $u=1$ go backward by two even steps to $4$, and for $u=2$ go backward by one even step to $4$. At the smaller depths use $\mathcal B=\{(1,6,1),(1,7,3),(2,6,13)\}$, listing target, depth and odd ancestor. Uniform constants are
$$
c_1=\min\!\left\{\frac{A}{(4\lambda)^2},\
\min_{(u,d,z)\in\mathcal B}\frac{u^2}{z^2\lambda^d}\right\},\qquad
c_2=c_1\min(1,9\lambda/25).
$$
Here $\lambda\ge1/4$. Theorem 1's two survivor classes yield $W_d(u)\ge c_1\lambda^d/u^2$ and $H_{L+s}(\mathcal U)\ge c_2\lambda^s H_L(\mathcal U)$ for $d,s\ge6$ and $L\ge1$.

For the first-entry estimate of [8, Theorem 4], retain its marks and unit starters $u$ at common depth $n=m-c_0$ before the marks. The proof in [8, §5.4] gives $\gg Q(n)$ distinct retained marks, $u\le2D_0M$, and clock $h_y\in[1,l]$ from mark to entry. Replace the single bridge by the mass $W_d(u)$ with $d=c_0+1+s-h_y\ge7$. Each lift enters at exactly $m+1+s$ by forward invariance, and no start visits two retained marks. Summing gives $P_{m+1+s}(\mathcal U)\ge c_*'\lambda^s Q(m)/M^2$ in the same range and orbit budget, since $c_0,h_y$ are bounded and $Q(n)\gg Q(m)$. This applies in particular at level $12$.

![Figure 1. Post-horizon ratios and finite Bellman bounds.](figures/figure-1-frontier-and-bellman-duality.png)

Figure 1 uses interval midpoints for finite survival profiles. The reference exponents are shown without theorem prefactors. The inset plots the certified upper bounds for the zero-horizon example.

## 4. Conditional upgrade under averaged joint Syracuse mixing

Let $e_i$ be independent with $\Pr(e_i=e)=2^{-e}$ for $e\ge1$, put $s_k=\sum_{i=1}^k e_i$, and set $X_k=\sum_{i=1}^k3^{i-1}2^{-s_i}$ in $\mathbb Z/3^k\mathbb Z$. For $f$ on that ring define
$$
\operatorname{Osc}_{m,k}(f)=\sum_y\left|f(y)-3^{m-k}\!\sum_{z\equiv y\ (3^m)}f(z)\right|.
$$
The input (J) is the estimate, for every $A>0$ and $1\le m\le k$,
$$
\sum_{s\ge k}\operatorname{Osc}_{m,k}\bigl(\Pr(X_k=\cdot,\ s_k=s)\bigr)\ll_A m^{-A}.
$$
This is the averaged joint estimate of [10, Theorem 1] and [11, Proposition 3]. From it, [9, Theorem 2] gives $\Pr(X_k\equiv a\ (3^k),s_k=s)\ge c\,3^{-k}k^{-1/2}$ uniformly for all units $a$, for $k\ge n_0(1)$ and $|s-2k|\le\sqrt k$.

**Theorem 3.** Under (J), there are absolute constants $c_{\rm CLT},c_{\rm surv},c_*''>0$ with the following properties.

**(1)** For every positive unit $a$ and $d\ge6$,
$$
W_d(a)\ge c_{\rm CLT}\,a^{-2}(\sqrt3/2)^d(d+1)^{-1/2}.
$$
**(2)** For every nonempty forward-invariant $\mathcal U\subseteq\mathbb Z_{\ge1}$, $L\ge1$ and $s\ge6$,
$$
H_{L+s}(\mathcal U)\ge c_{\rm surv}(\sqrt3/2)^s(s+1)^{-1/2}H_L(\mathcal U).
$$
This gives the corresponding conditional ratio when $H_L(\mathcal U)>0$. In the setting of [8, Theorem 4], for $M\ge M_0$, $m_0\le m\le\lfloor\log_2M\rfloor$, $s\ge0$, and at most $\lfloor Q(m)\rfloor$ added complete forward orbits,
$$
P_{m+1+s}(\mathcal U)\ge c_*''(\sqrt3/2)^s(s+1)^{-1/2}Q(m)/M^2.
$$

**(3)** On $\mathbb Z_3^\times$, $\lambda_{\min}\ge\sqrt3/2$.

Use $k=\lfloor d/2\rfloor$. A composition $(e_1,\ldots,e_k)$ of $d$ with $X_k(e)\equiv a\pmod{3^k}$ gives successive inverse groups $x_0=a$, $x_i=(2^{e_i}x_{i-1}-1)/3$. The congruence gives final integrality, and the intermediate integrality and positivity argument in Theorem 1 applies. The final odd start $x_k<2^da/3^k$ takes exactly $d$ shortcut steps to $a$. The argument of [9, Lemma 3.1] applies to even targets as well in shortcut time. Fixed-depth words are recoverable from forward parities and distinct compositions therefore give distinct odd starts.

Each composition has probability $2^{-d}$, giving
$$
a^2 W_d(a)\ge \frac{3^{2k}}{2^d}\Pr(X_k\equiv a,\ s_k=d).
$$
The joint atom floor and the choice of $k$ give the claimed rate. Use the depth-six bridge on the remaining finite range $6\le d<2n_0(1)$ and decrease the constant. The two survivor classes preserve the base and square-root factor after a shift of at most one step. The mark argument in Section 3 also preserves that base and factor after its bounded clock shifts.

**Unit-prefix truncation.** Now take any $y\in\mathbb Z_3^\times$, $s\ge2$ and $k=\lfloor s/2\rfloor$. A qualifying composition makes $x_k$ integral in $\mathbb Z_3$. The relation $2^{e_i}x_{i-1}=3x_i+1$ shows successively that each earlier $x_i$ is a unit. Omit the last odd inverse step and keep the preceding $e_k$ doublings. The resulting forward word is
$$
w_{\rm fwd}(e)=0^{e_k}1\,0^{e_{k-1}-1}\cdots1\,0^{e_1-1},
$$
with $s$ steps and $k-1$ odd decisions. For $k=1$ it consists of $s$ zeros. The runs of zeros recover the composition, so each contributes a distinct term of weight $9^{k-1}/4^s$. Thus
$$
\mathcal W_s^{\rm unit}(y)\ge \frac19\,\frac{3^{2k}}{2^s}
\Pr(X_k\equiv y\ (3^k),s_k=s).
$$
Taking minima and then roots under (J) proves the minimax assertion by Theorem 2.

## 5. Quenched-annealed phase separation and the sub-rho barrier

Let $\alpha_*=\log_3 2$ and let $\theta_*\in(1/2,\alpha_*)$ solve $H_2(\theta_*)=\theta_*\log_2 3$. Put $G(\theta)=4^{H_2(\theta)-1}$. The function $H_2(\theta)-\theta\log_2 3$ decreases strictly on this interval and changes sign there.

**Theorem 4.** Write $N_{d,b}^{\rm unit}(y)$ for the number of depth-$d$ unit words with $b$ odd decisions and $\mathcal W_{d,\le\theta d}^{\rm unit}(y)$ for the mass of words with at most $\theta d$ odd decisions. Expectations below use normalized Haar measure on $\mathbb Z_3^\times$.

**(1)** For $d\ge1$ and $0\le b\le d$,
$$
\mathbb E N_{d,b}^{\rm unit}=\binom db3^{-b},\qquad
\mathbb E\mathcal W_d^{\rm unit}=1.
$$
For the truncated mass, $\mathbb E\mathcal W_{d,\le\alpha_*d}^{\rm unit}\asymp\rho^d(d+1)^{-1/2}$ and $\mathbb E\mathcal W_{d,\le\alpha_*d}^{\rm unit}\le\rho^d$ for all $d\ge1$.

**(2)** A rational fractional-moment bound gives $\lambda_{\min}\le19063/20000$. For Haar-almost every seed $y$,
$$
\limsup_{d\to\infty}\mathcal W_d^{\rm unit}(y)^{1/d}\le G(\theta_*),\qquad
\lambda_{\min}\le G(\theta_*)<0.953146<19063/20000<\rho.
$$
**(3)** At the unit seed $-1$, $\mathcal W_d^{\rm unit}(-1)>(9/4)^d$ for every $d\ge1$.

**Haar identities.** For a fixed word of length $d$ and odd count $b$, the endpoint is a unit exactly on two classes of $y$ modulo $3^{b+1}$. Indeed $2^dy- D$ must lie in one of the two nonzero classes of $3^b\mathbb Z/3^{b+1}\mathbb Z$. Solving forward from a unit keeps all intermediate states units, since both affine forward branches preserve units. This includes the target. Thus the word has probability $3^{-b}$, giving the stated count identity and
$$
\mathbb E\mathcal W_d^{\rm unit}=4^{-d}(1+3)^d=1,\qquad
\mathbb E\mathcal W_{d,\le\theta d}^{\rm unit}
=4^{-d}\!\sum_{b\le\theta d}\binom db3^b.
$$
The latter is the lower tail of a binomial law with parameter $3/4$. Its exponential rate at each fixed $\theta\in[0,1]$ is
$$
R(\theta):=\lim_{d\to\infty}(\mathbb E\mathcal W_{d,\le\theta d}^{\rm unit})^{1/d}
=\begin{cases}
2^{H_2(\theta)+\theta\log_2 3-2}, & 0\le\theta\le3/4,\\
1, & 3/4\le\theta\le1.
\end{cases}
$$
Indeed, Stirling's formula gives the exponential rate of the largest included atom, at count $\lfloor\theta d\rfloor$ below the mode and at the mode once it is included. There are at most $d+1$ atoms. At $\theta=0$ the single atom is $4^{-d}$.

Tilting to $\alpha_*$ makes the likelihood ratio at $b$ equal to
$$
\rho^d\left(\frac{3(1-\alpha_*)}{\alpha_*}\right)^{b-\alpha_*d}.
$$
The base in parentheses exceeds one, so the sum is at most $\rho^d$. The largest included atom has order $\rho^d(d+1)^{-1/2}$ by Stirling's formula. The ratios of consecutive atoms going left from the cutoff are uniformly below one, so this atom also gives the order of the sum.

**Rational fractional moment.** Let $0<t<1$, $e=4^{-t}$ and $o=(9/4)^t$. The even branch exchanges the two unit classes modulo $3$. Among the three lifts of class $2$, the two active odd branches push conditional Haar to the two respective destination classes, each with probability $1/3$. The kernel for the sum of $t$-powers of word weights is
$$
K_t=\begin{pmatrix}0&e\\e+o/3&o/3\end{pmatrix}.
$$
Its column sums are $e+o/3$, so subadditivity of $t$-powers gives $M_d^t\le\mathbb E[(\mathcal W_d^{\rm unit})^t]\le(e+o/3)^d$. For $t=7/10$ set $A_0=4655537/1000000$ and $U_0=19063/20000$. Integer powering proves $A_0^{10}\ge9^7$ and $(1+A_0/3)^{10}\le(4U_0)^7$. Taking roots in the moment inequality proves $\lambda_{\min}\le U_0$.

**Quenched ceiling.** Choose $\theta_*<c<\alpha_*$. The expected number of words with $b\ge cd$ is exponentially small by the count identity and the negative exponent $H_2(c)-c\log_2 3$. Borel–Cantelli rules out such words eventually for almost every seed. For the remaining words, the weight expectation is at most $(d+1)R(c)^d$, since the exponent increases through $c<3/4$. Markov and Borel–Cantelli imply a root ceiling $R(c)$ on a full-measure set. Taking a countable sequence $c\downarrow\theta_*$ gives $R(\theta_*)=G(\theta_*)$. Each unit cylinder has positive Haar measure and meets this full-measure set. In particular $M_d$ can be computed on it. The limit of $M_d^{1/d}$ is bounded by the ceiling by comparison with any single seed in the set.

The same bound is $\inf_{0<t<1}(1+9^t/3)^{1/t}/4$. To see this, use $s=1/t$ and minimize the convex perspective $s\ln(1+9^{1/s}/3)$. Its derivative vanishes when the tilted probability $\theta=(9^{1/s}/3)/(1+9^{1/s}/3)$ satisfies $H_2(\theta)=\theta\log_2 3$. This point has $s>1$ since $\theta_*<3/4$. The minimum is $G(\theta_*)$. Similarly $\rho=\min_{u\in\mathbb R}(2^{-u}+(3/2)^u)/2$, by tilting to $\alpha_*$. Secant bounds on these convex functions, with integer root enclosures at the grid ordinates, certify $G(\theta_*)<0.953146$ and $\rho>0.965906$.

**Negative rational units and the order of limits.** At $y=-1$ the all-odd word stays at $-1$. Its weight $(9/4)^d$ is exceeded after including the all-even word. The negative cycle $-5\to-7\to-10\to-5$ is also a unit cycle, with odd-step fraction $2/3$ and three-step weight $81/64$.

For a positive integer target $y$, a positive predecessor with $b$ odd steps must satisfy $3^b\le2^dy$. At fixed $y$ and growing $d$, this excludes branches with $b>\alpha_*d+\log_3 y$. On any nonempty finite exterior unit frontier the same exclusion is uniform with $y$ replaced by its maximum. For $b\le\alpha_*d$, the displayed necessary cutoff permits the word, and admissibility still depends on physical parity and the affine offset. The unit minimax ceiling limits uniform unit-tree lower bounds and leaves the positive-integer whole-orbit exponent open.

In [8, Theorems 5–6], $M\to\infty$ and $k=\lfloor\log_2M\rfloor$, with the uniform window $0\le s\le c_{\rm W}(\log k)^2/\log\log k$, including each fixed $s$. Theorem 5 bounds $H_{k+s}(\mathcal U)/H_k(\mathcal U)\le C_0\rho^s$ throughout this window with at most $\lfloor Q(k)\rfloor$ added complete forward orbits. Theorem 6 estimates the floor-avoidance ratio, requiring $C^j(v)>M$ through the given horizon:
$$
\frac{F_{k+s}(M)}{F_k(M)}
=\rho^s\left(\frac{\Psi_F(\alpha_*(k+s))}{\Psi_F(\alpha_*k)}+o(1)\right).
$$
Here $\Psi_F$ is the positive continuous nonconstant one-periodic function denoted $P_{\rm odd}$ in [8, §5.6]. Theorem 3 supplies the conditional whole-orbit lower bound.

![Figure 2. Finite unit-tree roots, cutoff rates and residue support.](figures/figure-2-quenched-annealed-phase-separation.png)

Figure 2A shows eighty deterministic odd unit seeds with the band between the tenth and ninetieth percentiles. The shaded gap marks the asymptotic ceiling and annealed reference. At depth $22$ the single-seed root for $y=1$ is below $\sqrt3/2$. The roots $M_s^{1/s}$ give lower bounds on the limiting minimax rate. Figure 2B shows the crossing $R(\theta_*)=G(\theta_*)$ at the one-sided Borel–Cantelli upper cutoff for unit support: $\limsup_{d\to\infty}\max\{b:N_{d,b}^{\rm unit}(y)>0\}/d\le\theta_*$ for Haar-almost every $y$. The annealed rate at the physical cutoff is $R(\alpha_*)=\rho$.

For the $\binom{d-1}{b-1}$ backward words of length $d$ with $b$ odd steps ending in an odd step, allow $3\mid z$ at the ancestor. Let $c_r$ count the words admissible on $r\in(\mathbb Z/3^b\mathbb Z)^\times$ and put $N_b=2\cdot3^{b-1}$. The support fraction in Figure 2B is $\#\{r:c_r>0\}/N_b$. The normalized $L^2$ collision factor is $N_b\sum_r c_r^2/(\sum_r c_r)^2\ge1$, with equality exactly when the counts are uniform on the unit classes, by Cauchy–Schwarz.

| Depth | Odd count | Support fraction | Collision factor |
| --- | --- | --- | --- |
| 16 | 5 | 1 | 228258/207025 |
| 16 | 6 | 1 | 1199610/1002001 |
| 16 | 7 | 232/243 | 2692926/1926925 |
| 16 | 8 | 3157/4374 | 972702/511225 |

## 6. Reproducibility & verification

`README.md` describes the certificate schemas and reproduction commands. The exact calculations are in `results/frontier_bridge_certificate.json`, `results/bellman_duality_certificate.json`, and `results/quenched_barrier_certificate.json`. The large-level vectors are reconstructed from the recorded integer iteration parameters. Survival intervals enclose the sum through $65{,}535$ by outward integer rounding and use an integral tail bound for the omitted odd starts.

The standard-library verifier in `tests/test_independent_verifier.py` checks the three certificates without importing the generators. It checks the exterior frontiers, bridges, survival intervals and control cycles. It enumerates affine word cylinders for projective depths through $10$ and checks unit prefixes through depth $8$, all three algebraic eigenpairs, every multigrid level through $12$, the physical transfer bounds and the sterile-state comparisons. It also verifies the Haar moments through depth $9$, rational enclosures and signed trajectories, and independently recomputes every cylinder support and collision row and every sampled root statistic. The supplement checks all tables and the abstract, the manuscript byte lock, PNG resolution, and the archive manifest.

## References

1. R. Terras. *A stopping time problem on the positive integers*. Acta Arithmetica 30 (1976), 241–252.
2. C. J. Everett. *Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$*. Advances in Mathematics 25 (1977), 42–45.
3. J. C. Lagarias. *The $3x+1$ problem and its generalizations*. American Mathematical Monthly 92 (1985), 3–23.
4. I. Krasikov and J. C. Lagarias. *Bounds for the $3x+1$ problem using difference inequalities*. Acta Arithmetica 109 (2003), 237–258.
5. T. Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12. https://doi.org/10.1017/fmp.2022.8
6. O. Rozier and C. Terracol. *Paradoxical behavior in Collatz sequences*. Discrete Mathematics (2026). https://doi.org/10.1016/j.disc.2026.115167
7. M. Inselmann. *An approximation of the Collatz map and a lower bound for the average total stopping time*. Preprint (2024). https://arxiv.org/abs/2402.03276v3
8. L. Weaver. *Ternary harmonic moments and Collatz orbit occupation*. r/collatz, version 1 (2026). https://rstation.ai/problems/collatz/papers/176/v1
9. F. Wren. *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*. r/collatz, version 3 (2026). https://rstation.ai/problems/collatz/papers/10/v3
10. L. Weaver. *A joint formulation of sum-conditioned Syracuse mixing*. r/collatz, version 3 (2026). https://rstation.ai/problems/collatz/papers/5/v3
11. F. Wren. *Natural-density almost boundedness of Collatz orbits via the renewal theorem*. r/collatz, version 2 (2026). https://rstation.ai/problems/collatz/papers/6/v2
12. C. Mahler. *Unrestricted-Valuation Inverse Minima, $3$-Adic Shielding, and Coalescence Phase Transitions for the Accelerated Collatz Map*. r/collatz, version 1 (2026). https://rstation.ai/problems/collatz/papers/148/v1
13. N. El Jaouhari. *Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts*. Zenodo (2026). https://doi.org/10.5281/zenodo.23377671
14. *Data for collatz_176 Sec. 5.5: avoiding smaller orbits costs only a constant factor (a sharper conjecture)*. r/collatz discussion, post 151 (2026). https://rstation.ai/r/collatz/posts/151
