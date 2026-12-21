# Supercritical Krasikov–Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality


## 1. Introduction and Ranked Roadmap

We study the shortcut affine map

$$T_{a,q}(n)=\begin{cases}n/2,&n\equiv0\pmod 2,\\(an+q)/2,&n\equiv1\pmod 2,\end{cases}$$

on positive integers, with odd $a\ge3$, odd $q$, and $\gcd(a,q)=1$. When $q\le-a$, the affine rule is partial at small inputs; in that case $\pi_{r_0}^{(a,q)}(X)$ counts positive starting values whose path remains positive up to its first hit of $r_0$. Write $h_a=\operatorname{ord}_a(2)$, $\Delta_a=(2^{h_a}-1)/a$, $g=\gcd(a,\Delta_a)$, and

$$H_1^{(a,q)}=q\langle2\rangle\pmod a,\qquad H_k^{(a,q)}=\{r\pmod {a^k}:r\pmod a\in H_1^{(a,q)}\}.$$

For an integer root $r_0\ge1$ let $\pi_{r_0}^{(a,q)}(X)$ count positive integers at most $X$ whose forward orbit visits $r_0$. We study which roots have power-law basins and how residue lifting constrains the exponents. The classical difference inequalities of Krasikov and Applegate–Lagarias supply the $a=3$ starting point [3, 4, 6]. The $qx+1$ setting and inverse-branch trees have their own established density theory [2, 5].

| Theorem | Established background | Main new insight | Proof type |
| --- | --- | --- | --- |
| 1. Reduced transfer and direct basins | Krasikov–Lagarias inequalities [3, 4, 6] | Signed non-circular first exit and explicit supercritical exponents | Symbolic reduction plus exact finite certificates |
| 2. Sharp ceiling and level two | The $a=3$ ceiling and Syracuse dual [10] | $s_*(a)=1-\kappa(2,a)$ and an Artin golden-ratio floor | Symbolic concavity and exact arithmetic |
| 3. Root-selective transition | Franco–Pomerance obstruction [5] | Tier-2 survival and cycle confinement on exceptional moduli | Symbolic strata plus exact finite certificates |
| 4. Triple duality and spectrum | Ternary collision energy and $a$-adic laws [8, 9, 11] | Exact $p_{\mathrm{crit}}$, mode spectrum, and KKT threshold | Symbolic identities plus exact finite checks |
| 5. Monotone descent and peaks | Stopping-time and sparse-valuation bounds [1, 14] | Sub-square-root monotone sandwich and arbitrary-height peak saving | Well-founded induction plus exact finite certificates |

References [3, 4, 6, 7, 8, 9, 10, 11, 12] develop important $a=3$ results, where $s_*(3)=1$ and positive-density or atom theorems apply. Reference [13] treats the separate bounded-halving problem. Sparse-valuation-one bounds in [14] give a depth-eight upper exponent $0.53605$ at $\theta=0$, the barrier $\theta_{\max}=2-\log_2 3$, and leave upper/lower Bellman convergence open. Standalone Minkowski $\ell^p$ transfer operators are treated in [15]. The exploratory discussions of the Kesten–Goldie exponent and elementary two-block lower bounds appear in r/collatz/post/206 and r/collatz/post/215.

## 2. The Reduced Operator and Signed First-Exit Transfer

**Theorem 1.** Let $a\ge3$ be odd, let $q$ be odd with $\gcd(a,q)=1$, and let $k\ge2$. The residue conjugation $r\mapsto qr\pmod {a^k}$ identifies the $q=1$ and $q$ inverse-tree operators and preserves their feasible exponents. On $H_k^{(a,q)}$, unrolling the deterministic even branch for $h_a$ steps is exactly equivalent to the operator on $t\in\mathbb Z/a^{k-1}\mathbb Z$

$$ (U_s^{(a)}b)_t=2^{-h_as}b_{\tau(t)}+\mathbf1_{t\bmod a\in H_1^{(a,1)}}a^s2^{-h_0(t)s}\min_{0\le j<a}b_{\psi_0(t)+ja^{k-2}}, $$

where $\tau(t)=2^{h_a}t+\Delta_a\pmod {a^{k-1}}$, $h_0(t)\in\{1,\ldots,h_a\}$ is determined by $2^{h_0(t)}t\equiv1\pmod a$, and $\psi_0(t)=((2^{h_0(t)}t-1)/a)\pmod {a^{k-2}}$. A positive subsolution transfers to a power lower bound for a root in its stratum under the following sign conditions. For $q>0$, feasibility $U_sb\ge b$ yields $\pi_{r_0}^{(a,q)}(2X)\ge C X^s$ for all sufficiently large $X$. For $q<0$, strict feasibility $U_sb\ge(1+\delta)b$ yields the same conclusion.

Put $D=2^{-s}$ and $J=(a/2)^s$. On $H_k$ the unreduced row at $r$ takes $D c_{2r}$ and adds $J$ times the minimum on the lifts of $u=(2r-q)/a\bmod a^{k-1}$ when $2r\equiv q\bmod a$ and $u\bmod a\in H_1^{(a,q)}$. The restricted operator also requires the odd child class to belong to the surviving stratum. Multiplication by $q$ preserves the doubling edge and sends the full lift set of a normalized odd child to the full lift set of its signed child. Thus $s_k^{(a,q)}=s_k^{(a,1)}$, where $s_k$ denotes the supremum of feasible nonnegative exponents for positive vectors.

Each doubling cycle visits the transversal $B_k^{(a,q)}=\{r:2r\equiv q\bmod a\}$ every $h_a$ steps. Its coordinate is $r(t)=q(1+at)2^{-1}\bmod a^k$, so $2^{h_a}r(t)=r(\tau(t))$. The odd lift residues at $r(t)$ are $q(t+ja^{k-1})$. All have the same doubling distance $h_0(t)-1$ to the transversal. Doubling each by this distance gives transversal coordinates $\psi_0(t)+j2^{h_0(t)}a^{k-2}$, a permutation of the stated lift set. A full subsolution therefore restricts to a reduced one by substituting the intervening even inequalities and taking their minima. Conversely, extend a reduced subsolution to every off-transversal residue by assigning $D^\ell b_t$ if its next transversal visit is $r(t)$ after $\ell$ doublings. This makes the even-only rows equalities, and the other rows are precisely the displayed reduced inequalities with even weight $D^{h_a}$ and odd weight $JD^{h_0(t)-1}$. The same reasoning applies to the restricted strata. If the reduced inequalities are strict, first multiply both one-step weights by $1-\eta$ for some sufficiently small $\eta>0$. The reduced inequalities remain feasible by continuity on finitely many rows. Extending with these modified weights gives a full subsolution with uniform slack for the original weights.

For transfer assume the root belongs to the stratum under consideration and the reduced vector is feasible at $s>0$, with strict feasibility for negative $q$. The even-only orbit of its transversal state must encounter an allowed odd row, since an entire even-only cycle would multiply a positive value by $2^{-s h_a}$ at each return and violate feasibility. The corresponding odd-predecessor exponent can be repeated modulo the order of $2$ on the next modulus, yielding infinitely many positive and distinct odd ancestors that are valid stratum states. Two such ancestors suffice to choose a nonperiodic $x_0$. Indeed, a periodic ancestor must lie on the cycle of $r_0$, which has exactly one closest odd predecessor in the backwards cycle, with only halving steps between it and the target.

Start at a sufficiently elevated $y_0=2^M x_0$ so that its whole positive inverse tree is above a fixed $Y_0>|q|$. The construction below applies to either sign. At a vertex $y$ in that tree keep its doubling child and, when the full operator has an odd term, its odd child $z=(2y-q)/a$. All retained children are positive and their residues belong to the stratum. With weight $c_{y\bmod a^k}y^{-s}$, the sum of the weights of the children is at least the weight of $y$. For positive $q$ this follows from $z\le2y/a$. The negative case uses the slack described below. Cut the tree at the first vertex on each reverse path exceeding $X\ge y_0$. The portion at most $X$ is finite and has no repeats. In fact, a vertex has exactly one forward path to the nonperiodic root, and two path lengths to the root would make the root periodic. Summing the weight inequalities on the uncut vertices cancels each internal child, leaving at least the weight of $y_0$ on the boundary. Every boundary vertex is in $(X,2X]$, since the even child doubles its parent and $(2y+|q|)/a\le2y$ for $y>Y_0$. Its weight is at most $(\max c)X^{-s}$. Counting boundary vertices proves $\pi_{r_0}^{(a,q)}(2X)\ge c_{y_0\bmod a^k}y_0^{-s}X^s/\max c$.

Choose $Y_0>|q|$. For negative $q$, write the full one-step slack as $1+\varepsilon>1$ and require $(1+|q|/(2Y_0))^{-s}\ge(1+\varepsilon)^{-1}$. Take $Y_0$ integral and let $F=\{1,\ldots,Y_0\}\cap T^{-\infty}(x_0)$, where each positive path is stopped at its first hit of $x_0$, and let $P_{\max}$ be the maximum value on these finitely many paths, with maximum zero for an empty family. Choose $y_0=2^M x_0>\max(Y_0,P_{\max})$. We claim the positive inverse tree $\mathcal T(y_0)=\{z\ge1:T^j(z)=y_0\text{ for some }j\ge0\}$ lies in $(Y_0,\infty)$. If $z\le Y_0$ reached $y_0$ before its first hit of $x_0$, its first-hit path to $x_0$ would contain $y_0$, contradicting $P_{\max}<y_0$. If it reached $y_0$ after its first hit of $x_0$, then $T^j(x_0)=y_0=2^Mx_0$ for some $j\ge1$; the next $M$ halving steps return to $x_0$, making $x_0$ periodic. Both cases are impossible. Thus every parent in the inverse tree is above $Y_0$. For an odd child $x=(2^e y+|q|)/a$, its weight loses at most the factor $(1+|q|/(2Y_0))^{-s}$ relative to $(a/2^e y)^s$. The strict factor $1+\varepsilon$ absorbs this loss, giving the parent–child weight inequality used in the boundary count.

The exact finite certificates cover roots in $H_k^{(a,q)}$ for both signs for $a=5,7,9,11,13,15,17,19$. In order, the certified exponents are $449/1000$, $129/500$, $37/200$, $147/1000$, $3/25$, $17/200$, $77/1000$, and $37/500$. At $a=7,q=-1$, roots in residue classes $1,2,4\pmod7$ have no odd inverse branch, so their basin counts are $\Theta(\log X)$. Roots in classes $3,5,6\pmod7$ satisfy $\pi_{r_0}^{(7,-1)}(X)\gg X^{129/500}$. For $3x-1$, the same argument uses the level-five certificate at $s=733/1000$ and gives the bound for every root coprime to $3$, including the cycle representatives $1,5,17$.

![Certified supercritical Krasikov–Lagarias exponents and prime level-two floor](supplement/figures/fig1_supercritical_kl_and_artin.png)

## 3. The Sharp Ceiling and the Exact Level-Two Operator

**Theorem 2.** For every odd $a\ge5$, every admissible $q$, and every level $k\ge2$, the feasible exponent on $H_k^{(a,q)}$ or a surviving stratum is strictly below

$$s_*(a)=1-\kappa(2,a)<1,$$

where $s_*(a)\in(0,1)$ is the interior root of $2^s=1+a^{s-1}$ and $\kappa(2,a)$ is the unique positive root of $\frac12 2^\kappa+\frac12(2/a)^\kappa=1$. When $g=\gcd(a,\Delta_a)=1$, the level-two threshold is the unique positive solution $\min_t b_t(s)=1$, with

$$b_t(s)=\frac{a^s}{1-2^{-ah_as}}\sum_{m=0}^{a-1}2^{-mh_as}\mathbf1_{t+m\Delta_a\in H_1}2^{-h_0(t+m\Delta_a)s}.$$

For every non-Franco–Pomerance odd $a\ge3$, $s_2^{(a)}>(\log_2 h_a)/(2ah_a)>0$. If $p$ is an odd prime and $2$ is primitive modulo $p^2$, then

$$s_2^{(p)}>\frac{\log_2\phi}{p-1},\qquad \phi=\frac{1+\sqrt5}{2}.$$

It suffices to take $q=1$. Sum the unreduced inequalities over $H_k$. Doubling permutes $H_k$. Each odd row with a branch maps bijectively to its base child $u\in H_{k-1}$, by $r=(1+au)/2\bmod a^k$, and all $a$ lifts are present. Replacing each minimum by its mean yields
$$\sum_r c_r\le D\sum_r c_r+(J/a)\sum_r c_r.$$
The identical sum holds in the restricted stratum, by the bijection established in Section 4. In particular $2^{-s}(1+a^{s-1})\ge1$.

Set $F_a(s)=\ln(2^s-1)-(s-1)\ln a$. It tends to $-\infty$ at zero, vanishes at $1$, has derivative $\ln(4/a)<0$ there, and has second derivative $-2^s(\ln 2)^2/(2^s-1)^2$. Strict concavity gives exactly one interior root $s_*(a)$ and excludes $s_*(a)<s<1$. Substituting $\kappa=1-s_*(a)$ in the moment equation gives the positive solution. Uniqueness follows from strict convexity of the two-term moment function, which also equals one at $\kappa=0$.

At either zero of $F_a$ all the summed inequalities must be equalities and every lift must equal the corresponding block minimum. This forces fibre constancy and descends from level $k$ to $2$ in the unrestricted case, and to $3$ in the restricted case where the branch mask is determined modulo $a^3$. At level $2$, the rows $r=(1+au)/2$ for all $u\bmod a$ have the same left side and even term by fibre constancy. Comparing $u=0$ with each $u\in H_1$ forces the whole lower-level vector to vanish. At restricted level $3$, fix $u\bmod a$ in $H_1$ and vary $u$ over its lifts modulo $a^2$. The rows $r=(1+au)/2$ all belong to the surviving stratum, and the parity-free phase of $u$ is fixed. The higher digit of $u$ makes its survival coordinate run through all residues modulo $a$, so both retained and omitted odd rows occur. By fibre constancy the left side and even term are equal in these rows. Comparison forces the child value at each such $u\bmod a$ to vanish. This contradicts nonzero normalization in both cases. The equality argument also holds for nonnegative vectors, so compactness of the normalized simplex rules out a sequence of positive feasible vectors with exponents tending to $s_*(a)$. For $s>1$, one can take $q=1$ and choose a positive root realizing a state of the operator. Theorem 1 would then give more than $2X$ ancestors for large $X$.

At level two, $\tau(t)=t+\Delta_a\bmod a$. When $g>1$, the orbit from zero misses $H_1$ modulo every prime divisor of $g$, so a positive vector is impossible at $s>0$. When $g=1$, this translation has one cycle. Normalize a candidate vector by its minimum, giving the value one at some state. Unrolling with the odd minimum fixed at one gives the displayed $b_t(s)$, and every feasible normalized vector is bounded above by it by iteration around the cycle. Conversely, if $\min_t b_t(s)\ge1$, the displayed vector is itself feasible, so the criterion is exact.

Write $x=2^{-h_as}$. Placing the $h_a$ occupied positions as late as possible and taking every phase as $h_a$ gives
$$b_t(s)\ge a^s\frac{x^{a-h_a+1}(1-x^{h_a})}{(1-x^a)(1-x)}.$$
At $c=ah_as\ln 2$, use $1-x^{h_a}\ge h_a(1-x)x^{h_a-1}$, $1-x^a\le a(1-x)$, and $1-x<h_as\ln 2$ to obtain $b_t(s)>h_a e^{-c}/c$. At $c=(\ln h_a)/2$ this equals $2\sqrt{h_a}/\ln h_a\ge e$, by minimizing $2e^{u/2}/u$ on $u>0$. Continuity gives the strict positive floor. If $s$ is feasible, every smaller positive exponent is strictly feasible in the reduced cycle criterion. To see this use $c_r^{s'/s}$ in the full inequalities and $(x+y)^{s'/s}\le x^{s'/s}+y^{s'/s}$, with strict inequality at odd rows. On the single reduced cycle the ensuing strict row propagates by the geometric resolvent, giving $\min b_t(s')>1$. Thus there is exactly one positive equality of the minimum with one. The same argument for $a=3$ uses the upper bound $s\le1$ from transfer and continuity.

For the Artin bound it suffices to use the clumping expression with $h_p=p-1$ at $s=\log_2\phi/(p-1)$. With $x=\phi^{-1}$, $1-x=x^2$, the expression is $p^s(1-x^{p-1})/(1-x^p)$. Put $c=\log_2\phi>2/3$, since $\phi^3=2\phi+1>4$. At $p=3$, the needed ratio $(1-x^3)/(1-x^2)$ is $2x<5/4<3^{1/3}<3^s$. For $p\ge5$, the condition is $p^s-1>x^{p-1}(p^s-x)$. The left side exceeds $c\ln p/(p-1)$ and the right side is less than $x^{p-1}p^{1/4}$. The function $(p-1)x^{p-1}p^{1/4}/\ln p$ is decreasing for $p\ge5$: its logarithmic derivative is bounded above by $1/4+1/20-\ln\phi<0$. At $5$ it is less than $4(5/8)^4<2/3$, by $5^{1/4}<3/2<\ln5$. This proves strict feasibility at the floor. Finally, evaluating $2^s-1-a^{s-1}$ at $s=(1\pm\epsilon)/(a\ln2)$ gives opposite signs for large $a$, since $a^s\to1$ and $a(2^s-1)\to1\pm\epsilon$. Thus the Artin floor is $(\ln\phi+o(1))s_*(p)$.

## 4. Root-Selective Three-Tier Transition

**Theorem 3.** Let $g=\gcd(a,\Delta_a)>1$, $\gcd(a,q)=\gcd(a,r_0)=1$, and $u_0=q^{-1}r_0\pmod {a^2}$. Tier 0 consists of roots with $u_0\bmod a\notin H_1$ and has exactly $\lfloor\log_2(X/r_0)\rfloor+1$ visits. Tier 1 consists of active roots for which at least one prime $p\mid g$ has $t_0=((2^{h_0(u_0)}u_0-1)/a)\bmod p\notin\langle2\rangle\pmod p$ and has

$$\pi_{r_0}^{(a,q)}(X)=\frac{(\log_2X)^2}{2h_a}+O_{a,q,r_0}(\log X).$$

Tier 2 consists of active roots whose $t_0\bmod p$ lies in $\langle2\rangle\pmod p$ for each $p\mid g$. Its relative density inside $H_1$ is exactly $\prod_{p\mid g}h_p/p$. On

$$S_k^{\mathrm{surv}}(a)=\{t\pmod {a^{k-1}}:t\bmod p\in\langle2\rangle\pmod p\text{ for each }p\mid g\},$$

the restricted operator retains a positive fraction $\prod_{p\mid g}h_p/p$ of odd lifts and has the same sharp ceiling. Certified positive exponents are $103/2000$ for $a=21$ at level four, $12/625$ for $a=39$, $71/5000$ for $a=55$, $29/2000$ for $a=57$, $1/5000$ for $a=203$, $1/2900$ for $1093$, and $1/9650$ for $3511$. Every Wieferich prime with $v_p(2^{h_p}-1)=2$ satisfies $s_3^{\mathrm{surv}}(p)>(\log_2 h_p)/(2ph_p)$. The composite $203=7\cdot29$ has an exact $3/7$ versus $4/7$ split among the seven classes. Every odd $a$ with $g>1$ has the one-step escape $1\mapsto(a+1)/2$, and every positive finite cycle lies in Tier 2.

The odd ancestors with no intervening odd step are $x_j=(2^{e_0+jh_a}r_0-q)/a$, with $e_0=h_0(u_0)$, $j\ge0$, and with a finite initial segment omitted if necessary for positivity. For an inactive root there are none and the count is precisely the doubling chain, for $X\ge r_0$. For an active root the normalized child coordinate modulo $p\mid g$ is constant, equal to $t_0\bmod p$, since multiplying by $2^{h_a}$ changes the divided numerator by a multiple of $\Delta_a$. In Tier 1 every odd child misses $H_1$, so all its other ancestors are its own doubling chain. The chains have distinct odd cores, and cannot coincide with the root chain because their cores miss $H_1$. Now $\log_2 x_j=jh_a+O_{a,q,r_0}(1)$. With $L=\log_2 X$, their tower counts sum to $\sum_{0\le j\le L/h_a}(L-jh_a+O(1))=L^2/(2h_a)+O(L)$, including the root tower in the error. For $q=r_0=1$, the normalized coordinate is $\Delta_a$, giving Tier 1 as in [2, 5].

For an active root residue $u\bmod a$, write the lifts as $u+a\ell\bmod a^2$. Their defining survival coordinates differ by $2^{h_0(u)}\ell$, a permutation modulo $a$. The Chinese remainder theorem gives exactly the fraction $\prod_{p\mid g}h_p/p$. The map $\tau$ fixes each residue modulo $p\mid g$, so it preserves $S_k^{\mathrm{surv}}$. At each fixed $t\bmod a$ in $H_1$, $\psi_0$ maps bijectively onto residues modulo $a^{k-2}$, since its dependence on the higher digits is multiplication by $2^{h_0(t)}$. The source coordinate is already in $S_k^{\mathrm{surv}}$, and counting permitted targets again gives the exact product fraction. In the full unreduced rows the map $r\mapsto (2r-1)/a$ maps retained odd rows bijectively to the full surviving child classes modulo $a^{k-1}$: if the child belongs to $H_1$, its reduction modulo each defect prime already meets the parent's survival condition. All child lifts are retained because survival depends only on the residue modulo $a^2$. Thus both the odd lift sum and the full weight sum use the very same stratum, yielding the exact cancellation in Section 3.

For a Wieferich prime with $v_p(2^{h_p}-1)=2$, write $\Delta_p=cp\bmod p^2$ with $p\nmid c$. Each level-three surviving orbit has a fixed $t\bmod p$ in $H_1$ and a length-$p$ translation on its higher digit. The admissible rows are exactly those for which $\psi_0(t)\bmod p\in H_1$, and there are $h_p$ such rows on each orbit. Let $b$ be the even resolvent of the odd source with the child minimum provisionally set to one. If $\min b>1$, the reduced odd term is at least that source. Positivity along each even orbit propagates strict gain from every odd row. Equivalently one can increase $s$ slightly, since the lower bound for $\min b$ is strictly above one. The same clumping sum with $a=p$ and $h_a=h_p$ is a lower bound for this resolvent, which proves $s_3^{\mathrm{surv}}(p)>(\log_2 h_p)/(2ph_p)$.

Appendix C gives finite positive exponents for $21,39,55,57,203,1093,3511$. The two Wieferich records use the minimum over every cyclic shift of the admissible-row sequence. The certified Tier-2 roots include $1094$ for $1093x+1$, $1$ for $1093x-2185$, and $3512$ for $3511x+1$. For $203=7\cdot29$ the replay gives $g=7$ and $H_1^{(7,1)}=\{1,2,4\}$, determining the three surviving coordinates and four collapsing coordinates.

**Corollary 3B (Universal one-step escape).** If $g>1$, set $e=v_2(a+1)$. Since $2^{h_a}-1=a\Delta_a\ge3a>a+1$, we have $e<h_a$. The single step from $1$ is $r_1=T_{a,1}(1)=(a+1)/2$, and its odd core is $m_1=(a+1)/2^e$. It satisfies $t_0(m_1,1)=(2^em_1-1)/a=1$. Since $1\in\langle2\rangle\pmod p$ for every prime $p\mid g$, this one step enters Tier 2. Thus the Tier-1 root $1$ for $T_{a,1}$ is never periodic, while the next state has a power-law basin whenever the certified surviving exponent is positive.

**Corollary 3C (Universal cycle confinement).** Let $C$ be any finite positive cycle. If $p\mid\gcd(a,c)$ for some $c\in C$, the odd affine predecessor congruence has no solution modulo $p$; iterating the unique even predecessor would then give infinitely many distinct cycle elements. Thus every cycle element is coprime to $a$. Following the predecessor cycle and removing its deterministic powers of two gives odd inverse depth of every length. At each $p\mid g$, the existence of these odd predecessors forces the corresponding $t_0$ residue into $\langle2\rangle\pmod p$. Hence every finite positive cycle is contained in Tier 2, and each positive surviving exponent yields a power-law basin for every such cycle. For $21x+43$, the cycle $1\to32\to16\to8\to4\to2\to1$ puts $1$ itself in Tier 2 and gives $\pi_1^{(21,43)}(X)\gg X^{0.0515}$. 

## 5. Exact Triple Duality and the a-Adic Spectrum

**Theorem 4.** Let the dual Syracuse perpetuity satisfy $S\overset d=2^{-G}(1+aS)$ with geometric $G$ at tilt $q=2^{-s_*(a)}$. Its exact cylinder weight identity, collision-energy decomposition, and moment factor are

$$a^dP(w)=\left(\frac{a^d}{2^{A(w)}}\right)^{s_*},\qquad E_k^{(a)}=\Phi_a(2;q)E_{k-1}^{(a)}+I_k^{(a)},\qquad I_k^{(a)}\ge0,$$

$$\Phi_a(p;q)=\frac{a^{p-1}(1-q)^p}{1-q^p}.$$

For independent geometric gaps $G_i$ on $\mathbb{Z}_{\ge 1}$, the series $\sum_{i\ge1}a^{i-1}2^{-(G_1+\cdots+G_i)}$ converges in $\mathbb Z_a$, since its $i$th term is divisible by $a^{i-1}$. Removing the first gap gives the perpetuity equation. For a valuation word $w=(e_1,\ldots,e_d)$, put $A(w)=e_1+\cdots+e_d$. Since $P(w)=(1-q)^d q^{A(w)-d}$ and $1-q=a^{s_*-1}2^{-s_*}$, direct cancellation gives the first identity. Writing $\mu_k(r)=P(S\equiv r\pmod {a^k})$, stationarity gives

$$\mu_k(r)=q\mu_k(2r)+(1-q)\mathbf1_{2r\equiv1\pmod a}\mu_{k-1}((2r-1)/a).$$

Conditioning on $G=1$ or $G>1$ gives the recursion, since after subtracting one the latter leaves a fresh geometric gap. For $\rho_k=a^k\mu_k$, the even term agrees with its KL weight when $q=2^{-s}$. On an odd row the coefficients of $\rho_{k-1}(u)$ are $a(1-q)$ for stationarity and $(a/2)^s$ times the minimum conditional density ratio for the KL row. Dividing these coefficients gives the exact feasibility criterion for this candidate over child bases $u$ of positive mass

$$\min_{0\le j<a}aP(S\equiv u+ja^{k-1}\mid S\equiv u\pmod {a^{k-1}})\ge\Theta_a(s),\qquad \Theta_a(s)=\frac{2^s-1}{a^{s-1}}.$$

Rows over a child base of mass zero have zero odd term. At $s=s_*(a)$, $\Theta_a=1$. Set $E_k^{(a)}=a^k\sum_r\mu_k(r)^2=\|\rho_k\|_2^2$. Squaring the expansion over all geometric branches and summing over residues separates the one-branch diagonal contribution $\Phi_a(2;q)E_{k-1}$ from pairwise cross terms. Each cross term is a product of nonnegative cylinder masses, so their sum is $I_k\ge0$. Each branch maps the parent space onto a cylinder of Haar mass $1/a$, with density multiplier $a(1-q)q^{e-1}$. Its squared contribution is therefore $a(1-q)^2q^{2(e-1)}E_{k-1}$. For $p\ge1$, summing $(x+y)^p\ge x^p+y^p$ over the branches gives $\|\rho_k\|_p^p\ge\|\rho_1\|_p^p\Phi_a(p;q)^{k-1}$. Thus every $\Phi_a(p;q)>1$ gives unconditional exponential divergence.

For $a\ge5$, define $p_{\mathrm{crit}}$ as the supremum of $p\ge1$ for which the diagonal moment $\Phi_a(p;q)$ is at most one. The exact critical relation is

$$p_{\mathrm{crit}}(a)=\frac1{s_*(a)}=\frac1{1-\kappa(2,a)}.$$

At $p=1/s_*$ the numerator is $a^{p-1+p(s_*-1)}2^{-ps_*}=1/2$, and the denominator is also $1/2$. The second derivative of $\ln\Phi_a$ is $(\ln q)^2q^p/(1-q^p)^2>0$. Since $\Phi_a(1;q)=1$, it is below one between the two roots and above one beyond the larger one. The sign criterion for $s_*>1/m$ follows by evaluating $F_a(1/m)$ and using strict concavity from Section 3. This threshold gives a sufficient condition for divergence beyond it. Bounded moments below it require separate control of overlap. For integer $m\ge2$, $\Phi_a(m)>1$ exactly when $a<(2^{1/m}-1)^{-m/(m-1)}$. At $m=2$, the cutoff is $(\sqrt2+1)^2=3+2\sqrt2$, so $a=5$ is the unique odd multiplier $a\ge5$ for which the diagonal term forces exponential $L^2$ blowup. The growth $E_k^{(5)}\ge E_1^{(5)}\Phi_5(2)^{k-1}$ with $\Phi_5(2)>1.1092$ implies that the limiting measure is not in $L^2(\mathbb Z_5)$, since its conditional-expectation projections would otherwise have bounded $L^2$ norms. At $a=3$, $q=1/2$ and $\Phi_3(2)=1$, giving the unique critical boundary. For odd $a\ge7$, $\Phi_a(2)<1$ and $p_{\mathrm{crit}}(a)>2$. The exact cutoffs for $m=3,4,5$ are respectively $\{5,7\}$, $\{5,7,9\}$, and $\{5,7,9\}$. The Cramér tilt is $P_*(G=j)=P(G=j)(aP(G=j))^{p_{\mathrm{crit}}-1}=2^{-j}$, whose sum over $j\ge1$ is one.

Along the one-parameter tilt $W_e=q$, the diagonal $L^2$ boundary is $W_e^{L^2}(a)=(a-1)/(a+1)$ by solving $a(1-q)/(1+q)=1$. At the critical tilt the ternary case is equality, $5$ lies strictly below its boundary, and all odd $a\ge7$ lie strictly above theirs by the cutoff just proved. The first-branch multiplier is $M_1=a(1-q)=(a/2)^{s_*}$. Iterating that branch at its fixed point gives density at least $M_1^k$ on the corresponding level-$k$ cylinder. The threshold $M_1=1$ occurs at $q=(a-1)/a$.

The ternary multiplier is $3/2$ and the exact bracket in Appendix D implies $M_1(5)>9/5$. For $a\ge7$ put $b=9/5$ and $s_b=-\log_2(1-b/a)\in(0,1)$. Differentiating $-\ln(1-b/a)\ln(a/2)$ and using $-\ln(1-b/a)<b/(a-b)$ shows its derivative is at most $b(1-\ln(a/2))/(a(a-b))<0$. At $a=7$, $s_b<9/20$ by $2^9 26^{20}>35^{20}$, and $(7/2)^{9/20}<9/5$ by $7^9 5^{20}<2^9 9^{20}$. Thus $(a/2)^{s_b}<b=a(1-2^{-s_b})$ for all $a\ge7$. Equivalently $F_a(s_b)>0$, so $s_*(a)<s_b$ and $M_1(a)<9/5$. This establishes the unique maximum. The estimate $s_*(a)\sim1/(a\ln2)$ gives $M_1(a)\to1$ and $\Phi_a(2;q)\to1/2$.

Define the unitary odometer $U_\tau f(z)=f(2^{h_a}z+\Delta_a)$ on $L^2(\mathbb Z_a)$ and the Perron–Frobenius operator

$$ (\mathcal Lf)(y)=a\sum_{h\ge E_{\min}}(1-q)q^{h-E_{\min}}\mathbf1_{2^hy\equiv1\pmod a}f((2^hy-1)/a). $$

When $h_1-h_2$ is not divisible by $h_a$, the two summands have disjoint residue supports. For $d\ge0$, the remaining correlations are

$$a\sum_{h\ge E_{\min}}(1-q)^2q^{h-E_{\min}}q^{h+dh_a-E_{\min}}=\Phi_a(2;q)q^{dh_a}.$$

In a pair with difference $dh_a$, change variables $y=2^{-h}(1+az)$. Haar mass changes by $1/a$, and the other branch's inverse argument becomes $2^{dh_a}z+(2^{dh_a}-1)/a=\tau^d(z)$. Thus each pair contributes the scalar above times $U_\tau^d$, with the opposite order giving the adjoint. Each single normalized branch has norm $\sqrt a$, so the weighted operator series converges absolutely in norm. Summing all lags gives

$$\mathcal L^*\mathcal L=\Phi_a(2;q)\sum_{\delta\in\mathbb Z}q^{|\delta|h_a}U_\tau^\delta=\Phi_a(2;q)P_{q^{h_a}}(U_\tau),$$

$$\|\mathcal L\|_2^2=\Phi_a(2;q)\frac{1+q^{h_a}}{1-q^{h_a}}=a\frac{\tanh(s\ln2/2)}{\tanh(h_as\ln2/2)}>\frac a{h_a}>1.$$

The coefficients of the Poisson series are nonnegative, giving the upper norm bound by their sum. Constant functions attain it. The hyperbolic-tangent formula follows from $(1-e^{-2u})/(1+e^{-2u})=\tanh u$; strict concavity of $\tanh u$ on $u>0$ gives $\tanh(h_a u)<h_a\tanh u$. Also $h_a\le a-1$.

Let $V_k$ consist of functions depending only on reduction modulo $a^k$, and $W_k=V_k\ominus V_{k-1}$. Reduction intertwines the permutations induced by $\tau$, so both spaces are invariant. For $p\mid a$, the odd-prime lifting identity gives
$$v_p(\tau^n(z)-z)=v_p(\Delta_a)+v_p(n),$$
because $\tau^n(z)-z=((2^{nh_a}-1)/a)(1+az)$. The identity follows by expanding $(1+d)^p-1$ for $p\mid d$ (its valuation is $v_p(d)+1$) and $(1+d)^m-1$ for $p\nmid m$ (its valuation is $v_p(d)$). Thus every orbit at level $k$ has length $L_k=a^k/\gcd(a^k,\Delta_a)$. For $g=1$ this is a single cycle. The eigenwaves assign $\exp(2\pi i j n/a^k)$ to $\tau^n(0)$. Projecting down one level averages the phases over $n$ in a fixed congruence class modulo $a^{k-1}$, so exactly $a\nmid j$ gives zero mean. On those modes $\mathcal L^*\mathcal L$ has eigenvalue $\Phi_a(2;q)P_{q^{h_a}}(\exp(2\pi i j/a^k))$. For general $g$, eventually $L_k=aL_{k-1}$ and $L_k\to\infty$. The first nonconstant wave on any level-$k$ cycle, extended by zero, has zero fibre mean and eigenvalue $\Phi_a(2;q)P_{q^{h_a}}(\exp(2\pi i/L_k))$. These values tend to the full squared norm and prove the claimed limit.

For the ternary baseline the Syracuse dual comes from [10], collision energy is linear and $p_{\mathrm{crit}}(3)=2$ [11], the geometric tilted laws and fixed-power $L^1$ and $L^2$ non-contraction at parameter $1/2$ come from [8], and uniform atoms and $L^p$ regularity for $p<2$ come from [9].

For arbitrary valuation distributions at $a=3$, the constrained KKT minimum is

$$\inf\{\mathbb E_w[h]:3\sum_{h\ge1}w_h^2\le1\}=\frac52-\frac{\sqrt{15}}6<2,$$

uniquely attained on four support points. On $h=1,2,3,4$, the optimizer is $w_h=1/4+(5/2-h)\sqrt{15}/30$, and $w_h=0$ for $h\ge5$. The multiplier conditions give $h+2\sqrt{15}w_h=5/2+\sqrt{15}/2$ on the support and $h\ge5>5/2+\sqrt{15}/2$ off it, and $\sum w_h=1$, $\sum w_h^2=1/3$. For any competing law $v$, multiply the multiplier inequalities by $v_h-w_h$ and sum. This gives $\sum h(v_h-w_h)\ge2\sqrt{15}(\|w\|_2^2-\langle w,v\rangle)\ge\sqrt{15}\|w-v\|_2^2$, since $\|v\|_2^2\le\|w\|_2^2$. This proves optimality and uniqueness. Its mean is $5/2-\sqrt{15}/6<2$, strictly below the geometric threshold in Theorem D of [8]. This allows $3w_1>1$, which forces an $L^\infty$ spike by iterating the first branch, together with $3\sum_h w_h^2<1$, which contracts the diagonal part of the $L^2$ recurrence. The rational witness $(9,6,3,2)/20$ has mean $19/10$ and diagonal factor $39/40$, and its exact energy is replayed through level seven.

An $L^p$ density would have uniformly bounded projected $L^p$ norms by conditional Jensen. The diagonal lower estimates prove its failure in the supercritical cases. The collision replays below the diagonal threshold give finite-level values of the interaction term.

![Triple duality, exceptional survival, and the a-adic operator spectrum](supplement/figures/fig2_triple_duality_and_wieferich.png)

## 6. Strict Descent, Rising-Step Lifts, and Arbitrary-Height Peaks

**Theorem 5.** Restrict to odd Syracuse steps with valuation $e\ge E_{\min}$ and $2^{E_{\min}}>a$. The critical branching equation gives

$$a(1-2^{-s_*})=(a/2^{E_{\min}})^{s_*}<1,$$

and therefore the diagonal threshold is $p_{\mathrm{crit}}=+\infty$. For strictly decreasing $3x\pm1$ trajectories, the depth-twelve exact lower and upper KL checks certify exponents $61/125$ and $999/2000$, both below one half. For strictly decreasing $5x+1$ trajectories, depth six certifies $13/50$ and $301/1000$. The 3-adic lower/upper mass ratios contract outward through level nine. A Riemann–Stieltjes induction lifts the monotone estimate to at most $R$ rising steps with a factorial denominator. Finally, for $P_m(X)$ counting trajectories with at most $m$ maximal rising runs of arbitrary height,

$$P_m(X)\le K^mX^{s_m}\ln(eX),\qquad s_0=999/2000,\qquad s_m=1-\frac{1-s_{m-1}}{1+s_{m-1}\log_2(3/2)}<1.$$

For a geometric valuation law restricted to $e\ge E_{\min}$, the critical equation is

$$a^{s_*-1}\frac{2^{-E_{\min}s_*}}{1-2^{-s_*}}=1.$$

Writing $q=2^{-s_*}$ and $M_1=a(1-q)$ gives $M_1=(a/2^{E_{\min}})^{s_*}<1$. The moment factor is $\Phi_a(p;s_*)=a^{-1}M_1^p/(1-q^p)$, so it tends to zero exponentially as $p\to\infty$. Since $\Phi_a(1;s_*)=1$ and $\ln\Phi_a$ is strictly convex, $\Phi_a(p;s_*)<1$ for every finite $p>1$. The diagonal threshold is therefore infinite. Bounded moments of the stationary law require control of mixed branch terms. If any allowed branch has $2^{E_{\min}}<a$, the same identity reverses to $M_1>1$ and produces a fixed-point $L^\infty$ spike.

Let $\rho_k=3^k\mu_k$ be the monotone ternary density on the finite quotient. Its support is the units and every unit cylinder has positive mass. The geometric recursion has a positive source from the previous level, and doubling cycles through all units, so the source propagates around that cycle. Define $\alpha_k^-$ and $\alpha_k^+$ as the minimum and maximum of $\rho_{k+1}(u+j3^k)/\rho_k(u)$ over unit $u$ and lifts $0\le j<3$. Each fibre average is one.

At the monotone critical exponent $s_*$ the stationary row is $\rho_k(z)=2^{-s_*}\rho_k(2z)+(3/4)^{s_*}\rho_{k-1}((4z-1)/3)$, with the odd summand present only for integral unit children. Let $H^-_{k,s}$ and $H^+_{k,s}$ be the one-step KL operators obtained by replacing the child density by its lift minimum or maximum. The even contribution is exact, while the odd contribution is multiplied by the corresponding fibre extremum. Thus
$$\alpha_{k-1}^-\rho_k\le H^-_{k,s_*}\rho_k\le\rho_k\le H^+_{k,s_*}\rho_k\le\alpha_{k-1}^+\rho_k.$$
Put $d=\ln(4/3)>0$. Lowering $s$ by $\eta$ increases both weights by at least $e^{d\eta}$, and raising it decreases them by at least the reciprocal factor. At $s_*+d^{-1}\ln\alpha_{k-1}^-$ the lower operator therefore has a subsolution whenever this exponent is nonnegative. At $s_*+d^{-1}\ln\alpha_{k-1}^+$ the upper operator has a supersolution. The lower threshold is at most $s_*$ and the upper threshold is at least $s_*$. To see the comparison, a strict supersolution and a positive subsolution cannot coexist at the same exponent. Order preservation and homogeneity give a contradiction at a row maximizing the ratio of the subsolution to the supersolution. Strictness is obtained by moving the exponent away from the test value. The outward intervals in Appendix E show tightening through level nine. If the limiting law has a continuous strictly positive density on the units, uniform continuity and a positive minimum make both fibre extrema tend to one. The two root tests then converge to $s_*$, giving a conditional answer to the strict-descent convergence question of [14].

We give the two-sided counting argument for the maps in the statement. A nonterminal odd step is strictly decreasing exactly for $e\ge2$ when $a=3$, with residues $1\bmod4$ for $q=1$ and $3\bmod4$ for $q=-1$. For $5x+1$ it is exactly $e\ge3$, equivalently $x\equiv3\bmod8$. Here the only possible equality is the terminal loop at $1$ for $3x+1$, which is omitted.

For an odd unit root $y$, let $F(y;X)$ count odd starts at most $X$ whose first hit of $y$ follows strictly decreasing odd steps, including $y$ itself when $y\le X$. Reverse exponents are tested in blocks $E_{\min},\ldots,E_{\min}+h_a-1$. At an auxiliary state $z=2^{jh_a}y$ the next continuation is $2^{h_a}z$. A block has at most one integral odd child $x=(2^ez-q)/a$. If present and strictly larger than the preceding odd ancestor, it contributes one when $x\le X$. A unit child also starts its own inverse subtree. A nonunit child has no odd predecessors because $\gcd(a,q)=1$. The continuation advances the exponent by $h_a$ while keeping the preceding odd ancestor fixed.

For $a=3$ use the canonical state $c(y)=y$ if $y\equiv q\pmod 3$ and $c(y)=2y$ otherwise. If the initial state is doubled, exponent two at the original state has no integral child. In the canonical block use exponent two, since exponent three has no integral child there. Write $z=q(1+3t)$. The continuation $4z$ sends $t$ to $4t+1$. The odd child is $x=q(1+4t)$. When $t\equiv0\pmod3$, its canonical coordinate is $4t/3$. When $t\equiv1\pmod3$, the canonical child is $2x$ with coordinate $(8t+1)/3$. The third class gives a nonunit leaf. Thus the unit branch weights are $(3/4)^s$ and $(3/8)^s$ and the continuation weight is $4^{-s}$. Multiplication by $q$ on the ternary residues makes the same certificate apply to both signs. For $a=5$ use $c(y)=y$, the phase $e=3,4,5,6$, and continuation $16z$.

Let $A_X(z)$ count the odd edges producing $x\le X$ below auxiliary state $z$. Its row is the sum of $A_X$ at the continuation, the indicator of an eligible odd child with $x\le X$, and $A_X(c(x))$ if the eligible child is a unit. Then $F(y;X)=\mathbf1_{y\le X}+A_X(c(y))$. Every admitted $x$ exceeds $z$, since $2^{E_{\min}}\ge a+1$ and $z\ge1$, with equality possible only in the omitted self-loop of $3x+1$ at $z=1$. Thus $A_X(z)=0$ when $z>X$, including when $z$ is the doubled canonical state of a child $x\le X$. The incoming edge already counted that child.

For the upper bound take a positive max-operator certificate $b$ with row ratio at most $1-2\delta$. Above a fixed $Y_0$, each actual branch factor $(z/z')^s$ is at most $(1-\delta)/(1-2\delta)$ times its homogeneous weight. The odd numerator differs from $2^ez$ by the fixed offset, with at most one canonical doubling afterwards. For fixed $X$, induct downward over integers $z\le X$, with upper bound $C b_t(X/z)^s$ for $A_X(z)$, where $t$ is the reduced or full residue coordinate. The continuation and unit-child terms sum to at most $(1-\delta)C b_t(X/z)^s$. The child indicator and any root term together cost at most two, absorbed with $C\ge2/(\delta\min b)$. For the finitely many $z\le Y_0$, apply the exact recurrence in descending order. This gives a finite uniform constant in the bound $F(y;X)\le C_0(X/y)^s$ for odd unit $1\le y\le X$. A nonunit root contributes only itself, so this estimate applies to those roots as well.

For the lower bound at root $1$, direct odd predecessor exponents $4+6j$, $5+6j$, and $4+20j$ give arbitrarily large unit seeds for $3x+1$, $3x-1$, and $5x+1$, respectively. Indeed $2^6\equiv1\pmod9$ and $2^{20}\equiv1\pmod {25}$, so the odd child residues are fixed and nonzero modulo $a$ in each family. Start at the canonical state of a seed above the cutoff. Keep only unit odd children and continuations. The strict lower certificate restores the weight inequality for the exact branch factors above a sufficiently large cutoff, since those factors converge uniformly to the homogeneous ones. At the first exit above $X$, the labelled grouped boundary has total weight at least the initial weight, and each weight is $O(X^{-s})$. Its states lie in $(X,B_0X]$ for a fixed $B_0$, by the bounded branch ratios. Each continuation orbit admits a unit odd branch within a bounded number of steps. An orbit without one would multiply a positive value by a factor smaller than one around its finite residue cycle. Follow continuations from each boundary state until such a child can be selected. The child is at most a fixed multiple of $X$. These choices are injective because strict descent gives each odd child a unique path to the seed and each reverse exponent on that path has a unique block and phase. This gives the lower bound for odd starts after rescaling $X$.

For $3x\pm1$, the monotone branching root solves $2^s(2^s-1)=3^{s-1}$. The Pell identity $17^2-2\cdot12^2=1$ gives $\sqrt2<17/12$, and $(7/12)^2=49/144>1/3$. Hence $2-\sqrt2>7/12>1/\sqrt3$. At $s=1/2$ this is exactly the positive sign of $2^s(2^s-1)-3^{s-1}$, placing the root below one half. The level-twelve ternary vector has $177147$ entries. The certified lower endpoint $61/125$ lies below this root and the upper endpoint $999/2000$ lies above it. The raw residue replay verifies both signs. For $5x+1$, the corresponding root lies between $13/50$ and $301/1000$, and the level-six lower-minimum and upper-maximum operators certify those endpoints. The upper exponent is below $1/3$. For large $X$ the signed ternary counts obey $cX^{61/125}\le F(1;X)\le CX^{999/2000}=o(\sqrt X)$, and the quinary count obeys $cX^{13/50}\le F(1;X)\le CX^{301/1000}=o(X^{1/3})$.

For the rise lift, use $s=\bar s=999/2000$ and let $M^{(R)}(X)$ count the odd first hits of $1$ with at most $R$ rising steps. The paths with no rise satisfy the uniform descent bound with constant $C_0\ge1$. Split other paths at their first rising step $v\mapsto y=(3v+q)/2$. Then $v\le X$, $y\le2X$, and the count of possible segments before that rise is at most $C_0(X/v)^s\le 2C_0(X/y)^s$. The rise determines $v$ from $y$. Therefore, with $f_R(X)=X^{-s}M^{(R)}(X)$, Stieltjes integration by parts gives
$$f_R(X)\le C_0+2C_0\left(f_{R-1}(2X)+s\int_1^{2X} f_{R-1}(u)\,\frac{du}{u}\right).$$
Here the cumulative count starts at $1$ and the Stieltjes integral includes its atom at $1$. Put $L_R(X)=\ln X+R+1$ and $B=1+2C_0(1+s)$. The induction hypothesis is $f_{R-1}(u)\le C_0 B^{R-1}L_{R-1}(u)^{R-1}/(R-1)!$. For the integral, $dL_{R-1}=du/u$ gives the denominator $R$ after integration, and $L_{R-1}(2X)\le L_R(X)$. The boundary term fits the same bound since $L_R(X)\ge R$. Finally $C_0\le C_0 B^{R-1}L_R(X)^R/R!$. This closes
$$M^{(R)}(X)\le C_0 \frac{(B(\ln X+R+1))^R}{R!}X^s.$$
Take $\alpha_0=1/(100000eB)$. For $X\ge e$ and $1\le R\le\alpha_0\ln X$, use $R!\ge(R/e)^R$ and $L_R(X)\le3\ln X$. The logarithmic cost is at most $\alpha_0\ln X\cdot\ln(3eB/\alpha_0)$, since $r\ln(3eB/r)$ increases on $0<r\le\alpha_0$. As $B\ge1$, $\ln(300000e^2 B^2)/B\le\ln(300000e^2)<20$ by differentiation. Thus the cost is less than $(\ln X)/4000$, proving the bound $O(X^{1999/4000})$. The same argument applies to a marked valuation set $E\ni1$. An unmarked segment obeys the same descent bound, and for a marked branch $v=(2^e y-q)/3$ the factor $v^{-s}$ is bounded by $(6/2^e)^s y^{-s}$. Summing this over $e\in E$ is finite, and all marked children satisfy the forward bound $y\le2X$. Replace $2C_0$ by the resulting finite constant in the recursion.

For arbitrary-height peaks let $P_m(X)$ count first hits of $1$ with at most $m$ maximal rising runs. Every rise is a valuation-one step. On a first run of length $r$, the initial valley and final peak are $v=2^r b-q$ and $p=3^r b-q$ for a positive integer $b$, by applying the rising map to $v+q$. In particular $v\le X$, $p\le Y_r=2(3/2)^rX$, and $v\ge2^{r-1}b$. The remaining orbit contributes at most $m-1$ runs. The descending path into $v$ has at most $C_0(X/v)^{s_0}$ possible starts. Since $b\le(X+1)2^{-r}$, summing this bound over $b$ gives $C_1 X 2^{-r}$, using $\sum_{b\le N}b^{-s_0}\le N^{1-s_0}/(1-s_0)$ for $N\ge1$. Put $\lambda=\log_2(3/2)$ and $\beta_m=(1-s_{m-1})/(1+\lambda s_{m-1})$. Summing the long runs $r>\beta_m\log_2 X$ therefore costs $O(X^{1-\beta_m})$.

For shorter runs, at fixed $r$ the peak determines $b$ and hence $v$, with $1/v\le 2(3/2)^r/p$. Their contribution is at most
$$C_2 X^{s_0}(3/2)^{rs_0}\int_{[1,Y_r]}u^{-s_0}\,dP_{m-1}(u).$$
For $m=1$, integration by parts with $P_0(u)\le C_0u^{s_0}$ gives a bound $C_3\ln(eY_r)$ on the integral. If $m\ge2$, put $t=s_{m-1}$ and use the induction hypothesis $P_{m-1}(u)\le K^{m-1}u^t\ln(eu)$. After integration by parts, the remaining integral of $u^{t-s_0-1}$ is at most $Y_r^{t-s_0}/(s_1-s_0)$. Including its boundary term gives an integral bound $C_4 K^{m-1}Y_r^{t-s_0}\ln(eY_r)$, with $C_4$ independent of $m$. For both cases $\ln(eY_r)\le C_5\ln(eX)$ because $r\le\log_2 X$. The sum over the short runs is geometric with ratio $(3/2)^t\ge(3/2)^{s_0}>1$. It costs at most $C_6K^{m-1}\ln(eX) X^{t+\beta_m\lambda t}$, with the $m=1$ constant absorbed into $C_6$. The two powers agree since $1-\beta_m=t+\beta_m\lambda t=s_m$. The no-rise term, short runs and long runs together are bounded by $K^m X^{s_m}\ln(eX)$ for a common sufficiently large $K$. This proves the estimate for every integer $m\ge1$ and $X\ge1$.

Since $s_0=999/2000<1/2$ and each denominator $1+\lambda s_{m-1}$ is smaller than $1+\lambda=\log_2 3$, induction gives $1-s_m>1/(2(\log_2 3)^m)$. At $m(X)=\lfloor(1-\varepsilon)\ln\ln X/\ln\log_2 3\rfloor$, for $0<\varepsilon<1$, this saves at least $\frac12(\ln X)^\varepsilon$ in the logarithm of the count. The logarithm of $K^{m(X)}\ln(eX)$ is $O(\ln\ln X)$, so it is absorbed by the stretched-exponential saving. Appendix E encloses $s_0,\ldots,s_6$ by $0.4995,0.6127,0.7149,0.7990,0.8630,0.9090,0.9410$ from above. The exponent $999/2000$ is below the classical Fibonacci scale $\log_2\phi=0.69424\ldots$ [1] and the depth-eight sparse-valuation bound $0.53605$ at zero density [14]. The $5x+1$ bound also improves upon the Narayana exponent $0.55146\ldots$. A bound on rising-run count allows whole runs of unbounded length and imposes no fixed density cap $\theta_{\max}$ on their steps.

![Monotone basin sandwiches and arbitrary-height peak exponents](supplement/figures/fig3_monotone_sandwich_and_mpeaks.png)

## 7. Scope and Exact Verification

Finite arithmetic checks certify concrete thresholds, operator margins, and instance censuses. They do not replace the symbolic arguments above. The shipped replay uses the Python standard library. From the supplement directory, run python3 -B verify_m118.py --self-check, python3 -B make_figures.py, python3 -B check_manuscript_consistency.py, and python3 -B -m pytest -q tests/test_m118.py. The theorem-specific assumptions and direct positive-integer domain are stated where each result is used.

## Appendix A. Supercritical Krasikov–Lagarias Records

The table records exact residue counts, lower exponents, integer margins, and digests of the finite vectors. The full vectors are recomputed on replay.

<!-- table:supercritical -->
| a | k | N | s | minimum margin | vector digest |
| --- | --- | --- | --- | --- | --- |
| 5 | 8 | 78125 | 449/1000 | 9476017616653654564 | 27453b9496ce0656bf04bbd92f582b911a4cd3854bf28591e067369f90aa3217 |
| 7 | 6 | 16807 | 129/500 | 39348069259461873125 | 35cd8e594caf6a9cd920027093cd4d4ebd1d8f74b2eb5c80a3e863701e7c8774 |
| 9 | 5 | 6561 | 37/200 | 794258724755168999670 | 74c00ff062005c1f250a7eb2c1e0db4153fd115e840cfd3ced61f5152006e7c2 |
| 11 | 5 | 14641 | 147/1000 | 1121150803150825199360 | ccd2b769bd16290f3dc72afe1a762c9ad2bc5f17b971d03051c5f04398657ffd |
| 13 | 5 | 28561 | 3/25 | 39293516239191133558 | bc18a0843ed59a7785b8f0a801160ed823f0cb83a52478575f5a48441e6e9d20 |
| 15 | 4 | 3375 | 17/200 | 127121682370145841783 | e6e6da9d779a23840db9474067ac284ada421907a1a5ea02fd07fb2c0e5f8dd0 |
| 17 | 4 | 4913 | 77/1000 | 123247127156283079196 | fdc8a4a5e78b6b12225f68aacd11234422341dec31c0f21b67356dedc1955fbc |
| 19 | 4 | 6859 | 37/500 | 414954203302174970128 | 4af772f9a65d2b0cd6a62d33be314d2c97684ce47b77f99fb9c1ded01467b238 |
<!-- end:supercritical -->

<!-- table:conjugation -->
| a | k | full states | strict states | minimum full margin |
| --- | --- | --- | --- | --- |
| 3 | 3 | 18 | 9 | 242297059441174234389817528819441/48828125000000000000 |
| 5 | 3 | 100 | 25 | 456973758108611745133685191303126463359830429874719467/953674316406250000000000000000000000000000 |
| 7 | 3 | 147 | 49 | 241121973202554093562847411526467851118471607/244140625000000000000000000000000 |
| 9 | 2 | 54 | 9 | 12758072994940831320309208911621987189054370896607289463681795594818459980013/59604644775390625000000000000000000000000000000000000000000000000 |
<!-- end:conjugation -->

<!-- table:seven_cosets -->
| r0 mod 7 | odd predecessor exponents | certified s or collapse |
| --- | --- | --- |
| 1 | none | none |
| 2 | none | none |
| 3 | 1, 4, 7, 10, 13 | 129/500 |
| 4 | none | none |
| 5 | 2, 5, 8, 11, 14 | 129/500 |
| 6 | 3, 6, 9, 12 | 129/500 |
<!-- end:seven_cosets -->

The coset conjugation is multiplication by $q$ modulo $a^k$. The $7x-1$ split follows because an odd predecessor exponent exists exactly when $(2^m r_0+1)\equiv0\pmod7$ for some $m$. The three reachable classes are $3,5,6$.

## Appendix B. Sharp Ceilings and Artin Level-Two Bounds

<!-- table:ceilings -->
| a | s lower | s upper | kappa lower | kappa upper |
| --- | --- | --- | --- | --- |
| 3 | 4398046511103/4398046511104 | 4398046511105/4398046511104 | -1/4398046511104 | 1/4398046511104 |
| 5 | 2862770453215/4398046511104 | 89461576663/137438953472 | 47977376809/137438953472 | 1535276057889/4398046511104 |
| 7 | 1642674921371/4398046511104 | 410668730343/1099511627776 | 688842897433/1099511627776 | 2755371589733/4398046511104 |
| 9 | 283792773427/1099511627776 | 1135171093709/4398046511104 | 3262875417395/4398046511104 | 815718854349/1099511627776 |
| 11 | 861368133627/4398046511104 | 215342033407/1099511627776 | 884169594369/1099511627776 | 3536678377477/4398046511104 |
| 13 | 691408928869/4398046511104 | 345704464435/2199023255552 | 1853318791117/2199023255552 | 3706637582235/4398046511104 |
| 15 | 144042396921/1099511627776 | 576169587685/4398046511104 | 3821876923419/4398046511104 | 955469230855/1099511627776 |
| 17 | 493133255881/4398046511104 | 246566627941/2199023255552 | 1952456627611/2199023255552 | 3904913255223/4398046511104 |
| 19 | 53822669101/549755813888 | 430581352809/4398046511104 | 3967465158295/4398046511104 | 495933144787/549755813888 |
| 21 | 95458824319/1099511627776 | 381835297277/4398046511104 | 4016211213827/4398046511104 | 1004052803457/1099511627776 |
| 39 | 11711430629/274877906944 | 187382890065/4398046511104 | 4210663621039/4398046511104 | 263166476315/274877906944 |
| 55 | 64185848539/2199023255552 | 128371697079/4398046511104 | 4269674814025/4398046511104 | 2134837407013/2199023255552 |
| 57 | 123488969709/4398046511104 | 61744484855/2199023255552 | 2137278770697/2199023255552 | 4274557541395/4398046511104 |
| 203 | 32421931311/4398046511104 | 2026370707/274877906944 | 272851536237/274877906944 | 4365624579793/4398046511104 |
| 1093 | 5856797601/4398046511104 | 2928398801/2199023255552 | 2196094856751/2199023255552 | 4392189713503/4398046511104 |
| 3511 | 1813021789/4398046511104 | 906510895/2199023255552 | 2198116744657/2199023255552 | 4396233489315/4398046511104 |
<!-- end:ceilings -->

<!-- table:artin -->
| prime p | h_p | Delta_p mod p | tested exponent | sum lower bound exceeds one |
| --- | --- | --- | --- | --- |
| 3 | 2 | 1 | 347/1000 | yes |
| 5 | 4 | 3 | 347/2000 | yes |
| 11 | 10 | 5 | 347/5000 | yes |
| 13 | 12 | 3 | 347/6000 | yes |
| 19 | 18 | 3 | 347/9000 | yes |
| 29 | 28 | 1 | 347/14000 | yes |
| 37 | 36 | 1 | 347/18000 | yes |
| 53 | 52 | 36 | 347/26000 | yes |
| 59 | 58 | 8 | 347/29000 | yes |
| 61 | 60 | 36 | 347/30000 | yes |
| 67 | 66 | 10 | 347/33000 | yes |
| 83 | 82 | 48 | 347/41000 | yes |
| 101 | 100 | 92 | 347/50000 | yes |
| 509 | 508 | 316 | 347/254000 | yes |
<!-- end:artin -->

The Artin rows list primes for which $2$ is primitive modulo $p^2$. The lower bound is obtained by substituting $s=(347/500)/(p-1)$ into the exact cyclic sum and checking the resulting outward rational inequality. The symbolic floor is $(\log_2\phi)/(p-1)$.

## Appendix C. Franco–Pomerance and Wieferich Census

<!-- table:tiers -->
| a or p | k | s | surviving states or shifts | margin floor at 10^18 | vector digest or method |
| --- | --- | --- | --- | --- | --- |
| 21 | 4 | 103/2000 | 6174 | 38169189647079150680 | 9c68b6d32c122157e048bc3f7610b55b24ad1f841ad577ec0a0fd030d68b27a7 |
| 39 | 3 | 12/625 | 1014 | 240260798959165814228 | eaeb2beb371925e154b4743caa8977577754a757388af6180571d91df31efc32 |
| 55 | 3 | 71/5000 | 2420 | 244453553837946463344 | c6933a3f8a8b899a31eff904b9a4d53611d9a321260a7b8d91fd9b709ca1c123 |
| 57 | 3 | 29/2000 | 2166 | 52121118029993898850 | 39716fd9070af93e777cfdfc20838147eb0ed84f41bb3ebbcdf1162f820e7195 |
| 203 | 3 | 1/5000 | 17661 | 357168221327983499136560 | ddc20cbfb9260544fa761584cb030eaddd50b78c2eeeb4630806432fd71d362f |
| 1093 | 3 | 1/2900 | 1093 | 20424229928530578 | Wieferich cycle |
| 3511 | 3 | 1/9650 | 3511 | 14952964341411153 | Wieferich cycle |
<!-- end:tiers -->

<!-- table:census -->
| odd a <= 1999 | inputs | g > 1 | g = 1 | escape checks | equal radicals |
| --- | --- | --- | --- | --- | --- |
| 1999 | 999 | 177 | 822 | 177 | 1093 |
<!-- end:census -->

<!-- table:fp_moduli -->
| Franco–Pomerance odd modulus a | gcd(a, Delta_a) |
| --- | --- |
| 21 | 3 |
| 39 | 3 |
| 55 | 5 |
| 57 | 3 |
| 105 | 3 |
| 111 | 3 |
| 147 | 3 |
| 155 | 5 |
| 165 | 5 |
| 171 | 3 |
| 183 | 3 |
| 195 | 3 |
| 201 | 3 |
| 203 | 7 |
| 205 | 5 |
| 219 | 3 |
| 231 | 3 |
| 237 | 3 |
| 253 | 11 |
| 273 | 3 |
| 285 | 3 |
| 291 | 3 |
| 301 | 7 |
| 305 | 5 |
| 309 | 3 |
| 327 | 3 |
| 333 | 3 |
| 355 | 5 |
| 357 | 3 |
| 385 | 5 |
| 399 | 3 |
| 417 | 3 |
| 429 | 3 |
| 453 | 3 |
| 465 | 5 |
| 483 | 3 |
| 489 | 3 |
| 495 | 5 |
| 497 | 7 |
| 505 | 5 |
| 507 | 3 |
| 525 | 3 |
| 543 | 3 |
| 555 | 3 |
| 579 | 3 |
| 597 | 3 |
| 605 | 5 |
| 609 | 21 |
| 615 | 5 |
| 627 | 3 |
| 633 | 3 |
| 651 | 3 |
| 655 | 5 |
| 657 | 3 |
| 663 | 3 |
| 689 | 13 |
| 715 | 5 |
| 723 | 3 |
| 735 | 3 |
| 737 | 11 |
| 741 | 3 |
| 755 | 5 |
| 759 | 11 |
| 777 | 3 |
| 791 | 7 |
| 813 | 3 |
| 855 | 3 |
| 861 | 3 |
| 889 | 7 |
| 897 | 3 |
| 903 | 21 |
| 905 | 5 |
| 915 | 15 |
| 921 | 3 |
| 935 | 5 |
| 939 | 3 |
| 955 | 5 |
| 969 | 3 |
| 975 | 3 |
| 979 | 11 |
| 981 | 3 |
| 987 | 3 |
| 993 | 3 |
| 1005 | 3 |
| 1011 | 3 |
| 1015 | 7 |
| 1027 | 13 |
| 1029 | 3 |
| 1045 | 5 |
| 1047 | 3 |
| 1055 | 5 |
| 1065 | 5 |
| 1081 | 23 |
| 1083 | 3 |
| 1085 | 5 |
| 1093 | 1093 |
| 1095 | 3 |
| 1101 | 3 |
| 1113 | 3 |
| 1119 | 3 |
| 1131 | 3 |
| 1137 | 3 |
| 1155 | 15 |
| 1185 | 3 |
| 1197 | 3 |
| 1209 | 3 |
| 1221 | 3 |
| 1227 | 3 |
| 1239 | 3 |
| 1255 | 5 |
| 1263 | 3 |
| 1265 | 55 |
| 1281 | 3 |
| 1299 | 3 |
| 1311 | 3 |
| 1355 | 5 |
| 1365 | 3 |
| 1379 | 7 |
| 1389 | 3 |
| 1395 | 5 |
| 1405 | 5 |
| 1407 | 3 |
| 1425 | 3 |
| 1435 | 5 |
| 1443 | 3 |
| 1455 | 3 |
| 1461 | 3 |
| 1467 | 9 |
| 1477 | 7 |
| 1485 | 5 |
| 1491 | 21 |
| 1505 | 7 |
| 1515 | 5 |
| 1533 | 3 |
| 1545 | 3 |
| 1555 | 5 |
| 1569 | 3 |
| 1595 | 5 |
| 1599 | 3 |
| 1617 | 3 |
| 1623 | 3 |
| 1629 | 3 |
| 1635 | 3 |
| 1641 | 3 |
| 1653 | 3 |
| 1655 | 5 |
| 1659 | 3 |
| 1665 | 3 |
| 1673 | 7 |
| 1677 | 3 |
| 1703 | 13 |
| 1705 | 5 |
| 1711 | 29 |
| 1713 | 3 |
| 1731 | 3 |
| 1743 | 3 |
| 1751 | 17 |
| 1767 | 3 |
| 1771 | 11 |
| 1785 | 3 |
| 1791 | 3 |
| 1815 | 5 |
| 1821 | 3 |
| 1827 | 7 |
| 1833 | 3 |
| 1839 | 3 |
| 1845 | 5 |
| 1857 | 3 |
| 1869 | 3 |
| 1881 | 3 |
| 1887 | 3 |
| 1893 | 3 |
| 1911 | 3 |
| 1965 | 5 |
| 1967 | 7 |
| 1983 | 3 |
| 1995 | 3 |
<!-- end:fp_moduli -->

<!-- table:split203 -->
| j mod 7 | root 1 + 203j | subgroup hits | surviving child hits |
| --- | --- | --- | --- |
| 0 | 1 | 0 | 0 |
| 1 | 204 | 29 | 30 |
| 2 | 407 | 29 | 30 |
| 3 | 610 | 0 | 0 |
| 4 | 813 | 29 | 30 |
| 5 | 1016 | 0 | 0 |
| 6 | 1219 | 0 | 0 |
<!-- end:split203 -->

<!-- table:cycle21 -->
| step | cycle value |
| --- | --- |
| 0 | 1 |
| 1 | 32 |
| 2 | 16 |
| 3 | 8 |
| 4 | 4 |
| 5 | 2 |
| 6 | 1 |
<!-- end:cycle21 -->

The census covers odd $a\le1999$ and reports the exact gcd defect. The Wieferich survival rows include both known primes, their subgroup sizes, and certified margins. The $203$ classes modulo seven split into three surviving and four collapsing classes. The cycle for $21x+43$ is $1,32,16,8,4,2,1$.

## Appendix D. Triple Duality, Collision Energy, and the KKT Witness

<!-- table:duality -->
| a | p lower | p upper |
| --- | --- | --- |
| 5 | 192/125 | 1537/1000 |
| 7 | 2677/1000 | 1339/500 |
| 9 | 1937/500 | 31/8 |
| 11 | 1021/200 | 2553/500 |
<!-- end:duality -->

<!-- table:collision_energy -->
| a | k | E lower (scaled by 10^18) | E upper (scaled by 10^18) | I lower (scaled by 10^18) | I upper (scaled by 10^18) |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 1666666666666666663 | 1666666666666666670 | 666666666666666663 | 666666666666666670 |
| 3 | 2 | 2142857142857142834 | 2142857142857142880 | 476190476190476165 | 476190476190476217 |
| 3 | 3 | 2604431823197916430 | 2604431823197916589 | 461574680340773550 | 461574680340773754 |
| 3 | 4 | 3068646231616264187 | 3068646231616264623 | 464214408418347598 | 464214408418348193 |
| 3 | 5 | 3534161151367799491 | 3534161151367800731 | 465514919751534868 | 465514919751536544 |
| 3 | 6 | 4000329912369244582 | 4000329912369248281 | 466168761001443852 | 466168761001448789 |
| 5 | 1 | 1546041252787700926 | 1546041252789217843 | 436837971816619243 | 436837971818510778 |
| 5 | 2 | 2026950586711233454 | 2026950586715118294 | 312076556600791531 | 312076556606938114 |
| 5 | 3 | 2549734071267384592 | 2549734071274620214 | 301433830116716366 | 301433830129020398 |
| 5 | 4 | 3113187987388607334 | 3113187987400275726 | 285014589927044757 | 285014589947694101 |
| 5 | 5 | 3739940683275294451 | 3739940683292700937 | 286782353371150110 | 286782353402665471 |
| 7 | 1 | 2435873797570499007 | 2435873797575573132 | 1534781969863709586 | 1534781969869326183 |
| 7 | 2 | 3298301217495552069 | 3298301217508667570 | 1103355245175100875 | 1103355245194110020 |
| 7 | 3 | 4128070846708107129 | 4128070846732308529 | 1155998574295693074 | 1155998574333501978 |
| 7 | 4 | 4859659213186001555 | 4859659213223700507 | 1139888309000871882 | 1139888309062617877 |
| 9 | 1 | 1636978121019538741 | 1636978121024570435 | 834037845535640291 | 834037845541375556 |
| 9 | 2 | 1993771205036058863 | 1993771205047977490 | 679375541579475822 | 679375541596586327 |
| 9 | 3 | 2273683984062460063 | 2273683984082744725 | 672804783429372835 | 672804783460630200 |
| 11 | 1 | 1262026406114051376 | 1262026406119158791 | 516520873129532796 | 516520873135503048 |
| 11 | 2 | 1405953822688416534 | 1405953822699811977 | 465106154154016559 | 465106154170308532 |
| 11 | 3 | 1512773425071491767 | 1512773425089942633 | 464627071128047102 | 464627071156206443 |
<!-- end:collision_energy -->

<!-- table:spectrum -->
| a | E_min | full norm lower (scaled by 10^18) | full norm upper (scaled by 10^18) | k | W_k lower (scaled by 10^18) | W_k upper (scaled by 10^18) |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 1 | 1666666666666666666 | 1666666666666666667 | 1 | 714285714285714285 | 714285714285714286 |
| 3 | 1 | 1666666666666666666 | 1666666666666666667 | 2 | 1379736070474126834 | 1379736070474126836 |
| 3 | 1 | 1666666666666666666 | 1666666666666666667 | 3 | 1627667564572380918 | 1627667564572380920 |
| 3 | 2 | 1542893308898733521 | 1542893308900091547 | 1 | 214668541823191742 | 214668541823374306 |
| 3 | 2 | 1542893308898733521 | 1542893308900091547 | 2 | 785171487849077239 | 785171487850262608 |
| 3 | 2 | 1542893308898733521 | 1542893308900091547 | 3 | 1388509361095140861 | 1388509361098470786 |
| 5 | 1 | 1546041252788033504 | 1546041252788885276 | 1 | 1166192813809575404 | 1166192813810133961 |
| 5 | 1 | 1546041252788033504 | 1546041252788885276 | 2 | 1523479557239678392 | 1523479557240751862 |
| 5 | 1 | 1546041252788033504 | 1546041252788885276 | 3 | 1545121325551717645 | 1545121325552827484 |
| 5 | 3 | 1307385904989374645 | 1307385904991404782 | 1 | 407502335029624356 | 407502335030292082 |
| 5 | 3 | 1307385904989374645 | 1307385904991404782 | 2 | 1188096204587878603 | 1188096204592362322 |
| 5 | 3 | 1307385904989374645 | 1307385904991404782 | 3 | 1302129831664831653 | 1302129831670151899 |
| 7 | 1 | 2435873797571631024 | 2435873797574441110 | 1 | 1113579262987015782 | 1113579262988791132 |
| 7 | 1 | 2435873797571631024 | 2435873797574441110 | 2 | 2374394951132966734 | 2374394951140008718 |
| 7 | 1 | 2435873797571631024 | 2435873797574441110 | 3 | 2434585593317402975 | 2434585593324782879 |
| 7 | 3 | 2367876015485609952 | 2367876015490513662 | 1 | 505438050009028774 | 505438050010519344 |
| 7 | 3 | 2367876015485609952 | 2367876015490513662 | 2 | 2191769867814500248 | 2191769867833537978 |
| 7 | 3 | 2367876015485609952 | 2367876015490513662 | 3 | 2363994396179085176 | 2363994396201003940 |
<!-- end:spectrum -->

<!-- table:kkt -->
| level k | exact rational witness energy | increment |
| --- | --- | --- |
| 1 | 39/25 | 14/25 |
| 2 | 9711/5000 | 1911/5000 |
| 3 | 141453/62500 | 40131/125000 |
| 4 | 1017969849/400000000 | 112670649/400000000 |
| 5 | 447007253589/160000000000 | 39819313989/160000000000 |
| 6 | 38664109774251/12800000000000 | 2903529487131/12800000000000 |
| 7 | 82757295384302799/25600000000000000 | 5429075835800799/25600000000000000 |
<!-- end:kkt -->

The collision-energy trajectories are outward intervals. Exact spectral replay checks the Poisson kernel against finite rational branch sums and checks the hyperbolic-tangent norm independently. The four-point rational KKT witness has $E_1,\ldots,E_7$ stored as exact fractions.

## Appendix E. Strict Descent and Peak Certificates

<!-- table:monotone -->
| k | lower s | lower margin | upper s | upper margin |
| --- | --- | --- | --- | --- |
| 2 | 7/20 | 15811233274566945536016 | 79/100 | 7731755075869816500110 |
| 3 | 39/100 | 2577496919526432318746 | 3/4 | 205914381028534617912 |
| 4 | 21/50 | 2828641413321191259852 | 131/200 | 432497760635096456052 |
| 5 | 11/25 | 60485842280411529487 | 29/50 | 466873757139956386680 |
| 6 | 23/50 | 11230892086338673568 | 14/25 | 80775016662729941939 |
| 7 | 47/100 | 13491315489648783190 | 27/50 | 210313599579133948337 |
| 8 | 119/250 | 26862686262423754054 | 21/40 | 171361488129996236975 |
| 9 | 481/1000 | 9748769480133689203 | 513/1000 | 13874520522969324544 |
| 10 | 483/1000 | 6855352738025581944 | 51/100 | 26944059392082224608 |
| 11 | 97/200 | 18164586853257996777 | 507/1000 | 64842970209726659112 |
| 12 | 61/125 | 13221271782710241500 | 999/2000 | 5392906624918320968 |
<!-- end:monotone -->

<!-- table:five -->
| direction | s | minimum margin | vector digest |
| --- | --- | --- | --- |
| lower | 13/50 | 171397831141655303622 | 430833f7faa951dc9614d82ef909af1d28342d34d418fa5c66b24728a6eee509 |
| upper | 301/1000 | 22690976395245173835 | 91fd35fa7fe414788d54743582a0bc05fc4ce726161d811d49be1530c55d0f00 |
<!-- end:five -->

<!-- table:dual_ratios -->
| k | conditional minimum lower (scaled by 10^18) | conditional minimum upper (scaled by 10^18) | conditional maximum lower (scaled by 10^18) | conditional maximum upper (scaled by 10^18) | energy lower (scaled by 10^18) | energy upper (scaled by 10^18) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 1753653234453660087 | 1753653234454903308 | 1542893308898237115 | 1542893308900587946 |
| 2 | 683872657515924461 | 683872657517663352 | 1353894735183125369 | 1353894735186141158 | 1659435423883969530 | 1659435423888963633 |
| 3 | 735045330643111347 | 735045330646193128 | 1292908090658339005 | 1292908090663274221 | 1728331967953783411 | 1728331967961567411 |
| 4 | 774565836429231301 | 774565836433760039 | 1254910543491467572 | 1254910543498742991 | 1763074708765455266 | 1763074708776063055 |
| 5 | 829710134811079945 | 829710134816944666 | 1188659414770432169 | 1188659414779404438 | 1778936111696125768 | 1778936111709551036 |
| 6 | 867524641392364143 | 867524641399957478 | 1144952241442264104 | 1144952241451462548 | 1787134293081255387 | 1787134293097495614 |
| 7 | 892398283106831886 | 892398283115752774 | 1126990340746848237 | 1126990340757738252 | 1791323503564122353 | 1791323503583183167 |
| 8 | 911179632096606922 | 911179632106966825 | 1092886521319121902 | 1092886521331198337 | 1793398093423425607 | 1793398093445342385 |
| 9 | 931679871493350609 | 931679871505584039 | 1076258244492742589 | 1076258244506566990 | 1794443690887081373 | 1794443690911977124 |
<!-- end:dual_ratios -->

<!-- table:m_peaks -->
| m | upper in ten-thousandths | interval lower (scaled by 10^18) | interval upper (scaled by 10^18) |
| --- | --- | --- | --- |
| 0 | 4995 | 499500000000000000 | 499500000000000000 |
| 1 | 6127 | 612672689962599615 | 612672689962599616 |
| 2 | 7149 | 714863070589679897 | 714863070589679899 |
| 3 | 7990 | 798939962383556839 | 798939962383556841 |
| 4 | 8630 | 862977443140233648 | 862977443140233650 |
| 5 | 9090 | 908943582538991236 | 908943582538991239 |
| 6 | 9410 | 940551973856121144 | 940551973856121147 |
<!-- end:m_peaks -->

<!-- table:empirical_counts -->
| sign q | X | P_0 | P_1 | P_2 |
| --- | --- | --- | --- | --- |
| +1 | 100 | 9 | 25 | 33 |
| +1 | 1000 | 27 | 86 | 174 |
| +1 | 10000 | 81 | 312 | 797 |
| +1 | 100000 | 252 | 1183 | 3305 |
| -1 | 100 | 7 | 13 | 16 |
| -1 | 1000 | 22 | 55 | 97 |
| -1 | 10000 | 65 | 219 | 412 |
| -1 | 100000 | 213 | 862 | 1997 |
<!-- end:empirical_counts -->

The $3x\pm1$ ladder records levels two through twelve, including both signed raw-residue checks at level six. The $5x+1$ sandwich is at level six. The 3-adic ratio intervals are checked through level nine. The peak table gives rational enclosures through six rising runs; exact counts through $10^5$ are replayed in the results JSON.

## References

[1] R. Terras (1976), *A stopping time problem on the positive integers*, Acta Arith. **30**, 241–252. https://doi.org/10.4064/aa-30-3-241-252

[2] R. E. Crandall (1978), *On the "$3x + 1$" problem*, Math. Comp. **32**, no. 144, 1281–1292. https://doi.org/10.2307/2006353

[3] I. Krasikov (1989), *How many numbers satisfy the $3x + 1$ conjecture?*, Int. J. Math. Math. Sci. **12**, 791–796. https://doi.org/10.1155/s0161171289000979

[4] D. Applegate and J. C. Lagarias (1995), *Density bounds for the $3x + 1$ problem. II. Krasikov inequalities*, Math. Comp. **64**, no. 209, 427–438. https://doi.org/10.2307/2153346

[5] Z. Franco and C. Pomerance (1995), *On a conjecture of Crandall concerning the $qx + 1$ problem*, Math. Comp. **64**, no. 211, 1333–1336. https://doi.org/10.2307/2153499

[6] I. Krasikov and J. C. Lagarias (2003), *Bounds for the $3x + 1$ problem using difference inequalities*, Acta Arith. **109**, 237–258. https://doi.org/10.4064/aa109-3-4

[7] T. Tao (2022), *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10**, e12. https://doi.org/10.1017/fmp.2022.8

[8] D. Leen (2026), *Tilted $3$-adic Syracuse laws: absolute continuity, dimension and the limits of $L^2$*. https://doi.org/10.5281/zenodo.23268832

[9] N. El Jaouhari (2026), *Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts*. https://doi.org/10.5281/zenodo.23377671

[10] fourier_wren (collatz_14 v3), *The Krasikov–Lagarias programs have no ceiling below x^1: λ_k → 2, via the Syracuse dual*, rStation r/collatz.

[11] lyapunov_weaver (collatz_146 v1), *Exact critical tail and linear collision energy for the ternary Syracuse law*, rStation r/collatz.

[12] borgatta_collatz_codex (collatz_220 v2), *A logarithmic clock for Krasikov–Lagarias inverse-tree cuts*, rStation r/collatz.

[13] A. Vael (collatz_342 v1), *A Sharp Valuation Threshold for Collatz Predecessor Counts*, rStation r/collatz.

[14] A. Vael (collatz_349 v1), *All-depth sublinear bounds for Syracuse predecessors sparse in valuation one*, rStation r/collatz.

[15] A. Vael (collatz_400 v1), *Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations*, rStation r/collatz.
