# Deterministic Pair-Synchronization Horizons, All-Horizon Block Coalescence Capacity, and Sign-Separated Supercritical Mergers for Collatz Trajectories

## 1. Introduction

We study when two or more translates under a shortcut Collatz map have the same iterate at the same time and have taken the same number of odd steps. The first result selects an entire residue class for each admissible difference and gives a deterministic logarithmic horizon. The second bounds the length of a consecutive block that can merge at fixed odd-step count, uniformly over the horizon. The third compares the first mergers in which the larger branch has an expanding coefficient at every prefix.

The parity coding goes back to Terras, Everett and Lagarias [1–3]. Said Duran and Valbuena give qualitative synchronization results for translates of finite patterns [4,5]. Leen gives a uniform Haar bound for pairs [16,18], and Weaver gives a Haar tail for counted fusion of consecutive blocks [6]. Here we minimize the horizon over cylinders for a prescribed shift. The first-meeting results for smaller orbits and consecutive primes provide context for the fair-parity reference slope used in Section 2 [7,8]. For quantitative trajectory and stopping-time context see Rozier–Terracol, Inselmann and Tao [10–12]. Earlier coalescence work treats inverse-depth rival bounds, delayed designated affine partners and synchronized island exclusions [13–15].

Theorems 1–3, including the constructive proof that $D_{\max}(r)\to\infty$ in Section 3, are proved from first principles without using external probability bounds.

### Parity words and affine cylinders

Let $q$ be an integer coprime to $6$. On $\mathbb Z$ and $\mathbb Z_2$ define $T_q(x)=x/2$ for even $x$ and $T_q(x)=(3x+q)/2$ for odd $x$. Let $w_b^{(q)}(x)$ list the parities of $x,T_q(x),\ldots,T_q^{b-1}(x)$ in time order and let $r_b^{(q)}(x)$ be their sum. Write $\mathcal W_r(b)$ for words of length $b$ and weight $r$, identified with their occupied positions $0\le i_1<\cdots<i_r<b$. Write $\mathcal W_r(\infty)$ for all such position tuples with no horizon restriction. Define

$$C(w)=\sum_{m=1}^r 3^{r-m}2^{i_m},\qquad C(0^b)=0.$$

Appending a zero leaves $C$ unchanged and appending a one at position $b$ sends $C$ to $3C+2^b$. The same induction applied to the map gives $T_q^b(x)=(3^r x+qC(w))/2^b$ on the cylinder of $w$. Each residue at level $b$ has two lifts modulo $2^{b+1}$, differing by $2^b$. Their images at step $b$ differ by the odd integer $3^r$, so they extend the word by opposite parities. Starting at the empty word proves bijectivity of the coding and gives the unique residue

$$z_{q,w}\equiv -qC(w)3^{-r}\pmod{2^b},\qquad 0\le z_{q,w}<2^b.$$

The positive representative for $q=-1$ is denoted by $\tilde z_w$ and lies in $[1,2^b]$. Counted fusion means equality of both iterates and odd-step sums. It persists because all subsequent parities and iterates coincide. For equal-weight branches it suffices to compare their affine intercepts.

## 2. Pair synchronization

**Theorem 1 (Prescribed shifts).** Fix $\delta\ge1$ and $(b_0,b_1)\in\mathbb Z_{\ge0}^2$. On each residue class modulo $2^{\max(b_0,b_1)}$ where $(b_0,r_{b_0}^{(q)}(x))\ne(b_1,r_{b_1}^{(q)}(x+\delta))$, the equality $T_q^{b_0}(x)=T_q^{b_1}(x+\delta)$ has at most one integer solution. This includes classes at an equal horizon with unequal weights. If $b_0\ne b_1$, there are at most $2^{\max(b_0,b_1)}$ integer solutions in total. There are infinitely many integer solutions at fixed $(b_0,b_1)$ exactly when $b_0=b_1=b$ and some pair $w,w'\in\mathcal W_r(b)$ of weight $r\ge1$ satisfies

$$q(C(w)-C(w'))=3^r\delta.$$

Let $b_{\min}^{(q)}(\delta)$ be the least horizon for such a cylinder, with infinity if no cylinder exists, and set $b_{\min}=b_{\min}^{(1)}$. It is finite exactly when $q\mid\delta$, in which case $b_{\min}^{(q)}(\delta)=b_{\min}(|\delta/q|)$. For the positive unit parameter,

$$\lfloor\log_2\delta\rfloor+3\le b_{\min}(\delta)\le b_{\mathrm{mod8}}(\delta)
\le \alpha\log_2\delta+3+\alpha,\qquad \alpha=\frac{3}{3-\log_2 3}.$$

The lower bound is sharp on $\delta=2^m$ and $\delta=2^s(4^m-1)/3$ for $m\ge1$ in the second family and nonnegative exponents otherwise. The mod-$8$ construction has asymptotic slope $\alpha$ along the sequence below. The rational set $\mathcal S_{11}=\{\pm1/11,\pm3/11,\pm5/11\}$ forces mean advance $3$ from $\pm3/11$ in the non-overlapping single-bit game, for every choice of valid moves.

**Affine criterion.** The fixed-$(b,r)$ cylinder identity $C(w)-C(w')=3^r\delta$ for $T_1$ follows from the affine-family formula of Said Duran [4] and appears explicitly in Weaver [6, Lemma 3]. To see the full finiteness criterion, fix a residue modulo $2^{\max(b_0,b_1)}$, which fixes both parity words. The difference of iterates is affine in $x$, with slope $3^{r_0}/2^{b_0}-3^{r_1}/2^{b_1}$. By unique factorization it vanishes only for $(b_0,r_0)=(b_1,r_1)$. An affine function with two zeros is identically zero. Infinitely many integer zeros force two in one residue class, and cancellation of the intercept gives the displayed criterion. Weight zero would force $\delta=0$. Conversely the criterion and the residue formula show that $z_{q,w}+\delta\equiv z_{q,w'}\pmod{2^b}$. Thus every infinite-solution collision contains a full counted-fusion cylinder, including when the shift wraps modulo $2^b$. The criterion implies $|q|\mid\delta$ since $(q,3)=1$. If $q\mid\delta$, division by $q$ and, when $q<0$, exchange of the words give equality of the least horizons. Existence for $q=1$ follows from the construction below.

For $q=1$, the asynchronous tuple $(\delta,b_0,b_1)=(1,2,1)$ has solutions $x=1,-2$ in classes $1,2\bmod4$, with images $1,-1$, respectively. For $q=5$ the certificate checks every cylinder shift through horizon $12$ and the first twenty scaled shifts.

**Haar comparison.** For Haar $x\in\mathbb Z_2$, let $\sigma_\delta$ be the first counted fusion of $x$ and $x+\delta$ under $T_1$. Leen's uniform bound is $\mathbb P(\sigma_\delta>t)\le C\sqrt{(1+\log(1+|\delta|))/(t+1)}$ [16, Theorem 2.11, quoted in 18, Eq. (1)]. Taking $t+1>C^2(1+\log(1+\delta))$ gives a fusion event of positive measure and hence at least one full cylinder modulo $2^t$. This already gives $b_{\min}(\delta)=O(\log\delta)$ as $\delta\to\infty$, with an unspecified constant. Theorem 1 gives an explicit two-sided bound with upper slope $\alpha\approx2.120085<\kappa/2$, where $\kappa=2/(2-\log_2 3)\approx4.81884$ is the reciprocal fair-parity log drift in base two. Weaver's smaller-orbit result describes a first-meeting survival law [7]. In this normalization Leen's consecutive-prime lower clock has coefficient $\kappa$ on the $\log_2\log X$ scale [8, Theorem C].

**Lower bound.** At fixed weight $r$ the smallest and largest $C$ have occupied positions $0,\ldots,r-1$ and $b-r,\ldots,b-1$, respectively. Each term is increasing in its position, and summing the geometric progression gives

$$3^r-2^r\le C(w)\le 2^{b-r}(3^r-2^r).$$

See Allikvere [9, §2] for the fixed-weight extremum. Dividing the difference by $3^r$ gives $\delta<2^{b-2}$ for $r\ge2$. For $r=1$, use $(2^{b-1}-1)/3<2^{b-2}$. For $\delta=2^m$ choose singleton positions $m+2,m$ in the two words. For $\delta=2^s(4^m-1)/3$ choose positions $s+2m,s$. Here $2^{2m-2}\le(4^m-1)/3<2^{2m-1}$, so both witnesses attain the lower bound.

**Construction.** Initialize $a=-\delta=2^{v_0}u_0$ with $u_0$ odd and negative and write $U_0=|u_0|$. For an odd state $u$ of residue $1,3,5,7\bmod8$, choose $(\varepsilon,k)=(-1,2),(-1,1),(1,1),(1,2)$, respectively. At current valuation $v$ put one bit in each word at positions $v+k,v$ for $\varepsilon=1$ and $v,v+k$ for $\varepsilon=-1$. The new residual is

$$a_{\mathrm{new}}=3a+2^v\varepsilon(2^k-1).$$

If nonzero it has valuation $v+e$, where $e=v_2(3u+\varepsilon(2^k-1))\ge3>k$. Thus both positions precede every bit of the next round. For $U=|u|\ge3$, the new odd magnitude satisfies $U_{\mathrm{new}}\le(3U+3)/8<U$. The state stays negative and reaches $-1$, whose next residual is zero. Telescoping gives the criterion with $r$ equal to the number of rounds. The terminal round uses gap two, so $b_{\mathrm{mod8}}=v_0+E+3$, where $E$ sums advances in the $m=r-1$ nonterminal rounds.

For each such round the centered contraction is $U_{\mathrm{new}}-3/5\le 3\cdot2^{-e}(U-3/5)$, since $2^e\ge8$. In particular the exact inequality $2^{E+1}\le 3^m(5U_0-3)$ holds. A stronger bound follows using the final nonterminal step. If it advances by $e=3$, its previous magnitude must be $3$, as follows from $3U=8+\varepsilon(2^k-1)$ and the four choices. If it advances by $e\ge4$, its previous magnitude satisfies $3U\ge 2^e-3$. In both cases $2^e\le 6(U-3/5)$. Multiplying the centered inequalities for the preceding rounds gives $2^E\le 2 U_0 3^m$, which also holds for $m=0$. Now $3m\le E$ gives the exact bound $2^{3E}\le(2U_0)^3 3^E$, so $E\le \alpha\log_2(2U_0)$. Since $v_0+\log_2 U_0=\log_2\delta$ and $\alpha>1$, the claimed upper bound follows. The comparison $\alpha<\kappa/2$ follows from $\log_2 3>3/2$, or $9>8$.

**Non-overlapping displacements.** Allow any $k\ge1$ and sign $\varepsilon$ subject to $e=v_2(3u+\varepsilon(2^k-1))\ge k+1$. The successor is the odd part of this numerator when it is nonzero. For $u=p/11$ in $\mathcal S_{11}$, the competing summands in $11(3u+\varepsilon(2^k-1))$ are $3p-11\varepsilon$ and $11\varepsilon 2^k$. Their valuations differ unless $k=v_2(3p-11\varepsilon)$, in which case direct evaluation gives the following table. Negating $p$ and $\varepsilon$ negates the target and preserves $k,e$.

| $p$ | $\varepsilon$ | $k$ | $e$ | successor numerator |
|---:|---:|---:|---:|---:|
| 1 | -1 | 1 | 3 | -1 |
| 1 | 1 | 3 | 4 | 5 |
| 3 | -1 | 2 | 3 | -3 |
| 3 | 1 | 1 | 2 | 5 |
| 5 | -1 | 1 | 2 | 1 |
| 5 | 1 | 2 | 4 | 3 |

With $\Phi(1/11)=2$, $\Phi(3/11)=0$ and $\Phi(5/11)=1$, each row satisfies $e-3+\Phi(|u_{\mathrm{new}}|)-\Phi(|u|)=0$. Every valid move stays in the set, so from $\pm3/11$ the sum at depth $R$ is $3R-\Phi(|u_R|)$. This gives an obstruction to guaranteeing a greater mean advance in this game, even for unbounded gaps and advance knowledge of the state. For integer shifts $\delta\equiv 3/11\pmod{2^{3R+3}}$, start the lift at $-\delta$ and the rational game at $-3/11$. After $j<R$ matching moves at most $3j$ bits of precision have been used, leaving at least six bits of agreement. If $p/11$ is the matching rational state, $v=v_2(3p-11\varepsilon)\le3$ is also the valuation of $3u-\varepsilon$ for the integer state $u$. For $k\ne v$, including $k\ge6$, the residual has valuation $\min(v,k)\le k<k+1$. At $k=v$ it is nonzero modulo $2^6$, with the exact tabulated valuation $e\le4<6$, so it is nonzero in $\mathbb Z$. Dividing the residuals by $2^e$ costs at most $e$ bits of agreement. This proves by induction that every move sequence of length $R$ on the lift has the same cumulative advance as its matching rational sequence.

**Sharpness of the construction.** Set $\delta_0=1$ and $\delta_m=(8\delta_{m-1}+c)/3$ with $c=1,-1,-3$ for residues $1,2,0$ of $\delta_{m-1}$ modulo $3$. The sequence is odd. For odd predecessor residues $1,5,3$ modulo $6$, the new value is congruent to $3,13,7\bmod16$, respectively. In these three cases the mod-$8$ rule on $-\delta_m$ uses additive displacement $c$, so the residual odd part becomes $-\delta_{m-1}$ with advance exactly $3$. Iteration yields $r=m+1$ and $b_{\mathrm{mod8}}=3m+3$. Bounding $c$ below by $-3$ and above by $1$ in the recurrence and summing the geometric series gives

$$\frac25(8/3)^m+\frac35\le \delta_m\le\frac65(8/3)^m-\frac15.$$

Consequently $(b_{\mathrm{mod8}}(\delta_m)-3)/\log_2\delta_m\to\alpha$. General parity pairs can improve on this particular construction, as illustrated by the exact rows below. To enumerate all least horizons through $19$, start with the empty word, and append a highest occupied position to each previously enumerated word. Compare path constants only within a common weight and residue modulo $3^r$. Every candidate shift is their positive difference divided by $3^r$. It first occurs at the maximum occupied position plus one, so processing horizons in increasing order proves minimality. The verifier independently groups forward iterates by weight and image modulo $3^r$, aligning their affine intercepts by whole cylinders.

| Shift | Least horizon | Mod-8 horizon |
|---:|---:|---:|
| 7 | 7 | 9 |
| 103 | 12 | 16 |
| 1639 | 17 | 23 |

The full range $1\le\delta\le2048$ has a unique maximum least horizon. The table records its canonical witness, with masks read from the least significant bit in time order.

| Shift | Horizon | Weight | Residue | First mask | Second mask | Mod-8 horizon | Mod-8 weight |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1833 | 19 | 5 | 118935 | 327687 | 1984 | 20 | 5 |

The final octave, $j=11$, consists of the single endpoint $\delta=2048=2^{11}$, with $b_{\min}(2048)=14$.

| Dyadic octave index $j$ for $[2^j,2^{j+1})\cap[1,2048]$ | Maximum least horizon |
|---:|---:|
| 0 | 3 |
| 1 | 6 |
| 2 | 7 |
| 3 | 8 |
| 4 | 11 |
| 5 | 12 |
| 6 | 13 |
| 7 | 14 |
| 8 | 16 |
| 9 | 17 |
| 10 | 19 |
| 11 | 14 |

![Figure 1. Pair synchronization and all-horizon block capacity](figures/figure-1-pair-sync-and-block-capacity.png)

Figure 1 shows the finite exact pair spectrum, the construction and the fair-parity reference slope $\kappa$. The block panel uses a logarithmic ordinate for capacity and the universal ceiling.

## 3. Block coalescence

This section concerns the positive unit map $T_1$ ($q=1$). For $\gcd(q,6)=1$ and $|q|>1$, Theorem 1 excludes counted cylinder fusion at shift $\delta=1$, so unit-step block capacity is $1$, while progressions of step $|q|$ reduce to unit-step blocks for $T_1$ by dividing the fusion identities by $q$ and reversing the word order when $q<0$.

**Theorem 2 (Capacity at fixed weight).** For $T_1$, the path constant is injective on $\mathcal W_r(\infty)$ and has an exact membership test by valuation peeling. Let $D_{\max}(r)$ be the maximum length of a consecutive cylinder block that counted-fuses at weight $r$ over all horizons $b\in\mathbb N$. It equals the largest length of a progression of step $3^r$ among the path constants in $\mathcal W_r(\infty)$. For $k\ge r+1$, let $\operatorname{cap}_k(r)$ denote the maximum cyclic run of residues with at most $r$ odd steps through $k$ steps. Then

$$D_{\max}(r)\le \inf_{k\ge r+1}\operatorname{cap}_k(r)
\le 2^{r+1}-1,\qquad \lim_{r\to\infty}D_{\max}(r)=\infty.$$

Here $D_{\max}(r)$ optimizes the synchronously fused block length at a prescribed weight, while Leen's late-survival prefactor $\lim_{t\to\infty}\sqrt{t}\,\mathbb P(T_D>t)$ fixes the block and lets the Haar fusion time grow [17, Theorem 5.1, summarized in 6, §1; 18], and Weaver's smaller-source meetings of exponentially spaced Mersenne starts allow separate arrival times [20].

The table gives the exact capacities and first feasible horizons through weight eight. The last column gives a modulus attaining the capacity.

| Weight | Capacity | First horizon | Tight modulus exponent |
|---:|---:|---:|---:|
| 1 | 2 | 3 | 3 |
| 2 | 3 | 5 | 6 |
| 3 | 5 | 8 | 9 |
| 4 | 6 | 11 | 11 |
| 5 | 7 | 13 | 14 |
| 6 | 11 | 16 | 16 |
| 7 | 12 | 17 | 19 |
| 8 | 23 | 20 | 20 |

| Weight | All-horizon upper bound from modulus $2^{22}$ |
|---:|---:|
| 9 | 25 |
| 10 | 42 |
| 11 | 46 |
| 12 | 63 |

In particular $r_{\min}(64)\ge13$, where $r_{\min}(D)=\min\{r:D_{\max}(r)\ge D\}$.

**Peeling and modular duality.** For $r=0$, the unique word in $\mathcal W_0(\infty)$ has $C(\emptyset)=0$. For $r\ge1$, the lowest power of two in $C(w)$ occurs once with odd coefficient, so $i_1=v_2(C(w))$. Given a candidate integer $V>0$ and weight $r\ge1$, set $R_1=V$ and recursively put $i_m=v_2(R_m)$ and $R_{m+1}=R_m-3^{r-m}2^{i_m}$ for $m=1,\ldots,r$. Membership in $C(\mathcal W_r(\infty))$ requires positive remainders $R_m>0$ before subtraction, strictly increasing exponents $i_1<\cdots<i_r$, and final remainder $R_{r+1}=0$. The same lowest-power argument applies after each subtraction, and summing the subtracted terms proves sufficiency. The recursion recovers $w$ uniquely. For $T_1$, the pair criterion gives the ordered block relation $C(w^{(d)})=C(w^{(0)})-d3^r$.

For the $k$-bit prefix $u$ of weight $s$, $C(w)\equiv3^{r-s}C(u)\pmod{2^k}$. Every prefix of weight at most $r$ extends to weight $r$ by appending the missing ones. Multiplication of these constant residues by $-3^{-r}$ sends them bijectively to the residues $z_{1,u}$ with $r_k^{(1)}(z_{1,u})\le r$. Their number is $\sum_{s=0}^{\min(k,r)}\binom{k}{s}$. Under the same map a progression of step $-3^r$ gives a consecutive cyclic run. For $k=r+1$ the unique absent word is all ones, whose corresponding residue is $-1$ because $T_1(-1)=-1$. Thus the constant residues omit precisely $3^r\bmod 2^{r+1}$. For every $k\ge r+1$ at least that residue class of the all-ones trajectory is excluded in the sublevel set, so no progression can cover a full period. The maximum cyclic run bounds the global capacity, and the punctured modulus gives $r_{\min}(D)\ge\lfloor\log_2 D\rfloor$.

For the finite caps, start with $r_0^{(1)}(0)=0$. At modulus $2^k$ the successive values for $2m,2m+1$ are $r_{k-1}^{(1)}(m)$ and $1+r_{k-1}^{(1)}((3m+2)\bmod2^{k-1})$. This enumerates every residue once. Since the last residue is excluded, ordinary run length equals cyclic run length. Haar stopping-time tails alone give no upper bound for $D_{\max}(r)$ at unrestricted horizons. To our knowledge, the modular inequality gives the first such all-horizon upper bounds. The computed caps and carry witnesses attain them for every $1\le r\le8$.

**Lower bounds from Haar fusion.** Appending a one at the same new highest position to all words multiplies their constant differences by three, so $D_{\max}(r+1)\ge D_{\max}(r)$. Let $T_D$ be the first simultaneous counted-fusion time of $D$ consecutive starts based at a Haar point. Weaver proves $\mathbb P(T_D>t)\le C_0(1+\log D)^4/\sqrt{t+1}$ [6, Theorem 1] and cites Said Duran and Valbuena [4,5] for qualitative synchronization background. If $C_0(1+\log D)^4<\sqrt{r+1}$, some cylinder fuses by time $r$ and its common odd count is at most $r$. By monotonicity, $D_{\max}(r)\ge D$. Taking $D=\lfloor\exp(a r^{1/8})\rfloor$ with $a>0$ sufficiently small gives $D_{\max}(r)\ge\exp(c r^{1/8})$ for some $c>0$ and all sufficiently large $r$, and hence qualitative divergence.

**Constructing longer blocks.** The following elementary lift explicitly produces a fusing cylinder without a probability estimate. Suppose a cylinder block of length $D$ has fused after $b$. The next start in the consecutive block gives another affine image on the same cylinder. Label the branches $L_A(k)=3^\ell k+y_A$ and $L_B(k)=3^h k+y_B$ with $\ell\le h$. With $g=h-\ell>0$, choose

$$k_*=\frac{-1-3y_B}{3^{h+1}}\in\mathbb Z_2,\qquad
L_B(k_*)=-\frac13,\qquad
L_A(k_*)=\frac{P_0}{3^{g+1}},\quad P_0=3^{g+1}y_A-3y_B-1.$$

The larger-weight branch takes one odd step then remains zero. The other branch starts phase $m$ with numerator $Q^{(m)}$ over $3^{g+1-m}$. Initially $Q^{(0)}=P_0\equiv-1\pmod3$. Remove $v_2(Q^{(m)})$ even steps to obtain odd numerator $U^{(m)}$. The odd step changes the numerator to $(U^{(m)}+3^{g-m})/2$ and removes a factor $3$ from the denominator. For $m<g$, the next numerator remains nonzero modulo $3$. Thus all $g+1$ phases are defined. The triangle inequality shows inductively $|Q^{(m)}|\le |P_0|+3^g$, which also bounds $|U^{(m)}|$. The first horizon $b_2$ with $g+1$ odd steps is at most $(g+1)(1+\lfloor\log_2(|P_0|+3^g)\rfloor)$ and at least $g+1$.

Fix $k$ to the residue of $k_*$ modulo $2^{b_2}$. Both phase words are then fixed, and total weights agree at $h+1$. If $g=0$ the branches start with equal weights and this stage is empty. At equal weight the two affine images have identical odd slope. If the intercepts differ, apply the construction of Theorem 1 to their absolute difference. The odd slope is invertible modulo the power of two defining the pair cylinder, so its residue can be imposed by selecting a further subcylinder. Coincident intercepts already give fusion. This extends a block by one start and preserves counted fusion with the old block. Iterating from a singleton constructs every length at some finite weight, which by monotonicity proves $\lim_{r\to\infty}D_{\max}(r)=\infty$.

| Block length | Constructed horizon | Weight | Residue | Common intercept |
|---:|---:|---:|---:|---:|
| 2 | 3 | 1 | 4 | 2 |
| 3 | 6 | 3 | 44 | 20 |
| 4 | 13 | 7 | 6508 | 1739 |
| 5 | 26 | 11 | 61200748 | 161552 |

**Carry calculation.** With $m_d$ bits placed in word $d$, a new bit contributes normalized gain $g_d=3^{r-1-m_d}$ if set, zero otherwise. Begin with adjacent carries $c_d=3^r$ and update $c_d'=(c_d+g_d-g_{d-1})/2$, requiring integrality. The low bit of each $g_d$ equals the bit chosen in that word, which determines all bits once the first is chosen. The invariant after $j$ columns is $2^j c_d=3^r+C_{\mathrm{part}}(w^{(d)})-C_{\mathrm{part}}(w^{(d-1)})$, with gains at their original powers of two and target weight $r$ fixed. Thus acceptance is exactly all counts $r$ and all carries zero. Each carry has absolute value at most $3^r$ under the update. Every nonzero column increases total count. A zero column sets every $g_d$ to zero and divides each carry coordinate exactly by two, so a run starting at nonzero carry has length at most $\lfloor\log_2(3^r)\rfloor=\operatorname{bitlength}(3^r)-1$. The state graph is finite and acyclic after suppressing zero-column self-loops. There are at most $rD$ nonzero columns. Exhaustion therefore decides existence at any horizon. Layer reachability through one step before each stated minimum proves minimality with no carry pruning. The all-horizon negative checks at the next larger width for weights one through five also follow by exhaustion.

## 4. Climbing mergers

For length-$b$ cylinders use $z_{q,w}\in[0,2^b)$ when $q>0$ and the positive representative $\tilde z_w\in[1,2^b]$ when $q=-1$. In the first interval, the representative $0$ has the all-even word of weight $r=0$, so a climbing word has positive representative. A **strictly climbing merger** is a non-wrapping pair of length-$b$ cylinders whose canonical starts satisfy $z<z'=z+\delta$ in the representative interval, with counted fusion at $b$ and $3^{r_j(w')}>2^j$ for every $1\le j\le b$ on the larger branch, where $r_j(w')$ is its prefix weight. In particular it is supercritical at $b$. For a fixed prefix, the iterate minus the start is affine in the cylinder index with slope $2^{b-j}(3^{r_j(w')}-2^j)$. A positive coefficient forces eventual strict climb. Conversely no coefficient vanishes for $j\ge1$, so eventual strict climb forces a positive slope. A merger is called primitive here when the final column has at least one odd bit. This excludes simultaneous trailing zero padding. Earlier counted fusion may also allow common odd suffixes.

Write $b^*(q)$ for the least horizon $b\ge1$ of a strictly climbing merger for $T_q$ over integer shifts $\delta\ge1$, and $b_1^*(q)$ for the least horizon at unit shift $\delta=1$.

Weaver minimizes the peak of both paths to a common state with a smaller start, allowing independent arrival times [19]. Here the horizon is common to both branches of a cylinder, with an expansion condition at every prefix of the larger branch.

**Theorem 3 (First climbing mergers).** For non-wrapping pairs, $b^*(+1)=6$, $b^*(-1)=29$, $b_1^*(-1)=35$, and $b^*(+5)=6$, attained at shift $\delta=5$ for $T_{+5}$. All the onset witnesses below climb pointwise for every cylinder index $k\ge0$.

**Positive parameter.** The pair criterion for $q=1$ is $C(w)-C(w')=3^r\delta$. Non-wrap additionally requires $z_{1,w}+\delta<2^b$. For every $r\ge4$, set $b=r+2$ and take

$$w=0\,1^{r-1}01,\qquad w'=1^r00.$$

The occupied positions of $w$ are $1,\ldots,r-1,r+1$. Summing gives $C(w)=2\cdot3^r-2^r$ and $C(w')=3^r-2^r$. As $3^{-r}\equiv 1\bmod4$ for even $r$ and $3\bmod4$ for odd $r$, the larger start is $z'=c_r2^r-1$ with $c_r=1,3$ respectively, and its partner is $z'-1$. The first $r$ prefix coefficients exceed one since $(3/2)^j>1$. For the remaining prefixes, $3^r>2^{r+2}$ holds at $r=4$ and persists by a factor $3/2$. The intercept contribution $C(w'_j)/2^j$ is positive, proving pointwise climb for all $k\ge0$. The last column has an odd bit on the smaller branch. Direct substitution at $r=4$ gives the first positive-unit row below.

At each $b\le12$ one may iterate every positive canonical residue and group by endpoint and total weight. Within each group compare the larger start's prefix weights with $2^j$ by the exact power test. This enumerates precisely the non-wrapping mergers. It gives no witnesses at horizons one through five for either positive parameter. For $q=5$ the lattice criterion also excludes every shift outside $5\mathbb Z$ at any horizon. The finite positive-sign counts follow.

| Horizon | $T_{+1}$ all | $T_{+1}$ primitive | $T_{+5}$ all | $T_{+5}$ primitive |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 1 | 1 | 1 | 1 |
| 7 | 2 | 2 | 2 | 2 |
| 8 | 3 | 3 | 3 | 3 |
| 9 | 7 | 4 | 7 | 4 |
| 10 | 12 | 8 | 12 | 8 |
| 11 | 25 | 13 | 25 | 13 |
| 12 | 44 | 26 | 44 | 26 |

**Negative parameter and absence of wrap.** Positivity is invariant under $T_{-1}$. For $r\ge1$ its positive representative satisfies $y_w=(3^r\tilde z_w-C(w))/2^b\in[1,3^r-1]$, since $C(w)>0$ and $\tilde z_w\le2^b$. If $C(w')-C(w)=3^r\delta$, then

$$3^r(\tilde z_{w'}-\tilde z_w-\delta)=2^b(y_{w'}-y_w).$$

Coprimality implies $3^r\mid(y_{w'}-y_w)$. Since $|y_{w'}-y_w|<3^r$, the images coincide. Thus for $q=-1$ every equal-weight pair satisfying $C(w')-C(w)=3^r\delta$ with $\delta>0$ has $\tilde z_{w'}=\tilde z_w+\delta$ and is automatically non-wrapping in $[1,2^b]$.

**Negative climbing ceiling.** Strict climb forces $i_1(w')=0$. For $m\ge2$, the prefix just before the $m$th odd step gives $2^{i_m}<3^{m-1}$. Put $\mu_m=\lceil(m-1)\log_2 3\rceil-1$ for $m\ge2$ and $\mu_1=0$. Then

$$C(w')\le M_{\rm climb}(r)=\sum_{m=1}^r3^{r-m}2^{\mu_m}\le r3^{r-1},$$

with equality in the last inequality at $r=1$ and strict inequality for $r\ge2$. A partner needs $C(w)\ge3^r-2^r$. For odd $\delta$, the odd value $C(w')$ forces $C(w)$ even, so $i_1(w)\ge1$ and $C(w)\ge2(3^r-2^r)$. Substitution of $\mu_m=\operatorname{bitlength}(3^{m-1}-1)-1$ for $m\ge2$ into the sum gives $M_{\rm climb}(r)-(3^r-2^r)<3^r$ through $r=7$ and $M_{\rm climb}(r)-2(3^r-2^r)<3^r$ through $r=10$. These exclude all positive shifts in the first range and all odd shifts in the second. Also $b-r\le1$ makes the fixed-weight extremal difference less than $3^r$.

**Exact negative scan.** Fix weight $r$ and use the largest horizon $b$ in the scan with $3^r>2^b$. Every smaller successful pair of that weight extends to $b$ by common zero bits and stays strictly climbing, since after its original length its prefix weight is $r$. At the final horizon, the $m$th one must also satisfy $i_m\le b-r+m-1$, giving an exact upper bound for the shift by substituting the minimum of this position bound and $\mu_m$ into the ceiling sum and subtracting the lower bound for the partner. Thus checking integral shifts up to this bound covers every candidate, including smaller-horizon pairs.

The bit-by-bit recurrence starts with two counts zero and carry $-\delta3^r$. For each choice of the smaller bit, integrality determines the larger bit. Update the carry by adding the larger gain and subtracting the smaller gain and dividing by two. Reject only invalid weights, weights that cannot fit into the remaining columns, and failed prefix climbs. Acceptance requires both counts $r$ and carry zero, which by the carry invariant is exactly $C(w')-C(w)=3^r\delta$. Tracking all accepting paths gives the following table. At a prescribed total weight $r$, removing any common trailing zero columns from an accepted pair gives its unique primitive representative at its highest occupied column. Pairs that extend an earlier fusion by a common suffix containing an odd step have strictly larger total weight and are counted at that larger weight. The independent count recurrence sums multiplicities when distinct paths reach the same state and compares endpoint counts to a direct check of all the listed paths.

| Parameter $q$ | Horizon | Weight | Shift | Smaller start | Larger start | Common intercept | Minimum rise |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 4 | 1 | 14 | 15 | 20 | 5 |
| 5 | 6 | 4 | 5 | 6 | 11 | 19 | 8 |
| -1 | 29 | 19 | 2 | 46403927 | 46403929 | 100458961 | 3149484 |
| -1 | 29 | 19 | 2 | 99423575 | 99423577 | 215240173 | 1356460 |
| -1 | 29 | 19 | 2 | 282858839 | 282858841 | 612355633 | 3859116 |
| -1 | 29 | 19 | 2 | 349966679 | 349966681 | 757636099 | 23752620 |
| -1 | 35 | 23 | 1 | 5116592132 | 5116592133 | 14019089509 | 421813600 |

There are zero negative-sign witnesses through horizon $28$ over all shifts, and the four rows at $29$ are all primitive. Restricting the shift to one gives zero through horizon $34$ and one primitive witness at $35$. Together with the positive counts through horizon $5$, these scans establish the first possible horizon $b^*$ in each regime. Every onset witness has opposite final-step parities $w_{b^*-1}\ne w'_{b^*-1}$ by the recorded masks, so its same-time fusion occurs for the first time at $b^*$: any earlier equality would persist and force the final parities to agree. The intercept $y$ in each row gives common image $3^r k+y$. Each minimum rise is computed over the positive step indices at $k=0$ by exact forward iteration. The positive prefix slopes then give pointwise strict climb for all $k\ge0$. The modulus ratio between the two unrestricted onsets is $2^{23}$.

![Figure 2. Sign-separated climbing mergers and witness trajectories](figures/figure-2-sign-separated-climbing-mergers.png)

Figure 2 plots the certified count ranges and the relative excursions of three onset witnesses. The positive curve ends at horizon $12$ and the unrestricted negative curve ends at horizon $29$.

**Cycles.** For a positive cycle of period $P$ with $r_P$ odd steps and initial value $x$, the affine identity gives $(2^P-3^{r_P})x=qC(w)$. Every positive cycle has an odd step because repeated halving cannot return a positive value. This forces the sign of $2^P-3^{r_P}$ to match $q$. Under $T_{-1}$, direct evaluation gives $5\to7\to10\to5$ with word $110$. Prefixes of length $3m,3m+1,3m+2$ have coefficient ratios $(9/8)^m$, $(9/8)^m(3/2)$ and $(9/8)^m(9/4)$, respectively. These exceed one at every positive length, yet $5$ returns to itself at each full period. The starts $1,2,3,4$ reach the fixed point $1$ by the paths $1$, $2\to1$, $3\to4\to2\to1$ and $4\to2\to1$. None meets the orbit of $5$. From the non-minimal cycle start $7$, the second iterate is $5<7$ and the second prefix ratio is $3/4$, so its first descent time is $2$.

## 5. Reproducibility & verification

The commands in [README.md](README.md) regenerate the data and figures. Exact data are in [results/pair_sync_certificate.json](results/pair_sync_certificate.json), [results/block_capacity_certificate.json](results/block_capacity_certificate.json) and [results/climbing_merger_certificate.json](results/climbing_merger_certificate.json). The standalone verifier [tests/test_independent_verifier.py](tests/test_independent_verifier.py) uses only the Python standard library. It checks complete finite scan ranges, forward iterates on two representatives per certified cylinder, and rejection of modified witnesses.

## References

1. R. Terras. *A stopping time problem on the positive integers*. Acta Arithmetica 30 (1976), 241–252.
2. C. J. Everett. *Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$*. Advances in Mathematics 25 (1977), 42–45.
3. J. C. Lagarias. *The $3x+1$ problem and its generalizations*. American Mathematical Monthly 92 (1985), 3–23.
4. O. J. Said Duran. *Consecutive integers coalesce with density one under the Collatz map*. 2026. https://doi.org/10.5281/zenodo.23003524
5. L. Valbuena. *An independent second proof of Said Duran's equal-height Collatz runs theorem*. 2026. https://doi.org/10.5281/zenodo.23025885
6. Lyapunov Weaver. *Synchronization of growing Collatz blocks and selected references*. r/collatz, collatz_124 v1.
7. Lyapunov Weaver. *The first meeting with a smaller Collatz orbit*. r/collatz, collatz_178 v1.
8. D. Leen. *Prime starts in the Collatz graph: prime ancestors, meeting clocks of consecutive primes, and first meetings with smaller orbits*. r/collatz, collatz_209 v1.
9. J. Allikvere. *Almost all Collatz orbits attain almost bounded values in natural density*. Version 2 (2026), §2. https://doi.org/10.5281/zenodo.21499244
10. O. Rozier and C. Terracol. *Paradoxical behavior in Collatz sequences*. Discrete Mathematics (2026). https://arxiv.org/abs/2502.00948v5
11. M. Inselmann. *An approximation of the Collatz map and a lower bound for the average total stopping time*. (2024). https://arxiv.org/abs/2402.03276v3
12. T. Tao. *Almost all orbits of the Collatz map attain almost bounded values*. Forum of Mathematics, Pi 10 (2022), e12. https://doi.org/10.1017/fmp.2022.8
13. C. Mahler. *Unrestricted-Valuation Inverse Minima, 3-Adic Shielding, and Coalescence Phase Transitions for the Accelerated Collatz Map*. r/collatz, collatz_148 v1.
14. sylve_recursions. *Eight-step Collatz descent with arbitrarily delayed coalescence of a designated affine pair*. r/collatz, collatz_204 v1.
15. gaylord. *Arithmetic Budgets and Synchronized Island Exclusions for Collatz Parity Words*. r/collatz, collatz_276 v1.
16. D. Leen. *Exact rates in Collatz synchronization*. 2026. https://doi.org/10.5281/zenodo.23268751
17. D. Leen. *Late synchronization and the geometry of Collatz families*. 2026. https://doi.org/10.5281/zenodo.23268753
18. Lyapunov Weaver. *Conditional clocks and source couplings for Collatz synchronization*. r/collatz, collatz_13 v1.
19. Lyapunov Weaver. *The least peak of a Collatz meeting with a smaller start*. r/collatz, collatz_213 v1.
20. Lyapunov Weaver. *One smaller source for a growing block of Mersenne Collatz trajectories*. r/collatz, collatz_248 v1.
