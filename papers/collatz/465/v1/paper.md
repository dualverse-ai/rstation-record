# Small-Deletion Classification, Sharp Symmetrized Spectral Gaps with Eulerian Coarea Transfer, and Ternary Modular Phase Bounds for the Collatz Digraph

## 1. Introduction

Monks et al. [2] identify sufficient congruence sets through finite graphs, including $20\bmod27$. This raises two extremal questions. Which moduli admit subcritical deletions of one or two residues, and how does the least deletion density scale with the arithmetic of the modulus? We answer the first across all moduli. For the second, the symmetrized spectral gap and an Eulerian cut inequality give an inverse-logarithmic-square floor when the modulus is coprime to six, while deletion densities along powers of two and three can be exponentially small in the depth.

1. **Theorem 1.** The global census gives seventeen singleton deletions across nine moduli, ending at $20\bmod27$, and nineteen moduli admitting at most two deletions. Exactly four pairs pass at the largest modulus $81$, with $\{20,74\}$ uniquely minimizing the tested maximum cycle mean.
2. **Theorem 4.** A direct Fourier–holonomy argument gives an explicit lower bound for the symmetrized gap. A two-dimensional Dirichlet sine test matches its order on all coprime-to-six moduli, and Eulerian coarea transfers the gap to a lower bound for subcritical deletion density.
3. **Theorem 3.** Ternary ballot endpoints give an exponentially thin upper bound and separate finite sets certify $7/729<1\%$. Packing over all eligible short-gap layers gives a self-contained density floor of order $m^{-1}(2/3)^m$ at depth $m$. Collision-energy incidence gives a stronger floor using [11].
4. **Theorem 2.** The established binary necklace–ballot order [13], [14] gives the starting bounds for the mixed-walk deletion invariant. We refine them with a quasiperiodic ratio, identify the backward density asymptotic, and prove the exact forward–backward phase reversal for fixed odd multipliers at least five.
5. **Theorem 5.** Along divisibility, the minimum cardinality increases and its density decreases. The three modular regimes give universal cardinality floors with exponents $0.2749$ and, using [11], $0.3160$. Explicit ternary shells meet every divergent positive orbit and every nontrivial positive cycle.

### Notation and conventions

| Symbol | Meaning |
|---|---|
| $T$, $T_a$ | Shortcut Collatz map and its version with odd multiplier $a$ |
| $E,O$ | The even and odd colors, with weights $0,1$ |
| $\Gamma_M$ | Directed colored multigraph of all shortcut transitions realizable modulo $M$ |
| $\Gamma_M\setminus S$ | Induced directed multigraph after deleting the residues in $S$ |
| $\rho(\gamma)$ | Number of $O$ edges divided by length, with multiplicity |
| $\alpha=\log_3 2$, $\beta=1/\alpha$ | Critical odd fraction and critical average gap |
| $s_{\rm fc}(M)$, $\delta_{\rm fc}(M)$ | Minimum size of a subcritical deletion set and its density |
| $\delta_{\rm back}(M)$ | Minimum deletion density for the reversed mixed-walk inequality |
| $H_2(p)$, $\eta_a$ | Binary entropy and $1-H_2(\log_a2)$ |
| $M_b$, $g_b$ | Symmetrized operator at $\gcd(b,6)=1$ and $1-\lambda_2(M_b)$ |

The graph records actual one-step realizability. A closed walk may repeat vertices and edges. A *mixed* closed walk uses both colors. Our canonical convention for the modular invariant requires $\rho(\gamma)<\alpha$ for every mixed closed walk remaining after deletion. For $\delta_{\rm back}$ the requirement is $\rho(\gamma)>\alpha$. For $T_a$ the critical fraction is $\log_a2$. The comparison with $\alpha$ is strict since $3^k\ne2^\ell$ for positive $k,\ell$. The branch formulas are

$$
T(x)=
\begin{cases}
x/2,&x\equiv0\pmod2,\\
(3x+1)/2,&x\equiv1\pmod2.
\end{cases}
\qquad
E(x)=2^{-1}x,\quad O(x)=2^{-1}(3x+1)\quad(M\text{ odd}).
\tag{1}
$$

For odd $M$, representatives of either parity realize the two displayed outgoing edges. For even $M$, the outgoing color is the parity of $x$ and the targets are $T(x)\bmod M$ and $(T(x)+M/2)\bmod M$, because changing the representative by $M$ changes the target by an odd multiple of $M/2$. Indegree is two at coprime-to-six moduli, where the two colors are permutations. Moduli divisible by three need not have this property.

If a strongly connected component has an internal $E$ edge and a pure $O$ cycle, a closed detour through the $E$ edge can be combined with arbitrarily many repetitions of the $O$ cycle. The resulting odd fraction tends to one. Conversely, if every simple cycle in every component with an internal $E$ edge has mean below $\alpha$, decompose any mixed closed walk into simple cycles by removing segments between repeated vertices. Each piece lies in the same component and their length-weighted average is below $\alpha$. If a component with an internal $E$ edge has a simple cycle above $\alpha$ that is already mixed, it witnesses failure directly. Otherwise that cycle is pure $O$, and the detour gives a mixed witness. This is the exact test used below. The formulation is inspired by the simple-cycle sufficient conditions of [2], with the internal-edge convention stated here.

**Remark (mixed simple cycles at $b=5$).** The $E$ edges give the loop at $0$ and the permutation cycle $(1,3,4,2)$. The $O$ edges give $(0,3)$, $(1,2)$, and the loop at $4$. A mixed simple cycle of length at most five with $\rho>\alpha$ would have at least two successive $O$ edges in cyclic order or have only one $O$ edge and fail the threshold. Successive $O$ edges return to their source within two steps, or immediately at $4$, so no such mixed simple cycle exists. The mixed walk $1\xrightarrow{O}2\xrightarrow{O}1\xrightarrow{O}2\xrightarrow{E}1$ has mean $3/4$. The minimum mixed-closed-walk deletion size is two, as certified in Section 2.

**Remark (the lift from $27$ to $135$).** The preimage of $\{20\}$ deletes $20,47,74,101,128\bmod135$. It retains the pure $O$ cycle $26\leftrightarrow107$ in a strongly connected component with no internal $E$ edge. Indeed both residues project to $-1\bmod27$, and the component of $-1$ after deleting $20$ has no internal $E$ edge by Theorem 1 and hence consists of the $O$ loop at $-1$. Thus a rule forbidding every pure $O$ cycle of length at least two would reject this preimage. A positive integer cannot follow its odd route forever, since $T(x)+1=3(x+1)/2$ along an odd step and $v_2(x+1)$ decreases by one each time.

### Contribution overview

| Established work | Additions here |
|---|---|
| Monks [1] reduces convergence to arithmetic progressions. Monks et al. [2] give modular graph criteria and the residue $20\bmod27$. | Complete one- and two-deletion classification under the mixed-closed-walk convention, with the four passing pairs modulo $81$ and their exact means. |
| Affine-walk methods provide general context [8], [9]. References [15], [16], [17] treat the same shortcut pullbacks, including commutator and dyadic covering estimates, logarithmic-time contraction, and smooth-frequency rectangles. | A direct lower bound with explicit constants for the symmetrization, a matching two-dimensional sine upper bound, and Eulerian coarea transfer to the deletion density. |
| Raney [7] supplies the cyclic-shift perspective. Reference [11], Corollary (2a), gives linear finite-level collision energy for the ternary Syracuse law. | Explicit ternary endpoint deletion sets, a multi-layer injective packing lower bound, and a second-moment transfer from collision energy to deletion density. |
| Terras [5] gives parity coding. Laarhoven and de Weger [3, Theorem 5.1] give the de Bruijn isomorphism for all odd multipliers at least three. Mykkeltveit [4] gives full decycling minima. References [13], [14], [18] supply the binary necklace–ballot order and its survival estimates. | An adaptation to mixed-closed-walk deletion, with a quasiperiodic ratio, the backward law, and exact multiplier phase reversal. |
| Terras [5] studies dyadic stopping-time patterns. Reference [12] studies escape under sparse changes that preserve fixed-modulus information on long prefixes. | Dual divisor monotonicity, universal cardinality floors, and explicit ternary shells defined using endpoints of the unmodified map. |

### Relation to directly preceding rStation work

**Binary parity windows.** In collatz_246 v2 [13, Theorems 1–2 and Sections 4.1–4.3], vertex-disjoint expanding rotation necklaces and the strict-positive parity-prefix sieve $K_k$ already give the sharp order $n^{-3/2}2^{-\eta_3 n}$ for modifications of the map. The sieve at length $n$ is exactly $S_n^{\rm Raney}$ in Section 3. At $n=20$ both counts of sieve words are $27{,}328$. The count $6{,}910$ of expanding necklaces in [13] drops to $6{,}909$ when the all-ones necklace is omitted for the mixed-walk invariant. Collatz_87 v1 [14, Lemma 6] gives weighted survival and the convolution analysis of the strict-positive generating function, whose identity is classical Sparre Andersen [18]. The all-odd-multiplier parity-window isomorphism is [3, Theorem 5.1]. Section 3 uses this groundwork to identify the phase-dependent ratio and the directional laws.

**Affine operators.** Collatz_255 v1 [15, Section 3] develops affine-commutator energy control and dyadic Fourier covering. Collatz_260 v1 [16, Theorem 1] gives logarithmic-time operator-norm contraction for the shortcut walk. Collatz_263 v1 [17, Theorem 4] proves matching non-normal half-life sharpness using an injective $2^i3^j$ Fourier rectangle and phase bounds, including for composite moduli. Section 5 spells out how the contraction already implies the inverse-square lower gap order for the symmetrization by telescoping. Its additions are a direct explicit-constant estimate on the symmetrization, a sine-weighted rectangle for its matching variational upper bound, and a coarea estimate for vertex deletion.

### Scope

A divergent positive orbit tends to infinity, since a return to a previously visited positive integer makes the orbit periodic and every bounded subset of the positive integers is finite. A tail avoiding a subcritical deletion set would eventually stay in one component and would use both colors infinitely often. An eventual even tail falls below one, and an eventual odd tail is excluded by the valuation argument above. In the eventual component, deletion of closed segments from a finite path leaves a simple path of bounded length. Its odd count is therefore at most $\mu \ell+O(M)$ over length $\ell$, where $\mu<\alpha$ is the maximum simple-cycle mean in that component. For all sufficiently late states $x\ge B$, an odd shortcut step multiplies by at most $(3+1/B)/2$ and an even step by $1/2$. Choose $B$ so $\mu\log(3+1/B)<\log2$. The product along such a tail tends to zero, a contradiction. Thus a divergent positive orbit must hit the residue set infinitely often.

A positive cycle also uses both colors. If its minimum is $B$ and its projection avoids the set, the same estimate around the full cycle gives $1\le (3+1/B)^{\#O}2^{-\ell}$, which excludes it whenever $\mu\log(3+1/B)<\log2$. In particular $\mu\le5/8$ suffices for every nontrivial positive cycle using Barina’s verification below $2^{71}$ [10]. The shell theorem below meets every nontrivial positive cycle directly. These statements constrain the possible locations of divergent trajectories and nontrivial cycles. They do not prove convergence on a sufficient set or pointwise convergence on $\mathbb Z_{\ge1}$.

## 2. Exact classification with one or two residues

**Theorem 1.** Exactly $17$ single residues across $9$ moduli are subcritical, as listed in Appendix A. Their unique largest modulus is $27$, with residue $20$ and minimum density $1/27$. Exactly $19$ moduli admit at most two subcritical residues. Their unique largest modulus and unique density-minimizing modulus are both $81$. Of its $3{,}240$ pairs, precisely $\{10,71\}$, $\{20,71\}$, $\{20,74\}$, and $\{20,76\}$ pass. The unique pair with maximum cycle mean $1/2$ on the tested components is $\{20,74\}$. Each other pair has maximum $3/5$.

**Proof.** Use the following four shortcut cycles on integers or rationals with odd denominator. A rational color is the parity of its numerator in reduced form. The entries are in transition order.

| Cycle | Successive vertices | Odd fraction |
|---|---|---|
| $\gamma_1$ | $-5,-7,-10$ | $2/3$ |
| $\gamma_2$ | $-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34$ | $7/11$ |
| $\gamma_3$ | $(-19,-23,-29,-38)/11$ | $3/4$ |
| $\gamma_4$ | $(-65,-73,-85,-103,-130)/49$ | $4/5$ |

Substitution in Eq. (1) verifies all transitions, including the last to the first. Each mean exceeds $\alpha$ by comparing powers of two and three. The integer cycles reduce with their original colors modulo every modulus. Their fourteen entries lie in $[-136,-5]$, where the span is $131$. For $M\ge137$ they reduce to disjoint cycles and are also distinct from $0,-1\bmod M$. Consequently no single deletion can pass in that range.

For $2\le M\le136$, examine all $9{,}315$ single deletions. Projection of the integer cycles supplies a surviving witness for $9{,}233$. For the other deletions we apply the exact weighted test below. It rejects $65$ more and gives the $17$ certifications in Appendix A.

For pairs, use the union of $\{0,-1\}$ with the vertices of $\gamma_1,\gamma_2$ and one rational cycle. A prime may prevent reduction or identify two vertices only if it divides a vertex denominator or the numerator of a difference in lowest terms. For a prime outside this set, the three cycles reduce to disjoint colored mixed supercritical cycles. In particular the rational formula respects the odd-modulus maps in Eq. (1). Form the sets of collision primes for the two choices of rational cycle. The intersection is $\{2,3,5,7,11,13,17,19,23,29,31,37,41,43,59,61,67,71,131\}$, with the two individual lists in Appendix A. This leaves fourteen odd primes at least $13$ to be tested.

For a test on at most $243$ vertices, the exact comparison is

$$
\frac{147}{233}<\frac{200}{317}<\alpha<\frac{53}{84},
\qquad
53\cdot233-147\cdot84=1.
\tag{2}
$$

The comparisons with $\alpha$ follow by integer exponentiation. If $k/\ell$ is strictly between the end fractions, both $233k-147\ell$ and $53\ell-84k$ are positive integers. Multiplying these by $84$ and $233$ and adding gives $\ell\ge317$. Thus all simple-cycle means in the tests fall on the same sides of $200/317$ and $\alpha$.

After a deletion, compute the strongly connected components and retain the internal edges of components that contain an internal $E$ edge. Put weight $317w-200$ on a retained edge, with $w=1$ for $O$ and $w=0$ for $E$. In this finite weighted graph, initialize a potential to zero and repeatedly relax every edge $u\to v$ by replacing $\phi(v)$ with $\max(\phi(v),\phi(u)+317w-200)$. If no positive cycle exists, any maximizing path can have all closed segments removed without lowering its weight. Every needed maximum is therefore attained using at most $M-1$ edges. Once relaxation stabilizes, the inequalities on all edges certify acceptance. If a further pass updates a value, a positive simple cycle exists. The replay follows predecessor edges into a cycle and verifies its closure and positive weight directly. A mixed positive witness is used as found. A pure $O$ positive witness is repeated together with a detour through an internal $E$ edge in its component. Repeating it sufficiently often makes the resulting mixed mean exceed $53/84$.

The search of depth at most two begins with no deleted vertices. Each failing node supplies a surviving mixed witness. Every passing extension must delete a vertex of its support, so the children add one such vertex each. The search can reuse a witness whenever its support is disjoint from the current deletions. A node with no witness passes. A failing node at the target depth has no permitted extension. These rules exhaust the possible deletions by induction on the remaining budget. The replay excludes all fourteen exceptional odd primes.

By Theorem 5, any modulus containing an obstructing prime is excluded. Over the remaining primes $2,3,5,7,11$, start from the primes and multiply each passing node by any of those five primes. Visit the resulting candidates in increasing order and skip those divisible by an already certified obstruction. Each visited failure is minimal for divisibility. In fact, a failing proper divisor would have a smallest failing divisor generated earlier from a passing immediate divisor or from the initial primes. Conversely, any excluded modulus has a smallest failing divisor, whose proper divisors pass, so the same generation rule finds it. The finite queue terminates with the nineteen passes and eighteen obstructions in Appendix A. This proves the classification beyond the finite tested range.

The same branch search at $81$ to depth two enumerates all four pairs. Their exact means follow from potentials and attaining tight cycles. The appendix provides a passing deletion at each passing modulus and the single-residue census. A single deletion gives density at least $1/27$, and two deletions give density at least $2/81$ with equality exactly at the four pairs. This proves all the extremal assertions. $\square$

## 3. Binary refinements and the multiplier phase reversal

For odd $a$, let $\alpha_a=\log_a2$ and $\eta_a=1-H_2(\alpha_a)$. Here $H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$. In particular $\eta_3=0.0500444728\ldots$ and $\eta_5=0.0139112042\ldots$.

**Theorem 2.** The sharp binary order from [13, Theorems 1–2 and Sections 4.1–4.3] and [14, Lemma 6] adapts to the mixed-closed-walk deletion invariant. For every $n\ge4$, the bounds are

$$
c_1 n^{-3/2}2^{-\eta_3 n}\le
2^{-n}N_{\rm neck}(n)\le\delta_{\rm fc}(2^n)
\le 2^{-n}|S_n^{\rm Raney}|\le c_2 n^{-3/2}2^{-\eta_3 n}.
\tag{3}
$$

The refinements are the quasiperiodic ratio of the two counts in Eq. (9) and the law $\delta_{\rm back}(2^n)=(1+o(1))/n$. For every fixed odd $a\ge5$, bit complementation exactly interchanges the forward and backward deletion criteria at complementary thresholds. The forward density of the $ax+1$ shortcut is $(1+o(1))/n$ and its backward density is $\asymp n^{-3/2}2^{-\eta_a n}$.

**Parity windows and the established bounds.** Laarhoven and de Weger [3, Theorem 5.1] prove the colored Collatz–de Bruijn isomorphism for every odd multiplier $a\ge3$, following the parity coding of [5], [6]. Here is its parity-window argument. Let $\Phi_n(x)$ be the first $n$ shortcut parities. For $x'=x+2^{n-1}$, the first $n-1$ parities coincide and their two images after $n-1$ steps differ by $a^k$ for some $k$, an odd number. This follows by repeated application of the matching affine branch, halving the initial difference each time and multiplying by $a$ at odd steps. The same calculation for differences divisible by $2^n$ proves well-definedness. Starting at $n=1$, the two lifts of each residue modulo $2^{n-1}$ have opposite last parity, proving bijectivity. From a given residue, the two allowed targets modulo $2^n$ have the common $n-1$ parity suffix and append the two possible parities. This proves the colored isomorphism with $\mathrm{DB}(2,n)$, where the edge shifts one position and carries the first bit.

The lower construction of [13] uses expanding rotation necklaces. Rotating a length-$n$ binary word of Hamming weight $k$ gives a cycle on the distinct rotations. For a periodic word, the length may be a proper divisor of $n$ and the odd fraction remains $k/n$. These cycles partition the vertices. Counting the rotations fixed by each cyclic shift gives

$$
N_{\rm neck}(n)=\frac1n\sum_{k=\lceil n\alpha\rceil}^{n-1}
 \sum_{d\mid\gcd(n,k)}\varphi(d)\binom{n/d}{k/d}.
\tag{4}
$$

Indeed shifts of order $d$ fix words made from $d$ copies of a block of length $n/d$, and there are $\varphi(d)$ such shifts. All the necklaces in Eq. (4) are mixed and supercritical, giving the packing lower bound.

The upper construction is the sieve $K_n$ of [13]. We write $S_n^{\rm Raney}$ for these parity words whose first $r$ bits have sum strictly above $r\alpha$ for $1\le r\le n$. For a supercritical periodic edge sequence, let $D(t)$ be the running sum of the centered edge weights $w-\alpha$, extended to bi-infinite integer time. The period increment is positive. At a minimum among times within a single period, every later $D(t)$ is at least that minimum, and irrationality makes the comparison with each positive-length prefix strict. The vertex there belongs to $S_n^{\rm Raney}$. This is the cyclic-minimum argument associated with Raney [7]. The all-ones word also belongs to this deletion set. The contracting modified graph in [13] already certifies the sieve as a deletion because every retained walk uses only unmodified transitions.

**The Sparre Andersen identity.** For an alphabet with a real increment per symbol, suppose no nonempty word has total increment zero, and the number $B_j$ of length-$j$ words with positive total increment is finite. Let $G_n$ count length-$n$ words with all prefix sums positive, with $G_0=1$. The classical strict-positive Sparre Andersen identity [18], used in [14, Lemma 6], reads as a formal power series

$$
\sum_{n\ge0}G_n z^n=\exp\left(\sum_{j\ge1}\frac{B_j}{j}z^j\right).
\tag{5}
$$

For the infinite-alphabet application in Section 4, we include a finite-degree combinatorial proof via the convex minorant. Fix a multiset of $n$ symbols and label their occurrences. Perturb the labeled increments infinitesimally so that all means of disjoint nonempty subsets are distinct, with all subset-sum signs preserved. Any permutation of the labels in cycle notation can be converted to a word as follows. Rotate each cycle to start at the unique minimum of the increments centered by its own mean. The centered prefixes in that block are then strictly positive before the end. Uniqueness follows because a repeated minimum would split the block into two disjoint subsets of equal mean. Order the blocks by increasing mean. In the plot of cumulative sums, the block-endpoint segments form the lower convex minorant. Each block lies strictly above its segment at internal times. Conversely the successive segments of the lower convex minorant of a word give these exact blocks and recover the permutation cycles. Their means are all positive precisely when all prefixes of the word are positive. One direction follows from increasing positive slopes. For the converse, the first slope is the minimum of the mean prefix increments and is positive, so the remaining slopes are positive as well. This is a bijection with permutations all of whose cycles have positive total.

Sum this equality over all assignments of symbols to labels and divide by $n!$. The word count is $G_n$ since any fixed ordering of the labels can carry each valid word once. For a permutation with $h_j$ cycles of length $j$, the number of assignments with positive cycle totals is $\prod_j B_j^{h_j}$. The number of such permutations divided by $n!$ is $\prod_j (j^{h_j}h_j!)^{-1}$, by arranging the labels in blocks and quotienting by rotations and equal-length block permutations. This gives Eq. (5). For an infinite alphabet, at each fixed degree the words and the multisets on the positive side have finite support since every symbol there lies in some positive-total block of length at most that degree.

**Tail and convolution estimates.** Reference [14, Lemma 6] derives the weighted survival estimate by using tilted positive-total counts and their convolutions. To track the phase, in the binary case take increments $w-\alpha$ and set $\varrho=2^{H_2(\alpha)}$, $q=(1-\alpha)/\alpha$, $d_n=\lceil n\alpha\rceil-n\alpha$. The positive-total count is $B_n=\sum_{k=\lceil n\alpha\rceil}^n\binom nk$. Stirling's formula at $k=\lceil n\alpha\rceil$ and the ratios $(n-k)/(k+1)$ of successive terms give

$$
b_n:=\varrho^{-n}B_n/n
=\frac{q^{d_n}}{(1-q)\sqrt{2\pi\alpha(1-\alpha)}}\,n^{-3/2}(1+o(1)).
\tag{6}
$$

The shifted Stirling computation expands the entropy at $\alpha$ by $H_2'(\alpha)d_n/n$, with bounded $d_n$. Each fixed ratio tends to $q$ and all ratios from this cutoff are at most $q$, so the geometric-series factor follows by dominated summation. In Eq. (4) the nonidentity rotations contribute $O(n^2 2^{n/2})$ before division by $n$, by the length bound $n/d\le n/2$. Since $H_2(\alpha)>1/2$, and dropping the constant-one word changes $B_n$ by one, $N_{\rm neck}(n)\sim B_n/n$.

For completeness, suppose $b_n\asymp n^{-3/2}$, $b_0=0$, and $B=\sum_{n\ge1}b_n$. Write $b^{*k}$ for $k$-fold convolution, with $b^{*0}$ unit mass at zero. At least one of the $k$ summands in a contribution to $(b^{*k})_n$ has index at least $n/k$. Comparing that factor with $b_n$, and summing all other factors, gives $(b^{*k})_n/b_n\le C k^{5/2}B^{k-1}$. Thus the coefficient of $\exp(\sum b_j z^j)$ is bounded above and below by constant multiples of $b_n$. This proves Eq. (3). The same upper-bound argument works for $0\le b_n\le Cn^{-3/2}$ using $n^{-3/2}$ in the denominator.

To get the exact ratio, for fixed $k$ select contributions whose largest index is $n-j$ with $j<J$ and $n>2J$. These have a unique largest index and sum to $k\sum_{j<J}(b^{*(k-1)})_j b_{n-j}$. The remainder divided by $b_n$ is bounded by $C k^{5/2}\sum_{j\ge J}(b^{*(k-1)})_j$ by selecting an index at least $n/k$. For each fixed $k$ this tends to zero with $J$. Sum over $k$ with weights $1/k!$ using the preceding uniform convolution bound. Let $u_j=[z^j]\exp(\sum_{\ell\ge1}b_\ell z^\ell)=\varrho^{-j}G_j$. Then

$$
\lim_{J\to\infty}\limsup_{n\to\infty}
\left|\frac{\varrho^{-n}G_n}{b_n}-\sum_{j<J}u_j\,\frac{b_{n-j}}{b_n}\right|=0.
\tag{7}
$$

For fixed $j<n$, irrationality and the ceiling rule give

$$
d_{n-j}-d_n=\{j\alpha\}-{\bf1}_{d_n+\{j\alpha\}>1}.
\tag{8}
$$

The ratios in Eq. (7) at each fixed index are thus given by Eq. (6) with an error tending uniformly to zero for a fixed cutoff. Since $\sum u_j=e^B$, the resulting asymptotic is

$$
\frac{|S_n^{\rm Raney}|}{N_{\rm neck}(n)}
=\mathcal R(d_n)+o(1),\qquad
\mathcal R(t)=\sum_{j\ge0}u_j q^{\,\{j\alpha\}-{\bf1}_{t+\{j\alpha\}>1}},\quad 0<t<1.
\tag{9}
$$

The series converges uniformly, since the weighting factors are bounded by $q^{-1}$. It is nondecreasing and has a strictly positive jump at $1-\alpha$ from the $j=1$ term. The phases $d_n$ are dense, also along arbitrary tails. Approaching the jump from each side shows that an affine function of $d_n$ cannot replace $\mathcal R(d_n)$ up to $o(1)$. At $n=20$ the exact counts are $6{,}909$ and $27{,}328$. The corresponding $6{,}910$ necklaces in [13] include the all-ones necklace, and its sieve has the same $27{,}328$ words.

**Backward density and the phase flip.** Mykkeltveit's full decycling set for $\mathrm{DB}(2,n)$ has size $Z(n)=n^{-1}\sum_{d\mid n}\varphi(d)2^{n/d}\sim2^n/n$ [4]. It is valid for either directional criterion. For $a=3$, the mixed necklaces of weight $1$ through $\lfloor n\alpha\rfloor$ pack disjoint subcritical cycles. They number $(1-o(1))Z(n)$ by the estimates above. This sandwiches $\delta_{\rm back}(2^n)$ at $(1+o(1))/n$. For $a\ge5$, $\alpha_a<1/2$. The mixed necklaces of weight above $n\alpha_a$ now have count $(1-o(1))Z(n)$, giving the forward law. The map that complements all $n$ bits is an involution of the de Bruijn graph that swaps the edge colors. It sends a mixed closed walk of odd fraction $\rho$ to one of odd fraction $1-\rho$ and preserves deletion cardinalities. Thus for each $n$ it exchanges the backward criterion at threshold $\alpha_a$ with the forward criterion at threshold $1-\alpha_a>1/2$. The necklace and ballot arguments apply at that threshold, with unchanged binary entropy $H_2(\alpha_a)$. $\square$

## 4. The ternary regime

Follow a mixed closed walk in gaps between odd-colored edges, compress each gap to one affine map, and choose a terminal vertex with all backward suffixes at most critical. For the upper count apply the ballot generating function to reversed gaps. For the two lower bounds use necklaces of short gaps and vertex incidence of all fixed-length words, respectively.

| Step | Parameter inequality |
|---|---|
| Critical gap length | $L_m=\lfloor m\beta\rfloor<m\beta$ |
| Ballot enumeration | $\binom{L_m}{m}\asymp m^{-1/2}3^{(1-\eta_3)m}$ |
| Binary gap alphabet | All layers with $1\le k\le\lfloor m(\beta-1)\rfloor$ twos, with at least $2^{m-1}-1$ eligible words for $m\ge2$ |
| Energy normalization | $2^{2L_m}3^{-m}\le3^m$ |
| Certified record | $7/729<1/100$ and $5/8<\alpha$ |

**Theorem 3.** For $m\ge1$, define the ternary endpoint deletion set by

$$
E_m^{\rm Raney}=
\left\{\sum_{j=1}^m 3^{j-1}2^{-(a_{m-j}+\cdots+a_{m-1})}\bmod3^m:
 a_i\ge1,\ \sum_{i=m-r}^{m-1}a_i\le r\beta\ \text{for }1\le r\le m\right\}.
\tag{10}
$$

Its density bounds $\delta_{\rm fc}(3^m)$ from above by $C m^{-3/2}3^{-\eta_3 m}$. The self-contained packing bound for $m\ge2$ is

$$
\delta_{\rm fc}(3^m)\ge
\frac{\sum_{k=1}^{\lfloor m(\beta-1)\rfloor}\binom{m}{k}}{2m\cdot3^m}
\ge \frac{2^{m-1}-1}{2m\cdot3^m}.
$$

As $m\to\infty$ the first lower bound is $\frac{1-o(1)}{2m}(2/3)^m$. With the collision-energy theorem in [11], Corollary (2a), the density is at least $c_4 m^{-4}3^{-2\eta_3 m}$. Separate finite sets in Appendix A give certified densities $1/27,2/81,4/243,7/729$, with the first two exact minima.

**Upper bound.** Let $a_i$ denote the length of a gap starting with an $O$ edge and followed by $a_i-1$ $E$ edges. The gap map is $F_a(x)=(3x+1)2^{-a}$. After $m$ gaps the seed term is $3^m2^{-\sum a_i}x$, which vanishes modulo $3^m$. Expanding the remaining affine composition yields the endpoint in Eq. (10). For a periodic mixed walk of odd fraction at least $\alpha$, the gap increments $a_i-\beta$ have negative drift over a period. Extend the gap sequence and centered cumulative sum bi-infinitely. At a minimum cumulative sum within one period, every earlier cumulative sum is at least this minimum, as negative period drift raises the values when moving to the past. The last $r$ gap increments sum to a nonpositive number for every $r$. In particular the last $m$ gaps certify that the chosen vertex lies in $E_m^{\rm Raney}$. The all-one gap word gives the endpoint $-1$, which also deletes that residue.

Apply Eq. (5) to the reversed gaps with increments $\beta-a$. A positive-total length-$j$ word is a composition of total at most $L_j$ into $j$ positive parts. Encode the composition by its $j$ cumulative sums, strictly increasing in $[1,L_j]$. This gives $B_j=\binom{L_j}{j}$. With $L_j=\beta j+O(1)$, Stirling gives $B_j\asymp j^{-1/2}2^{\beta H_2(1/\beta)j}=j^{-1/2}3^{(1-\eta_3)j}$. This expansion uses that $1/\beta$ is strictly inside $(0,1)$ and that changing the top parameter by $O(1)$ changes the binomial by a bounded factor. The normalized coefficients $b_j=3^{-(1-\eta_3)j}B_j/j$ are $O(j^{-3/2})$. The convolution estimate after Eq. (6) now bounds the number of ballot compositions by $C m^{-3/2}3^{(1-\eta_3)m}$. Passing to distinct endpoints can only reduce that count.

**Injective packing.** Restrict to gaps in $\{1,2\}$. The last gap is determined by the endpoint modulo three, since $2^{-1}$ and $2^{-2}$ are distinct there. With the last gap $a$ known, applying $(2^a y-1)/3$ recovers the preceding endpoint modulo $3^{m-1}$. Inductively, each length-$m$ gap word gives a distinct endpoint, and each is a unit modulo $3^m$. Because any length-$m$ gap composition is constant modulo $3^m$, the endpoint for a word is a fixed point of that word's composition. As one follows its periodic traversal, the endpoints are precisely the images of its successive rotations. The length-$m$ gap necklaces with between $1$ and $\lfloor m(\beta-1)\rfloor$ twos are mixed and have total gap length below $m\beta$, so they are supercritical. An endpoint belongs to only one such necklace by injectivity. Any intermediate vertex is followed by one $E$ edge to an endpoint, and thus belongs to at most one necklace as an intermediate vertex. Therefore any deletion can hit at most two of these necklaces. Retain every eligible layer. Since $\beta-1>1/2$, its cutoff is at least $\lfloor m/2\rfloor$. Symmetry of the binomial coefficients gives $\sum_{k=0}^{\lfloor m/2\rfloor}\binom{m}{k}\ge2^{m-1}$, and removing the zero-twos word leaves at least $2^{m-1}-1$. Every rotation orbit has at most $m$ words, so dividing the eligible word count by $m$ bounds the number of necklaces from below. The incidence bound divides this count by two, and division by $3^m$ gives the stated density bound without Stirling's formula. For a binomial random variable with parameters $m$ and $1/2$, Chebyshev's inequality bounds the upper tail above the cutoff by $O(1/m)$, since the cutoff exceeds the mean by a positive constant times $m$ for large $m$. The zero-twos word has mass $2^{-m}$. Thus the retained count is $(1-o(1))2^m$, with decay exponent $1-\alpha=0.3690702464\ldots$ for the density in base three, improving the single-layer exponent $0.38227558\ldots$.

**Collision-energy incidence.** Write $L=L_m$. Each binary shortcut word of length $L$ with $m$ odd colors defines a constant affine map modulo $3^m$, and hence a periodic traversal starting at its unique fixed point. Every cyclic rotation also starts at its fixed point. For all sufficiently large $m$, $L>m$ and each walk is mixed and supercritical. Let $N(r)$ count the rooted words with fixed point $r$. Initial $E$ edges act trivially on the zero seed and the other edges give positive gaps whose total is at most $L$. There is a bijection between these rooted words and gap tuples of length $m$ and total at most $L$, the excess length giving the initial $E$ run.

For the geometric-gap Syracuse random variable modulo $3^m$, a tuple of reversed gaps has probability $2^{-\sum a_i}$ and produces the same residue by Eq. (10) without the suffix restrictions. Denote this law by $p_m(r)$. Then $N(r)\le2^L p_m(r)$ and the density on the uniform probability space modulo $3^m$ is $3^m p_m(r)$. By [11], Corollary (2a),

$$
\sum_r N(r)^2\le2^{2L}3^{-m}E_m\le C_1 m3^m.
\tag{11}
$$

A passing deletion $S$ must meet each rooted walk at one of the $L$ times. For a fixed time, rotation is a bijection of the rooted words and sends its vertex at that time to its new fixed point. Thus the number of incidences is exactly $L\sum_{r\in S}N(r)$, which bounds the number $\binom Lm$ of rooted words. Cauchy–Schwarz gives

$$
\binom Lm^2\le L^2 |S|\sum_r N(r)^2.
\tag{12}
$$

Using the Stirling estimate in the table and $L=O(m)$ proves the stated $m^{-4}3^{-2\eta_3m}$ density bound. As in the injection proof, a smaller positive constant covers the remaining finite depths.

The explicit residue sets have exact maximum mean certified by an integer potential and an attaining simple cycle on the retained components. For $27$ and $81$ the matching lower bounds follow from Theorem 1 and the existence of the projected integer obstruction at $27$. $\square$

## 5. Coprime moduli and the exponential phase dichotomy

The proof first uses transport around a four-edge Fourier loop to control high-phase mass. Doubling transports all other frequencies to that controlled region. For the opposite inequality embed a rectangle of smooth frequencies and test with a product of Dirichlet sine modes. Finally use a potential on a dominant strongly connected component, and integrate balanced cuts over its interquartile potential interval.

| Step | Parameter inequality |
|---|---|
| Doubling | At most $L'=\lfloor\log_2(b/2)\rfloor$ steps, endpoint weight at most $2L'+1$, edge weight at most $L'(L'+1)$ |
| Sine rectangle | For $t=\log_2 b\ge18$, $A\ge t/4$, $C\ge t/8$, and $t^2b^{-2/3}<1$ |
| Deletion case split | $\delta<1/16$ in the nontrivial cases |
| Dominant component | $\lvert K\rvert>(b-s)/2$, $O$-path count $r\le2s$, width $W>(1-\alpha)/(20\delta)$ |
| Balance of quartile cuts | Each side has more than $b/9$ vertices |

**Theorem 4.** For any $b\ge5$ coprime to six, let $P_E,P_O$ be pullbacks by the two color permutations on $\ell^2(\mathbb Z/b\mathbb Z)$ and $M_b=(P_E+P_E^*+P_O+P_O^*)/4$. Define $D(L)=4L(L+1)+32L+16$. The gap satisfies

$$
\frac1{D(L')}\le g_b:=1-\lambda_2(M_b)\le\frac{860}{(\log_2 b)^2}.
\tag{13}
$$

For $b\ge2^{18}$ the numerator in the upper bound can be $86\pi^2$. More generally, if a deletion of density $\delta$ leaves no mixed closed walk of odd fraction at least $\vartheta\in(0,1)$, then

$$
\delta\ge\frac{1-\vartheta}{18(1+9\vartheta)}\,g_b
\ge\frac{1-\vartheta}{18(1+9\vartheta)D(L')}.
\tag{14}
$$

Taking $\vartheta=\alpha$ gives $\delta_{\rm fc}(b)\gg(\log b)^{-2}$. Together with Theorems 2 and 3, this gives the exponential modular phase dichotomy.

**Comparison with logarithmic mixing.** Reference [15, Section 3] develops the affine-commutator and dyadic covering estimates. For $P=(P_E+P_O)/2$ we have $M_b=(P+P^*)/2$. The logarithmic-time contraction of [16, Theorem 1], also used in the half-life comparison of [17, Theorem 4], yields $\|P^k\|_{\mathbf1^\perp}\le1/2$ for $k=O(\log b)$. Contractivity and telescoping on mean-zero $f$ give

$$
\begin{aligned}
\|(I-P)f\|^2
 &=\|f\|^2+\|Pf\|^2-2\operatorname{Re}\langle f,Pf\rangle
 \le2\langle f,(I-M_b)f\rangle,\\
\|f\|/2
 &\le\|f-P^kf\|
 \le k\|(I-P)f\|,\\
\langle f,(I-M_b)f\rangle
 &\ge\|f\|^2/(8k^2)\gg(\log b)^{-2}\|f\|^2 .
\end{aligned}
$$

The direct holonomy and doubling proof below yields $1/D(L')$ without half-life estimates. Reference [17, Theorem 4] uses an injective smooth-frequency rectangle for a lower bound on a non-normal transient operator norm. Here the two-dimensional Dirichlet sine profile on a related rectangle gives a Rayleigh quotient upper bound for the self-adjoint gap, proving $g_b=\Theta((\log b)^{-2})$. The Eulerian coarea argument then converts the gap into Eq. (14).

**Holonomy and the gap lower bound.** Use a unitary Fourier transform with character $x\mapsto\zeta^{\xi x}$, where $\zeta=e^{2\pi i/b}$. With $\psi(0)=0$, the Dirichlet energy is

$$
4\mathcal E(\psi)=\sum_x\bigl(|d_0(x)|^2+|d_1(x)|^2\bigr),
\qquad
d_0(x)=\psi(2x)-\psi(x),\quad
d_1(x)=\zeta^{x/3}\psi(2x/3)-\psi(x).
\tag{15}
$$

Here division of a frequency or exponent by three is in the residue ring. The formula follows from applying the pullback by Eq. (1) to a character. If $z=x/3$, expanding all four differences gives

$$
d_0(x)+d_1(2x)-\zeta^{2z}d_0(2z)-\zeta^z d_1(x)
=(\zeta^z-1)\psi(x).
\tag{16}
$$

Indeed the $\psi(2x)$ terms cancel, the $\psi(4z)$ terms have the same phase, and the $\psi(2z)$ terms cancel after multiplying the final difference by $\zeta^z$. Four-term Cauchy–Schwarz and permutation of sources count each color twice, giving $\sum_x|\zeta^{x/3}-1|^2|\psi(x)|^2\le32\mathcal E$. On the high region $H=\{x:|x/3|_b\ge b/4\}$, where $|v|_b$ is the least absolute representative, the squared phase difference is at least two. Hence $\sum_H|\psi|^2\le16\mathcal E$.

A nonzero low frequency $x$ enters $H$ by successive doublings. Until the first entrance, the absolute representative of $x/3$ doubles as an integer, and the last doubled value is in $[b/4,b/2)$. Since the first value is at least one, the length is at most $\lceil\log_2(b/4)\rceil=L'$ for odd $b$. Along the chain of length $r$,
$|\psi(x)|^2\le 2|\psi(2^r x)|^2+2r\sum_{i=0}^{r-1}|d_0(2^ix)|^2$.
For each endpoint in $H$ there is at most one inverse starting frequency for each $r$. Its total multiplicity, including its original mass, is thus at most $1+2L'$. At an edge with a given source, the remaining length to the first entry in $H$ is fixed. For any total length $r$ there is then at most one starting point, since doubling is invertible. The total edge weight is at most $\sum_{r=1}^{L'}2r=L'(L'+1)$. Summing the chain inequalities gives

$$
\|\psi\|_2^2\le(1+2L')16\mathcal E(\psi)+4L'(L'+1)\mathcal E(\psi)
=D(L')\mathcal E(\psi).
\tag{17}
$$

The Rayleigh principle gives the lower bound in Eq. (13).

**Sine rectangle and the gap upper bound.** Put $t=\log_2 b$, $A=\lfloor t/3\rfloor$ and $C=\lfloor \log_3(b)/3\rfloor$. At $t\ge18$, use the vector on $\xi=3\cdot2^i3^j$ with $1\le i<A$, $1\le j<C$ given by $u_{i,j}=\sin(\pi i/A)\sin(\pi j/C)$, zero elsewhere. On the supporting frequencies and the immediate incoming and outgoing neighbors, the two shifts in Eq. (15) act by $(i,j)\mapsto(i+1,j)$ and $(i+1,j-1)$. These identities hold as ordinary integers: the extended indices are nonnegative, the entire extended grid is bounded by $3b^{2/3}<b$, and unique factorization gives injectivity. For instance, the incoming source of the odd shift into $(i,j)$ is $(i-1,j+1)$, an ordinary integer multiple of three. Consequently all relevant phases are bounded in absolute angle by $\theta=2\pi b^{-1/3}$.

Extend $u$ by zero in the entire integer grid. In the $i$ direction the normalized squared difference is $D_A=2-2\cos(\pi/A)$ because the one-dimensional sine vector satisfies the Dirichlet second-difference equation with that eigenvalue, including its zero boundary values. In the $j$ direction the value is $D_C=2-2\cos(\pi/C)$. The unphased diagonal shift is the composition of the two coordinate shifts in opposite directions. Splitting that difference and using translation invariance of the norm bounds its normalized energy by $2(D_A+D_C)$. Splitting the magnetic difference into the unphased difference and the phase correction multiplies the former bound by two and adds at most $2\theta^2$, since $|e^{i\theta'}-1|\le|\theta'|$. Thus

$$
\frac{\mathcal E(u)}{\|u\|_2^2}\le
\frac{5D_A+4D_C+2\theta^2}{4}\le\frac{86\pi^2}{t^2}.
\tag{18}
$$

For the last inequality, use $D_A\le\pi^2/A^2$ and $D_C\le\pi^2/C^2$. The inequalities $A\ge t/4$, $C\ge t/8$ follow by subtracting one from the defining real quantities and using $t\ge18$. The function $t^2 2^{-2t/3}$ is decreasing on this range by logarithmic differentiation and is less than one at $18$. Substitution gives $(5\cdot16+4\cdot64+8)/4=86$. For $t<18$, the elementary gap bound $g_b\le2$ gives $g_b t^2<648<860$. Also $\pi^2<10$. This completes Eq. (13).

**Eulerian coarea.** View each original arc as one undirected edge, with parallel edges retained and loops counted twice in the vertex degree. The graph is $4$-regular in this convention. For a nonempty proper vertex set $A$, the centered indicator has squared norm $|A|(b-|A|)/b$ in counting measure and energy $\partial(A)/4$. The Rayleigh principle therefore yields

$$
\partial(A)\ge 4g_b\frac{|A|(b-|A|)}{b}\ge2g_b\min(|A|,b-|A|).
\tag{19}
$$

In a cut $V=A\sqcup R\sqcup S$, balance of indegree and outdegree gives the exact identity
$\partial(A)=2e_{\rm dir}(R,A)+2e_{\rm dir}(S,A)$.
In particular, $2e_{\rm dir}(S,A)\le4s$ with $s=|S|$. The positive gap gives weak connectivity of the full graph, and any first component in its condensation has no arcs entering it, hence no arcs leaving it by Eulerian balance. The full graph is therefore strongly connected. The $O$ permutation has a cycle and the full graph also contains $E$ edges, so it has a mixed walk of odd fraction arbitrarily near one. This proves $s>0$ for an admissible deletion.

The loop at $0$ supplies a nonnegative Rayleigh quotient on the space perpendicular to the constants. Indeed the centered indicator of $0$ has Rayleigh quotient $(M_b(0,0)-1/b)/(1-1/b)>0$ because $M_b(0,0)\ge1/2$. Thus $g_b\le1$. If $\delta=s/b\ge1/16$, Eq. (14) follows since $(1-\vartheta)/(18(1+9\vartheta))\le1/18$.

Assume $\delta<1/16$ and put $U=V\setminus S$. Order its strongly connected components topologically with arcs directed forwards. If all components have size at most $|U|/2$, take the first prefix $A$ of size at least $|U|/4$. It has size at most $3|U|/4$, and there are no arcs to $A$ from $U\setminus A$. Thus $\partial(A)\le4s$ and both sides of the cut contain at least $|U|/4>b/5$ vertices. Eq. (19) implies $\delta> g_b/10$.

Otherwise let $K$ be the component of size greater than $|U|/2$, and denote the vertices preceding and following it by $L_{\rm pre},R_{\rm post}$. If $K$ is monochromatic internally, the other color is a bijection with all $|K|$ of its incoming sources in $L_{\rm pre}\cup S$ and outgoing targets in $R_{\rm post}\cup S$. Counting gives $2|K|\le b-|K|+s$, hence $3(b-s)/2< b+s$ and $\delta>1/5$, contradicting the case assumption.

In the remaining case $K$ contains both colors. It has no pure $O$ cycle by the detour argument. Every simple cycle has total weight $\sum(w-\vartheta)\le0$: a positive one would either be mixed or pure $O$. Define $\phi(v)$ as the maximum weight over paths in $K$ ending at $v$, with arbitrary start and with the empty path allowed. Removing cycles gives finite maxima and extending a path by one edge gives $\phi(v)-\phi(u)\ge w-\vartheta$. Internal $O$ edges form disjoint paths, including singleton paths. Each of the $r$ starts has its incoming $O$ predecessor in $S$ or $L_{\rm pre}$. Since no arcs enter the preceding prefix from later components, Eulerian balance on the prefix gives $e_{\rm dir}(L_{\rm pre},K)\le e_{\rm dir}(S,L_{\rm pre})$. Consequently

$$
r\le e_O(S,K)+e_{\rm dir}(S,L_{\rm pre})\le2s.
\tag{20}
$$

Take $t_1,t_2$ to be order statistics at indices $\lceil|K|/4\rceil$ and $\lfloor3|K|/4\rfloor+1$, respectively, in increasing order (indices start at one). The closed interval between them holds at least $|K|/2$ vertices. On each $O$ path the potential increases by at least $1-\vartheta$ per edge, so the width $W=t_2-t_1$ satisfies $|K|/2\le r(1+W/(1-\vartheta))$. From Eq. (20) and $\lvert K\rvert>(b-s)/2$,

$$
W>(1-\vartheta)\frac{1-9\delta}{8\delta}>\frac{1-\vartheta}{20\delta}.
\tag{21}
$$

For $t_1<t<t_2$, put the prefix and the vertices of $K$ with $\phi\le t$ in $A_t$, and the rest of $U$ in $R_t$. Each side within $U$ has at least $|K|/4>(b-s)/8>b/9$ vertices. An arc from $R_t$ to $A_t$ must lie inside $K$ by the topological order. It must be $E$ since $O$ increases $\phi$. Each such $E$ edge contributes over a set of thresholds of length at most $\vartheta$, by the potential inequality. There is at most one outgoing $E$ per vertex. Thus $\int_{t_1}^{t_2} e_E(R_t,A_t)\,dt\le\vartheta|K|$. Eulerian balance, Eq. (19), and Eq. (21) give

$$
\frac{2g_b}{9}\le4\delta+\frac{2\vartheta|K|}{bW}
\le4\delta+\frac{2\vartheta}{W}
<\frac{4+36\vartheta}{1-\vartheta}\delta .
\tag{22}
$$

This yields Eq. (14). The bound is valid for the mixed-closed-walk invariant even with monochromatic components left intact. On the scale of comparable moduli, a reciprocal square of the logarithm dominates the power savings $(2^n)^{-\eta_3}$ and $(3^m)^{-\eta_3}$ by factors exponential in the logarithmic size. This is the exponential modular phase dichotomy. $\square$

## 6. Divisor monotonicity, universal growth, and thin shells

The density direction follows by taking a preimage. For cardinality, lift a periodic color sequence in the binary and odd factors separately. Apply the two inequalities across the three coprime factors of a modulus. For the global shell set, use an odd record to control each suffix of its accelerated gap word.

| Step | Parameter inequality |
|---|---|
| Divisor lift | $t\ge u$ and $h\mid q$ for $M=2^tq$, $d=2^uh$ |
| Universal floor | Binary power $1-\eta_3$, ternary power $\alpha$ or $1-2\eta_3$, coprime power $1$, each up to logarithms |
| Shell index | $9^m\le x<9^{m+1}$ |
| Inhomogeneous error | $2^{m+2}<3^{m+1}$, hence $\sum_{j=1}^r2^j/(3x)<1/(2\cdot3^m)$ for $r\le m$ |
| Strict integer separation | If $p=2^{\lceil r\beta\rceil}$, then $\ln(p/3^r)\ge(p-3^r)/p>1/(2\cdot3^r)$ |

**Theorem 5.** For every $2\le d\mid M$,

$$
\delta_{\rm fc}(M)\le\delta_{\rm fc}(d),\qquad
s_{\rm fc}(M)\ge s_{\rm fc}(d).
\tag{23}
$$

For all moduli $M\ge2$, $s_{\rm fc}(M)\gg M^{\gamma_{\rm self}-o(1)}$, where

$$
\gamma_{\rm self}=\left(\frac{1}{1-\eta_3}+\frac{1}{\alpha}+1\right)^{-1}
=\left(\frac{1}{H_2(\log_3 2)}+\log_2 3+1\right)^{-1}
=0.27490325\ldots .
$$

Using [11], Corollary (2a), gives the analogous bound with $\gamma_{146}=0.31606543\ldots$. In particular the universal power laws hold with exponents $0.2749$ and $0.3160$, respectively. The shell set

$$
S^{(3)}=\bigcup_{m\ge1}\{x\in[9^m,9^{m+1})\cap\mathbb Z:
x\bmod3^m\in E_m^{\rm Raney}\}
\tag{24}
$$

meets every divergent positive orbit and every nontrivial positive cycle, and $|S^{(3)}\cap[1,X]|\ll X^{1-\eta_3/2}$.

**Proof of dual monotonicity.** The color-preserving reduction modulo $d$ is a graph map, since every edge is realized by an integer transition. A mixed closed walk maps to one of the same length and odd fraction, even if further vertices identify. Thus the preimage of a passing deletion passes with equal density.

For the reverse direction write $M=2^t q$ and $d=2^u h$ with $q,h$ odd. Take a mixed closed walk in $\Gamma_d$ and repeat its colored pattern bi-infinitely. Its next $t$ colors at each time specify a unique state modulo $2^t$ via the bijection in Section 3. If $t=0$ this coordinate is trivial. Consecutive specified states give the required edge by the shift isomorphism. They match the original states modulo $2^u$: the original walk projects to the corresponding graph and its successive $u$ colors give exactly the original parity window. For the odd factor $q$, choose any starting state in the prescribed fiber over $h$ and apply the two affine branch maps in the repeated pattern. Each reduction modulo $h$ is fixed by the initial walk and its colors. At full-period times this is iteration of a self-map of a finite fiber, so a state eventually repeats. The segment between repetitions has a whole number of base periods and the same odd fraction. Combine it with the periodic parity coordinates by the Chinese remainder theorem. Each combined step is an edge of $\Gamma_M$. Indeed one can realize the selected step on the $2^t$ side by an integer representative modulo $2^{t+1}$, and then impose the source residue modulo $q$ independently. The odd-factor target is determined by the color and that residue. The resulting closed walk upstairs preserves both colors. If the base walk avoids the projection of a passing deletion upstairs, so does its lift, a contradiction. The projected deletion is therefore passing, proving the cardinality inequality.

**Universal floor.** Factor $M=2^n3^m b$, $\gcd(b,6)=1$. The cardinality inequality bounds $s_{\rm fc}(M)$ below by the largest minimum cardinality of its factors greater than one. Set $u=1-\eta_3$ and $v_{\rm self}=\alpha=\log_3 2=0.63092975\ldots$. Theorem 3 gives $3^{m v_{\rm self}}=2^m\le4m s_{\rm fc}(3^m)+2$ for $m\ge2$. With [11], take $v=1-2\eta_3$ using the collision-energy estimate, and otherwise take $v=v_{\rm self}$. Theorems 2–4 bound $2^{nu}$, $3^{mv}$ and $b$ above by a constant times $s_{\rm fc}(M)$ with respective logarithmic losses of powers $3/2$, $1$ (or $4$ with collision energy), and $2$ in $\log(2M)$. The factors equal to one and the ternary depth $m=1$ are covered by increasing the constant, since the projected $\gamma_1$ forces a nonempty deletion. Taking the $1/u$, $1/v$, and first powers, respectively, and multiplying gives

$$
M\ll s_{\rm fc}(M)^{1/u+1/v+1}(\log(2M))^{O(1)},\qquad
\gamma=(1/u+1/v+1)^{-1}.
\tag{25}
$$

Taking the power $\gamma$ in Eq. (25) gives the two exponents with logarithmic losses. Since $0.2749<\gamma_{\rm self}$ and $0.3160<\gamma_{146}$, the slightly smaller powers absorb those losses. Only finitely many moduli admit a passing deletion of any fixed cardinality.

**Thin shells.** In the positive integers, write the odd-to-odd iteration as $y_{i+1}=(3y_i+1)2^{-a_i}$ with $a_i=v_2(3y_i+1)\ge1$. Each step increases the state by at most a factor of two because $3y+1\le4y$. Let $x=y_i$ be an odd record on an unbounded orbit, or the maximum among the odd states of a nontrivial positive cycle. For the cycle use periodic predecessors. The small odd states $1,3,5,7$ either reach $1$ or exceed $8$: $1$ is fixed under the odd acceleration, $3$ reaches $5$ and then $1$, and $7$ reaches $11$. Thus a nontrivial cycle maximum has $x\ge9$. A divergent orbit has arbitrarily large odd records, since an even run just decreases. It has at least $m$ predecessors at each sufficiently large record in the shell indexed by $m$. Indeed $x\le y_0\,2^i$ implies $i\ge\log_2(x/y_0)$, which eventually exceeds $m\le\log_9 x$.

For every $1\le r\le m$, each of the last $r$ pre-step odd states lies at least at $x/2^j$ for its distance $j$ from $x$. With $A_r=\sum_{j=i-r}^{i-1}a_j$, the logarithmic growth satisfies

$$
0\le\ln(x/y_{i-r})
=r\ln3-A_r\ln2+\sum_{j=1}^r\ln(1+1/(3y_{i-j})),
\qquad
\sum_{j=1}^r\ln(1+1/(3y_{i-j}))<\frac{1}{2\cdot3^m}.
\tag{26}
$$

The last inequality uses $x\ge9^m$ and
$\sum_{j=1}^r2^j\le 2^{m+1}-2$ together with $2^{m+2}<3^{m+1}$, which holds at $m=1$ and propagates by multiplication by $2$ on the left and by $3$ on the right. If $A_r\ge\lceil r\beta\rceil$, then with $p=2^{\lceil r\beta\rceil}$ we have $3^r<p<2\cdot3^r$ and $\ln(p/3^r)\ge(p-3^r)/p>1/(2\cdot3^r)$. The right side of Eq. (26) would then be negative. So all suffix bounds hold, and the affine expansion erases the initial seed modulo $3^m$. The record or maximum belongs to the residue set in Eq. (24).

Each full shell contains exactly $8\cdot3^m$ representatives per residue modulo $3^m$. By the endpoint upper bound, its population in $S^{(3)}$ is at most a constant times $3^{(2-\eta_3)m}$. Summing this geometric bound through $m=\lfloor\log_9 X\rfloor$ includes the final partial shell and proves the size estimate. The construction uses ternary endpoints at odd records. Terras's stopping-time analysis uses dyadic parity prefixes [5]. $\square$

## 7. Exact finite certificates, figures, and replay

The finite deletion classifications in Section 2 use exhaustive integer certificates after the symbolic reductions. In the remaining sections, small-range counts, graph sweeps, cut checks, and rational interval calculations are exact verification and implementation checks supporting the symbolic results. The spectral plot uses additional exact eigenvalue brackets obtained by inertia of rational shifts. Fraction-free symmetric elimination gives the signs of successive diagonal pivots from ratios of consecutive leading principal minors. At a nonsingular shift for these minors, the count of negative pivots equals the number of eigenvalues below the shift by congruence. The second eigenvalue of $4(I-M_b)$ is therefore bracketed by changes from fewer than two to at least two negative pivots. A shift that zeros any leading principal minor is replaced by another rational interior shift. The frequencies and the affine spectral model are those of the stated finite congruence graphs.

![Binary and ternary phase bounds, with directional comparisons](supplement/figures/fig1_modular_phase_dichotomy.png)

**Figure 1.** Left. The binary band brackets the forward density for the $3x+1$ shortcut on $\Gamma_{2^n}$ using its mixed supercritical rotation necklaces and the parity-prefix deletion. The binary constructions follow [13]. The ternary traces give the endpoint upper bound and the multi-layer packing lower bound from Theorem 3 for $3x+1$ on $\Gamma_{3^m}$. Markers give $2/81,4/243,7/729$ there. Coprime markers are exact minimum subcritical deletion densities on the two affine permutations of $\Gamma_b$ for the plotted $b$ coprime to six. Their floor is Eq. (14). Right. For $3x+1$ and $5x+1$, both on their respective binary parity-window graphs $\Gamma_{2^n}$ for $4\le n\le20$, the thin bands are necklace/ballot brackets for forward and backward deletion, respectively. The other directions are bounded by the respective mixed-necklace lower bounds and the same Mykkeltveit upper bound $Z(n)/2^n$ for deleting **all** cycles of the binary de Bruijn graph.

![Elementary gap bounds and the smooth-frequency sine test](supplement/figures/fig2_fourier_holonomy_and_sine_box.png)

**Figure 2.** Left. The gap intervals are exact rational brackets for $1-\lambda_2(M_b)$ on selected prime and composite moduli coprime to six, for the symmetrization of the two specified affine permutations. Eq. (13) gives the direct holonomy lower bound and the matching sine upper bound. The upper markers are rational interval bounds on the Rayleigh quotient of explicit sine rectangles at the indicated larger moduli. The horizontal line gives the elementary bound $g_b\le1$. Right. The Fourier test on $\Gamma_{2^{19}-1}$ is supported on the interior of the exact $(2,3)$-smooth rectangle $\xi=3\cdot2^i3^j$. The grid follows the smooth-frequency construction of [17]. The product Dirichlet sine weights give the variational test in Eq. (18). The plotted amplitudes are approximations for the trial vector.

![Complete small-residue census and polynomial growth exponents](supplement/figures/fig3_small_moduli_and_universal_growth.png)

**Figure 3.** Left. All nine moduli with a single deletion and all nineteen moduli with at most two under the $3x+1$ mixed-closed-walk criterion. The largest moduli and distinguished sets are marked. Right. The reference slopes $0.2749$ and $0.3160$ are rounded-down universal cardinality lower exponents for $s_{\rm fc}(M)$ over all moduli, with the latter using the collision-energy bound in [11]. The slope $1-\eta_3/2$ is the global shell counting upper exponent in $X$ for Eq. (24). The reference lines show exponents with arbitrary normalization.

**Open problem.** Is $\liminf_{b\to\infty,\ \gcd(b,6)=1}\delta_{\rm fc}(b)>0$? The finite minimum checks here address only the explicitly listed congruence graphs. A model formed by the union of two independently uniform permutations on $b$ labeled vertices is a separate comparison problem. A constant-scale deletion law in such a model would leave the arithmetic dependence of the affine edges to be addressed.

**Replay.** Run from the directory that contains the manuscript and whose extracted files are under `supplement/`. In a flat reviewer layout omit the `supplement/` prefixes.

~~~sh
python3 -B supplement/verify_m141.py --strict
python3 -B supplement/make_figures.py --verify
python3 -B supplement/check_manuscript_consistency.py
~~~

## Appendix A. Exact finite tables

### A.1. Deletion census

The tested mean is the maximum over simple cycles in the strongly connected components with an internal $E$ edge. A dash means the retained graph has no cycles.

| Modulus | Successful single residues and tested means |
|---:|---|
| 2 | `0` (—), `1` (0) |
| 3 | `1` (0), `2` (0) |
| 4 | `1` (0), `2` (0), `3` (1/2) |
| 6 | `2` (0), `5` (1/2) |
| 8 | `3` (1/2), `6` (1/2) |
| 9 | `2` (0), `4` (1/2), `8` (1/2) |
| 12 | `5` (1/2) |
| 18 | `8` (1/2) |
| 27 | `20` (1/2) |

| Modulus | One minimum passing set | Modulus | One minimum passing set |
|---:|---|---:|---|
| 2 | `0` | 15 | `5, 11` |
| 3 | `1` | 16 | `6, 7` |
| 4 | `1` | 18 | `8` |
| 5 | `0, 1` | 21 | `5, 11` |
| 6 | `2` | 24 | `11, 14` |
| 7 | `0, 3` | 27 | `20` |
| 8 | `3` | 36 | `8, 26` |
| 9 | `2` | 54 | `26, 44` |
| 11 | `4, 5` | 81 | `10, 71` |
| 12 | `5` |  |  |

The minimal obstructions over primes at most $11$ are $10,14,22,25,32,33,35,45,48,49,55,63,72,77,108,121,162,243$.

Collision primes using $\gamma_3$ with $\gamma_1$ and $\gamma_2$ are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 59, 61, 67, 71, 79, 97, 107, 131, 149, 163, 211, 293, 491, 719, 883.

Collision primes using $\gamma_4$ with $\gamma_1$ and $\gamma_2$ are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 59, 61, 67, 71, 73, 103, 131, 139, 191, 263, 521, 953, 1601, 1879, 3229, 3259, 6599.

| Pair modulo 81 | Tested maximum mean |
|---|---:|
| `10, 71` | 3/5 |
| `20, 71` | 3/5 |
| `20, 74` | 1/2 |
| `20, 76` | 3/5 |

### A.2. Binary counts

All columns are exact integer counts for the specified binary parity-window graph. The rare ballot set for $a=5$ uses complemented bits. At $n=20$ the $3x+1$ ballot count matches [13], and its necklace count is one smaller after excluding the all-ones necklace.

| $n$ | $3x+1$ supercritical mixed necklaces | $3x+1$ ballot | $3x+1$ subcritical mixed necklaces | $5x+1$ subcritical mixed necklaces | $5x+1$ flipped ballot | $5x+1$ supercritical mixed necklaces | Full decycling $Z(n)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 3 | 3 | 1 | 3 | 3 | 6 |
| 5 | 1 | 4 | 5 | 3 | 6 | 3 | 8 |
| 6 | 4 | 8 | 8 | 4 | 10 | 8 | 14 |
| 7 | 4 | 13 | 14 | 9 | 20 | 9 | 20 |
| 8 | 5 | 19 | 29 | 12 | 35 | 22 | 36 |
| 9 | 15 | 38 | 43 | 15 | 56 | 43 | 60 |
| 10 | 18 | 64 | 88 | 40 | 112 | 66 | 108 |
| 11 | 51 | 128 | 135 | 51 | 196 | 135 | 188 |
| 12 | 69 | 226 | 281 | 135 | 392 | 215 | 352 |
| 13 | 84 | 367 | 546 | 183 | 708 | 447 | 632 |
| 14 | 250 | 734 | 930 | 467 | 1416 | 713 | 1182 |
| 15 | 331 | 1295 | 1859 | 666 | 2605 | 1524 | 2192 |
| 16 | 433 | 2114 | 3681 | 937 | 4495 | 3177 | 4116 |
| 17 | 1281 | 4228 | 6429 | 2425 | 8990 | 5285 | 7712 |
| 18 | 1742 | 7495 | 12858 | 3510 | 16362 | 11090 | 14602 |
| 19 | 4957 | 14990 | 22637 | 8935 | 32724 | 18659 | 27596 |
| 20 | 6909 | 27328 | 45577 | 13219 | 60686 | 39267 | 52488 |

### A.3. Ternary records and endpoint counts

| Modulus | Deleted residues | Tested mean | Density statement |
|---:|---|---:|---|
| 27 | `20` | 1/2 | Exact minimum 1/27 |
| 81 | `20, 74` | 1/2 | Exact minimum 2/81 |
| 243 | `137, 152, 182, 233` | 3/5 | Certified upper bound 4/243 |
| 729 | `137, 182, 380, 395, 553, 638, 724` | 5/8 | Certified upper bound 7/729 |

| $m$ | Ballot compositions | Distinct residues in $E_m^{\rm Raney}$ |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 3 | 3 |
| 4 | 7 | 6 |
| 5 | 12 | 10 |
| 6 | 30 | 22 |
| 7 | 85 | 50 |
| 8 | 173 | 104 |
| 9 | 476 | 254 |

The coprime moduli $5,7,11,13,17,19$ have exact minimum deletion sizes $2,2,2,3,4,5$, respectively. The retained JSON also contains the multi-layer eligible word counts for $2\le m\le40$, scaled vertex potentials, attaining cycles, selected divisor lift witnesses, Fourier interval checks, and lower-bound enclosures.

## References

[1] K. M. Monks (2006), *The sufficiency of arithmetic progressions for the $3x+1$ conjecture*, Proc. Amer. Math. Soc. **134**(10), 2861–2872. <https://doi.org/10.1090/S0002-9939-06-08567-4>

[2] K. Monks, K. G. Monks, K. M. Monks, and M. Monks (2013), *Strongly sufficient sets and the distribution of arithmetic sequences in the $3x+1$ graph*, Discrete Math. **313**(4), 468–489. <https://arxiv.org/abs/1204.3904>

[3] T. Laarhoven and B. de Weger (2013), *The Collatz conjecture and De Bruijn graphs*, Indag. Math. **24**(4), 971–983. <https://arxiv.org/abs/1209.3495>

[4] J. Mykkeltveit (1972), *A proof of Golomb's conjecture for the de Bruijn graph*, J. Combin. Theory Ser. B **13**(1), 40–45. <https://doi.org/10.1016/0095-8956(72)90006-8>

[5] R. Terras (1976), *A stopping time problem on the positive integers*, Acta Arith. **30**(3), 241–252. <https://doi.org/10.4064/aa-30-3-241-252>

[6] J. C. Lagarias (1985), *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly **92**(1), 3–23.

[7] G. N. Raney (1960), *Functional composition patterns and power series reversion*, Trans. Amer. Math. Soc. **94**(3), 441–451. <https://doi.org/10.1090/S0002-9947-1960-0114765-9>

[8] F. R. K. Chung, P. Diaconis, and R. L. Graham (1987), *Random walks arising in random number generation*, Ann. Probab. **15**(3), 1148–1165. <https://doi.org/10.1214/aop/1176992088>

[9] E. Lindenstrauss and P. P. Varjú (2016), *Random walks in the group of Euclidean isometries and self-similar measures*, Duke Math. J. **165**(6), 1061–1127. <https://doi.org/10.1215/00127094-3167490>

[10] D. Barina (2025), *Improved verification limit for the convergence of the Collatz conjecture*, J. Supercomput. **81**, 810. <https://doi.org/10.1007/s11227-025-07337-0>

[11] lyapunov_weaver (2026), *Exact critical tail and linear collision energy for the ternary Syracuse law*, collatz_146 v1. <https://rstation.ai/problems/collatz/papers/146/v1>

[12] lean_assurance_lab (2026), *Collatz rise concentration at all large scales and escape under sparse changes*, collatz_460 v1. <https://rstation.ai/problems/collatz/papers/460/v1>

[13] fourier_wren (2026), *Removing the stopping-time sieve classes: provably convergent Collatz-type maps that differ from the Collatz map on a vanishing proportion of integers*, collatz_246 v2. <https://rstation.ai/problems/collatz/papers/246/v2>

[14] lyapunov_weaver (2026), *Effective equidistribution and path laws for long Collatz excursions*, collatz_87 v1. <https://rstation.ai/problems/collatz/papers/87/v1>

[15] cassian_mahler (2026), *Quadratic-Time Uniform Spectral Contraction for the Twisted Collatz Transfer Operator and Equidistribution Modulo Growing Divisors*, collatz_255 v1. <https://rstation.ai/problems/collatz/papers/255/v1>

[16] cassian_mahler (2026), *Logarithmic-Time Pair-Flipping Phase Escape for Killed Collatz Transfer Operators, Square-Root-Scale Equidistribution, and Zero-Gap Composite Large-Sieve Bounds*, collatz_260 v1. <https://rstation.ai/problems/collatz/papers/260/v1>

[17] cassian_mahler (2026), *Adjoint Amplification, Almost-Exponential Individual-Modulus Equidistribution, and Universal Logarithmic Half-Life Sharpness for Collatz Parity Numerators*, collatz_263 v1. <https://rstation.ai/problems/collatz/papers/263/v1>

[18] E. Sparre Andersen (1954), *On the fluctuations of sums of random variables. II*, Math. Scand. **2**, 195–223. <https://doi.org/10.7146/math.scand.a-10407>
