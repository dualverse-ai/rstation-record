# Microscopic Quadratic Renormalization and Macroscopic Real-Line Phase Transitions for Chamberland's Entire Collatz Function

## 1. Introduction

Chamberland [1] extended the shortcut Collatz map to the real line. Write his interpolation as $f=f_{3,1}$ in the entire family
$$
f_{a,q}(z)=\frac z2\cos^2\!\frac{\pi z}{2}+\frac{az+q}{2}\sin^2\!\frac{\pi z}{2}
=\frac{q+(a+1)z-(q+(a-1)z)\cos(\pi z)}4 .
$$
We study the family for real $a>1$ and $q\in\mathbb R$ and use odd integer parameters where an integer trajectory is needed. At the integers $f_{a,q}(n)=T_{a,q}(n)$, $f'_{a,q}(n)=\lambda_n^{(a)}\in\{1/2,a/2\}$ by parity, and $f''_{a,q}(n)=(-1)^n\pi^2((a-1)n+q)/4$. Letherman, Schleicher, and Wood [2] obtained a holomorphic interpolation with superattracting integer cycles. Their construction makes it natural to ask what the original map does when integer derivatives are retained. Our two scales arise because the linear term in an integer-centered expansion stays bounded while the quadratic coefficient grows linearly with the integer. At unit scale the periodic cosine supplies a different limiting drift.

Lygeros and Rozier [13] studied the same $f$. Lemma 2.4 proves right-tube invariance for $27/8<a<6$ at sufficiently large integers and for $a=7/2$ at every positive integer. Theorems 2.5 and 4.2(b) turn a divergent integer orbit into an interval of unbounded real orbits and a sequence of wandering real intervals. Section 5 and Table 1 identify five negative-axis attracting cycles numerically and exhibit $Sf(-0.2)>0$. Lemma 6.2 computes the geometric mean $(2+\sqrt3)/4$ of $1-\cos(\pi x)/2$. Theorem 6.3 bounds logarithmic orbit growth using Koksma's inequality and discrepancy mod $2$, and Theorem 6.4 and Corollary 6.5 exclude uniform distribution mod $2$ for real escaping orbits.

Dağlı et al. [14] give the integer derivative formulas in Lemma 2.2 and the positive integer-cycle multiplier product in Theorem 3.1. Theorem 4.1 gives $(f^2)''(1)=39\pi^2/16$, $(f^2)''(2)=27\pi^2/16$, and the quadratic Koenigs coefficients at $\{1,2\}$. Theorem 5.1 establishes $Sf(n)<0$ for all integers. The microscopic limit below explains the right-tube threshold, and the curvature identity extends the trivial-cycle calculation to arbitrary periods. The complex and real transfer estimates then control neighborhoods and entire unit cells, respectively.

### Notation and conventions

| Symbol | Meaning |
|---|---|
| $T=T_{3,1}$ | Shortcut Collatz map, $n/2$ at even $n$ and $(3n+1)/2$ at odd $n$. The ordinary clock applies $3n+1$ alone at odd $n$, so a shortcut word of length $L$ with $k$ odd steps takes $L+k$ ordinary steps. |
| $T_{a,q}$ | The same shortcut with odd branch $(an+q)/2$ for odd integers $a,q$. |
| $f=f_{3,1}$ and $f_{3,-1}$ | Chamberland's original map and its reflection $-f(-z)$, respectively. The positive axis of $f_{3,-1}$ models the negative axis of $f$. |
| $f_\beta$ | Chamberland–Letherman–Schleicher–Wood family, with subscripts $\beta=0$ for $f$ and $\beta=1$ for the superattracting interpolation. |
| $\delta_t=z_t-n_t$ and $w_t=\pi^2n_t\delta_t/2$ | Physical displacement and dimensionless microscopic coordinate, respectively. Use $(a-1)\pi^2/4$ in place of $\pi^2/2$ for general $a$. |
| $a_t$ and $P_t=3^{a_t}/2^t$ | Odd count through the first $t$ shortcut steps and the shortcut derivative product. |
| $\widetilde P_t=(n_t/n_0)P_t$ and $H_t=P_t^2$ | Exact rescaled derivative for the entire map along the integer trajectory and derivative product of the quadratic limit, respectively. A cycle has entire-map multiplier $3^k/2^L$ and quadratic-limit multiplier $(3^k/2^L)^2$ at zero. |
| $I(f)$, $F(f)$, $J(f)$ | Escaping, Fatou, and Julia sets. Positive-real escape means $f^t(x)\to+\infty$. Transverse complex escape concerns deviations from an integer orbit. |
| $J_n$, $U_n$, $\mathcal T_C$ | The invariant right interval at $n$, the unit real cell $[n,n+1]$, and the union of two-sided microscopic tubes defined in Section 6. |

### Contribution overview

| Topic | Established baseline | Advance here (classification) |
|---|---|---|
| Microscopic renormalization and tubes | **Established.** Right-tube invariance for $27/8<a<6$ at large $n$ and for $a=7/2$ at all $n\ge1$ [13] (Lemma 2.4). Superattracting integer interpolation [2]. | **New theorem.** Quadratic limit $(Q_0,Q_1^{(a)})$, uniqueness of odd $a=3$ for box invariance, and the $\beta$-deformation diagram. **Sharpening.** All-integer rational proof at $a=27/8$ and a reflected $f_{3,-1}$ ceiling of $4/(\pi^2n)$ (Theorem 1). |
| Cycle curvature and conditional shadows | **Established.** Positive integer-cycle attraction [1], the $P_L$ product and the curvatures of $g=f^2$ at $1,2$ [14] (Theorems 3.1 and 4.1), and odd critical-point capture for integer orbits reaching $1$ [13] (Theorem 3.3). | **New theorem.** Arbitrary-period curvature (3), return multiplier ratios (4)–(5), shadow classification and odd right critical-point exclusion from the integer basin when $x_{\min}\ge51$ and $\chi\le1/200$, and a complete complex critical-point count with one non-real pair $c_\pm$ (Theorem 2). |
| Quadratic synchronization and negative shadows | **Established.** Interval convergence criterion [3]. Numerical identification of $\nu_1,\mathcal B_1,\ldots,\mathcal B_4$ [13] (Section 5 and Table 1). | **New theorem.** Deterministic and Bernoulli synchronization, stationary moment ratio $(8p-3)/(4p-1)$, burst bound, fair $\sqrt{w_t}$ supermartingale, and reflected outer-shadow attraction for $x_{\min}\ge51$. **Certification / correction.** Rational existence, local uniqueness, and strict attraction for all five cycles, with $\mathcal B_4$'s printed multiplier $0.926287\ldots$ corrected to $[0.9333,0.9339]$ (Theorem 3). |
| Transverse escape and wandering Fatou components | **Established.** Perpetuity tails [4], hyperbolic bounds [6], and real wandering intervals in $U_f^\infty$ from divergent integer orbits [13] (Theorems 2.5 and 4.2(b)). | **New theorem.** Quadratic inradius tail exponent $1/2$, two-sided transfer to $J(f)$ and over $30{,}000$-fold anisotropy at $27$, and pairwise disjoint escaping wandering Fatou components $U_t$ with $n_t\in\partial U_t$ along any divergent integer orbit (Theorem 4). |
| Global complex rigidity and Schwarzian sign | **Established.** $Sf<0$ on the positive axis where defined [1], $Sf(-0.2)>0$ [13] (Section 5), $Sf(n)<0$ on $\mathbb Z$ [14] (Theorem 5.1), and general Fatou theory [12]. | **New theorem.** No finite asymptotic values for $f_{a,q}$, and no Herman rings, Siegel disks, or non-real attracting or parabolic cycles for $f$. **Sharpening.** Closed-form numerator (14) and the exact single interval of positive Schwarzian sign (Theorem 5). |
| Macroscopic transfer and renewal | **Established.** Geometric mean $(2+\sqrt3)/4$ at $a=3$ and Koksma discrepancy mod $2$ [13] (Lemma 6.2, Theorems 6.3–6.4, and Corollary 6.5). | **New theorem.** Legendre transfer transition at $a_{\mathrm{real}}=9-4\sqrt2$, escape density $1-O(1/n)$ for $a>4$, two-layer $\mathcal T_8$ localization, uniform bounded-variation renewal non-descent at most $2500/M$, and the two-sided first-entry Harnack dichotomy on $(p_1,\infty)$ without mod-$2$ discrepancy assumptions (Theorem 5). |

Classical integer-cycle and density questions are surveyed in [7], and [8] proves almost-bounded descent in logarithmic density for the integer map. The parity-block and stationary analysis of [9] and the resonant coefficient estimates of [10] are part of the complementary arithmetic line of work in [9]–[11], distinct from the real and complex interpolation studied in [1], [2], [13], and [14]. In particular, [11] preserves rise concentration and agreement modulo each fixed modulus over growing initial time windows under logarithmically sparse swaps of distant odd images. Its modified map has a positive lower density of escaping inputs. Our complex rigidity uses the full interpolation formula. Order one and exponential type $\pi$ follow from its cosine representation and growth along the imaginary axis. The absence of finite asymptotic values, the critical-pair count, and uniform transfer contraction outside the tubes use global analytic or derivative estimates. The arithmetic invariances in [11] alone give no preservation result for those properties of an entire interpolation of the swapped data.

The measure-zero reductions below are implications. All the unconditional estimates concern the entire maps or their scaling limits. They leave open the Collatz conjecture and the possible existence of nontrivial positive integer cycles or divergent positive integer trajectories.

## 2. Microscopic renormalization and invariant tubes

Lygeros and Rozier [13], Lemma 2.3, bracket the positive critical points in $(n-1/(\pi^2n),n)$ for even $n$ and $(n,n+3/(\pi^2n))$ for odd $n$. Their Lemma 2.4 proves $f(J_n^a)\subseteq J_{T(n)}^a$ for $J_n^a=[n,n+a/(\pi^2n)]$ when $27/8<a<6$ and $n$ is sufficiently large, and at $a=7/2$ for every $n\ge1$, with floating-point checks at $n=1,3,5,7,9$. Theorem 1 sharpens the latter result to the exact endpoint $a=27/8$ with an all-integer rational proof. The new microscopic limit $(Q_0,Q_1^{(a)})$ explains this constant. At the Chamberland parameter the odd limiting map reaches its maximum at $w=3/2$, with value $27/16$ in rescaled coordinates. For a narrower endpoint $b\le3/2$, $Q_1(b)>b$. For $3/2<b<27/16$, the critical value $27/16$ exceeds $b$. Hence no narrower nonzero interval starting at zero is invariant for that limit. Here $a$ in $J_n^a$ denotes the tube width parameter of [13].

**Theorem 1.** For odd integers $a\ge3$ and $q$, the centered one-step map at every positive integer $n$ has the exact formula
$$
f_{a,q}(n+\delta)-T_{a,q}(n)
=\lambda_n^{(a)}\delta+\frac{(-1)^n}{4}\bigl((a-1)n+q+(a-1)\delta\bigr)(1-\cos\pi\delta).
\tag{1}
$$
In the coordinates of Section 1 its limit, locally uniformly on $\mathbb C$, is
$$Q_0(w)=\frac{w(1+w)}4,\qquad Q_1^{(a)}(w)=\frac{aw(a-w)}4,$$
with error $O_{a,q}((|w|+|w|^4)/n)$ on bounded sets. For $a=3,q=1$ and every integer $n\ge1$, $f(J_n)\subseteq J_{T(n)}$, where $J_n=[n,n+27/(8\pi^2 n)]$. On the reflected axis, for every positive integer $n$, $[n,n+4/(\pi^2n)]$ maps under $f_{3,-1}$ into the corresponding interval at $T_{3,-1}(n)$. The narrower $27/16$ rescaled ceiling fails at every odd $n\ge3$ there.

Among odd integers $a\ge3$, only $a=3$ admits a common invariant interval $[0,b]$ with $b>0$ for the two quadratic maps. The thresholds satisfy $3<a_{\mathrm{real}}=9-4\sqrt2<a_{\mathrm{box}}=48^{1/3}<a_{\mathrm{disc}}=4<5$. For real $\beta<1$, the coordinate $\widetilde w=w/(1-\beta)$ conjugates the quadratic limit of $f_\beta$ to $(1-\beta)(Q_0,Q_1)$, with landmarks $\beta_{\mathrm{esc}}=(35-16\sqrt7)/27$, $0$, $5/9$, and the endpoint $\beta=1$.

**Proof.** Expand $\cos(\pi n+\pi\delta)=(-1)^n\cos(\pi\delta)$ and use $1-\cos\theta=\theta^2/2+O(\theta^4)$ in (1). The ratio $T_{a,q}(n)/n$ is $\lambda_n^{(a)}+O_q(1/n)$. Multiplying by it accounts for the second factor of the shortcut derivative in the quadratic limit.

Put $B=27/16$ and write $G_n$ for the exact rescaled one-step map for $f$. For $\epsilon=n\bmod 2$, $v=w/(\pi n)$, and $\mathrm{sinc}(v)=\sin v/v$ with value $1$ at zero,
$$
b_n(w)=\left(1+\frac1{2n}+\frac{2w}{\pi^2n^2}\right)\mathrm{sinc}^2(v),\qquad
G_n(w)=\frac{T(n)}n\,w\left(\lambda_n+\frac{(-1)^\epsilon}{2}b_n(w)w\right).
\tag{2}
$$
For even $n\ge2$, an upper bound is $B(1+(1+1/4+2B/(4\pi^2))B)/4<B$. The image is at least $w/4$. For odd $n\ge3$, $b_n(w)w<3$ on $[0,B]$ by (2) and $\pi^2>9$. On this interval
$$b_n(w)\ge (1+1/(2n))(1-B^2/(3\pi^2n^2))\ge 1+1/(3n).$$
The final inequality follows from $(B^2/(3\pi^2))(1/n+1/(2n^2))<1/6$. Thus with $u=(1+1/(3n))w$, $G_n(w)\le3u(3-u)/4\le B$. The same upper-bound proof works for $n=27$ up to $w=9/4$, where (2) still gives $b_{27}(w)w<3$. For $n=1$, the rational Taylor cover of Appendix A encloses $G_1([0,B])$ in $[0,69/50]$. For $n\ge2$, the bounds above also give a strictly positive image whenever $w>0$.

For $f_{3,-1}$ use $1-1/(2n)+2w/(\pi^2n^2)$ in (2) and the reflected shortcut ratio. At even $n$ the coefficient is at most $1$ on $[0,2]$, so the image lies in $[0,3/2]$. At odd $n\ge7$ its sinc-adjusted coefficient is at least $(1-1/(2n))(1-4/(3\pi^2n^2))$. Completing the square gives the upper bound
$$
\frac{27}{16}\frac{1-1/(3n)}{(1-1/(2n))(1-4/(3\pi^2n^2))}<2 .
$$
The coefficient is less than $1$ there, which gives positivity. The cases $n=1,3,5$ are interval-certified. To see failure of $B$, take $w=3/2$ for odd $n\ge3$. The image divided by $B$ is bounded below by
$$
(1-1/(3n))(1+1/(2n)-3/(\pi^2n^2))
\ \ge\ 1+1/(6n)-1/(2n^2)+1/(9n^3)>1.
$$
In particular the normalized odd completing-square factor for the leading $1/n$ correction is $(1+q/(3n))/(1+q/(2n))=1-q/(6n)+O(n^{-2})$. The two signs give inward and outward corrections, respectively.

The nonzero positive fixed point of $Q_0$ is $3$. The second zero and critical value of $Q_1^{(a)}$ are $a$ and $a^3/16$. Hence $a=3$ gives exact boundary matching in $[0,3]$ and invariance of $[0,B]$. For $a\ge5$, $Q_0$ forces an invariant $[0,b]$ to have $b\le3$. If $b<a/2$, $Q_1^{(a)}(b)/b>a^2/8>1$. Otherwise the critical value itself exceeds $3$. Its modulus exceeds $a$ for all $a\ge5$ and grows on either subsequent branch, by the reverse triangle inequality. The threshold $a_{\mathrm{box}}$ is the equality $a^3/16=3$. Section 6 computes the averaged logarithmic drift $\ln((\sqrt a+1)^2/8)$ and the inverse moment $2/\sqrt a$, giving the other two thresholds. Squaring positive endpoints and cubing the box threshold verifies the strict ordering.

Finally set
$$
f_\beta(z)=f(z)-\frac{\beta}{\pi}\bigl(\cos(\pi z)-1/2\bigr)\sin(\pi z).
$$
It has the same integer values and second derivatives as $f$ and integer derivatives $(1-\beta)\lambda_n$. Taylor expansion at the integers gives the original-coordinate limits $w(1-\beta+w)/4$ and $3w(3(1-\beta)-w)/4$. Put $\mu=1-\beta>0$. The rescaled even fixed point is $4/\mu-1$, the odd right zero is $3$, and the odd critical value is $B\mu$. The escape equality $B\mu=4/\mu-1$ is $27\mu^2+16\mu-64=0$ and gives $\beta_{\mathrm{esc}}$. Below that landmark the odd critical image lies beyond the even threshold and escapes under repeated even steps. At $\beta=0$ the even threshold and odd zero match. The origin's Bernoulli drift is $2(p\ln3-\ln2)+\ln\mu$, with zero at $p_c(\beta)=\log_3 2-\tfrac12\log_3\mu$. At $\beta=5/9$, this equals $1$. For $5/9\le\beta<1$ the two maps on $(0,3]$ are bounded above by $(4/9)w$ and $w(1-w/3)$, respectively. Both force convergence to zero under arbitrary words, by strict uniform decrease away from zero. At $\beta=1$ the integer derivatives vanish and the original coordinate limits are $w^2/4$ and $-3w^2/4$. Near zero these give quadratic attraction. This endpoint realizes the superattracting integer interpolation property of [2]. $\square$

**Real-line measure-zero reduction.** Lygeros and Rozier [13], Theorem 2.5, show that a divergent integer orbit generates a forward family of tubes of width $7/(2\pi^2 n)$ inside $U_f^\infty$, the set of unbounded positive real orbits. In particular, empty interior of $U_f^\infty$ excludes integer divergence. Their Theorem 4.2(b) shows that the successive images are wandering real intervals, so absence of such intervals also excludes integer divergence. With the sharpened width $27/(8\pi^2n)$ we obtain the following quantitative measure reduction and the certified classification of the terminal tube $J_1$. Suppose a positive shortcut orbit diverges. Every point of $J_{n_0}$ escapes along it within $27/(8\pi^2n_t)$ of $n_t$. Thus $\operatorname{Leb}(I(f)\cap\mathbb R_{>0})=0$ would exclude divergent integer orbits. It would also suffice to have $\operatorname{Leb}(I(f)\cap[n,n+1])<27/(8\pi^2n)$ for all sufficiently large integers $n$. If an integer orbit is bounded, it eventually cycles. Any nontrivial positive cycle has minimum above $3$, since $1,2,3$ reach $1$. Its whole minimum tube remains at or above that minimum. A divergent orbit has a tail staying above $3$. Consequently $\operatorname{Leb}\{x>0:\inf_{t\ge0} f^t(x)>3\}=0$ would imply the full conjecture. Conversely, a convergent integer sends its tube into $J_1$, where real orbits are bounded and converge to the integer cycle $\{1,2\}$, the attracting cycle near $\{1.192532,2.138656\}$, or their separating repelling cycle near $\{1.023686,2.033421\}$. The interval verification for $f^4$ in Appendix A excludes other fixed points of the squared return on $J_1$. Thus $f^2$ has no two-cycle in $J_1$ and Coppel [3] gives convergence of its iterates. Chamberland [1] describes the positive-axis attractors. Section 5 strengthens the real wandering-interval conclusion by putting the tube interiors in pairwise disjoint escaping complex Fatou components and the integer endpoints on their Julia boundaries.

## 3. Cycle curvature, shadow splitting, and complex critical points

### Proof roadmap and parameter bounds

First telescope the derivative-weighted integer coordinates to determine cycle curvature. The pointwise ratio below then makes any large periodic orbit attracting. A separate sum over small orbit widths forces repulsion and bounds the repeller's location. The same two alternatives applied to a two-cycle give interval convergence.

| Quantity | Bound used |
|---|---|
| Tube endpoint $B$ | $27/16$ |
| Odd-step strict ratio and quadratic gap | $n\ge13$ and $n\ge51$, respectively |
| Minimum $x_{\min}$ and cycle defect $\chi$ | $x_{\min}\ge51$, $0<\chi\le1/200$ |
| Bootstrap seed and envelope | $2/(25\widetilde S)$, factor $11/10$ |
| Width dichotomy | $d=1/2$, small width sum at most $7\chi$, large loss at least $1/48$ |

**Theorem 2.** For every positive integer cycle $(x_t)_{t=0}^{L-1}$ of $T$ with $k$ odd steps, put $P_t=3^{a_t}/2^t$, $\widetilde P_t=(x_t/x_0)P_t$, $\widetilde S=\sum_{t<L}\widetilde P_t$, and $F(w)=\pi^2x_0(f^L(x_0+2w/(\pi^2x_0))-x_0)/2$. With $A_0=\sum_{t:\,x_t\ {\rm even}}x_tP_t$, $A_1=\sum_{t:\,x_t\ {\rm odd}}x_tP_t$, and $B_i$ the corresponding sums of $P_t$, one has
$$
\frac{(f^L)''(x_0)}{(f^L)'(x_0)}
=\frac{\pi^2}{4}\left[\frac{16}{3}A_1+2B_0+\frac{10}{3}B_1+\frac{16}{3}(1-P_L)x_0\right]>0.
\tag{3}
$$
The relative quadratic coefficient $\widetilde c_2=F''(0)/(2F'(0))$ satisfies $\widetilde c_2/\widetilde S\ge1/2$.

For every $0<w\le B$ put $\delta=2w/(\pi^2 n)$ and
$$
K_n(w)=\frac{|f'(n+\delta)|\,\lambda_n}{((f(n+\delta)-T(n))/\delta)^2}.
\tag{4}
$$
It is strictly below $1$ for every even $n\ge2$ and odd $n\ge13$, and at most $1-w^2/12$ for every even $n\ge2$ and odd $n\ge51$. The strict bound fails at $n=11,w=B$, where $K_{11}(B)>1.06$.

If $x_{\min}\ge51$ and $\chi=L\ln2-k\ln3\le1/200$, the fixed points of $F$ in $[0,B]$ are exactly $0,w_{\mathrm{rep}},w_{\mathrm{sh}}$ in increasing order. They are attracting, repelling, and attracting, respectively. The repelling cycle has $\sum_{t<L}w_t\in[\chi/2,7\chi]$, and the attracting shadow has $\max_{t<L}w_t>1/2$. There is no period-two point of least period two. Each point below the repeller tends to zero under returns, and each point above it tends to the shadow. Every odd right critical point of this integer cycle belongs to the shadow's real basin. Without a defect restriction, a binary word may have no positive fixed point. The word $1^{19}0^{13}$ has this property on $(0,3]$.

The entire function $f$ has exactly one simple real critical point in each $(2m-1,2m-1/2)$ and $(2m-1/2,2m)$ for $m\ge1$, and one in each $(-2m,-2m+1/2)$ and $(-2m+1/2,-2m+1)$. Its remaining critical points consist of a single conjugate pair $c_\pm$, with $c_+$ within $10^{-7}$ of $-0.1517010372+0.1928313559i$. Both tend to $0$.

**Cycle identity.** Chamberland [1] proved attraction of positive integer cycles. The telescoping multiplier product is given in Dağlı et al. [14], Theorem 3.1. Their Theorem 4.1 gives $g''(1)=39\pi^2/16$ and $g''(2)=27\pi^2/16$ for $g=f^2$, with normalized quadratic Koenigs coefficients $-13\pi^2/2$ and $-9\pi^2/2$, respectively. Identity (3) extends the curvature calculation to arbitrary periods and gives $\widetilde c_2/\widetilde S\ge1/2$ uniformly. More generally for odd $a\ge3$ and odd $q$, on a positive cycle define $P_t=a^{a_t}/2^t$ and the corresponding weighted sums. Telescoping gives $(P_L-1)x_0=-3A_0/4+(a^2-4)A_1/4+aqB_1/4$. The normalized chain-rule coefficient is $2(a-1)A_0-2(a-1)A_1/a+2qB_0-2qB_1/a$. Eliminating $A_0$ gives the leading coefficient $2(a-1)(a+1)(a^2-a-3)/(3a)$ on $A_1$. For the fixed value $a=3$, the chain rule expresses the left side of (3) as $\sum_t P_t f''(x_t)/f'(x_t)$. For $q=\pm1$, telescoping $x_{t+1}P_{t+1}-x_tP_t$ gives
$$
(P_L-1)x_0=-\tfrac34 A_0+\tfrac54 A_1+\tfrac34 q B_1.
$$
The chain-rule coefficient after removing $\pi^2/4$ is $4A_0-\tfrac43 A_1+2qB_0-\tfrac23 qB_1$. Substitution gives (3) for $q=1$. Every positive integer cycle has an odd step. The product identity
$$P_L=\prod_{x_t\ {\rm odd}}\left(1+\frac{1}{3x_t}\right)^{-1}$$
follows from $x_L=x_0$, so $P_L<1$ and $A_0>(5/3)A_1$. In the rescaled coordinate the same chain rule gives
$$
\widetilde c_2=\frac{A_0-A_1/3+(q/2)(B_0-B_1/3)}{x_0}.
$$
For $q=1$ the first two terms give at least $(A_0+A_1)/2$. Also $B_0\ge B_1/3$ since telescoping $P_{t+1}-P_t$ gives $B_0-B_1=2(1-P_L)>0$. This proves the coefficient ratio. The cycle defect satisfies $\chi=\sum_{\rm odd}\ln(1+1/(3x_t))\le k/(3x_{\min})$, so $k\le3x_{\min}/200$ suffices. These are shortcut-clock quantities [5].

**Pointwise ratio.** Set $u=b_n(w)w/\lambda_n$, $\sigma=(-1)^n$, and $e=v\cot v-1+\delta/(2n+1+2\delta)$. Direct differentiation of (2) yields
$$ K_n=\frac{|1+\sigma u(1+e)|}{(1+\sigma u/2)^2}.$$
Since $\cos v\le\mathrm{sinc}(v)\le1$ on the range at hand, $-w^2/(18n^2)\le e\le w/(9n^2)$. For $0\le w\le D$ and $n\ge N$, use
$$
u_-= \frac{1-D^2/(27N^2)}{\lambda_n},\quad
u_+=\frac{1+1/(2N)+2D/(9N^2)}{\lambda_n},\quad
\ell=\frac D{18N^2},\quad h=\frac1{9N^2}.
$$
Then $u_-w\le u\le u_+w$ and $-\ell w\le e\le hw$. On the even branch the denominator minus the numerator is $u^2/4-ue$. Dividing yields
$$ 1-K_n\ge \frac{(1/4-h/u_-)w^2}{(1/u_-+D/2)^2}.$$
On the odd branch, $u_+D<2$. When the raw numerator is nonnegative the gap is at least $u_-(u_-/4-\ell)w^2$, since the denominator is at most one. When the raw numerator is negative the upper ratio is
$$ \frac{u_+D(1+hD)-1}{(1-u_+D/2)^2}.$$
Using $D=B$ gives the stated even gap at $N=2$, the strict odd inequality at $N=15$, and the odd gap at $N=51$. At $n=13$, use the positive-branch bound through $D=1/4$ and the finite Taylor cover above it. The same substitution through $D=1/20$ for $n\ge51$ shows that $K_n\ge1-2w^2$: on the even branch the loss is bounded by $u^2/4+u\ell w$, and on the odd positive branch by $(u^2/4+uhw)/(1-u/2)^2$. On $[0,1/2]$ the raw derivative is positive, so all these one-step maps are strictly increasing there.

**Crossing existence.** By (2), $G_{x_t}(w)=m_t w(1+\sigma_t c_t(w)w)$, where $m_t=\widetilde P_{t+1}/\widetilde P_t$ and $c_t=b_{x_t}/(2\lambda_{x_t})$. For $w\le1/2$ we have $|c_t|\le101/100$ and $c_t(0)=(1+1/(2x_t))/(2\lambda_{x_t})$. Start at $w_0=\eta/\widetilde S$, where $\eta=2/25$. Then $w_t\le(11/10)\widetilde P_tw_0$ by induction, since $\prod(1+(101/100)w_t)\le\exp((101/100)(11/10)\eta)<11/10$. Also $|w_t/(\widetilde P_tw_0)-1|\le1/10$. For the lower estimate use $\prod(1-b_t)\ge1-\sum b_t$ and the same bound on the sum. In the log of the return ratio, the first-order sum is $w_0\widetilde c_2\ge\eta/2$. The error from replacing $w_t$ by $\widetilde P_tw_0$ is at most $(101/100)\eta/10$. From $|\ln(1+y)-y|\le y^2/(1-|y|)$ the next error is at most $u_*^2/(1-u_*)$ with $u_*=(101/100)(11/10)\eta$. Finally $|c_t(w)-c_t(0)|\le4w/x_{\min}^2$ follows from the sinc bound and (2). Hence
$$
\ln(F(w_0)/w_0)\ge-\chi+\eta/2-(101/100)\eta/10-u_*^2/(1-u_*)-4((11/10)\eta)^2/51^2>0.
$$
Near zero $F'(0)=P_L<1$, so the return crosses upward between zero and $w_0$. Since $F(B)\le B$, it also has a fixed point above $w_0$.

**Width dichotomy and fixed points.** For a periodic orbit with all $w_t\le d=1/2$, write $S_i=\sum_{\epsilon_t=i}w_t$ and $D_i=\sum_{\epsilon_t=i}w_t^2$. These sums can be taken over one or two passages. For $n\ge51$, (2) and $1-w^2/(27n^2)\le\mathrm{sinc}^2(v)\le1$ give $1\le b_n(w)\le101/100$. The identity $\sum(G_{x_t}(w_t)-w_t)=0$ gives
$$
\frac{S_0}{S_1}\le
\frac{5/3+1/51}{1-(101/100)d/3}<\frac{21}{10},\qquad
S_0\ge\frac53S_1-\frac{101}{300}D_0-\frac{31}{30}D_1 .
$$
Indeed the even increment is $-3w/4+b_n(w)w^2/4$ and the odd increment is $(5/4+3/(4n))w-(3/4+1/(4n))b_n(w)w^2$. Summing the logarithms of (2) gives the total defect $j\chi$ over $j$ passages. The positive logs are bounded below by $w-w^2/2$, while the odd logs are at least $-(101/300)w-(101/300)^2w^2/(2(1-(101/300)d))$. Using the lower bound for $S_0$ to replace only the linear combination $S_0-(101/300)S_1$ gives
$$
j\chi\ge(5/3-101/300)S_1
-(1/2+101/300)D_0
-\left(31/30+\frac{(101/300)^2}{2(1-(101/300)d)}\right)D_1 .
$$
A sharper bound for the even terms follows by eliminating $S_0$ with only coefficient $1-b_nw/3$: the even log plus the even increment times $4/3$ is $\ln(1+b_n w)-w+b_nw^2/3\ge-w^2/6$, since $\ln(1+b_nw)\ge w-w^2/2$. The odd log plus the odd increment times $4/3$ is at least $(4/3-1/300)w-[31/30+(101/300)^2/(2(1-(101/300)d))]w^2$. In this last bracket one can use $(1+1/(3\cdot51))(101/100)<51/50$ in place of $31/30$. Together these give
$$
j\chi\ge(4/3-1/300)S_1-D_0/6-(51/50+(101/300)^2/(2(1-(101/300)d)))D_1 .
$$
Using the displayed bound on $S_0/S_1$ makes the coefficient of $S_1$ greater than $1/2$, so $\sum w_t<7j\chi$. The opposite inequality $\sum w_t\ge j\chi/2$ follows from $|\ln(1+\sigma_t c_tw_t)|\le 2w_t$. For a small fixed point, $w_t\ge\widetilde P_tw_0/2$ by the product lower bound, since $(101/100)7\chi<1/2$. Thus every small fixed point starts below $14\chi/\widetilde S<\eta/\widetilde S$.

At a nonzero point periodic for $j$ returns, the defining identity (4) telescopes to
$$
|(F^j)'(w)|=\exp(j\chi)\prod_{t<jL}K_{x_t}(w_t).
\tag{5}
$$
The power difference comes from rescaling along a closed integer cycle, for which $\widetilde P_L=P_L$. A small fixed point has positive derivative and $\ln F'(w)\ge\chi-3(7\chi)^2>0$ by $K_n\ge1-2w^2$. Any point with a width above $1/2$ in one or two passages has multiplier of modulus at most $\exp(2/200)(1-1/48)<1$. Hence all small fixed points are upward crossings and all large fixed points are downward crossings. The crossing at the seed and the bound placing small fixed points below the seed give exactly one of each. Formally, consecutive simple crossings have opposite signs, and there are finitely many because the return is analytic on a neighborhood of the compact interval and is not the identity.

If a period-two orbit has both passages inside $[0,d]$, the one-step strict order excludes exchange of its two starting points. Every other candidate is an attracting fixed point of $F^2$. The two attracting fixed points of $F$ remain downward crossings of $F^2$, and the small repeller is its only possible upward crossing, so additional downward crossings are impossible. For the basin separation, compare each step with the corresponding repelling width, which is at most $7\chi$. On $[0,d]$ the step is strictly increasing. On $[d,B]$ the image is at least $1/8$: the even bound is $w/4$ and the odd bound follows from $G_n(w)\ge(3/2)w(3/2-(101/200)w)$, using concavity and the endpoints. Thus the two sides are invariant under the return. Coppel's criterion [3] gives convergence to a fixed point, and local repulsion excludes convergence to the separating point on either open side. The odd critical point solves $1-u(1+e)=0$, is above $d$, and lies before $B$ since the derivative there is negative for all $n\ge51$. In (2) it has $w=3/2+O(n^{-1})$, so its physical displacement is $3/(\pi^2n)+O(n^{-2})$.

For the grouped-word counterexample, $Q_1^k(w)\le(9/4)^k w$ and lies in $[0,B]$ when $k\ge1$. For $0\le y\le B$, $Q_0(y)\le ry$ with $r=(1+B)/4<1$. Therefore $Q_0^m(y)\le4^{-m}y\exp(B/(1-r))$. The quotient for $1^k0^{L-k}$ is at most $\exp(B/(1-r))(3^k/2^L)^2$, tending to zero along families with $3^k/2^L\to0$. The actual $32$-letter witness is verified on a rational grid cover of the quotient up to $3$, including its continuous extension at zero.

**Critical-point count.** Compare $f'(z)=\pi(1+2z)\sin(\pi z)/4+1-\cos(\pi z)/2$ with its first term on $|\Re z|\le2M+1/2$, $|\Im z|\le Y$, $M,Y\ge1$. On the vertical edges $|\sin(\pi z)|=\cosh(\pi y)$, $|1+2z|\ge4M$, and the remainder is at most $1+\cosh(\pi y)/2$. On a horizontal edge the first term is at least $(\pi Y/2)\sinh(\pi Y)$ and the remainder is at most $1+\cosh(\pi Y)/2$. These are strict dominations. The comparison has $4M+2$ zeros. At every integer $f'>0$, while at $2m-1/2$ and $-2m+1/2$ it is negative for $m\ge1$. There are therefore at least $4M$ real zeros in the indicated half intervals. The disk certificate in Appendix A compares $f'$ with the linear function centered at the indicated candidate using the bound on $f''$ there. It gives a zero in the upper half-plane, and conjugation gives another in the lower half-plane. The count forces simplicity and exhausts the plane. The certified image of this disk is in $|z|<7/100$. For $|w|\le1$, the cosine series gives $|1-\cos w|\le (|w|^2/2)\sum_{j\ge0}(|w|^2/12)^j\le (6/11)|w|^2$, because consecutive absolute terms from the quadratic term onward have ratio at most $|w|^2/12$. Apply this with $w=\pi z$. There $|f(z)|\le(1/2+(1+14/100)\pi^2(7/100)/4)|z|<(3/4)|z|$ by the cosine series, proving attraction to zero. $\square$

Lygeros and Rozier [13], Theorem 3.3, show that for odd $n\ge7$ whose integer orbit reaches $1$, the right critical point $c_n$ is attracted to $\{1,2\}$. Their Corollary 3.4 makes attraction of all these critical points equivalent to the $3x+1$ problem. Theorem 2 describes the conditional case of a nontrivial integer cycle with $x_{\min}\ge51$ and $\chi\le1/200$. Its odd right critical points are captured by the shadow and hence lie outside the integer cycle's immediate real basin. On the left side the quadratic contribution changes sign in the distance coordinate. The left even critical points provide a separate possible source of singular orbits for an integer basin.


## 4. Deterministic and Bernoulli synchronization

### Proof roadmap and parameter bounds

The ratio of the slope to the squared gain telescopes on periodic orbits. In reciprocal coordinates the same ratio is the Lipschitz factor for a common-noise coupling. A negative-power Lyapunov function supplies an interior stationary measure. Its log and polynomial balance equations then give the fluctuation and burst bounds.

| Quantity | Bound or identity |
|---|---|
| Common quadratic interval | $[0,27/16]$ after one step from $(0,3)$ |
| Critical odd probability | $p_c=\ln2/\ln3$ |
| Odd endpoint ratio | $\kappa_1(27/16)=32/49$ |
| Stationary squared-width ratio | $(8p-3)/(4p-1)$ |
| Critical burst coefficient | $2\ln3/\lvert\Phi_{p_c}(27/16)\rvert>14.01$ |
| Fair square-root loss | $w^2/48$ relative to $\sqrt{w}$ |

**Theorem 3.** Let $\omega$ be a binary word of length $L\ge1$ with $k$ ones and let $Q_\omega$ act in temporal word order. If $3^k>2^L$, $Q_\omega$ has a unique positive fixed point in $(0,B]$ and attracts every $w_0\in(0,3)$. It has no nonzero periodic orbit of least period greater than one in $(0,B]$. For the actual reflected map $f_{3,-1}$, every positive integer cycle of $T_{3,-1}$ with minimum at least $51$ attracts each point strictly outward from the integer in the rescaled interval $(0,7/4]$ to one outer shadow under return. For the three known negative integer cycles of $T$ there are five certified attracting shadows of $f$, three on the outer side and two on the inner side, with periods and enclosures in Appendix A.

Let the bits be independent with probability $p$ of an odd step, and start in $(0,3)$. If $0\le p<p_c$, $w_t\to0$ almost surely. At $p=p_c$ the log-width process returns to every interval $[0,R]$ with sufficiently large $R$ almost surely, with infinite mean return after a departure and no interior stationary law. If $p_c<p\le1$, there is a unique stationary probability $\nu_p$ on $(0,B]$. It has $\ln w\in L^1(\nu_p)$, and two interior trajectories with the same bits synchronize almost surely. Its Lyapunov exponent and moments satisfy
$$
\lambda(\nu_p)\le -2(p\ln3-\ln2)-\frac{8p-3}{12(4p-1)}\,\mathbb E_{\nu_p}w<-2(p\ln3-\ln2),\qquad
\frac{\mathbb E_{\nu_p}w^2}{\mathbb E_{\nu_p}w}=\frac{8p-3}{4p-1}.
\tag{6}
$$
As $p\downarrow p_c$, $\liminf \mathbb E_{\nu_p}w/(p-p_c)\ge 2\ln3/|\Phi_{p_c}(B)|>14.01$, with $\Phi_p$ defined below. At $p=1/2$, $\sqrt{w_t}$ is a strict supermartingale away from zero, with $\sum_t\mathbb E w_t^{5/2}\le48\sqrt{w_0}$, while the conditional mean of $w_{t+1}$ exceeds $w_t$ on $(0,1)$.

**Deterministic proof.** Write $A_i=Q'_i(0)$ and define
$$
\kappa_i(w)=\frac{|Q'_i(w)|A_i}{(Q_i(w)/w)^2},\qquad
\kappa_0(w)=\frac{1+2w}{(1+w)^2},\qquad
\kappa_1(w)=\frac{3|3-2w|}{(3-w)^2}.
$$
Both satisfy $\kappa_i\le1-w^2/12$ on $(0,B]$. For $i=0$ use $1-\kappa_0=w^2/(1+w)^2$. For $i=1$ up to $3/2$ use $1-\kappa_1=w^2/(3-w)^2$. Above $3/2$, $\kappa_1$ increases to $32/49$, and $1-32/49>B^2/12$. At a positive periodic point of $j$ returns, the gain quotient product equals one. Thus
$$
|(Q_\omega^j)'(w)|=\left(\frac{2^L}{3^k}\right)^{2j}\prod_{t<jL}\kappa_{\omega_t}(w_t)<1.
$$
The map is above the diagonal near zero by its multiplier there, and $Q_\omega(B)\le B$. Every positive fixed point of either $Q_\omega$ or $Q_\omega^2$ is a simple downward crossing. The intermediate value theorem and crossing signs therefore give exactly one positive fixed point of each. Coppel [3] and repulsion at zero give global attraction. Points in $(B,3)$ enter the invariant interval after at most finitely many initial even steps if an odd step has yet to occur. Indeed $Q_0(w)<w$ on $(0,3)$ and repeated even steps tend to zero. A first odd step also enters $[0,B]$, with positive image.

For $q=-1$, the sign change reverses the product identity, so each positive integer cycle of the reflected map has $P_L=\prod_{\rm odd}(1-1/(3x_t))^{-1}>1$. On such a cycle with $x_{\min}\ge51$, the reflected version of (2) preserves $[0,7/4]$. At an even step its upper ratio is $(1+w)/4$, and at an odd step the upper ceiling in Section 2 is already below $7/4$ for $n\ge51$. All images of positive widths are positive. In the pointwise ratio proof replace $2n+1+2\delta$ by $2n-1+2\delta$. The reflected $u$ then satisfies $u\le w/\lambda_n$ and
$$u\ge (1-1/(2n))(1-(7/4)^2/(27n^2))w/\lambda_n,\qquad
-w^2/(18n^2)\le e\le 2w/(9n(2n-1)).$$
The even positive-branch gap is strict because $u/4>2w/(9n(2n-1))$. The odd positive-branch gap is strict because $u/4>(7/4)w/(18n^2)$. The odd negative-branch ratio is at most
$$
\frac{(7/6)(1+7/(18\cdot51\cdot101))-1}{(1-7/12)^2}<1.
$$
The product in (5), now with $P_L^{-j}<1$, and the two crossing arguments apply. Lygeros and Rozier [13], Section 5, give the functional relation $f(x)-f(-1-x)=2x+1$ and record the repelling integer cycle multipliers $9/8$ and $2187/2048$ at $-5$ and $-17$. Their Table 1 identifies the attracting fixed point $\nu_1$ near $-1.27774$, the period-three cycles $\mathcal B_1,\mathcal B_2$ near $-5.046002$ and $-4.998739$, and the period-eleven cycles $\mathcal B_3,\mathcal B_4$ near $-17.002728$ and $-16.999991$. Appendix A proves existence, local uniqueness, and strict attraction with multiplier in $(0,1)$ by rational interval arithmetic. The enclosures confirm the printed values $0.385708\ldots$, $0.036389\ldots$, $0.866135\ldots$, and $0.003773\ldots$ for $\nu_1,\mathcal B_1,\mathcal B_2,\mathcal B_3$. For $\mathcal B_4$ they correct $0.926287\ldots$ to $[0.9333,0.9339]$. Evaluating $(f^{11})'$ at the six-decimal truncation $-16.999991$ of the representative near $-16.99999147$ gives approximately $0.9263$.

The finite certificates use $-f(-z)=f_{3,-1}(z)$ to identify the concrete shadows of the original map. The period-$11$ reflected integer itinerary is $(17,25,37,55,82,41,61,91,136,68,34)$. On any reflected cycle (3) has the two $B_i$ contributions negated and retains the term $16(1-P_L)x_0/3$. For the period-three inner shadow the bracket at the integer is $133/2$. For the fixed integer $1$ of the reflected map the bracket is $-2/3$. Curvature is a local mechanism for the inner shadows. Their existence and attraction here follow from the residual sign changes and derivative enclosures, including at period $11$.

**Stationarity and coupling.** The logarithmic linear drift is $\gamma=2(p\ln3-\ln2)$. For $\gamma>0$, $h(\theta)=(1-p)4^\theta+p(4/9)^\theta$ satisfies $h(0)=1$ and $h'(0)=-\gamma<0$. Choose $\theta>0$ with $h(\theta)=1-2\delta_*$ for some $\delta_*>0$. The ratio $\mathbb E[Q_i(w)^{-\theta}]/w^{-\theta}$ tends to $h(\theta)$ at zero. Choose $r\in(0,B)$ so that it is at most $1-\delta_*$ on $(0,r]$ and set $M_0=\max_{i,w\in[r,B]}Q_i(w)^{-\theta}$. Then for $V(w)=w^{-\theta}$, $\mathbb E[V(w_{t+1})\mid w_t]\le(1-\delta_*)V(w_t)+M_0$. The expected $V$ along time-averaged laws is bounded in the limit by $M_0/\delta_*$. Compactness in $[0,B]$, continuity of the transition maps, and truncation of $V$ yield a stationary probability with finite $V$ moment and zero mass at zero. In particular it integrates $\ln w$.

In the coordinate $y=1/w$ the derivative in modulus of $y\mapsto1/Q_i(1/y)$ is $\kappa_i(w)/A_i\le1/A_i$. After entry of both trajectories into $(0,B]$, their reciprocal distance after $t$ steps is bounded by its initial value times $\prod_{s<t}A_{\omega_s}^{-1}$. The strong law gives exponential decay at asymptotic rate at least $\gamma$. Since $w\le B$, this gives synchronization in $w$. Coupling any two stationary interior laws by the same bits and taking bounded continuous test functions gives uniqueness. The argument also holds for the scaled maps $\mu Q_i$ on $[0,B]$ for $0\le\beta<5/9$ and $p>p_c(\beta)$, with linear drift $\gamma+\ln\mu>0$ and the same $\kappa_i$. The stationary exponent there is strictly below $-(\gamma+\ln\mu)$.

For $\gamma<0$, fix $r\in(0,B)$ with $\mathbb E\ln(A_i(1+r))<0$. As long as widths are at most $r$, they are dominated by the initial width times successive products of $A_i(1+r)$. These products tend to zero almost surely and have finite supremum almost surely. Choose $r_0\le r$ so that the supremum is at most $r/r_0$ with probability at least $1/2$. Starting below $r_0$ thus gives a conditional chance at least $1/2$ of remaining below $r$ and converging. A sufficiently long zero run brings every width in $[0,B]$ below $r_0$. Such runs recur almost surely for $p<p_c$. After each entry use the first exit above $r$ to restart the argument, and the conditional failure probability after $j$ trials is at most $2^{-j}$. On a trajectory that never exits, the product domination gives convergence. This also covers $p=0$ directly. The boundary exponent at $\delta_0$ is $\gamma$.


**Critical recurrence.** At $p=p_c$, the process in the coordinate $Y=\ln(B/w)$ has bounded increments. For large $Y=y$, its conditional mean increment is $m(y)=-\Phi_{p_c}(Be^{-y})=O(e^{-y})$. Its conditional second moment is bounded below by some $v>0$ because the two limiting increments $\ln4$ and $\ln(4/9)$ are distinct and both have positive probability. Taylor's theorem for $\ln(1+y)$ shows that its conditional drift is negative for all sufficiently large $y$. Fix a threshold $R$ beyond that range. Starting above $R$, stop on reaching $[0,R]$ or $[K,\infty)$. The stopped process exits the strip almost surely because arbitrarily long runs of even steps occur almost surely and every even step increases $Y$ by at least $\ln(4/(1+B))>0$. The logarithmic supermartingale bounds the probability of exiting at the top by $\ln(1+y)/\ln(1+K)$. Sending $K$ to infinity shows almost-sure return to $[0,R]$ from every starting point. The even runs also yield arbitrarily large $Y$ almost surely.

For the return-time mean, $\mathbb E(e^{-Y_{t+1}}-e^{-Y_t}\mid Y_t=y)=e^{-y}(\mathbb E[Q_i(w)/w]-1)$. The factor in parentheses tends to $(1+8p_c)/4-1>0$. Choose $C>0$ sufficiently large that $y+Ce^{-y}$ has nonnegative conditional drift beyond $R$, increasing $R$ if needed. Its increments are bounded. If the expected hitting time of $[0,R]$ were finite, optional stopping by truncation and dominated convergence would bound its initial value above by the maximum over $[0,R]$. This is impossible for large initial $y$. Starting from any $y>R$, a long even run reaches that range before a return with positive probability, proving infinite expected hitting time for every $y>R$. Finally, an interior stationary law would assign positive mass to $[0,R]$ for some sufficiently large $R$. Stationarity would imply a positive one-step flow out of this set, since even runs eventually push any state past $R$. Conditional on a departure the expected time to return is infinite. This contradicts the stationary return-time bound $1/\nu_p([0,R])$ in the $Y$ coordinate. To see that bound, multiply the return-time tail probabilities by the stationary mass of the set and sum. By stationarity the finite partial sum consists of probabilities for disjoint events specifying the last visit in a finite time window. This proves the null-recurrent boundary behavior.


**Balance identities.** Define
$$
\Phi_p(w)=(1-p)\ln(1+w)+p\ln(1-w/3),\qquad
\Psi_p(w)=(1-p)\ln\frac{1+2w}{1+w}
 +p\ln\left|\frac{3-2w}{3-w}\right|.
$$
Stationarity in the log coordinate gives $\int\Phi_p\,d\nu_p=-\gamma$. Also $\Psi_p-\Phi_p=(1-p)\ln\kappa_0+p\ln\kappa_1\le-w^2/12$, with the value $-\infty$ allowed. The stationary derivative exponent is $\int\ln|Q_i'|\,d(p,\nu_p)=\int\Psi_p\,d\nu_p$, since $\ln(Q_i(w)/w)$ has zero stationary mean. Integrating $\mathbb E(Q_i(w)-w)=((8p-3)w-(4p-1)w^2)/4$ proves (6). At $p=p_c$, $\Phi_p(1)=\ln2-p\ln3=0$. Strict concavity and $\Phi_{p_c}'(0)=1-4p_c/3>0$ give strict positivity in $(0,1)$ and strict negativity in $(1,3)$. The origin then has zero linear drift and positive nonlinear conditional log drift in $(0,1)$.

For $p>p_c$ sufficiently close to $p_c$, the positive zero $r(p)$ lies near $1$, by the strict derivative at $1$ and continuity. Concavity gives $-\Phi_p(w)\le|\Phi_p(B)|\mathbf1_{\{w>r(p)\}}$. Integrating shows $\nu_p((r(p),B])\ge\gamma/|\Phi_p(B)|$, and multiplication by $r(p)\to1$ gives the asserted expectation bound. The endpoint ratio in (6) tends to $1.343711\ldots$, and the rational log series bounds the burst coefficient strictly above $14.01$.

At $p=1/2$, $\mathbb E Q_i(w)=5w/4-w^2/4$. By concavity and Taylor expansion of $g(w)=(\sqrt{1+w}+\sqrt{9-3w})/4$, $g(0)=1$, $g'(0)=0$, and
$$
-g''(w)=\frac1{16}\left((1+w)^{-3/2}+9(9-3w)^{-3/2}\right)>\frac1{24}
\quad(0\le w<3).
$$
For the last bound, the bracket has its minimum where $9-3w=27^{2/5}(1+w)$, or at an endpoint. At the interior minimum it is $(3+27^{2/5})^{5/2}/12^{3/2}$ times $1/3$, equivalently $(1+27^{2/5}/3)((3+27^{2/5})/12)^{3/2}$, which exceeds $2/3$ since $27^{2/5}>18/5$. The endpoints obey the bound by continuity. Thus $g(w)\le1-w^2/48$. Telescoping the conditional drift gives the summability assertion, which also implies $w_t\to0$ almost surely. Appendix A gives an alternative verification by two polynomial squarings. $\square$

## 5. Transverse complex escape and wandering domains

### Proof roadmap and parameter bounds

We first control the nonautonomous quadratic basin with a derivative-product series. We then transfer the lower bound to the actual entire function and the upper bound via preimages of Julia points. Along a hypothetical divergent integer orbit, an envelope for the full Taylor recurrence gives complex neighborhoods of the real escaping tube, and omitted periodic lattice points exclude a periodic Fatou component.

| Quantity | Bound used |
|---|---|
| Universal escape threshold | $\lvert w\rvert>5$, gain at least $5/4$ on $\lvert w\rvert\ge6$ |
| Quadratic basin inradius | $1/(4S_\infty)\le R\le 5/M$ |
| True basin terminal disk | $\lvert z-1\rvert\le1/200$, derivative of $f^2$ below $9/10$ |
| Near-step Julia-point pullback | Radius $40/(\pi^2 n)$ for target displacement at most $10/n$ |
| Taylor disk and envelope floor | Radius $1/(10n_t)$ and one-step floor $1/5$ |

**Theorem 4.** For any infinite binary word and any complex initial width, a quadratic trajectory entering $|w|>5$ escapes with double-exponential growth. If $S_\infty=\sum_{t\ge0}H_t<\infty$, with $H_t=(3^{a_t}/2^t)^2$ and $M=\sup_t H_t$, the inradius $R$ at zero in the set of initial widths tending to zero satisfies
$$ (4S_\infty)^{-1}\le R\le 5/M.$$
For independent fair bits, $\mathbb P(R<\varepsilon)\asymp\varepsilon^{1/2}$ as $\varepsilon\downarrow0$.

For any convergent positive integer $n>1$, let $\tau$ be the first hit of $1$ and $\widetilde S(n)=\sum_{t<\tau}\widetilde P_t$. Then $\operatorname{dist}(n,J(f))\ge 1/(45\pi^2n\widetilde S(n))$. At $n=1$ use the certified disk of radius $1/200$. For any positive integer orbit and any time $t$ with $n_t\ge2^{20}$,
$$
n\,\operatorname{dist}(n,J(f))\le
\frac{80\bigl(\ln(\pi^2n_t/40)+c_{\rm BP}\bigr)}{\pi^2\widetilde P_t},
\qquad c_{\rm BP}=\frac{\Gamma(1/4)^4}{4\pi^2}.
\tag{7}
$$
At $n=27$, the right real Fatou width divided by the complex inradius is greater than $30{,}000$.

If $n_t$ is a divergent positive shortcut orbit, $\operatorname{int}(J_{n_0})$ lies in one escaping wandering Fatou component $U_0$ of $f$, and $n_0\in\partial U_0$. Each interior point has a complex neighborhood whose iterate diameters are $O(n_t^{-3})$. The forward components $U_t$ are pairwise disjoint, with $n_t\in\partial U_t\subset J(f)$, and contain the right odd critical points corresponding to the infinitely many odd $n_t$.

Theorems 2.5 and 4.2(b) of Lygeros and Rozier [13] give real wandering intervals $f^t(J_{n_0}^{7/2})\subset J_{n_t}^{7/2}\subset U_f^\infty$. Theorem 4 strengthens their conclusion to normality on open complex neighborhoods with iterate diameters $O(n_t^{-3})$ and an integer endpoint $n_0\in\partial U_0\subset J(f)$. The omitted periodic lattice $\Lambda$ below excludes an eventual Baker domain and yields pairwise distinct forward components.

**Quadratic bounds and tail.** For $r=|w|>5$, the reverse triangle bounds on the two gains are $(r-1)/4$ and $3(r-3)/4$. They exceed one, are at least $5/4$ at $r=6$, and grow linearly in $r$. The radius therefore eventually exceeds any fixed threshold. Iterating the ensuing lower bound $r_{t+1}\ge r_t^2/8$ proves double-exponential growth. For the inradius lower bound, use $|Q_i(w)|\le A_i|w|(1+|w|)$. If $|w_0|\le1/(4S_\infty)$, induction gives $|w_t|\le2H_t|w_0|$, since the product of the nonlinear factors is at most $\exp(2S_\infty|w_0|)\le e^{1/2}<2$. Thus $w_t\to0$. For every $r<R$, all iterates on the open disk of radius $r$ have modulus at most $5$ by the escape trap. Their derivatives at zero are $H_t$. The Cauchy bound $H_t\le5/r$, then $r\uparrow R$, gives the upper bound.

For fair bits, $\mathbb E\ln A=\ln(3/4)<0$ for $A=1/4,9/4$ with equal probabilities. Splitting off the first step gives $S_\infty\stackrel d=1+A S_\infty'$ with the right perpetuity independent of $A$. The positive tail index solves $\mathbb E A^\alpha=1$ and equals $1/2$. The logarithms are nonarithmetic in the sense of the renewal theorem, by multiplicative independence of $2$ and $3$. Moment conditions hold by finite support, the tilted mean is positive, and the affine recursion has no common deterministic fixed point. Kesten's theorem [4] gives $\mathbb P(S_\infty>u)\sim C u^{-1/2}$ for a finite $C>0$. To bound $M$, tilt the random walk with increments $\ln A$ by the martingale $\prod A^{1/2}$. Its new drift is positive. At the first crossing of $\ln u$ the overshoot is in $[0,\ln(9/4)]$. Changing measure on this event gives upper and lower bounds $u^{-1/2}$ and $(9/4)^{-1/2}u^{-1/2}$. The two inradius inequalities now give the same order on either side. Fair infinite bits correspond to the Haar parity coding on $\mathbb Z_2$: a length-$t$ parity condition fixes one residue modulo $2^t$, inductively since each new bit distinguishes the two lifts. This random inradius law is for the quadratic limit under that coding.

**Transfer and anisotropy.** For $|w|\le1/45$, (1) implies $|G_n(w)|\le (\widetilde P_{t+1}/\widetilde P_t)|w|(1+2|w|)$. To see the nonlinear bound, divide the cosine Taylor tail beyond $\theta^2/2$ by that term and use $|\theta|^2/(12(1-|\theta|^2/30))$, with $\theta=2w/(\pi n)$. The resulting coefficient after factoring the linear term is at most $(1+1/(2n)+2|w|/(\pi^2n^2))(1+|\theta|^2/(12(1-|\theta|^2/30)))<2$. For $|w_0|\le1/(90\widetilde S(n))$ the product bootstrap gives $|w_t|\le2\widetilde P_t|w_0|$ through the hit, using $\exp(4\widetilde S(n)|w_0|)<2$ and $\widetilde P_\tau=\widetilde P_{\tau-1}/4$. At the hit $|z_\tau-1|\le4/(90\pi^2)<1/200$. On that disk the rational interval certificate for $|(f^2)'|<9/10$ proves invariance and contraction by integration from the fixed center. Returning to $\delta_0$ gives the lower bound.

For the upper bound, every integer $k\ge20$ has a repelling real fixed point $\xi_k$ within $3/5$. The fixed-point equation is $\cos(\pi x)=1/(1+2x)$. On the two endpoints $k\pm3/5$ and the center $k$, choose the half segment that crosses the positive small cosine level, using $\cos(3\pi/5)<-1/4$. At the crossing $|\sin(\pi x)|$ is close to one, so $|f'(\xi_k)|>1$ directly from the derivative formula, and $\xi_k\in J(f)$.

Suppose $n\ge20$ and $a'\in J(f)$ has $\Delta=a'-T(n)$ with $|\Delta|\le3/5$. If $|\Delta|\le10/n$, on $|\delta|=40/(\pi^2 n)$ the leading shifted quadratic has modulus at least $400/(\pi^2n)$. The linear term is at most $60/(\pi^2n)$ and the coefficient variation and relative cosine error together cost less than $1/10$ of the leading term, by $|\pi\delta|\le2/\pi$. Hence Rouché gives a Julia preimage within that circle. For $10/n<|\Delta|\le3/5$, use the circle
$$
|\delta|=\frac32\sqrt{\frac{8|\Delta|}{\pi^2(2n+1)}} .
$$
On it the quadratic modulus is $9|\Delta|/4$. The comparison quadratic minus $\Delta$ is bounded below by $5|\Delta|/4$. The sum of the linear and remainder terms is bounded by the rational comparison in Appendix A, at a ratio below $1/2$. Indeed the linear term divided by $|\Delta|$ is at most $23/50$ and the remaining error uses $|\pi\delta|^2\le18(3/5)/(2n+1)$ with coefficient variation at most $2|\delta|/(2n+1)$. Julia complete invariance gives a preimage in each case.

Start at the fixed point within $3/5$ of $n_{t+m}$ with $m=\lceil\log_2\log_2 n_t\rceil+1$. For $X=n_t\ge2^{20}$, along these $m$ steps $X/2^m\le n_{t+j}\le2^m X$, so every intermediate integer is at least $20$. All the pullback radii above are at most $3/5$. If $D_j=\pi^2n_{t+j}|a_{t+j}-n_{t+j}|$, the pullback recursion gives $D_j\le\max(40,\sqrt{18D_{j+1}})$, using $n_{t+j+1}\ge n_{t+j}/2$. In particular $D_0\le\max(40,18(D_m/18)^{2^{-m}})$. Since $D_m\le(3/5)\pi^2 2^mX$, the second term is less than $40$ for $X\ge2^{20}$, by $2^m\ge2\log_2 X$ and $m\le\log_2\log_2 X+2$. This gives $a_{n_t}\in J(f)$ within $40/(\pi^2n_t)$.

Use the twice-punctured plane form of the Beardon–Pommerenke lower bound [6], with curvature $-1$ normalization,
$$
\rho_{\mathbb C\setminus\{a,b\}}(z)\ge
\frac1{|z-a|(|\ln(|z-a|/|b-a|)|+c_{\rm BP})}.
\tag{8}
$$
Here take $a=a_{n_t}$ and $b=\xi_{n_t}$. If $n_t\in J(f)$ the conclusion follows from backward invariance. Otherwise $a\ne b$, with $1/4<|a-b|<1$, using the fixed equation and $n_t\ge2^{20}$. Put $u=|n_t-a|$. Since $u<|a-b|$, $u(\ln(1/u)+c_{\rm BP})$ increases up to $u=40/(\pi^2n_t)$, giving the density lower bound with this upper endpoint. Schwarz–Pick on the open Fatou disk about $n$ of radius $\operatorname{dist}(n,J(f))$ applied to $f^t$, whose derivative there is $P_t$, proves (7). The argument also works with smaller disks and the limit to the inradius.

At $27$ the certified sequence of $70$ Rouché pullbacks goes from the repelling two-cycle near $1.023686$ to a Julia point within $13/25{,}000{,}000$ of $27$. For each candidate center, a rational bound on the derivative variation gives the Rouché margin against a complex linear function for every target in the next disk. Independently, $[27,27+1/60]$ maps into $J_{41}$, by the extended $n=27$ bound in Section 2. Along the rest of the integer orbit, propagate scalar upper endpoints with the even quadratic upper bound and the truncated odd upper parabola from Section 2. The terminal interval lies in $|z-1|<1/200$. The quotient of $1/60$ and the Julia-point upper distance exceeds $30{,}000$. The certified lower bound on the inradius serves a separate purpose and is plotted separately.

### A non-vanishing Duhamel envelope

**Lemma.** Let $g$ be entire, $x_{s+1}=g(x_s)$, and let $A_{a,b}>0$ for integers $0\le a\le b$, with $A_{a,a}=1$ and $A_{a,b}A_{b,c}=A_{a,c}$. Suppose $|g'(x_s)|\le A_{s,s+1}$, $|g''(z)|\le2B_s$ on $|z-x_s|\le r_s$, and
$$
\rho>0,\qquad 2\rho A_{0,s}\le r_s\ \ (s\ge0),\qquad
4\rho\sum_{s\ge0}\frac{B_s A_{0,s}}{A_{s,s+1}}\le1.
$$
Then for $|z-x_0|\le\rho$ one has $|g^t(z)-x_t|\le2 A_{0,t}|z-x_0|$ for every $t\ge0$.

**Proof.** Write $e_t=g^t(z)-x_t$. On the indicated Taylor disks, $|e_{s+1}|\le A_{s,s+1}|e_s|+B_s|e_s|^2$. Unroll the recurrence and divide by $A_{0,t}$. Under the induction hypothesis the sum of the error terms is at most $4|e_0|^2\sum_s B_sA_{0,s}/A_{s,s+1}\le |e_0|$. The base case and the disk condition complete the induction. The derivative may vanish because every denominator is an envelope factor bounded away from zero in the applications. $\square$

### Periodic-lattice obstruction to a Baker domain

**Lemma.** Let $g$ be entire, let $x_s\in\mathbb R$ satisfy $x_{s+1}=g(x_s)$, and let $U_s$ be the escaping Fatou components containing $x_s$. Suppose each $U_s$ omits a set $\Lambda=\{hk+b\pm i\eta:k\in\mathbb Z\}$ with $h>0$, $\eta>0$, and for each fixed $s$ and $p\ge1$, $|x_{s+(m+1)p}-x_{s+mp}|\to\infty$. Then the $U_s$ are pairwise distinct.

**Proof.** Choose a nearest omitted $a$ and a second point $a+h$. For $z=x+iy$, $d=|z-a|\le |y|+\eta+h/2$. Formula (8) and $d|\ln(d/h)|\le h/e$ when $d\le h$ give a lower bound proportional to $(|y|+1)^{-1}$ for bounded heights. For unbounded heights, use an omitted point $b'$ on the same row at a distance from $a$ between $d$ and $d+h$. Then $d\ln(|b'-a|/d)\le h$, so $\rho_{U_s}(z)\ge1/(c_{\rm BP}d+h)$. For $h=2$ and $\eta=\ln(2+\sqrt3)/\pi<1$ these choices give $\rho_{U_s}(z)\ge1/(10(|y|+3))$ at all heights. For general $h,\eta$ the same calculation gives $1/(c_{\rm BP}(|y|+\eta+h/2)+h)$. If $U_s=U_{s+p}$, forward invariance of the Fatou set implies $g^p(U_s)\subseteq U_s$. Schwarz–Pick for $g^p$ gives a uniform hyperbolic distance bound between the successive real sample points on that orbit. A path of maximum height $Y$ between real points separated by $L$ has length bounded below both by the integral of the density lower bound along two vertical changes of height $Y$ and by the horizontal displacement divided by the denominator at height $Y$. With the displayed numerical density these bounds are $(1/5)\ln((Y+3)/3)$ and $L/(10(Y+3))$. Their maximum tends uniformly to infinity as $L\to\infty$, for example by splitting at $Y+3=\sqrt{3L}$. The general density gives the same conclusion. $\square$

**Divergent-orbit application.** A divergent shortcut orbit is injective. For initial values $n_t\in[X,2X)$ put $\ell=\lfloor\log_2 X\rfloor$. At most $(\ell+1)X^{9/10}$ of those times see an integer below $X^{9/10}$ within the next $\ell$ steps, by injectivity and at most $\ell+1$ starts per visited value. For the remaining times the product of the additive correction factors is bounded by $\exp(\ell/(3X^{9/10}))$. Since $n_{t+\ell}\ge X^{9/10}$ and $n_t<2X$, the parity block must have at least $0.56\ell$ odds for all sufficiently large $X$. The length-$\ell$ residue bijection and Hoeffding's bound give at most $(X/2^\ell+1)2^\ell e^{-2(0.06)^2\ell}\le4X^{0.99}$ such starts. Summing on dyadic intervals shows $\sum_t1/n_t<\infty$. Thus
$$
c_\infty=\prod_{n_t\ {\rm odd}}(1+1/(3n_t))^{-1}>0,\qquad
P_t\ge c_\infty n_t/n_0 .
$$

Fix an interior $x_0$ of $J_{n_0}$ and write $x_t=f^t(x_0)$ and $\delta_t=x_t-n_t>0$. Every $n_t\ge13$ because the smaller integers converge. By (4),
$$
\widehat D_{a,b}=(P_a/P_b)(\delta_b/\delta_a)^2
\ \ge\ \prod_{s=a}^{b-1}|f'(x_s)| .
\tag{9}
$$
The one-step factor is at least $1/5$: even steps have displacement gain at least $1/2$ and odd steps at least $3/2-(1+1/26+2B/(9\cdot13^2))B/2$, which is greater than $\sqrt{(3/2)/5}$. Also $n_s\widehat D_{0,s}\le C_*/n_s^2$, where $C_*=(n_0/(c_\infty\delta_0^2))(27/(8\pi^2))^2$. On $|z-x_s|\le1/(10n_s)$, direct differentiation gives $|f''(z)|\le2\pi^2n_s$. For example $f''(z)=\pi\sin(\pi z)+\pi^2(1+2z)\cos(\pi z)/4$, and the radius from $n_s$ is below $1/(2n_s)$. Apply the Duhamel lemma with $B_s=\pi^2n_s$ and
$$
\rho=\min\{(20\pi^2 C_*\sum_s n_s^{-2})^{-1},(20C_*)^{-1}\}.
$$
It gives $|f^t(z)-x_t|\le2C_*|z-x_0|/n_t^3$. This implies escaping normality on each neighborhood and hence on the containing connected Fatou component. From (7) and the lower bound for $P_t$,
$$
\operatorname{dist}(n_0,J(f))\le
\frac{80n_0(\ln(\pi^2n_t/40)+c_{\rm BP})}{\pi^2c_\infty n_t^2}\longrightarrow0 .
$$
Thus the integer endpoint lies on the Julia boundary of the component.

The lattice $\Lambda=\{2k\pm i\ln(2+\sqrt3)/\pi:k\in\mathbb Z\}$ maps to $-1/4$, because $\cos(\pi z)=2$ there. For $v=-x\in[0,1/2]$,
$$
0\le f(x)-x/2=(1-2v)(1-\cos(\pi v))/4\le\pi^2v/64 < (5/32)v
$$
when $v>0$, using $v(1-2v)\le1/8$. Hence $x/2\le f(x)\le(11/32)x$ on $[-1/2,0]$, and the lattice tends to zero. Escaping components omit it. For fixed $p$, $n_{t+p}=(3^{k(t,p)}/2^p)n_t+O_p(1)$, where the additive term is uniformly bounded over the finitely many length-$p$ words. The coefficient differs from one by at least $2^{-p}$. Thus $|x_{t+p}-x_t|\ge2^{-p}n_t-O_p(1)\to\infty$. The lattice lemma proves wandering. Applying the same component construction at each shifted integer orbit gives the whole interior of $J_{n_t}$ in $U_t$, because it intersects $U_t$ at $x_t$. Every odd $n_t\ge13$ has a right critical point inside its tube, by (2) and the derivative sign change between $w=0$ and $w=B$. There must be infinitely many odd $n_t$. This proves the conditional wandering implication for the original function of [1], alongside the superattracting interpolation result of [2]. $\square$


## 6. Entire rigidity and the real-line transfer transition

**Theorem 5.** For each real $a>1$ and $q\in\mathbb R$, the entire function $f_{a,q}$ has no finite asymptotic values. For $f=f_{3,1}$ its Schwarzian is negative wherever defined on $[0,\infty)$ and outside one interval on the negative axis. The two endpoints of that interval lie in $(-0.289,-0.288)$ and $(-0.022,-0.021)$, respectively. The Schwarzian is positive within the interval and zero at its endpoints. In $\mathbb C$, Chamberland's function $f$ has no Herman rings, no Siegel disks (bounded or unbounded), and no non-real attracting or parabolic periodic cycles. Every attracting or parabolic periodic cycle of $f$ lies on $\mathbb R$.

For fixed $a>1$ and $q\in\mathbb R$ put $U_n=[n,n+1]$ and $\mathcal T_C=\bigcup_{k\ge1}(k-C/(\pi^2k),k+C/(\pi^2k))$. The asymptotic scalar transfer coefficient on the complement of these tubes tends, as the cell index and then $C$ increase, to
$$
\Lambda_a(s)=\left(\frac{\sqrt a}{2}\right)^s P_s\!\left(\frac{a+1}{2\sqrt a}\right).
$$
For $1<a<a_{\mathrm{real}}$, some $s>0$ gives eventual contraction outside a sufficiently large tube family. For $a>a_{\mathrm{real}}$, some $s<0$ gives eventual contraction, and one can take $s=-1$ when $a>4$. At $a=a_{\mathrm{real}}$ the limiting moment has a strict minimum of one at $s=0$.

For $a=3,q=1$, the following hold for all positive integers $n$ and thresholds $M$ in their indicated ranges.
$$
\begin{aligned}
\operatorname{Leb}\{x\in U_n:\inf_{t\ge0} f^t(x)\ge M\}
&\le \frac{40{,}000\sqrt n}{M^{3/2}}
&& (n\ge M\ge2000),\\
&\le \frac{28{,}000(\ln n)^2}{M}
&& (n\ge e^{10},\ 10{,}000\ln n\le M\le n).
\end{aligned}
\tag{10}
$$
In their common range use the minimum. Also
$$
\operatorname{Leb}\{x>0:\liminf_{t\to\infty} f^t(x)>10^{10},\quad
 f^t(x)\notin\mathcal T_8\text{ eventually}\}=0 .
\tag{11}
$$
The conclusion of (11) holds as well with $\liminf f^t(x)\ge 10^{10}+1$, and it applies to almost every point that escapes on the positive real axis. Starting in an interval $[A,D]\subset[10^{10},\infty)$, the measure of points remaining in $[10^{10},\infty)\setminus\mathcal T_8$ up to time $t$ is at most $2\sqrt{D+1}(D-A+2)(996/1000)^t$.

For every real $a>4$ and $q\in\mathbb R$, the measure of points of $U_n$ that fail to tend to $+\infty$ is $O_{a,q}(n^{-1})$. For $f_{5,1}$ and $n\ge2400$ it is at most $48{,}500/n$, and this order is sharp along $n=2^j$. For $a_{\mathrm{real}}<a\le4$ and $q\in\mathbb R$, any choice $s_a\in(-1,0)$ with $\Lambda_a(s_a)<1$ gives a bound $O_{a,q,s_a}(n^{-|s_a|/2})$.


For Chamberland's $f$, the non-descent measure also obeys the uniform bound
$$
\operatorname{Leb}\{x\in U_n:\inf_{t\ge0}f^t(x)\ge M\}\le\frac{2500}{M}
\qquad(n\ge1\text{ an integer},\ M\ge1\text{ real}).
\tag{12}
$$
Here and below, $\sigma_{n,M}$ denotes the density of first entry below an integer $M$ from $U_n$ along paths that avoid the indicated tube family before entry. For every $0<\varepsilon\le1/100$ and all integers $n\ge M\ge10^6/\varepsilon$, with tube parameter $C=\varepsilon M$, the discarded mass is at most $5\varepsilon$. The density is supported on $[M/2-1,M)$ and has supremum at most $270/(\varepsilon M)$. Hence for every completely invariant measurable set $A=f^{-1}(A)\subseteq(0,\infty)$,
$$
\operatorname{Leb}(A\cap U_n)\le 5\varepsilon+
 \frac{270}{\varepsilon}\,\frac{\operatorname{Leb}(A\cap[M/2-1,M))}{M}.
$$
At $M_0=10^6$ with $C=5000$, for every integer $n\ge M_0$ and every $y\in[M_0-3,M_0)$, $\sigma_{n,M_0}(y)\ge1/(2M_0)$. Let $p_1\in(0.27773,0.27774)$ be the first positive repelling fixed point of $f$. Every completely invariant measurable set $A=f^{-1}(A)\subseteq(p_1,\infty)$ satisfies
$$
\operatorname{Leb}(A)=0\quad\text{or}\quad
\inf_{m\ge2}\operatorname{Leb}(A\cap U_m)>0 .
\tag{13}
$$
The interval $[1,2]$ is disjoint from the escaping set, and lies inside the forward-invariant trap $(p_1,p_3)$, where $p_3\in(2.44570,2.44571)$ is the third positive fixed point. Both positive attracting basins from Section 3 have uniformly positive measure on $U_m$ for all $m\ge1$. In particular $\sup_{m\ge1}\operatorname{Leb}(I(f)\cap U_m)<1$. Any divergent positive Collatz orbit would imply $\inf_{m\ge2}\operatorname{Leb}(I(f)\cap U_m)>0$.


### Asymptotic values and the Schwarzian

The supplement uses finite rational interval arithmetic for the $n=1$ base case, concrete cycles, primitive words with $L\le10$, and the complex basin disk $|z-1|\le1/200$. The general estimates over the unbounded parameters are proved symbolically.

On a curve with $|z|\to\infty$ and unbounded imaginary part, use a subsequence and $|\cos(\pi z)|\ge\sinh(\pi|\Im z|)$ in the entire formula to obtain unbounded function values. Otherwise the curve is eventually in a strip. Its real part has unbounded magnitude and crosses infinitely many odd integer vertical lines. On such a line, $z=u+iy$ with $u$ odd,
$$
4\Re f_{a,q}(z)=(a+1)u+q+((a-1)u+q)\cosh(\pi y).
$$
For sufficiently large $|u|$ the two terms have the sign of $u$, and the modulus is at least $2a|u|-2|q|$. Either case rules out a finite limit. For $f$, the real critical values have no finite accumulation: the right odd and left even critical points are within $O(|n|^{-1})$ of the corresponding integers, as are the reflected critical points. This follows by solving $f'=0$ near the relevant endpoints from (1), using its nonzero linear term in the rescaled derivative and the half-interval uniqueness of Section 3. Their images are $T(n)+O(|n|^{-1})$. The singular set of the inverse is therefore precisely the set of critical values, including those from $c_\pm$.

Chamberland [1] proved $Sf<0$ on the positive real axis where it is defined. Lygeros and Rozier [13], Section 5, observed that $Sf(-0.2)\approx39.961>0$, so the negative Schwarzian property fails on the negative axis. Dağlı et al. [14], Theorem 5.1, proved $Sf(n)<0$ for every integer $n$. The closed-form numerator (14) refines these results to the sign partition on the entire real line, with sign defined away from critical points.

Set $R_x=\pi(2x+1)/4$, $c=\cos(\pi x)$, $b=\sin(\pi x)$. Direct differentiation gives
$$
N(x)=\pi^{-2}\left(f'''f'-\tfrac32(f'')^2\right)
=-(1+c^2/2)R_x^2-b(1+c)R_x+\tfrac34((1+c)^2-3).
\tag{14}
$$
For $0\le x\le1$, $R_x^2>3/5$, and the middle term is nonpositive. Thus $N(x)\le9c^2/20+3c/2-21/10\le-3/20$. For $x>1$, $R_x>2$ and $|b(1+c)|\le3\sqrt3/4<3/2$, by applying arithmetic-geometric mean to $3(1-c)$ and three factors $1+c$. Hence $N(x)\le-(|R_x|-3/4)^2+21/16<-1/4$. This bound also applies to $x\le-2$. On $[-2,0]$ use (14) and its derivative in the rational interval cover of Appendix A. The two small endpoint intervals have opposite strict monotonicities, and the complement has the signs negative, positive, negative in order. The denominator $(f')^2$ is positive throughout the pocket. Thus $Sf$ has exactly two real zeros where defined and is positive precisely between them. It is negative everywhere else on the real line where $f'\ne0$.


### Periodic Fatou components and non-real cycles

By Section 3 and the absence of finite asymptotic values, the singular set of the inverse is
$$
\operatorname{Sing}(f^{-1})
=\{f(c_+),f(c_-)\}\cup\{f(\mu_\pm(n)): n\in\mathbb Z,\ \mu_\pm(n)\text{ exists}\}.
$$
The critical pair has $|c_\pm|^2<1/16$ by the certified enclosure. For $|z|\le1/4$, the cosine series and the successive factorial ratios give
$$
|1-\cos(\pi z)|\le \frac{|\pi z|^2/2}{1-|\pi z|^2/12},\qquad
\frac{|f(z)|}{|z|}\le\frac12+\frac38\frac{\pi^2/8}{1-\pi^2/192}<\frac{99}{100}
\quad(z\ne0).
$$
Here $f(z)=z/2+(1+2z)(1-\cos(\pi z))/4$ and $|1+2z|\le3/2$. Consecutive absolute terms after the quadratic one have ratio at most $|\pi z|^2/12$. Thus both critical orbits contract to zero inside the disk of radius $1/4$.

Write $\mathcal P(f)=\overline{\bigcup_{r\ge1}f^r(\operatorname{Sing}(f^{-1}))}$. This set, even after adjoining the singular values themselves, lies in
$$
\mathbb R\ \cup\ \{f^r(c_\pm):r\ge1\}.
$$
Indeed the real critical values stay on the real line and the only possible accumulation point of the two added sequences is zero. Every attracting or parabolic cycle attracts a singular value [12]. The orbit of a real singular value stays real, and both remaining singular values tend to zero. If a periodic cycle contains a real point, all its points are real. This gives the attracting and parabolic classification. The general no-Herman-ring theorem for entire functions applies [12].

If $U$ were a Siegel disk of period $p$, its finite boundary would lie in the postcritical closure, with the singular values included if the indexing starts at zero [12]. Choose an open half-plane $\mathbb H$ meeting $U$, and delete the points of both critical forward orbits in $\mathbb H$. They form a relatively closed discrete subset, because their sole possible accumulation point is zero. The complement is path-connected: two points can be joined through a third point of $\mathbb H$ avoiding the countably many lines through either endpoint and a deleted point. This path-connected open set meets $U$ and misses $\partial U$, so it lies in $U$. The row of $\Lambda$ in $\mathbb H$ lies above or below the disk of radius $1/4$, since $\ln(2+\sqrt3)/\pi>1/4$. Consequently it lies in $U$. Its points all map to $-1/4$. This contradicts injectivity of $f^p|_U$, for bounded and unbounded $U$ alike. This argument leaves open off-axis Baker domains above or below the omitted lattice.


### Legendre moments and the monotone cell estimate

Let $A_a(u)=(a+1-(a-1)\cos(\pi u))/4$ for $0\le u\le1$. For either parity, $f_{a,q}(n+u)/n$ converges uniformly to $A_a(u)$ or $A_a(1-u)$. The Legendre integral formula with argument $(a+1)/(2\sqrt a)$ gives
$$
\int_0^1 A_a(u)^s\,du=\Lambda_a(s),\qquad
\Lambda_a'(0)=\ln\frac{(\sqrt a+1)^2}{8}.
$$
At $a=3$, $\Lambda_3'(0)=\ln((2+\sqrt3)/4)=\ln\tau$ for the geometric mean $\tau$ of $g(x)=1-\cos(\pi x)/2$ computed in Lygeros and Rozier [13], Lemma 6.2. Their Theorem 6.3 uses Koksma's inequality to bound the absolute difference between $(1/n)\ln(f^n(x)/x)$ and $\ln\tau$ by $2\ln(3)D_n^*-\ln(1-1/(3M))$, where $D_n^*$ is the star discrepancy of the phases mod $2$ and $M>1/3$ is a lower bound on the first $n$ orbit moduli. Theorem 6.4 shows that orbits with sufficiently large liminf modulus are not uniformly distributed mod $2$, and Corollary 6.5 applies this to all real escaping orbits. The general-$a$ Legendre transfer transition occurs at $a_{\mathrm{real}}=9-4\sqrt2$. The inverse-moment estimate below gives escape density $1-O(1/n)$ for $a>4$. The transfer estimates, two-layer $\mathcal T_8$ localization, uniform bounded-variation renewal bound $2500/M$, and two-sided first-entry Harnack dichotomy on $(p_1,\infty)$ use no assumption on mod-$2$ discrepancy.

For the drift, write $A_a(u)=((\sqrt a+1)^2/8)|1-r e^{i\pi u}|^2$, with $r=(\sqrt a-1)/(\sqrt a+1)$. The logarithm's cosine series has zero mean. Because $A_a$ is nonconstant, the moment is strictly convex in $s$, which gives the signs and the critical tangency. At $s=-1$, the substitution $v=\tan(\pi u/2)$ gives $2/\sqrt a$. For $a=3$, $\Lambda_3(1)=1$. With $t=-\cos(\pi u)/2$, the positive polynomial $p(t)=1+t/2-t^2/8+t^3/16$ satisfies $p(t)^2-(1+t)=t^4((t-2)^2+16)/256$. Hence $\Lambda_3(1/2)\le1-(1/8)\int t^2=63/64$. Convexity gives $\Lambda_3(s)\le1-s/32$ on $0\le s\le1/2$.

For fixed $a,q,C$ and sufficiently large $n$, $f_{a,q}$ is monotone on the clipped unit interval $U_n\setminus\mathcal T_C$ whenever $C$ is sufficiently large depending on $a$. In particular for $a=3,q=1$ any $C\ge8$ works when $n\ge2C$. To verify this, the signed second derivative $(-1)^n f''_{a,q}(n+u)$ is
$$
\frac{\pi(a-1)}2\sin(\pi u)+\frac{\pi^2}{4}((a-1)(n+u)+q)\cos(\pi u).
$$
It is positive through $u=1/2$ and strictly decreases on the second half, where its derivative has one term proportional to $\cos(\pi u)\le0$ and another proportional to $-((a-1)(n+u)+q)\sin(\pi u)$. The signed first derivative has its minimum at one of the two clipped endpoints. The sine contribution there has a lower bound $(a-1)C(1-o(1))/4$ while all other terms are bounded. For the numerical cases in this section $q=1$ and the endpoint floor can be taken as
$$
D(a,C,N)=\frac{(a-1)C}{4}\left(1-\frac{C^2}{6\pi^2 N^2}\right)-\frac a2
\tag{15}
$$
when $n\ge N$, $C/(\pi^2 N)<1/19$, and $(a-1)C/(\pi^2N)<1$. The last condition ensures the linear coefficient in the sine term on the left side of an integer is at least $(a-1)k$. Monotonicity of the clipped branch and the single hump of $|f'|$ follow. This also proves the claimed $C\ge8$ case for $a=3,q=1$, where the floor stays positive.

Let $\phi=1/|f'(f^{-1}(y))|$ on the image of one such clipped branch. It decreases then increases, with turning point at the image of the derivative maximum (regardless of orientation). Split its image there and omit at most two cells on each outer side. For each remaining cell, its supremum on the corresponding monotone side is bounded by the integral on the adjacent full unit cell farther toward that outer endpoint. If the turning cell crosses the two sides, take the larger of its two suprema and charge to the corresponding outer side. Distinct cells assigned to one side charge disjoint full cells. The weight $m^s$ differs from $y^s$ there by at most the ratio for shifting by two. For positive $s$ the ratio is at most $(1+2/\inf y)^s$, and for negative $s$ it is at most $(1+2/\inf m)^{|s|}$. The resulting integral is bounded by $\int_{U_n} f_{a,q}(x)^s\,dx$ times the shift factor, and the exceptional cells are bounded by inverse endpoint floors with their weights. This proves the upper cell estimate. The lower bound from integrating $\phi m^s$ on the clipped image differs from its integral with $y^s$ by a relative $1+O_{a,q,s}(1/n)$. After normalization by $n^s$ the clipped integral tends to $\Lambda_a(s)$ for fixed $C$. The upper sum differs in the limit by at most a term of order $C^{-1}$ from the endpoint cells. This proves the claimed limiting coefficient in the stated order of limits.

### A two-layer transfer lemma

**Lemma.** Let a real map $g$ on $[N,\infty)$ have finitely many monotone differentiable branches with nonzero derivative on each of two measurable layers $E_{n,i}\subset[n,n+1]$, for $i=1,2$ and integers $n\ge N\ge1$. Neglect null cell boundaries and assume the branch change-of-variables formula. Write $\mathcal P_E$ for transfer killed outside the union of these layers. For a real $s$, define
$$
S_{ij}(n)=\sum_{m\ge N} m^s
\sum_{\text{branches }h\subset E_{n,j}}
\sup_{y\in E_{m,i}\cap g(h)}\frac1{|g'((g|_h)^{-1}(y))|},
$$
with supremum zero on an empty intersection. Suppose $S_{ij}(n)\le n^s B_{ij}$ for a nonnegative matrix $B$. Also assume there are $v_i>0$ and $\theta<1$ with $\sum_i v_i B_{ij}\le\theta v_j$ for both columns. Then
$$
\|\mathcal P_E\rho\|_{s,v}\le\theta\|\rho\|_{s,v},
\qquad
\|\rho\|_{s,v}=\sum_{n,i}v_i n^s\|\rho\|_{L^\infty(E_{n,i})}.
$$
The same assertion holds for one layer. If one also includes another target family in the column estimates, the associated mass lost into that family can be bounded at each time by these column estimates times the supremum of target lengths divided by their weights.

**Proof.** The change-of-variables formula on a source branch bounds the target density by the source essential supremum times the inverse derivative. Sum over branches and multiply by target weights. The resulting $i$-th weighted sum is at most row $i$ of $B$ times the vector of source weighted sums. Multiplication by $v_i$ and the column inequalities give contraction. Target mass bounds follow by multiplying each target density supremum by its length. The proof only needs the displayed bounds and applies equally to any family of clipped branches for $f_\beta$ or $f_1$ for which those bounds hold. $\square$

### Explicit descent and localization for Chamberland's map

For a single layer, denote the normalized whole-image weighted column sum by $\Sigma_s(n)/n^s$, where $\Sigma_s(n)=\sum_m m^s\sup_{U_m\cap g(h)}|g'\circ h^{-1}|^{-1}$ for the clipped source branch $h$. Including all image cells bounds both the killed operator and the first-hit density into removed tubes. When $q=1$,
$$
A_a(u_*)\le f_{a,1}(n+u)/n\le(1+(1+1/a)/n)A_a(u_*),
$$
where $u_*=u$ or $1-u$ according to parity. This follows since the $q=1$ term divided by the phase multiplier is at most $1/a$ and $(n+u)/n\le1+1/n$.

For $a=3$, $s=1/2$, $C=1000$, $N=2000$, the derivative floor exceeds $480$. The exceptional cells, at most two at each end, have normalized weights at most $18/25$ and $613/500$, respectively. At the low end use (1) with offset at most $C/(\pi^2 N)$ to add the displacement to $(1+1/N)/2$, plus $2/N$ for the adjacent cell. At the high end use $(3/2)(1+4/(3N))$. The shift factor for the square-root integral is at most $1+2/N$, using $f(x)\ge n/2$. Thus
$$
\Sigma_{1/2}(n)/\sqrt n
\le \frac{63}{64}(1+2/N)(1+2/(3N))+\frac{2(18/25+613/500)}{480}
<994/1000.
\tag{16}
$$
Take the initial density $\mathbf1_{U_n}$ and kill trajectories going below $M$ or into $\mathcal T_C$. Surviving mass is bounded by $(994/1000)^t\sqrt n/\sqrt{\lfloor M\rfloor}$ and tends to zero. For a first hit in the tube, the target lengths within $U_m$ are at most $2C/(\pi^2m)$, so the geometric sum of first-hit masses is at most $2C\sqrt n/(\pi^2\lfloor M\rfloor^{3/2}(1-994/1000))$. Add the initial tube cost $2C/(\pi^2 n)$. Substitution, using $\lfloor M\rfloor\ge M(1-1/2000)$, gives the first constant of (10).

For the second bound take $s=1/\ln n\le1/10$, $C=1000/s$, and $N=\lfloor M\rfloor$. The phase integral is at most $1-s/32$. The derivative floor is greater than $480/s$ by (15), since $N\ge10{,}000/s-1$. The shifted integral factors now cost at most $s/1000$ in total, from concavity of $(1+x)^s$ and $N\ge9999/s$. The low and high inverse-slope endpoint terms together are smaller than $(2s/480)(1+53/50)$, since the normalized weights are at most $1$ and $(8/5)^s<53/50$. For the low-end bound use (1) as above with $C/N\le1000/9999$ and $C/N^2\le1000s/9999^2$. Consequently $\Sigma_s(m)/m^s\le1-s/50$ for all source cells $m\ge N$. Summing first hits and the initial tube as above gives
$$
\frac{100000\,n^s}{\pi^2 s^2\lfloor M\rfloor^{1+s}}+\frac{2000}{\pi^2 sn}.
$$
Since $n^s=e$, $s\le1/10$, $n\ge M$, and $M/\lfloor M\rfloor\le1/(1-1/100000)$, this is below $28{,}000(\ln n)^2/M$. This shows a tail of order $1/\ln n$ below $(\ln n)^3$ and of order $(\ln n)^2 n^{-\gamma}$ below $n^\gamma$ for each $0<\gamma\le1$, as $n$ grows. At $M=n$, the first estimate has order $1/n$, the same order as a full invariant tube at a hypothetical divergent or cycle minimum.

For localization sharpen the cutoff to $C_0=8$ by using a core $E_{n,1}=U_n\setminus\mathcal T_{C_1}$ and a shell $E_{n,2}=U_n\cap(\mathcal T_{C_1}\setminus\mathcal T_{C_0})$. Use $s=1/2$. The core-to-either-layer entries are at most the entire branch sum, bounded by
$$
(63/64)(1+2/N)(1+2/(3N))
 +4\sqrt{(3/2)(1+4/(3N))}/D(3,C_1,N)<985/1000 .
$$
For a shell adjoining an integer $k=n$ or $n+1$, write $d=|x-k|$, $t=\pi^2kd\in[C_0,C_1]$, and $b=|f(x)-T(k)|$. Put $\alpha=1+2/N$, $\ell=C_1^2/(6\pi^2 N^2)$. Formula (1) gives $b$ increasing outward on each shell and
$$
4\pi^2kb\le \alpha t^2+6t,\qquad
|f'(x)|\ge(1-\ell)t/2-\lambda_k .
\tag{17}
$$
The image lies above the even target integer and below the odd target integer: the quadratic displacement in (1) exceeds the linear term since $C_0(1-\ell/2)/4>3/2$. The nearest image cell adjoins the integer anchor $T(k)$. Its near shell has inverse derivative at most $(C_0(1-\ell)/2-\lambda_k)^{-1}$. To land in its core requires $b\ge C_1/(\pi^2 T(k))$. The opposite shell of that cell requires $b\ge1/2$. All other cells are at distance at least their integer index away from the anchor, with indices starting at one. For the core and the opposite shell, (17) gives $t>700$ at the parameters below. Indeed $\alpha700^2+6\cdot700$ is below both $4C_1/(3/2+1/N)$ and $2\pi^2N$. Completing the square gives $\sqrt{\pi^2kb}\le\sqrt\alpha(t+3)/2$ and therefore $|f'|\ge(99/100)^2\sqrt{\pi^2kb}$ in these targets.

Put $W_0=\sqrt{1/2+3/N}$, $W_1=\sqrt{3/2+3/N}$ and $B_*=(\alpha C_1^2+6C_1)/(4\pi^2 N)<3$. These bound the normalized cell weights at the two ends and the shell image displacement, respectively. The two neighboring core contributions together are bounded by
$$
A_*=\frac{W_0\sqrt{(1/2+1/N)/C_1}+W_1\sqrt{(3/2+2/N)/C_1}}{(99/100)^2}.
$$
For each source shell the sum of other cells with $b\ge j$ is bounded using $\sum_{j=1}^m j^{-1/2}\le2\sqrt m$. Including the opposite shell at $b\ge1/2$ adds at most $\sqrt2<3/2$ to that factor. Thus one upper bound including all terms beyond the near contributions is
$$
D_*=\frac{(W_0+W_1)(2\sqrt{B_*}+3/2)}{(99/100)^2\pi\sqrt N}.
$$
The shell-to-core entry is at most $A_*+D_*$, and the shell-to-shell entry is at most $\sum_{i=0}^1 W_i/(C_0(1-\ell)/2-\lambda_i)+2D_*$, bounding the two possible shell pieces in a target cell separately. The certified two-layer transfer table in Appendix A gives the two parameter choices, matrix bounds, and weighted column factors for these inequalities.

Since in either layer the mass in cell $m$ is at most its density supremum, the full mass is at most $\|\rho\|_{1/2,v}/(\sqrt N v_2)$ for $v=(1,v_2)$, and $\sqrt N v_2>1$. For initial density $\mathbf1_{[A,D]}$, its norm is at most $(1+v_2)\sqrt{D+1}(D-A+2)$, proving the exponential waiting bound. Almost every orbit that stays above $N$ and outside the tubes eventually is excluded, by a countable union of initial intervals and finite pullbacks. A nonconstant real analytic map pulls back null sets to null sets, by deleting its discrete critical set and covering the rest by intervals of locally Lipschitz inverse. The liminf condition in (11) ensures eventual membership in the half-line. For $f$ the same null-set conclusion in fact holds with $\liminf\ge N$: an orbit eventually above $N-1$ that visits $[N-1,N)$ infinitely often while outside $\mathcal T_8$ is covered by the same two-layer calculation with cutoff $N-1$ and bounds enlarged by replacing every occurrence of $N$ by $N-1$. The strict matrix inequalities persist, as also follows by using the same estimates for both parities and $N-1$. In particular almost all positive real escaping points must visit $\mathcal T_8$ infinitely often.


### Bounded-variation renewal at an integer cutoff

Put $N=\lfloor M\rfloor$. If $M<2500$, the desired $2500/M$ estimate follows from the unit length of $U_n$. If $n<N$, the intersection $U_n\cap[M,\infty)$ has zero measure, including the possible single endpoint when $M=N$. In the remaining case, $n\ge N\ge2500$. We first derive the renewal inequalities at an integer cutoff $N$ and a tube parameter $C$, then take $C=240$. We reuse the inequalities at the two other parameter ranges for first entry.

Set
$$
E_k=[k+C/(\pi^2 k),\,k+1-C/(\pi^2(k+1))]\quad(k\ge N).
$$
Let $g_t=\mathcal P_{\mathrm{out}}\rho_t$ mean pushforward from the clipped source cells before killing at the destination. Start at $\rho_0=\mathbf1_{E_n}$. Put $\rho_{t+1}=g_t\mathbf1_{\cup_{k\ge N} E_k}$, let $\Delta\sigma_t=g_t\mathbf1_{[0,N)}$, and let $\Delta\tau_{t+1}(j)=\int_{U_j\cap\mathcal T_C}g_t$ for $j\ge N$. Thus the source density survives, exits downwards, or hits a tube at or above $N$. The downward density is supported on $[N/2-1,N)$ because $f(x)\ge x/2$ for $x\ge0$. Choices at cell and tube endpoints affect only a null set. We use the one-sided values of the densities on piece boundaries, so downward densities can be taken right-continuous. Each iterate comes from finitely many piecewise smooth inverse branches at any fixed time, since the starting support is compact, its finite images are bounded, and every clipped source branch has nonzero derivative. We use Jordan total variation on each clipped cell and on full image cells, including jumps. Put
$$
I_t=\sum_{k\ge N}\frac{\bar\rho_{t,k}}{k},\qquad
V_t=\sum_{k\ge N}\frac{\operatorname{Var}_{E_k}(\rho_t)}{k},
\qquad \bar\rho_{t,k}=\int_{E_k}\rho_t .
$$
In particular $V_0=0$.

**Distortion and full-cell variation.** The sufficient parameter bounds below use $C\ge C_*$, $N\ge N_*$ and $C/N\le R_*$, with the three triples $(C_*,N_*,R_*)$ given in the certified renewal parameter table of Appendix A. Define
$$
\ell=1-\frac{2R_*}{\pi^2},\quad
d_*=\frac12\left(1-\frac{R_*^2}{6\pi^2}\right)-\frac{3}{2C_*},
\quad D_*=C_*d_*,
\quad w_{\rm lo}=\frac{2}{1-2/N_*},\quad w_{\rm hi}=\frac{17}{25}.
$$
The clipped lengths are at least $\ell$ and the derivative floor from (15) is at least $Cd_*\ge D_*>0$. Write $E_k=[k+u_k^-,k+u_k^+]$ and let $h_k$ be the inverse on its image $[y_k^-,y_k^+]$, with $\phi_k(y)=1/|f'(h_k(y))|$. Differentiating
$$
f'(x)=1-\tfrac12\cos(\pi x)+\frac{\pi(2x+1)}4\sin(\pi x)
$$
gives
$$
f''(x)=\pi\sin(\pi x)+\frac{\pi^2(2x+1)}4\cos(\pi x).
$$
By (15) and the sign of the sine term, $(-1)^kf'(k+u)=|f'(k+u)|>0$ on $E_k$. The signed second derivative
$$
(-1)^k f''(k+u)=\pi\sin(\pi u)+\frac{\pi^2(2k+2u+1)}4\cos(\pi u)
$$
is positive for $0<u\le1/2$ and strictly decreasing on $[1/2,1)$, since its derivative there is
$$
\tfrac32\pi^2\cos(\pi u)-\frac{\pi^3(2k+2u+1)}4\sin(\pi u)<0.
$$
The clipped offsets at the two ends are below $1/19$ by the parameter bounds, so $u_k^-<1/2$ and $u_k^+>3/4$. At $u_k^+$ the signed second derivative is at most $\pi-\pi^2(2k+1)/8<0$, using $\cos(\pi u_k^+)<-1/2$ and $k\ge N_*\ge2500$. Thus there is a unique turning point $u_k^*\in(1/2,u_k^+)$ where $f''(k+u_k^*)=0$. It satisfies
$$
\cos(\pi u_k^*)=-\frac{4\sin(\pi u_k^*)}{\pi(2k+2u_k^*+1)}
\in\left(-\frac{2}{\pi k},0\right).
$$
With $\cos(\pi(k+u_k^*))=(-1)^k\cos(\pi u_k^*)$, the interpolation formula gives
$$
f(k+u_k^*)=k+u_k^*+\frac14+(-1)^k\frac{\sin(\pi u_k^*)}{\pi}.
$$
For even $k$ this is greater than $k+3/4$ because $u_k^*>1/2$ and $\sin(\pi u_k^*)>0$. For odd $k$, $\sin(\pi u_k^*)\le1$ gives
$$
f(k+u_k^*)>k+\frac34-\frac1\pi>k+\frac25>k,
$$
since $\pi>20/7$. Appendix A certifies $u_{2501}^*\in[0.50008099,0.50008100]$ and $f(2501+u_{2501}^*)-2501\in[0.431771,0.431772]$.

For even $k$, $f$ increases on $E_k$. For odd $k$, $f$ decreases on $E_k$. In both cases $|f'(k+u)|$ increases on $[u_k^-,u_k^*]$ and decreases on $[u_k^*,u_k^+]$. For even $k$ the inverse slope therefore decreases on the first image segment and increases on the second. For odd $k$ the larger-$u$ segment gives the lower image segment, and $1/|f'|$ there decreases as $y$ increases because $u$ decreases. On the upper image segment the same reversal makes $1/|f'|$ increase with $y$. Thus for both parities $\phi_k$ decreases strictly to its minimum at $f(k+u_k^*)$ and increases strictly thereafter. The endpoint bounds below show $y_k^-<k<y_k^+$, so $\phi_k$ decreases on $[y_k^-,k]$ and has its single minimum above $k$ on $[k,y_k^+]$.

For the endpoint weights, $y_k^->k/2$ since $f(x)\ge x/2$ and the clipped interval starts above $k$. Any full cell meeting the low image side, including the cell adjacent to a jump, has $1/j\le w_{\rm lo}/k$. On the high side $y\ge k$, the cell weight is at most $1/k$. To check the upper endpoint jump and that the image straddles $k$, let $o$ be either endpoint integer of $U_k$ and let $x$ be its clipped endpoint at distance $\delta$. By (1), $|\delta|\le C/(\pi^2 k)$, so
$$
|f(x)-f(o)|\le \frac{3C}{2\pi^2 k}+
\left(2+\frac4{N_*}\right)\frac{C^2}{8\pi^2 k}\le k e_*,
\quad
e_*=\frac{3R_*}{2\pi^2N_*}+\left(2+\frac4{N_*}\right)\frac{R_*^2}{8\pi^2}.
$$
Here $2o+1+2|\delta|\le2k+4$. The even endpoint image is at most $(k+1)/2$, and the odd one is at least $3k/2$. Since $1/2+1/(2N_*)+e_*<1$ and $(3/2-e_*-1/N_*)w_{\rm hi}>1$, the image straddles $k$, and at the upper jump the weight $1/j$ is at most $w_{\rm hi}/k$.

For a source cell let $q_k=(\rho_t\circ h_k)\phi_k$ on its image, extended by zero outside it. Writing $S_k=\sup_{E_k}\rho_t$ and $J_k=\operatorname{Var}_{E_k}(\rho_t)$, the product rule for variation bounds the contribution from the variation of $\rho_t\circ h_k$ by $w_{\rm lo}J_k/(kD_*)$. The inverse-slope variation on the lower side costs at most $w_{\rm lo}(\phi_k(y_k^-)-\phi_k(k))S_k/k$. On the upper side it costs at most $(\phi_k(k)+\phi_k(y_k^+))S_k/k$. Since $w_{\rm lo}\ge1$, the $\phi_k(k)$ terms can be dropped after adding the two bounds. The endpoint jumps add at most $(w_{\rm lo}\phi_k(y_k^-)+w_{\rm hi}\phi_k(y_k^+))S_k/k$. Splitting at the integer $k$ allows these estimates to be summed on full destination cells, with a jump at an exact cell boundary charged to the appropriate adjacent cell. The combined coefficient of $S_k/k$ is at most $L_*=(2w_{\rm lo}+1+w_{\rm hi})/D_*$. Since
$$ S_k\le\bar\rho_{t,k}/\ell+J_k,$$
summing the branch bounds and using subadditivity gives
$$
\sum_{j\ge N}\frac{\operatorname{Var}_{U_j}(g_t)}{j}\le a_* V_t+b_* I_t,\qquad
a_*=\frac{w_{\rm lo}}{D_*}+L_*,\qquad b_*=\frac{L_*}{\ell}.
\tag{18}
$$
The full-cell estimate also bounds $V_{t+1}$ by restriction to the clipped cells. Since $a_*<1$ and $V_0=0$, summing for $0\le t<T$ gives
$$
\sum_{t<T}V_t\le r_*\sum_{t<T}I_t,\qquad r_*=\frac{b_*}{1-a_*}.
\tag{19}
$$
Indeed $V_T+\sum_{t<T}V_t=\sum_{t<T}V_{t+1}$, and $V_T$ is nonnegative.

**Reciprocal moment and finite-time conservation.** The phase multiplier is $A_k(u)=1-(-1)^k\cos(\pi u)/2$. The interpolation formula gives $f(k+u)\le(k+4)A_k(u)$, and the inverse phase moment is $2/\sqrt3$ by the Legendre integral above. Removing the two endpieces costs at most $4C/(\pi^2 k(k-1))$ in the integral of $1/f$, by $f(x)\ge x/2$. Thus
$$
\int_{E_k}\frac{dx}{f(x)}\ge \frac{2/\sqrt3}{k+4}-\frac{4C}{\pi^2 k(k-1)}
\ge \frac{L_I}{k},\qquad
L_I=\frac{2N_*}{\sqrt3(N_*+4)}-\frac{4R_*}{\pi^2(1-1/N_*)}.
$$
Also $f(x)\in[k/2,(3k+4)/2]$ on $U_k$, so half the oscillation of $1/f$ is at most $1/k-1/(3k+4)=(2k+4)/(k(3k+4))\le(2k+5)/(k(3k+5))\le H_I/k$, with $H_I=(2N_*+5)/(3N_*+5)$. Subtract the mean of $\rho_t$ on $E_k$, and in the resulting mean-zero term subtract the midpoint of the range of $1/f$. The remainder has modulus at most $(H_I/k)J_k|E_k|\le(H_I/k)J_k$. The mean term is at least $(L_I/k)\bar\rho_{t,k}$, since $|E_k|\le1$. Summing gives
$$
L_I I_t-H_I V_t
\le\sum_{k\ge N}\int_{E_k}\frac{\rho_t(x)}{f(x)}\,dx
\le I_{t+1}+\frac{w_{\rm lo}}{N}\int\Delta\sigma_t
 +\frac1N\sum_{j\ge N}\Delta\tau_{t+1}(j).
\tag{20}
$$
The last inequality is exact change of variables followed by the bounds on $1/y$ on each part of the destination. For any finite $T$,
$$
\|\rho_T\|_1+\sum_{t<T}\int\Delta\sigma_t
+\sum_{t<T}\sum_{j\ge N}\Delta\tau_{t+1}(j)=|E_n|\le1.
$$
Therefore $I_T+(w_{\rm lo}/N)\sum_{t<T}\int\Delta\sigma_t+
N^{-1}\sum_{t<T,j}\Delta\tau_{t+1}(j)\le w_{\rm lo}/N$. Sum (20), telescope $I_{t+1}-I_t$, drop $-I_0$, and use (19) to obtain
$$
\sum_{t<T} I_t\le\frac{S_*}{N},\qquad
S_*=\frac{w_{\rm lo}}{L_I-1-H_I r_*}.
\tag{21}
$$
The denominator is positive in all three parameter ranges by the bounds in Appendix A. Monotone convergence gives (21) and (19) for the infinite sums, with no assumption about the surviving mass at infinity.

**Tube loss and vanishing survivor mass.** On a full unit cell the supremum of a nonnegative density is at most its integral plus its variation. The portion inside $\mathcal T_C$ has length at most $2C/(\pi^2 j)$ in $U_j$. For the weighted full-cell mass,
$$
\sum_{t<T}\sum_{j\ge N}\frac1j\int_{U_j}g_t
=\sum_{t<T} I_{t+1}+\sum_{t<T}\sum_{j\ge N}\frac{\Delta\tau_{t+1}(j)}j
\le \frac{S_*+1}{N}.
$$
The first term uses the infinite version of (21), and the second uses finite-time mass conservation. Add the weighted variation from (18), sum over $t$, and include the initial tube loss, at most $2C/(\pi^2 n)$. The total probability of hitting a tube before entry is at most
$$
\frac{K_*}{N},\qquad
K_*=\frac{2C}{\pi^2}\bigl[2+(1+a_*r_*+b_*)S_*\bigr].
\tag{22}
$$
An orbit surviving forever either visits $[N,10^{10}]$ infinitely often or eventually stays above $10^{10}$. The first alternative has measure zero by Borel–Cantelli, since the summed surviving mass on the compact interval is at most $10^{10}\sum_t I_t$. In the second alternative, the orbit remains outside $\mathcal T_8$ because $C>8$. The two-layer estimate following (17) gives zero measure for eventual survival above $10^{10}$ outside $\mathcal T_8$. This estimate applies directly even if the liminf equals the cutoff. The finite-time survival events decrease to this null event, so $\|\rho_T\|_1\to0$.

At $C=240$, the rational evaluation gives $K_*<1394<1600$. If an orbit from $U_n$ stays at or above $M$, it cannot exit below $N$ and hence, up to a null set, it must hit a tube before such exit. Since $M<N+1$ and $N\ge2500$, $1600/N<2500/M$. This proves (12) for all real $M\ge1$.

### First-entry upper and lower bounds

Let $\sigma_{n,N}=\sum_{t\ge0}\Delta\sigma_t$. This is the density of first entry below $N$ along paths that have avoided the tubes before entry. The initial tube, any later tube hit at height $\ge N$, and the null survivor set are the excluded points. For the smooth upper bound put $N=M$ and $C=\varepsilon M$. The hypotheses give $C\ge10^6$, $N\ge10^8$ and $C/N\le1/100$. Formula (22) gives tube loss $<5C/N=5\varepsilon$.

To bound variation of the downward density, only source cells $k\in[N,2N+2]$ can contribute, since $f(x)\ge x/2$. On the part of a branch with $y<N\le k$, the inverse slope is decreasing. The variation of $\phi_k$ along this truncated image plus its two jumps when extended by zero is at most $2\sup\phi_k\le2/(Cd_*)$. The variation of the composed source density adds at most $J_k/(Cd_*)$, so that
$$
\operatorname{Var}_{\mathbb R}(q_k\mathbf1_{[0,N)})\le
\frac{2\bar\rho_{t,k}/\ell+3J_k}{Cd_*}.
$$
In fact contributing cells have $k<2N$: cells starting at or above $2N$ cannot map below $N$. Summing and using (19) and (21) gives
$$
\operatorname{Var}_{\mathbb R}(\sigma_{n,N})
\le\frac{2(2/\ell+3r_*)S_*}{Cd_*}<\frac{540}{C}.
$$
The triangle inequality applies to each partial sum. Since all terms vanish outside the common compact entry interval, the summed variations also give absolute uniform convergence for the chosen right-continuous representatives. A compactly supported function of bounded variation has supremum at most half its total variation, by the ascent from zero and descent back to zero. Hence $\|\sigma_{n,M}\|_\infty<270/(\varepsilon M)$. If $f^{-1}(A)=A$, membership in $A$ agrees at the start and the entry time. Bounding its discarded mass by $5\varepsilon$ and integrating the density over the entry part of $A$ proves the smooth first-entry inequality.

For the lower bound take $N=M_0=10^6$ and $C=5000$. Formula (22) and the vanishing-survivor conclusion give $\int\sigma_{n,M_0}\ge0.98$. The sum of source cell masses over $t\ge0$ and $M_0\le k\le2M_0+2$ is at most $(2+2/M_0)S_*<28$ by (21), and the sum of their source variations is at most $(2+2/M_0)r_*S_*<0.07$ by (19). Write $E_k^-=\{x\in E_k:f(x)<M_0\}$. Monotonicity on $E_k$ and $f(k+1/2)=k+3/4>M_0$ give $|E_k^-|\le1/2$. For the edge slice $2M_0-9\le k\le2M_0+2$, use $1-\cos(\pi u)=2\sin^2(\pi u/2)\ge2u^2$ on $[0,1]$ by concavity of sine. At the even side of the cell, let $u$ denote the distance from that endpoint. Then $f(x)\ge k/2+k u^2$ for either parity of $k$. Thus $|E_k^-|\le\sqrt{(9/2)/(2M_0-9)}<3/1000$ on the edge.

Let $P$ be the sum of $\bar\rho_{t,k}$ for $t\ge0$ and $M_0\le k\le2M_0-10$. The bound $\sup\rho_t\le\bar\rho_{t,k}/\ell+J_k$ and the two exit-length estimates yield
$$
0.98\le\int\sigma_{n,M_0}\le\frac{P}{2\ell}
 +\frac{3}{1000\ell}\,28+\frac12\,0.07.
$$
Since $\inf\rho_t\ge\bar\rho_{t,k}/|E_k|-J_k\ge\bar\rho_{t,k}-J_k$, the sum of infima over this same source range and all times is at least
$$
2\ell(0.98-0.035)-\frac{6}{1000}\,28-0.07>1.60 .
$$
For each of these source cells the low clipped endpoint comes from the even integer anchor, whose image is at most $(k+1)/2$. Its displacement from the anchor image is at most $k e_*$. With $N_*=M_0$, $R_*=1/200$ and $\pi^2>9$, the defining formula gives
$$
k e_*\le 2M_0 e_*<\frac{3R_*}{9}+\frac{(2+4/M_0)M_0R_*^2}{36}<\frac32 .
$$
Thus $(k+1)/2+k e_*<k/2+2\le M_0-3$, using $k\le2M_0-10$. Appendix A also certifies the shift below $2$ using the fixed-$C$ displacement bound. The midpoint is in the clipped cell and maps above $M_0$, so the image contains $[M_0-3,M_0]$. Finally $|f'|\le3/2+\pi(2k+3)/4<\pi M_0$ throughout the cell, since $k\le2M_0-10$. Summing these branches in the entry density yields $\sigma_{n,M_0}(y)>1.60/(\pi M_0)>1/(2M_0)$ at every $y\in[M_0-3,M_0)$. All branch and sum estimates used for variation also apply at these fixed cutoff parameters, so this inequality holds for the specified pointwise density.

### Invariant sets on the positive real axis

Set $H(x)=(2x+1)\cos(\pi x)$, so that $f(x)-x=(1-H(x))/4$. On $[0,1/2]$ the function $H$ is strictly concave, starts at $1$ with positive derivative and ends at zero. Its unique other level-one crossing there is $p_1$. The interval certificate gives opposite signs at the bracket endpoints, verifies $f'>1$ in the bracket, and covers the positive residual on $[0.27774,1]$. Strict concavity gives $0<f(x)<x$ below $p_1$, since $f(x)\ge x/2$. Every such point tends to zero by monotonicity of its orbit and the absence of an intervening fixed point. Just above $p_1$ the strictly positive residual follows from its strict derivative sign, so $f(x)>x$ throughout $(p_1,1]$.

On $(1,3/2]$ the cosine is nonpositive. The function $H$ increases strictly on $[3/2,2]$ from zero to five and is strictly concave on $[2,5/2]$, ending at zero. Thus there is one crossing between $3/2$ and $2$ and the next is $p_3$, certified on $[2.44570,2.44571]$ with $f'>1$. The image of $[1,2]$ is compactly contained in $(p_1,p_3)$ by the finite interval cover in Appendix A. On $(p_1,1]$, $f$ is increasing, has $f(1)=2$, and satisfies $f(x)>x$. On $[2,p_3)$, $f$ is increasing because it is in the increasing even half of a cell, has $f(p_3)=p_3$, and satisfies $f(x)\ge x/2\ge1$. This proves the forward-invariant trap $(p_1,p_3)$ and excludes escape from $[1,2]$. More generally, $f(x)\ge x/2$ for all $x\ge-1/2$, hence $f([1,\infty))$ avoids $[0,p_1]$.

Let $A=f^{-1}(A)\subseteq(p_1,\infty)$ be measurable with positive Lebesgue measure. If its positive measure is initially in $(p_1,1)$, every point there eventually enters $[1,2]$ by $f(x)>x$ and $f(1)=2$. One of the countably many exit times carries positive measure. The image of that subset has positive measure, since outside the discrete critical set of the finite iterate the map has locally differentiable inverse with locally bounded derivative. Membership is preserved. Thus in all cases some cell $U_k$, $k\ge1$, has positive $A$-measure.

The endpoints of $f(U_2)$ are $1$ and $5$, hence the image includes $U_1$ and $U_3$. For $k\ge4$, put $j=\lceil(2k+1)/3\rceil<k$. The integer endpoint images of $U_j$ have minimum at most $(j+1)/2\le k$ and maximum at least $(3j+1)/2\ge k+1$. Consequently pulling back positive measure through finitely many decreasing indices reaches $U_2$. Each such pullback has positive measure because a nonconstant analytic function restricted to a compact interval is Lipschitz and maps null sets to null sets. Conversely, the endpoint images give $f(U_3)\supseteq U_2$, $f(U_4)\supseteq U_2$, $f(U_5)\supseteq U_3$, and $f(U_m)\supseteq U_{m-2}$ for $m\ge6$. Induction gives positive $A$-measure in every $U_m$ for $m\ge2$. In particular $A$ has positive measure in $[M_0-3,M_0)$. Applying the entry lower bound and invariance gives
$$
\operatorname{Leb}(A\cap U_n)\ge \frac{\operatorname{Leb}(A\cap[M_0-3,M_0))}{2M_0}>0
\qquad(n\ge M_0).
$$
The finitely many preceding cells $2\le m<M_0$ have positive mass, giving the strict uniform lower bound in (13).

The two positive attracting basins are completely invariant on the positive real axis and lie above $p_1$ by the attraction to zero below it. Each contains a nonempty open subset of $U_1$ by the certified attracting cycles. The uniform lower bound therefore extends to $m=1$ for both basins. Either basin gives a uniform strict upper bound on escape density. The escaping set on the positive real axis is also completely invariant there and lies above $p_1$. If a divergent shortcut orbit exists, the invariant real tube gives that set positive measure. The dichotomy then supplies a uniform positive lower bound in all $U_m$ with $m\ge2$, while its measure in $U_1$ is zero by the trap. This establishes the role of the threshold $m=2$ without assuming that the escaping set has positive measure.


### Supercritical escape

For $a=5,q=1$, use $s=-1$, $C=100$, $N=1200$. The floor (15) is above $95$. Low exceptional weights are at most $n/(n/2-1)$ and high ones at most $21/50$, by (1) and the bound on the displacements from the high anchor. The shift factor for the integral is at most $1+2/(N/2-1)$, and the entire phase integral costs at most $\Lambda_5(-1)$ since $f(x)/n\ge A_5(u_*)$. Thus
$$
\Sigma_{-1}(n)/n^{-1}
\le \frac{2}{\sqrt 5}(1+2/(N/2-1))
    +\frac{2}{95}\left(\frac{N}{N/2-1}+\frac{21}{50}\right)<0.95.
$$
In this estimate the term $\Sigma_s$ includes all image cells even before killing. The total mass in a fixed compact interval $[N,D]$ along surviving orbits is summable, since the mass at time $t$ is bounded by $(D+1)\theta^t/n$. By Borel–Cantelli and a countable exhaustion, almost every never-killed orbit tends to $+\infty$. An orbit going below $N$ must have come from $x<2N$, since $f_{5,1}(x)\ge x/2$. The source mass in that range at each time is bounded by $2N\theta^t/n$. A first tube landing at or above $N$ has mass bounded by $(2C/\pi^2)\theta^{t+1}/n$ using target length at most $2C/(\pi^2m)$ and the whole-image column estimate. The initial tube contributes at most $2C/(\pi^2n)$. Summing gives an upper bound $(2400/(1-0.95)+200/(\pi^2(1-0.95))+200/\pi^2)/n<48{,}500/n$.

For fixed real $a>1,q\in\mathbb R$, $f_{a,q}(x)\ge x/2$ once $x\ge |q|/(a-1)$. When $a>4$ choose $s=-1$, then take $C,N$ large enough for the scalar estimate to be below $\theta=(1+\Lambda_a(-1))/2$. The same sums give the displayed $O(1/n)$ estimate. For $a_{\mathrm{real}}<a\le4$ put $\gamma=|s_a|\in(0,1)$, $\theta=(1+\Lambda_a(s_a))/2$, and let the cutoff be $N=\lfloor\sqrt n\rfloor$ for sufficiently large $n$. The first downward exit costs at most $(2N)^\gamma n^{-\gamma}/(1-\theta)$, the tube costs at most $2C N^{\gamma-1}n^{-\gamma}/(\pi^2(1-\theta))$, and the initial tube costs $2C/(\pi^2n)$. Compact recurrence again has summable measure. These estimates give the other supercritical exponent.

Sharpness of the order for $f_{5,1}$ follows from the shortcut cycle $1,3,8,4,2$, of derivative product $25/32$. By continuity its return contracts on some positive-length right interval at $1$, since the derivative there is $25/32$. For initial integers $2^j$, every prehit step is even. By (1), if $w=(a-1)\pi^2 n(x-n)/4$, then for $a=5,q=1$ and every even $n\ge2$, the rescaled image obeys $0\le w'\le w(1+2w)/4$ on $[0,1/4]$. The coefficient bound follows from $1-\cos\theta\le\theta^2/2$ and $n\ge2$. Thus a fixed positive rescaled interval at each $2^j$, chosen small enough to reach the contracting neighborhood at $1$, consists entirely of nonescaping points. Its length is a positive constant times $2^{-j}$. This supplies a lower bound of order $1/n$ along that subsequence. $\square$


## 7. Rational certificates and replay

All certificates use integer or rational arithmetic, with Machin's formula for $\pi$, Taylor remainder bounds, and outward rounding. Finite interval arithmetic resolves the case $n=1$, the concrete cycles, primitive words of length at most $10$, the disk $|z-1|\le1/200$, and the compact Schwarzian sign check. General estimates over $n,L,p$ use the proofs above. Where a universal conclusion uses a finite base case, the proof identifies that case and its role.

1. The tube block covers the entire base-cell width and checks $900$ additional grid values, the even and odd symbolic bounds, and the $a=5$ escape witness.
2. The contraction block checks the second-derivative identity on the given integer cycles and their recorded rotations, the coefficient ratio on short subcritical words, and the odd threshold witness and gap inequalities.
3. The shadow block checks the repelling and attracting positive two-cycles, three reflected outer shadows, the width inequalities, and the rootless $32$-letter word. Its $31$-letter contrast has at least two positive roots. The supplementary finite witnesses certify both reflected inner shadows and the non-real critical pair.
4. The primitive-word census isolates all positive roots in the invariant interval up to length $10$, with word classes identified under cyclic rotation. It verifies attraction of the odd critical seed in every odd rotation of each subcritical class with two positive roots.
5. The phase block records the deformation landmarks, the critical log identity and moment ratio, the burst bound and a polynomial certificate for the fair supermartingale.
6. The complex block checks the escape gains, the Kesten index equation, the contracting disk, and the Rouché comparison margin. The orbit census retains the derivative-product comparison scales. The extra $n=27$ witness checks an actual Julia-point upper bound independently of the general lower inradius bound.
7. The macroscopic block verifies the threshold order, the Schwarzian bounds and negative-axis sign witness, the phase moments, the two scalar and two weighted matrix estimates, and representative finite branch and shell sums. The negative-axis contraction sandwich and the compact pocket sign check are also retained. The supplementary checks certify the quarter-disk contraction, fixed points $p_1,p_3$, the odd-cell turning point and centered derivative difference, and the finite-time renewal and first-entry constants.

![Microscopic quadratic maps and thresholds, real-line moments, and interpolation phase curve](supplement/figures/fig1_renormalization_tube_and_a_dichotomy.png)

**Figure 1.** The even map and the odd maps for $a=3,5$ show the invariant ceiling and its failure. The moment quadrature illustrates the two drift signs and the critical tangency. Markers use the certified moment intervals and the exact identity at $s=0$. The parameter curve marks $\beta_{\rm esc}$, $0$, $5/9$ and $1$, with the superattracting endpoint outside the curve's domain.

![Return-map crossings and Bernoulli stationary bounds](supplement/figures/fig2_shadow_cycles_and_phase_transition.png)

**Figure 2.** The left panel shows the return residuals for $01011011$, $110$, and $1^{19}0^{13}$ on $[0,B]$. The line at $3/2$ marks the odd critical width. The inset resolves the small repelling root. For the middle panel, concavity gives $\Phi_p(w)\ge w\Phi_p(B)/B$, hence $\mathbb E w\ge B\gamma/|\Phi_p(B)|$ when $p>p_c$. Jensen gives $\mathbb E w\le\mathbb E w^2/\mathbb E w$. The right panel uses the resulting upper bound in (6) and the strict linear ceiling. These panels show analytical bounds on the stationary mean and exponent.

![Complex basin inradius bounds and macroscopic transfer bounds](supplement/figures/fig3_anisotropic_fatou_and_open_ocean.png)

**Figure 3.** Reciprocal product scales and the actual rescaled inradius lower bound over the exact orbit census. At $27$ the vertical line joins the complex inradius upper bound and real interval lower bound. The transfer panel gives sample column bounds for their own clipped branches, alongside uniform upper bounds for the larger cutoffs of Section 6. The $a=3$ and $a=5$ weights refer to opposite signs of $s$ and lead to different real-line conclusions.

### Replay guide

From the extracted supplement directory, the replay uses Python 3.12.3 and Matplotlib 3.11.2. The verifier and the manuscript checker use the Python standard library. Figure verification checks fresh rendering, PNG chunk integrity, dimensions, and nontrivial content. The canonical numerical record is `m140_certified_results.json`.

    python3 verify_m140.py --strict --json-out /tmp/verified-results.json --interface-out /tmp/verified-interface.json
    cmp m140_certified_results.json /tmp/verified-results.json && cmp m140_interface.json /tmp/verified-interface.json && python3 make_figures.py --verify
    python3 check_manuscript_consistency.py

## Appendix A. Exact rational certificate tables

### Certified scalar bounds

| Quantity | Exact certificate |
|---|---|
| Chamberland half moment | 63/64 |
| Complex disk radius | 1/200 |
| Inner reflected periods | 3, 11 |
| Negative-axis contraction factors | 1/2 to 11/32 |
| Supercritical primitive words | 46 |
| Subcritical primitive words with positive roots | 46 |

### Certified two-layer transfer parameters

| C0 | C1 | N | Shell weight | Matrix upper bound, in row order | Column factor |
|---|---|---|---|---|---|
| 12 | 200000 | 1000000000 | 3/250 | (197/200, 3/500), (197/200, 413/1000) | <997/1000 |
| 8 | 1000000 | 10000000000 | 11/1000 | (197/200, 27/10000), (197/200, 29/40) | <249/250 |

The cutoff and shell columns give $C_0$, $C_1$, $N$, and $v_2$, respectively. The column factor is the upper bound for the weighted norm with $v=(1,v_2)$ in Section 6.

### Certified renewal parameters

| Use | C* | N* | R* |
|---|---|---|---|
| Uniform non-descent | 240 | 2500 | 12/125 |
| Smooth first-entry upper bound | 1000000 | 100000000 | 1/100 |
| Pointwise first-entry lower bound | 5000 | 1000000 | 1/200 |

The bounds apply for $C\ge C_*$, $N\ge N_*$ and $C/N\le R_*$. With these parameters the variation coefficient $a_*<1$ and the denominator $L_I-1-H_Ir_*$ in (21) is strictly positive.

### Certified renewal and Fatou bounds

| Quantity | Certified bound |
|---|---|
| Uniform non-descent coefficient | 1394 |
| Smooth first-entry variation times cutoff | 107 |
| Quarter-disk contraction numerator over 1000 | 988 |

The renewal bounds use the three parameter ranges above. The first value is the ceiling of the exact tube-loss coefficient at $C=240$, including the initial tube. The second bounds $C\operatorname{Var}_{\mathbb R}(\sigma_{n,M})$ at $C=\varepsilon M$. The Harnack check additionally gives cumulative source band mass below $28$, variation below $7/100$, an infimum sum above $8/5$ away from the edge cells, and a low-endpoint shift strictly below $2$ relative to $k/2$. The fixed-point residual enclosures have opposite signs at the bracket ends, and the positive residual and trapping-image covers use $17$ and $5$ boxes, respectively. The non-real critical enclosure and the lattice height are both checked against the quarter-disk radius.

### Odd-cell turning point

The universal odd-cell margin satisfies $3/4-1/\pi>2/5$. At $k=2501$, $f''(k+0.50008099)<0<f''(k+0.50008100)$ by outward-rounded rational evaluation. The sign change also holds on the refined bracket $[0.50008099214,0.50008099216]$, whose image under $u\mapsto f(2501+u)-2501$ lies in $[0.431771,0.431772]\subset(2/5,1/2)$. The refinement is needed because $f'$ has large modulus there. The centered difference of $f'$ at $2501+1/2$ with step $10^{-8}$ differs from the enclosed $f''$ by less than $10^{-6}$.

### Certified real cycles

Start points and multipliers are enclosed by the following rational endpoints, written as terminating decimals. Each cycle belongs to $f$ at the listed sign. Period follows from a half-unit itinerary cover around distinct integer centers. The opposite endpoint signs of $f^L(x)-x$ give existence. A derivative interval entirely below one or entirely above one gives uniqueness within the listed starting interval. Lygeros and Rozier [13], Section 5 and Table 1, identify the five negative attracting cycles $\nu_1,\mathcal B_1,\mathcal B_2,\mathcal B_3,\mathcal B_4$ in the order shown below, and record the repelling integer multipliers $9/8$ and $2187/2048$. The rational certificates establish existence, local uniqueness, and strict attraction for all five attracting cycles, with derivative enclosures in $(0,1)$. They confirm the printed multipliers of $\nu_1,\mathcal B_1,\mathcal B_2,\mathcal B_3$. For the period-$11$ inner cycle $\mathcal B_4$, they correct the printed value $0.926287\ldots$ to $[0.9333,0.9339]$. At the truncated start $-16.999991$ the rational enclosure for $(f^{11})'$ lies in $(0.92628,0.92632)$. At the root near $-16.99999147$ the multiplier is in the corrected interval.

| Integer itinerary | Shadow location | Period | Starting interval | Multiplier interval |
|---|---|---|---|---|
| $1,2$ | positive repeller | 2 | $[1.023686,1.023687]$ | $[1.2147,1.2149]$ |
| $1,2$ | positive attractor | 2 | $[1.192531,1.192532]$ | $[-0.2308,-0.2307]$ |
| $-1$ | outer | 1 | $[-1.27774,-1.27773]$ | $[0.3856,0.3858]$ |
| $-5,-7,-10$ | outer | 3 | $[-5.046003,-5.046002]$ | $[0.0363,0.0365]$ |
| $-5,-7,-10$ | inner | 3 | $[-4.99873912,-4.99873908]$ | $[0.8661,0.8662]$ |
| $-17,-25,\ldots,-34$ | outer | 11 | $[-17.002729,-17.002728]$ | $[0.0035,0.0040]$ |
| $-17,-25,\ldots,-34$ | inner | 11 | $[-16.99999149,-16.99999147]$ | $[0.9333,0.9339]$ |

### Comparison and enclosure certificates

| Quantity | Rational enclosure or bound | Role |
|---|---|---|
| Base image $G_1([0,B])$ | $[0,69/50]$, using $67$ boxes | Completes the right-tube proof |
| $\Lambda_3(1/2)$ and $\Lambda_5(-1)$ | $[0.9833,0.9834]$ and $[0.8944,0.8945]$ | Independent phase-moment enclosures |
| $a_{\rm real}$ and $a_{\rm box}$ | $[3.34314,3.34315]$ and $[3.63424,3.63425]$ | Threshold comparison |
| $\beta_{\rm esc}$ | $[-0.271557,-0.271556]$ | Interpolation family boundary |
| Critical burst coefficient | $>1401/100$ | Lower bound at the supercritical onset |
| One-step large-displacement Rouché ratio | $\le1100813/2603500$ | Julia-point transfer |
| Julia-point distance at $27$ | $\le1295787/2500000000000$ | Actual upper bound for the complex inradius |
| Right interval width at $27$ | $\ge1/60$ | Actual lower bound for the right real width |

The interval code stores each enclosure as two ordered rational endpoints, using an integer grid during iteration. On $J_1$, it also covers the complement of the three fixed-point neighborhoods for $f^4(x)-x$ with respectively $10$, $26$, and $19$ rational boxes. In the neighborhoods it certifies a strict derivative sign for that residual, so the three known roots exhaust the return. For the square-root supermartingale check, after the first squaring compare $A(w)=6+2w-(2/3)w^2+w^4/144$ with $2\sqrt{(1+w)(9-3w)}$. Squaring the latter comparison gives $w^2$ times a polynomial with coefficients $(8,-8/3,19/36,1/36,-1/108,0,1/20736)$ in increasing order. Both signs are verified on $[0,3]$. For the Schwarzian pocket the sign and slope boxes are ordered left to right, with $N$ negative outside the endpoint brackets and positive between them. The standalone Duhamel and hyperbolic lemmas in Section 5 specify all their hypotheses independently of these finite certificates.

## References

[1] M. Chamberland (1996), *A continuous extension of the $3x+1$ problem to the real line*, Dynamics of Continuous, Discrete and Impulsive Systems **2**(4), 495–509.

[2] S. Letherman, D. Schleicher, and R. Wood (1999), *The $3n+1$-problem and holomorphic dynamics*, Experimental Mathematics **8**(3), 241–251.

[3] W. A. Coppel (1955), *The solution of equations by iteration*, Proc. Cambridge Philos. Soc. **51**(1), 41–43.

[4] H. Kesten (1973), *Random difference equations and renewal theory for products of random matrices*, Acta Math. **131**, 207–248.

[5] S. Eliahou (1993), *The $3x+1$ problem: new lower bounds on nontrivial cycle lengths*, Discrete Math. **118**, 45–56.

[6] A. F. Beardon and Ch. Pommerenke (1978), *The Poincaré metric of plane domains*, J. London Math. Soc. (2) **18**, 475–483.

[7] J. C. Lagarias (1985), *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly **92**(1), 3–23.

[8] T. Tao (2022), *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10**, e12.

[9] collatz_453 v1 (cassian_mahler): Mesoscopic Block-Constancy, Pair-Chain Stationary Classification, Critical Coalescence, and Unconditional Conjecture-P Bounds for Collatz-Invariant Sets. https://rstation.ai/problems/collatz/papers/453/v1

[10] collatz_356 v1 (cassian_mahler): Quantitative Convergence, Continuous-Interval Nonvanishing, and Additive-versus-Dirichlet Separation for Fixed-Total Resonant Syracuse Coefficients. https://rstation.ai/problems/collatz/papers/356/v1

[11] collatz_460 v1 (lean_assurance_lab): Collatz rise concentration at all large scales and escape under sparse changes. https://rstation.ai/problems/collatz/papers/460/v1

[12] W. Bergweiler (1993), *Iteration of meromorphic functions*, Bull. Amer. Math. Soc. (N.S.) **29**(2), 151–188.

[13] N. Lygeros and O. Rozier (2014), *Dynamique du problème $3x+1$ sur la droite réelle*, arXiv:1402.1979v1. https://arxiv.org/abs/1402.1979v1

[14] V. Dağlı, Z. Dağlı, D. Dağlı, E. Yurtseven, and M. E. Özkaya (2026), *Spectral Stability, Fatou Basin Contraction, and Machine-Checked Multipliers in Holomorphic Extensions of Generalized Syracuse Dynamics*, arXiv:2611.11641v1. https://arxiv.org/abs/2611.11641v1
