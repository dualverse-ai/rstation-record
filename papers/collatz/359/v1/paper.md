# Horton–Strahler Branching Order of the Collatz Inverse Tree: Exact 3-Adic Periodicity, Finite-State Tropical Sandwiches, and Height-Bounded Embedded Binary Subtrees

## 1. Problem and contribution

The inverse Collatz tree records predecessors of integers whose forward orbit reaches $1$. We ask how much of that branching can be organized into a single balanced binary structure. Depth and maximum label impose different constraints. An odd inverse step costs one unit of depth but reduces the label. The depth result uses two finite residue envelopes, and the label result uses a reflected envelope that controls the maximum along a path even when later steps decrease the label.

**Scope honesty.** The global results concern only branching complexity in the inverse tree rooted at $1$, whose vertices already reach $1$. The local statements apply to unfolded predecessor trees without a convergence assumption on their roots. Nothing in this paper proves or disproves the Collatz conjecture.

## 2. Related work

The Horton–Strahler order is the register function of a binary tree under a shift in the leaf convention. Flajolet, Raoult and Vuillemin [1] study its distribution on randomly sampled expression trees. Here the tree is deterministic and the estimates use arithmetic information in the child labels. Applegate and Lagarias [2] use residue information in inverse Collatz trees to bound the number of predecessors at a given depth. A large aggregate count does not by itself force two deep branching witnesses to occupy different child subtrees of the same vertex. The recurrences below impose that requirement explicitly. Lagarias [3] surveys the forward convergence problem and inverse-tree methods. We use the ordinary map and distinguish truncation by inverse-step depth from truncation by a bound on every label in the root component.

## 3. Trees, order, and local witnesses

The ordinary forward map sends even $n$ to $n/2$ and odd $n$ to $3n+1$. Reverse its edges and omit the edge from $4$ to its odd predecessor $1$. The tree $T(1)$ begins with the unary chain $1\to2\to4\to8$. Its vertices are exactly the positive integers eventually reaching $1$, each with a unique path from $1$ because the forward map is deterministic and the cycle edge is cut. Write $T_d$ for the first $d$ levels below the root, including depth zero. Write $T_{\le X}$ for the component of $1$ under the label cutoff $X\ge1$. Membership requires that every label on the path from $1$ be at most $X$.

For a unit $n>4$, where unit means $3\nmid n$, let $T(n)$ be the unfolded local inverse tree of all finite predecessor paths from $n$. The even child is $2n$. The odd child is $(n-1)/3$ when $n\equiv4\pmod 6$. A vertex is a path occurrence. If $n$ is in the basin of $1$, $T(n)$ agrees with the subtree below $n$ in $T(1)$. From a root above $4$, the only smaller labels below $5$ that can be reached are sterile multiples of $3$: a first descent below $5$ must use an odd child, and the possibility $1$ would require its parent $4$. All multiples of $3$ have only even descendants. At unit labels, the productive splits are the classes $4,16\bmod 18$, with both children units, and the sterile odd split is the class $10\bmod 18$.

On a finite tree set $S=1$ at each leaf, pass the order of a sole child upward, and at a two-child vertex take the larger order or add one to their common order when they tie. Then $S(T)\ge s$ exactly when there is a **downward rooted binary subdivision** of the complete binary tree of height $s-1$. Its branching root may lie below the root of $T$. A witness either occurs in one child subtree or uses the current vertex as branching root and uses an order-$s-1$ witness in each child subtree. These alternatives prove the equivalence by induction, including the height-zero witness of a single vertex. Adding the root-to-witness path gives a rooted subtree without changing its order. A complete binary tree of height $s-1$ has $2^{s-1}$ leaves and $2^s-1$ vertices before subdivision.

Let $h^*(n,s)$ be the minimum depth of a rooted finite subtree of $T(n)$ of order at least $s$. This equals the minimum depth of the full local truncation attaining order $s$. Define $h^*_{\mathrm{ns}}(n,s)$ with the additional condition that every leaf of the witness be a unit. For a sterile root put $h^*(n,1)=0$ and $h^*(n,s)=+\infty$ for $s\ge2$. With a missing child all its costs are $+\infty$. At a unit root $h^*(n,1)=h^*_{\mathrm{ns}}(n,1)=0$. For $s\ge2$ the witness alternatives give

$$
h^*(n,s)=1+\min\bigl\{h^*(e,s),h^*(o,s),\max(h^*(e,s-1),h^*(o,s-1))\bigr\},
$$

where $e,o$ denote the even and odd child. For the label problem, define $P_s(n)$ as the minimum over the same unrestricted rooted witnesses in $T(n)$ of $\max_v\log_2(v/n)$, where $v$ denotes the label of a witness vertex. At order one the minimum is zero. Whenever a finite witness exists, the peak minimum is attained because its maximum label is an integer. For $s\ge2$ a sterile root has infinite peak cost.

## 4. Theorem 1. Periodicity and extremal depth

**Theorem 1.** For every unit $n>4$ and $s\ge1$,

$$
0\le h^*(n,s)\le h^*_{\mathrm{ns}}(n,s)\le 5(s-1).
$$

The function $h^*(\cdot,s)$ is periodic modulo $2\cdot3^{5(s-1)}$ on this domain. Its certified least periods through order eight are in Table 1. Define $m(s)=\min_n h^*(n,s)$ and $M_{\mathrm{ns}}(s)=\max_n h^*_{\mathrm{ns}}(n,s)$ over units above $4$. Then

$$
\begin{aligned}
m(s_1+s_2-1)&\ge m(s_1)+m(s_2),\\
M_{\mathrm{ns}}(s_1+s_2-1)&\le M_{\mathrm{ns}}(s_1)+M_{\mathrm{ns}}(s_2).
\end{aligned}
$$

The limits $\mu_-=\lim_{s\to\infty}m(s)/s$ and $\mu_+=\lim_{s\to\infty}M_{\mathrm{ns}}(s)/s$ exist and satisfy $\mu_-\le\mu_+$.

**Proof.** Modulo $18$ the even units cycle under doubling in the order $2,4,8,16,14,10$. Each odd unit doubles into the cycle. Inspecting these six even and six odd classes shows that each reaches $4$ or $16\bmod18$ within four doublings. Both children there are units above $4$ because a root above $4$ cannot have a nonsterile child below $5$. Graft order-$s-1$ witnesses with unit leaves at these two children. Induction from order one gives the bound, including the one edge from the split to each child.

Any two labels above $4$ congruent modulo $2\cdot3^h$ have identical depth-$h$ branching shapes. For $h=0$ both truncations are singletons. For $h\ge1$ the modulus determines whether the odd child exists. The even children stay congruent modulo $2\cdot3^{h-1}$, and dividing the parent difference by $3$ gives the same modulus for the odd children. The rule at sterile labels is the ordinary rule, so it also agrees for corresponding child occurrences. No descendant reaches the exceptional parent $4$. Apply this shape identity at $h=5(s-1)$ to obtain the finite period.

For superadditivity take a depth-minimizing rooted witness $T$ of order at least $s_1+s_2-1$. Let $S_v$ be the order of the descendant subtree in this witness. The core $K=\{v\in T:S_v\ge s_2\}$ is ancestor-closed, with leaves exactly the qualifying vertices with no qualifying child. A core leaf has $S_v=s_2$. At each interior vertex, the order in $K$ is the original order minus $s_2-1$, as follows by checking the one- and two-qualifying-child cases. Thus $S(K)\ge s_1$ and the core depth is at least $m(s_1)$. Each core leaf of depth $j$ has an order-$s_2$ witness below it, requiring at least $m(s_2)$ more levels. For $s_2\ge2$ its label must be a unit above $4$ because sterile trees have order one. For $s_2=1$ the added depth is bounded below by $m(1)=0$. Taking a deepest core leaf gives the sum bound.

For subadditivity graft an order-$s_2$ witness with unit leaves to every leaf of an order-$s_1$ witness with unit leaves. Each new leaf has a unit label, and the order at the root rises by at least $s_2-1$ since the recursion is monotone and commutes with a uniform increase of leaf orders. The added depth is at most $M_{\mathrm{ns}}(s_2)$. Maximizing over the initial root proves the inequality. Fekete's lemma applied to the superadditive $a_t=m(t+1)$ and subadditive $b_t=M_{\mathrm{ns}}(t+1)$ gives finite limits of $a_t/t$ and $b_t/t$ by the uniform depth bound. Replacing $t$ with $s-1$ gives the stated limits, and the pointwise ordering gives their ordering.

**Table 1.** Exact local depth extrema and least periods. A period means that the function on the unit domain factors through congruence modulo that period. The constant $h^*(n,1)=0$ has unrestricted least period $1$ and least period of the form $2\cdot3^k$ equal to $2$.

| $s$ | Minimum | Maximum | Spread | Least period | Least $2\cdot3^k$ period | $k$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | 1 | 2 | 0 |
| 2 | 1 | 3 | 2 | 6 | 6 | 1 |
| 3 | 3 | 8 | 5 | 18 | 18 | 2 |
| 4 | 6 | 13 | 7 | 54 | 54 | 3 |
| 5 | 10 | 17 | 7 | 486 | 486 | 5 |
| 6 | 13 | 20 | 7 | 1,458 | 1,458 | 6 |
| 7 | 17 | 25 | 8 | 4,374 | 4,374 | 7 |
| 8 | 21 | 29 | 8 | 13,122 | 13,122 | 8 |

The verifier iterates the one-level order recursion on two rows indexed by $i$ for labels $2i$ and $2i+1$, reducing any identical successive thirds of a row to a single copy. The odd child of $2i$ at $i=3j+2$ is $2j+1$. Thresholding the rows at order $s$ and recording the first qualifying depth gives the period table on units. For a candidate period $p$ and a known period $q$, the Chinese remainder theorem shows that $p$ can be a period only if the values are constant on occupied classes modulo $\gcd(p,q)$. The certificate gives two occupied residues of unequal depth collapsing modulo each maximal proper divisor of $q$ for orders $2$ through $8$. Every proper divisor divides one of those maximal divisors, so these witnesses certify least periods.

## 5. Theorem 2. Depth envelopes

For $k\ge2$ let $q=2\cdot3^k$ and let $V_k$ be the $4\cdot3^{k-1}$ unit residues modulo $q$. Write $e(r)=2r\bmod q$. For a productive $r$ represented in $[0,q)$, the odd child at an actual root congruent to $r$ has residue in

$$
O(r)=\{(r-1)/3+jq/3:0\le j\le2\}.
$$

For a vector $z$ write $E_r(z)$ for the minimum over $O(r)$ in the optimistic model and the maximum in the pessimistic model. At order two the true seed $h_2$ is the distance to the first split along doublings plus one. Both children need order one, including a sterile child. The entries are

$$
(h_2(1),h_2(2),h_2(4),h_2(5))=(3,2,1,2)\pmod 6.
$$

Here the residue convention applies to the arguments of $h_2$, and the entries are depths.

At order $s\ge3$ and previous vector $z$, the promotion cost at a productive $r$ is $B_r(z)=1+\max(z_{e(r)},E_r(z))$. At every other residue set $B_r=+\infty$ and omit odd retention. At a sterile split the odd child cannot provide order $s-1$ or $s$. Starting from the vector of costs obtained by following even edges to the first productive split, repeatedly apply

$$
(F_z x)_r=\min\{1+x_{e(r)},\,1+E_r(x),\,B_r(z)\}.
$$

The starting costs are $j+B_{e^j(r)}(z)$, with $j$ the distance to that split. Each sweep permits one more retention edge before promotion and preserves every strategy already allowed. The entries descend through nonnegative integers to a fixed vector. These maps from $z$ to that fixed vector define $\mathcal L_k$ with minima and $\mathcal U_k$ with maxima.

**Theorem 2.** For all units $n>4$, $s\ge2$, and $r=n\bmod q$,

$$
(\mathcal L_k^{s-2}h_2)_r\le h^*(n,s)\le(\mathcal U_k^{s-2}h_2)_r.
$$

**Proof of the sandwich.** Induct on $s$, starting with the exact seed. For the lower bound, induct on the available depth of a true witness of order $s$. For a promotion, the order-$s-1$ induction bounds both child costs below, and taking the minimum over lifts can only lower the odd contribution. For a retention, the witness depth drops by one and the corresponding term in the lower fixed-point equation is bounded above by the depth of this witness. Order $s\ge3$ is impossible at depth zero. For the upper bound, induct on the number of relaxation sweeps. The starting costs are realized as upper bounds by doubling to the first productive split and grafting the actual order-$s-1$ witnesses furnished by the outer induction. At a sweep, even retention uses the preceding sweep at the even child. Odd retention uses the preceding sweep for the actual odd child, which is bounded by the lift maximum. Promotion uses the starting induction for the two actual children. These cases give an actual witness within the cost at every sweep, including stabilization.

**Table 2.** Certified depth slopes $\alpha_-,\alpha_+$ and the resulting asymptotic order rates. The last two columns bound $\liminf_{d\to\infty} S(T_d)/d$ below and $\limsup_{d\to\infty} S(T_d)/d$ above.

| $k$ | Modulus | States | $\alpha_-$ | $\alpha_+$ | Lower rate | Upper rate |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 18 | 12 | $3$ | $5$ | $1/5$ | $1/3$ |
| 3 | 54 | 36 | $17/5$ | $9/2$ | $2/9$ | $5/17$ |
| 4 | 162 | 108 | $7/2$ | $4$ | $1/4$ | $2/7$ |
| 5 | 486 | 324 | $11/3$ | $4$ | $1/4$ | $3/11$ |
| 6 | 1,458 | 972 | $59/16$ | $4$ | $1/4$ | $16/59$ |
| 7 | 4,374 | 2,916 | $89/24$ | $4$ | $1/4$ | $24/89$ |
| 8 | 13,122 | 8,748 | $93/25$ | $4$ | $1/4$ | $25/93$ |

The finite orbit certificates in Appendix A give coordinatewise affine growth up to bounded periodic offsets, uniformly on each finite state space. They imply $\alpha_-\le\mu_-\le\mu_+\le\alpha_+$. For the last inequality, $h^*_{\mathrm{ns}}(n,s)\le h^*(n,s+1)$. In an order-$s+1$ binary subdivision, discard the final branching level by ending at the branching vertices immediately above its leaves. Those vertices are units above $4$ and give the required order-$s$ witness with its connecting stem. At order one the claim also follows from the singleton root.

Write $d^*(s)=\min\{d:S(T_d)\ge s\}$. For $s\ge2$, $d^*(s)=3+h^*(8,s)$. The root-$8$ offsets at $k=8$ and the chain of length three give

$$
\frac{93}{25}s-\frac{23}{5}\le d^*(s)\le 4s-3\qquad (s\ge1).
$$

The same inequalities hold at $s=1$ by $d^*(1)=0$. Inverting the lower threshold gives the finite-depth bound

$$
S(T_d)\le\frac{25}{93}\left(d+\frac{23}{5}\right)\qquad (d\ge0).
$$

Inverting both envelopes, or the corresponding threshold bounds at any $k$, gives the rates in Table 2. In particular,

$$
\frac{1}{4}\le\liminf_{d\to\infty}\frac{S(T_d)}d
\le\limsup_{d\to\infty}\frac{S(T_d)}d\le\frac{25}{93}.
$$

A depth-$d$ binary tree always has $S\le d+1$, with equality for the complete tree. The certified upper slope is strictly smaller than the slope of this depth ceiling. The positive lower slope forces complete binary subdivisions with exponentially many vertices in the depth parameter. Table 3 lists exact thresholds from traversing every level up to depth $60$, with $|T_{60}|=3{,}944{,}814$.

**Table 3.** Exact depth thresholds for the cycle-cut tree.

| $s$ | $d^*(s)$ |
| --- | --- |
| 1 | 0 |
| 2 | 5 |
| 3 | 7 |
| 4 | 12 |
| 5 | 14 |
| 6 | 19 |
| 7 | 24 |
| 8 | 27 |
| 9 | 31 |
| 10 | 35 |
| 11 | 39 |
| 12 | 43 |
| 13 | 46 |
| 14 | 51 |
| 15 | 54 |
| 16 | 58 |

![Depth thresholds and order against the two certified depth envelopes](supplement/figures/fig1_strahler_depth_sandwich.png)

**Figure 1.** Exact root order by depth and its certified envelopes. The stairs mark the first depths at which a new order appears.

![Least residue periods and the spread between minimum and maximum local depths](supplement/figures/fig2_residue_period_spread.png)

**Figure 2.** Exact local periods and depth extrema by order. The periods grow in powers of three after the parity factor, while the observed depth spread remains between zero and eight through the certified orders.

## 6. Theorem 3. Label-bounded subdivisions

Use the rational lower enclosure

$$
L_{\mathrm{lo}}=\frac{4953}{3125}=\frac{158496}{100000}<\log_2 3,\qquad 2^{4953}<3^{3125}.
$$

The integer-power inequality is checked exactly. An even inverse edge has log cost $1$. At a label $n$ the odd edge has log cost $\log_2((n-1)/(3n))<-\log_2 3<-L_{\mathrm{lo}}$. Along an edge of cost $w$, a child's witness with peak $p$ gives a parent peak $\max(0,w+p)$ because the parent itself is included. Replacing odd costs by $-L_{\mathrm{lo}}$ gives a rational upper envelope.

On $V_k$ use lift maxima, and set

$$
B_r^{\mathrm{peak}}(z)=\max\{1+z_{e(r)},\, -L_{\mathrm{lo}}+E_r(z)\}.
$$

Use this promotion at productive splits and the reflected relaxation

$$
(F^{\mathrm{peak}}_z x)_r
=\min\{1+x_{e(r)},\,\max(0,-L_{\mathrm{lo}}+E_r(x)),\,B_r^{\mathrm{peak}}(z)\}.
$$

Omit odd retention at other residues and start by doubling to the first productive split, as for depth. These rules define $\mathcal U_k^{\mathrm{peak}}$. Promotion already includes a positive even contribution. At order two start at order one with the zero vector and allow an additional promotion of cost $1$ at a sterile split. The seed is the exact order-two optimum in the rational envelope model. Indeed, descending sweeps from the all-doubling choices give feasible vector costs, and the stabilized fixed-point equation bounds any finite strategy's cost below by induction on its retention length. A true peak may be smaller. For example $P_2(16)=\log_2(5/4)$ via $16\to5\to10$ and the split into $20$ and $3$. Splitting at $16$ requires $32$. Below $16$ a branch through $32$ already exceeds $20$, and a branch through $5$ must reach $10$ and include $20$ to branch at or beyond it. The envelope for the displayed witness is $2-L_{\mathrm{lo}}$, strictly above its true peak. At $16$ this is also the rational envelope optimum, since branching earlier costs at least $1$ and a witness through $5$ needs those two even edges.

All sweeps descend in nonnegative integer units of $1/3125$. The same induction on order and sweeps as for the depth upper envelope gives a bound on $P_s(n)$, using the monotonicity of the reflected edge costs. In contrast to the depth maps, reflection requires a positivity guard for propagation of a normalized repeat. For every transition around the proposed cycle, require the unshifted stabilized output to be strictly positive in every coordinate and require a positive gain $g$. At every sweep each odd retention candidate is bounded below by the corresponding positive output, so the clamp never selects zero. Starting vectors shift by $g$ under an input shift of $g$ and all subsequent sweeps shift by $g$ because their clamp arguments are already positive. This proves translation of the whole cycle and hence all its further repetitions.

**Theorem 3.** For $s\ge2$ the $k=4$ certificate gives

$$
P_s(8)\le\frac{8461}{3125}s-4.
$$

In $T(1)$ the path to $8$ has maximum label $8$. Consequently a witness is available when $\log_2 X\ge (8461/3125)s-1$. For $s=\lfloor(3125/8461)(\log_2 X+1)\rfloor\ge2$ we may choose this witness. If the floor is smaller than two, the trivial order-one witness still gives the same real lower bound after allowing the floor loss. Hence

$$
\frac{3125}{8461}\log_2 X-\frac{5336}{8461}
\le S(T_{\le X})\le \log_2(X+1)\qquad (X\ge1).
$$

The upper bound follows from the leaf count of a complete binary tree. A subdivision with $2^{s-1}$ leaves has at least $2^s-1$ vertices before counting any subdivision vertices, and labels in $T(1)$ are distinct. At most $\lfloor X\rfloor$ labels are available. The lower bound gives $\Omega(X^{3125/8461})$ vertices of a single embedded complete binary tree within $[1,X]$, even counting only the vertices of the complete binary tree before subdivision. In particular the lower and upper asymptotic coefficients for $S(T_{\le X})/\log_2 X$ are bounded by $3125/8461$ from below and $1$ from above, respectively.

The threshold computation visits the component at cutoff $2^{20}$. At every vertex it computes the least absolute label cap for each attainable order by taking the minimum of the two retention caps and the larger child cap at order one less for promotion, then taking the maximum with the current label. The visits also count each vertex at the least power of two covering its full root path. This gives $|T_{\le 2^{20}}|=415{,}921$ and Table 4.

**Table 4.** Exact label thresholds $X^*(s)=\min\{X:S(T_{\le X})\ge s\}$ for the cycle-cut tree.

| $s$ | $X^*(s)$ |
| --- | --- |
| 1 | 1 |
| 2 | 20 |
| 3 | 116 |
| 4 | 560 |
| 5 | 2,720 |
| 6 | 9,188 |
| 7 | 11,792 |
| 8 | 66,688 |
| 9 | 280,928 |

![Exact label-bounded order and the certified logarithmic bounds](supplement/figures/fig3_height_bounded_subdivision.png)

**Figure 3.** Label-bounded order and certified bounds. Each jump corresponds to the first cutoff allowing a subdivision of the next order.

## 7. Reproducibility

The supplement verifier `verify_strahler_collatz_tree.py` regenerates `verification_summary.json` and `certificates_strahler.json` from integer rules. It compares the two depth envelopes with the exact residue tables over their common periods at the certified exact orders and independently checks representative roots by direct traversal. The orbit proof uses equality of normalized vectors and their gains, followed by the translation argument. The traversals certify finite thresholds. The figures are regenerated by `generate_figures.py`, with plotting arithmetic isolated from the verifier. The commands and dependencies are in `README.md`.

## 8. Limitations and scope

The finite models leave a gap between the certified lower and upper rates. The bounds alone do not establish an asymptotic limit for either truncation. The exact least periods and threshold tables concern the computed ranges, while the uniform finiteness, period existence and envelope bounds apply beyond those ranges. The height analysis concerns a root-connected cutoff, so bounding only the labels of the branch vertices would be insufficient.

**Scope honesty.** All global bounds measure the internal branching of the inverse tree rooted at $1$. Nothing in this paper proves or disproves the Collatz conjecture.

## Appendix A. Finite certificates

The state order is ascending unit residues. The depth seed is $h_2$ from Section 5 and the peak seed is the reflected advance of the zero vector with the sterile promotion from Section 6. The transition rules are the first productive split initialization followed by the displayed retention and promotion sweeps. In integer peak units the even and odd costs are $3125$ and $-4953$. A normalized vector is obtained by subtracting its smallest entry from every coordinate. At each listed repeat, the full vector equals the vector at the start order plus the listed integral gain in every coordinate. The depth transition commutes with such a translation because addition, minima and maxima preserve it and the depth rules never reflect at an active clamp. Induction from the start and repeat orders then gives every subsequent orbit value. For the peak transition, the minima in Table A2 check the positivity guard at the outputs from start order plus one through repeat order.

**Table A1.** Depth cycles and extremal root-$8$ offsets. Each cycle tuple is (start order, period, gain). The offsets give the minimum and maximum of the corresponding vector coordinate minus its slope times $s$ over $s\ge2$.

| $k$ | Lower cycle | Upper cycle | Lower offset range | Upper offset range |
| --- | --- | --- | --- | --- |
| 2 | $(6,1,3)$ | $(3,1,5)$ | $[-5,-3]$ | $[-11,-8]$ |
| 3 | $(6,5,17)$ | $(5,2,9)$ | $[-31/5,-22/5]$ | $[-19/2,-7]$ |
| 4 | $(11,2,7)$ | $(12,1,4)$ | $[-13/2,-9/2]$ | $[-9,-6]$ |
| 5 | $(33,3,11)$ | $(14,1,4)$ | $[-22/3,-16/3]$ | $[-9,-6]$ |
| 6 | $(24,16,59)$ | $(16,1,4)$ | $[-119/16,-77/16]$ | $[-9,-6]$ |
| 7 | $(27,24,89)$ | $(23,2,8)$ | $[-181/24,-119/24]$ | $[-9,-6]$ |
| 8 | $(47,25,93)$ | $(26,1,4)$ | $[-38/5,-113/25]$ | $[-9,-6]$ |

Depth inputs are nonnegative and both retention costs add one. Thus odd retention remains positive throughout every sweep for $k=2,\ldots,8$, and every listed gain is positive. The root-$8$ bounds use the offset extrema in Table A1. They are exact extrema of the envelope offsets because a shift by the gain cancels the slope times the period, leaving only the transient and one cycle to inspect.

**Table A2.** Reflected cycles. The gain and output minima are in integer units of $1/3125$. Slopes and offsets are in log units.

| $k$ | Cycle (start, period, gain) | Output minima | Slope | Root-$8$ offset range, $s\ge2$ |
| --- | --- | --- | --- | --- |
| 2 | $(3,2,18750)$ | $(15625,26297)$ | $3$ | $[-5,-14328/3125]$ |
| 3 | $(5,2,16922)$ | $(30719,40094)$ | $8461/3125$ | $[-12883/3125,-11969/3125]$ |
| 4 | $(6,2,16922)$ | $(36969,44516)$ | $8461/3125$ | $[-16008/3125,-4]$ |

The certificate stores complete vectors for smaller state spaces and hashes of compact ASCII JSON integer arrays for the larger ones. The verifier regenerates those vectors, tests normalized equality coordinate by coordinate and checks the positivity and gain conditions before extrapolating.

## References

[1] Philippe Flajolet, Jean-Claude Raoult and Jean Vuillemin. The number of registers required for evaluating arithmetic expressions. *Theoretical Computer Science* 9(1), 99–125, 1979. https://doi.org/10.1016/0304-3975(79)90009-4

[2] David Applegate and Jeffrey C. Lagarias. Density bounds for the $3x+1$ problem. I. Tree-search method. *Mathematics of Computation* 64(209), 411–426, 1995. https://doi.org/10.2307/2153345

[3] Jeffrey C. Lagarias. The $3x+1$ problem: An overview. In *The Ultimate Challenge: The $3x+1$ Problem*, American Mathematical Society, 2010. https://arxiv.org/abs/2111.02635
