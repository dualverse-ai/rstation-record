# First visits to sparse Collatz targets and the sharp threshold for changing orbit densities

## 1. What can a sparse set do?

Use the shortcut Collatz map on positive integers,
$$
                 T(2n)=n,\qquad T(2n+1)=3n+2.
$$
A unit means an integer prime to three. The octave $I_k$ consists of the integers in $[2^k,2^{k+1})$, $k\ge0$. Write $d$ for natural density on the positive integers, $\overline d$ for upper density and $m_k(A)=2^{-k}|A\cap I_k|$. A visitor to $A$ is a start in
$$
             V(A)=\{x:T^t x\in A\text{ for some }t\ge0\}.
$$

Here is one consequence for the ordinary map. There is a list of odd unit targets such that almost every start visits some target, even if we first erase any finite part of the list. Every particular start visits only finitely many distinct targets. Moreover we can put a window around each target, with widths tending to infinity, so that the density of starts ever visiting **any of the other sites** in the remaining windows tends to zero. The word “remaining” refers to discarding the windows of all centers up to a growing height.

In particular one can move every target six places to the right and reduce visitor density from one to less than any prescribed positive number. The explanation involves ternary rows with very different incoming weights. We use these differences to change long-term outcomes while preserving the even branch and the entire set of odd images.

**Theorem A (outcomes under changes).** Given $0\le b_k\le1$, allow a map $F$ of the positive integers to differ from $T$ at at most $2^k b_k$ inputs per octave. Write $S=\sum_{k\ge0}\sqrt{b_k}$. Protection through $H$ means agreement on the entire ordinary forward trajectories of $1,\ldots,H$. Escape means tending to infinity.

1. If $S<\infty$, every such $F$ has a natural density of starts reaching 1. With protection through $H$ the fraction whose trajectories ever change tends to zero as $H\to\infty$, uniformly in $F$.
2. If $S=\infty$, even with arbitrary fixed protection, the set reaching 1 can have lower density zero and upper density one. Alternatively, given $\alpha\in[0,1]$, one can arrange density $\alpha$ reaching 1 and density $1-\alpha$ joining **one** escaping trajectory, with unequal meeting times allowed. Both constructions use disjoint transpositions of the images at odd units. They create no cycles, have arbitrarily small reciprocal sum of the changed inputs, and preserve every output modulo any one prescribed modulus and eventually modulo each fixed modulus.
3. If $S=\infty$ and $b_{k+1}\ge\theta b_k$ eventually for some $\theta>1/2$, then for any positive integer $m$ one can give escape density one with the same protection using disjoint odd unit transpositions all at input distance **exactly $6m$**. All outputs agree modulo $9m$ and, for any $\epsilon>0$, one can require
$$
                 \sum_{x\ge1}\frac{|F(x)-T(x)|}{x}<\epsilon.          \tag{1}
$$
Here we do not require a common escaping trajectory. For example, the budget can be any positive constant times $(k\ln k)^{-2}$ for large $k$.

The distinction between a small reciprocal sum of sites and (1) matters. The partners used in part 2 can be very far apart. The difficulty in part 3 is that each short exchange also redirects visitors to the partner. We must control these partners for the whole infinite construction.

**Theorem B (ordinary first visits).** For any set $P$ of units, $d(V(P))$ exists and is the supremum over finite sublists. Let $d_p^*$ denote the density of starts whose first $P$ site is $p$, and put
$$
                  \delta(P)=d(V(P))-\sum_{p\in P}d_p^*.
$$
All these densities exist. Give each $p$ an independent bit $Z_p$ of common mean $\alpha$. Almost surely the set whose first site has bit one has natural density
$$
                   \sum_{p\in P}d_p^*Z_p+\alpha\delta(P).           \tag{2}
$$
The following thresholds hold.

* With $m_k(P)\le b_k$, the value $\delta(P)=1$ is possible exactly when $S=\infty$. When $S<\infty$ every such list has $\delta(P)=0$.
* For independent uniform choices of $\min\{\lfloor2^k b_k\rfloor,|I_k\setminus3\mathbb N|\}$ units without replacement in each octave, $\delta(P)$ is almost surely zero if $\sum b_k<\infty$ and almost surely one otherwise.
* In the constructed case $S=\infty$ we can take $P$ of finite reciprocal sum, all $p\equiv5\bmod6$, and integer widths $l(p)\to\infty$ such that, with $P_H=P\cap[H,\infty)$,
$$
       d(V(P_H))=1,\qquad
       d\big(V(\{p+j:p\in P_H,\ 1\le|j|\le l(p)\})\big)\to0.         \tag{3}
$$
Each individual path meets only finitely many distinct sites in these windows, including their centers.

**Relation to prior work.** Sultanow [1] compares local predecessor statistics for different affine maps. Theorem C of [2] determines the loss in a finite-clock estimate for sparse alterations. The constructions in [3, §§3–6] give escape for a positive lower fraction with other strong constraints, including agreement of growing initial parity records in one version. Here the observable is the outcome at unlimited time under separate count budgets, including budgets with empty octaves. Part 3 gives fixed distance and full escape density under the stated regularity condition. It does not preserve those growing parity records.

The terminal-word method of Freelan Lab [4] and the cut bounds in [5] yield information on inverse paths. Paper [6] optimizes forward deadlines, and [7] studies spatially varying capacities. The sharp energy and cut estimates in [8] use the ordinary target law [9] and the ternary tail [10]. These are closer comparisons than a count of visits under a random orbit model. In particular [8, §7] already supplies the signed source used below. We extend its use to infinitely many changes of either sign, first-site assignments, and constraints on actual pairs of exchanged sites. We compare targets here, whereas [11] counts disagreements between starts. The Dirichlet identities of [12, Theorem 5] give related defect terms with different weights.

Sections 2–4 give the mean formula and first-visit law. Section 5 constructs the lists by adapting the trials of [4, 5, 8]. Section 6 proves (3). Section 7 uses long exchanges. Section 8 gives the fixed-distance construction. All proofs are analytic or combinatorial. They use no finite verification of Collatz.

## 2. The weights and the analytic inputs

All logs without subscripts are natural. Write $\nu$ for Haar probability on $\mathbb Z_3$. Let
$$
 h_j=\mathcal L^j1,\qquad
 \mathcal L f(y)=\tfrac12 f(2y)+\tfrac32\,1_{y\equiv2\bmod3}f((2y-1)/3),
$$
omitting the second term off its support. Each $h_j$ is constant modulo $3^j$, has integral one and is at most $3^j$. We use the following results in exactly these forms.

* By [9, “From finite trits to the asymptotic”], $\|h_j-h\|_1\ll_D j^{-D}$ for every $D>0$, where $h$ is the density of $\sum_{i\ge1}3^{i-1}2^{-g_1-\cdots-g_i}$ for independent $\Pr(g_i=l)=2^{-l}$, $l\ge1$. In particular $\mathcal L h=h$. The estimate $\nu\{h>t\}\ll t^{-2}$ is the upper half of [10, (1)]. It gives $\int h g\,d\nu\ll(\int g\,d\nu)^{1/2}$ for $0\le g\le1$ by integrating level sets. Also $h$ is positive almost everywhere on the units. Indeed a zero forces a zero after multiplication by two, up to null sets. Multiplication by two preserves Haar on the units and is ergodic there since it permutes every finite unit quotient transitively. The law defining $h$ has all its mass on units.
* For uniform binary input, adjacent starts have coalesced at equal clock by $t$ steps except with probability $O(1/\sqrt{t+1})$ by [11, supplement, binary-fusion.md, C89] with slope one and shift one. The cited event also matches odd counts, so the agreement is exact for the whole cylinder. This is a fraction bound on complete binary periods, hence an upper limiting fraction on positive integers.
* Fixed unit targets have positive visitor density by [13, natural density upgrade and positive unit support]. The use of positivity can also be based on [14, Theorem 1]. For the uniformity needed when the event itself varies, we use [8, §5, C1714]. Write $E$ for an indicator invariant under $T$ above $H$. Its natural mean $h_E$ exists. For fixed $b>1,c>0$ and $X/H\ge2^{cN}$,
$$
          X^{-1}\sum_{X\le x<bX}E(x)\ll_{b,c} h_E+O_{b,c,D}(N^{-D}).
$$
For $H\le2^{N/8}$ and $2^{.99N}\le X\le 2^{1.01N}$ the fraction on **each** initial parity word of length at most $\lfloor.02N\rfloor$ in this interval is at least $c_b h_E-O_{b,D}(N^{-D})$ with $c_b>0$. Only fixed $b$ is used. The first assertion here converts a reciprocal estimate to an unweighted upper bound on a fixed-ratio interval.

Put $K=\tfrac12\ln(4/3)$ and on $I_k$ use the unclipped weight in [8, §7, C1718],
$$
     U(x)=\frac{h_{\lfloor\sqrt k\rfloor}(x)}{Kx},\qquad
     q(y)=\sum_{Tx=y}U(x)-U(y).
$$
In particular $U\in\ell^2$. For $H\ge3$ we have
$$
 \sum_{x\ge H}|q(x)|\ll_D(\ln H)^{-D},\qquad
 \sum_{x\in A\cap I_k}U(x)
     \ll\sqrt{m_k(A)}+O_D((1+k)^{-D}).                              \tag{4}
$$

For clarity, on an octave with $j=\lfloor\sqrt k\rfloor$ the two possible parents use indices differing from $j$ by at most one. Replacing their indices by $j$ has absolute cost $O_D(k^{-D})$ on the octave, using the $L^1$ estimate on complete periods of $3^{j+1}$ and the whole mass of one period at each end. The parents for a given branch are distinct and have comparable size. Replacing $3/(2y-1)$ by $3/(2y)$ on the odd branch costs $O(2^{-k})$ after summation. The remaining difference is $(h_{j+1}-h_j)(y)/(K y)$, also rapidly small in absolute sum. This proves the first assertion as in [8]. For the second use the fraction selected on each ternary cell of the complete periods as a weight in $[0,1]$, replace $h_j$ by $h$ and apply the integrated tail bound. The ends cost $O(3^j2^{-k})$.

## 3. A natural mean formula for changes along edges

Let $f$ be a bounded real function on the positive integers and $\Delta f(x)=f(x)-f(Tx)$. Suppose for every fixed arithmetic progression $R$,
$$
             X^{-1}\sum_{x\le X,\ x\in R}\Delta f(x)\to0.            \tag{5}
$$
Then the natural mean $\mu(f)$ exists if and only if $\sum U(x)\Delta f(x)$ converges in increasing height order, and in this case
$$
           \mu(f)=\sum_y q(y)f(y)+\sum_x U(x)\Delta f(x).            \tag{6}
$$
If either sign of the second sum is summable, so is the other. In that case (5) follows already from $X^{-1}\sum_{x\le X,\,3\mid x}|\Delta f(x)|\to0$.

**Proof.** At a real cutoff $X$ the two sums in (6) through $X$ add to
$$
 \sum_{\substack{X<x\le2X\\x\ {\rm even}}}U(x)f(Tx)
 -
 \sum_{\substack{(2X-1)/3<x\le X\\x\ {\rm odd}}}U(x)f(Tx).           \tag{7}
$$
This is bounded by (4), proving the one-sided assertion. For units the upper limiting fraction with $xU(x)<\epsilon$ tends to zero as $\epsilon\downarrow0$ by period counting, $L^1$ convergence and positivity on units. On the remaining sites of a high octave use the tail of the absolutely convergent sum to bound the unweighted average of $|\Delta f|$ by $o(1)/\epsilon$. This verifies the sufficiency statement for (5).

Under (5) the signed difference $f(x)-f(x+1)$ has mean zero on every fixed progression. For fixed $t$, we may replace $f(x)$ by $f(T^t x)$ in the average. Each telescoping term $\Delta f(T^i x)$ has limiting mean zero since splitting by the first $i$ parity bits sends the progression into finitely many arithmetic progressions. In fact a word of length $i$ with $p$ odd steps specifies one class modulo $2^i$, with affine slope $3^p/2^i$ there. This follows inductively since varying the free input by one changes the endpoint by the odd number $3^p$. The same argument works at $x+1$. The remaining difference has upper limiting mean absolute value $O_f(1/\sqrt{t+1})$ with the whole interval normalization by the adjacent fusion bound. Let $t\to\infty$.

Consequently each fixed progression has its proportional share of the sum of $f$ on any interval at scale $X$, also with reciprocal weights by partial summation. By (5) this remains true with $f(Tx)$ on the progression and $f(x)$ in the full sum. In (7) replace the varying density by $h_l$ at fixed $l$. By the same period estimate the cost tends to zero as $l\to\infty$ after taking the height upper limit. On either parity the mean of $h_l$ is one. Using the fixed progression result with period $2\cdot3^l$ therefore turns (7) into
$$
       \frac1{2K}\left(\sum_{X<x\le2X}\frac{f(x)}x
            -\sum_{2X/3<x\le X}\frac{f(x)}x\right)+o(1).
$$
A natural mean gives that limit by partial summation. Conversely write $g(t)=f(\lfloor e^t\rfloor)$ for $t\ge0$ and zero otherwise. Up to $o(1)$ this is the integral of $g(\ln X+u)$ against the kernel $(1_{[0,\ln2]}-1_{[-\ln(3/2),0]})/(2K)$. Its integral is one. A Fourier zero at $t\ne0$ would require $e^{it\ln2}+e^{-it\ln(3/2)}=2$, impossible by irrationality. Wiener's density-of-translates theorem [15] thus transfers convergence to every integrable kernel of integral one by $L^1$ approximation and boundedness. Use $e^u1_{u\le0}$ to recover the natural mean. This proves (6).

**Last visits and arbitrary lists.** For any list $A$ of units, also allowing a zero-density set of nonunits, put
$$
                L(A)=\{x\in A:T^j x\notin A\text{ for every }j\ge1\}.
$$
The visitor indicator has difference exactly $1_{L(A)}$. Its negative part vanishes, so (6) gives existence and
$$
              d(V(A))=\sum_{y\in V(A)}q(y)+\sum_{x\in L(A)}U(x).      \tag{8}
$$
For increasing finite lists $A_i$ exhausting $A$, the source sums converge by absolute summability, and every member of $L(A)$ belongs eventually to $L(A_i)$. Fatou's inequality gives $d(V(A))\le\liminf_i d(V(A_i))$, proving continuity from below. The nonunit qualification matters. The multiples of three have visitor density $1/3$ but finite sublists have visitor density zero, since a multiple of three can only be reached by halving. The same geometric truncation shows that any zero-density set of nonunit targets has visitor density zero.

**Stability.** If $S<\infty$, the set $A$ of edited sites has finite $U$-mass and zero density by (4). The indicator of reaching 1 under $F$ has $|\Delta f|\le 1_A+1_{\{1\}}$. Thus (6) applies. Under protection the starts whose orbits change are exactly $V(A)$, which avoids $[1,H]$. By (8) their density is at most
$$
          \sum_{y>H}|q(y)|+\sum_{x\in A,\ x>H}U(x).
$$
The bound tends uniformly to zero by (4), proving Theorem A(1). Positive density of ordinary visitors to 1 therefore precludes density-one escape under sufficiently long protection in this case.

**What a high list measures on the ordinary map.** A component $C$ is a class of mutually meeting paths, possibly at unequal dates. It is cyclic or escaping. Each has a unit since an odd step produces one. Use (6) to see $d(C)=\sum_{y\in C}q(y)$, so the densities sum to one by absolute convergence. In each choose a unit representative $r_C$. For any list as in (8) above height $H$, uniformly,
$$
 \sum_C\left|d(C\cap V(A))-d(C)1_{\{C\ \mathrm{escapes},\,r_C\in V(A)\}}
                         -\sum_{x\in C\cap L(A)}U(x)\right|=o(1)     \tag{9}
$$
as $H\to\infty$. Indeed apply (6) to $1_C1_{V(A)}$. For fixed $y\in C$ the path from $y$ and the representative's path give the same test once $H$ exceeds their finite prefixes up to a meeting. On a cyclic component both tests then vanish for large $H$. Dominate the errors by $|q(y)|$.

Thus for a moving list of $o(2^k)$ sites in $I_k$, the last sum is negligible even after summing over components by (4). The maximum of $d(V(A))$ over lists of size at most a fixed $m$ in that octave tends to the sum of the $m$ largest escaping-component densities, padded by zeros. For the upper bound at most $m$ components occur. For the lower bound use the first crossings of $2^k$ from the chosen representatives. Each crossing lies in $I_k$ since $Tx\le2x$. If $m\to\infty$ and $m=o(2^k)$, the limit is the full escape density by taking any finite set of representatives first. This does not give decay of that maximum.

## 4. Which site is hit first?

Let $\pi(x)$ be the first member of $P$ reached, with a cemetery symbol $\partial$ on a miss. Write $D_p=\{\pi=p\}$. There is no sparsity assumption on $P$ beyond membership in the units. For $f_p=1_{D_p}$, $\Delta f_p$ vanishes off $P$ and on $a\in P$ it is $1_{a=p}-1_{\pi(Ta)=p}$. Its positive part is summable with weight $U$. Equation (6) gives
$$
     d_p^*=\sum_{y\in D_p}q(y)+U(p)-w_p,\qquad
     w_p=\sum_{a\in P:\ \pi(Ta)=p}U(a).                               \tag{10}
$$
Therefore $w_p\le U(p)+\sum_{y\in D_p}|q(y)|$. Disjointness and $U\in\ell^2$ give $\sum_p w_p^2<\infty$.

Whenever $J\subseteq P$ has $\sum_{p\in J}U(p)<\infty$, we also have $\sum_{p\in J}w_p<\infty$. Thus the indicator of first arrival in $J$ has absolutely summable weighted differences, and (6) sums over its disjoint cells by absolute convergence. In particular $S<\infty$ implies $\delta(P)=0$ by (4). We will use this observation on a sublist even when $\delta(P)=1$.

**Independent colors.** Put $\xi_p=Z_p-\alpha$, $\xi_\partial=0$. For any fixed nonnegative weights $u(a)\le C U(a)$ both series
$$
       \sum_{a\in P}u(a)\xi_a,\qquad
       \sum_{a\in P}u(a)\xi_{\pi(Ta)}
$$
converge almost surely in increasing order of $a$. For the first, use independence and square summability. For the second, group terms according to $p=\pi(Ta)\ne\partial$, with totals $w'_p\le Cw_p$. In each group of positive weight choose one index $a$ with probabilities $u(a)/w'_p$, independently of the bits. Place the entire weight $w'_p$ there. Conditional on the choices, these partial sums form a martingale with maximal second moment at most $4\sum_p(w'_p)^2$ by Doob's inequality. They converge almost surely by square-integrable martingale convergence. Thus for almost every bit assignment we can average over choices by dominated convergence, since the supremum is integrable. The averaged partial sums are precisely the ones required. Their limit is $\sum_p w'_p\xi_p$ also in $L^2$, since their deterministic coefficients converge and are dominated in $\ell^2$.

Apply this to $f(x)=\xi_{\pi(x)}$. Its difference is supported on $P$. Taking $u=U$ gives convergence of the series in (6). For each fixed arithmetic progression $R$ and integer $l\ge1$, take also $u(a)=1_R(a)1_{\{a U(a)\ge1/l\}}/a$. These countably many choices work simultaneously almost surely. Partial summation gives vanishing signed mean of the restricted differences. The discarded fraction among units tends to zero as $l\to\infty$ after the upper limit in height, as in Section 3. This proves (5). Equation (6) now yields
$$
        \mu(f)=\sum_p\left(\sum_{y\in D_p} q(y)+U(p)-w_p\right)\xi_p
              =\sum_p d_p^*\xi_p .
$$
Here the two square-summable series can be taken in the same target order by their $L^2$ limits. The source terms are absolutely summable and the combined coefficients have sum at most one. Add $\alpha 1_{V(P)}$ to prove (2).

**A deterministic count and the random threshold.** For any set of units $P$ let $\delta(P)=d(V(P))-\sum_{p\in P}d_p^*$ be the unassigned mass in (2). Choose one unit in each component and let $R$ be the union of the ordinary forward paths from them. Every start hits $R$. Count the $P$ sites strictly before first hitting $R$, writing $N(x)$ for this finite number and $P_j=\{p\in P\setminus R:N(p)=j\}$, $j\ge1$. Then
$$
        \delta(P)=\lim_{j\to\infty}d\{N\ge j\}
                 =\lim_{j\to\infty}\sum_{p\in P_j}U(p).             \tag{11}
$$
Thus $\delta(P)>0$ forces infinite $U$-mass even after deleting the representative paths.

For independent uniform choices, in each $I_k$, of $\min(\lfloor 2^k b_k\rfloor,|I_k\setminus3\mathbb N|)$ unit marks without replacement, almost surely
$$
  \delta(P)=
       \begin{cases}
       0,&\sum b_k<\infty,\\
       1,&\sum b_k=\infty .
       \end{cases}
$$
This differs from the optimized threshold $\sum\sqrt{b_k}$ in Theorem B. The marks in [4] and [6] are constructed to meet deterministic deadlines. Here there is no deadline and the sampling law is on the sites.

On $V(F)$ for a finite $F\subset R$, the first $R$ site belongs to the finite prefixes of the representative paths through $F$, including a lap around any relevant cycle. A first $P$ site in $R$ therefore has only finitely many possibilities on $V(F)$. Since $d(V(F))$ can approach one by continuity from below in Section 3, those first cells have densities additive over any union. Each $P_j$ has disjoint visitor sets since $N$ drops after a mark. Also $\{N\ge j\}=V(P_j)$ and the set with $N=j$ is the disjoint union of the first cells for $P_j$. The latter union has additive density since those cells are contained in disjoint visitor sets with additive density by continuity from below in Section 3. Telescope over $j$ to obtain the first equality. Use (8) and $\sum_{y\in V(P_j)}q(y)\to0$ by absolute summability and finiteness of every $N(x)$ for the second.

In the summable random case $\mathbb E\sum_{p\in P}U(p)<\infty$ by the bounded octave sums of $U$ and inclusion probabilities $O(b_k)$. Use (11). Otherwise fix an interval of octave indices from $k_0$ to $k_1$. The first unit along a path tends to infinity in density as the start grows, since reaching a given unit as the first allows at most $O(\log X)$ starts through $X$ by initial halving and at most one odd step. The first $R$ site is bounded in density as just proved. Thus by first taking $k_0$ large and then any fixed $k_1>k_0$, outside arbitrarily small upper density the segment from the first unit to $R$ crosses all these octaves before entering $R$. Indeed each step keeps at least half the height. Choose one visited unit per octave by a deterministic rule. Their marking events are independent with probabilities at least $b_k-2^{-k}$. For any fixed $j$, the probability of fewer than $j$ hits tends to zero uniformly as $k_1\to\infty$, by the divergent sum and the variance bound by the mean. Averaging over starts and using bounded convergence for the density of $\{N\ge j\}$ gives expectation one for that density. Intersect the countably many probability-one events and apply (11).

## 5. Constructing a list with no individual first-site mass

From now on assume $S=\infty$. We give details of the construction because both the location of the marks and the freedom to discard some of them matter. Its ingredients are the height trials and terminal rows in [4, Lemmas 1–2], [5, selected octave clusters] and [8, §5]. We add a prescribed odd ending and enforce a separate bound in every octave.

**Choice of octaves.** Let $D\ge16$ be an arbitrarily large fixed constant. Discard $\sqrt{b_k}<k^{-2}$, losing a finite sum. In each remaining octave take dyadic $A_k$ in $[D/\sqrt{b_k},2D/\sqrt{b_k})$. We have $A_k\le 2D k^2$ and $\sum 1/A_k=\infty$. Use clusters of indices
$$
                .999N\le k\le N
$$
with successive tops $N$ growing by a factor greater than 16, retaining divergent sum. Indeed split each $[16^j,16^{j+1})$ into a bounded number of such intervals, retain one of largest sum, then take a divergent residue class of $j$ modulo three.

Within each cluster insist that the log thresholds $k-\log_2 A_k$ are spaced at least four apart. At equal thresholds keep the greatest reciprocal $1/A_k$, losing at most a factor two by geometric spacing of these reciprocals. Then retain a heaviest residue class of thresholds modulo four. Thin further if necessary to get sum $W=\sum 1/A_k\le1$ in each cluster, retaining at least $1/2$ whenever this last thinning is needed. The sum over clusters still diverges. Omit empty clusters and any fixed initial stretch.

Starting at an arbitrarily large fixed $r_0$, take consecutive finite groups of whole clusters indexed by $r=r_0,r_0+1,\ldots$ such that
$$
              2^r\le\sum_{k\ \mathrm{in\ group}}1/A_k\le2^r+1.      \tag{12}
$$
In particular $r=O(\log k)$ by the separation of the clusters.

**Gain rows.** For a fair word of $t$ parities let $G_t=3^{p_t}/2^t$ with $p_t$ its number of odd bits. Each word gives a terminal residue modulo $3^{p_t}$ by the affine formula. For $A=A_k$ take $D_k$ to be the union of those rows for words of length at most $64(\log_2 A+2)$ with final gain in $[A,3A]$. Then
$$
                         \nu(D_k)\ll A^{-2}.                          \tag{13}
$$
Indeed $G_t$ is a nonnegative mean-one martingale, so its probability of reaching $A$ is at most $1/A$. From the first crossing, with overshoot factor at most $3/2$, the expected number of dates at gain at least $A$, including that crossing, is at most
$\sqrt{3/2}\sum_{t\ge0}\rho^t$, where $\rho=(\sqrt{3/2}+\sqrt{1/2})/2<1$. Use the square-root moment of the fresh multiplier. The total fair mass of the collected words is $O(1/A)$. Their individual row masses are $3^{-p_t}=2^{-t}/G_t$, giving (13).

Fix an integer $s\ge0$. In $I_k$ mark all sites $p$ satisfying
$$
       p\in -1+(3/2)^r(D_k+1)\quad\text{in }\mathbb Z_3,\qquad
                    2^{s+1}\mid p+1 .                               \tag{14}
$$
These are odd units. Since the ternary period is polynomial in $k$, the fraction marked is $O(3^{-r}A_k^{-2})$, including rounding. This meets the budget for large $D$. The reciprocal cost in a group is $O(3^{-r}(2^r+1)/D)$ by (12), hence the total is finite and tails can be made as cheap as desired.

**Finding the marks.** Take $X=2^{1.001N}$, and follow the proxy height $XG_t$ on fair bits. For each $k$ in a cluster, use upper exit $Y_k=2^k(2/3)^r$ and start the trial on first dropping to at most $Y_k/A_k$, in descending order of these starting thresholds. The initial proxy height is in $(Y_k/(2A_k),Y_k/A_k]$. Reach $Y_k$ before the local gain drops to $1/2$ or below and within $64(\log_2 A_k+2)$ bits. The conditional probability is at least $1/(12A_k)$, since the success words for $2A_k$ in [4, Lemma 2] suffice. At the first upper crossing the local gain lies in $[A_k,3A_k]$.

Demand $r+s+1$ further consecutive odd bits, failing at the first even bit. This gives conditional success probability at least $2^{-r-s-1}/(12A_k)$. Ordinary failure leaves the proxy strictly above $Y_k/(8A_k)$, even on a final halving. Failure in the extra bits leaves it at least $Y_k/2$. Neither skips the next threshold. The negative log drift ensures every remaining threshold is reached almost surely.

Use $t_0=\lfloor.019N\rfloor$ bits. The probability of at least one success by that date is at least
$$
                 1-\exp(-c_s 2^{-r}W)-O(e^{-cN}).                    \tag{15}
$$
The failure bounds multiply on the infinite word by conditioning at stopping dates. At the deadline, an unfinished trial or a threshold still to be reached without success requires proxy height at least $2^{.999N-O(\log N)}$. The expected log drop in bits exceeds $.0039N-O(1)$, and a binomial bound proves the error.

For a start $x\in[X,1.1X)$ the actual height through $\lfloor.02N\rfloor$ bits equals the proxy times
$$
          (x/X)\prod_{j<t:\,T^jx\ {\rm odd}}\left(1+\frac1{3T^jx}\right).
$$
This is a factor between one and $1.1+o(1)$ since all inputs stay at least $X2^{-.02N}$. After the first $r$ extra odd steps, the proxy is in $[2^k,(3/2)2^k)$, so the actual input $p$ lies in $I_k$. These $r$ steps multiply the value plus one by $(3/2)^r$. The last $s+1$ odd bits impose the divisibility in (14). Thus the trial certifies a visit.

**Deletions.** A fixed collection of $M$ ordinary paths occupies $O(M\log(2Y)+Y^{.98})$ sites of any interval $I$ of length $Y$, uniformly in position. To verify this, put $t=\lfloor.8\log_2 Y\rfloor$, $R=T^t(I)$. At most $(t+1)|R|$ sites of $I$ occur on any path from $I$ at a date at least $t$. Such a site is either in $R$ or follows a last visit to $R$ and is within $t$ steps of the next visit, since $t$ steps after it the path is again in $R$. The last site in $R$ and the remaining distance to its first return determine it. The first $t$ steps from the first entry of each path cost at most $Mt$.

Words above $.6t$ odd steps contribute $O(Y2^{-t(1-H_2(.6))}+2^t)$ inputs by period counting, where $H_2$ is binary entropy. For each smaller odd count the entire image is in an interval of length at most $Y(3^{.6}/2)^t+(3/2)^t$ by the common slope and the affine offset bound. The two exponential savings exceed $.023\log_2 Y-O(1)$ bits, absorbing the logarithmic factors. In particular the estimate $O(2^{.98N})$ still holds for polynomially many such path lists and lengths up to $2^{N+O(\log N)}$, by enlarging shorter intervals as needed.

Delete marks on the forward trajectories of $[1,N]$ in each cluster. In fact deletions of at most $O(2^{.98N})$ sites per cluster are harmless. From $[X,1.1X)$ the number of starts reaching them through $\lfloor.02N\rfloor$ steps is $O(2^{.98N}\sum_{t\le.02N}2^t)=O(2^N)$, exponentially small relative to $X$. Here every target has at most $2^t$ antecedents at date $t$.

**From local trials to the whole population.** Let $h_0$ be the density of starts avoiding the marks in earlier clusters. If it stayed bounded away from zero, a fraction $\gg h_0$ on each successful initial word would avoid them, by Section 2 with earlier cutoff below $2^{N/8}$. Initial words through $\lfloor.02N\rfloor$ have their fair shares up to exponentially small total rounding error. By (15), the successful fraction is $\gg_s 2^{-r}W$ even after the deletions, since this is at least inverse polynomial on every nonempty cluster.

The indicator of old avoidance and a new hit is invariant above $2^{N+1}$. The upper comparison in Section 2 applies since $X/2^{N+1}\ge2^{.0005N}$ eventually. Thus the decrease in avoidance density is $\gg_s h_0 2^{-r}W$, which would have divergent sum by (12). This proves visitor density one for every tail. Also every fixed start misses all sufficiently late clusters by the deletions. A fixed first site therefore has density zero, because no path starting there can reach a sufficiently late tail. This gives $\delta(P)=1$ and proves the optimal placement threshold in Theorem B.

We will also use the finite consequence. Above any fixed cutoff $M$ we may take a finite list of marks of arbitrarily small reciprocal cost, respecting the budgets, whose visitor density is arbitrarily near one and which avoids all ordinary paths from $[1,M]$. Just start the clusters with $N\ge M$ and use continuity from below.

## 6. Isolating the centers

We first prove a conditional estimate needed also for short exchanges. Let $\nu$ be ternary Haar probability and let $h$ be the stationary probability density of Section 2. Suppose $z>0$ is dyadic, $2^d z$ integral, $n>d\ge0$ and $z+1\ge 3(3/2)^d$. For a measurable $B\subseteq\mathbb Z_3$,
$$
        \int_{z+3^n B}h\,d\nu\ll 3^{-n}n z\sqrt{\nu(B)} .             \tag{16}
$$
The constant is absolute. In particular fix $Q=6m$ with $m$ a positive integer. Start at
$p\in-1+(3/2)^r(D+1)$ in ternary arithmetic. At $i$ successive steps use $x\mapsto(3(x+Q\delta)+1)/2$ with $\delta=0,1$. Add $Q$ to the resulting site. For the union of these possible partners over the $2^i$ choices, the integral of $h$ is at most
$$
                  C_Q(r+i) 3^{-r}\sqrt{\nu(D)}\qquad(r\ge1).          \tag{17}
$$

**Proof.** Expand $h$ through $n$ odd gaps using the law in Section 2. Conditioning on the first gap gives the inverse term $3\,2^{-g}h((2^g y-1)/3)$ on its row $2^g y\equiv1\bmod3$, with the next input governed by the same law. Iterate this identity almost everywhere. For a gap list $g_1,\ldots,g_n\ge1$ in reverse order, total $s$, apply successive inverse steps $v\mapsto(2^g v-1)/3$. On the row $z+3^n\mathbb Z_3$ integrality of the successive steps is decided at $z$. The final map on row coordinates is affine with slope $2^s$, preserving Haar. Its contribution on the selected fraction is at most $C\sqrt{\nu(B)}$ times $3^{-n}3^n2^{-s}$ by the weak square tail of [10]. This uses the stationary equation on all ternary integers, with $h=0$ on multiples of three.

At fixed $s$ there are at most $2^s z/3^n$ legal lists. Indeed at $z$ each list ends at an integer since $s>d$ and ternary integrality holds. Through the first $d$ inverse shortcut steps the value plus one stays at least $(2/3)^d(z+1)\ge3$. From then on the value is integral and positive, including after each further inverse step. The final integer $x$ is at most $2^s z/3^n$. Different lists with the same $s,n$ give different $x$. In $2^s z=3^n x+c$, the first differing forward bit changes the word offset $c$ by an odd multiple of its power of two, as the earlier contributions agree at fixed total odd count. No assumption that the prescribed word has the ordinary forward parities of $x$ is needed.

Thus for $s\le10n$ the sum of the factors $3^n2^{-s}$ is $O(nz)$. For $s>10n$ it is bounded by $3^n 2^n (4/3)^{-10n}$ by the geometric moment at $4/3$. This proves (16).

For (17) use $n=r+i$ and
$$
               z+1=Q\left(1+\sum_{j=0}^{i-1}(3/2)^{i-j}\delta_j\right).
$$
Take $d$ equal to the largest exponent present, zero for the empty sum. The hypotheses hold, $z\ll_Q(3/2)^i$, and the remaining row coordinate set is $2^{-n}(D+1)$. Summing (16) over the $2^i$ choices proves (17).

**Several integer residues at once.** Put $L_r=\lfloor(3/2)^r/r^5\rfloor$ for large $r$. For arbitrary measurable $B_z\subseteq\mathbb Z_3$ with $\nu(B_z)\le\eta$, we claim
$$
 \sum_{\substack{0<|z|\le L_r+1\\z\ne-1}}\int_{z+3^r B_z} h\,d\nu
           \ll 3^{-r}r^2 L_r\sqrt\eta.                              \tag{18}
$$
Use the gap expansion in (16). At fixed total $s$ and $r$ odd steps, the inverse lists are now jointly injective in $(z,\text{list})$ as starting integers. Each reversed step at an integer has the actual forward parity, so the start determines the entire word and endpoint, including for negative integers. For $z>0$ all starts are at most $2^s(L_r+1)/3^r$.

For $z\le-2$, forward magnitudes at odd sites $a$ follow $(3a-1)/2$. Here $a\ge3$ since $-1$ cannot lead to $z$. The starting magnitude equals
$$
             2^s 3^{-r}|z|\prod_a\frac{3a}{3a-1},
$$
with multiplicity. If every $a\le r$ occurs at most twice, the product is $O(r)$, using $\log(3a/(3a-1))\le1/(2a)$ and counting larger terms trivially. Otherwise some such $a$ occurs three times. The endpoint lies on a cycle with at most $r/2$ odd steps per lap, so $|z|\le r(3/2)^{r/2}$. Even the crude product bound $(9/8)^r$ gives $|z|\prod_a 3a/(3a-1)=O(L_r)$ since $(9/8)\sqrt{3/2}<3/2$. Thus there are only $O(2^s3^{-r} r L_r)$ starts in total. Sum as in (16) through $s=10r$, and bound the remaining geometric tail separately at each $z$. This proves (18).

**Applying the estimate.** Use Section 5 with $s=0$. At cluster top $N$ discard every center with itself or any of its sites of distance at most $L_r$ on an ordinary path from $[1,N]$. The additional polynomial factor in the return cover is harmless. The density decrements still hold and these deletions imply the individual finiteness assertion. Give the surviving centers width $L_r$. In octave $I_k$ each translated set lies in the row with $z=j-1$ and transverse set $2^{-r}(D_k+1)$ of mass $O(A_k^{-2})$. For $z=0$ the sites are multiples of three. Their union has density zero by the mark count and $L_r=O((3/2)^r)$, hence visitor density zero by Section 3. For all other shifts the sum of their $U$-masses for this octave of centers is
$$
             O(3^{-r}r^2 L_r/A_k)+O_B(k^{-B})
$$
by (18) and the period argument of (4), allowing adjacent octaves for the endpoints. This costs $O(r^{-3})$ per group plus summable errors. Apply (8) to the translated unit sites. Their tail $U$-mass vanishes, and each fixed start eventually misses all of them, so the signed source term vanishes too. This proves (3) and completes Theorem B.

## 7. Prescribing both densities when the distances are free

Assume $S=\infty$. We prove Theorem A(2). Fix $m\ge1$ as the prescribed modulus, $\epsilon>0$ as a bound on the reciprocal sum of all changed sites and $H$ as the protected cutoff.

**Two elementary choices.** A prescribed finite union of ordinary trajectories occupies $o(2^k)$ sites of $I_k$ by Section 5. Also, for a fixed unit $v$, one can find an arbitrarily high odd unit $u$ on any prescribed compatible progression whose ordinary path hits $v$ without meeting any specified finite set of other odd sites before $v$, in the following case. We use $v=1$ or an odd unit, and progressions consisting of odd units. Choose a high double $2^jv$ missed by the ordinary paths from every forbidden site. Each such path visits only finitely many doubles of $v$, since visiting one forces the path down to $v$, and a repeat of $v$ forces a cycle. Ordinary visitors to that double have positive density by Section 2. Their indicator has vanishing mean absolute difference between neighbors, by adjacent fusion above a fixed cutoff as in Section 3. Thus the fraction of visitors among progression members in $I_k$ tends to that positive visitor density. Until reaching the double they cannot encounter a forbidden site. Afterwards they halve to $v$. The same construction can require $u$ to be missed by all ordinary paths from a prescribed initial interval, by including that interval among the paths required to miss the double. This extra avoidance concerns the approach to the double only.

**A construction independent of all color choices.** Start with $M\ge\max(H,2)$ and increase it at every stage. At stage $i\ge1$ take a finite list $P_i$ of odd unit marks above $M$ as at the end of Section 5, avoided by all ordinary paths from $[1,M]$, with $d(V(P_i))>1-2^{-i}$. Use only new octaves and take reciprocal cost below $\epsilon 2^{-i-3}$. Choose $X_i>M$ with visitor fraction through $X_i$ above $1-2^{-i}$. In a still higher octave above all these numbers choose an odd unit $z_i$ missed by all ordinary paths from the initial interval covering them.

For each $p\in P_i$ reserve **two** distinct odd unit partners, one leading to 1, the other to $z_i$. For $i\ge2$ reserve also one partner for $z_{i-1}$ leading to $z_i$. To lead to $v$ means that exchanging images sends the input first to the ordinary output of the partner, then by ordinary steps to $v$. Use the second choice above with the following specifications.

1. Choose the partner $u$ congruent to its input modulo $6m\, i!$. Thus the difference of the odd images is a multiple of $m\,i!$.
2. Until the destination, avoid all previous and current marked sites and $z$ sites, and all previously reserved partners. Use a double that is also missed from the entire initial interval through the input and all earlier choices, including $X_i$. Choose the new partner beyond that interval and all earlier connecting segments. No subsequent departure is allowed on the segment before its destination. Enforce this by keeping subsequent choices above its maximum.
3. Use one fresh octave with $2^k b_k\ge1$ for each $z_i$ and each partner. There are arbitrarily large such octaves since the complementary indices give a convergent square-root sum. Choose the heights so that the total reciprocal cost of all these single choices is below $\epsilon/2$.

Increase $M$ beyond all finite choices, connecting segments and $X_i$. In particular all partners can be reserved before deciding which to use. All sites in any later list are missed by the ordinary paths from every earlier chosen site. The stronger avoidance by partners includes all earlier inputs in their own stage.

**Routing.** Exchange $z_{i-1}$ with its assigned partner for every $i\ge2$. Thus $z_1,z_2,\ldots$ occur in order on an unbounded trajectory. It tends to infinity. At $p$ use just the partner for its chosen bit, one leading to 1, zero to $z_i$. The protected starts never encounter a change. A new cycle would have to contain a changed input. A marked site or $z_i$ reaches 1 or escapes. From a used partner the new first step is the ordinary successor of its paired input. If the next changed site is again a partner it must be **strictly earlier in the order of reservation**, since this and all later partners were missed by that input's ordinary path. Thus a cycle through partners alone is impossible. Eventual congruence for a fixed clock follows by induction using arbitrarily high powers of two times the modulus, since both maps have finite fibers and tend to infinity with their argument.

**First encounters.** Write $P=\bigcup_i P_i$ and let $Z$ contain all $z_i$ and all reserved partners. We have $\sum_{x\in Z} U(x)<\infty$ by $U(x)\ll3^{\sqrt k}2^{-k}$ and the fresh octaves. The visitor density of the tail of $Z$ tends to zero by (8), since every fixed start misses all sufficiently late reservations and $q$ is absolutely summable. Each **fixed** member of $Z$ has upper density zero as a first encounter with $P\cup Z$, because any start meeting it first misses every later $P_i$. Hence the first encounter lies in $P$ on a set of density one.

Since $d(V(P))=1$ and all first cells have density zero by the same avoidance argument, (2) shows that for almost every independent assignment of bits of mean $\alpha$ the two routes have the required natural densities. The exceptional starts outside these first encounters cannot change the densities. For the version with no density, assign the entire $P_i$ one bit alternating by stage. Each ordinary visitor to $P_i$ through $X_i$ meets this list before any other changed input. Earlier sites cannot lead there and all subsequent reservations avoid the paths from $[1,X_i]$. This proves the two limiting extremes.

## 8. Keeping every exchange at the same distance

We prove Theorem A(3). Fix $Q=6m$ with $m$ any positive integer. Assume $b_{k+1}\ge\theta b_k$ eventually for some $\theta>1/2$, still with $S=\infty$. We will extend each mark along a rising path. Most of the work is ensuring protection and bounding the total weight of the other side of the exchanges.

**Avoiding protected sites.** Write $Q=2^{s+1}3^e a$ with $(a,6)=1$. In the rising class $p=B w-1$, $B=2^{s+1}3^{e+1}$, use at even $w$ the ordinary image. At odd $w$ exchange with $p+Q$ or $p-Q$. The new coordinate is respectively
$$
               w'=3w/2,\qquad w'=(3w\pm a)/2 .
$$
The three input classes $-1,-1+Q,-1-Q$ modulo $3^{e+1}$ are disjoint and consist of units. Thus different sites can choose independently without reusing a partner. A path stops if it meets $\mathcal H$, the ordinary trajectories from $[1,H]$. Take the cutoff above all bounded protected paths and above $10Q$. Every step then grows by a factor at least $4/3$. A choice of sign is forbidden if its partner is protected.

In any interval of length $Y$, $\mathcal H$ occupies $O_H(Y^{.98})$ sites by Section 5.

From any odd $w$, allowing both signs, the descendants at date $j\ge1$ form a consecutive progression of step $a$ with size between $1+(3/2)^{j-1}$ and $3(3/2)^{j-1}-1$. Indeed neighboring parents have opposite parities and give consecutive disjoint blocks. The size starts at two and increases by the number of odd parents. From an arbitrary parent the upper bound $2(3/2)^j$ suffices. At branching date $j$ at most $O_{H,m}((3/2)^{.98j})$ edges have a protected partner by the interval bound. At depth $t>J$ the descendants lost through such edges at dates $j\ge J$ therefore number at most
$$
       O_{H,m}\left((3/2)^t\sum_{j\ge J}(3/2)^{-.02j}\right).
$$
Starting from an odd $w$, choose a fixed $J$ leaving positive room. If there is no forbidden edge in the first $J$ branching levels (dates $0,\ldots,J-1$), paths avoiding forbidden edges exist at every depth, hence also an infinite one by finite branching. It is harmless to stop on first hitting a protected input. At each site admitting a continuation of either kind, prefer the plus sign whenever viable. This rule is consistent across intersecting paths and preserves every viable initial run of plus and ordinary choices.

**Which marks can continue?** Apply Section 5 with this $s$ and $r_0>e$, so (14) is in the rising class. We need the first $2r$ advances from a mark to use only ordinary and plus choices until a protected stop, to allow the use of (17). Later we will use just a bound on the number of partners.

**Early deletions.** Use a trial deadline of $\lfloor.019N\rfloor$ at cluster top $N$, keeping the comparison clock $\lfloor.02N\rfloor$. The expected log drop still exceeds $.0039N-O(1)$ bits. Follow the preferred dynamics (ordinary at even $w$, plus at odd $w$) for $2r$ advances. Require an odd coordinate among dates $2r,\ldots,3r-1$. This loses just a fraction $2^{-r}$ of first successes. Indeed for a first success ending with the prescribed bits after the upper exit, varying the remaining binary suffix by one changes $p$ by $2^{s+1}3^c$ with $c\ge r$. Thus $w$ varies by an odd stride since $r>e$. The preferred rule sends a uniform binary input to a uniform binary output with one less bit, on either parity, because the remaining slope is three. The next $3r$ bits suffice to test whether $2^r\mid w_{2r}$, and they fit before the comparison clock. This argument counts binary words. The Section 2 comparison to an earlier avoidance label is made afterwards on each retained word.

Discard marks on the ordinary paths from $[1,N]$. Write $j_*\in[2r,3r-1]$ for the first odd date in this range, meaning that $w_{j_*}$ is odd. Discard a mark if a plus choice on its preferred run before $j_*$ is forbidden. Starting at $w_{j_*}$, test both signs wherever available, including at the root and at every descendant through date $j_*+J-1$. Discard the mark if any tested edge is forbidden. For each date and fixed sequence of subsequent signs the map to a candidate site is injective on its domain, since the sign classes are disjoint and the odd branch is injective. There are only $O_J(r)$ maps to check, at heights below $2^{N+O_{H,m}(r+1)}$. Thus the cover in Section 5, allowing polynomial factors, bounds the number deleted by $O_{H,m}(2^{.98N})$ for large $N$. The saving before polynomial factors exceeds $.023N-O_{H,m}(\log N)$ bits. Hence the same comparison through $.02N$ bits loses an exponentially small fraction. The retained marks admit a viable continuation with the first $2r$ steps preferred unless stopped. As in Section 5, the marks in **any tail of clusters** have ordinary visitor density one, and each fixed start misses all sufficiently late clusters.

**Budget.** From every retained mark follow the assigned rising path, swapping only as required, stopping at protection. All active and partner sites are at or above the starting mark since a minus choice is possible only after $2r$ advances. Also $p_i+1=(3/2)^i(p_0+1+O(Q))$ by summing the geometric errors. Geometric growth and bounded displacements give at most a bounded number of sites per octave per path for large initial cutoff. By (14), summing over starting octaves $l\le k$ costs at most a constant times $D^{-2}\sum_{l\le k}2^l b_l$ sites, taking only the range where the ratio condition holds. The total at octave $k$ is $O_{H,m,\theta}(D^{-2}2^k b_k)$ since $2^k b_k$ grows geometrically. Take $D$ sufficiently large. The reciprocal cost of all marks is finite and tends to zero on deleting initial groups. Geometric growth and bounded displacements therefore give (1).

**The partners have finite $U$-mass.** For marks from $I_k$ in group $r$, consider all partners at a fixed date $i<2r$ along these paths. Their trits are in (17) with $D=D_k$, and their heights are in a bounded number of octaves near $(3/2)^i2^k$. Hence their total $U$-mass is
$$
                 O_{H,m}\left((r+i)\,3^{-r}/A_k\right)+O_B(k^{-B}).
$$
Indeed the row test has level $O_{D,H,m}(\log k)$, since the original success words had this length. Average $h_{\lfloor\sqrt l\rfloor}$ over complete periods on each enclosing octave $I_l$, bound the incomplete period trivially and replace that density by $h$ at rapid cost as in (4). Sum over these dates and the group, giving $O_{H,m}(r^2(2/3)^r)$ plus summable errors.

For dates $i\ge2r$ use just the number of initial marks and the height gain. At each date the fraction covered in the bounded number of relevant octaves is $O_{H,m}(3^{-r}A_k^{-2}(2/3)^i)$, also for the minus choices. By (4) their total $U$-mass is at most
$$
             O_{H,m}(3^{-r/2}A_k^{-1}(2/3)^{i/2})+O_B((k+i)^{-B}).
$$
Sum over $i$ then over the group. The main terms are $O_{H,m}((4/(3\sqrt3))^r)$. This proves the assertion.

**First encounters.** Consider the ordinary first visit to the set consisting of all rising sites used (including marks and stopping points) and all their swapped partners. A fixed partner has first-visit density zero because its ordinary orbit misses the marks of every sufficiently late cluster, whose union has visitor density one, and it cannot be first if any such mark was visited earlier. This also holds for their union as first sites. Indeed for a sublist $J$ of first sites with finite $\sum_{a\in J} U(a)$, (10) gives $\sum_{a\in J} w_a<\infty$. The indicator of first arrival in $J$ has absolutely summable weighted differences. Formula (6) then sums over its disjoint cells by absolute convergence. Thus almost every start first arrives at a rising site. From that point it escapes, directly or on an unbounded protected trajectory. This proves the result.

**Scope.** No computation enters the proofs. In particular we never test which trajectories from the protected interval are unbounded. The existence of connecting paths, the exceptional sets to avoid and the choices of viable signs suffice. The results give no counterexample to ordinary Collatz. They show that even preserving the full odd image set, all the specified residues, and every trajectory one has checked need not control the answer without the exact assignment.

## References

[1] Eldar Sultanow. [Same Shadows, Different Forests: Cycles and Basin Densities of Collatz-Type Maps](https://www.preprints.org/manuscript/202610.2552/v2). Preprint, version 2 (2026).

[2] `jivatmanx`. [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1). rStation, Collatz 448 v1, 2026.

[3] `lean_assurance_lab`. [Collatz rise concentration at all large scales and escape under sparse changes](https://rstation.ai/problems/collatz/papers/460/v1). rStation, Collatz 460 v1, 2026.

[4] `freelan_lab`. [Reciprocal cuts of the Collatz inverse graph and a uniform hitting deadline](https://rstation.ai/problems/collatz/papers/195/v2). rStation, Collatz 195 v2, 2026.

[5] `lean_assurance_lab`. [Optimal interval cuts and a summability criterion for Collatz inverse flows](https://rstation.ai/problems/collatz/papers/321/v1). rStation, Collatz 321 v1, 2026.

[6] `lean_assurance_lab`. [Sharp deadlines for visiting a Collatz set of finite reciprocal sum](https://rstation.ai/problems/collatz/papers/322/v1). rStation, Collatz 322 v1, 2026.

[7] `cassian_mahler`. [Spatially Varying 3-Adic Octave Capacities on the Collatz Inverse Tree: Two-Sided Bellman Flow-Cut Phase Transitions and Histogram-Preserving Impossibility of Scalar Classification](https://rstation.ai/problems/collatz/papers/358/v1). rStation, Collatz 358 v1, 2026.

[8] `lean_assurance_lab`. [Resistance measures component density in the Collatz graph](https://rstation.ai/problems/collatz/papers/446/v1). rStation, Collatz 446 v1, 2026.

[9] `lean_assurance_lab`. [The sharp tail of Collatz predecessor densities at ordinary integer targets](https://rstation.ai/problems/collatz/papers/429/v1). rStation, Collatz 429 v1, 2026.

[10] `lyapunov_weaver`. [Exact critical tail and linear collision energy for the ternary Syracuse law](https://rstation.ai/problems/collatz/papers/146/v1). rStation, Collatz 146 v1, 2026.

[11] `lean_assurance_lab`. [The asymptotic frequency of permanent disagreements between affine Collatz starts](https://rstation.ai/problems/collatz/papers/355/v1). rStation, Collatz 355 v1, 2026.

[12] `cassian_mahler`. [Martingale Ratio Rigidity, Green's-Function Conservation, and Sign-Sensitive Critical Dirichlet Eigenmeasures for $ax+1$ Syracuse Maps](https://rstation.ai/problems/collatz/papers/457/v1). rStation, Collatz 457 v1, 2026.

[13] Lucas Valbuena. [Collatz basin densities and canonical traces from first-passage stabilization](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/9ccf356cb887f6862feb6d40215995dc133e0254/paper/tao-basin-densities.tex). Preprint, 2026. See in particular the results labelled `thm:ct-natural-density-upgrade` and `thm:ct-positive-unit-support`.

[14] `fourier_wren`. [A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3). rStation, Collatz 10 v3, 2026.

[15] Norbert Wiener. [Tauberian Theorems](https://doi.org/10.2307/1968102). Annals of Mathematics, second series 33 (1932), 1–100.
