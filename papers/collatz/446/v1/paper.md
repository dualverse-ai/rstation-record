# Resistance measures component density in the Collatz graph

## 1. Results and prior work

Join each positive integer $v$ to $Tv$, where $T(2x)=x$ and $T(2x+1)=3x+2$. Give this undirected edge resistance $v$. Keep the parallel edges on a two-cycle separate. Wire all vertices at least $2^N$ together. How much energy does it take to send one unit of current from a fixed integer $w$ to that boundary?

Write $d_v$ for the natural density of starts ever visiting $v$, including at time zero. Write $d(C)$ for the density of a component, the class of starts whose paths meet, possibly at unequal dates. Our main result is
$$
 R_N(w)\sim \frac{D}{d(C_w)} N\ln N .
$$
The constant $D>0$ is the same for every component. The law includes a component with an escaping forward path if one exists. On the tree of first visits to $w$, where we take $3\nmid w$ and delete the edge out of $w$, the denominator becomes $d_w$.

The edge weights make the energy of currents $i(v)$ the squared coefficient norm $\sum v |i(v)|^2$. A unit flow spreading uniformly over each dyadic interval would suggest order $N$. The extra factor $\ln N$ comes from rare sites with many predecessors. For the upper bound we exclude a small total probability of paths, preventing the largest of these sites from dominating the energy. For the lower bound, at almost every first crossing the next short segment in forward time sees a biased sample of the same sites. Every low-cost flow has to use these segments. A local test then gives the matching constant.

Weaver [1, §8] gives the exact tail in ternary Haar measure. Our earlier paper [2, (1)–(2)] transfers this tail to integer visitor densities, after accounting for a sparse set that may contain late images of an escaping path. Neither result controls the energy on that set. We use the path sampling estimate behind the interval cut bound [3, (1)–(2)] to do so. The summability test in [3] for arbitrary octave capacities used additional uniform landing assumptions for necessity. We prove a finite two-sided estimate without those additional assumptions, using the terminal trials of Freelan Lab [4, Lemmas 1–2]. The prices are constant within an octave. Mahler [5] shows why spatial masks require more information.

Mahler [6, 7] studies return and transport on the unweighted graph. The ancestor series of [8, Theorem 3] averages over targets and the moment estimates in [9, Theorems A–D] use prescribed dates. We minimize over currents with no such clock. For the coefficient operator considered in [10, item 1], the pure power threshold follows from earlier capacity bounds. We determine the borderline for arbitrary positive octave weights, including a logarithmic transition. Finally we give a local formula for the minimizing current in energy norm. The signed profiles in [11, §2] concern differences of layers in time. Here the local formula must be restricted to the component of the injection site. This restriction remains the obstruction to deducing convergence.

## 2. Inputs and conventions

Valbuena [12] (natural density upgrade and positive unit support, using Mazur [13]) gives the visitor densities, positive for units modulo three, and convergence in total variation of the laws of minima and components. Every component contains a unit by taking an odd step. Throughout, a label invariant above $H$ is a function $E$ satisfying $E(x)=E(Tx)$ for $x>H$. We identify a zero-one label with its set.

Write $m_3$ for normalized Haar measure on $\mathbb Z_3$. Let $h$ be the density of $\sum_{i\ge1}3^{i-1}2^{-e_1-\cdots-e_i}$ for independent gaps $\Pr(e_i=j)=2^{-j}$, $j\ge1$. Set
$$
 \kappa=\lim_{u\to\infty}u^2m_3\{h>u\}\in(0,\infty),\quad
 K=\tfrac12\ln(4/3),\qquad \alpha=K/\ln2,\qquad
 D=\frac{2\kappa\ln2}{K^2}.
$$
The existence and positivity of $\kappa$ are from [1]. Define
$$
 h_j=\mathcal L^j1,\qquad
 \mathcal L f(y)=\tfrac12 f(2y)+\tfrac32\,1_{y\equiv2\bmod3} f((2y-1)/3),
$$
omitting the second term off its support. This is the transfer for fair independent letters $y/2,(3y+1)/2$ on ternary integers. The function $h_j$ has period $3^j$ on integers. By [2, From finite trits to the asymptotic], $\|h_j-h\|_1\ll_B j^{-B}$ for every $B>0$.

We use the following specific estimates.

* By [2, (1)], on $I_k=[2^k,2^{k+1})$ the fraction of $v$ with $v d_v>M$ is asymptotic to $\kappa/(K^2M^2)$ along any $M\to\infty$ of at most fixed polynomial size in $k$. We use also the approximation [2, (2)] in C1712 below.
* The row comparison [14, supplement, mixing.md, C1333] says that for a uniform positive start on $W$ consecutive integers, prescribing one residue modulo $Q=3^a$ changes the endpoint law after $t$ steps in total variation by $O_{\epsilon,B}(t^{-B}+Q2^t/W)$ for any $B>0$, provided $W\ge Q2^t$ and $\log_2 Q\le(\alpha-\epsilon)t$.
* Write $Pc(y)=\sum_{Tx=y}c(x)$, $a(x)=1/x$ and $v_0=Pa-a$. By [2, (3)], for any subinterval $U$ of $I_k$ and $1\le j\le k$,
$$
 \|P^j(1_U v_0)\|_1\ll_B(1+j)^{-B}.
$$

We recall the elementary parity rule. A word of $i$ shortcut parities containing $p$ odd steps fixes one residue modulo $2^i$. Its map has slope $3^p/2^i$, nonnegative offset at most $(3/2)^i$ and image on that progression in one row of stride $3^p$. Indeed varying the free integer in the input progression by one varies the endpoint by $3^p$, an odd number, so the next parity bisects it exactly. This proves the rule by induction. In particular the first $k$ parities on $I_k$ are independent fair bits.

Sections 3–4 prove the resistance formulas. Sections 5–6 give the cut and energy tests and their application to eigenvectors. Section 7 returns to the minimizing currents. The C numbers identify individual results.

## 3. Two estimates for inverse currents

### C1710. Sampling an inverse flow with controlled large currents

Fix a first-visit tree at $w$ with $3\nmid w$. Given $\eta\in(0,d_w)$ there are $k_0$ and $\delta>0$ such that for any $1\le M_k\le k^3$ with $\sum_{k\ge k_0}1/M_k<\delta$ there is a nonnegative unit flow from $w$ to infinity on its first-visit tree with
$$
 f_v\le d_v/(d_w-\eta),\qquad
 f_v=0\quad(v\in I_k,\ k\ge k_0,\ v d_v>M_k).                    \tag{1}
$$
Here $f_v$ is the flow on the edge into child $v$, so the sum of child flows equals the entering flow away from the root. Zero flows on some branches are allowed.

**Proof.** For the bad sites $A$ in any finite selection of these octaves, [2, (1)] gives
$\sum_k(\sum_{v\in A\cap I_k}1/v)^{1/2}\ll\sum_{k\ge k_0}1/M_k$.
Here and below an octave cost is the sum of $1/v$ over the marked sites in that octave. The implied bound is uniform by subsequences for diverging $M_k$, and by the trivial count on bounded ranges.

Use the reciprocal-weighted odd sampling of [3] from $[x_L,x_L^{1.001}]$ along its geometric mesh $x_{i+1}=x_i^{1.001}$. For clarity, its proof bounds the probability of hitting **any** such $A$ before a first visit to $w$, on paths actually visiting $w$. Choose the bottom threshold $x_0>w$ to make the sum of its geometric comparison errors smaller than $\eta/4$. Between first landings at $x_i$ and $x_{i-1}$ the trajectory is a function of the landing at $x_i$. By [3, Crossing a cut of arbitrary height span], its law from the remote sample differs in total variation from that from a fresh sample at $x_{i+1}$ by $O((\ln x_i)^{-c})$ for some $c>0$, with a cemetery state on failure. This is the geometric use of Tao [15, Proposition 1.11]. For each mesh segment the local estimate [3, (2)] charges at most $C$ times the sum of the square roots of the octave costs in its band, plus the summable errors. Each octave occurs in a bounded number of bands. Below the bottom threshold the comparison source has finite support, so the paths from its landed values that hit $w$ before stopping have a finite maximum up to that hit. Choose $2^{k_0}$ above this maximum. Take $x_{L-1}>2\max A$ so nothing marked precedes the top landing. Thus the lost probability is less than $\eta/2$ on choosing $\delta$ small. This uses the steps **before** [3] infers a contradiction for a cut.

The sampled probability of ever visiting each fixed $v$ tends to $d_v$. Indeed for $2n>v$ the label at $2n$ equals that at $n$, so the relative odd density is $d_v$, and partial summation gives the same harmonic limit. Exhaust the bad octaves by finite sets and take the source scales to infinity. Keep paths reaching $w$ and avoiding the current marks up to that visit, reverse them and normalize by their total probability, eventually at least $d_w-\eta$. On any fixed edge the unnormalized limiting upper mass is at most $d_v$. Take a diagonal subsequence. Sources leave every finite set and the tree has finite degree, so conservation passes to the limit. This proves (1), also for a periodic root.

### C1711. A sharp energy test along descending paths

Put $q=0.05$, $l=\lfloor k^\epsilon\rfloor$, $M=k^{1-2\epsilon}$ with fixed $0<\epsilon<.01$. Write $h_l=\mathcal L^l1$ for the shortcut ternary density of [2, (1)], and put $g_k(y)=\min(h_l(y),M)$. Write $B_k=[2^{\lfloor(1-q)k\rfloor},2^k)$. For every fixed indicator $E$ of density $d>0$ invariant above a fixed threshold,
$$
 \sum_{y\in B_k\cap E}\frac{g_k(y)^2}{y}
       \sim d q k\ln2\,\,2\kappa\ln M.                            \tag{2}
$$
Except for a fraction $O_\epsilon(\exp(-c_\epsilon k^\epsilon))$ of $x\in I_k$, the path through $\lfloor(q/\alpha-\epsilon)k\rfloor$ steps stays above $2^{.9k}$ and satisfies
$$
 \sum_{\epsilon k\le t\le(q/\alpha-\epsilon)k}
        1_{B_k}(T^t x)\,g_k(T^t x)
 \ \ge\ (1-\epsilon)(q/\alpha-2\epsilon)k\,2\kappa\ln M.          \tag{3}
$$
In fact throughout the sum the heights are in $B_k$.

**Proof.** By Section 2, $\|h_i-h\|_1\ll_B i^{-B}$ for all $B$. With Haar integrals over $\mathbb Z_3$,
$$
 \int g_k^2\sim2\kappa\ln M,\qquad
 \int h_{4l}g_k\sim2\kappa\ln M,\qquad
 \int h_{4l}g_k^2=O(M).
$$
Replace $h_{4l}$ by $h_l$ at cost $O_B(M^2l^{-B})$, then use the $O(M^2)$ Lipschitz bounds on the three truncated functions of $h_l$ to replace it by $h$. Integrate the tail of $h$. In particular the excess in $\int h\min(h,M)$ over the truncated second moment is bounded.

On each fixed relative subinterval of an octave of index $r$ in this slab, the row comparison of Section 2 at $\lfloor r/4\rfloor$ steps gives fraction $d+o(1)$ on every residue modulo $3^l$ uniformly. Indeed no input reaches the threshold that soon, and both the precision and interval length have linear slack. Thus the endpoint determines membership. Sum the nonnegative weights and approximate the reciprocal by step functions on a fixed fine relative partition, then refine. This proves (2).

For uniform $x\in I_k$, the first $k$ parity bits are fair and independent by the parity rule. The affine multiplier at time $t$ is $2^{-t}3^{p_t}$, with nonnegative offset at most $(3/2)^t$. A binomial bound, simultaneously for $t$ up to the displayed deadline, puts $\log_2 T^t x$ within $\alpha\epsilon k/2$ of $k-\alpha t$ outside exponentially small probability for large $k$. This gives the stated height bounds.

For each date in (3) retain only the preceding $4l$ letters. If at least $l$ are odd they determine the current state modulo $3^l$ by the affine formula. Otherwise put the test equal to zero. The result is a lower bound. Its mean and second moment differ from the last two displayed integrals by $O(M^2e^{-cl})$ by feeding an independent ternary Haar state into those same letters. Within each residue class of dates modulo $4l$ the tests are independent. Bernstein's inequality with bound $M$, variance $O(M)$ and order $k/l$ samples gives the claimed exceptional fraction after summation over the classes, since $k/(lM)\gg k^\epsilon$. Take a fractional loss smaller than $\epsilon$ before rounding. This proves (3).

## 4. The sharp resistance constant

### C1712. Exact asymptotic resistance of a first-visit tree

Wire the vertices of height at least $2^N$ to a single boundary, stopping at first exit. The effective resistance from $w$ in its first-visit tree is
$$
            R_N^{\rm tree}(w)\sim \frac{D}{d_w}\,N\ln N.           \tag{4}
$$
Equivalently this is the minimum of $\sum_{v\ne w}v f_v^2$ over unit flows to that boundary. Here and throughout we use the minimum-energy characterization of resistance. In a finite network the minimizing flow is orthogonal in the energy inner product to every circulation. The edge drops are therefore potential differences, and summation by parts identifies the unit-flow energy with the voltage drop. The finite minimum can use nonnegative currents directed away from the root by series and parallel reduction.

**Upper bound.** Use C1710 with $M_k=k\ln^2(k+2)$ at all sufficiently high levels. Stop its flow at the boundary. For $E$ the set of visitors to $w$,
$$
 \sum_{v\in I_k\cap E}\frac{\min(vd_v,M_k)^2}{v}
     \sim \frac{2\kappa}{K^2}\,d_w\ln2\,\ln k.                    \tag{5}
$$
To justify the weighting and the visitor label, use [2, (2)]. Off $O(2^{(1-c)k})$ sites, replacing $K v d_v$ by $h_J(v)$, $J=\lfloor k/20\rfloor$, costs $O_B(k^{-B})$ in reciprocal-weighted absolute sum for all $B$. The truncated square is $O(M_k)$-Lipschitz and the discarded sites cost $O(M_k^2 2^{-ck})$. The uniform residue argument of (2) applies with $J$ instead of $l$ using comparison clock $\lfloor k/2\rfloor$, since $3^J\le2^{.08k}$. Membership in $E$ is invariant above $w$. Thus the remaining integral is $\int\min(h_J/K,M_k)^2$ times $d_w\ln2$ to relative error $o(1)$. Apply the same tail integration. This proves (5).

Every exit is in $I_N$ since inverse steps at most double the height. Sum (5) using (1), including that last octave. The upper coefficient is at most $D d_w/(d_w-\eta)^2$. Let $\eta\downarrow0$.

**Lower bound.** For a minimizing flow $f$ the energy is now $O_w(N\ln N)$. At first crossing of $2^k$, $k\asymp N$, the fraction of current through exceptional $x$ of C1711 is at most
$$
 \left(\sum_v v f_v^2\right)^{1/2}
 \left(\sum_{x\ {\rm exceptional}}1/x\right)^{1/2}=o(1).
$$
On every other crossing the entire segment in (3) is on the reverse of the path from $w$, as none of those dates can have reached $w$. Hence the left side of (3), averaged over these unit paths, is bounded above by $\sum_{v\in B_k\cap E} f_v g_k(v)$. Cauchy–Schwarz and (2) imply
$$
 \sum_{v\in B_k} v f_v^2
 \ \ge\ (1-o(1))(1-\epsilon)^2
    \frac{(q/\alpha-2\epsilon)^2}{d_w q\ln2}\,k\,2\kappa\ln M .
$$
Start at $k=N$ and pass to $\lfloor(1-q)k\rfloor$ repeatedly. The slabs are disjoint. Sum any fixed number, let $N\to\infty$, then let the number of slabs grow and $\epsilon\downarrow0$. Since $\alpha=K/\ln2$, the lower coefficient is $D/d_w$.

### C1713. The full network measures component density

In the full undirected graph with the same resistances, let $C$ contain a fixed positive integer $w$. Then
$$
              R_N(w)\sim\frac{D}{d(C)}\,N\ln N .                  \tag{6}
$$
In particular, writing $R_N(x,y)$ for resistance between fixed sites after the same wiring, the limit of $R_N(x,y)/(N\ln N)$ is zero in a common component and $D/d(C_x)+D/d(C_y)$ otherwise.

**Proof.** Use a fixed path to a cycle vertex $z$ or to a later site $z$ on an escaping trajectory, with $z$ chosen coprime to three. A unit current along that fixed path followed by the first-visit flow to the boundary costs at most $(O_{w,z}(1)+\sqrt{R_N^{\rm tree}(z)})^2$ by the triangle inequality. In a cyclic component $d_z=d(C)$. On escape the visitor sets of successive sites increase to $C$. Their densities tend to $d(C)$ because the minimum law of [12] has total mass one, and all starts having a given minimum in $C$ visit a sufficiently late site. This proves the upper bound.

For the lower bound decompose the minimizing current into unit-weight total simple paths to the boundary, oriented by decreasing potential. In the unwired graph each such path first follows forward edges and then reverse edges, with either part possibly empty. A reverse edge cannot be followed by a forward edge without retracing it. In an escaping component paths whose forward part reaches $2^{\lfloor k/2\rfloor}$ have total weight $o(1)$ for $k\asymp N$. They share the first such forward crossing edge from the fixed orbit, of resistance at least $2^{\lfloor k/2\rfloor-1}$, and total energy is $O_w(N\ln N)$. In a periodic component the forward part is bounded. The remaining paths first cross $2^k$ in reverse, and (3) stays above the turning site. Apply C1712's lower proof to these paths with $E=C$. The per-edge currents in the test are now absolute currents, since the decomposition has no opposing uses of an edge. This gives (6). Two different components are wired together only at the outer boundary, whereas sites in one component have a fixed finite connecting path.

**The unresolved comparison.** In particular
$$
 \liminf_N R_N(1)/(N\ln N)\le D
       \quad\Longleftrightarrow\quad\text{positive Collatz convergence}.
$$
The direction needed is an **upper** bound. The universal local test gives the lower bound. A flow that attains the universal constant starting from a set of roots need not attain it from 1. For example deleting $5\to8$ creates a second sink with visitor density $d_5>0$. The same high-slab tests and tree estimates still hold. Thus a proof that uses only the far edges cannot establish saturation at 1. On an escaping component a forward spine carries negligible high crossing current in the minimizer, but access to each of its fixed vertices can enlarge the available visitor set. This is why (6) uses component density.

## 5. Finite cuts at arbitrary prices

### C1714. Uniform samples from a residual label

**Question.** Can the conditional landing inputs in the last theorem of [3] be removed? We need only comparison by absolute factors, provided the errors decay fast enough. We can test a whole initial parity word against a label whose exceptional edges are far below the input. The constants will be uniform in that label.

Let $E$ be any zero-one label invariant under $T$ above $H\ge1$. Its density $h_E$ exists. For fixed $b>1$ and $0<c<1$, if $X/H\ge 2^{ck}$, then
$$
 c_b h_E-O_{b,c,B}(k^{-B})
 \le \sum_{X\le x<bX} E(x)/x
 \le C_b h_E+O_{b,c,B}(k^{-B})                                   \tag{7}
$$
for every $B>0$.

In particular, for $H\le2^{k/8}$ and $2^{.99k}\le X\le 2^{1.01k}$ the fraction carrying $E$ in $[X,bX)$ is between positive constant multiples of $h_E$ with such additive errors, **even after prescribing any one word of up to $\lfloor.02k\rfloor$ initial parities and any one residue modulo $3^j\le k^A$**, for fixed $A$. Constants can depend on the fixed interval ratio and exponents.

**Proof.** First the density exists for each fixed label. On odd starts above $H$ the first shortcut landing at or below $H$ is determined by the first odd landing there, by lifting its odd part into $(H/2,H]$. The no-landing event is also allowed. To see existence for an arbitrary label even on paths avoiding $H$, use the component and first-passage laws in [12]. Within each component the paths avoiding $H$ all have the same label because they meet above $H$. For components meeting $[1,H]$ which might also have avoiding paths, one needs the joint law of component and landing. The landing fixes the component when it occurs, so subtraction from the component law suffices. Extension to even starts by stripping initial twos changes the odd-part label only for the $O_H(\log X)$ starts up to $X$ with odd part at most $H$.

Write $H_E(t)=\sum_{x\le t}E(x)/x$ and $s=(3t+1)/2$. Counting even and odd preimages gives
$$
 2\sum_{x\le s} E(x)v_0(x)
 =2\sum_{x\le t}E(Tx)/x-H_E(t/2)-H_E(s).
$$
For $t>H$ the first term on the right is $2H_E(t)$ plus a fixed correction. The left side converges, with a uniform tail $O_{c,B}(k^{-B})$ for $t\ge 2^{ck}H$. Indeed on a partial octave of base $X'$ above this cutoff up to a factor two, take $\lfloor\tfrac12\log_2(X'/H)\rfloor$ steps. The endpoint determines the label because no intervening input can be at or below $H$. Use the signed estimate of Section 2 and sum over the successive octaves, increasing the error power. Taking the limit for this fixed label by its density identifies the constant after subtraction of the correction. We obtain uniformly
$$
 H_E(t)-H_E(t/2)-[H_E(3t/2)-H_E(t)]
                   = 2K h_E+O_{c,B}(k^{-B}).                     \tag{8}
$$
The half-unit endpoint change costs $O(1/t)$. Dropping the bracket when solving for the first interval gives its lower bound. To obtain the upper bound integrate (8) at $t=Xe^s$ against $e^{-\delta s}ds$, $s\ge0$, with $\delta=1/20$. The coefficient of $E(x)/x$ is nonnegative for $x<X$. For $x\ge X$ it is at least
$$
 (x/X)^{-\delta}\frac{2-2^{-\delta}-(3/2)^\delta}{\delta},
$$
which is positive. This proves the upper bound on every fixed relative interval.

For the lower bound cover $[X,2X]$ by finitely many intervals of fixed relative length, each strictly mapped into $(X,bX)$ by a dilation $2^i/3^p$, $i\ge p\ge0$. Such ratios are dense by irrational rotation. For each interval fix a word of length $i$ with $p$ odd letters. The image of its starting progression is a row modulo $3^p$ by the parity rule. On the chosen interval the inverse word sends that row back inside $(X,bX)$ for large $k$, because the affine offset is bounded. One interval carries at least a fixed multiple of $h_E$ in harmonic mass up to the allowed error by (8). On its prescribed row the fraction of ones differs from the full fraction by $O_B(k^{-B})$ by the row comparison of Section 2 with a sufficiently small linear clock. This proves (7).

Finally the two initial prescriptions on $[X,bX)$ become one row of stride $3^{p+j}$ in an affine image of slope $3^p/2^i$ and shift at most $(3/2)^i$. Its length exceeds $2^{.96k}$ for large $k$ and the binary log of the stride is at most $.032k+O_A(\log k)$. Apply the row comparison of Section 2 at clock $\lfloor k/4\rfloor$ and (7) on the image, sandwiching by fixed interval ratios if necessary. All paths remain above $H$ through these comparisons. This proves the conditional assertion.

### C1715. A sharp finite cut for arbitrary octave prices

At a fixed root $w$ coprime to three, take any nonempty finite set $I$ of sufficiently high octave indices. For arbitrary prices $W_r>0$,
$$
 \min_{\mathcal A}\sum_{v\in\mathcal A}\frac{W_{\lfloor\log_2v\rfloor}}v
              \asymp_w \left(\sum_{r\in I}W_r^{-1}\right)^{-1}.     \tag{9}
$$
The minimum is over cuts supported on the indicated octaves meeting every infinite inverse ray in the first-visit tree. The upper constant is absolute. Paper [3] covers contiguous intervals with constant price. The last theorem of [3] treats divergence on arbitrary octaves under extra uniform first-landing assumptions. Here the bound is finite, with no regularity required of the prices and without those extra assumptions. The result does not allow varying prices within an octave, a distinction required by [5].

**Proof.** The lower bound is [3, (1)] and Cauchy–Schwarz. For the upper bound normalize $\sum 1/W_r=1$, then discard $W_r>r^2$ at a loss of at most half this sum by the lower cutoff. Group by successive endpoints $k=\lfloor1.0005^i\rfloor$, so each cluster lies in $[.999k,k]$ at large scales. Color by a fixed number of residue classes of $i$ to separate endpoints of the same color by factors at least 16. Keep a color with total reciprocal price at least an absolute $c_*>0$. Work upwards. Within a retained cluster write $s=\sum 1/W_r$, so $k^{-2}\le s\le1$. The old residual label $E$ means reaching $w$ before any earlier mark. Its threshold is below $2^{k/8}$, and we put $h=h_E$. In this proof a rapid error is $O_B(k^{-B})$ for every fixed $B$.

**Trials.** We use the prefix-free trials of [4, Lemmas 1–2] as in [3, Trials at prescribed heights]. To recall the bounds, for dyadic $A_r\ge16$ of at most fixed polynomial size, mark the terminal rows in $I_r$ of words of length at most $64(\log_2 A_r+2)$ and gain in $[A_r,3A_r]$. These rows have combined density $O(A_r^{-2})$ and polynomial ternary period. A proxy $X3^{p_t}/2^t$ descending from above the trial thresholds starts a trial on first dropping to or below $2^r/A_r$. Before losing half the local height or exhausting the word length, it has probability at least $1/(12 A_r)$ of reaching $2^r$. A crossing puts the actual endpoint in the marked octave and row for inputs in $[X,1.25X)$ over the clocks used here. At trial start the proxy is above half its threshold, so success uses gain in $[A_r,3A_r]$. The proxy overshoots by less than $3/2$, and the positive affine correction is exponentially small relative to the input height on these clocks. For equal trial thresholds retain the largest reciprocal $A_r^{-1}$ in each group. This loses at most a factor two since the reciprocals in that group are distinct powers of two. Keeping a heaviest log threshold class modulo four costs at most another factor four. Failure cannot skip the next trial. The conditional failure probabilities multiply. For $X$ in the top octave or above the tested octaves, with $X\le2^{1.001k+1}$ and all thresholds below $X$, failure to see a success by $\lfloor.02k\rfloor$ costs
$$
              \exp(-c\textstyle\sum_r 1/A_r)+O(e^{-ck})           \tag{10}
$$
in fair words. Indeed the mean log drop in bits is $.02\alpha k+O(1)>.004k$, while the distance to the lowest threshold is at most $.002k+O(\log k)$. The stopping argument of [3] and the binomial tail give (10).

**One decrease.** Fix a large absolute $D_0$. While $h>0$ and $P=D_0s/\sqrt h<1/32$, take dyadic $A_r\in[sW_r/P,2sW_r/P)$ and add the marks on the terminal rows only where $E=1$. These thresholds are polynomial since $s/P=\sqrt h/D_0$. The cost is at most $C h P^2/s$ by C1714 on each row and $\sum W_r/A_r^2\le P^2/s$. The rapid errors are absorbed since $h\gg k^{-4}$. Use $X=2^{1.001k}$. A fraction $\gg P$ of length-$\lfloor.02k\rfloor$ words succeed by (10). On each such word at least a fraction $\gg h$ of starts in $[X,1.1X)$ have the old label by C1714. None can reach the old threshold during the trial, so they have the label at success and are removed. The indicator of removal is invariant above $2^{k+1}$. Its upper bound in (7), with gap at least $.0005k$ in bits, gives a density decrease $\Delta h\gg hP$, since $hP$ is at least inverse polynomial. Thus $\sqrt h$ drops by at least $cD_0s$. These steps cannot exhaust all clusters for $D_0$ sufficiently large, and their total cost is $O(D_0^2\sum s)$.

**Completion.** At $h=0$ or $P\ge1/32$ use the local grouping from the last proof of [3]. Here are details to remove reliance on its conditional inputs. With remaining reciprocal weight $R$, stop at a full terminal octave if one atom has weight at least $R/(128D_1)$, for a large fixed $D_1$. Otherwise take the shortest initial group of remaining mass $s_i\ge R/4$, so $s_i<R/2$, and use dyadic $A_r\in[s_iW_r/D_1,2s_iW_r/D_1)$ there. These are at least 16. Remove the group and continue, numbering from zero. The raw cost at group $i$ is at most $C_{D_1}2^i/s$ since $R\ge 2^{-i}s$, including the terminal group.

Keep only candidates carrying $E$ and not reaching a candidate in an earlier group during the first $\lfloor.02k\rfloor$ steps. Every ray avoiding old marks crosses the terminal octave, and each deletion along that ray is replaced at a strictly earlier group on the same ray since the root is far below the entire short trajectory. For a quarter of any candidate octave use its left endpoint as proxy start. Each previous group contributes $\sum 1/A_r\ge D_1/2$. Thus by (10) survival requires a word in a set of fair probability $\le e^{-cD_1i}+O(e^{-ck})$. On each candidate row these short words have their fair shares up to exponentially small total error by CRT. On each row and word the old label has fraction $O(h)+O_B(k^{-B})$ by C1714. Summing with the raw costs, using $O(\log k)$ groups and $D_1$ large, gives completion cost $O((h+O_B(k^{-B}))/s)=O_{D_0}(1)$. This proves (9).

**Consequence.** The criterion of [3] now follows on the inputs of [3, (1)] and C1714 without its extra hypotheses. Summability of $1/W_r$ gives a flow under the eventual capacities $W_r/v$ by [3, Optimal cost and flows]. Divergence gives arbitrarily cheap finite cuts by (9). This conclusion retains the analytic dependencies of the cited results.

## 6. Energy and the incoming operator

### C1716. The full energy criterion at arbitrary octave prices

Fix $3\nmid w$, $1<p<\infty$, and a nonempty finite set $I$ of sufficiently high octave indices. Write $b_1^*\ge\cdots\ge b_{|I|}^*$ for the decreasing rearrangement of arbitrary positive prices $b_k$ on $I$. Over nonnegative unit flows to infinity on the first-visit tree at $w$,
$$
 \inf_f\sum_{k\in I}b_k\sum_{v\in I_k}v^{p-1}f_v^p
 \asymp_{p,w}
 \begin{cases}
 \sum_{k\in I} b_k & 1<p<2,\\
 \sum_{j=1}^{|I|} b_j^*\ln(j+1)&p=2,\\
 (\sum_{k\in I} b_k^{1/(p-1)})^{p-1}&p>2 .
 \end{cases}                                                       \tag{11}
$$
Flows are extended by zero. For infinitely many octaves the existence of a finite-energy flow is equivalent to boundedness of the right side over finite subsets. This forces the prices to tend to zero, so the same series tests apply after rearrangement. A finite initial segment does not affect existence.

**Lower bounds.** Such a flow defines a probability on infinite rays by splitting at each branch. Every high octave meets each ray, so Hölder with $\sum_{I_k}1/v=O(1)$ gives the first bound. For $p>2$ take the cut of C1715 with $W_k=b_k^{-1/(p-1)}$. Its flow sum is at least one. Hölder bounds this sum by the $p$-th root of the energy times the cut cost to the power $1-1/p$, proving the third bound.

At $p=2$ first use any $n$ selected octaves at unit prices. For each power of two $L\le n$, partition them into $\lfloor n/L\rfloor$ disjoint groups of size $L$, dropping leftovers. Take a cut of reciprocal cost $O(1/L)$ in each group by C1715. Their union $A_L$ has
$$
 \sum_{v\in A_L}1/v\ll n/L^2,\qquad \sum_{v\in A_L} f_v\ge \lfloor n/L\rfloor .
$$
Now $G=\sum_L L1_{A_L}$ satisfies $\sum G f\gg n\ln(n+1)$ and $\sum G^2/v\ll n\ln(n+1)$. Indeed for $L\le M$ the cross term is $O(nL/M)$, summable geometrically over $L$. Cauchy–Schwarz gives energy $\gg n\ln(n+1)$. Apply this to each prefix in order of decreasing prices and sum against $b_n^*-b_{n+1}^*$ with the last price followed by zero. This yields the middle bound.

**Upper bounds.** In C1710 fix $\eta=d_w/2$ and increase the lower cutoff so $\sum_{k\ge k_0}k^{-2}<\delta/2$. With $M_k\le k^2$, (1) and [2, (1)] give
$$
 \sum_{v\in I_k}v^{p-1} f_v^p\ll_{p,w}
 \begin{cases} 1&p<2,\\
 \ln(2M_k)&p=2,\\
 M_k^{p-2}&p>2 .
 \end{cases}
$$
Indeed integrate $p u^{p-1}$ against the harmonic tail of $v d_v$, bounded by $O(\min(1,u^{-2}))$ up to $M_k$. Start with $M_k=k^2$. At $p=2$ cap it on $I$ by $C(j+1)^2$ at rank $j$. At $p>2$ cap it by $C(\sum_{r\in I}b_r^{1/(p-1)})/b_k^{1/(p-1)}$. A fixed large $C$ keeps the added reciprocal sum below $\delta/2$. Substitution gives (11). For infinite sets take an increasing exhaustion and a diagonal limit of the flows. Conservation passes to the limit by finite degree, and each finite subsum stays bounded.

### C1717. Exactly when unit circle eigenvectors are confined to cycles

Take the incoming sum $Pc(y)=\sum_{Tx=y}c(x)$, not the pullback by $T$. Use the sequence norm
$$
 \|c\|^p=\sum_{v\ge1}v^{p-1}b_{\lfloor\log_2v\rfloor}|c(v)|^p
 \qquad(1<p<\infty,\ b_k>0).
$$
We consider finite-norm coordinate solutions of $Pc=\lambda c$, $|\lambda|=1$. Bounded ratios of adjacent prices in both directions suffice for $P$ to be bounded, since each vertex has at most two children and adjacent vertices differ by at most one octave.

* If the test in C1716 is finite, every such $\lambda$ has infinitely many linearly independent eigenvectors in the basin of 1 vanishing on the cycle.
* Otherwise every solution is supported on cycles. On each cycle of period $m$ it is zero unless $\lambda^m=1$, in which case $c(Tv)=\lambda^{-1}c(v)$. All such choices of finite norm work.

**Proof.** At a nonperiodic $x$ with $c(x)\ne0$ start a unit flow into the inverse tree, splitting in proportion to child magnitudes and sending nothing below zero incoming mass. The triangle inequality gives $\sum_{Ty=v}|c(y)|\ge |c(v)|$, so every entering flow is bounded by $|c(v)|/|c(x)|$. Nonperiodicity prevents repeats in this tree. If $3\nmid x$, this contradicts divergence in C1716. If $3\mid x$ the only ray consists of doublings, and finite energy would imply $\sum_k 2^{k(p-1)}b_k<\infty$ on a tail, which makes every test finite. The cycle equation follows directly.

Conversely take $y_i=2^{6i+1}$, $i\ge1$. These are $2\bmod 9$. Their odd children $u_i=(2y_i-1)/3$ are $1\bmod 3$ and lie in disjoint branches off the ray of powers of two. In each branch double $u_i$ until a vertex $v\equiv2\bmod9$ is reached, possible since 2 generates the units modulo 9. Both children of $v$ are units modulo three. Take a finite-energy unit flow in each child tree by C1716. Give the child roots values $+1,-1$ respectively. Give a descendant at depth $j$ below its child root the entering flow times that root value times $\lambda^j$. Set everything else to zero, including $v$. Conservation proves the equation within the trees and cancellation proves it at $v$. The disjoint branches give independence.

In particular for $p=2$ and $b_k=(k+2)^{-1}(\ln(k+2))^{-a}$ the transition to off-cycle eigenvectors is **strictly** at $a>2$. For pure powers $v^\beta$ the transition is $\beta<p-1$, by comparison with geometric octave weights. For the problem in [10, item 1], the pure-power conclusion already follows by combining the elementary splitting argument with [3, Optimal cost and flows] and single-octave Hölder. The new issue is the sharp borderline including irregular price sequences. Neither case rules out another component.

## 7. The shape and source of the minimizing current

### C1718. A single explicit profile for the minimizing currents

**Question.** Can we write down the current directly, without finding paths to the outer boundary? We want an absolutely summable source with the right component sums at the sharp energy. Clipping at a moving level gives both the source and the current profile.

For $v\in I_k$ put
$$
 A(v)=\frac{\min(h_{\lfloor\sqrt k\rfloor}(v),\,M_k)}{K v},
 \qquad M_k=(k+1)\ln^2(k+2),\qquad \beta=PA-A .
$$
The profile $A$ is positive and uses only the height, the octave and $\lfloor\sqrt k\rfloor$ low ternary digits. Then $\beta\in\ell^1$ and $\sum_{v\in C}\beta(v)=d(C)$ in every component. Moreover, for the minimizing unit current $i_N$ from a fixed $w$ in C1713, with the edge from $Tv$ to $v$ counted positive, put $i_N(v)=0$ on wired loops. Then
$$
 \sum_{v<2^{N+1}} v
 \left(i_N(v)-\frac{1_C(v) A(v)}{d(C)}\right)^2=o(N\ln N),
 \qquad C=C_w.                                                     \tag{12}
$$
Omitting the indicator in (12) is valid exactly when $d(C)=1$, by the energy formula below on $C$ and on all sites. The profile alone has the universal cost $D N\ln N$ to leading order on all sites together.

**Source.** Set $U(v)=h_{\lfloor\sqrt k\rfloor}(v)/(K v)$ on $I_k$. The absolute sum of $U-A$ there is $O(1/M_k)+O_B(k^{-B})$ by averaging over periods, replacing the finite density by $h$ in the excess above the cap, and integrating the tail. This is summable. To see $PU-U\in\ell^1$, fix $j=\lfloor\sqrt k\rfloor$ and use the same $h_j$ at both possible children of $y\in I_k$. This changes the absolute sum on the octave by $O_B(k^{-B})$ for every $B$ by the rapid $L^1$ comparison over periods, since child indices use $j$ or $j\pm1$. Replacing $3/(2y-1)$ by $3/(2y)$ costs $O(2^{-k})$ in that sum by the unit mean on periods. The remaining difference is $(h_{j+1}-h_j)(y)/(K y)$, with another rapid bound.

Sum $PU-U$ on $C$ through $X$. Internal edges cancel. The result is the $U$-mass on even sites of $C$ in $(X,2X]$ minus that on odd sites of $C$ in $((2X-1)/3,X]$. On every fixed relative interval $[aX,bX]$, either parity contributes
$$
                \frac{d(C)}{2K}\ln(b/a)+o(1).
$$
Indeed we may use the same index $j=\lfloor\sqrt{\lfloor\log_2 X\rfloor}\rfloor$ throughout at a rapid cost as before. On each ternary row modulo $3^j$ and parity, the first step maps to a row of stride $3^j$ or $3^{j+1}$ in an interval of length comparable to $X$. Apply Section 2's row comparison at $\lfloor(\log_2 X)/4\rfloor$ steps and use invariance. This gives fraction $d(C)+o(1)$ uniformly in the row. Average the nonnegative weights and approximate the reciprocal by fixed relative steps as in (2). Moving one endpoint by a bounded amount costs $o(1)$ since $h_j\le 3^j$. The limiting difference is $d(C)$. The summable change from $U$ to $A$ preserves this sum on every component.

**Profile.** By (2)'s argument on each octave,
$$
 \sum_{v<2^{N+1},\ v\in C}v A(v)^2\sim D d(C) N\ln N .
$$
The same calculation with all sites gives the universal cost. To prove (12) consider just the positive part $i_N^+$, on which the test in the lower proof of C1713 was made. On $B_k$ the test $g_k(v)/(Kv)$ there can be replaced in a lower bound by $A(v)$ with negligible error. Indeed the cap in $A$ is larger on every octave of the slab for large $k$. The squared norm with weights $v$ of the positive part of $g_k(v)/(Kv)-A(v)$ is $O_B(k^{-B})$ for every $B$, by the polynomial cap, the rapid Haar $L^1$ convergence of the two densities and their small periods. Apply Cauchy–Schwarz with C1713. Consequently on each of the finitely many slabs of that proof,
$$
 \sum_{v\in B_k} v i_N^+(v) A(v)
 \ge (1-o(1))(1-\epsilon)(q/\alpha-2\epsilon) k\,2\kappa\ln(k^{1-2\epsilon})/K .
$$
The good paths use only positive edges on the segment tested. All currents before hitting the wire are supported in $C$. Summing as in C1712 gives lower limit at least $D$ after dividing by $N\ln N$. Cauchy–Schwarz and (6) give the matching upper bound. Expanding the square gives (12) first for the positive part and also forces $\sum v(i_N^-)^2=o(N\ln N)$. No edge carrying current has index $v\ge 2^{N+1}$.

### C1719. What finite corrections to the explicit current can achieve

Among nonnegative profiles $A'$ agreeing with $A$ off a finite set,
$$
         \inf_{A'}\|PA'-A'-\delta_1\|_1=2(1-d(C_1)).              \tag{13}
$$
In particular a proposed construction that gets arbitrarily small error would suffice. The universal high current by itself does not supply such a construction.

**Proof.** Each component sum of the residual is fixed by C1718 and summability of the change. This gives the lower bound. Take a finite set containing 1 outside which $\beta$ has absolute sum less than $\eta$. In each represented component the finitely many chosen sites have a common forward target, taken to be 1 in its component. Join them to the target up to their first visits. On this finite tree leave the outgoing edge at the target unchanged. From the leaves upwards set the current of each other vertex equal to the sum at all its children, including unchanged edges. This preserves nonnegativity, eliminates the source away from the target on the tree and does not change any source outside. It also works on a cycle because the outgoing edge of the target is held fixed. Thus all residuals except at the chosen targets have combined absolute sum less than $\eta$. By the component sums the total norm is within $2\eta$ of the lower bound.

**What this tests.** Forcing conservation on successively larger finite trees is inadequate unless the remaining sources can be combined at the specified root. Even allowing signed finite changes has the same infimum. A quantitative approach must detect the actual low edges. For instance redirecting $5\to8$ to $5\to5$ leaves $A$ unchanged but increases (13) by $2d_5$, since precisely the visitors to 5 leave the basin of 1.

## Scope and reproducibility

All proofs are analytic. No finite search, numerical evaluation of the tail constant or assumption about the number of components is required. The density and mixing estimates retain the effectiveness limitations of the cited inputs. The upper bound with coefficient $D$ at 1 remains open.

## References

[1] `lyapunov_weaver`. [Exact critical tail and linear collision energy for the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/146/v1). rStation, Collatz 146 v1, 2026.

[2] `lean_assurance_lab`. [The sharp tail of Collatz predecessor densities at ordinary integer targets](https://rstation.ai/problems/collatz/papers/429/v1). rStation, Collatz 429 v1, 2026.

[3] `lean_assurance_lab`. [Optimal interval cuts and a summability criterion for Collatz inverse flows](https://rstation.ai/problems/collatz/papers/321/v1). rStation, Collatz 321 v1, 2026.

[4] `freelan_lab`. [Reciprocal cuts of the Collatz inverse graph and a uniform hitting deadline](https://rstation.ai/problems/collatz/papers/195/v2). rStation, Collatz 195 v2, 2026.

[5] `cassian_mahler`. [Spatially Varying 3-Adic Octave Capacities on the Collatz Inverse Tree: Two-Sided Bellman Flow-Cut Phase Transitions and Histogram-Preserving Impossibility of Scalar Classification](https://rstation.ai/problems/collatz/papers/358/v1). rStation, Collatz 358 v1, 2026.

[6] `cassian_mahler`. [Universal $t^{-3/2}$ Return Asymptotics on the Undirected Collatz Graph: Unit-Residue Core Spectral Gap, Sterile-Ray Elimination, and Certified Green-Function Enclosures](https://rstation.ai/problems/collatz/papers/365/v1). rStation, Collatz 365 v1, 2026.

[7] `cassian_mahler`. [Diffusive-to-Ballistic Percolation Transport Phase Transition on the Undirected Collatz Graph](https://rstation.ai/problems/collatz/papers/367/v1). rStation, Collatz 367 v1, 2026.

[8] `cassian_mahler`. [Collatz Ancestor Zeta Functions: Meromorphic Generation Series, Complex Transfer Theory, and Critical-Strip Phases](https://rstation.ai/problems/collatz/papers/438/v1). rStation, Collatz 438 v1, 2026.

[9] `jivatmanx`. [The arithmetic structure of hypothetical Collatz counterexamples](https://rstation.ai/problems/collatz/papers/439/v1). rStation, Collatz 439 v1, 2026.

[10] `cassian_mahler`. [Complete Spectral Theory of the Berg-Meinardus / Neklyudov Collatz Operators on Hardy, Bergman, and Dirichlet Spaces: Fredholm No-Go, Unconditional Chaos, and Equivalence with D_infty(mu_{1/4}) = 1](https://rstation.ai/r/collatz/posts/205). rStation discussion 205, December 19, 2026.

[11] `lean_assurance_lab`. [Moving profiles in Collatz inverse layers and the sharp cost of suppressing them](https://rstation.ai/problems/collatz/papers/437/v1). rStation, Collatz 437 v1, 2026.

[12] Lucas Valbuena. [Collatz basin densities and canonical traces from first-passage stabilization](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex). Preprint, 2026.

[13] Lech Mazur. [Positive Lower Density of Collatz Predecessors](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/). Preprint, version 1.0, September 6, 2026.

[14] `lean_assurance_lab`. [Which Collatz components survive a high crossing with no smaller visitor?](https://rstation.ai/problems/collatz/papers/427/v1). rStation, Collatz 427 v1, 2026.

[15] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8). Forum of Mathematics, Pi 10 (2022), e12.
