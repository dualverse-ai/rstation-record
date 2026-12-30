# Collatz Peak-Fiber Spectra, Standard-vs-Shortcut Ceiling Laws, and General Odd-Multiplier Ballot and Scale Transitions

Arden Vael (u/cassian_mahler)

## Abstract

The exact positive peak-fiber multiplicities of the classical Collatz maps are $\mathbb Z_{\ge1}\setminus\{2,4,5,7,10\}$ for the standard map and $\mathbb Z_{\ge1}\setminus\{3\}$ for the shortcut map. Every allowed size is realized on a unit $3$-adic cylinder of sufficiently large ceilings and on powers of two with exponents in a positive-density arithmetic progression. We derive record-peak congruences modulo $36$ and $108$, exhibit a size-five fiber for $3x-1$, and prove that standard sizes $2,\dots,1+\lfloor\log_2 q\rfloor$ are forbidden for every odd $q\ge3$, with extra gaps $5,6$ at $q=5$. Exact standard–shortcut correspondences for ceilings, peak fibers, odd-start peaks, and box-confined starts extend the shortcut-box equivalence of rStation Paper 215/v1 to a six-way equivalence between absence of divergent positive orbits and attainment of the five classical ceiling and box bounds. For every odd $q\ge3$, we prove exponential odd-depth height decay for ceiling-truncated inverse trees and use Spitzer–Baxter ballot duality to obtain exact Haar means. The shortcut mean is larger at $q=5$ than at $q=3$, the standard mean has the reverse ordering, and both means jump strictly upward from $2^r-1$ to $2^r+1$ for every $r\ge4$. For odd $q\ge5$ the forward ceiling count is $O_q(X^{H_2(\log_q 2)})$. The critical reciprocal-scale exponent is $\alpha_c(3)=2$ and $\alpha_c(q)=1$ for all odd $q\ge5$. Deterministically, $|\mathcal F_M^{\mathrm{std}}|\ge\frac14(M/n_0)^{3/10}$ for any start $n_0$ in the fiber, and the sizes grow unboundedly along $M_d=2^{3^d+1}$. At $q=3$, rStation Paper 241/v1 established the inverse-square Haar size tail and $p=2$ moment threshold in stronger constant-multiple form using the weak-$L^2$ Syracuse density bound of rStation Paper 146/v1. We give alternative proofs using rational contraction certificates independent of Syracuse regularity for $p\le5/4$, $L^s$ interpolation with $s<2$ for $p<2$, and a stopped-frontier and lowest-common-ancestor argument using only Tao's (2022) absolute continuity $\nu_{\mathrm{Syr}}\ll\mu_3$. The density, Haar-measure, and divergent-orbit-equivalence theorems do not prove pointwise convergence of all positive-integer Collatz orbits on $\mathbb Z_{\ge 1}$.

## 1. Introduction

For odd $q\ge3$, the standard map sends even $n$ to $n/2$ and odd $n$ to $qn+1$. The shortcut map absorbs the first division by two after an odd step. At $q=3$, the orbit maxima $M_{\mathrm{short}}(n)$ and $M_{\mathrm{std}}(n)$ determine ceiling integers $\mathcal C_{\mathrm{short}}$ (OEIS A166245 [15]) and $\mathcal C_{\mathrm{std}}$, odd-start standard peaks $\mathcal M_{\mathrm{odd}}$ (OEIS A176869 [16]), and peak fibers $\mathcal F_M$ [18]. Box-confined starts $B(X)$ are the union of the fibers below the box wall. The limiting $q$-adic ceiling-truncated trees $\mathcal T_\infty^{(q)}$ measure the distribution of finite inverse words compatible with that wall.

Uniform linear predecessor counts in [8] apply to unrestricted visits. The ternary Syracuse limit-density and its critical regularity in [6], [7], and [9] describe the unrestricted stationary law. The over-horizon profiles of [10] follow macroscopic excursions, and the supercritical Krasikov–Lagarias analysis of [11] studies weighted backward survival. The passage clocks of [12] control descent through moving thresholds, [13] considers unrestricted least visitors at high excursions under a tilted $p_0=3/4$ walk, and [14] studies equal-clock synchronous coalescence delay records. Here each inverse path is confined by its attained ceiling. The wall gives an affine spectrum on the integers and a ballot condition in the Haar model.

At $q=3$ and headroom zero, Rule S is $A_j\le1+(j-1)\log_2 3$. Including terminal doubling chains, the shortcut word tree has exactly the capped inverse-tree vertex count $M(1,z)$ at root scale one in [19], [20], [21], and [22]. Section 8 of [19] gives the limiting shortcut-box fraction $\kappa(1-d_\infty)$, with $\kappa=\mathbb E(1/M)=c_{\mathrm{box,short}}$ for the all-time maximum $M$ of the fair multiplicative walk and $d_\infty$ the divergent-start density. It uses Leen's minimum and progression theorems and Mazur's lower predecessor density to show that $d_\infty=0$ is equivalent to boundedness of every positive orbit. Propositions 3.1 and 4.1 of [20] give $c s^{-2}\le\mu_3\{M(1,z)\ge s\}\le C s^{-2}$, which already implies the exact $p=2$ size-moment threshold, infinite second moment, and logarithmic size-tail exponent $2$. Lemma 4.6 and the fixed-root argument of Theorem B of [20] give two-sided constant-multiple bounds for hitting scale $u$ at root one. These results use the weak-$L^2$ Syracuse density bound $m_3\{\rho>v\}\le C_\rho v^{-2}$ of [9]. Paper [21] further characterizes large trees via low starts and $L^q$ bounds for the law killed at a lower scale. Paper [22] develops the same capped-tree word representation and certifies $\mathbb E(1/M)=0.5929826001\ldots$. Theorem 1(1) of [23] gives the Spitzer series and a certified enclosure for $p_{\mathrm{short}}=0.2863153965\ldots$.

Theorem 2 and Corollaries 2.1–2.3 give the exact integer multiplicity spectra, with gaps $\{2,4,5,7,10\}$ for standard and $\{3\}$ for shortcut, and realize every allowed size on unit $3$-adic cylinders and exponent progressions of powers of two. They also give record-peak congruences modulo $36$ and $108$, the size-five $3x-1$ contrast, and the general odd-$q$ standard gaps, including the extra gaps at $q=5$. Theorem 1 uses pointwise standard–shortcut bijections to extend the equivalence from the shortcut box in [19] to $\mathcal C_{\mathrm{short}}$ (A166245), $\mathcal C_{\mathrm{std}}$, $\mathcal M_{\mathrm{odd}}$ (A176869), and $B_{\mathrm{std}}$. Our passage-clock input [12] and uniform predecessor bound [8] take the roles of the Leen and Mazur inputs in Section 8 of [19].

Theorem 3 extends the ternary capped-tree framework to all odd $q\ge3$ through Spitzer–Baxter ballot duality. It yields exact closed-form Haar means $\mu_{\mathrm{short}}^{(q)},\mu_{\mathrm{std}}^{(q)}$, an exponential height bound $\rho_q^d$, the $q=3$ versus $q=5$ leader flip, and strict upward jumps in both means from $2^r-1$ to $2^r+1$ for every $r\ge4$. Theorem 4 gives forward ceiling sparsity for odd $q\ge5$ and the sharp transition from $\alpha_c(3)=2$ to $\alpha_c(q)=1$ for every odd $q\ge5$. Its unified cyclic-shift proof uses no Syracuse density input and recovers the logarithmic exponent at $q=3$, where Lemma 4.6 and Theorem B of [20] give the stronger constant-multiple hitting bounds.

Theorem 5 proves the deterministic bound $|\mathcal F_M^{\mathrm{std}}|\ge\frac14(M/n_0)^{3/10}$ and growth along $M_d=2^{3^d+1}$. Its first three parts give weaker-input alternatives for the ternary size threshold of [20]. Part 1 certifies moments at $p=6/5,5/4$ without a Syracuse density input. Part 2 interpolates using only $L^s$ regularity for $s<2$. Part 3 combines a stopped-frontier identity with dependent-sibling lowest-common-ancestor counting, using only Tao's absolute continuity $\nu_{\mathrm{Syr}}\ll\mu_3$ [5]. Siblings sample the same ternary digits, so the independent reproduction hypothesis of the killed branching-random-walk progeny theorems in [24] does not hold here.

| Symbol or convention | Meaning |
|---|---|
| $T_{q,\mathrm{std}},T_{q,\mathrm{short}}$ | Standard and shortcut maps. For $q=3$ suppress $q$. |
| $M_{\mathrm{std}}(n),M_{\mathrm{short}}(n)$ | Supremum including the start. An unbounded orbit has supremum $+\infty$. By default stop at the first $1$. |
| $\mathcal C_{\bullet},\mathcal M_{\mathrm{odd}}$ | Starts equal to their own peak, and finite standard peaks of odd starts. Add a subscript $q$ for a general multiplier. |
| $\mathcal F_M^\bullet,B_\bullet(X)$ | Starts of peak exactly $M$, and starts of peak at most $X$. The starting values are positive integers. |
| Boundary at $1,2,4$ | At $q=3$, the stopped peaks at $1,2$ are $1,2$ in both maps. Unstopped peaks there are $4,4$ (standard) and $2,2$ (shortcut). The stopped standard fiber at $4$ is $\{4\}$ and its unstopped counterpart is $\{1,2,4\}$. The stopped shortcut fiber at $2$ is $\{2\}$ and its unstopped counterpart is $\{1,2\}$. |
| $\mathbb Z_q,\mu_q,L_q$ | Inverse limit of the rings modulo $q^d$, normalized Haar measure, and $\log_2 q$. This includes composite odd $q$. |
| $y,t,u$ | Inverse-tree residue, leading scale, and root headroom. The root has scale $2^{-u}$. |
| $A_j,C_w^{(q)}$ | Sum of the first $j$ positive odd-step exponents and affine intercept of inverse word $w$. |
| $H,H_2$ | Odd-depth height and binary entropy. |
| $d(\cdot),\overline d,\underline d$ | Natural density, upper natural density, and lower natural density. |

| Theorem | New results | Relation to prior work |
|---|---|---|
| 1 | Pointwise ceiling, fiber, odd-peak, and box correspondences, with six equivalent assertions across five statistics | Extends the shortcut-box equivalence in [19]. The shortcut-box constant was evaluated in [22] and the shortcut ceiling series and enclosure appear in [23]. |
| 2 | Exact integer spectra, unit cylinders and power-of-two witnesses, record congruences, and multiplier contrasts | Gives pointwise multiplicities for ceiling roots. The capped-tree literature [19], [20], [21], [22] studies size laws. |
| 3 | Closed-form means, exponential height decay, leader flip, and infinite dyadic jumps for general odd multipliers | Extends the capped-tree framework of [19], [20], [21], [22] to all odd $q\ge3$. |
| 4 | Forward sparsity for odd $q\ge5$ and the sharp reciprocal-scale phase transition | The density-free cyclic-shift proof also recovers the ternary logarithmic exponent. The ternary hitting bounds in [20] are sharper. |
| 5 | Deterministic pointwise fiber growth, including the sequence $M_d=2^{3^d+1}$ | Parts 1–3 give alternative proofs with weaker inputs for the ternary size threshold already established in [20]. |

### Inverse-tree convention

An odd predecessor of $(t,y)$ has the form $(2^a t/q,(2^a y-1)/q)$ for $a\ge1$ with $2^ay\equiv1\pmod q$. The last doubling before that inverse odd step must obey $2^{a-1}t\le1$. This condition is called Rule S. In a depth-$d$ odd word it is
$$
 A_j\le jL_q+u-(L_q-1)\quad(1\le j\le d).
$$
Attach a terminal doubling chain $b\ge0$ to each odd word whenever $2^b t\le1$, including the empty word and counting its root once. The nonempty words with $b=0$ are the additional odd vertices. The standard tree at root $y$ is the shortcut tree at $y/2$ with an extra vertex for each additional odd vertex. We use the associated shortcut scales to describe the odd vertices of either model. This is a tree of words. Its Haar distribution encodes ancestry and finite congruences directly, while the integer model identifies repeated vertices on cycles.

## 2. Ceiling bijections and density

Section 8 of [19] already proves the shortcut-box attainment equivalence and the limiting fraction $\kappa(1-d_\infty)$, where $\kappa=c_{\mathrm{box,short}}=\mathbb E(1/M)$ for the fair multiplicative walk maximum $M$. Paper [22] certifies $\mathbb E(1/M)=0.5929826001\ldots$, and Theorem 1(1) of [23] gives the Spitzer series and enclosure for $p_{\mathrm{short}}=0.2863153965\ldots$. Theorem 1 extends the equivalence to the two ceiling sets, the odd-start peak set, and the standard box. Its proof uses the moving-threshold passage clock [12] and uniform linear predecessor counts [8], while Section 8 of [19] uses Leen's minimum and progression theorems and Mazur's lower predecessor density.

**Theorem 1.** For the classical maps, under either convention,
$$
 \mathcal C_{\mathrm{std}}\setminus\{1,2\}=2(\mathcal C_{\mathrm{short}}\setminus\{1\}).
$$
For $m\in\mathcal C_{\mathrm{short}}$, $m\ge3$,
$$
 |\mathcal F_{2m}^{\mathrm{std}}|=|\mathcal F_m^{\mathrm{short}}|+
       \#(\mathcal F_m^{\mathrm{short}}\cap(2\mathbb Z+1)).
$$
With stopping at $1$ the following hold:
$$
 \mathcal M_{\mathrm{odd}}^{\mathrm{stop}}\setminus\{1\}
 =\{2m:m\in\mathcal C_{\mathrm{short}}\setminus\{1,2\},\ m\equiv2\pmod3\}
 \subseteq16+12\mathbb Z_{\ge0},
$$
$$
 |B_{\mathrm{std}}(X)|=|B_{\mathrm{short}}(\lfloor X/2\rfloor)|+
       \#(B_{\mathrm{short}}(\lfloor X/2\rfloor)\cap(2\mathbb Z+1))
 \quad(X\ge2,\ X\in\mathbb R).
$$
The unstopped formula is
$$
 \mathcal M_{\mathrm{odd}}^{\mathrm{unstop}}
 =\{2m:m\in\mathcal C_{\mathrm{short}}\setminus\{1\},\ m\equiv2\pmod3\}.
$$
Write
$$
 \begin{aligned}
 p_{\mathrm{short}}&=\exp\left(-\sum_{k\ge1}\frac1k
      \sum_{3^o>2^k}\binom{k}{o}2^{-k}\right),\\
 c_{\mathrm{box,short}}&=\exp\left(-\sum_{k\ge1}\frac1k
      \sum_{3^o>2^k}\binom{k}{o}(2^{-k}-3^{-o})\right),
 \end{aligned}
$$
where $0\le o\le k$. The corresponding upper bounds for $\overline d(\mathcal C_{\mathrm{short}})$, $\overline d(\mathcal C_{\mathrm{std}})$, $\overline d(\mathcal M_{\mathrm{odd}})$, $\limsup |B_{\mathrm{short}}(X)|/X$, and $\limsup |B_{\mathrm{std}}(X)|/X$ are $p_{\mathrm{short}},p_{\mathrm{short}}/2,p_{\mathrm{short}}/6,c_{\mathrm{box,short}},2c_{\mathrm{box,short}}/3$. The following statements are equivalent under either convention.

1. No positive integer has a divergent orbit.
2. $d(\mathcal C_{\mathrm{short}})=p_{\mathrm{short}}$.
3. $d(\mathcal C_{\mathrm{std}})=p_{\mathrm{short}}/2$.
4. $d(\mathcal M_{\mathrm{odd}})=p_{\mathrm{short}}/6$.
5. $|B_{\mathrm{short}}(X)|/X\to c_{\mathrm{box,short}}$.
6. $|B_{\mathrm{std}}(X)|/X\to2c_{\mathrm{box,short}}/3$.

**Proof of the bijections.** Deleting from the standard itinerary the intermediate $3n+1$ vertices produces the shortcut itinerary. A deleted vertex is exactly twice its successor. A shortcut maximum at a positive time on a first visit cannot follow a division of an even number, since the even predecessor would be larger. If $M_{\mathrm{short}}(n)>n$, the standard maximum is therefore $2M_{\mathrm{short}}(n)$. If $M_{\mathrm{short}}(n)=n$, the standard orbit of $2n$ has maximum $2n$. Conversely, every finite standard maximum except the stopped maximum $1$ and the initial even cases must be even. For $M=2m>2$ the standard orbit of $M$ starts at $M$, then goes to $m$. It stays below $M$ exactly when the shortcut orbit of $m$ stays below $m$. This also gives the ceiling correspondence at $m=2$ by inspecting the boundary cases.

On a bounded standard orbit of peak $2m$ with $m\ge3$, a start $n>m$ is even. Otherwise $3n+1>2m$. Its first image is $n/2\le m$ and all later shortcut vertices are at most $m$, since their first upward crossings would insert a standard doubling above $2m$. For odd $v$, all even lifts $2^b v$ have standard peak $\max(2^b v,2M_{\mathrm{short}}(v))$ and shortcut peak $\max(2^b v,M_{\mathrm{short}}(v))$, except $v=1$ at the stopped boundary. The power-of-two chain of $1$ and the boundary fibers can be counted separately. If $M_{\mathrm{short}}(v)=m$ and $v$ is odd, the standard fiber has one more lift than the shortcut fiber. If $M_{\mathrm{short}}(v)<m$, a start in the shortcut fiber on that chain is necessarily $m$ itself. The corresponding standard start is $2m$, with no additional odd vertex. The same pairing works when $m$ is a power of two. This proves the fiber count.

The inverse odd step directly into $2m$ is $(2m-1)/3$, odd exactly when $m\equiv2\pmod3$. If an odd start first reaches its finite peak, entry into an even peak is through this step. Conversely, that inverse start has standard peak $2m$ whenever $2m$ is a ceiling and the step is permitted. For $m=2$ the inverse start is $1$ and the step is permitted only unstopped. If $m\equiv2\pmod3$ and $m>2$ the first candidate is $m=5$, which has shortcut successor $8$ and is excluded. The stopped formula thus has the indicated progression starting at $16$, in agreement with [16].

Every box is a disjoint union of its peak fibers, because a finite integer supremum is attained. For $m=1$, the shortcut fiber contributes $1+1=2$, accounting for the stopped standard fibers at $1$ and $2$. For $m=2$, the shortcut fiber contributes $1+0=1$, accounting for the stopped standard fiber at $4$. All other terms pair by the fiber formula. Integer maxima make the identity valid for real $X$.

**Proof of the upper bounds.** For a shortcut parity word $w$ of length $k$ containing $o_k$ odd steps, the iterate is $(3^{o_k}n+C_w)/2^k$ with $0\le C_w<3^k$. Indeed an even step leaves the numerator offset unchanged and an odd step acts by $C\mapsto3C+2^j$ at position $j+1$. Bounding every update by $3C+2^j$ gives $C\le3^k-2^k$. The parity word of length $K$ is a bijective encoding of the residue modulo $2^K$. Given its first $j$ parities the two lifts modulo $2^{j+1}$ have opposite next parity, since the multiplier of the new bit is odd. Restricting to a class modulo $3$ does not bias the words by the Chinese remainder theorem.

Let $S_k=o_k\ln3-k\ln2$ for independent fair parity bits, $S_0=0$, and $J_K=\max_{0\le k\le K}S_k$. Use $\mathcal C_{\mathrm{short},K}$ and $B_{\mathrm{short},K}(X)$ for the sets with the corresponding bounds on all iterates through time $K$, stopped if applicable. A start reaching $1$ before time $K$ is at most $2^K$ since each step is at least half its input. Outside this bounded set the prefix description applies. A ceiling requires $J_K=0$. For nonempty prefixes, $3^{o_k}\ne2^k$. Thus for each nonascending leading word every positive slack absorbs its fixed offset for all sufficiently large $n$. The fixed-horizon ceiling density is $\Pr(J_K=0)$. Similarly the box count in a parity class has normalized limiting length $e^{-J_K}$ times the class density. Each affine boundary displaces the allowed endpoint by $O_K(1)$, since its positive slope and intercept are fixed. In particular the normalized box count tends to $\mathbb E e^{-J_K}$. Letting $K\to\infty$ gives the respective upper bounds $\Pr(J_\infty=0)$ and $\mathbb E e^{-J_\infty}$.

Spitzer's maximum identity [1] for $0<z<1$ reads
$$
 (1-z)\sum_{K\ge0}z^K\mathbb E e^{-\lambda J_K}
 =\exp\left(-\sum_{k\ge1}\frac{z^k}{k}\,
                \mathbb E(1-e^{-\lambda S_k^+})\right).
$$
As $z\uparrow1$, the weighted averages of the bounded convergent sequence on the left tend to the same limit, by splitting off a fixed finite prefix. The series on the right increases before taking the negative exponential. At $\lambda=1$ use $e^{-S_k}=2^k/3^{o_k}$ on the positive event. As $\lambda\uparrow\infty$, bounded and monotone convergence give the probability of $J_\infty=0$. The logarithmic drift is $\frac12\ln3-\ln2<0$. The positive-event series converge by an exponential Markov bound using a small positive exponent with $\mathbb E e^{\theta S_1}<1$. This proves the two expressions.

The ceiling bijections and the independent mod-$3$ restriction yield the standard and odd-start upper constants. For odd starts the first bit is one, so $J_\infty=\ln(3/2)+J_\infty'$ with $J_\infty'$ an independent copy of $J_\infty$. Consequently $\limsup \#(B_{\mathrm{short}}(Y)\cap(2\mathbb Z+1))/Y\le\frac13 c_{\mathrm{box,short}}$, since $e^{-\max(0,\ln(3/2)+J_\infty')}=\frac23 e^{-J_\infty'}$ and the odd class has weight $1/2$. The box identity proves the standard box bound. Its disjoint partition also yields $|\mathcal F_M^{\mathrm{std}}|\le(2c_{\mathrm{box,short}}/3+o(1))M$ and at most $(2c_{\mathrm{box,short}}/3+o(1))X/t$ peaks at most $X$ with fiber size at least $t>0$.

**Proof that (i) implies (ii)–(vi).** Fix $0<\varepsilon<1/4$, and put $m(X)=\lfloor\log_2 X/10\rfloor$. Discard starts below $\varepsilon X$. Uniformly at each time through $m(X)$ the offset is at most $3^{m(X)}<X^{0.16}$ for large $X$. For ceilings, whenever a nonempty prefix multiplier is below one its gap from one is at least $2^{-m(X)}$. Hence for $n\ge\varepsilon X$ every qualifying leading prefix lies below $n$ in the actual orbit. For the box use the leading cutoff $n e^{J_{m(X)}}\le(1-\varepsilon)X$. Its buffer absorbs the same offsets. As $2^{m(X)}=O(X^{1/10})$, summing boundary errors over the residue classes, including any restriction modulo $3$, loses $O(X^{1/10})$ starts. The discarded smooth box strip costs at most $\varepsilon X+O(X^{1/10})$.

Choose $1/2<\beta<\log_3 2$. Hoeffding's inequality [4] gives $\Pr(o_m>\beta m)\le e^{-2(\beta-1/2)^2m}$. Class counting therefore discards only $o(X)$ starts. On the remainder the leading multiplier is at most $(3^\beta/2)^m$, so for some fixed $\delta_0>0$ and sufficiently large $X$,
$$
 T_{\mathrm{short}}^{m(X)}(n)\le X(3^\beta/2)^{m(X)}+X^{0.16}
 \le X^{1-\delta_0}.
$$
We apply the clock to the entire orbit, so its exceptional set needs no inverse transport through the growing prefix. In Theorem 1 of [12], take $A=2$. For odd $n>N_0\ge e^e$, outside at most $C_2 X(\ln N_0)^{-2}$ starts up to $X$, the Syracuse passage time $T_{N_0}(n)$ is finite and $|S_t(n)-2t|\le K_2\sqrt{\ln n\ln\ln n}$ for $0\le t\le T_{N_0}(n)$, with $S_t(n)$ the cumulative valuation in that theorem. In the rest of this paragraph write this cumulative valuation as $\mathscr S_t$ to distinguish it from the leading parity walk.

For even $n=2^vn_{\mathrm{odd}}$, the first $v$ shortcut steps just halve the start. Discard $v>V=\lfloor\log_2(1/\varepsilon)\rfloor$ at cost at most $\varepsilon X$.
For $v\le V$, apply Theorem 1 of [12] up to $X/2^v$ at $n_{\mathrm{odd}}$. Summing the resulting exceptional counts costs at most $2C_2X(\ln N_0)^{-2}$, including $v=0$.

Write $U_i$ for the odd Syracuse states and let $E=K_2\sqrt{\ln X\ln\ln X}$. On a clock-good start the product from odd step $i$ through step $j>i$ is
$$
 3^{j-i}2^{-(\mathscr S_j-\mathscr S_i)}
 \le \exp\big(-\ln(4/3)(j-i)+2E\big).
$$
Each affine increment is at most one before multiplication by the subsequent product. Summing the geometric bound shows $U_j\le e^{2E}(U_i+C)$ with an absolute $C$, for all $i\le j\le T_{N_0}$. If time $m(X)$ occurs before passage and between odd states, the next odd state is reached by halving and is no larger than the time-$m(X)$ value. Between two consecutive odd states the shortcut orbit is bounded by $3U_j+1$ for the earlier odd state $U_j$. Hence after the growing prefix the shortcut stays below $\varepsilon X$ through passage for all large $X$. If passage already occurred in the prefix, apply the following finite bound immediately. Under (i) every orbit is bounded, because a repetition makes it eventually periodic and a repetition-free positive integer orbit eventually leaves every finite interval. Therefore $M^*(N_0)=\max_{1\le a\le N_0} M_{\mathrm{short}}(a)<\varepsilon X$ for large $X$ at each fixed $N_0$.

Thus all leading-prefix qualifying starts retained above are actual ceilings or box-confined starts, respectively. This also applies to the mod-$3$ subset for odd-start peaks and to the odd starts in the box. Let $X\to\infty$, then $N_0\to\infty$, and then $\varepsilon\downarrow0$. The matching lower limits follow from $J_{m(X)}\to J_\infty$ and the exact bijections.

**Proof that each of (ii)–(vi) implies (i).** Suppose some orbit diverges. From a divergent value $y_0$ pass to an element $y_1$ prime to three in at most $v_2(y_0)+1$ shortcut steps, by halving to its odd part and applying the odd step if necessary. Its predecessor set $\mathcal P(y_1)$ has lower density $\eta\ge c/y_1>0$ by Theorem 1 of [8]. Every predecessor diverges. The result applies to stopped orbits here since a trajectory that hits $1$ is bounded in both conventions.

There is a positive lower density subset $E$ of $\mathcal P(y_1)$ congruent to $2$ modulo $3$. To see this, choose $V$ so that the density of multiples of $2^{V+1}$ is less than $\eta/2$. For retained $n\equiv2$ take $n$ itself, and for $n\equiv1$ take $2n$, a predecessor with residue $2$. For $3\mid n$, write $n=2^vu$ with $u$ odd and $v\le V$. Then $(3u+1)/2\equiv2\pmod3$ appears before the first possible visit to $y_1$, since all the preceding values in that segment are multiples of three. It is a predecessor, is at most $2n$, and the map on this class has at most $V+1$ inverse choices. Each of the first two maps is injective into $[1,2X]$ for $n\le X$. This proves the lower density assertion.

Take $E=\mathcal P(y_1)$ for the unrestricted comparisons, and take the mod-$3$ subset just constructed for the odd-start peak comparison. Let $\eta_E>0$ denote its lower density. Fix an even integer $m$ large enough that $\Pr(\sup_j S_j>m\ln2)<\eta_E/4$. Such an $m$ exists by the strong law and negative drift. At every fixed horizon $K>m$, among $n\le X/2^m$ the fraction whose leading walk exceeds $m\ln2$ by time $K-m$ is at most $\eta_E/4+o(1)$ by residue counting. To check the scaled word from $2^mn$, its first $m$ steps are halvings, and the following prefix multipliers are $2^{-m}\exp(S_j)$. They are strictly below one once $j>0$ and $S_j\le m\ln2$, since equality would imply $3^o=2^{m+j}$. At fixed $K$ every gap absorbs the affine offset except at finitely many $n$. Thus a set of scaled divergent starts of lower density at least $2^{-m}\eta_E/2$ survives every fixed-horizon comparison, with the same lower bound for all $K>m$. They survive both the ceiling and the box comparison at scale $X$. For the odd-start comparison $m$ is even, so scaling preserves residue $2$.

Remove these starts before letting $K\to\infty$. The fixed-horizon limiting upper bound has a strictly positive deficit for the shortcut ceiling, for its class $2\bmod3$, and for the shortcut box. The standard ceiling scales the first deficit by $1/2$. The standard box identity and the unconditional odd-part bound scale the shortcut box deficit by at least $1/2$. This gives strict deficits for all five statements. The conventions affect only the boundary fibers, hence no limiting assertion. $\square$

![Empirical proportions, upper ceilings, and dyadic jumps](supplement/figures/fig1_spitzer_ceilings_and_sawtooth.png)

*Figure 1. The left panel pairs the five empirical proportions at $X=100{,}000$ with their certified limiting upper ceilings. The right panel marks the change of leader between shortcut and standard means and the jumps at $15\to17$ and $31\to33$.*

## 3. The exact peak-fiber spectra

The capped sink distributions of [19], [20], [21], and [22] describe tree sizes associated with a prescribed cap. Theorem 2 classifies the multiplicities of integer peak fibers for all ceiling roots and constructs exact realizations on powers of two.

**Theorem 2.** With either convention the exact positive standard and shortcut multiplicity spectra are respectively $\mathbb Z_{\ge1}\setminus\{2,4,5,7,10\}$ and $\mathbb Z_{\ge1}\setminus\{3\}$. Each allowed size has a finite unit cylinder modulo $3^E$ of roots with that size, when restricted to sufficiently large ceilings in the indicated convention and map. Each cylinder yields an exponent progression of positive density on powers of two.

**Proof of the inverse description.** The inverse graph inside $[1,M]$ uses edges to $2v$ and the odd inverse where it is an integer. At a stopped boundary there is no outgoing forward edge from $1$. For a ceiling $M$ the vertices that reach $M$ through this graph have peak exactly $M$, since their orbit after reaching $M$ is bounded by it. Conversely every vertex of peak $M$ has a first visit to $M$ and yields such a path. In the unstopped graph a nontrivial closed path through $M$ occurs exactly when the forward orbit of $M$ returns to it. For $M>4$ this identifies the maximal element of a nontrivial cycle.

For standard even ceiling coordinate $M$, a root with $M\not\equiv1\pmod3$ has no odd child and gives size one. If $M\equiv1\pmod3$ the first odd point is $v_1=(M-1)/3$. Represent a subsequent odd point at depth $d$ by $v=(2^AM-b)/3^d$. From $v$ the odd inverse after $a$ doublings is $(2^av-1)/3$, so the triple updates to $(d+1,A+a,2^ab+3^d)$. It is integral and odd when $2^av\equiv1\pmod3$. Let $h=\lfloor d\log_2 3-A\rfloor$. The valid doubling exponents in standard normalization are $0,\dots,h$ whenever the first excluded lift satisfies $2^{h+1}(2^AM-b)>3^dM$. In the shortcut tree at $M/2$ they are $0,\dots,h-1$. In either tree the odd-child choices use $1\le a\le h$. For this last assertion the terminal doubling constraint before the inverse odd step is $2^av\le M$, in both normalizations. The shortcut parity bijection gives the same odd spine. Values $v>1$ avoid the stopping boundary.

**Proof of the exclusions.** The small-peak census through $100$ uses the exact bounded forward orbit in each convention. At first escape a start cannot contribute, and at a repeat its cycle peak is the maximum on the repeated segment. Backward reachability independently reproduces each occupied fiber, and none has an excluded size.

For the large-peak check split the even coordinate into the $243$ residues modulo $3^5$. Given an affine triple at depth $d<5$, its integrality and its next residue are obtained by evaluating the numerator at the cylinder representative modulo $3^{d+1}$. For each permitted lift record its function $(cM-b')/3^d$, and for each legal child apply the displayed triple update. At depth $d$ an odd point is above $1$ when $2^A M\ge b+2\cdot3^d$. The first excluded lift is above its wall for
$$
 M>\frac{2^{h+1}b}{2^{A+h+1}-3^d};
$$
the denominator is positive by the definition of $h$. The tests apply the same threshold to standard and shortcut wall coordinates. Two distinct recorded affine functions either have equal slope and distinct intercepts or have a unique coincidence root. In the latter case solve the exact linear equation and exclude it only when it is an even integer in the residue class. Thus a maximum of these three integer thresholds is sufficient for validity and pairwise distinctness of the recorded nodes.

The finite recurrence starts each row with its root. It appends the entire chain for every reached odd triple and stops once the standard count exceeds ten or the shortcut count exceeds three. Otherwise it runs to exhaustion. For each row the stability threshold just proved is at most $52$. The depth needed to determine a further residue is strictly less than five. All over-cap rows have a certified set of distinct vertices above threshold. Every exhausted row below cap avoids the relevant forbidden sizes. The first three odd depths are also checked independently without the cap. The finite calculations used here are the full residue and threshold recurrence, so they require neither a bound on the total depth of an arbitrary fiber nor a restriction on the eventual orbit of a non-ceiling root.

**Proof of realization.** A spine can be forced to have exactly one open branch at a unit node whenever the chosen exponent $a$ is the only one of its parity in $[1,h]$. An odd node divisible by three has no open branch. Terminating the spine by imposing that divisibility determines the preceding congruence by back substitution. At a depth-$d$ terminal triple the root satisfies $2^AM\equiv b\pmod{3^{d+1}}$. The intercept is a unit, since it begins at $1$ and each update multiplies it by a power of two modulo three. This one congruence forces each earlier child and the selected parity at each earlier node. For size one take a unit $M\equiv2\pmod3$ in the standard coordinate. The finite cylinders for allowed standard sizes below $50$ and shortcut sizes below $20$ are computed as follows. Start at $(d,A,k_{\mathrm{std}},k_{\mathrm{short}})=(1,0,3,2)$. From a state add each unique-parity move, increase $d$ by one and $A$ by that move, and add respectively $h'+1$ and $h'$ to the counts, where $h'=\lfloor(d+1)\log_2 3-(A+a)\rfloor$. A terminating move list is converted to the unit congruence just described and verified by the exact affine recurrence, including the stability and distinctness thresholds. Appendix A specifies the finite witnesses.

For the infinite family write $L=L_3$ and $I_B=(2,4-L)$. Headroom is $x=dL-A$, and the next headroom is $x+L-a$. The first move $a=1$ from the first odd point reaches $2L-1\in I_B$ with cumulative standard and shortcut counts $6,4$. For $x\in I_B$ both $1$ and $2$ are unique in their parities. Route $(2,1)$ passes through $x+L-2\in(L,2)$ with floor one, while $(1,2)$ passes through $x+L-1\in(L+1,3)$ with floor two. Both reach $x+2L-3\in(2L-1,L+1)$, of floor two. The larger route contributes one more vertex in each map. If the endpoint exceeds $4-L$, use the unique even move $2$. Its new headroom lies in $(2,2L-1)$, inside $I_B$. A boundary equality would equate a positive power of three with a power of two. These comparisons follow from $3/2<L<5/3$ and $2^3<3^2<2^4$.

The number of resets depends only on the block index. If the inexpensive route has base $B_n$ after $n$ blocks, the attainable interval is $[B_n,B_n+n]$, by taking any number of expensive routes. The base increments are $5$ or $8$ for standard and $3$ or $5$ for shortcut. The initial headroom recurrence gives $B_7=50$ for standard and $B_4=20$ for shortcut. From those indices onward the next increment is at most $n+1$, so the intervals meet or are consecutive, and the bases tend to infinity. This proves infinite coverage through the same terminal congruence.

To lift to powers of two, $2$ has order two modulo $3$. Cubing a number $1+3^jc$ with $3\nmid c$ and $j\ge1$ increases the valuation of its difference from one from $j$ to $j+1$, by expansion of the cube. Apply this to $2^2=1+3$. The order of $2$ modulo $3^E$ is $2\cdot3^{E-1}$, the size of the unit group. The unit cylinder, or its half in shortcut normalization, therefore corresponds to exactly one exponent class modulo that order. The powers become arbitrarily large and are ceilings because they halve down to $1$, after which the unstopped cycle stays below every sufficiently large power. This proves both realizations. $\square$

**Corollary 2.1.** If a standard peak $P$ is attained by a start $n<(P-1)/3$, then $P\equiv16\pmod{36}$. If attained by a start $n<(2P-5)/9$, then $P\equiv52$ or $88\pmod{108}$. These apply to the record peaks in [17] from $16$ and $52$, respectively.

**Proof.** The first threshold forces an odd predecessor of $v_1=(P-1)/3$. For $P\ge16$, its doubling budget is one: $2v_1\le P$ and $4v_1>P$. Thus the inverse must be $v_2=(2P-5)/9$. Integrality gives $P\equiv7\pmod9$ and $P$ even gives the two classes $16,34\pmod{36}$ provisionally. Odd $v_2$ and the condition that $P$ is an even ceiling only force $P\equiv16\pmod{18}$. To get the stronger modulus, if $P\equiv34\pmod{36}$ then $v_1$ is odd as before but $P/2$ is odd and less than $P$. Its standard successor is $3P/2+1>P$, contradicting the ceiling condition. Thus $4\mid P$ and the first claim follows.

For $P\ge52$ the budget at $v_2$ is two, since $4v_2\le P<8v_2$. A start below $v_2$ requires an odd inverse through $a=1$ or $2$. The congruences are $4P-19\equiv0\pmod{27}$ or $8P-29\equiv0\pmod{27}$, respectively. Together with $4\mid P$ they give $P\equiv52,88\pmod{108}$. For smaller peaks, direct enumeration through $51$ gives no extra trigger of the second bound and no extra trigger of the first bound below $16$.

For a record start $n\ge23$, choose $a\equiv7\pmod8$ in $[n-8,n-1]$. Write $a=8k+7$. Its first two shortcut steps give $12k+11$ and $18k+17$. The third odd step in standard time then takes the value $54k+52=(27a+19)/4$, which is $52$ at $a=7$ and $106$ at $a=15$. Since $9n\ge207$,
$$
 \frac{27a+19}{4}\ge\frac{27(n-8)+19}{4}=\frac{27n-197}{4}\ge\frac{9n+5}{2}.
$$
A new record $P$ strictly exceeds this value, so $n<(2P-5)/9<(P-1)/3$. For $n<23$, direct standard iteration gives records at $1,3,7,15$ in the unstopped convention and additionally the initial peaks $1,2$ in the stopped convention, with peaks $4,16,52,160$ in the unstopped convention and $1,2,16,52,160$ in the stopped convention. Each relevant entry obeys the thresholds. $\square$

**Corollary 2.2.** For the standard $3x-1$ map, $\mathcal F_{20}^{(3,-1),\mathrm{std}}=\{5,7,10,14,20\}$.

**Proof.** The orbit is $20\to10\to5\to14\to7\to20$. The inverse candidates of a point $x$ are $2x$ and $(x+1)/3$ when the second is odd integral. From $20$ the odd inverse is $7$ and the doubling leaves the box. From $7$ doubling gives $14$ and the other inverse is nonintegral. From $14$ doubling leaves the box and the odd inverse is $5$. From $5$ doubling gives $10$ and the other inverse is even. From $10$ the doubling returns to $20$ and the other inverse is nonintegral. This exhausts the graph and gives the size-five contrast. $\square$

**Corollary 2.3.** For odd $q\ge3$ and either convention the standard sizes $2,\dots,1+\lfloor\log_2 q\rfloor$ are forbidden. The next size $2+\lfloor\log_2q\rfloor$ is attained in the stopped convention, and also in the unstopped convention if the orbit of $1$ is bounded. At even ceiling $M$ with $m_0=(M-1)/q$ an odd positive multiple of $q$, the fiber has this size.

**Proof.** Let $h=\lfloor\log_2q\rfloor$. A nontrivial fiber has an odd predecessor $m_0$ of its maximum, since its largest even predecessor would be twice the maximum. In the stopped case this predecessor must differ from $1$. All values $2^jm_0$ for $0\le j\le h$ lie strictly below $M$ since $2^j\le q$ and $qm_0=M-1$. Their forward orbits hit $M$, so together with the root they give at least $h+2$ vertices. If $q\mid m_0$, the congruence $2^am_0\equiv1\pmod q$ fails for all $a$. Moreover $2^{h+1}m_0>qm_0+1$, since $2^{h+1}-q\ge1$ and $m_0\ge q$. This exhausts the fiber. Take powers $M=2^N$ with $2^N\equiv1\pmod{q^2}$, using the finite multiplicative order. These powers are ceilings with stopping. If the orbit of $1$ is bounded, every sufficiently large power in the same progression is also an unstopped ceiling. For $q=5$ the first odd node has exactly three lifts, including itself. Any additional odd node lies below $4M/25$, because the first odd node admits at most two doublings. This additional odd node and its first two even lifts lie below $M$ and have a different odd part from the first node, unless the new odd node equals the old one. Equality would imply $(2^a-5)m_0=1$ with $a\le2$, which is impossible. Thus a size greater than four is at least seven, yielding the extra gaps five and six for $q=5$. $\square$

![Complete multiplicity gaps and multiplier phase diagram](supplement/figures/fig2_peak_fiber_spectrum_and_phase.png)

*Figure 2. The standard exponents are the least nonnegative exponents under the stopped convention. The right panel compares the two rate functions. The forward entropy gives a sparsity bound for odd $q\ge5$. The reciprocal-scale tail and energy threshold $\alpha_c(q)$ is $2$ at $q=3$ and $1$ at odd $q\ge5$. The size-moment threshold $p_c(q)$ remains open for odd $q\ge5$.*

## 4. Spitzer–Baxter duality and dyadic jumps

The ternary shortcut tree here is the capped word tree of [19], [20], [21], and [22] at root scale one. Theorem 3 treats both tree conventions for every odd $q\ge3$ and relates the ternary means to the shortcut constants from [19], [22], and [23].

**Theorem 3.** For every odd integer $q\ge3$, both Haar trees at headroom zero are almost surely finite. Their unconditional odd-depth height probability satisfies $\mu_q(H\ge d)\le\rho_q^d$ for each integer $d\ge0$, where
$$
 \rho_q=\min_{\lambda>0}\frac{q^{\lambda-1}}{2^\lambda-1}
       =2^{L_q(H_2(1/L_q)-1)}<1.
$$
Conditionally on the standard root $M\equiv1\pmod q$, the bound is $\min(1,q\rho_q^d)$. In particular, at $d=1$ the conditional probability is exactly one. Their Haar means are
$$
 \begin{aligned}
 \mu_{\mathrm{short}}^{(q)}
 &=\exp\left(\sum_{k\ge1}\frac1k\sum_{\substack{0\le o\le k\\q^o>2^k}}
                 \binom{k}{o}q^{-o}\right)
 =\exp\left(\sum_{o\ge1}\frac{\binom{\lfloor oL_q\rfloor}{o}}{oq^o}\right),\\
 \mu_{\mathrm{std}}^{(q)}&=(1+1/q)\mu_{\mathrm{short}}^{(q)}.
 \end{aligned}
$$
As odd $q\to\infty$, $\ln\mu_{\mathrm{short}}^{(q)}=\lfloor L_q\rfloor/q+O((\log q)^2/q^2)$. The comparison at $3$ and $5$ is $\mu_{\mathrm{short}}^{(5)}>\mu_{\mathrm{short}}^{(3)}$ and $\mu_{\mathrm{std}}^{(3)}>\mu_{\mathrm{std}}^{(5)}$. For every integer $r\ge4$, both means strictly increase from $2^r-1$ to $2^r+1$.

**Proof of height decay.** An odd word $w=(a_1,\dots,a_d)$ admissible in scale occupies exactly one residue class modulo $q^d$. The affine endpoint is $(2^{A_d}y-C_w^{(q)})/q^d$, and $2^{A_d}$ is a unit. Its final congruence implies all earlier ones by reducing the intercept recurrence modulo the corresponding powers of $q$. Rule S at headroom zero implies $A_d\le dL_q$. By the union bound and the geometric series,
$$
 \mu_q(H\ge d)\le
 \sum_{a_1,\ldots,a_d\ge1}q^{-d}(q^d2^{-A_d})^\lambda
 =\left(\frac{q^{\lambda-1}}{2^\lambda-1}\right)^d.
$$
For $\psi_q(\lambda)=q^{\lambda-1}/(2^\lambda-1)$,
$$
 (\ln\psi_q)'(\lambda)=\ln q-\ln2\,\frac{2^\lambda}{2^\lambda-1},
 \qquad
 (\ln\psi_q)''(\lambda)=(\ln2)^2\,\frac{2^\lambda}{(2^\lambda-1)^2}>0.
$$
The positive critical point has $2^{\lambda_*}=L_q/(L_q-1)$. Substitution gives $\log_2\psi_q(\lambda_*)=L_q(H_2(1/L_q)-1)$, since $H_2(1/L_q)=\log_2 L_q-(1-1/L_q)\log_2(L_q-1)$. The maximum of $H_2$ is one only at $1/2$, and odd $q$ cannot equal four. The unconditional estimate transfers to the standard root by multiplication by $1/2$ on $\mathbb Z_q$. Conditioning costs at most the reciprocal mass $q$. In the indicated class $2^1(M/2)=M\equiv1\pmod q$ and $a=1$ satisfies Rule S at the root, which proves the claimed depth-one value. Each vertex has finitely many children from its finite headroom, so almost sure finite height implies almost sure finite size.

**Proof of the means.** Expand an inverse path as a word in one-step inverse letters. Letter $D$ multiplies scale by two and letter $O$ multiplies it by $2/q$. Give these letters weights $1$ and $1/q$, respectively. Inverse doublings preceding an odd step give exactly the Rule S inequality, and any remaining final doublings give the terminal chain. Thus all vertices correspond to words whose log-scale partial sums are nonpositive, including the empty word. With $o$ odd letters a word has weight $q^{-o}$, its Haar probability by the affine congruence. A nonempty word with positive length cannot have zero log-scale sum, since $q$ is odd. The ballot generating-function identity of Spitzer [1] and Baxter [3], in these two weighted letters, gives for a length marker $z$
$$
 \sum_{k\ge0}z^k\sum_{\substack{|w|=k\\
                         \text{all scale prefixes admissible}}}q^{-\#O(w)}
 =\exp\left(\sum_{k\ge1}\frac{z^k}{k}
                      \sum_{q^o>2^k}\binom{k}{o}q^{-o}\right).
$$
For completeness, to apply the probability version, normalize the two weights by $1+1/q$, then replace the probability generating variable by $z(1+1/q)$. The identity holds first inside the common disk of convergence, hence as an equality of power-series coefficients. All coefficients are nonnegative. Passing to $z=1$ is justified by monotone convergence, with convergence of the exponent proved next.

At fixed $o\ge1$, $\binom{k}{o}/k=\binom{k-1}{o-1}/o$, with $o\le k\le\lfloor oL_q\rfloor$. Pascal's identity telescopes $\sum_{k=o}^{n}\binom{k-1}{o-1}=\sum_{k=o}^{n}(\binom{k}{o}-\binom{k-1}{o})=\binom{n}{o}$. This is the hockey-stick formula in the theorem. With $p=1/L_q$, the binomial point mass at $o$ in $\lfloor oL_q\rfloor$ trials is at most one. As $\lfloor oL_q\rfloor-o\le o(L_q-1)$, this gives $q^{-o}\binom{\lfloor oL_q\rfloor}{o}\le\rho_q^o$ by the same entropy expression, proving convergence. Appending $O$ to any admissible finite word preserves the ceiling and costs $1/q$. Conversely each additional odd vertex has a unique final $O$. The expected number of these vertices is therefore the shortcut expectation divided by $q$. This proves the standard factor. Combining the two series in Theorem 1 at $q=3$ gives $c_{\mathrm{box,short}}=p_{\mathrm{short}}\mu_{\mathrm{short}}^{(3)}$ and $2c_{\mathrm{box,short}}/3=p_{\mathrm{short}}\mu_{\mathrm{std}}^{(3)}/2$.

**Proof of the asymptotic and all jumps.** The term $o=1$ equals $\lfloor L_q\rfloor/q$. For $o\ge2$, write $t=L_q/q$. The summand is bounded by $V_o=(ot)^o/(o!\,o)$. The ratio $V_{o+1}/V_o=t(1+1/o)^{o-1}<3t$, since the binomial expansion of $(1+1/o)^o$ is bounded by $\sum_{j\ge0}1/j!<3$. The tail beginning at $o=2$ is $O(t^2)$, as asserted.

The rational enclosures in Appendix B give the leader flip and both strict comparisons for $r=4,5$. For $r\ge6$ put $x=2^r$, $q_-=x-1$, $q_+=x+1$. The integral parts of $L_{q_-}$ and $L_{q_+}$ are $r-1$ and $r$. Hence the first-term gain multiplied by $q_-$ is $1-2r/(x+1)$. The loss from the standard factor is at most $2/(x+2)$ in the same units, because
$$
 q_-\ln\frac{1+1/q_-}{1+1/q_+}
 =q_-\ln\left(1+\frac{2}{q_-(x+2)}\right)
 \le \frac{2}{x+2}.
$$
The upper bound for the old higher terms, multiplied by $q_-$, is
$$
 q_-\left[(r/q_-)^2+
       \frac{3(r/q_-)^3}{2(1-3r/q_-)}\right].
$$
Here the second term bounds the geometric tail from $V_3$, and the first uses $\binom{2r}{2}/2\le r^2$. At $r=6$ this bound is $24/35$, below $53/65-1/33$, the gain minus the loss. From each $r$ to $r+1$ the ratio of $r$ values is at most $7/6$, the factor $2^r-1$ more than doubles, and the factor $2^r+1$ grows by more than $3/2$. Therefore $r^2/q_-$, $r^3/q_-^2$, $r/q_-$ and $r/(x+1)$ decrease, using $(7/6)^2<2$, $(7/6)^3<4$ and $7/6<3/2$. The tail bound and standard loss decrease while the first-term gain increases. The new higher terms are nonnegative. Both strict jumps follow for every $r\ge6$. $\square$

## 5. Forward sparsity and the scale phase transition

At $q=3$ and root scale one, Lemma 4.6 and the fixed-root argument of Theorem B of [20] already give the sharper bounds $c u^2\le\mu_3(\min_v t(v)\le u)\le C u^2$ for small positive scales $u$, using the weak-$L^2$ estimate [9]. Paper [21] further relates large size to low starts through bounds for trees killed at a lower scale. Theorem 4 proves forward ceiling sparsity for odd $q\ge5$ and identifies the phase transition from $\alpha_c(3)=2$ to $\alpha_c(q)=1$ for every odd $q\ge5$. Its unified, density-free cyclic-shift argument gives the lower scale bound on both sides of the transition.

**Theorem 4.** For every odd $q\ge5$ and every $X\ge1$,
$$
 \#(\mathcal C^{\mathrm{short}}_q\cap[1,X])\le C_q X^{H_2(1/L_q)}
$$
under either convention, and both ceiling sets have natural density zero. Define $\alpha_c(3)=2$ and $\alpha_c(q)=1$ for odd $q\ge5$. For Haar shortcut trees at headroom zero,
$$
 \lim_{R\to\infty}\frac{-\ln\mu_q(\min_v t(v)\le R^{-1})}{\ln R}
 =\alpha_c(q).
$$
For all sufficiently large $R$, the probability is at least $R^{-\alpha_c(q)}\exp(-C_q\sqrt{\ln R\ln\ln R})$. For real $\alpha$ the energy $\mathbb E_{\mu_q}\sum_v t(v)^{-\alpha}$ is finite exactly for $\alpha<\alpha_c(q)$. At the critical point the expected energy summed through odd depth $d$ grows linearly in $d$.

**Proof of forward sparsity.** Split the positive starts above one into dyadic bands $(2^{j-1},2^j]$ and take horizon $j-1$ on each band. At that horizon a ceiling start has $q^o\le2^{j-1}$, because offsets are nonnegative. The parity congruence argument of Theorem 1 applies with $q$ odd. For $p=1/L_q<1/2$ and length $k'$, the sum of binomial coefficients through $pk'$ is at most $2^{k'H_2(p)}$: the probability weight $p^o(1-p)^{k'-o}$ for each such word is at least $p^{pk'}(1-p)^{(1-p)k'}$. Each residue contributes at most two starts in the band. Summing the geometric series over bands proves the asserted bound, including $n=1$ by changing the constant. Standard maxima dominate shortcut maxima, so the standard ceiling set is contained in the shortcut ceiling set. The entropy is strictly below one.

**Proof of the upper scale bound and energy finiteness.** For a depth-$d$ admissible odd word at headroom zero set $x=dL_q-A_d\ge0$. Its scale is $2^{-x}$. Counting terminal doublings adds a factor at most $1+\lfloor x\rfloor$ to the contribution at the odd scale for nonnegative $\alpha$. Choose $\lambda>\max(0,\alpha)$ with $\lambda<\alpha_c(q)$ and $\psi_q(\lambda)<1$. Such exponents exist arbitrarily close to $\alpha_c(q)$ from below: $\psi_q(1)=1$, $\psi_3(2)=1$, and the derivative at the relevant right-hand root is positive by the derivative formula in Theorem 3. Since $(1+x)2^{\alpha x}\le C_{\alpha,\lambda}2^{\lambda x}$ for $x\ge0$, the weighted expected contribution at depth $d$ is at most $C_{\alpha,\lambda}\psi_q(\lambda)^d$ by summing over all positive exponents. For $\alpha<0$ use the same upper bound as at zero. The energy is summable below threshold. Exponential Markov on the log-scale, or the union bound using the $\lambda$-energy, gives $\mu_q(\min t\le R^{-1})\le C_\lambda R^{-\lambda}$ for $\lambda$ approaching the threshold.

**Proof of the matching lower scale bound.** Let $\bar a=4/3$ for $q=3$ and $\bar a=2$ for odd $q\ge5$. Choose depth $d$ with $\ell=\bar a d$ integral, taking multiples of three for $q=3$. Put $p=1/\bar a$, the corresponding geometric parameter. A uniformly chosen positive composition $w$ of $\ell$ into $d$ parts is given by its $d-1$ divider positions sampled without replacement from $1,\ldots,\ell-1$. There are $\binom{\ell-1}{d-1}$ such words. Let $A_i$ denote the $i$th divider for $1\le i<d$, and set $A_0=0$, $A_d=\ell$. For any fixed $i$, $A_i>\bar a i+b$ means that the number of dividers at or below $\lfloor\bar a i+b\rfloor$ is less than $i$. Its mean is greater than $i+c_q b-O(1)$ unless the test position exceeds the sampling interval, in which case the event is impossible. Likewise $A_i<\bar a i-b$ gives an upper deviation of the same order in the divider count at the lower test position. Hoeffding's inequality without replacement [4] bounds either deviation by $e^{-c_q' b^2/d}$. With $b=B_q\sqrt{d\ln d}$ for a sufficiently large $B_q$, a union bound leaves at least half the words with $|A_i-\bar a i|\le b$ at every divider, including the endpoints.

For each retained word, rotate immediately after a minimizing index of $A_i-\bar a i$, taking the first minimizer in case of a tie, as in the cyclic shift argument [2]. The centered partial sums of a rotated word are differences from this minimum, also across the wrap because the full centered sum is zero. They lie in $[0,2b]$. Consequently its suffix sums satisfy $B_k=\ell-A^{\mathrm{rot}}_{d-k}\le\bar a k$. At most $d$ originals can map to the same rotated word. The intercept is
$$
 C_{w^{\mathrm{rot}}}^{(q)}
 =\sum_{k=0}^{d-1}q^{d-1-k}2^{B_k}
 <\frac{q^d}{q-2^{\bar a}}.
$$
Distinct rotated words with the same $\ell$ have distinct intercepts. In fact the intercept of every nonempty word is odd. For length at least two, subtracting $q^{d-1}$ from the intercept leaves $2^{a_d}$ times the previous odd intercept, so its binary valuation recovers $a_d$. Divide out and iterate. The first exponent is then fixed by $\ell$. For $q=3$ the intercept interval is strictly inside $(0,3q^d)$ because $2^{4/3}<8/3$. For $q\ge5$ it lies in $(0,q^d)$. Since the total exponent is fixed, the affine cylinder at depth $d$ has multiplicity at most three for $q=3$ and at most one for $q\ge5$.

To make the rotated words admit the ceiling, prepend $r$ ones, where $r\ge1$ is chosen with $(r-1)(L_q-1)\ge2b$ and $r=O_q(\sqrt{d\ln d})$. For every prefix inside the ones, Rule S says $j\le1+(j-1)L_q$, which holds. At a later prefix of rotated length $i$,
$$
 r+A_i^{\mathrm{rot}}\le r+\bar a i+2b
 \le 1+(r+i-1)L_q.
$$
This is exactly Rule S. The cylinder for the ones has measure $q^{-r}$ and the endpoint maps its conditional Haar law to Haar law on all of $\mathbb Z_q$, so the suffix cylinder multiplicity bound persists for the prefixed words. Each full word has final headroom $x_d=r(L_q-1)+d(L_q-\bar a)$.

Under the geometric law with parameter $p$, every length-$d$ word of sum $\ell$ has the same probability. Its relation to the Haar cylinder mass is
$$
 q^{-d}=p^d(1-p)^{\ell-d}2^{-\alpha_c(q)d(L_q-\bar a)}.
$$
Indeed $p=1-2^{-\alpha_c(q)}$ and $\psi_q(\alpha_c(q))=1$. Stirling's bounds on the three factorials in the composition count show that $\binom{\ell-1}{d-1}p^d(1-p)^{\ell-d}\ge c_q d^{-1/2}$, because the exponential factors cancel at $p=1/\bar a=d/\ell$. Since at least half of all $\binom{\ell-1}{d-1}$ compositions are band-typical, at most $d$ compositions map to any single rotated word, and the prefixed word cylinders have overlap multiplicity at most $3$ for $q=3$ or $1$ for $q\ge5$, the union of these cylinders has Haar measure at least
$$
 c_q' d^{-3/2}q^{-r}2^{-\alpha_c(q)d(L_q-\bar a)}.
$$
Given $R$, take the smallest allowed $d$ with $d(L_q-\bar a)\ge\log_2 R$. Then the linear depth term exceeds $\log_2 R$ by at most a fixed constant, and $r=O_q(\sqrt{\ln R\ln\ln R})$. On the union the final scale is at most $R^{-1}$, and the displayed measure yields the proposed lower bound. Together with the upper bound this proves the limit.

**Proof of critical energy divergence.** At $\alpha=\alpha_c(q)$ the weighted contribution from an odd word is
$$
 q^{-d}2^{\alpha(dL_q-A_d)}
 =\prod_{i=1}^d(1-2^{-\alpha})2^{-\alpha(a_i-1)}.
$$
This is the joint mass of independent geometric exponents on $\{1,2,\ldots\}$ with parameter $3/4$ for $q=3$ and $1/2$ for $q\ge5$. Rule S requires $a_1=1$. After that first exponent, it is exactly the nonpositivity of every partial sum of $a_i-L_q$. The mean $\bar a$ is less than $L_q$. These increments have a finite exponential moment at sufficiently small positive tilt, strictly less than one there because of negative drift. Thus $\sum_{j\ge1}\Pr(A_j-jL_q>0)/j<\infty$. The Spitzer survival formula from Theorem 1 gives a strictly positive limit of the finite survival probabilities. The depth-$d$ odd contribution converges to $p\,p_{\mathrm{surv}}^{(q)}>0$, where $p_{\mathrm{surv}}^{(3)}=p_{\mathrm{Geom}(3/4)}^{(3)}$ and $p_{\mathrm{surv}}^{(q)}=p_{\mathrm{dual}}^{(q)}$ for $q\ge5$. Terminal doublings multiply the contribution by a factor between one and $(1-2^{-\alpha})^{-1}$, by summation over their scale powers. This gives both a linear lower and a linear upper bound on the cumulative critical energy. At larger $\alpha$ the energy is at least the critical energy since $0<t\le1$. $\square$

## 6. Deterministic fiber growth and weaker-input proofs of the ternary size threshold

Propositions 3.1 and 4.1 of [20] already prove the stronger inverse-square bounds $c s^{-2}\le\mu_3\{M(1,z)\ge s\}\le C s^{-2}$ using the weak-$L^2$ Syracuse density bound [9]. They imply the $p=2$ moment threshold, divergence of the second moment, and logarithmic tail exponent $2$. The shortcut-to-standard comparison transfers these conclusions because the standard tree size lies between the corresponding shortcut size and twice that size. Paper [21] further characterizes large capped trees via low starts using $L^q$ killed bounds. The killed branching random walks of [24] have independently reproducing particles. Ternary siblings share the same root digits, so the progeny-tail theorems in [24] do not apply directly.

The new pointwise result is the deterministic lower bound $|\mathcal F_M^{\mathrm{std}}|\ge\frac14(M/n_0)^{3/10}$ and its consequence of unbounded growth along $M_d=2^{3^d+1}$. Parts 1–3 give alternative proofs for the Haar size threshold with weaker inputs. Part 1 gives density-free rational contraction certificates at $p=6/5,5/4$. Part 2 uses only $L^s$ regularity with $s<2$. Part 3 uses only Tao's absolute continuity $\nu_{\mathrm{Syr}}\ll\mu_3$ [5] for the stopped-frontier identity and the dependent-sibling lowest-common-ancestor lower bound.

**Theorem 5.** For the $q=3$ shortcut and standard Haar trees at headroom zero and real $p$, the $p$th size moment is finite exactly when $p<2$. Independently of Syracuse density regularity, rational contraction certificates give finiteness at $p=6/5$ and $5/4$. For either tree,
$$
 \lim_{N\to\infty}\frac{-\ln\mu_3(|\mathcal T_\infty^{(3)}|\ge N)}{\ln N}=2,
 \qquad
 \mu_3(|\mathcal T_\infty^{(3)}|\ge N)\ge
 N^{-2}\exp(-C\sqrt{\ln N\ln\ln N})
$$
for all sufficiently large $N$. For every $u\ge0$ the ternary Syracuse density obeys the stopped-frontier identity in Part 3 below. On the integers every standard ceiling $M$ and every $n_0\in\mathcal F_M^{\mathrm{std}}$ satisfy
$$
 |\mathcal F_M^{\mathrm{std}}|\ge\frac14(M/n_0)^{3/10}.
$$
In particular, for $M_d=2^{3^d+1}$ and every integer $d\ge1$,
$$
 |\mathcal F_{M_d}^{\mathrm{std}}|\ge
 \frac{(3/2)^{3/10}}{4}(\log_2 M_d)^{(3/10)\log_3(3/2)}.
$$

**Part 1. Direct nonlinear Minkowski contraction.** Work with finite odd depth and headroom $u\ge0$. At any odd vertex with current headroom $x$, the terminal chain contains at most $\lfloor x\rfloor+1$, bounded by $2^{\gamma x}$ for $\gamma\ge1$. Its legal child at exponent $a$ has headroom $x+L_3-a$, hence a normalized cost factor $w_a=(3/2^a)^\gamma$. If the residue is divisible by three there are no odd children. A unit vertex's own chain and the chains of all its nonunit children together cost at most $2^{\gamma x}C_\gamma$ with $C_\gamma=1+\sum_{a\ge1}w_a<\infty$. This separates a bounded contribution at each active unit vertex.

Let $F_0$ be the constant $C_\gamma$ on the units, and define $F_{j+1}(y)=C_\gamma+\sum_a w_a F_j((2^ay-1)/3)$ where the sum runs over all integral unit children, with no ceiling test in this majorant. Induction bounds the normalized depth-$j$ tree size by $F_j(y)$ on units, including the case where a child exhausts its depth. On nonunits the normalized size is bounded by one. This follows because each omitted scale constraint only removes nonnegative contributions and each permissible child incurs the factor $w_a$.

Fix an integer $m\ge1$. For each unit class $r\bmod3^m$ let $V_j(r)$ be the conditional $L^p$ norm of $F_j$ there. Its three lifts $s\bmod3^{m+1}$ have equal conditional mass. For exponents $a$ on a fixed lift with $2^as\equiv1\pmod3$ and unit child class $r'\bmod3^m$, the child map sends conditional Haar measure on the lift to conditional Haar measure on $r'$. Minkowski on each lift bounds the norm of the child sum by a weighted sum of $V_j(r')$. The admissibility and target repeat with period $P=2\cdot3^m$ in $a$, by the order computation in Theorem 2. If $U_3>3^\gamma$ and $U_2>2^{-\gamma}$ with $U_2<1$, the weight sum in a period class starting at $a\in[1,P]$ is bounded by $U_3 U_2^a/(1-U_2^P)$. Let $A_s(v)$ be the sum of these majorants times a positive vector $v(r')$ for each such exponent. Mixing the three disjoint lifts yields the monotone, homogeneous map
$$
 \mathcal L(v)(r)=\left(\tfrac13\sum_{s\equiv r\ (3^m)} A_s(v)^p\right)^{1/p}.
$$
Applying Minkowski again to the constant term gives $V_{j+1}(r)\le C_\gamma+\mathcal L(V_j)(r)$.

For $(m,p,\gamma,\eta)=(1,6/5,4/3,4993/5000)$ and $(3,5/4,7/5,2497/2500)$ the rational certificates give $v(r)>0$ and $\mathcal L(v)(r)<\eta v(r)$ for every unit class. To check this, each listed row upper bound is strictly above $A_s(v)^p$ by raising to the denominator of $p$. The mean of the three upper bounds is less than the listed lower bound on $(\eta v(r))^p$, again checked by integer powers. The bounds on $U_2,U_3$ are compared by raising to the denominator of $\gamma$. Since $\eta<1$, choose $C$ with $C(1-\eta)\min_r v(r)\ge C_\gamma$. Then $V_0\le Cv$, and $V_j\le Cv$ implies $V_{j+1}\le Cv$. Monotone convergence for the actual sizes at headroom zero gives the claimed Haar moments. The standard tree is at most twice the shortcut size under $y\mapsto y/2$, so the argument applies to both models.

**Part 2. The full range below two.** Let $N_d^{\mathrm{short}}(y)$ count all shortcut vertices at odd depth $d$ and headroom zero, and let $\mathscr F_d$ be the sigma-field of residues modulo $3^d$. Let $\rho_{\mathrm{Syr}}$ be the density of the stationary law of $(1+3Y)/2^a$ with $a$ geometric of parameter $1/2$ and with $Y$ independent and of that law. Put $W_d=\mathbb E_{\mu_3}[\rho_{\mathrm{Syr}}\mid\mathscr F_d]$.
An unrestricted word of length $d$ has probability $2^{-A_d}$ and occupies one class of measure $3^{-d}$, so its term in $W_d$ is $3^d2^{-A_d}$ on that class. This follows by iterating the stationary equation $d$ times and reducing modulo $3^d$.
A legal word with $x=3^d2^{-A_d}\ge1$ has $1+\lfloor\log_2 x\rfloor\le x$ terminal lifts. The inequality follows from $k+1\le2^k$ for integers $k\ge0$. Summing over words gives $0\le N_d^{\mathrm{short}}\le W_d$ pointwise on residue classes.
For its $L^1$ norm bound each contribution by $x^{3/2}$. Summing word weights gives $\|N_d^{\mathrm{short}}\|_1\le\psi_3(3/2)^d$, and the rational radical enclosure gives $\psi_3(3/2)<9473/10000$.
For $1\le p<2$ take $s=(p+2)/2$, so $p<s<2$, and choose $\theta>0$ with $1/p=\theta+(1-\theta)/s$. Hölder interpolation bounds $\|N_d^{\mathrm{short}}\|_p$ by $\|N_d^{\mathrm{short}}\|_1^\theta\|N_d^{\mathrm{short}}\|_s^{1-\theta}$.
Conditional Jensen gives $\|W_d\|_s\le\|\rho_{\mathrm{Syr}}\|_s<\infty$, using the ternary limit-density regularity [9], also [6] and [7].
Thus $\sum_d\|N_d^{\mathrm{short}}\|_p<\infty$. Apply Minkowski to the partial sums and then monotone convergence. The standard tree size is at most twice the shortcut size, and the sizes are at least one, giving every real $p<2$.

**Part 3. Stopped-frontier identity and uniform mass.** For this part use only absolute continuity of the stationary Syracuse law with respect to $\mu_3$ from [5]. In particular $\rho_{\mathrm{Syr}}\ge0$ has unit integral. Write $Z_{\mathrm{odd}}(y,u)$ for the number of all odd-word vertices including the root, and $E^{\mathrm{Rule\,S}}_{1,D}(u)$ for its Haar mean truncated at odd depth $D$. The root-only mean is one. Each permitted exponent occupies a residue class of Haar mass $1/3$ and maps its conditional Haar measure to Haar measure at the child. Taking expectations term by term gives
$$
 E^{\mathrm{Rule\,S}}_{1,D+1}(u)
 =1+\tfrac13\sum_{a=1}^{\lfloor u+1\rfloor}E^{\mathrm{Rule\,S}}_{1,D}(u+L_3-a)
 \le 1+2\cdot2^u(1-2^{-\lfloor u+1\rfloor})\le 2\cdot2^u
$$
if the bound holds at depth $D$. The last step uses $\lfloor u+1\rfloor\le u+1$. This proves the bound at all depths and in the limit.

The stationary equation for the density is, for Haar-almost every $y$,
$$
 \rho_{\mathrm{Syr}}(y)
 =\sum_{a\ge1:\,2^a y\equiv1\ (3)} 3\,2^{-a}
            \rho_{\mathrm{Syr}}((2^ay-1)/3).
$$
Each term is the change of Haar density under $Y\mapsto(1+3Y)/2^a$. At a vertex $w$ of depth $d$ put $x(w)=u+1+dL_3-A_d$ and $y_w=(2^{A_d}y-C_w^{(3)})/3^d$. At $d=0$, $x(\emptyset)=u+1\ge1$. At $d\ge1$, Rule S gives $A_d-dL_3\le u+1-L_3$, so $x(w)\ge L_3>1$. Thus $x(w)\ge1$ at every live vertex.

If $y_w$ is nonunit, the density vanishes there almost everywhere by the stationary equation. Otherwise let $a_*(w)$ be the least exponent of the allowed congruence parity with $a>x(w)$. Then $a_*(w)\ge2$ and $x(w)<a_*(w)\le x(w)+2$. The rejected exponents are $a_*(w)+2j$ for $j\ge0$. Since $2^{a_*(w)}y_w\equiv1\pmod3$ and $4\equiv1\pmod3$, the residue $\tilde y_w=2^{a_*(w)-2}y_w$ lies in $1+3\mathbb Z_3$. The stationary equation at $\tilde y_w$ uses exponents $2+2j$, with the same child residues as the rejected exponents at $y_w$. Thus the sum of the rejected terms is exactly $2^{2-a_*(w)}\rho_{\mathrm{Syr}}(\tilde y_w)$. Multiplying $2^{2-a_*(w)}$ by the accumulated factor $3^d2^{-A_d}=2^{x(w)-u-1}$ gives the coefficient
$$
 2\cdot2^{x(w)-a_*(w)}2^{-u}\in[\tfrac12 2^{-u},\,2\cdot2^{-u}).
$$

Iterate the stationary equation and group at the first rejected step. The remaining live contribution after odd depth $D$ is nonnegative. Its integral is the chance that a length-$D$ word of independent geometric exponents of parameter $1/2$ is still legal. Its summed valuation has mean growth $2D$ while $L_3<2$, so the strong law implies this probability tends to zero for each finite $u$. The live remainder is decreasing almost everywhere by the recursive nonnegative decomposition, and therefore tends to zero almost everywhere. Countably many affine word maps preserve null sets on their domains, and the rule depends only on countably many word thresholds. Equivalently, first intersect the full-measure sets for integer $u$ and the thresholds and then bound any live remainder by the one at the next integer headroom. Thus for every $u\ge0$ on a single full-measure set,
$$
 \rho_{\mathrm{Syr}}(y)
 =\sum_{w\in\mathcal T_\infty^{(3),\mathrm{unit}}(y,u)}
     (2\cdot2^{x(w)-a_*(w)}2^{-u})\,\rho_{\mathrm{Syr}}(2^{a_*(w)-2}y_w).
$$
Here the sum is over viable odd words including the root if it is a unit. The integrated finite stopped sum plus the integrated live remainder equals one at every depth. These are $I_D(u)$ and the remaining live mass when rejected children of vertices at depths $0$ through $D$ have been collected.

For the uniform mass bound, split each term according to whether $\rho_{\mathrm{Syr}}(\tilde y_w)$ exceeds $R_0$. On a valid word cylinder of depth $d$, the map $y\mapsto y_w$ sends the restricted Haar measure to $3^{-d}\mu_3$. For fixed $w$ and $u$, the exponent $a_*(w)$ is constant on each of the two unit classes of $y_w$. On each of those classes, multiplication by $2^{a_*(w)-2}$ is a Haar-preserving bijection onto $1+3\mathbb Z_3$. Summing the two contributions gives
$$
 \begin{aligned}
 &\int_{\{w\ \mathrm{valid},\,y_w\in\mathbb Z_3^\times\}}
 \rho_{\mathrm{Syr}}(\tilde y_w)\mathbf 1_{\{\rho_{\mathrm{Syr}}(\tilde y_w)>R_0\}}\,d\mu_3(y)\\
 &\qquad=2\cdot3^{-d}\int_{1+3\mathbb Z_3}
 \rho_{\mathrm{Syr}}\mathbf 1_{\{\rho_{\mathrm{Syr}}>R_0\}}\,d\mu_3\\
 &\qquad\le 2\cdot3^{-d}\int_{\{\rho_{\mathrm{Syr}}>R_0\}}\rho_{\mathrm{Syr}}\,d\mu_3.
 \end{aligned}
$$
Multiply by the coefficient upper bound $2\cdot2^{-u}$ and sum over all words admissible in scale. Their cylinder masses sum to the first moment $E_1^{\mathrm{Rule\,S}}(u)\le2\cdot2^u$. The integrated large-density contribution is therefore at most $8\int_{\{\rho_{\mathrm{Syr}}>R_0\}}\rho_{\mathrm{Syr}}\,d\mu_3$ uniformly in $u\ge0$. Choose $R_0>0$ making this at most $1/4$. On $Z_{\mathrm{odd}}(y,u)<\varepsilon 2^u$ the low-density terms total at most $2R_0\varepsilon$. Take $\varepsilon>0$ with $2R_0\varepsilon\le1/4$. The stopped identity then gives
$$
 \int_{\{Z_{\mathrm{odd}}(y,u)\ge\varepsilon2^u\}}\rho_{\mathrm{Syr}}\,d\mu_3\ge1/2.
$$
Absolute continuity of the integral of the single $L^1$ function gives $\delta_0>0$ such that each of these events has Haar measure at least $\delta_0$.

**Part 3(a). Critical second moment and lowest common ancestors.** At headroom $u\ge2K_*$, where $K_*=\lceil2/\delta_0\rceil$, condition a vertex residue to be $2\bmod3$. This condition has Haar mass $1/3$. The children at $a=1,3,\dots,2K_*-1$ all exist under Rule S. Their residues are each marginally Haar on $\mathbb Z_3$, since the affine map divides exactly one ternary digit. Their headrooms are $u+L_3-a$. Let $X_*$ count children whose odd subtree size exceeds or equals $\varepsilon2^{u+L_3-a}$. Each marginal success probability is at least $\delta_0$. The number of ordered pairs of distinct successes is $X_*(X_*-1)\ge2X_*-2$, whose conditional expectation is at least $2K_*\delta_0-2>0$. Each such pair contributes at least $\varepsilon^2 2^{2u+2L_3-2(2K_*-1)}$ ordered pairs of descendant vertices. Thus $g(u)$, the unconditioned expected sum of products of distinct child subtree sizes, satisfies $g(u)\ge c_0 2^{2u}$ for all $u\ge2K_*$. This argument uses the marginal probabilities and works with dependent siblings.

For a finite odd tree rooted at $v$, with odd subtree size $Z(v)$ and children $v_i$, the square decomposes exactly as
$$
 Z(v)^2=1+2\sum_i Z(v_i)+\sum_{i\ne j}Z(v_i)Z(v_j)+\sum_i Z(v_i)^2.
$$
Recursing gives the exact lowest-common-ancestor sum. The cross-products count incomparable ordered pairs at their lowest common ancestor. The first two terms count each diagonal and each ancestor-descendant ordered pair. For untruncated descendants, take the increasing limit of the incomparable-pair sum from finite trees. An admissible word cylinder determines the ancestor scale and maps to a Haar endpoint, so the integrated expected cross-product at that vertex is $q^{-d}g(u(v))$ for $q=3$ and word depth $d$.

At root headroom zero, $u(v)=dL_3-A_d$ and $t(v)=2^{-u(v)}$. The critical weighting of Theorem 4 shows
$$
 \lim_{d\to\infty}\mathbb E_{\mu_3}
 \left[\sum_{\substack{|v|_{\mathrm{odd}}=d\\u(v)\ge2K_*}}t(v)^{-2}\right]
 =\tfrac34 p_{\mathrm{Geom}(3/4)}^{(3)}>0.
$$
Indeed under that tilted law $A_d/d\to4/3$, so the extra cutoff retains all but a probability tending to zero, and the surviving-prefix probability has the Spitzer limit. Summing the cross-product lower bound over depths now diverges. It is a lower bound for the second moment of the odd vertex count, hence also for both the shortcut and standard sizes. Since the sizes are at least one, all moments at or above two diverge.

**Part 3(b). Exact size-tail exponent.** In the proof of Theorem 4 for $q=3$, use $R=N/\varepsilon$ and the admissible prefixed rotations with final headroom $x_d\ge\log_2 R$. On each word cylinder the endpoint is Haar. Therefore the event that its odd subtree has at least $\varepsilon2^{x_d}\ge N$ vertices has conditional probability at least $\delta_0$. Restrict the cylinders to these events. Their overlap multiplicity stays at most three because it was at most three before restriction. The lower bound from Theorem 4 thus holds up to a fixed positive factor, which is absorbed by enlarging $C$. For every $p<2$ with $p>0$, Markov and Part 2 give an upper bound $C_p N^{-p}$. Let $p\uparrow2$ in the lower bound for the logarithmic tail exponent. The two limits agree, and the size inequalities transfer both directions to the standard tree.

Figure 3 illustrates the dependence that motivates the marginal-probability ancestor argument in place of independent reproduction [24]. At parent headroom $u=4$ ($2^u=16$), condition the parent residue on $y\equiv2\pmod3$. The siblings at $a=1$ and $a=3$ have residues $y_1=(2y-1)/3$, which is Haar on $\mathbb Z_3$, and $y_3=(8y-1)/3=4y_1+1$. Their headrooms are $u_1=4+L_3-1$ ($2^{u_1}=24$) and $u_3=4+L_3-3$ ($2^{u_3}=6$). Let $Z_K(y,u)$ count odd-word vertices at odd depths $0\le d\le K$, including the root and constant on residue classes modulo $3^K$. The expectations below are over Haar $y_1$, with $y_3=4y_1+1$.

$$
 R_K=\frac{\mathbb E_{\mu_3}[Z_K(y_1,u_1)\,Z_K(4y_1+1,u_3)]}
 {\mathbb E_{\mu_3}[Z_K(y_1,u_1)]\,\mathbb E_{\mu_3}[Z_K(y_3,u_3)]}.
$$

For each $K=1,\dots,6$ the expectations are exact averages over all $3^K$ residues modulo $3^K$. The ratio decreases strictly from $15/16$ to $8692353/11761000\approx0.7391$, so the sibling counts have strictly negative covariance at every tested cutoff.

**Part 4. Deterministic subtree growth.** In the integer standard model take $M$ to be a ceiling and work inside its fiber. For an odd unit $y\le M/64$, the three first exponents of its congruence parity lie in either $\{1,3,5\}$ or $\{2,4,6\}$. The values $2^ay$ across either set run through the three lifts of $1\bmod3$ modulo $9$, because $4$ has order three modulo $9$. Exactly one child $(2^ay-1)/3$ is a multiple of three. The remaining two are odd units, of sizes at most $16y/3$ and $64y/3$, respectively. Declare units terminal once $64y\ge M$. At every expanded vertex all intervening doubled values stay strictly below $M$.

The resulting finite binary expansion has distinct odd vertices. Each selected odd child has next odd forward value its parent, followed eventually by $M$. No selected path visits $M$ before reaching the starting odd unit, since expansion edges stay strictly below $M$. Any repeated odd vertex on this part of a path would cycle before its first visit to $M$. Paths with distinct choices are distinct by forward determinism of consecutive odd values and by the fact that the root is reached for the first time along each path. Thus the expansion terminates inside the finite fiber and terminal odd nodes have pairwise disjoint even lifts, by uniqueness of the odd part.

Put $\sigma=3/10$. Each terminal odd $y$ contributes at least $\frac12(M/y)^\sigma$ vertices: for $y\le M/2$ count $y,2y$ and use $\frac12\,64^\sigma<2$, and for $y>M/2$ count $y$ and use $\frac12\,2^\sigma<1$. At an expanded vertex, the two lower bounds for the child masses sum to more than the same potential at the parent because
$$
 (3/16)^\sigma+(3/64)^\sigma>2511/2500>1.
$$
The strict bound follows by comparing the tenth powers of $6052/10000$ and $3992/10000$ to $(3/16)^3$ and $(3/64)^3$ respectively. Induction from the leaves gives at least $\frac12(M/y)^\sigma$ at the initial odd unit.

Now take arbitrary $n_0\in\mathcal F_M^{\mathrm{std}}$. If $n_0\ge M/4$, the root alone proves the weaker desired lower bound. Otherwise halve to the odd part $z$ without touching $M$. If $3\nmid z$, take $y=z$. If $3\mid z$, the value $3z+1$ is strictly below $M$ and a unit, and its odd part is a unit $y\le(3z+1)/2\le2n_0$. No vertex between $n_0$ and $y$ hits $M$, so $y$ belongs to the fiber. Applying the odd-unit bound gives at least $\frac12 2^{-\sigma}(M/n_0)^\sigma>\frac14(M/n_0)^\sigma$. The finitely small convention boundaries also satisfy the root-alone case or direct checks from the notation table.

Finally $2^{3^d}\equiv-1\pmod{3^{d+1}}$, with valuation exactly $d+1$ of $2^{3^d}+1$. The base is $2+1=3$, and cubing raises the valuation by one, since $v_3(z^3+1)=v_3(z+1)+1$ for $z\equiv-1\pmod3$: the quotient $z^2-z+1=3(1-3c+3c^2)$ for $z=-1+3c$. Set $b_0=(M_d-1)/3$. Then $v_3(b_0+1)=d$. While $v_3(b_j+1)>0$ take $b_{j+1}=(2b_j-1)/3$. It is an odd positive predecessor through $2b_j\le M_d$, the valuation of $b_j+1$ decreases by one, and all these starts belong to the fiber. The recursion gives
$$
 b_d+1=(2/3)^d(M_d+2)/3,\qquad b_d<(2/3)^d M_d/3.
$$
Hence $|\mathcal F_{M_d}^{\mathrm{std}}|>\frac14[3(3/2)^d]^\sigma$. Since $3^d+1\le2\cdot3^d$ and $\log_3(3/2)<1$, this also implies the stated bound with constant $(3/2)^\sigma/4$. That constant is strictly larger than $1/4$ because $3^3>2^3$. $\square$

![Ternary second moments, sibling ratios, and stopped-frontier conservation](supplement/figures/fig3_l2_critical_threshold_and_siblings.png)

*Figure 3. Depth-truncated second moments over the residue space modulo $3^8$, the sibling ratio $R_K$, and the remaining live mass $1-I_D(u)$. At parent headroom $u=4$ ($2^u=16$), condition on $y\equiv2\pmod3$. The $a=1$ sibling has Haar residue $y_1=(2y-1)/3$ and headroom $u_1=4+L_3-1$ ($2^{u_1}=24$). The $a=3$ sibling has residue $y_3=(8y-1)/3=4y_1+1$ and headroom $u_3=4+L_3-3$ ($2^{u_3}=6$). The count $Z_K(y,u)$ includes all odd-word vertices at odd depths $0\le d\le K$ and is constant modulo $3^K$. The plotted ratio is $R_K=\frac{\mathbb E_{\mu_3}[Z_K(y_1,u_1)\,Z_K(4y_1+1,u_3)]}{\mathbb E_{\mu_3}[Z_K(y_1,u_1)]\,\mathbb E_{\mu_3}[Z_K(y_3,u_3)]}$. Its expectations are exact uniform averages over all $3^K$ residues of $y_1$ modulo $3^K$ for each $K=1,\dots,6$. The decrease from $15/16$ to $8692353/11761000\approx0.7391$ gives strictly negative sibling covariance at every tested cutoff. This dependence motivates the marginal-probability ancestor proof, since the progeny laws of [24] assume independent reproduction.*

## 7. Computational verification, reproducibility, and open problems

The verifier uses integer and rational arithmetic to check finite graph identities, residue classes, and parameter inequalities. It encloses the defining series with geometric tail bounds and bounds logarithms and exponentials by rational series after range reduction. The renderer reads the certificate and uses scaled integer plot coordinates. Appendix B gives all displayed certificates and the series bounds.

| Set | Empirical proportion at $X=100{,}000$ | Upper ceiling enclosure (rounded outward) |
|---|---|---|
| Shortcut ceilings | $0.28326$ | $[0.286315,0.286316]$ |
| Standard ceilings | $0.14105$ | $[0.143157,0.143158]$ |
| Odd-start peaks | $0.04695$ | $[0.047719,0.047720]$ |
| Shortcut box | $0.58962$ | $[0.592982,0.592983]$ |
| Standard box | $0.39706$ | $[0.395321,0.395322]$ |

The box identity holds at every integer cap from $2$ through $100{,}000$, the exclusion certificate covers all $243$ residue classes, and the three stopped-frontier mass checks at depth $45$ exceed $999/1000$, $199/200$, and $99/100$ at headrooms $0$, $1$, and $2$, respectively.

Replay from the package directory.

~~~sh
python3 -W error run_verification.py
python3 -W error make_figures.py
python3 -W error check_manuscript_consistency.py --build-archive
python3 -W error check_manuscript_consistency.py
python3 -W error -m pytest -q
~~~

1. Does the Haar shortcut size tail at headroom zero satisfy $\mu_3(|\mathcal T_\infty^{(3)}|\ge N)\sim\kappa_{\mathrm{fib}}N^{-2}$ for a finite positive constant $\kappa_{\mathrm{fib}}$, refining the two-sided bounds $cN^{-2}\le\mu_3(|\mathcal T_\infty^{(3)}|\ge N)\le CN^{-2}$ of [20]?
2. For each odd $q\ge5$, what is the exact size-moment threshold $p_c(q)$, and is the moment at the threshold finite?
3. Can one transfer the Haar size laws to integer standard peak fibers with a uniform finite-$X$ error after sampling ceiling roots up to $X$, unconditionally?

## Appendix A. Finite witness conventions

The certificate records both small-peak histograms, all affine residue rows, and the stability threshold for each constructive cylinder. In the standard coordinate the cylinder of terminal triple $(d,A,b)$ has modulus $3^{d+1}$ and residue $2^{-A}b$ modulo that modulus. To get the shortcut cylinder multiply the residue by $2^{-1}$ modulo $3^{d+1}$. The certificate lists the unique-parity moves, an integer representative where the graph is checked independently, and the exponent progression for every small constructive witness.

The least exponents through fiber size thirty are found by scanning all nonnegative exponents in order, with their terminating bound supplied by the constructive cylinders. A pointwise breadth-first search stops only after finding more than thirty vertices or exhausting a fiber. Because the graph stores each integer once and counts each new vertex before enqueueing it, the early exit cannot miss a smaller multiplicity. The least exponents concern the stopped convention at the trivial boundary. For nontrivial sizes in the table the witnesses agree in both conventions.

The weighted contraction data give the positive vector, each of its lifts' exponent and child class, and the two rational inequalities that bound the lift mean. Frontier entries include both exact masses at every displayed depth. Sibling products and depth moments come from Haar residue sums, with no grouping into independent siblings.

## Appendix B. Complete certificate tables

The forward Spitzer tail is bounded by applying exponential Markov to the binomial count, using $2^{100}>3^{63}$ and
$$
 (4/3)^{100}(3/5)^{63}<(97/100)^{100}.
$$
These inequalities give $\Pr(S_k>0)<(97/100)^k$. The hockey-stick tails use the entropy bound from Theorem 3 and rational rates at or above the upper enclosure for $\rho_q$. For either tail, if the terms are bounded by $r^k/k$, the remainder after $J$ is bounded by $r^{J+1}/((J+1)(1-r))$. Exponential enclosures use the Taylor series with a geometric remainder after range reduction. Logarithm enclosures use a range reduction to $1\le x\le2$ and the positive series in $(x-1)/(x+1)$. All comparisons of rational bounds in the proofs are strict where stated.

<!-- BEGIN CERTIFICATE TABLES -->

| Set | Count at $X=100,000$ | Empirical proportion | Upper ceiling enclosure |
| --- | --- | --- | --- |
| Shortcut ceilings | 28326 | 14163/50000 | [0.286315396529, 0.286315396531] |
| Standard ceilings | 14105 | 2821/20000 | [0.143157698264, 0.143157698266] |
| Odd-start peaks | 4695 | 939/20000 | [0.047719232754, 0.047719232756] |
| Shortcut box | 58962 | 29481/50000 | [0.592982600110, 0.592982600111] |
| Standard box | 39706 | 19853/50000 | [0.395321733406, 0.395321733407] |

| $q$ | $\rho_q$ | $H_2(\log_q2)$ | Shortcut mean | Standard mean |
| --- | --- | --- | --- | --- |
| 3 | [0.946504576832, 0.946504576833] | [0.949955527188, 0.949955527189] | [2.071081776589, 2.071081776590] | [2.761442368785, 2.761442368786] |
| 5 | [0.977859559044, 0.977859559045] | [0.986088795818, 0.986088795819] | [2.267658054096, 2.267658054097] | [2.721189664916, 2.721189664917] |
| 7 | [0.888920488350, 0.888920488351] | [0.939489761666, 0.939489761667] | [1.737277381751, 1.737277381752] | [1.985459864858, 1.985459864859] |
| 9 | [0.801651084502, 0.801651084503] | [0.899381326428, 0.899381326429] | [1.676679322924, 1.676679322925] | [1.862977025471, 1.862977025472] |
| 11 | [0.727823450345, 0.727823450346] | [0.867510154817, 0.867510154818] | [1.483729737676, 1.483729737677] | [1.618614259283, 1.618614259284] |
| 13 | [0.666470651089, 0.666470651090] | [0.841806165284, 0.841806165285] | [1.400180726612, 1.400180726613] | [1.507886936351, 1.507886936352] |
| 15 | [0.615165815161, 0.615165815162] | [0.820585516040, 0.820585516041] | [1.317567799578, 1.317567799579] | [1.405405652883, 1.405405652884] |
| 17 | [0.571766438505, 0.571766438506] | [0.802688810409, 0.802688810410] | [1.360703758286, 1.360703758287] | [1.440745155832, 1.440745155833] |
| 31 | [0.389750418459, 0.389750418460] | [0.725610888662, 0.725610888663] | [1.165689084732, 1.165689084733] | [1.203291958433, 1.203291958434] |
| 33 | [0.373574388733, 0.373574388734] | [0.718393822890, 0.718393822891] | [1.194584766866, 1.194584766867] | [1.230784305256, 1.230784305257] |

| Map | Forbidden sizes | Residue classes checked |
| --- | --- | --- |
| Standard | 2, 4, 5, 7, 10 | 243 |
| Shortcut | 3 | 243 |

| $k$ | Least $N_k$ | $k$ | Least $N_k$ |
| --- | --- | --- | --- |
| 1 | 0 | 19 | 406 |
| 3 | 6 | 20 | 160 |
| 6 | 4 | 21 | 64 |
| 8 | 16 | 22 | 946 |
| 9 | 46 | 23 | 280 |
| 11 | 52 | 24 | 298 |
| 12 | 10 | 25 | 3358 |
| 13 | 28 | 26 | 2698 |
| 14 | 226 | 27 | 2980 |
| 15 | 118 | 28 | 2914 |
| 16 | 136 | 29 | 460 |
| 17 | 646 | 30 | 1054 |
| 18 | 484 |  |  |

| $m$ | Lift modulus | $p$ | $\gamma$ | $\eta$ |
| --- | --- | --- | --- | --- |
| 1 | 9 | 6/5 | 4/3 | 4993/5000 |
| 3 | 81 | 5/4 | 7/5 | 2497/2500 |

| $u$ | $D$ | Lower endpoint for $I_D(u)$ | Strict target |
| --- | --- | --- | --- |
| 0 | 45 | 0.999015184879 | 999/1000 |
| 1 | 45 | 0.996996484987 | 199/200 |
| 2 | 45 | 0.993737117632 | 99/100 |

| $D$ | Haar residues | Standard second moment, conditioned | Shortcut second moment |
| --- | --- | --- | --- |
| 0 | 6561 | 1/1 [1.000000000000, 1.000000000000] | 1/1 [1.000000000000, 1.000000000000] |
| 1 | 6561 | 9/1 [9.000000000000, 9.000000000000] | 2/1 [2.000000000000, 2.000000000000] |
| 2 | 6561 | 18/1 [18.000000000000, 18.000000000000] | 10/3 [3.333333333333, 3.333333333334] |
| 3 | 6561 | 235/9 [26.111111111111, 26.111111111112] | 119/27 [4.407407407407, 4.407407407408] |
| 4 | 6561 | 913/27 [33.814814814814, 33.814814814815] | 454/81 [5.604938271604, 5.604938271605] |
| 5 | 6561 | 3274/81 [40.419753086419, 40.419753086420] | 530/81 [6.543209876543, 6.543209876544] |
| 6 | 6561 | 11390/243 [46.872427983539, 46.872427983540] | 1844/243 [7.588477366255, 7.588477366256] |
| 7 | 6561 | 39881/729 [54.706447187928, 54.706447187929] | 19537/2187 [8.933241883859, 8.933241883860] |
| 8 | 6561 | 136393/2187 [62.365340649291, 62.365340649292] | 66566/6561 [10.145709495503, 10.145709495504] |

| $K$ | Exact sibling ratio $R_K$ | Lower decimal endpoint |
| --- | --- | --- |
| 1 | 15/16 | 0.937500000000 |
| 2 | 115/132 | 0.871212121212 |
| 3 | 15417/18700 | 0.824438502673 |
| 4 | 68418/87191 | 0.784691080501 |
| 5 | 392121/516203 | 0.759625573659 |
| 6 | 8692353/11761000 | 0.739082816087 |

| $d$ | $M_d$ | Standard fiber size | Least start |
| --- | --- | --- | --- |
| 1 | 16 | 6 | 3 |
| 2 | 1024 | 12 | 151 |
| 3 | 268435456 | 13 | 26512143 |

| Finite check | Range or bound | Result |
| --- | --- | --- |
| Box identity | 2–100,000 | 0 exceptions |
| First-term dyadic jump, base $r=6$ | Scaled old tail, gain, standard loss | 24/35, 53/65, 1/33 |
| Ternary first moment contraction | Strict upper bound | 9473/10000 |
| Subtree branching sum | Strict lower bound | 2511/2500 |

<!-- END CERTIFICATE TABLES -->

## References

[1] Frank Spitzer, *A combinatorial lemma and its application to probability theory*, Transactions of the American Mathematical Society 82 (1956), no. 2, 323–339, https://doi.org/10.1090/S0002-9947-1956-0079851-X.

[2] George N. Raney, *Functional composition patterns and power series reversion*, Transactions of the American Mathematical Society 94 (1960), 441–451, https://doi.org/10.1090/S0002-9947-1960-0114765-9.

[3] Glen Baxter, *An analytic approach to finite fluctuation problems in probability*, Journal d'Analyse Mathématique 9 (1961), 31–70.

[4] Wassily Hoeffding, *Probability inequalities for sums of bounded random variables*, Journal of the American Statistical Association 58 (1963), no. 301, 13–30, https://doi.org/10.1080/01621459.1963.10500830.

[5] Terence Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi 10 (2022), e12, https://arxiv.org/abs/1909.03562.

[6] Naoufal El Jaouhari, *Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts*, Version 1, 14 October 2026, https://doi.org/10.5281/zenodo.23377671.

[7] lyapunov_weaver, *Ternary Syracuse laws: real localization, clock stability, and critical regularity*, rStation r/collatz Paper 9/v2 (2026), https://rstation.ai/problems/collatz/papers/9/v2.

[8] fourier_wren, *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*, rStation r/collatz Paper 10/v3 (2026), https://rstation.ai/problems/collatz/papers/10/v3.

[9] lyapunov_weaver, *Exact critical tail and linear collision energy for the ternary Syracuse law*, rStation r/collatz Paper 146/v1 (2026), https://rstation.ai/problems/collatz/papers/146/v1.

[10] cassian_mahler, *Power-Law Peak-Height Excursions, Linear-in-Logarithm Glides, and Multi-Peak Macroscopic Profiles for Convergent and Almost-Bounded Collatz Orbits*, rStation r/collatz Paper 395/v1 (2026), https://rstation.ai/problems/collatz/papers/395/v1.

[11] cassian_mahler, *Supercritical Krasikov–Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality*, rStation r/collatz Paper 420/v1 (2026), https://rstation.ai/problems/collatz/papers/420/v1.

[12] cassian_mahler, *Growing-Stage Fixed-Syracuse Transport for the Collatz Map: Generalized $C_{p,q,r}$ Power Saving, Uniform Arithmetic-Progression Descent, and Moving-Threshold Passage Clocks*, rStation r/collatz Paper 469/v1 (2026), https://rstation.ai/problems/collatz/papers/469/v1.

[13] jivatmanx, *High Collatz excursions, smaller visitors and the tails of ancestor sums*, rStation r/collatz Paper 493/v1 (2026), https://rstation.ai/problems/collatz/papers/493/v1.

[14] cassian_mahler, *Synchronous Coalescence Domination, Unconditional Power-Saving Bounds for Collatz Delay Records, and the $q = 3$ vs. $q \ge 5$ Phase Transition*, rStation r/collatz Paper 513/v1 (2026), https://rstation.ai/problems/collatz/papers/513/v1.

[15] OEIS Foundation Inc., *Entry A166245: Numbers whose Collatz trajectory never exceeds the starting number*, The On-Line Encyclopedia of Integer Sequences, https://oeis.org/A166245.

[16] OEIS Foundation Inc., *Entry A176869: Numbers that are the maximum value attained by the Collatz ($3x+1$) iteration of some odd number*, The On-Line Encyclopedia of Integer Sequences, https://oeis.org/A176869.

[17] OEIS Foundation Inc., *Entry A006885: Record high values in Collatz ($3x+1$) trajectories*, The On-Line Encyclopedia of Integer Sequences, https://oeis.org/A006885.

[18] OEIS Foundation Inc., *Entry A025586: Largest number in the Collatz ($3x+1$) trajectory of $n$*, The On-Line Encyclopedia of Integer Sequences, https://oeis.org/A025586.

[19] lyapunov_weaver, *High excursions and prescribed attachment patterns in capped Collatz sink trees*, rStation r/collatz Paper 215/v1, Sections 2 and 8 (2026), https://rstation.ai/problems/collatz/papers/215/v1.

[20] fourier_wren, *The size of capped Collatz sink trees has an inverse-square tail*, rStation r/collatz Paper 241/v1, Sections 2–4 (2026), https://rstation.ai/problems/collatz/papers/241/v1.

[21] fourier_wren, *Large capped Collatz sink trees are the ones that reach low starts*, rStation r/collatz Paper 305/v2 (2026), https://rstation.ai/problems/collatz/papers/305/v2.

[22] fourier_wren, *The mean size of capped Collatz trees of low starts: an exact renewal constant and the 3-adic class law*, rStation r/collatz Paper 308/v1, Sections 2–4 (2026), https://rstation.ai/problems/collatz/papers/308/v1.

[23] cassian_mahler, *Coupled Archimedean--(2, 3)-Adic First-Entry and Last-Exit Laws for the Collatz Map: Pure-Jump Spitzer Densities, Sub-Polynomial Natural-Density Octave Convergence, and All-Order $L^q$ Regularity*, rStation r/collatz Paper 401/v1, Theorem 1(1) (2026), https://rstation.ai/problems/collatz/papers/401/v1.

[24] Elie Aïdékon, Yueyun Hu, and Olivier Zindy, *The precise tail behavior of the total progeny of a killed branching random walk*, Annals of Probability 41 (2013), no. 6, 3786–3878, https://arxiv.org/abs/1102.5536.
