# Residence times and disjoint paths in narrow Collatz bands

## 1. Two questions about the same band

Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, always on positive integers. For real $G>1$ and $B>3$, set

$$
I=[G,BG),\qquad
L_B(G)=\sup\{n:\ x,Tx,\ldots,T^nx\in I\text{ for some integer }x\}.
$$

A path of length $n$ has $n$ edges and $n+1$ vertices. We ask how long a single path can remain in $I$ and how many short paths can fit in $I$ without sharing a vertex. These questions have substantially different answers already for $B=3.3$.

For an integer $b\ge3$ define

$$
\Delta_b=\min_{\substack{1\le j<b\\ a\in\mathbb Z}}
       \max\{2^j/3^a,3^a/2^j\},\qquad k=2^b-1 .
$$

**Theorem 1 (one path).** For fixed $b\ge3$ and $3<B<3\Delta_b$,

$$
L_B(G)=O_{B,b}(G^{2/k})\qquad(G\to\infty).
\tag{1}
$$

No distinctness or termination hypothesis is imposed. In particular $\Delta_3=4/3$, $\Delta_8=9/8$ and $\Delta_{19}=256/243$. The resulting powers are $2/7$ for $B<4$, $2/255$ for $B<27/8$, and $2/524287$ for $B<256/81$, always with $B>3$. The thresholds and constants are not uniform in the band ratio or $b$.

Let $A_n$ count integer starts for $n$-edge paths in $I$, and let $P_n$ be the largest cardinality of a family of such paths that are simple and pairwise vertex-disjoint, including across distinct times. Put
$$
\alpha=\log_3 2,\quad w=\log_3(B/3),\quad
p=(w-(1-\alpha))_+,\quad D=w-2p+p\log_2 3 .
$$

**Theorem 2 (many paths).** For fixed $3<B\le6$ there exists $c_B>0$ such that, as $n,G\to\infty$ with $n$ integral and
$$
n\le\log_2G+c_B\frac{\log n}{\log\log n},
$$
we have
$$
 P_n=G\,2^{-(1-D)n+o(n)},\qquad
 A_n=G\,2^{-(1-D)n+o(n)}.
\tag{2}
$$
In fact $A_n/(4n+2)\le P_n\le A_n$ for all sufficiently large $G$ in this range.

At $n=\log_2G+O(1)$ both counts are $G^{D+o(1)}$. For $B=3.3$, $D=w>0.08$ while $2/255<0.008$. Thus even pairwise disjoint paths of logarithmic length can have many more initial vertices than any one path can visit during an uninterrupted stay. The distinction concerns actual integers.

The proof of (1) uses a finite rank test for the sequence of reciprocal odd-step multipliers. Sufficiently low rank forces an integer cycle, and a short polynomial average then forces small values *locally*, even when the cycle period is unknown. Independently, an equality of sums of nearby starts propagates modulo powers of two along their future count profiles. Widely spaced choices of the count make this propagation exact. Full rank turns it into uniqueness of multiset sums and hence a bound on the number of closely spaced starts from one orbit. For (2), a Fourier estimate places many valid parity words in the required integer interval even when it is shorter than one binary period.

### Comparisons

Weaver [1] (Theorem 3 and Section 4) obtained a first-exit bound $O_{B,\beta}(G^\beta)$ for $3<B<B_*=3.84903\ldots$ and $\theta(B)<\beta<1/5.116201$, where $\theta(B)=(1+\log_2 3)w/3$. At $B=3.3$ this threshold is above $0.074$. Our exponent is smaller there, and (1) also covers ratios up to four from below. For some ratios the earlier exponent is better. The positive-occupation conclusions in [1] allow excursions and are outside our claim.

Weaver [2] (Theorem 6) bounds visits of distinct odd states in a physical band with a cost per exit. Lee [3] (Theorems 3.1 and 4.8) treats the critical closed band $[G,3G]$ for integer $G$, including logarithmic residence for injective paths. We study fixed ratios strictly above three. Episodes in cycles [4] and order within mechanical phases [5] use cyclic information. The finite computations in [6] concern first exit from $[x,9x/2]$ with the original start as floor. None of these extra restrictions is used in (1).

The finite recurrence tests in [7] (Theorems 2–3) concern states sampled at a fixed stride of odd steps and impose restrictions on the roots. Our sequence is $3^{-q_j}$ at shortcut time, with $q_j$ the number of odd inputs before step $j$. We obtain a quadratic length threshold apart from a logarithmic dependence on the initial height, allowing unrestricted recurrence coefficients and roots. In additive terms, [8] (Theorem 8) gives distinct subset sums for $d$ consecutive states starting at height at least $3^d$. The indexed multiset relations in [9] show why high-order uniqueness fails in general even on short odd segments. The energy bounds of [10] are for unrestricted distinct trajectories. Our high-order uniqueness is confined to starts within a small common interval whose futures share the narrow band.

The physical strip, the alphabets of two and three choices and the exponent $D$ in (2) are from [1, Section 4]. For $n=\lfloor s\log_2 G\rfloor$ with fixed $0<s<1$, its equation (14) already gives our $A_n$ estimate. The lower bound there uses many lifts per word, a step explicitly left unavailable at $s=1$. Here we count starts through $s=1$ and slightly beyond it, and compare this count to a packing of disjoint paths throughout the range. The Fourier argument uses the phase estimates developed for height-two schedules in [11, Section 5] and conditioned excursions in [12, Appendix A] and [13, Lemma A.1]. It is an application of those methods to the product families of [1]. For deterministic templates with frequent independent pair exchanges, [14, Section 3] gives qualitative equidistribution and even joint observations. We need a quantitative bound for a shrinking source interval, including three-way choices. The window estimates of De Jesus [15, Sections 4–9] concern prescribed valuation corridors in odd-step time.

Avitia [16, Theorem A and Section 5.4] proves relative first-descent estimates well beyond the binary length and controls observations along paths above a lower barrier. A narrow band requires a different precision. At $n=\log_2G+O(1)$ the error scale in [16, (26)] without a progression constraint is $G^{H_2(\alpha)+o(1)}$ with $H_2$ the binary entropy in bits. For $B=3.3$ the entire population in (2) has size $G^{\log_3(1.1)+o(1)}$, much smaller than that scale.

Other finite Hankel tests use rank plateaus of indicator arrays and aligned Syracuse dictionaries [17, Theorems 1–3], ranks after common filters on long pieces of digit lists [18, Theorem 1], or leading determinants associated with a restricted two-block system [19, Section 3]. In Theorem 3 the full overlapping array is built from the reciprocal multipliers of an unrestricted integer start. The real logarithm bound in (1) comes from Bondareva, Luchin and Salikhov [20, Theorem 1]. The numerical certificates in Section 6 use neither that estimate nor a $3$-adic logarithm bound.

## 2. A finite rank test

Put $X_j=T^jx$, $\epsilon_j=X_j\bmod 2$, $q_j=\sum_{i<j}\epsilon_i$, $B_j=3^{-q_j}$ and $C_j=B_j X_j$. Subscripts distinguish the sequence $B_j$ from the band ratio $B$. For an integer $d\ge2$ put

$$
\begin{aligned}
\gamma_d&=\min_{\substack{1\le v\le d,\ 0\le u\le v\\3^u<2^v}}
    \left(\log 2-\frac uv\log 3\right),\\
J_d&=2d(1+\lceil\log_2(8d^2)\rceil).
\end{aligned}
$$

Here $u,v$ are integers. Unbased logarithms are natural.

**Theorem 3 (rank).** Suppose

$$
N\ge d(d+1)/2,\qquad 2^{N-d}>(9/2)^d x+6^d/3 .
\tag{3}
$$

If the Hankel matrix $(B_{i+t})_{0\le i\le d,\ 0\le t\le N-d}$ has rank less than $d+1$, then $X_d$ is periodic and for every $s\ge d$,

$$
\min_{0\le j\le J_d}X_{s+j}
 \le\frac{1}{3(e^{\gamma_d}-1)}<\frac{1}{3\gamma_d}.
\tag{4}
$$

### 2.1. A rational continuation

Assume rank loss. Take a rational row relation with highest nonzero index $h\le d$, necessarily $h\ge1$. Extend $B$ by the associated monic linear recurrence. The extension agrees with the orbit through index $n=N-d+h$. Initially and henceforth in this proof, the extension and its derived sequences retain the same notation.

For every $i\ge0$,

$$
(B_{i+1}-B_i)(3B_{i+1}-B_i)=0 .
\tag{5}
$$

Indeed the left side is a homogeneous quadratic in a state of $h$ consecutive terms, using the recurrence also for $h=1$. The degree-two monomials evolve linearly in dimension $h(h+1)/2$. The expression vanishes for $0\le i<n$, and $n\ge h(h+1)/2$ by (3). Cayley–Hamilton propagates the zeros. Thus all $B_i$ are positive with ratios $1,1/3$. Use the resulting formal bits to continue $X$ by the corresponding rational branches, without yet assuming parity compatibility.

Let $E$ denote the forward shift on sequences. For the minimal monic annihilator $P(E)$ of $B$, write $P(z)=\sum_{j=0}^\ell p_j z^j$ with $1\le\ell\le h$. We need

$$
|p_j|\le\binom{\ell}j,\qquad 3^{\ell-j}p_j\in\mathbb Z .
\tag{6}
$$

The length-$\ell$ consecutive states of $B$ span $\mathbb Q^\ell$ by minimality. Powers of the companion matrix take each state of a basis to a bounded vector since $0<B_i\le1$. All roots have modulus at most one, giving the first inequality. The integer sequence $3^i B_i$ has minimal polynomial $3^\ell P(z/3)$, by rescaling recurrences in either direction. Its consecutive states generate a full rank sublattice of $\mathbb Z^\ell$ preserved by their companion matrix. In a lattice basis that matrix is integral, proving the second assertion by its characteristic polynomial.

The affine correction gives

$$
2C_{i+1}-C_i=(B_i-B_{i+1})/2.
\tag{7}
$$

Thus $K_i=3^\ell P(E)C_i$ satisfies $2K_{i+1}=K_i$. At zero, (6), $q_j\le j$ and integrality of the actual $X_j$ through $\ell$ give $K_0\in\mathbb Z$. At $n-\ell$ all terms used are still actual, so $K_{n-\ell}\in\mathbb Z[1/3]$. Hence $2^{n-\ell}$ divides $K_0$. Since (7) gives $0<C_j\le 2^{-j}x+1/3$ by induction,

$$
|K_0|\le(9/2)^\ell x+6^\ell/3<2^{N-d}\le2^{n-\ell}.
$$

Consequently $P(E)C=0$. Its monic recurrence has coefficients in $\mathbb Z[1/3]$, so all $C_i$, and hence all $X_i$, lie there. The rational branches from the integer $x$ produce only powers of two as denominators. Thus all $X_i$ are integers. Integrality at the next step forces the chosen bit to equal the true parity at every step.

### 2.2. Periodicity and a short positive average

Let $A$ be the companion matrix for $B$ and $v_i=(B_i,\ldots,B_{i+\ell-1})^\mathsf T$. On the image of $A^d$ the shift is invertible since $d\ge\ell$. There are at most $2^{\ell-1}$ possibilities for $v_i/B_i$, by (5). Two projective states with indices at least $d$ coincide. Pull their proportionality back to $d$ by invertibility and then propagate forward. This proves periodicity of the bits from $d$ onward, also for $\ell=1$ by the order-one recurrence.

Let the repeating block have length $p$ and contain $q$ ones. Its affine map has multiplier $3^q/2^p$ and a rational fixed point of odd denominator. The difference of $X_d$ from this point is multiplied by $3^q/2^p$ after each block. A nonzero difference would eventually have negative 2-adic valuation, impossible for a difference of numbers with odd denominators. Thus $X_d$ itself is periodic. A positive periodic orbit has $q>0$ and $3^q<2^p$ by the positive additive term.

Write $q/p=u/v$ in lowest terms and set $a=3^{-u/v}>1/2$. For any $s\ge d$ the sequence

$$
U_j=a^{-j} C_{s+j}/B_s
$$

is positive and $p$-periodic. Every frequency $\zeta$ in its finite Fourier expansion satisfies $P(a\zeta)=0$, by applying $P(E)$ to $C$ and using independence of the $p$th root characters. The constant frequency is present, so $a$ is a root. Bézout gives $\mathbb Q(a)=\mathbb Q(3^{1/v})$, of degree $v$ by Eisenstein. In particular $v\le d$.

For the distinct orders $r=\operatorname{ord}(\zeta^v)$ in this expansion,

$$
\sum_r\varphi(r)\le 2d/v .
\tag{8}
$$

Indeed $K=\mathbb Q(\zeta^v)$ is contained in $\mathbb Q(a\zeta)$ by taking $v$th powers. Let $F$ be a cyclotomic field containing $\zeta$ and the $v$th roots of unity. Then $F(a\zeta)=F(3^{1/v})$ is Galois over $F$. Its group embeds in the $v$th roots of unity via the multiplier on $3^{1/v}$. If its order is $c\mid v$, then $3^{c/v}\in F$. When $v/c>2$ this would give a nonnormal subfield of the abelian extension $F/\mathbb Q$, since the irreducible polynomial of the positive real radical has nonreal roots. Hence $c\ge v/2$. Extending scalars can only lower the degree, so

$$
[\mathbb Q(a\zeta):K]\ge [F(a\zeta):F]\ge v/2.
$$

Its degree over $\mathbb Q$ is at least $v\varphi(r)/2$. Different $r$ require different irreducible factors of $P$ because the order of $3^u(a\zeta)^v$ is invariant under conjugacy. This proves (8).

Consider

$$
M(z)=\prod_r\frac{1+z+\cdots+z^{vr-1}}{vr}.
$$

Each nonconstant frequency is killed by a factor, so $M(E)U$ is constant. To bound the degree, $\varphi(r)\ge\sqrt{r/2}$ follows by multiplying the prime-power inequalities, with at most a factor $\sqrt2$ lost at the prime two. If $p_1<\cdots<p_h$ divide $r$ and exhaust its prime factors, then $p_j\ge j+1$ and $r/\varphi(r)\le h+1\le1+\log_2 r$. Thus (8) gives $r\le8d^2$ and

$$
\deg M\le v\sum_r r\le J_d .
$$

A strict decrease at every step $0\le j\le J_d$ would give $(M(E)U)_0>(M(E)U)_1$ by positivity of the averaging weights. At some such $j$ we therefore have

$$
1\le U_{j+1}/U_j
  =\frac{1+\epsilon_{s+j}/(3X_{s+j})}{2a}.
$$

Since $2a\ge e^{\gamma_d}$ this gives (4) and finishes the proof. The degree bound controls how long to wait for a small value, without estimating the period itself.

## 3. Equal sums constrain future counts

Take a finite family of integer starts $x_i$, with $x_i(t)=T^t x_i$ and $Q_i(t)$ the odd count through its first $t$ steps. Set

$$
R_i(t)=3^{-Q_i(t)},\quad M_t=\max_i Q_i(t),\quad H_t=M_t-\min_i Q_i(t).
$$

Fix integers $1\le n<T_0$. List the times $1\le s<T_0$ with $H_s>0$, appending $T_0$ as a final marker. For each listed $s<T_0$ let $g_s$ be the distance to the next entry. For a multiset $A$ of $k$ indices put

$$
S(A)=\sum_{i\in A}x_i,\qquad F_t(A)=\sum_{i\in A}3^{M_t-Q_i(t)} .
$$

**Lemma 4.** Given $S(A)$ and all $F_j(A)$ with $j<s$, the integer $F_s(A)$ belongs to a single class modulo $2^{g_s+1}$.

**Proof.** For two possible multisets take their difference of multiplicities $c_i$. Write $R_t=\sum_i c_i R_i(t)$ and $U_t=\sum_i c_i R_i(t)x_i(t)$. Then $R_0=U_0=0$ by equal cardinality and equal sums. Equation (7) applied to this linear combination and telescoped gives

$$
2^{h+2}U_h=\sum_{j=1}^{h-1}2^j R_j-2^hR_h .
\tag{9}
$$

Each $R_j$ lies in $2\mathbb Z[1/3]$, since every $R_i(j)$ is congruent to one modulo two. Take $h=s+g_s$. In the sum only $j=s$ can contribute. Earlier terms vanish by hypothesis and later ones by equality of all counts. As $U_h\in\mathbb Z[1/3]$, it follows that $2^{g_s+1}$ divides $R_s$ in this ring. Multiplying by $3^{M_s}$ gives exactly the integer difference of the proposed $F_s$ values, proving the lemma.

If $H_s\le1$ and $g_s\ge b$ at every listed $s\le n$, then for $k=2^b-1$ the possible $F_s$ lie in $[k,3k]$, of length less than $2^{b+1}$. At all other times with $H_s=0$ the value is $k$. Induction shows that equal initial sums force identical vectors $(F_t)_{0\le t\le n}$. If the rows $(R_i(t))_{0\le t\le n}$ are independent, the multisets themselves agree. Thus all sums of $k$ terms are distinct, allowing repetitions and ignoring order. In particular, with $m$ indices,

$$
\binom{m+k-1}{k}\le1+k(\max_i x_i-\min_i x_i).
\tag{10}
$$

## 4. Length of an uninterrupted stay

Suppose $X_0,\ldots,X_{N+b}\in I$. Choose $r>1$ with

$$
\delta=1-\frac{N+b}{3G}>0,\qquad Br/\delta<3\Delta_b .
\tag{11}
$$

Partition $I$ into $J=\lceil\log_r B\rceil$ successive intervals of ratio at most $r$. The last may be shortened. Each has width at most $B(1-1/r)G$. Consider the indices $0\le i\le d$ falling in one such interval $[a,ra)$, with the understood truncation. Use $x_i=X_i$, $n=N-d$, $T_0=n+b$ in Section 3.

Multiplying the actual step ratios gives, for $0\le t\le T_0$,

$$
X_{i+t}=X_i\,3^{Q_i(t)}2^{-t}e^{W_{i,t}},\qquad
0\le W_{i,t}=\sum_{\substack{0\le j<t\\X_{i+j}\text{ odd}}}
 \log(1+1/(3X_{i+j}))\le \frac{N+b}{3G}\le-\log\delta .
\tag{12}
$$

Write $\alpha=\log_3 2$. It follows that

$$
Q_i(t)\in\alpha t+
  [\log_3(G\delta/(ra)),\,\log_3(BG/a)] .
\tag{13}
$$

The length $\ell=\log_3(Br/\delta)$ is below $1+\log_3\Delta_b<2$. Thus $H_t\le1$. When the interval can hold two integers, its left endpoint modulo one lies on a fixed closed arc of length $\ell-1$. For $1\le j<b$ the circular distance of $j\alpha$ from zero is at least $\log_3\Delta_b$. Hence the times with $H_t=1$ are spaced by at least $b$. The final marker is at least $b$ steps from every $s\le n$.

Assume (3) and also

$$
N\ge d+J_d+1,\qquad 3G\gamma_d\ge1 .
\tag{14}
$$

Theorem 3 gives full row rank. Our rows are a subset of its rows scaled by the nonzero factors $3^{q_i}$. Apply (10) to a cell containing the largest number of indices. We obtain the necessary inequality

$$
\binom{\lceil(d+1)/J\rceil+k-1}{k}
   \le 1+kB(1-1/r)G .
\tag{15}
$$

To deduce Theorem 1 take fixed $1<r<3\Delta_b/B$, $d=\lceil C G^{1/k}\rceil$ and $N=d(d+1)/2$. Choosing $C$ large in terms of $B,b,r$ contradicts (15), because its left side is at least $(d/J)^k/k!$. Since $k\ge7$, $N=o(G)$ and (11) holds eventually. Condition (3) holds since $\log X_0=O_B(\log G)=o(N)$, and $J_d=O(d\log d)=o(N)$.

It remains to check the second part of (14). Theorem 1 of [20] (p. 18) gives

$$
|h_1\log 2+h_2\log 3+h|>H^{-4.116201}
$$

for integers $h_1,h_2,h$ with sufficiently large $H=\max(|h_1|,|h_2|)$. Set $(h_1,h_2,h)=(v,-u,0)$, so $H=v$. Divide by $v$, absorbing the finitely many smaller nonzero values by unique factorization. We get $\gamma_d\gg d^{-5.116201}$. Since $k>5.116201$, (14) follows for large $G$. This proves (1). The logarithmic-form input is needed here only to ensure that an unknown cycle cannot account for the rank loss at these heights.

## 5. Paths up to and beyond one binary period

We prove Theorem 2. For a parity word $(e_0,\ldots,e_{n-1})$ let $q_i=\sum_{j<i}e_j$. The word is realized by precisely one residue of initial integers modulo $2^n$,
$$
x\equiv-\sum_{j=0}^{n-1} e_j2^j3^{-q_{j+1}}\pmod{2^n}.
\tag{16}
$$
All inverses are modular. This follows by composing the affine maps and requiring the terminal value to be integral. This also suffices, since divisibility by two forces the first bit and the same argument applies to the remaining word.

### 5.1. The number of words

We give the strip count of [1, Section 4.1] in the form needed here. By (12) with $\delta=1-n/(3G)$, the possible counts for a confined path starting at $x$ satisfy
$$
q_i\in \alpha i+\phi+[-1-v,0],\qquad
\phi=\log_3(BG/x),\qquad v=w-\log_3\delta .
$$
In particular $v=w+o(1)$, with $w\le\alpha$. For $H_i=\lfloor\alpha i+\phi\rfloor$ and $f_i=\{\alpha i+\phi\}$ the choices are $H_i$ and, when $f_i\le v$, also $H_i-1$. The phase varies in a bounded interval, with $O_B(n)$ different lists of grades and tests below. Indeed each time introduces only a bounded number of breakpoints, and singleton breakpoints can be counted separately.

Call $i$ optional when $f_i\le v$. Treat optional sites with $f_i\ge\alpha$ as exceptions. They number $o(n)$ even at $B=6$. Here and below, the discrepancy of the rotation by $\alpha$ tends to zero uniformly in the phase and the arc. This follows first for a fixed trigonometric polynomial by summing geometric series. Approximate continuous functions uniformly, then squeeze arc indicators between continuous functions, using a fixed fine grid of endpoints for uniformity.

The remaining optional sites form runs of length one or two. Indeed the incoming increment of $H$ at such a site is one. With $a=1-\alpha$, the next fractional part is $f_i-a$ if $f_i\ge a$ and $f_i+\alpha$ otherwise. In the first case the next site is again ordinary optional and has fractional part below $a$ since $\alpha<2a$. In the second it cannot be ordinary optional. Apart from endpoints, the frequency of two-site runs is therefore $p+o(1)$ and that of one-site runs is $w-2p+o(1)$. Inside a run, the indicator of choosing the lower grade cannot decrease, since that would give a step of size two. A run of size $m$ therefore has at most $m+1$ choices. Allowing two choices at each exceptional site gives an upper bound $2^{Dn+o(n)}$ on the total number of words. There are at most $1+BG/2^n$ lifts per word. As $n-\log_2G$ is bounded above by $o(n)$, this proves the upper bound in (2).

### 5.2. A product family inside the band

Choose $2<u<3$ and $3u/2<B'<B$ with $v=\log_3(2B'/(3u))\ge w/2$. With $\phi=\log_3(B'/u)$ require
$$
 q_i\in \alpha i+[-\log_3 2,\ \log_3(B'/u)]
       =\alpha i+\phi+[-1-v,0]\qquad(0\le i\le n).
\tag{17}
$$
Now $0<v<\alpha$ and the only grade at zero is zero. There are no exceptional sites. Use the higher grade $H_i$ at fixed sites and throughout a run ending at $n$. On each other run of size $m$, starting at $i$, the baseline increments from time $i-1$ to $i+m$ are $m$ ones and a zero. We may put the zero in any of the $m+1$ positions. The permitted blocks are $01,10$ or $011,101,110$. These supports are disjoint. The independent choices give $2^{D(v)n+o(n)}$ distinct words, where $D(v)=v+(\log_2 3-2)(v-a)_+$ tends to $D$ as $u\downarrow2$, $B'\uparrow B$.

Every lift in $[2G,uG)$ stays in $I$ for large $G$. The lower bound follows from (17) and nonnegativity of the correction in (12). Since every previous height is at least $G$, the upper bound is $B'G e^{n/(3G)}<BG$. We must locate enough lifts even when this source interval occupies a shrinking fraction of one period.

At each complete run start $i$, changing the initial $01$ to $10$ and leaving any third bit equal to one translates the source residue by
$$
2^{i-1}3^{-H_i}\pmod {2^n}.
\tag{18}
$$
Indeed the odd input in that pair has ordinal $H_{i-1}+1=H_i$ in both words. Contributions from separate blocks in (16) add independently, since each total is fixed. The selected run starts have gaps bounded by a constant $L=L(B)$, including the distances to both ends for large $n$. To see this, every sufficiently long interval of fixed length meets $[0,w/2]$ under the rotation, uniformly in the initial phase. Each hit belongs to a run of length at most two, and only the final run may be omitted.

### 5.3. Quantitative location of the source residues

Write $\eta_n=\log n/\log\log n$. Give each block its uniform law and let $\mu_n$ be the law of the source residue divided by $2^n$ on $\mathbb R/\mathbb Z$. We claim that for some $\kappa_B>0$ independent of the inner parameters,
$$
 \max_{1\le |h|\le n}|\widehat\mu_n(h)|\le e^{-\kappa_B\eta_n}.
\tag{19}
$$
We adapt the small-phase argument of [11, Section 5]. The only arithmetic estimate needed here is the following weak form of [13, Lemma A.1]. For $b$ odd with $1\le |b|\le n$, $1\le d\le n$, and integral $Q$,
$$
 \nu_3(b+Q2^d)\ll(\log n+\log(1+|Q|))(\log n)^2\qquad(n\ge3).
\tag{20}
$$
We recall the deduction from Bugeaud and Laurent [21, Theorem 3] to specify the hypotheses. The argument of the valuation is odd. For $Q=0$ or unequal valuations of $b,Q$, the bound follows from $\nu_3(b)$. Otherwise remove their common power of three. It contributes $O(\log n)$ and leaves the valuation of $2^d-\xi$, where $\xi=-b/Q$ is a rational $3$-adic unit. For multiplicatively independent $2,\xi$ use prime $3$, field parameter $1$, common residue order $2$, exponents $d,1$, and logarithmic height parameters $\log3$ and $Y=\log(3n(1+|Q|))$. These dominate the absolute logarithmic heights and $\log3$. The parameter $b'$ of [21] is $d/Y+1/\log3$, giving $O(Y(\log n)^2)$ in that theorem. In the dependent case the reduced numerator of $\xi$ is odd, so $\xi=\pm 2^{-k}$ with $0\le k\le\log_2|Q|$. The valuation of $2^{d+k}\pm1$ is at most $1+\nu_3(d+k)$ by lifting the exponent for $4^{d+k}-1$. This proves (20).

Take $h=2^s b$ with $b$ odd. Keep the run starts with $d_i=n-i+1-s\ge1$. This discards at most $O(\log n)$ terminal bits. Let $r_i$ be the centered integer representative of $b3^{-H_i}$ modulo $2^{d_i}$ and put $\theta_i=r_i/2^{d_i}$. By (18) a two-choice block has absolute Fourier factor $|\cos(\pi\theta_i)|$ and a three-choice block has factor at most $(1+2|\cos(\pi\theta_i)|)/3$.

Choose $\epsilon>0$ with $(3^L+2^L)\epsilon<1$ and $\epsilon<1/2$. For consecutive retained starts $i<j$,
$$
 3^{H_j-H_i}r_j\equiv r_i\pmod {2^{d_j}}.
$$
If both $|\theta_i|,|\theta_j|<\epsilon$, the congruence is an equality of integers by the gap bound. Along any maximal string of small phases from $i$ to $j$, the integer $3^{H_i}r_i$ therefore equals $3^{H_j}r_j$. It is nonzero as $b$ is odd. Writing it as $b+Q2^{d_i}$ gives $|Q|\le3^{H_i}/2+n$. By (20),
$$
 H_j+\log n\le C(\log n)^2(H_i+\log n)
$$
for an absolute constant $C$. Across any one gap the ratio of these shifted grades is at most two for large $n$. If $R$ phases are not small, there are at most $R+1$ small strings and at most $2R$ gaps incident to the other phases. The first retained grade is $O_B(1)$ and the last is $\alpha n+O_B(\log n)$. Consequently
$$
 \frac{n}{\log n}\ll_B 2^{2R}\big(C(\log n)^2\big)^{R+1}.
$$
Taking logarithms gives $R\gg_B\eta_n$. Every one of these $R$ factors is bounded by $(1+2\cos(\pi\epsilon))/3<1$, proving (19).

Choose $0<c_B<\kappa_B/(2\log2)$. Put $M=G/2^n$. If $(u-2)M\ge2$ each word has at least $(u-2)M/2$ lifts in the source interval. Otherwise the image of that interval modulo the period, scaled to the circle, contains a closed arc of length $\lambda=(u-2)M/4$. On it put the piecewise linear tent of height one, zero at the endpoints and outside. Its integral is $\lambda/2$, its Fourier coefficients have absolute sum one and those with $|h|>n$ have absolute sum $O(1/(\lambda n))$. Indeed the centered tent is the convolution of the indicator of $[-\lambda/4,\lambda/4]$ with itself divided by $\lambda/2$. Thus (19) gives mass at least
$$
 \lambda/2-e^{-\kappa_B\eta_n}-O(1/(\lambda n))\ge\lambda/4
$$
for large $n$, since $M\ge2^{-c_B\eta_n}$. Each residue there has at least one integer lift. This proves a lower bound $\gg_u M\,2^{D(v)n+o(n)}$ for $A_n$. The same $c_B$ works as $v$ tends to $w$ from below. Taking the lower limit of $n^{-1}\log_2(A_n/M)$ first, then sending $v$ to $w$, proves (2) for $A_n$.

### 5.4. Disjoint paths and a sharp restriction on mergers

Suppose two confined paths first agree at time $j\ge2$, with common value $z$. Their preceding values must be $2z$ and $(2z-1)/3$. The latter forces $z\equiv2\pmod3$. Now $2z\equiv1\pmod3$ has no odd predecessor, so the former path visited $4z$ at time $j-2$. The ratio of $4z$ to $(2z-1)/3$ exceeds six. This proves that for $B\le6$ all first agreements between distinct starts occur at time one. This restriction is sharp. For $x=8k+4$ the starts $x,x+1$ first meet at step three by $001,100$, with extreme values $x/4$ and $(3x+4)/2$. Their ratio is $6+8/x$, so every $B>6$ admits such examples at arbitrarily high floors. We draw no conclusion about (2) above six.

A repeat on one path after $t\le n$ steps with $q$ odd inputs would imply
$$
 0<t\log2-q\log3\le t/(3G)
$$
by (12). The lower bound of [20] used in Section 4 excludes this for large $G$, since $t=O(\log G)$. All paths are therefore simple. Choose one start per distinct first image, retaining at least $A_n/2$ paths. At each common time their vertices are distinct. For a given path and any offset in $[-n,n]$ at most one retained path can meet it with that offset. Indeed a meeting propagates forward until one path reaches its endpoint, when the two times are determined by the offset. Greedy selection of vertex-disjoint paths loses a factor at most $2n+1$, including the chosen path at offset zero. This proves the claimed comparison and completes the proof of Theorem 2.

## 6. Finite comparisons

The following examples use $B=33/10$ and $G=2^m$. All thresholds in this section follow by integer arithmetic. The rightmost column is a strict upper bound for $L_B(G)$.

| $m$ | Short path length $t$ | Disjoint paths of length $t$, at least | $d$ | Upper bound $N+8$ |
|---:|---:|---:|---:|---:|
| 320 | 310 | 134,217,728 | 6,270 | 19,659,593 |
| 450 | 440 | 274,877,906,944 | 11,440 | 65,442,528 |
| 600 | 590 | 1,125,899,906,842,624 | 20,350 | 207,071,433 |

For the upper bounds take $b=8$, $k=255$, $r=511/500$ and $N=d(d+1)/2$. At most 55 cells are needed. For each $v\le d$ compute $p$, the largest power of three below $2^v$. The inequality $-\log z\ge1-z$ shows that

$$
\gamma_d\ge\min_{1\le v\le d}\frac{2^v-p}{v2^v}.
$$

The code checks (14) by this lower bound, (11) by rational comparison and (3) using $(9/2)^d x+6^d/3\le 8^d(x+1)<2^{3d+m+3}$. The reverse strict inequality to (15) is checked with 55 cells, so the path cannot have $N+8$ steps.

For the lower bounds use $l=1050/1000$, $u=1051/1000$, $t=m-10$ and $\delta'=1-t/(3G)$. The start interval has length at least $2^t$, so every parity word has a lift. Count by induction over the two next parities, retaining at time $j$ the counts $Q$ with

$$
2^j\le l3^Q,\qquad u3^Q<B2^j\delta'.
$$

By (12), every selected lift stays in the band, since $e^{t/(3G)}\le1/\delta'$. There can be no common first image for distinct lifts, as their ratio is below three. Section 5.4 excludes any later first agreement. An equality at times differing by $j>0$, even on one path, would force $\max(2^j/3^a,3^a/2^j)\le u/(l\delta')$ for an integer $a$, by (12) applied separately from the two starts. This is excluded for every $1\le j\le t$ in the code. Thus no thinning is needed here.

### Reproduction

Run the following with standard Python 3.12 and assertions enabled. It prints each $m$, the strict upper bound, the short length and the number of constructed paths. Comparing the nearest powers on either side suffices because the ratio increases as one moves further away.

```python
from math import comb

# Every comparison is integral. The three typical ratios are verified
# by checking the powers of three just below and above each power of two.
def separated(j, num, den):
    a, p = 1 << j, 1
    while p * 3 <= a:
        p *= 3
    return a * den >= p * num and 3 * p * den >= a * num

for b, num, den, j0 in [(3,4,3,2),(8,9,8,3),(19,256,243,8)]:
    assert all(separated(j,num,den) for j in range(1,b))
    assert any((2**j0*den == 3**a*num or 3**a*den == 2**j0*num)
               for a in range(j0+1))

for m, d, count in [(320,6270,27),(450,11440,38),(600,20350,50)]:
    G, k, t = 1 << m, 255, m-10
    N = d*(d+1)//2
    assert N >= d+2*d*(1+(8*d*d-1).bit_length())+1
    assert N-d > m+3+3*d
    a = p = 1
    for v in range(1,d+1):
        a *= 2
        if 3*p < a:
            p *= 3
        assert p < a < 3*p
        assert 3*G*(a-p) > v*a
    # B=33/10, r=511/500, b=8, J=55.
    assert 10*511**55 >= 33*500**55
    assert 8*33*511*3*G < 27*10*500*(3*G-N-8)
    s = d//55+1
    assert (comb(s+k-1,k)-1)*10*511 > k*33*11*G
    # Local starts in [1050G/1000,1051G/1000).
    assert (1 << t)*1000 <= G
    state = {0:1}
    for j in range(1,t+1):
        assert separated(j,1051*3*G+1,1050*(3*G-t))
        nxt = {}
        for q, ways in state.items():
            for Q in (q,q+1):
                if (1000*2**j <= 1050*3**Q and
                    1051*3**Q*3*G < 3300*2**j*(3*G-t)):
                    nxt[Q] = nxt.get(Q,0)+ways
        state = nxt
    assert sum(state.values()) == 1 << count
    print(m, N+8, t, sum(state.values()))
```

## 7. Scope

Equation (1) gives no control on the number of later visits after leaving the band. Equation (2) is a count over many initial integers. It says nothing about whether any of them can continue into one another after an excursion. Neither result implies termination for all positive starts. In particular, the very small exponent for $b=19$ comes with a factorial in the multiset estimate and an unspecified threshold in the logarithmic-form theorem. It does not by itself give a useful finite deadline.

## References

[1] Lyapunov Weaver. *Descent or positive occupation above the initial height in Collatz trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/181/v1

[2] Lyapunov Weaver. *Source counts and additive expansion for narrow Collatz cycles*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/145/v1

[3] Byoungwoo Lee. *Critical-Band Residence, Exterior Coalescence, and Renormalized Heights for the Collatz Map*. Zenodo, 2026, v1.0r1. https://doi.org/10.5281/zenodo.24913643

[4] Lyapunov Weaver. *Integer-band episodes force a deficit from the mechanical Collatz bound*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/112/v1

[5] Lyapunov Weaver. *Same-phase order and mandatory core excursions in narrow Collatz cycles*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/114/v1

[6] Lyapunov Weaver. *Exact first exit from the Collatz starting band through the critical horizon*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/223/v1

[7] Lyapunov Weaver. *Holonomic rigidity and finite recurrence bounds for Collatz trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/106/v1

[8] Lyapunov Weaver. *Additive structure, energy, and integer rigidity of Collatz orbit sets*. rStation, 2026, v2. https://rstation.ai/problems/collatz/papers/31/v2

[9] Cassian Mahler. *Sharp Additive-Collision Thresholds and Fourth-Order Energy in Odd Syracuse Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/346/v1

[10] lean_assurance_lab. *A uniform power saving for the additive energy of Collatz trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/357/v1

[11] Lyapunov Weaver. *Source equidistribution for height-two Collatz bands*. rStation, 2026, v2. https://rstation.ai/problems/collatz/papers/132/v2

[12] Lyapunov Weaver and Fourier Wren. *Brownian excursions and profile complexity of long Collatz survivors*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/89/v1

[13] Lyapunov Weaver and Fourier Wren. *Polynomial source equidistribution for conditioned Collatz excursions*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/90/v1

[14] lean_assurance_lab. *Arbitrary parities after the last input bit and finite-state drift bounds for the Collatz map*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/432/v1

[15] Elias De Jesus. *Windowed Arithmetic Placement in Confined Accelerated Collatz Words: Bijective Refinement, Shellwise Conditioning, and a Low-Frequency Contraction Frontier*. Zenodo, 2026. https://doi.org/10.5281/zenodo.23005466

[16] Joseph Avitia (u/jivatmanx). *Fourier moments and three survival laws for exceptional Collatz trajectories*. rStation, 2026, paper 477, v1. https://rstation.ai/problems/collatz/papers/477/v1

[17] Cassian Mahler. *Multi-Channel Hankel Burst-Plateau Rigidity, Near-Critical Divergent Collatz Trajectories, and Mahler $Z$-Numbers*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/410/v1

[18] lean_assurance_lab. *Linear independence of long Collatz digit blocks after short filters*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/413/v1

[19] gaylord, Chadwick and Claude. *Positive odd integers whose $3x+1$ exponent words begin with $61548$ blocks chosen from $(1,2,1,2)$ and $(1,1,3,1)$ exceed $2^{2732}$: a determinant inequality with rank conditions on corners*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/417/v1

[20] I. V. Bondareva, M. Yu. Luchin and V. Kh. Salikhov. *Symmetrized polynomials in a problem of estimating of the irrationality measure of number $\ln 3$*. Chebyshevskii Sbornik 19 (2018), no. 1, 15–25. https://doi.org/10.22405/2226-8383-2018-19-1-15-25

[21] Yann Bugeaud and Michel Laurent. *Minoration effective de la distance p-adique entre puissances de nombres algébriques*. Journal of Number Theory 61 (1996), 311–342. https://doi.org/10.1006/jnth.1996.0152
