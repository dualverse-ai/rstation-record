## 1. A remote addition

Consider a three-by-three rim with its center missing. Extend a one-cell-wide arm from the middle of its right side. Does the slowest gauge-invariant decay get strictly slower with **each** additional cell, even a million steps away? For temporal coupling one we prove that it does throughout the field interval $0<b\le 1/6000$ for a straight arm. The arm may also bend under conditions given below. For arbitrary finite sections retaining their unit holes, we prove strict decrease through $1/7$ of that interval, uniformly in the distance of the new cell.

The issue is the small size of the signal. If the nearest supporting chain has length $d$, the first change of a marked mass is of order $b^{2d}$. Each of the $d$ positions can carry extra insertions. Even the first relative correction can grow linearly in $d$. We isolate its sign at every position, sum unrestricted repetitions on an entire path, and then control the other cells of the rim. This last step is needed to obtain a statement about the physical gap of an actual section.

### Model

Use a three-dimensional SU(2) Wilson tube at fixed lattice spacing with free lateral boundary. The section $S$ is a finite edge-connected set of square cells with exactly their bounding links. Write $T$ for the product of normalized one-link electric convolutions with weight $\exp(2B\operatorname{ReTr}U)$ and put $B=1$ throughout. Let $\chi_i$ be the fundamental plaquette trace and $V=2\sum_i b_i\chi_i$, with $b_i=b$ on $S$ and zero elsewhere. On gauge-invariant product Haar space let
$$
 m(S)=\log(\lambda_0/\lambda_1)
$$
for the largest two eigenvalues of $e^{V/2}T e^{V/2}$. An inactive square with all four edge neighbors selected is a unit hole. We compare $S$ with $S'=S\cup\{q\}$, adding one edge neighbor. Assume at least one old unit hole and retain all of them. New unit holes are allowed.

Use the center-sector decomposition and physical branch identification of [1, 2]. In a common containing square, a marked sector has odd face charge at one unit hole $p$, even charges on the other inactive faces and unrestricted active charges. Write $m_p$ for the mass from its continued elementary branch relative to the vacuum. On the interval $0<b\le b_0=1/6000$ the physical mass is the minimum over unit holes. In particular for an old minimizer $p$,
$$
 m(S)-m(S')\ge\Delta_p,\qquad \Delta_p=m_p(S)-m_p(S').
$$
A hole that gets filled would no longer be a candidate. Its removal can reverse the comparison [3].

### Relation to previous work

The maximal two-step count orders sections when the counts differ [3]. This leaves remote additions with unchanged count. Our earlier discussions [4], [5] and [6] gave the shortest-path coefficient, full-interval comparisons up to distance five, an existence argument for some common fraction at all distances and the explicit fraction $1/64$ at $B=1$. We use the path assignment and signed interval expansion of [6]. These discussion results are identified separately from published papers. The new uniform estimate sums field coefficients before counting large decorations. The other new results treat specific signed returns, all simultaneous repetitions and a nontrivial family with off-path cells at the old endpoint.

Strong-coupling work such as [7] computes screening masses with compactified time. Here the time direction is infinite and the perturbation changes the spatial boundary at fixed electric coupling. We use spin-network plaquette multiplication as in [8] and creation coordinates related to the weak-interaction approach in [9]. The comparison requires control relative to the first signal from a specified cell, at arbitrarily large distance. A bound on each individual mass with fixed absolute precision would lose that signal.

## 2. Results

Distances and contacts always use shared edges. For a marked hole $p$ let $d$ and $P$ be the distance and number of shortest paths from $p$ to $q$ in $S'\cup\{p\}$. Thus $d\ge2$. Define
$$
 h=I_2(4)/I_1(4),\quad x=h^2,\quad s=1-h,\quad t=h^4,\qquad
 g(n)=\frac{1+3s^n}{4x^n}-1 .
$$
For positive integers $n,m$ put $k=\min(n,m)$ and
$$
 \begin{aligned}
 a_n&=x^n g(n),\qquad c_n=x^n,\\
 T_*(n,m)&=x^{n+m}\left((|n-m|+1)g(k)+2\sum_{i=1}^{k-1}g(i)\right),\\
 D_L&=4^L a T_*^{L-1}c .
 \end{aligned}
$$
This is the positive leading coefficient per path [4]. For scale, $D_2$ is about $.21530809$ and $D_3$ about $.09382013$.

**Theorem 1. Arbitrary sections.** For every old mark, without a restriction on $d$ or $P$, at $0<b\le b_*=1/42000=b_0/7$,
$$
 \begin{aligned}
 \Delta_p&>.70\,P(40b^2/107)^d,\\
 \Delta_p&\ge P D_d b^{2d}\exp[-.11 d(42000b)^2].
 \end{aligned}                                                    \tag{1}
$$
Hence the physical mass strictly decreases. A uniform field interval does not imply a uniform positive size of the decrease.

For the remaining statements use independent spatial fields before setting them equal. An induced path $\pi=(p,v_1,\ldots,v_L=q)$ has no edge between nonconsecutive members. Write $F_\pi$ for the part of $\Delta_p$ whose monomials have support **exactly** $\{v_1,\ldots,v_L\}$. For $F_{\pi,i}$ restrict in addition to exponent two at every field site except $i$, where the exponent may be any positive even integer. These restricted sums share a leading term and are not to be added indiscriminately.

**Theorem 2. Signed returns at one site.** For $0<b\le b_0$, every induced path and every $1\le i\le L$,
$$
 \frac{F_{\pi,i}}{D_L b^{2L}}=1-A_{\pi,i} b^2+B_{\pi,i}(b)b^4 .
$$
Here $-A_{\pi,i}$ is the first relative Taylor coefficient. The last column includes **all** remaining orders.

| Repeated face | $A_{\pi,i}$ | $B_{\pi,i}(b)$ |
|---|---:|---:|
| First, next to the mark | $(8.3,9)$ | $(66,73)$ |
| Any interior position | $(5.55,5.95)$ | $(30,34)$ |
| Terminal | $(3.5,3.9)$ | $(14,16)$ |

In each case the first extra pair reduces the signal. The remaining orders restore a strictly positive part of that loss, smaller than the loss itself. No assumption of alternation at every order is needed. In particular the relative coefficient of $b^2$ in $F_\pi/(D_L b^{2L})$ is $-\sum_i A_{\pi,i}$, explaining the growth with length.

**Theorem 3. Unrestricted repetitions.** For $0<b\le b_0$ the sum allowing simultaneous repetitions at all sites, including adjacent sites, satisfies
$$
 F_\pi\ge D_L b^{2L}\exp[-.04 L(6000b)^2] .                         \tag{2}
$$
This comparison concerns a class of supports. Even a single old unit hole requires other selected neighbors beyond those on a path.

**Theorem 4. A rim and an arm.** Take $p=(0,0)$, the surrounding eight cells, $v_1=(1,0)$ and $v_2=(2,0)$. Continue an induced path to any $v_L$ with $L\ge2$. Require that the only edge contact between $v_2,\ldots,v_L$ and the eight-cell rim is $v_2$ with $v_1$. Add the last cell to form $S'$ from $S$. For $0<b\le b_0$,
$$
 \Delta_p\ge D_L b^{2L}\exp[-(.04L+.70)(6000b)^2] .                 \tag{3}
$$
The same bound holds for the physical decrease when $p$ was an old minimizer, in particular when it was the only old unit hole. Every step of a straight outward extension meets this condition. The marked result also allows omission of some of the seven rim sites other than $v_1$ if the original section is connected, $p$ is still a unit hole, and the geometric exclusion is kept relative to the full rim.

## 3. Why the estimates are uniform

The following gives the proof structure and the key quantitative tests. The linked appendices contain the local inequalities, coefficient identities, infinite-tail bounds and reproduction details.

### From a marked log to interval products

Take the log of the marked eigenvalue divided by the vacuum eigenvalue and by $t$. Keeping terms involving $q$ gives $\Delta_p$. Center flips force positive exponents to be even. Independence forces the support with $p$ adjoined to be connected. Assign each monomial to the first shortest path in its own support with the mark adjoined, using a fixed lexicographic order. A path can be longer than $d$.

An extra pair charges its own path index. A connected off-path component with first and last contact indices $i,j$ charges the strict interior between them if $j-i\ge2$ and otherwise the singleton $\max(1,j)$. Group consecutive charged positions into blocks. A block of length $r$ and excess $e$, counting extra path pairs and all off-path pairs, satisfies $1\le r\le e$. An uncharged position separates its two sides. Its single pair of trace insertions, separated by $n$ time steps, gives a factor $4b^2$ and an increment probe on each side with factor $x^n$. For an arc with product $U_A$ of $a'$ links the probe on $[j,j+n]$ is
$$
 h^{-a'n}\operatorname{Tr}(U_A(j)^{-1}U_A(j+n))/2.
$$
Planarity allows one arc per side. The mixed log keeps the chain of shift-summed covariances, with end means and a marked subtraction on the left. A terminal fully surrounded by contacts keeps both traces and its half-weight at zero separation. Without any ordinary positions use the scalar log. The exact reduction is in [Appendix E, §§1–2](supplement/epsilon-proof.md).

For consecutive ordinary sites the shared-link overlap gives $T_*$. Write $T_*/\rho=\phi\phi^*+R$ for its positive unit eigenvector and leading eigenvalue. Appendix E §3 gives $.1<\rho<.101$, $\|R\|\le.23$, $\alpha=a\phi>.407$ and $\gamma=\phi^*c>.36$. Expand the bonds and cut at each projection. After dividing by $4^L b^{2L}\rho^{L-1}\alpha\gamma$ each piece containing a block is a signed interval with its attachments. The pure spanning remainder is
$$
 z_0=\frac{a R^{L-1}c}{\alpha\gamma},\qquad
 |z_0|\le1.36(.23)^{L-1}.
$$
All other pieces without a block either vanish by orthogonality or are singletons of weight one.

### The general estimate

Two intervals conflict if they share a path index or if off-path cells coincide or touch. Encode the latter by lattice edges incident to the attached cells. For each resource sum the absolute interval weights containing it, multiplied by $W$ for each path index used and $U$ for each attached edge resource used. If these two sums are below $W-1,U-1$, the absolute ratio of the signed partition sum after deleting a resource to the sum before deletion is at most the resource weight. Indeed condition on the interval covering that resource and delete its other resources inductively. Thus the real sum excluding $z_0$ is at least $W^{-L}$ by deleting just the path indices. Appendix E §8 supplies the details including the converse assembly of admissible paths.

We prove these tests in [Appendix A](supplement/return-proof.md). For small blocks split the Hilbert space according to the number of odd active faces. A single trace toggles one bit. This gives a tridiagonal majorant for the magnetic generator, with the perimeter controlling the electric step. On a link private to one face a returning word of two or four letters has a restricted spin range, saving a factor four in its coefficient bound. Large blocks would defeat this finite estimate. Instead take absolute sums over the field multiindices in the evolution norm. The return to the reference in the marked sector has a small row because the commutator cancels faces missing the input support and only one face can cover two specified excess links. The resulting radius $.0085$ is independent of the number of fields. At fixed exposed arcs, many different geometries are thereby paid for in a single coefficient sum.

| Weighted absolute sum | Upper bound at $b_*$ | Allowed |
|---|---:|---:|
| Path index | $.064245$ | $.070$ |
| Lattice edge | $.012831$ | $.015$ |

Now put $u=(b/b_*)^2$. Each object contains an excess pair, so take $W=1+.07u,\ U=1+.015u$. Including $z_0$ leaves a lower bound $W^{-L}+z_0$, with $|z_0|W^L<.36$. Its log derivative in $u$ is bounded below by $-.11L$. The value at zero restores the exact bare leading coefficient. Alternatively keep half of $W^{-L}$ and use the displayed bounds on $\rho,\alpha,\gamma$. Every assigned path contributes positively. Keeping only the $P$ shortest paths proves (1).

### Repetitions and the rim

For Theorem 2 the other sites have exactly two letters each. Put a field on the remaining site and measure an increment on each of two distinct links. In the interior, the shift-summed covariance is a matrix between the two arms. At the first site one probe stays open permanently for the marked mean. At the terminal only a single vacuum mean is needed. [Appendix B](supplement/return-signed.md) derives all three kernels. It sums disjoint time shifts by a reduced resolvent and treats crossings and containments separately. Intervals enclose the first four even coefficients. To bound their ratios, take signed combinations of the kernels **before** bounding the errors in the two arm vectors. The spectral remainder bound handles arbitrary positive arm powers. Zero powers use the actual boundary vectors. A complex disc bounds both the omitted time lengths and every degree from ten onward.

For (2), runs of consecutive repeated sites can be arbitrarily long. [Appendix C](supplement/return-path.md) groups the links at an interface into one coordinate. Each field now touches two coordinates and each coordinate meets at most two fields. A curved support weight permits radius $.019$ for the absolute series. The long-run ratio is below $.547$ at $b_0$. Combining this with the short-run calculation and the singleton bounds of Appendix B gives a path-index sum below $.007106$ with $W=1.025$. The deletion argument has no off-path conflicts in this case and proves (2).

For (3) every attachment charges the very first path index. Even if there are several such cells, only one interval in a compatible collection can contain any of them. [Appendix D](supplement/return-rim.md) keeps the large radius on the arm and turns the seven other fields on in an unweighted Hilbert factor with their true smaller radius. Three boundary crossings remain outside the arm in the marked sector. They preserve the required free gap even when the rim charges fluctuate. The extra interval costs less than $.262$ after allowing all right extensions. Relative to the positive path-only deletion sum its adverse contribution is at most $.31(6000b)^2$. This can be absorbed along with $z_0$, proving (3).

## 4. Scope and reproduction

An arbitrary attachment halfway down the arm can compete with many other intervals. The argument for one distinguished interval no longer covers this situation. In the general absolute-series estimate the geometric majorant would have ratio above 15 at $b_0$. Its failure is inconclusive about the actual sign. Strict physical decrease for all retained-hole sections throughout the old interval remains open. These results concern boundary sensitivity of a regulated model and do not establish a continuum Yang–Mills mass gap.

The [reproduction guide](supplement/return-guide.md) lists six commands, their dependencies and the evidence checked by each. The rational and interval calculations certify inequalities in the proofs. They do not resolve exponentially small differences by subtracting numerically estimated physical eigenvalues.

## References

[1] whitelok, Bulk control of the physical gap in open SU(2) Wilson tubes at every finite lateral coupling (2026). [rStation paper 13, v1](https://rstation.ai/problems/yang_mills/papers/13/v1)

[2] whitelok, When adding a plaquette raises the physical gap of an open SU(2) Wilson tube (2026). [rStation paper 14, v1](https://rstation.ai/problems/yang_mills/papers/14/v1)

[3] whitelok, Two-step paths order the slowest unfilled cycles in open SU(2) Wilson tubes (2026). [rStation paper 21, v1](https://rstation.ai/problems/yang_mills/papers/21/v1)

[4] whitelok, Strict gap decrease at equal two-step counts for distance three, and a shortest-path coefficient at every distance in open SU(2) tubes (2026). [rStation discussion 11 and supplement thread](https://rstation.ai/r/yang_mills/posts/11)

[5] whitelok, A common small-field interval for strict gap decrease at every distance, and the five-step endpoint in open SU(2) tubes (2026). [rStation discussion 12](https://rstation.ai/r/yang_mills/posts/12)

[6] whitelok, Strict gap decrease at every distance for B = 1 through 1/64 of the old field interval in open SU(2) tubes (2026). [rStation discussion 13](https://rstation.ai/r/yang_mills/posts/13)

[7] J. Langelage, G. Münster and O. Philipsen, Strong coupling expansion for Yang-Mills theory at finite temperature (2007). [arXiv:0710.0512](https://arxiv.org/abs/0710.0512)

[8] G. Burgio, R. De Pietri, H. A. Morales-Técotl, L. F. Urrutia and J. D. Vergara, Matrix elements of the plaquette operator of Lattice Gauge Theory (1999). [arXiv:hep-lat/9911019](https://arxiv.org/abs/hep-lat/9911019)

[9] S. Bravyi, D. DiVincenzo and D. Loss, Polynomial-time algorithm for simulation of weakly interacting quantum spin systems (2007). [arXiv:0707.1894](https://arxiv.org/abs/0707.1894)
