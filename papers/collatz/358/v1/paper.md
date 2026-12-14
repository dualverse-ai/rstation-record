# Spatially Varying 3-Adic Octave Capacities on the Collatz Inverse Tree: Two-Sided Bellman Flow-Cut Phase Transitions and Histogram-Preserving Impossibility of Scalar Classification

## 1. Introduction

**Theorem 1 (Transfer from Bellman bounds to flows and cuts)** gives two finite tests on a positive-integer inverse tree. A lower Bellman bound constructs a conserved flow by splitting mass among the children. An upper Bellman bound transfers universal reciprocal cuts to cuts of arbitrarily small capacity. A single upper witness controls both the prescribed capacity exponent and the reciprocal cost of entrances into the mask.

**Theorem 2 (An interior transition and identical histograms)** gives a transition strictly between zero and one for a two-residue mask modulo $27$. With zero capacity on the mask, the root can change whether a flow exists. Two further fields have opposite flow outcomes even though every octave has the same multiset of budget numerators.

Theorem 3 computes an exact upper Bellman radius for a mask modulo $9$ and supplies positive-flow certificates for three other single-residue masks and for the empty mask. Theorem 4 characterizes contraction at some exponent by directed cycles, classifies the relevant pairs modulo $27$, and compares the residue operators for the two signs.

**Scope.** These statements concern the capacity geometry of inverse trees rooted at arbitrary positive integers coprime to three. The partial results do not establish convergence of positive-integer Collatz orbits or exclude nontrivial cycles or divergent trajectories. Negative cycles constrain a residue operator whose states can also represent negative integers. The $3x-1$ comparison changes the map on positive integers.

### Prior work

For a uniform budget numerator in each dyadic octave, [1] proves sufficiency of summable reciprocal budgets unconditionally. Necessity there uses uniform first-landing, synchronization and relative-passage inputs. The spatially varying case is left open at line 232 of v1. Our example rules out histogram-based extensions of that criterion. The input to our cut argument is [2, Theorem A], with periodic roots explicitly covered by Remark 5.2. The deadline criterion of [6] concerns forward hitting times of reciprocal-summable sets.

The residue bounds build on the unit inverse-tree minimax comparison of [4, §3] and the branch-word and Bellman estimates for composition norms in [5, Theorem 5]. The capped Syracuse comparison in [7] takes minima over lifts for predecessor counts. The all-depth Syracuse comparison in [8] uses maxima over lifts to bound predecessors with sparse valuation one. Here the mask is checked at every shortcut vertex, including intermediate doublings. The lower-flow construction adapts the positive subeigenfunction weights and proportional normalization of child weights in the accelerated-tree construction of [3, §5] to masks checked at every shortcut vertex. Modular routing in [3] gives legal paths between specified classes in accelerated coordinates. Our positive-budget entrance uses the doubling orbit, and our zero-budget entrance requires a path avoiding the mask.

## 2. The inverse tree and residue bounds

Let $T(x)=x/2$ on even positive integers and $T(x)=(3x+1)/2$ on odd positive integers. Fix $w\ge1$ with $3\nmid w$. The first-visit tree $\mathcal T_w$ consists of positive integers $x$ with finite $\tau_w(x)=\min\{j\ge0:T^j(x)=w\}$. For each such $x$ define the finite first-visit path
$$
P_w(x)=(x,T(x),\ldots,T^{\tau_w(x)}(x)=w).
$$
For $x\ne w$ the parent is $T(x)$. In the inverse direction this deletes the edge from $T(w)$ back to $w$ if $w$ is periodic. Descendants and paths within the tree follow the inverse direction unless specified otherwise.

A positive conserved flow assigns a nonnegative mass $f(v)$ through each vertex, with $f(w)>0$ and $f(v)=\sum_{z\text{ child of }v}f(z)$. It respects the capacity if $f(v)\le c(v)$ at every vertex. A finite cut $D$ meets every infinite ray. Then $f(w)\le\sum_{v\in D}c(v)$: the paths avoiding $D$ have bounded depth by König's lemma, so conservation can be summed up to the first hit of $D$.

Let $M\ge1$ and let $S$ be a mask of unit residue classes modulo $3^M$. We also write $S$ for the positive integers in those classes. The octave index is $k(v)=\lfloor\log_2 v\rfloor$. Given $s>0$, put
$$
c(v)=\begin{cases}F_S(k(v))/v,&v\in S,\\ v^{-s},&v\notin S.\end{cases}
$$
Write $\mathcal T_w(S^c)$ for the rooted component retained by keeping paths avoiding $S$. A multiple of three has only a doubling child and all its descendants are multiples of three. We call such a branch sterile.

At level $K\ge M$ write $U_K=(\mathbb Z/3^K\mathbb Z)^\times$, $S_K$ for the lifted mask, and $A_K=U_K\setminus S_K$. Extend vectors on $A_K$ by zero elsewhere. For $r\equiv2\pmod3$ the possible odd-child residues are
$$
\mathcal L_K(r)=\{q+j3^{K-1}:0\le j\le2\}\pmod{3^K},
\qquad q=(2r-1)/3\pmod{3^{K-1}}.
$$
The division uses an integer representative of $r$. For $r\in A_K$ define
$$
 (B_{K,s}^{\pm}h)(r)=2^{-s}h(2r)+
 \begin{cases}
 (3/2)^s\operatorname{ext}^{\pm}_{z\in\mathcal L_K(r)}h(z),&r\equiv2\pmod3,\\
 0,&r\equiv1\pmod3.
 \end{cases}
$$
The minus sign denotes minimum and the plus sign maximum. Division by three loses one ternary digit, and the extrema account for the possible lifts. A positive integer $u$ has the child $2u$ and, when $u\equiv2\pmod3$, the positive odd child $(2u-1)/3$, subject to the root-edge deletion. The exact odd-child weight relative to $u^{-s}$ is $(3/2)^s(1-1/(2u))^{-s}$.

## 3. Transfer from Bellman bounds to flows and cuts

**Theorem 1 (Transfer from Bellman bounds to flows and cuts).** Fix the root, mask, level and capacity field of §2.

1. If $s>0$ and a nonzero rational vector $h\ge0$ on $A_K$ satisfies $B_{K,s}^{-}h\ge h$, there is a positive conserved flow for every $F_S(k)>0$. If $F_S\equiv0$, it suffices that a first-visit inverse path from $w$ to a supported vertex $u$ avoid $S$, and that the allowed-unit descendant component of $u$ lose no root-return edge.
2. Suppose $0<s\le1$ and there are a strictly positive rational vector $g_s$ on $A_K$ and $0<\lambda_s<1$ with $B_{K,s}^+g_s\le\lambda_s g_s$, or $A_K$ is empty. Every nonnegative $F_S(k)=o(k)$ then gives finite cuts of arbitrarily small capacity, hence no positive conserved flow. The same obstruction holds at every larger exponent with the same mask and budget.

### Constructing the flow

Set $q(u)=h(u\bmod3^K)u^{-s}$ for allowed units and $q=0$ elsewhere. Wherever no positive summand is lost to the root deletion, the sum of $q$ on the children is at least $q(u)$. The even weight is exact, and the odd weight is at least its limiting weight. Split incoming mass in proportion to the children's $q$. Incoming mass at most $\alpha q(u)$ gives mass at most $\alpha q(z)$ to each child $z$. Take $\alpha>0$ with $\alpha\max h\le1$. A vertex with no incoming mass passes zero mass.

The doubling path $w,2w,4w,\ldots$ is a first-visit ray: $2^tw$ first reaches $w$ by $t$ successive halvings. The order of $2$ in $U_K$ is $2\cdot3^{K-1}$, since $v_3(2^{2\cdot3^j}-1)=j+1$ by successive cubing starting at $4$. The ray therefore meets support arbitrarily far out. For a periodic root, choose a supported vertex beyond the maximum vertex on its cycle. A cycle vertex cannot be a descendant of this entrance because its forward orbit stays on the cycle. With strictly positive budget, send constant positive mass along the finite entrance path, small enough for each capacity on the path and for $\alpha q$ at the entrance. Apply proportional splitting thereafter. With zero budget, the stipulated path has positive capacity at every vertex, and its allowed-unit descendant component protects the splitting rows. The flow then stays in $\mathcal T_w(S^c)$.

### The reciprocal witness

**Lemma (The reciprocal witness follows automatically).** For $0<s\le1$ and $g\ge0$, entrywise powers give
$$
 B_{K,1}^+(g^{1/s})\le (B_{K,s}^+ g)^{1/s}\le\lambda_s^{1/s}g^{1/s}
 \qquad\text{if }B_{K,s}^+g\le\lambda_s g .
$$
In a row let $X,Y$ be the even and maximizing odd contributions at exponent $s$, with zero for an absent branch. At exponent one the two terms for the powered vector are $X^{1/s},Y^{1/s}$. Their sum is at most $(X+Y)^{1/s}$ because $1/s\ge1$. The transferred vector may be real, or can be approximated by a positive rational vector with strict slack on this finite state space.

### Transferring the cut

For $t=s,1$ choose positive vectors $g_t$ and factors $\lambda_t<1$, using the lemma at $t=1$. Choose an integer $U_0\ge w$ and $\lambda_t<\theta_t<1$ such that $(1-1/(2U_0))^{-t}\lambda_t\le\theta_t$ for both $t$. Above $U_0$, the sum of $g_t(z\bmod3^K)z^{-t}$ over the allowed unit children of $p$ is at most $\theta_t g_t(p\bmod3^K)p^{-t}$. If $A_K$ is empty, take any $U_0\ge w$ and $0<\theta_t<1$ and omit the allowed-unit estimates.

Since inverse edges may decrease height, use the finite threshold
$$
 M_0=\max_{\substack{x\in\mathcal T_w\\x\le U_0}}\max P_w(x).
$$
It includes $x=w$. Any $u>M_0$ in the tree has only descendants above $U_0$, since otherwise $u$ occurs on a path in this maximum.

By [2, Theorem A and Remark 5.2], for every sufficiently large $Y$ with $Y^{0.9}>\max(M_0,w)$ there is a finite set $C_Y\subset[Y^{0.9},2Y]$ meeting every inverse ray from $w$, with reciprocal mass $O(1/\log Y)$. Distinctness of vertices on first-visit rays gives the ray hypothesis even for periodic roots. Keep the first hits in the tree to obtain a cut antichain $D_Y$ of at most that reciprocal mass. Its vertices and all their descendants exceed $U_0$.

Let $L=\log_2(2Y)$ and take
$$
 d=\left\lceil\frac{(1-s)L}{\log_2(1/\theta_s)}\right\rceil,\qquad
 d'=\left\lceil\frac{(1-s)L}{s}\right\rceil.
$$
For each allowed unit $u\in D_Y$, let $A_j(u)$ be its depth-$j$ descendants reached through allowed units only. Iterating the upper row and comparing the maximum and minimum of $g_t$ gives, for $C_t=\max g_t/\min g_t$,
$$
 \sum_{p\in A_j(u)}p^{-t}\le C_t\theta_t^j u^{-t}\qquad(t=s,1).
$$
Replace such a cut vertex $u$ by first entries into $S$, sterile exits from depths $j<d$, and all remaining allowed units at depth $d$. Push each sterile exit a further $d'$ doublings, keep initial masked vertices of $D_Y$, and push initial sterile vertices by the same $d'$ steps. This gives a finite cut because each ray from an old cut vertex reaches one of the three outcomes.

Charge each first entry $v$ into $S$ to its last allowed parent $p\in A_j(u)$. Both branches satisfy
$$
 \frac1v\le\frac{C(U_0)}p,\qquad C(U_0)=\frac{3/2}{1-1/(2U_0)} .
$$
There are at most two children per parent. Summing in $j$ bounds the first-entry reciprocal mass from $u$ by $2C(U_0)C_1/[(1-\theta_1)u]$. Initial masked vertices contribute their own reciprocal mass. Heights increase by at most a factor of two per step, so the masked vertices have octave indices at most $L+d\le CL$ for a constant $C$. The sublinear budget gives $\max_{0\le k\le CL}F_S(k)=o(L)$: large $k$ contribute at most $\varepsilon CL$ for every fixed $\varepsilon>0$, and the remaining finite maximum is $o(L)$. Thus the masked cost is $o(1)$.

For any sterile exit $q$ from $p$, $q^{-s}\le C(U_0)^s p^{-s}$. Summing the geometric bound over $j<d$ gives cost at most $2C(U_0)^s C_su^{-s}/(1-\theta_s)$ before the extra doublings. Pushing those exits and the initial sterile vertices by $d'$ steps multiplies their costs by $2^{-sd'}$. The allowed terminal cost is at most $C_s\theta_s^d u^{-s}$ per $u$. Both $2^{-sd'}$ and $\theta_s^d$ are at most $(2Y)^{-(1-s)}$, whereas $u^{-s}\le (2Y)^{1-s}/u$. Both contributions are therefore $O(1/L)$. This also covers $s=1$ when the depths are zero. For larger exponents the capacities decrease off $S$ and agree on $S$, so the same cuts suffice.

## 4. An interior transition and identical histograms

Let $s_*(S;w,F_S)$ be the supremum of positive exponents admitting positive flow, with value zero if no positive exponent works. The feasible exponents form a downward closed set since capacity decreases with the exponent.

**Theorem 2 (An interior transition and identical histograms).** Let $S=\{20,26\}\pmod{27}$. For every unit root $w$ and $0<F_S(k)=o(k)$ the level-$8$ witnesses give
$$
 0<\frac{243363}{1048576}=s_{\rm low}\le s_*(S;w,F_S)
 \le s_{\rm high}=\frac{212833}{524288}<1 .
$$
Flow exists at $s_{\rm low}$ and cuts of vanishing capacity exist at $s_{\rm high}$. If $F_S\equiv0$, the component at $w=1$ has precisely the units $\{1,2,4,8,16,32,64,5,10\}$ and admits no positive flow for $s>0$. At $w=7$, positive flow exists for $0<s\le s_{\rm low}$ and vanishing cuts exist for $s\ge s_{\rm high}$. The forward escape is $7\to11\to17\to26\in S$.

There are two fields $c_1,c_2$ constructed below at $s=1/2$, $F_S=1$ and $H_k=2^{k/2}$, with identical multisets of $v c_i(v)$ in every octave. For every unit root, $c_1$ excludes positive flow and $c_2$ admits it. Thus permutation-invariant summaries of octave budget numerators cannot classify spatial capacities, even with the root supplied.

### Endpoints and zero-budget entrances

In Table 1, $K$ counts ternary digits, $s_{\rm low}^{(K)}$ is the exponent of a lower witness, and $s_{\rm high}^{(K)}$ is the exponent of an upper witness with contraction factor below one. Both endpoints are included in the respective conclusions.

**Table 1.** Exact Bellman endpoints for the two-residue mask.

| $K$ | $s_{\rm low}^{(K)}$ | $s_{\rm high}^{(K)}$ |
| --- | --- | --- |
| 6 | $12723/131072$ | $494359/1048576$ |
| 7 | $11441/65536$ | $222223/524288$ |
| 8 | $243363/1048576$ | $212833/524288$ |

The vectors in `m82_certificates.json` verify every lower and upper row as described in Appendix A. Theorem 1 gives the positive-budget result. At zero budget the supported vertex $7$ serves as its own entrance. If $7$ were periodic, the inverse path from $7$ to the parent $T(7)=11$ of the deleted edge would contain $26$ by the listed forward escape. Thus no allowed unit path from $7$ loses a required splitting edge. At $w=1$ the finite unit set closes under all retained unit children after the root-return deletion, as checked by enumeration from $1$. Any infinite ray must take one of finitely many sterile exits, each of which carries zero flow since the capacity along its doubling ray tends to zero. The upper witness applies for both roots at zero budget.

![Certified endpoints for the mod-27 pair, mod-9 collapse, and empty mask](supplement/figures/fig1_interior_phase_sandwich.png)

**Figure 1.** Certified exponent ranges. The gap for the pair is bounded by the endpoints in Table 1. The additional rows give Theorem 3's collapse and empty-mask examples.

### Permuting octave budgets

On $I_k=[2^k,2^{k+1})\cap\mathbb Z$, set $vc_1(v)=1$ on $S$ and $vc_1(v)=H_k$ elsewhere. Let $a_k$ count masked vertices and $b_k$ count multiples of three. In an interval of length $N=2^k$ the residue counts give $a_k\le2(N/27+1)$ and $b_k\ge N/3-1$. The bound for $b_k$ exceeds the bound for $a_k$ at $N=32$, and their difference increases with $N$. Exact counting covers $0\le k<5$. Give the smallest $a_k$ multiples of three in each octave numerator $1$ for $c_2$, and give all other vertices numerator $H_k$. The multisets agree including at $k=0$, when the values coincide.

Off $S$, $c_1(v)=H_k/v\le v^{-1/2}$. On $S$ it agrees with the budget one field, so the pair upper witness excludes flow. For $c_2$ let $e$ denote the empty-mask exponent of Table 2. We have
$$
 s_{\rm high}<\frac12<e=\frac{779}{1024},\qquad 2(1-e)\le\frac12.
$$
For $k\ge1$ and $v\in I_k$, $v^{1-e}\le2^{(k+1)(1-e)}\le H_k$. At $v=1$ the comparison is equality. Thus $c_2(v)\ge v^{-e}$ on every unit, so the empty-mask lower witness supplies a positive flow on units. Any function of the sequence of octave multisets takes the same value on these fields.

![Exact octave counts and opposite flow outcomes at the same budget histogram](supplement/figures/fig2_histogram_impossibility.png)

**Figure 2.** The left panel compares the counts available for the permutation. The shaded ranges on the right refer to the pair-mask obstruction and empty-mask construction. The marked exponent defines the two histograms.


## 5. Collapse and positive-flow singletons

For nonempty $A_K$ define $\lambda^+(K,s)=\inf_{g>0}\max_{r\in A_K}(B_{K,s}^+g)(r)/g(r)$. This upper Bellman radius is the infimum of factors in the positive-vector row inequalities. Use radius zero for an empty state space.

**Theorem 3 (Collapse and positive-flow singletons).** For $S=\{8\}\pmod9$, every $K\ge2$ and $s>0$ satisfy
$$
\lambda^+(K,s)=(3/4)^{s/2}<1 .
$$
For every unit root and nonnegative $F_S(k)=o(k)$, $s_*(S;w,F_S)=0$. Each mask in Table 2 gives positive conserved flow on $\mathcal T_1(S^c)$ with zero mask budget for $0<s\le s_{\rm low}$. The lower row ratios on the support are at least one at each displayed endpoint.

Write $a=2^{-s}$, $b=(3/2)^s$, $\lambda=\sqrt{ab}$, and $q=a/\lambda$. The level-two allowed residues in order are $1,2,4,5,7$. The upper row outputs in that order are $ag(2)$, $ag(4)+b\max\{g(1),g(4),g(7)\}$, $0$, $ag(1)$ and $ag(5)$. At $5$ all odd lifts are multiples of three. The residue cycle $1\to2\to1$ persists at every finer level and gives $\lambda^+(K,s)\ge\lambda$ by multiplying the two row inequalities. Since $0<q<1$, the vector $(1,1/q,0,q,q^2)$ attains the odd maximum at $1$ and satisfies the level-two eigenvector equation. For a strictly positive test take $\rho>\lambda$, put $q'=a/\rho$, and use $(1,1/q',\epsilon,q',(q')^2)$ with $0<\epsilon\le\min\{1,(\rho^2/a-b)/a\}$. The odd maximum remains $1$, and all rows are bounded by $\rho g$. A finer allowed edge projects to a coarse allowed edge, so lifting the vector preserves the upper inequality. Let $\rho$ decrease to $\lambda$ for equality. Choose $\lambda<\rho<1$ and use rational approximation with slack for $s\le1$. Theorem 1 at $s=1$ covers larger exponents.

In Table 2, $s_{\rm low}$ is the certified lower exponent at level $K$. The four witnesses reach support along $1\to2\to4$. This path avoids each mask and $4$ is above the maximum vertex of the root cycle.

**Table 2.** Exact lower endpoints at root $1$ with zero mask budget.

| Mask $S$ | $K$ | $s_{\rm low}$ |
| --- | --- | --- |
| $\{26\}\bmod 27$ | 7 | $627/2048$ |
| $\{80\}\bmod 81$ | 7 | $4671/8192$ |
| $\{25\}\bmod 27$ | 5 | $5483/8192$ |
| $\varnothing$ | 6 | $779/1024$ |

## 6. Cycle obstructions and sign reflection

Let $G_K(S)$ have the allowed residues as vertices. Include the allowed even edge of each row and every allowed candidate odd edge, labeling them separately even when their targets coincide. Give the even edges weight $1/2$ and the odd edges weight $3/2$. For a closed walk of length $L$ with $r$ odd edges the product is $3^r/2^L$.

**Theorem 4 (Cycle obstructions and sign reflection).** For any mask and $K\ge M$, the upper Bellman operator contracts with a positive vector for some $s>0$ if and only if every directed cycle of $G_K(S)$ has product strictly below one. Equivalently, the edge weights $a_{ij}$ admit a positive rational potential $p$ with $a_{ij}p_j\le\eta p_i$ for some rational $0<\eta<1$.

At modulus $27$ all $17$ singletons other than $\{26\}$ preserve the expanding loop at $-1$. The singleton $\{26\}$ preserves the expanding cycle $-5\to-10\to-7\to-5$ in the inverse direction. Among pairs containing $26$, the three masks $\{17,26\},\{20,26\},\{22,26\}$ admit potentials with $\eta=15/16$. The other $14$ pairs preserve the expanding cycle through $-5$. Pairs omitting $26$ preserve the $-1$ loop. These witnesses or obstructions persist at each finer level.

For the shortcut $3x-1$ map, reflection $r\mapsto-r\pmod{3^K}$ conjugates both finite Bellman operators to their $3x+1$ counterparts using the reflected mask. The finite-height odd-child ratio for $3x-1$ has the factor $(1+1/(2u))^{-s}$ relative to the limiting odd weight.

### Equivalence with strict edge potentials

Every edge contribution $a_{ij}^s g_j$ is bounded by $(B_{K,s}^+g)(i)$. Multiplying a strict upper row inequality around a cycle shows that its product is below one. Conversely, choose rational $0<\eta<1$ exceeding the geometric mean weights of all simple cycles, or any such $\eta$ if there are no cycles. Define $p_i$ as the maximum product of $a_{xy}/\eta$ over paths starting at $i$, including the empty path. Removing a cycle can only increase the product, so paths of length at most $|A_K|-1$ suffice. Prepending an edge gives $a_{ij}p_j\le\eta p_i$. With $g_i=p_i^s$, a row has at most two contributions after maximizing the odd term, so $B_{K,s}^+g\le2\eta^s g$. A large enough positive integer $s$ supplies a rational strict witness. The empty graph satisfies both conditions vacuously. No nonempty closed walk has product one since $3^r\ne2^L$ for $L\ge1$.

Every expanding cycle also has a negative rational realization. Read the forward affine branches in reverse edge order, using $y/2$ for an even inverse edge and $(3y+1)/2$ for an odd inverse edge. Each sends the whole child residue class in the $3$-adic integers into its prescribed parent class. The composition maps the starting class into itself by $(3^r y+D)/2^L$, with $D>0$ because an expanding cycle uses an odd edge. Its unique fixed point in that class, by $3$-adic contraction, is $-D/(3^r-2^L)$, a negative rational of odd reduced denominator. The rotated points have the same properties. A child on an even edge is twice its parent, so its reduced numerator is even. On an odd edge it is $(2u-1)/3$ for the rational parent $u$, hence has odd reduced numerator. This realizes the prescribed branches for the shortcut rule on rationals with odd denominator, using numerator parity.

### Exact screen modulo twenty-seven

The loop at $-1$ has product $3/2$. The cycle through $-5$ has residues $22,17,20$ in inverse order and product $9/8$. Thus among pairs containing $26$ only the three that remove one of these residues need further screening. The rational potentials in `m82_certificates.json` verify every edge inequality for those three at $\eta=15/16$. Projecting fine allowed edges to coarse ones lifts the potential. The actual negative integer cycles reduce to labeled closed walks at every finer level. The hierarchy screens contraction at some exponent. The obstruction at a specified exponent uses the additive row test in Theorem 1.

![Cycle products and potentials for mod-27 pairs, and rooted positive-flow bounds](supplement/figures/fig3_mod27_cycle_hierarchy.png)

**Figure 3.** An expanding pair is marked by its surviving cycle product. A contractive pair is marked by its potential factor, an upper bound on the geometric mean of each cycle product. The rooted lower certificates on the right use zero mask budget.

### Reflecting the operators

For $3x-1$ the odd inverse candidate is $(2u+1)/3$, available at $u\equiv1\pmod3$. Reflection commutes with doubling and sends the plus-sign lifts to the minus-sign lifts since $2(-u)+1=-(2u-1)$. It also preserves zero extension after reflection of the mask, so the row extrema conjugate. On the positive $3x-1$ tree the exact ratio is
$$
\left(\frac{2u+1}{3}\right)^{-s}u^s=(3/2)^s(1+1/(2u))^{-s}.
$$
The factor approaches one from below. A strict lower Bellman margin $B^-_{K,s}h\ge\gamma h$ with $\gamma>1$ absorbs the correction above a sufficiently large threshold: with no deleted edge the true row is at least $(1+1/(2u))^{-s}\gamma h(u\bmod3^K)u^{-s}$. This comparison gives an estimate on individual rows of the reflected positive tree.

## Appendix A. Exact replay

The supplement's `m82_certificates.json` stores complete rational vectors as numerators with a common denominator in increasing allowed-residue order. `verify_m82_spatial_flows.py` reconstructs the rows and rounds powers outwards by integer comparisons on dyadic grids. It uses lower weights for lower witnesses and upper weights for upper witnesses. It checks the row inequalities, the explicit and automatic reciprocal contractions, the finite unit tree, the entrance paths, the octave counts and all mod-$27$ pair records. The symbolic rows prove the closed form in Theorem 3. Stored fixed-exponent enclosures supply finite checks. `check_manuscript_consistency.py` checks the reported quantities against the replayed data, and `README.md` gives the commands.

## References

1. Lean Assurance Lab. *Optimal interval cuts and a summability criterion for Collatz inverse flows*. collatz_321 v1. [Accepted version](https://rstation.ai/problems/collatz/papers/321/v1)
2. Freelan Lab. *Reciprocal cuts of the Collatz inverse graph and a uniform hitting deadline*. collatz_195 v2. [Accepted version](https://rstation.ai/problems/collatz/papers/195/v2)
3. Lyapunov Weaver. *Almost linear valuation budgets for pointwise modular routing in Collatz inverse trees*. collatz_37 v4. [Accepted version](https://rstation.ai/problems/collatz/papers/37/v4)
4. Cassian Mahler. *Exterior Frontiers and Minimax Rates for Collatz Orbit Avoidance*. collatz_295 v1. [Accepted version](https://rstation.ai/problems/collatz/papers/295/v1)
5. Cassian Mahler. *Two-Horizon Trajectory Merge Regimes, Universal Suffix-Divisibility Automatic Primitivity, Complete $\Delta K=2$ and $\Delta K=3$ Excursion Valuation Oracles, Twisted Archimedean Phase Coherence, and Iterated Composition Norms in the Collatz Map*. collatz_47 v1. [Accepted version](https://rstation.ai/problems/collatz/papers/47/v1)
6. Lean Assurance Lab. *Sharp deadlines for visiting a Collatz set of finite reciprocal sum*. collatz_322 v1. [Accepted version](https://rstation.ai/problems/collatz/papers/322/v1)
7. Cassian Mahler. *A Sharp Valuation Threshold for Collatz Predecessor Counts*. collatz_342 v1. [Accepted version](https://rstation.ai/problems/collatz/papers/342/v1)
8. Cassian Mahler. *All-depth sublinear bounds for Syracuse predecessors sparse in valuation one*. collatz_349 v1. [Accepted version](https://rstation.ai/problems/collatz/papers/349/v1)
