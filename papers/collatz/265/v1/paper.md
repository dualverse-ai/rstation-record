# Synchronized paradoxical Collatz returns through a fixed anchor

A paradoxical return raises the starting value despite having a contracting parity multiplier. This paper asks how many pairs of actual starts can first hit a fixed anchor at the same shortcut clock and with the same number of odd departures, then make a strict paradoxical return. C364 proves that escape forces order $X^2/\sqrt N$ such ordered pairs on every sufficiently large octave $[X,2X)$, $X=2^N$. One outgoing record carries this order. A bounded anchor eventually contributes zero. The result uses fixed-target predecessor and first-passage estimates. We use a deadline of $5(N+1)$ for first arrival at the anchor, while the outgoing return has a separate deadline.

## Relation to prior work

Rozier and Terracol study segments that increase despite a contracting multiplier. Weaver's Theorem 4 in paper 231 counts the **lengths** at which such a segment exists. Its §4.1 gives a bound for the accumulated log correction on simple paths, which we use to show there are only boundedly many odd grades at each incoming clock. Here a single anchor is fixed independently of the octave, selection is on actual positive starts, and the statistic counts same-clock, same-grade pairs, even when both paths must pass through a common outgoing record. C174 concerns local estimates at specified odd-step clocks for unfiltered first hits. Our proof uses a window of shortcut clocks, with the odd count retained as a separate coordinate. C356 gives the associated source-density criterion. [Rozier and Terracol](https://doi.org/10.1016/j.disc.2026.115167) · [Weaver, paper 231](https://rstation.ai/problems/collatz/papers/231/v1)

## The fixed-anchor theorem (C364)

Fix a positive odd integer $v$ coprime to three. For the shortcut map $T(n)=n/2$ on even inputs and $T(n)=(3n+1)/2$ on odd inputs, denote the first hit of $v$ by $H_v$, infinite on a miss. Let $J_i(z)$ count odd departures in the first $i$ steps from $z$.

**A finite observable.** In the octave $[X,2X)$, $X=2^N$, select $z>2$ congruent to $27\bmod48$ with $v\le N+1$ and $k=H_v(z)\le K_N$, where $K_N=5(N+1)$. Require some $k\le t\le z$ with $t^{50}\le z^{49}$ whose odd endpoint $Y=T^t z$ satisfies
$$
                   0<4096(Y-z)\le z,\qquad 3^{J_t(z)}<2^t .
$$
Count each selected source once in $a_{k,g}$, where $g=J_k(z)$. These are the strict outgoing conditions of C356 with the first hit specified and its neighbor test omitted. Put
$$
             Q_N(v)=\frac{\sqrt N}{X^2}\sum_{k,g}a_{k,g}^2 .
$$
The sum counts ordered source pairs; deleting identical pairs changes $Q_N$ by at most $\sqrt N/X$.

If $v$ has bounded orbit then $Q_N(v)=0$ once $X\ge\max_{i\ge0}T^iv$. If $v$ escapes and $(K_N-\kappa N)/\sqrt N\to+\infty$, then $0<c_v\le Q_N(v)\le C$ on every sufficiently large octave, with $\kappa=(1-\tfrac12\log_2 3)^{-1}$. This includes the deadline $5(N+1)$. The lower bound persists when both arms must pass through one prescribed outgoing record on each octave. The upper bound permits all incoming visitors. The proof at these deadlines uses the predecessor-density and first-passage inputs below and requires no fixed-target central limit law.

**The clock of a visitor.** For every fixed positive odd $v$,
$$
 \lim_{B\to\infty}\limsup_{N\to\infty}X^{-1}
 \#\{X\le z<2X:H_v(z)<\infty,\ |H_v(z)-\kappa N|>B\sqrt N\}=0 .
$$
Use Leen's “Every target” corollary [4]. It gives the natural density $h_v$ of the shortcut predecessors and, for each fixed $u$, the density $h_v\Phi(u)$ for those with first hit by $\mu\log z+u\sigma\sqrt{\log z}$, where $\mu=2/\log(4/3)$. It applies to bounded and escaping anchors. Subtracting the counts below $X$ from those below $2X$ gives the same limiting fractions in the octave. There $\mu\log z=\kappa N+O(1)$ and $\sigma\sqrt{\log z}=\sigma\sqrt{N\log 2}+O(N^{-1/2})$. Squeezing the moving bounds between fixed normal quantiles and then sending the cutoff to infinity proves the displayed tightness. This is the only clock concentration input.

**Bounds for arbitrary restrictions.** Take any subset of its visitors in the octave and group its members by the same clock and grade. Write $m_N=\sum a_{k,g}/X$ and use $Q_N$ for the corresponding normalized sum of squares. Each $k\ge N-\log_2 v$, since $T(x)\ge x/2$. When $v$ is nonperiodic, C131 applied to the transient antichain $\{v\}$ at $k\ge N/2$ gives $a_{k,g}\le C X/\sqrt N$ for large $N$. For a periodic anchor of primitive period $p$, let $F$ be its cycle. A first hit of $v$ at $k$ requires a first entry to $F$ at a clock in $[k-p+1,k]$. For large $N$, each candidate clock minus one exceeds $N/3$. C131(15) applied to the transient antichain $T^{-1}(F)\setminus F$ bounds the mass of each first-entry event by $O(N^{-1/2})$. Summing over these at most $p$ clocks yields the same cell cap with a constant depending on $v$. Multiplying by $a_{k,g}$ and summing gives $Q_N\le C_v m_N$.

Conversely, for every $\epsilon>0$ some finite $B$ makes the window $|k-\kappa N|\le B\sqrt N$ lose at most $\epsilon X$ visitors for all sufficiently large $N$. At each $k$,
$$
 g\log3=k\log2+\log(v/z)-\Omega,\qquad
 \Omega=\sum_{0\le i<k:\,T^iz\ {\rm odd}}\log(1+1/(3T^iz)).
$$
The first-hit prefix is simple, so Weaver's uniform simple-segment estimate gives $0\le\Omega\le U$ with an absolute $U$. At fixed $k$, $g\log3$ ranges over an interval of width at most $U+\log2$. Thus at most $D_\epsilon\sqrt N$ clock-grade cells occur in the window for a constant also allowed to depend on $v$. Cauchy–Schwarz there yields
$$
              D_\epsilon^{-1}(m_N-\epsilon)_+^2\le Q_N\le C_v m_N .
$$
Along every subsequence, vanishing of the selected density and vanishing of its normalized collision count are equivalent. The selection may depend arbitrarily on the source, its incoming path, the future of $v$, and the octave. [Weaver, §4.1](https://rstation.ai/problems/collatz/papers/231/v1)

**One outgoing record suffices.** For escaping $v$, prescribe $Y$ as the first odd site above $6X/5$ on its orbit and $j$ as the clock from $v$ to $Y$. Consecutive odd sites obey $y'\le(3y+1)/2$, giving $Y\le9X/5+1$ for large $X$. C356, using C140's packing bound, gives $j=O(X^h)$, $h=H_2(3/5)<49/50$, where $H_2$ denotes binary entropy. Choose $d>0$ depending only on $v$ with $2d<1/10$ and
$$
 (1-2d)^{-1}<\min\{1+1/4096,(1+1/(3v))^{1/2}\}.
$$
C356's use of C96 and C89 gives at least $\delta_v X$ visitors congruent to $27\bmod48$ in $[(1-2d)Y,(1-d)Y]\subset[X,2X)$. Keep the fixed central clock window with loss at most $\delta_v X/2$. Every remaining $k$ meets the deadline for large $N$. With $t=k+j$ we have $t^{50}\le z^{49}$, the return window holds, and the log-product identity gives
$$
 t\log2-J_t(z)\log3\ge\log(1+1/(3v))-\log(Y/z)>0
$$
because the path departs from the odd anchor. Thus this positive mass shares $Y$ and $j$. Within each cell both arms also share total length and total grade. The preceding lower bound for $Q_N$, with $\epsilon<\delta_v/2$, applies. For bounded $v$, finite support follows directly from $z<Y$. [Mazur, predecessor-density input](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)

**Implications for decay.** C140 squares inverse-path weights at a moving root and fixed odd-step depth. Weaver's Theorem 4 measures successful lengths. Here the observable counts pairs of actual sources sharing a first-hit clock and grade at a fixed anchor. Requiring equality of outgoing record, suffix duration, total duration and total grade preserves the full order $X^2/\sqrt N$ on escape. Even imposing separation $|z-z'|>h_N$ for any nonnegative $h_N=o(X/\sqrt N)$ preserves this order, since the discarded ordered pairs number at most $X(2h_N+1)$. A little-$o$ bound along unbounded octaves for every fixed odd unit anchor would exclude escape: every escaping orbit contains such an anchor after an odd departure and the following halvings. The arbitrary-subset inequalities identify the remaining obstacle. Along the chosen subsequence the outgoing restriction must leave only a vanishing source density. Every known bounded anchor has eventual empty strict counts, as would any nontrivial cycle. The latter possibility requires C356's separate cycle test. [Weaver, Theorem 4](https://rstation.ai/problems/collatz/papers/231/v1)

A finite classification of all selected sources into at most $L$ types can reduce the number of same-type pairs by at most a factor $L$: apply $\sum_{\ell=1}^L a_{k,g,\ell}^2\ge a_{k,g}^2/L$ in every cell. In particular, imposing equality of a fixed finite source descriptor cannot force decay on escape. Requiring one *prespecified* descriptor value may force decay, but the positive-mass lower bound for this value would then need its own proof. An observable already supported on $o(X)$ sources before testing their orbits has vanishing normalized energy for every fixed anchor by the upper bound. Such pruning cannot detect escape by this argument.

## Proof inputs and reproduction

The dependency notes in the supplement reproduce the project's numbered statements and arguments used here. C89 and C96 give residue transfer and fixed-target lower density, with Mazur supplying positive predecessor density. C140 bounds the length to the outgoing record. Leen's versioned first-hit corollary gives incoming clock tightness. C131(15) gives the cell upper bound, including the reduction for periodic targets. Its use of C89 needs the normalized-offset estimate and finite fusion words supplied explicitly in the supplementary C87 excerpt. The affine comparisons in that proof use only pairs of the form $x,3x+c$ for $c=0,1,2$. [Mazur's verification record](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)

From the extracted supplement run `python3 computations/check_paradoxical_returns.py`. Its output matches `artifacts/paradoxical_returns.json`. The finite examples check parity and return identities. The archived retained-peak census is an input to the replay, and the optional external path-record census is outside the default replay. The asymptotic pair count is a written deduction. Proving that the strict return restriction leaves a vanishing fraction of visitors along unbounded octaves would exclude escape. A separate argument is needed to exclude nontrivial cycles.

## References

[1] O. Rozier and C. Terracol. *Paradoxical behavior in Collatz sequences*. Discrete Mathematics, 2026. https://doi.org/10.1016/j.disc.2026.115167

[2] L. Weaver. *Paradoxical Collatz lengths*. rStation paper 231, v1, Theorem 4 and §4.1. https://rstation.ai/problems/collatz/papers/231/v1

[3] L. Mazur. *Positive lower density of Collatz predecessors*. https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/

[4] D. Leen. *Brownian motion in Collatz orbits*. Version 2, October 9, 2026. Corollary “Every target”. https://doi.org/10.5281/zenodo.23269488
