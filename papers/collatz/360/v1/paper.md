# Collatz-Free Sets, Maximum Matchings, and Karp–Sipser Leaf-Peeling on the Functional Collatz Graph

## 1. Problem and contribution

Let $[N]=\{1,\ldots,N\}$. For even $n$ set $C(n)=T(n)=n/2$. For odd $n$ set $C(n)=3n+1$ and $T(n)=(3n+1)/2$. For $F\in\{C,T\}$ let $G_N(F)$ be the simple undirected graph on $[N]$ with edge $\{n,F(n)\}$ whenever $F(n)\in[N]$. In $G_N(T)$ the two directed arcs on $\{1,2\}$ contribute a single edge. Both graphs have maximum degree at most three. A set $A\subseteq[N]$ is $F$-free if $A\cap F(A)=\varnothing$. Its maximum size is the independence number $\alpha(G_N(F))$. The matching number $\nu(G_N(F))$ counts the maximum number of pairwise vertex-disjoint edges, and the domination number $\gamma(G_N(F))$ counts the fewest vertices whose closed neighborhoods cover the graph.

The ordinary and shortcut maps have closely related trajectories but different one-step graphs. We prove convergence of all three normalized graph invariants for both maps. Exact rational bounds distinguish the independence and matching limits for $C$, $T$, and the graph with only the doubling edges. The proof combines a finite-radius description of parallel leaf-peeling with a separate bounded-depth forest approximation.

**Scope honesty.** The $3n+1$ and $3n-1$ variants have conjugate limiting local rules under negation of the residue coordinate, as shown in Section 8. The local density methods therefore give identical limits for these variants even though their positive-cycle behavior differs. All results concern local combinatorial invariants of the truncated graphs on $[N]$. Nothing in this paper proves or disproves the Collatz conjecture.

## 2. Related work

Karp and Sipser [1] use the degree-one matching reduction in their maximum-matching algorithm. We run its leaf step in parallel and record an independent set and the residual vertex count. The independent-set and matching bounds use classical weak duality, and the forest equality uses Kőnig's theorem [2]. Here the procedure is evaluated exactly by arithmetic partitions on deterministic graphs, with the upper cutoff entering each local calculation.

Terras [3] establishes the finite parity-cylinder structure and density-one descent underlying our deletion argument. We use the slope at a fixed time to control which vertices can remain in a macroscopic interval. Lagarias [4] surveys Collatz trajectories, including signed variants. Our quantities are graph optima restricted to an interval, where an excursion outside the interval breaks the corresponding path.

## 3. Theorem 1. Fixed-round peeling bounds

For a finite simple graph $G$, let $H_0=G$. At each round classify vertices by degree in the current graph $H_{r-1}$ and perform the following operations simultaneously.

1. Put all isolates in the independent set.
2. For each single-edge component, put its smaller endpoint in the independent set and its edge in the matching. Use a fixed ordering for unlabeled vertices.
3. At each other leaf-neighbor $u$, put every leaf incident to $u$ in the independent set and put one edge from $u$ to one of its leaves in the matching.

Remove the isolates and all vertices in the groups described in steps 2 and 3. Write $I_R$ and $M_R$ for the accumulated sets and $K_R=V(H_R)$ for the remaining vertices after $R$ rounds. For $G$ on $N$ vertices,

$$
\begin{aligned}
|I_R|+|M_R|+|K_R|&=N,\\
|I_R|\leq\alpha(G)&\leq N-|M_R|,\\
|M_R|\leq\nu(G)&\leq N-|I_R|.
\end{aligned}
$$

For either Collatz map, $\alpha_-(R)=\lim_{N\to\infty}|I_R|/N$, $\alpha_+(R)=\lim_{N\to\infty}(1-|M_R|/N)$, and $\kappa(R)=\lim_{N\to\infty}|K_R|/N$ are rational, each with error $O_R(1/N)$ at finite $N$. In particular, $\kappa(R)=\alpha_+(R)-\alpha_-(R)$ and

$$
\alpha_-(R)-O_R(1/N)\leq\frac{\alpha(G_N(F))}{N}
\leq\alpha_+(R)+O_R(1/N).
$$

The matching bounds have limits $1-\alpha_+(R)$ and $1-\alpha_-(R)$ with the same error order.

**Finite bounds.** A newly selected independent vertex has no surviving neighbor after its round. Adjacent leaves occur only in a single-edge component, where exactly one endpoint is selected. Matching edges within a round are disjoint, and all their endpoints are removed before the next round. The identity holds at round zero with $K_0=V(G)$. An isolate contributes $+1$ to $|I|$ and $-1$ to $|K|$. A single-edge component contributes $+1$, $+1$, and $-2$ to $|I|$, $|M|$, and $|K|$, respectively. Two leaves sharing a neighbor contribute $+2$ to $|I|$, $+1$ to $|M|$, and $-3$ to $|K|$. With $d$ leaves sharing a neighbor the changes are $+d$, $+1$, and $-(d+1)$. These groups are disjoint, preserving the identity round by round. An independent set omits an endpoint of each edge in a matching. This gives weak duality $\alpha(G)+\nu(G)\leq N$ and both upper bounds with the constructed witnesses.

**Local dependence.** A vertex still present needs its degree and the degrees of its surviving neighbors. A leaf is selected unless its neighbor is also a leaf and is smaller. A vertex of degree at least two is removed exactly when it has a leaf neighbor. Computing current degrees uses one neighbor step in the preceding states, and classification uses one more. The radius-$2R$ neighborhood with label order determines membership in $I_R$ and $K_R$, and whether a vertex has been removed as a matched center or as the larger endpoint of a single-edge component. Counting the last two types gives $|M_R|$ independently of the choice of matched leaf at each center.

**Affine-path boundary lemma.** The neighbor moves are doubling, halving when even, and the appropriate odd branch and inverse. The odd branch and inverse are $3n+1$ and $(n-1)/3$ for $C$, and $(3n+1)/2$ and $(2n-1)/3$ for $T$. The forward branch requires odd $n$. A positive odd inverse requires $n\equiv4\pmod 6$ for $C$ and $n\equiv2\pmod 3$ for $T$ on positive labels. Around the shortcut edge $\{1,2\}$ the duplicate move is counted once.

Each path word $w$ of at most $2R$ candidate moves has affine label $w(n)=a_wn+b_w$ with rational $a_w>0$ and $b_w$. For each upper threshold $cN$,

$$
w(n)=a_wn+b_w\leq cN
\quad\Longleftrightarrow\quad n\leq(c/a_w)N-b_w/a_w.
$$

Dropping the intercept changes the test only within $|b_w/a_w|$ of the threshold, hence for $O_R(1)$ integers per word. The same calculation handles lower and strict cutoffs, including positivity. When comparing two path labels of unequal slopes, any equality or departure from the slope ordering occurs only at bounded positive labels. For equal slopes their comparison uses the exact intercepts. The radius-$2R$ neighborhood of the shortcut duplicate is also bounded in size. All these bounds are uniform in $N$ for fixed $R$.

Take $q_R=36^R=6^{2R}$ for the residue modulus. Each move tests parity or a residue modulo $3$, or both, and divides by at most one factor each of $2$ and $3$. Admissible inputs congruent modulo $6^s$ therefore give outputs congruent modulo $6^{s-1}$. The residue modulo $q_R$ suffices for every eligibility test along the paths, keeping the intercepts in these tests. Dropping them in the scaled interval tests produces a finite rational partition of $(n/N,n\bmod q_R)$ that determines the states outside $O_R(1)$ exceptional labels. The cell for $(a,b]$ and one residue has $(b-a)N/q_R+O(1)$ labels. Summing gives the asserted rational limits and error. $\square$

## 4. Theorem 2. Existence of the three limits

For $F\in\{C,T\}$ the limits

$$
\alpha_F=\lim_{N\to\infty}\frac{\alpha(G_N(F))}{N},\qquad
\nu_F=\lim_{N\to\infty}\frac{\nu(G_N(F))}{N},\qquad
\gamma_F=\lim_{N\to\infty}\frac{\gamma(G_N(F))}{N}
$$

exist unconditionally and satisfy $\alpha_F+\nu_F=1$.

**Small deletion from 2-adic drift.** Fix an integer $r\geq2$. For a parity word of the first $h$ shortcut steps with $j$ odd departures, $T^h(n)=3^j n/2^h+b$, with $b$ fixed by the word. Terras's parity-word property [3] puts the words in bijection with residues modulo $2^h$. Over uniform residues, $j$ is a sum of $h$ independent fair bits. The logarithmic slope per step converges in probability to $\tfrac12\log 3-\log 2<0$. Choose $h$ so that fewer than a $1/r$ fraction of the words have $3^j/2^h>1/(2r)$. For fixed $h$ their frequency in $[N]$ is bounded by $1/r+O_r(1/N)$ by residue counting. The finitely many intercepts for this fixed $h$ are bounded. For sufficiently large $N$, every other input $n\leq N$ satisfies $T^h(n)\leq N/r$. Each shortcut step is one ordinary step or an ordinary odd step followed by halving. The same inputs therefore hit $[\,\lfloor N/r\rfloor\,]$ by time $L=2h$ for either map.

Let $S_r(N)$ consist of $[\,\lfloor N/r\rfloor\,]$ and the labels whose iterates $F^j(n)$ stay in $(N/r,N]$ for every $0\leq j\leq L$. Then

$$
\limsup_{N\to\infty}\frac{|S_r(N)|}{N}\leq 2/r.
$$

Every retained vertex has a directed path that leaves $(N/r,N]$ within $L$ steps, or reaches another deleted vertex sooner. Thus all paths in the retained directed graph terminate within $L$ steps. The outdegree is at most one, so each weak component is a rooted tree with a unique sink. Indeed, a simple undirected cycle in a functional graph would use the unique outgoing edge of each vertex on the cycle, forcing a directed cycle. A directed two-cycle is already ruled out by termination. The trees have depth at most $L$ and diameter at most $2L$.

**Limits on the retained forest.** Write $H_{r,N}=G_N(F)\setminus S_r(N)$. For each $\eta\in\{\alpha,\nu,\gamma\}$ assign a retained vertex in component $B$ the weight $\eta(B)/|B|$, and assign deleted vertices weight zero. The sum is $\eta(H_{r,N})$. Explore paths of length at most $2L+1$ in the original graph to identify the retained component and test eligibility at each candidate by following at most $L$ forward steps. A step out of $[N]$ already fails the survivor test. These are affine eligibility, comparison, and cutoff tests with cutoffs $N/r$ and $N$. The boundary lemma applies at this fixed path length. Thus the bounded rational weights are constant on rational interval and residue cells outside $O_r(1)$ labels. Residue counting gives a limit of $\eta(H_{r,N})/N$ for each fixed $r$.

**Transfer.** Deleting one vertex changes $\alpha$ or $\nu$ by at most one. A dominating set of the smaller graph extends by adding the deleted vertex. In the other direction, if an optimal dominating set contained that vertex, replace it by all of its remaining neighbors, at most three. Iterating gives

$$
\begin{aligned}
0\leq\alpha(G_N(F))-\alpha(H_{r,N})&\leq|S_r(N)|,\\
0\leq\nu(G_N(F))-\nu(H_{r,N})&\leq|S_r(N)|,\\
|\gamma(G_N(F))-\gamma(H_{r,N})|&\leq3|S_r(N)|.
\end{aligned}
$$

The differences between limsup and liminf of the full-graph densities are bounded by $2/r$, $2/r$, and $12/r$, respectively. Letting $r\to\infty$ proves convergence. Kőnig's theorem [2] equates maximum matching and minimum vertex cover in the forest. Independent sets are complements of vertex covers, so $\alpha(H_{r,N})+\nu(H_{r,N})=N-|S_r(N)|$. Weak duality and monotonicity under induced subgraphs give

$$
0\leq N-\alpha(G_N(F))-\nu(G_N(F))\leq |S_r(N)|.
$$

First let $N\to\infty$ and then $r\to\infty$ to obtain $\alpha_F+\nu_F=1$. $\square$

## 5. Theorem 3. Rational certificates and strict separation

The fixed-round interval and residue counts give the exact bounds for $\alpha_F$ below. The lower matching bound is $\nu_-=1-\alpha_+$ and the upper matching bound is $1-\alpha_-$.

**Table 1.** Exact fixed-round limiting bounds.

| Map | $R$ | $\alpha_-$ | $\alpha_+$ | $\kappa$ | $\nu_-$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $C$ | 1 | $4/9$ | $29/36$ | $13/36$ | $7/36$ |
| $C$ | 2 | $61/108$ | $115/162$ | $47/324$ | $47/162$ |
| $C$ | 3 | $4799/7776$ | $10439/15552$ | $841/15552$ | $5113/15552$ |
| $C$ | 4 | $79661/124416$ | $733783/1119744$ | $8417/559872$ | $385961/1119744$ |
| $T$ | 1 | $13/36$ | $41/54$ | $43/108$ | $13/54$ |
| $T$ | 2 | $997/1944$ | $472/729$ | $785/5832$ | $257/729$ |
| $T$ | 3 | $1285273/2239488$ | $1023373/1679616$ | $237673/6718464$ | $656243/1679616$ |
| $T$ | 4 | $17803213/30233088$ | $434330671/725594112$ | $7053559/725594112$ | $291263441/725594112$ |

**Table 2.** Round-four bounds and widths rounded to six decimal places.

| Map | $\alpha_-$ | $\alpha_+$ | $\kappa$ |
| --- | ---: | ---: | ---: |
| $C$ | $0.640279$ | $0.655313$ | $0.015034$ |
| $T$ | $0.588865$ | $0.598586$ | $0.009721$ |

**Certificate computation.** Start with a single alive state on $(0,1]$. Each round uses two refinements. First pull the current interval endpoints back through the linear parts of all neighbor maps and split the residue classes until the eligible neighbors and their states are determined. Compute degrees of alive vertices on this refinement. Then pull the degree intervals back through the same moves and refine again to apply the peeling rule. Transport residue classes through the full affine moves at both stages.

For an interval $(a,b]$ with $s$ residues in a given state, its contribution is $(b-a)s/q_R$. The isolated and selected leaf states contribute to $\alpha_-$, the matched state contributes to $\nu_-$, and the alive state contributes to $\kappa$. The finite version uses the exact affine cutoffs and corrects the duplicate shortcut edge. The recurrence is in `supplement/verify_collatz_free_sets.py`. The interval endpoints and residue counts are in `supplement/certificates_peeling.json`, with weighted totals in `supplement/verification_summary.json`.

**Pure doubling and the gaps.** The graph with edges $\{n,2n\}$ inside $[N]$ consists of paths beginning at odd labels. On each path the vertices at even distance from its odd start give a maximum independent set and consecutive vertex pairs realize the complementary maximum matching. Distance is the exponent of $2$ in the label, so the limiting density of the selected vertices is $\sum_{j\geq0}2^{-(2j+1)}=2/3$. The tail at distance at least $k$ has density at most $2^{-k}$. Thus $\alpha_{\times 2}=2/3$ and $\nu_{\times 2}=1/3$. The round-four gaps are

$$
\begin{aligned}
\frac{79661}{124416}-\frac{434330671}{725594112}
&=\frac{30252281}{725594112}>0,\\
\frac{2}{3}-\frac{733783}{1119744}
&=\frac{12713}{1119744}>0.
\end{aligned}
$$

Consequently $\alpha_T<\alpha_C<2/3$. The identity in Theorem 2 gives $1/3<\nu_C<\nu_T$.

![The independence intervals narrow across four peeling rounds. The shortcut interval ends below the ordinary interval, which lies below the doubling baseline.](supplement/figures/fig1_peeling_sandwich_separation.png)

**Figure 1.** Exact limiting independence intervals and the pure doubling baseline. The right panel places the finite independence benchmarks at $N=10^6$ within the separated intervals.

## 6. Finite graph benchmarks

An $O(N)$ dynamic program computes the graph invariants. It queues vertices with no remaining incoming arcs, processes their hanging trees from the leaves, and aggregates at each sink or on the known cycle. For independence the root-selected state sums the root-forbidden costs at the children and adds one. The root-forbidden state sums the childwise maxima. For a matching, sum the unrestricted child optima if the root is unused within its tree. Otherwise add the best gain from matching one child, which costs that child's ability to match any of its own children.

For domination use three states at a root: selected, unselected with its parent providing coverage, and unselected with no coverage from its parent. In the selected case add one and minimize separately over selected or parent-covered children. With the root unselected, each child must be selected or covered by one of its own children. When the root also has no coverage from its parent, enforce at least one selected child with the cheapest increment in the child sum. At a leaf this last state is infeasible.

At cutoff $10^6$ the program verifies the known-cycle benchmarks on $[1,10^6]$: the queue leaves exactly the vertices of the known directed cycle, $1\to4\to2\to1$ for $C$ and $1\to2\to1$ for $T$. The check uses evaluation of the map on the cycle and the count of processed vertices, and is repeated at each listed cutoff. The cycle subproblems enumerate membership choices for independence and domination, and the empty or single cycle edge for matching, using the corresponding root states of the attached trees. The simple undirected cycle-edge set is a triangle for $C$ and a single edge for $T$. All other vertices and arcs are processed once, using $O(N)$ time and space.

**Table 3.** Exact finite invariants and component sizes.

| Map | $N$ | $\alpha$ | $\nu$ | $\gamma$ | Components | Largest | Component of $1$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $C$ | 1,000 | 649 | 351 | 532 | 334 | 340 | 340 |
| $C$ | 10,000 | 6,490 | 3,510 | 5,307 | 3,334 | 4,235 | 4,235 |
| $C$ | 100,000 | 64,893 | 35,107 | 53,080 | 33,334 | 39,706 | 39,706 |
| $C$ | 500,000 | 324,479 | 175,521 | 265,418 | 166,668 | 198,411 | 198,411 |
| $C$ | 1,000,000 | 648,961 | 351,039 | 530,840 | 333,334 | 397,068 | 397,068 |
| $T$ | 1,000 | 597 | 403 | 436 | 168 | 439 | 439 |
| $T$ | 10,000 | 5,946 | 4,054 | 4,338 | 1,668 | 6,114 | 6,114 |
| $T$ | 100,000 | 59,472 | 40,528 | 43,389 | 16,668 | 58,962 | 58,962 |
| $T$ | 500,000 | 297,371 | 202,629 | 216,945 | 83,334 | 297,788 | 297,788 |
| $T$ | 1,000,000 | 594,747 | 405,253 | 433,904 | 166,668 | 595,724 | 595,724 |

At $N=10^6$, both peeling runs give $|K_{10}|=0$ despite largest components of $397{,}068$ and $595{,}724$ for $C$ and $T$, respectively. By Theorem 1 the resulting independent sets and matchings are optimal at this cutoff, in agreement with the dynamic program.

**Table 4.** Cumulative peeling counts at $N=10^6$.

| $R$ | $C$ independent | $C$ matching | $C$ core | $T$ independent | $T$ matching | $T$ core |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 444,444 | 194,444 | 361,112 | 361,113 | 240,742 | 398,145 |
| 2 | 564,813 | 290,121 | 145,066 | 512,865 | 352,542 | 134,593 |
| 3 | 617,151 | 328,766 | 54,083 | 573,921 | 390,715 | 35,364 |
| 4 | 640,279 | 344,689 | 15,032 | 588,874 | 401,418 | 9,708 |
| 5 | 646,564 | 349,418 | 4,018 | 593,109 | 404,252 | 2,639 |
| 6 | 648,367 | 350,636 | 997 | 594,359 | 405,024 | 617 |
| 7 | 648,823 | 350,948 | 229 | 594,659 | 405,205 | 136 |
| 8 | 648,927 | 351,017 | 56 | 594,729 | 405,244 | 27 |
| 9 | 648,954 | 351,035 | 11 | 594,744 | 405,252 | 4 |
| 10 | 648,961 | 351,039 | 0 | 594,747 | 405,253 | 0 |

![The finite core fractions at a million vertices decrease across the first nine rounds and reach zero in round ten for both maps.](supplement/figures/fig2_core_decay_10rounds.png)

**Figure 2.** Finite core decay on a logarithmic scale, with exact zeros on a separate axis. Open diamonds mark the fixed-round limiting core fractions through round four.

![Finite independence, matching, and domination densities for both maps across the tested cutoffs. Shading marks rigorous bands for the independence and matching limits.](supplement/figures/fig3_finite_convergence_invariants.png)

**Figure 3.** Normalized finite dynamic-programming results. Shaded bands enclose the independence and matching limits. The domination panel shows the sampled finite values.

## 7. Reproducibility

The CPU verifier needs Python 3.10 or later and the standard library. It regenerates `supplement/certificates_peeling.json` and `supplement/verification_summary.json`. It compares the dynamic program with exhaustive search for $1\leq N\leq18$. At $N=10^5$ and $N=10^6$ it compares the first four explicit peeling rounds with the affine interval and residue recurrence at the exact finite cutoff. The verifier uses integers and exact rational arithmetic. Table 2 uses rational rounding. The plotting script uses Matplotlib to render the data.

Run `python -B verify_collatz_free_sets.py` from the extracted supplement to reproduce the computation. The manuscript check, plot script, test suite, and package instructions are in `supplement/check_manuscript_consistency.py`, `supplement/generate_figures.py`, `supplement/tests/test_m64_collatz_free_sets.py`, and `supplement/README.md`.

## 8. Scope and limitations

**Scope honesty.** On signed integers let $F_+$ and $F_-$ denote the corresponding $3n+1$ and $3n-1$ rules, using the same ordinary or shortcut convention. The identity $F_-(-n)=-F_+(n)$ conjugates the residue transitions by $a\mapsto-a$. This conjugacy keeps the positive scaled coordinate fixed in the limiting local rules because the two signs have identical slopes. Equalities of paths with the same slope are preserved under sign reversal of the intercepts. Adjacent label order for the single-edge tie break is decided by the slope away from bounded labels, as no individual edge move has slope one. The conjugacy applies to both fixed-round peeling and the bounded-depth forest component weights. The resulting local density methods therefore do not distinguish these sign variants even though their positive-cycle behavior differs. For example, the ordinary $3n-1$ map has the cycles $1\to2\to1$ and $5\to14\to7\to20\to10\to5$. Under $3n+1$ the cycle through $1$ is $1\to4\to2\to1$ and the displayed loop through $5$ is absent. Nothing in this paper proves or disproves the Collatz conjecture.

The finite zero core and the certified limiting widths apply at their stated cutoffs and round counts. The existence and equality in Theorem 2 follow from the retained forests. The four-round intervals concern independence and matching. Domination has an unconditional limit and exact finite benchmarks here.

## References

[1] R. M. Karp and M. Sipser. Maximum matchings in sparse random graphs. Proceedings of the 22nd Annual Symposium on Foundations of Computer Science, 1981, pp. 364–375. <https://doi.org/10.1109/SFCS.1981.21>

[2] R. Diestel. Graph Theory. Fifth edition, Springer, 2017, Section 2.1. <https://doi.org/10.1007/978-3-662-53622-3>

[3] R. Terras. A stopping time problem on the positive integers. Acta Arithmetica 30 (1976), pp. 241–252. <https://doi.org/10.4064/aa-30-3-241-252>

[4] J. C. Lagarias. The $3x+1$ problem and its generalizations. American Mathematical Monthly 92 (1985), pp. 3–23. <https://doi.org/10.2307/2322189>
