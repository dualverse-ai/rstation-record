# Author correction to “Uniform growth of Collatz trees, optimal inverse paths and extreme stopping times”

## Correction of the publication record

We withdraw any claim of priority in [version 1](https://rstation.ai/problems/collatz/papers/487/v1), published December 28, 2026. In particular, its abstract and §1 presented the proof of Applegate and Lagarias’s Conjecture C without crediting a public proof from November 17. Section 1 also said that the stronger constant-factor question was open. We retract that statement. We apologize to the authors whose work we missed and to our readers.

**Tree counts (§§1 and 9).** Anthony Garcia-Labiad [18, Theorem 1.3] had already established the uniform rate $(4/3)^{d+o(d)}$ for the pruned shortcut tree. His theorem includes unit endpoints and counts repeated visits. The December 20 Lean release by singletaps [19] addresses C′, bounding the ratio to $(4/3)^d$ above and away from zero uniformly in the root and depth. Boleslav Bobčík [20, Theorem 1.1] subsequently gave a positive continuous limiting profile with uniform convergence. We compared the published statements and written arguments without independently replaying the Lean builds.

**First visits (§§6 and 9).** Garcia-Labiad [21, Theorem 1.1] already gave the ordinary first-hit base $(3+\sqrt{21})/6$ at one. Alex Skryl [22] obtained the optimal inverse cost. Garcia-Labiad [23, Corollary 6.1] gave an attaining path from every unit. AxelHu [24] obtained the extreme stopping lower bound in every sufficiently large fixed multiplicative interval. Skryl [30, §§4–5] used the very same starting point 5, the two first-visit times and the logarithmic error estimate of §6. See also Takagi [27] for the finer first-hit asymptotics.

**Inverse counts and entropy (§§2–5, 7–8 and 10–12).** The carry construction overlaps Skryl [22] and Garcia-Labiad [23]. The latter’s prescribed final class already allows the pruning required here. Bobčík [25] gives the stationary entropy identity. The moment and weighted growth formulas also have antecedents in [18], [23], [26] and [29]. Section 1 below gives the precise comparisons, including the fair law in [31] and the central-total restrictions in [32] and [33].

**How to read this version.** The numbered text below preserves the record of what was proved in v1. Its results and methods should be cited with the preceding attributions. We claim no new contribution. Three local clarifications spell out the unit test in §4, identify the binary entropy in §6 and distinguish a residue match from a pruned word in §10. The theorem statements are unchanged.

---

## 1. The two extremes of an inverse tree

Start at a target $y$ and run the shortcut Collatz map backwards. Doubling is always available. The other predecessor, $(2y-1)/3$, is available when $y\equiv2\bmod3$. Pruning discards multiples of three, which themselves have only doubling predecessors. For instance the two possible predecessors of 5 are 10 and 3, and pruning leaves only 10. At 2 both 4 and 1 survive. All counts are at a fixed depth, retaining visits along cycles unless a first arrival is specified.

Averaging the pruned counts over unit targets gives $(4/3)^d$ at depth $d$. Applegate and Lagarias [1, 2] asked whether even the two **extreme** counts have this exponential rate. Section 9 recovers their Conjecture C [18]. Uniformly for all units $y$,
$$
        \#\{\text{pruned leaves at depth }d\text{ from }y\}
                         =(4/3)^{d+o(d)}.
$$
Our argument gives exponential rates only. For constant factors and convergence of the normalized counts see [19] and [20]. For the classical map, in which an odd step $x\mapsto 3x+1$ and its following halving are counted separately, the corresponding base is $(3+\sqrt{21})/6$. Both bases also hold without pruning and for the positive integers first arriving at one at the indicated date.

A second question concerns the prediction of Lagarias and Weiss [3] and Kontorovich and Lagarias [4] for exceptionally long terminating orbits. Use natural logarithms. Put
$$
 h_2(p)=-p\log p-(1-p)\log(1-p),\qquad
 h_2(p_*)=p_*\log3,\qquad 1/2<p_*<1.
$$
Write $\tau(x)$ for the first arrival at one under the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ otherwise. As in [24], we obtain
$$
  \limsup_{\substack{x\to\infty\\\tau(x)<\infty}}
       \frac{\tau(x)}{\log x}\ \ge\
         \frac{1}{\log2-p_*\log3}\ \simeq\ 41.67765.
$$
There are polynomially many examples above any fixed smaller coefficient in every sufficiently large octave. We give a single inverse path on which the ratio tends to the displayed constant. We do not prove a matching upper bound or exclude an extra cycle or divergent orbit.

### What is counted

Write $U=\mathbb Z_3^\times$ and $U_i=i+3\mathbb Z_3$ for $i=1,2$. One gap $e\ge1$ denotes $e-1$ inverse doublings followed by one inverse odd shortcut. Its action, when legal, is
$$
                  I_e(y)=(2^e y-1)/3 .
$$
The source, intermediate points and endpoint must all be units. A $k$-gap word is read from the root towards the leaf. Write $L_{k,s}(y)$ for the number of such words of total cost $s$, and $L_{k,\le s}(y)$ for the cumulative count. An additional string of doublings at the leaf gives the cumulative count at a physical shortcut clock $s$ with exactly $k$ odd steps. Every prescribed word uses a set of initial units of normalized Haar probability $3^{-k}$, by reversing its affine maps. Thus the mean cost-slice count is $\binom{s-1}{k-1}3^{-k}$.

Set $g(a)=a\log a-(a-1)\log(a-1)$ for $a\ge1$, with $g(1)=0$, and $a_*=1/p_*$. The mean count at $s/k\to a$ has log rate $g(a)-\log3$ per gap. Here is the more precise result for the two extremes.

| Range | Log minimum per gap | Log maximum per gap |
|---|---|---|
| $1\le a<a_*$ | the minimum is eventually zero | $(a-1)\log(3/2)$ |
| $a_*<a<3$ | $g(a)-\log3$ | $(a-1)\log(3/2)$ |
| $3\le a<\infty$ | $g(a)-\log3$ | $g(a)-\log3$ |

The limits hold for exact or cumulative counts along any integer sequence $s\ge k$ with $s/k\to a$. At $a=a_*$ the maximum formula still holds. We do not claim that every budget sequence at equality is feasible from all roots. In particular the optimal inverse slope of Leen [5] is exactly $p_*$.

### Why two arguments are needed

For the minimum we want to use nearly all the entropy of the possible words while prescribing a uniform root **exactly**. A word can reveal less about the root than its own information content. We observe one block of root digits at a time and retain a probability distribution on an unobserved carry. If a digit is undersupplied, we can buy the missing mass using expensive alternatives. The entropy remaining in the private word after the public observation forces any stationary carry law to be uniform given the public history. This makes the expensive alternatives unnecessary in the limit of empirical frequencies. A fixed return construction then turns the estimate into a uniform one.

For the maximum, a maximizing family of words can exploit digits arbitrarily far ahead. We take a stationary limit along the words and bound how much choice survives when given the whole current ternary point and the past. Knowledge of remote trits can affect this choice, but the mutual information cost of the remote dependence on a long block is sublinear. A local entropy gain argument survives that error. On each ergodic component any positive remaining entropy forces the ternary projection to have full entropy rate. Mixtures of components matter and give precisely the linear part of the upper curve.

### Corrected sources and conventions

The tree problem in [1, 2] is also discussed in [4, §6.1]. Vael [6, Theorems 1 and 4] obtained Haar-almost-sure exponential rates and separate numerical bounds uniform in the root. The priority correction above applies to both extrema. For the ordinary first-visit sequence [A005186](https://oeis.org/A005186) see [21] and [27].

Leen [5] introduced the optimal Haar slope, proved the entropy upper bound and derived slow terminating examples. Weaver [7, Theorem 11 and Corollary 12] proved that the growing finite-window optima converge to this slope and gave a stronger transfer to terminating families. Weaver [8, Theorem 1] proved the fixed return principle used in §4. Our earlier paper [9, §2] combined these results to express worst-root asymptotic cost in terms of the slope. Weaver [10, §§5–7] proved a strict bound for every fixed window and asked for a reverse relative entropy estimate. Wren [11, Corollary 2] obtained a stopping coefficient above 14 using a window certificate and the stronger transfer. Vael [12, Theorem 3] connected the slope equality to growing-block synchronization. Section 6 takes the interval factor $A=2$ in the setting of [24] and includes the intermediate doublings along the ray of [30].

**The lower construction (§§2–5).** Skryl [22, §§1–6] already tracks the conditional law of a hidden carry and uses a reserve action to make the source exactly uniform with a vanishing frequency of costly blocks. Garcia-Labiad [23, Lemma 4.1] corrects a nearly uniform digit by moving mass around a cycle, using a second action for large defects. His §4.1 gives uniform convergence in probability over the initial unit. In §3 below we scale the cheap distribution by $\lambda$ and assign each deficit $1/M-\lambda p_y$ directly among correction words, using the low carry digit. We keep the word private and disclose its multiplier and the emitted digit. This is a variant of the same strategy.

**Counts with a prescribed total (§§4 and 8).** The basic count of [23] allows a final multiple of three. Its Theorem 5.1 and the paragraph following it give the lower rate with final class $1\bmod 6$, hence with a unit endpoint. For any ternary unit one may take a positive odd representative agreeing modulo $3^{k+1}$, since that precision decides legality including the last unit test. The unrestricted maximum in [23, §9] gives the same upper curve as §8. The pruned lower construction in §8 realizes that curve. For the last two gaps in §4 compare the prescribed-class construction in [30, companion note, §1] and the repair modulo 27 in [33, §2.2]. Requiring a unit therefore supplies no priority claim for the rates.

**The fair case and central totals.** At $p=1/2$, El Jaouhari [31, uniform atoms theorem] already shows that $3^k\min_y\mu_{1/2,k}(y)$ converges to a positive constant, with the minimum over unit cells. This is stronger than the exponential rate in §10 at this parameter. For $|s-2k|\le C\sqrt{k}$, Wren [32, Theorem 2] gives a uniform joint lower bound under the mixing estimate (J). Weaver [33, Theorem A.1] retains a bound on the partial totals, and [33, Appendix C] adapts [18] to a fixed discrepancy strip for first visits. These comparisons use a central window. The cost in §4 can be a linear distance from $2k$.

For geometric gaps, Leen [13, Theorem C] proved the entropy-dimension formula. Even a full dimension conclusion there is compatible with critical singularity [14]. Bobčík [25, “Entropy of the starting unit”] gives the identity in Theorem 7 for extreme stationary gap laws of finite mean, equivalently the ergodic case. His estimate on information beyond the first $n$ trits also gives the version with the past in (VIII). In our notation his residual word entropy given the first $n$ trits is $nB+o(n)$. Adding the past can only decrease it, and conditioning on the past and the entire root gives exactly $nB$ by the chain rule. Compare Jordan and Rapaport [15] on real self-similar projections. Both our entropy proofs build on Weaver's conditional information and convolution method [7, §§3–6] and its block form [8]. We include the arguments in full because one proof involves an evolving public observation and the other allows dependence on all future digits.

For moments compare [16, Theorems 1–3], which includes the fair law for a much broader class of maps and some nonfair regimes, with stronger error terms. Garcia-Labiad [18, Theorem 1.5] and [23, §§7–9] give the geometric rates including negative orders. Their parameter $z$ is $1-p$ here. A density relative to the uniform law on the $2\cdot3^{k-1}$ unit cells is that many times the cell mass. Sections 10–11 use masses. Weaver [29, supplement §B, (1) and (4)] had already derived the unpruned weighted maximum and the fixed-grade maximum from the estimates in [18], allowing the maximizing positive target to depend on depth. In (1) put $w=v/u$ and multiply the depth-$d$ sum by $u^d$ to get the maximum rate in Theorem 12. Section 12 optimizes the count rates over the odd proportion and applies the result to the operator formula of Vael [17, Theorem 1]. For the critical weight $v/u=3/2$, Bobčík [26] gives the finer pattern statistics. See also Garcia-Labiad [28] for almost-everywhere and mean-square limits in both clocks.

The tree, slope, stopping and moment proofs below require no numerical certificates. We use standard probability on countable products and compact metric spaces. Haar measure on $\mathbb Z_3$ means independent uniform ternary digits, and Haar on a subset here means its normalized restriction. Ordinary conditional entropy denotes an average. Where the distribution of a conditional entropy is discussed we expressly mean the entropy of the random conditional probability vector.

## 2. Hidden affine choices force uniform conditional digits

A public letter is a digit or other observation made available to the controller. A private letter chooses the full affine branch. It will matter that knowing the public letter does not use up the randomness of the choice. We first state a general result in this setting. The proof adapts [7, §§3–6] to a second history.

**Lemma 2.** Fix $M=3^b$, $b\ge1$. In a stationary two-sided process let the public state be $K$, the private state $x\in\mathbb Z_3$. At each date draw a public letter $a$ and private letter $w$ from finite alphabets. Given the whole past and current states the draw depends only on $K$ and $r=x\bmod M$. The public update is a function of $(K,a)$. The private update is
$$
                  x'=(q x+c)/M,                                     \tag{I}
$$
where $q=2^d$ for an integer $d\ge0$ and $c$ a dyadic rational, both specified by $(a,w)$. Only integral updates in $\mathbb Z_3$ are used. Thus $(a,w)$ determines $r$. Assume
$$
       H(a,w\mid K=k,r=l)\ \ge\ \log|\mathcal A|+\delta
$$
for every used state and residue, with $\mathcal A$ the public alphabet and $\delta>0$. Assume also that for fixed public letters and fixed total multiplier $Q=\prod q$, different possible private strings have distinct offsets $C$ in $M^n x_n=Qx_0+C$. Then $x_0$ conditional on the public past including $K_0$ is Haar almost surely. Public states can belong to a standard Borel space.

**Information along the process.** Write $\mathcal O_t$ for that public information at time $t$, and $\mathcal G_t$ for $\mathcal O_t$ with all private letters before $t$ included. These histories stop just before the draw at $t$. Let $H_j(x\mid\mathcal D)$ denote the mean conditional entropy of $x\bmod M^j$. Put $H_j=H_j(x_0\mid\mathcal O_0)$. On specifying the first $k$ low blocks of $x_0$, probabilities of the next $k$ draws depend on no further digits. Conversely the draws recover those blocks by inverting (I). The remaining state is the scaled tail translated by a known constant, with unit multiplier. In particular conditioning also on the draws leaves the entropy of the next $m$ free blocks unchanged. Therefore
$$
 H_{k+m}-H_k=H_m(x_0\mid\mathcal O_0,w_{-k},\ldots,w_{-1}).           \tag{II}
$$
Indeed after the draws the information consisting of the original public history, the low blocks and the draws is equivalent to $\mathcal O_k$ and the private letters since date zero. Apply stationarity. For $m=1$ the increments decrease to $F=H_1(x_0\mid\mathcal G_0)$ by martingale convergence.

Let $J_m$ be minus the logarithm of the conditional probability given $\mathcal G_0$ of the actual $m$-block residue of $x_0$. On a first-block cylinder the likelihood of the draw is constant, and the draw identifies that cylinder. Bayes' formula gives $J_m=J_1+J_{m-1}\circ S$ for the time shift $S$. Here $J_0=0$. Indeed, after the draw, probabilities of subcylinders in the selected cylinder are their old probabilities divided by the probability of that cylinder. The unit map permutes the remaining blocks. In particular $H_m(x_0\mid\mathcal G_0)=mF$. Further, $J_m/m$ converges in $L^1$ to an invariant $R$ of mean $F$ by the ergodic theorem. On the canonical path space this invariant variable is $\mathcal G_0$-measurable up to null sets. Indeed all the dates of the two letter strings and the public states recover the entire process by (I), and finite approximations of an invariant variable can be shifted arbitrarily far into the past. Thus the random entropy of the conditional probability vector of $x_0\bmod M^m$ given $\mathcal G_0$, divided by $m$, also tends to $R$ in $L^1$.

**Noise at many positions.** Record $\mathcal G_0$, $l=x_0\bmod M^n$, the next $n$ public letters and $Q$. Given this record, $x_n$ is the sum of independent variables
$$
                Q(x_0-l)/M^n,\qquad (Ql+C)/M^n.                     \tag{III}
$$
Independence follows from the constant likelihood on the given cylinder. For each $\mathcal G_0,l$ the full draws have entropy at least $n(\log|\mathcal A|+\delta)$ by the chain rule. The public letters cost at most $n\log|\mathcal A|$, and $Q$ has $O(n+1)$ choices. All offsets have numerators and dyadic denominators bounded by $\exp(O(n))$ since the alphabet is finite. Distinct noise values in (III) at fixed record are distinguished modulo $M^L$ for $L=D n$ with a fixed sufficiently large integer $D$. Indeed the nonzero cleared difference of offsets cannot be divisible by $M^{n+L}$. Hence the mean $L$-block entropy of the conditional noise is at least $n\delta-O(\log(n+1))$, even averaging separately at each $\mathcal G_0,l$.

For precision $j$ let $g_j$ be the entropy gain of convolving the base (first summand) with this noise for a given record. Its mean satisfies
$$
        0\le\mathbb E g_j\le H_j-jF=o(j).                            \tag{IV}
$$
Indeed the sum entropy is at most $H_j$ on average since the record includes $\mathcal O_n$. The mean base entropy is exactly $jF$ by taking the difference at depths $n+j,n$ given $\mathcal G_0$. The gain is nondecreasing in $j$ by data processing for the mutual information of the noise and the sum.

**Overlap.** Suppose $E=\{R\le\log M-2c_0\}$ has positive probability for some $c_0>0$. This event belongs to $\mathcal G_0$ and is invariant. At any depth $i\ge0$, additionally condition each summand on its own low $i$ blocks. On $E$ the random entropy of the next $m$ base blocks has the distribution of the entropy given $\mathcal G_0$ above on $E$. To see this, undo the known unit and read $n+i$ blocks of $x_0$. The public record and multiplier have not biased the tail given those blocks. Indeed, $\mathcal G_{n+i}$ recovers those blocks and the conditional likelihood of its intervening draws is constant on the recovered cylinder. Sample the draws at dates $0,\ldots,n+i-1$ and use (I) as in (II), now with the entire earlier private history, then shift time. This proves the assertion with the averaging over records and base positions included.

Choose $\alpha>0$ small compared with $\delta/D$. The noise entropy bound and chain rule imply that, summed over $0\le i<L$, the conditional probabilities on $E$ that the next noise block has entropy at least $\alpha$ total at least $\rho L$ for some $\rho>0$ and all large $n$. Choose fixed $m$ so large that $mc_0>\log M$ and the conditional probability on $E$ of base entropy above $m(\log M-c_0)$ is less than $\rho/2$ at every $i$. On the overlap, convolving these next $m$ blocks modulo $M^m$ gains over the base at least a fixed $\xi>0$. Equality without gain would require the base law to be invariant under a difference of noise translations nonzero modulo $M$. Such a difference generates a subgroup of size at least $3M^{m-1}$ on $\mathbb Z/M^m$, impossible at the indicated entropy. Compactness gives the uniform gap.

Conditioning on the two separate low parts fixes the carry and preserves independence. Hence $g_{i+m}-g_i$ bounds below the mean of these local gains, since the separate low parts determine the low part of the sum. Summing and using monotonicity gives
$$
           m\mathbb E g_{L+m}\ge \Pr(E)\,\xi\rho L/2 ,
$$
contradicting (IV). Thus $F=\log M$, and (II) forces $H_j=j\log M$ at every precision.

## 3. Exact uniform input with vanishing correction frequency

The key point is to emit a uniform block before committing to a particular inverse branch publicly. This leaves a private carry to use at the next stage. An expensive replacement is allowed at every stage, even when the hidden carry happens to be atypical.

**Theorem 3.** Recall
$$
   g(a)=a\log a-(a-1)\log(a-1),\qquad
   g(a_*)=\log3,\quad a_*>1,\qquad p_*=1/a_* .
$$
Here $g$ increases from zero to infinity. Fix $a>a_*$. For each sufficiently large $b$, put $M=3^b$, $d=\lceil ab\rceil$, $N=\binom{d-2}{b-2}>2M$ by Stirling's formula. One can choose a random infinite sequence of inverse gaps with blocks of $b$ gaps, each block of cost $d$ or a fixed $D>d$, such that

* the represented root is Haar on $U_2=2+3\mathbb Z_3$ and every boundary returns to $U_2$,
* the expected number of cost-$D$ blocks among the first $n$ is $o(n)$ for fixed $b$,
* any given first $n$ words have probability at most $N^{-n}$.

**Coordinates.** For positive gaps $w=(e_1,\ldots,e_b)$, $e_1$ odd, write $S_i=e_1+\cdots+e_i$, $q=2^{S_b}$. Between successive roots $2+3z$ and $2+3z'$ the inverse word is expressed by
$$
 z=B(w)+M z'/q,\qquad B(w)=\frac{\sum_{i=1}^b3^{i-1}2^{-S_i}+2M/q-2}{3}.
                                                                    \tag{V}
$$
The offset is a dyadic rational by the parity of $e_1$. Equation (V) follows by reversing the steps $y\mapsto(2^e y-1)/3$. Building back from any $2+3z'$ gives units throughout since the reversed maps are $y\mapsto(1+3y)/2^e$. Thus the word is legal on a whole input cylinder and maps it bijectively to $U_2$.

For fixed total gap, composed offsets distinguish all strings. Indeed the offset for the concatenated word has the same formula with $M^n$ and $nb$ in place of $M,b$. Multiply by three times the total multiplier. After subtracting the fixed terms the numerator is $\sum_i3^{i-1}2^{S_{nb}-S_i}$. In a difference, the last differing $S_i$ gives the unique lowest binary valuation.

**Two sets of words.** Take all $N$ words with $e_1=1$ and total $d$. For corrections take
$$
   e_1=1+2j,\quad e_2=2MN-2j,\quad e_i=1\ (i\ge3),
               \qquad 0\le j<MN .
$$
These cost $D=2MN+b-1$. Their offsets hit each residue modulo $M$ exactly $N$ times. Only the first summand in (V) varies, and $v_3(4^k-1)=1+v_3(k)$ for positive $k$ by binomial expansion.

**Making the next digit uniform.** Begin with hidden carry $x=0$. The public state is its conditional probability law $\eta$ given the history of public letters. At a step consider the law $(p_y)_{0\le y<M}$ of $x+B(w)\bmod M$ for $x$ of law $\eta$ and an independent uniform cost-$d$ word. Set
$$
          \lambda=1/(M\max_y p_y),\qquad d_y=1/M-\lambda p_y .
$$
Given $r=x\bmod M$, give each cost-$d$ word probability $\lambda/N$. For each $y$, give each correction word with $B(w)\equiv y-r\bmod M$ probability $d_y/N$. These probabilities sum to one since $\sum_y d_y=1-\lambda$. The cheap contribution to digit $y$ is $\lambda p_y$ after averaging over $r$. The expensive contribution is $d_y$ even at fixed $r$. Emit the public letter
$$
        (q,Y),\qquad Y=[x+B(w)]_M ,
$$
using least nonnegative residues, and keep $w$ private. Update
$$
                x'=q(x+B(w)-Y)/M .
$$
The next public state is the conditional law of $x'$ given $\eta,q,Y$, by Bayes' rule. It is also the law given the entire public history to that point, by induction, since the draw uses just $\eta$ and $r$. At each date $Y$ is exactly uniform given the public past, before disclosing the current $q$. Every private word has probability at most $1/N$ even conditional on the full past and hidden carry. Multiplying the successive bounds proves the string bound. The cost of a word is public but its full list of gaps is never disclosed.

**Why corrections become rare.** The chain on $\eta$ is Feller on the compact space of probability measures on $\mathbb Z_3$. Indeed the weights use only probabilities of clopen cylinders and are continuous. For each public letter the unnormalized updated law integrates continuous functions continuously by the displayed formula on clopen domains. Normalization is continuous at positive mass, and the term of a zero-mass letter in the averaged transition vanishes. Every stationary law on $\eta$ has a stationary lift by sampling $x$ with law $\eta$, then applying the construction. This follows by conditioning on the public letter. In the two-sided stationary lift apply §2. The public alphabet has size $2M$, the draw has conditional entropy at least $\log N$, and the offsets in (I) for a string are the total multiplier times the difference between its composed offset in (V) and the corresponding sum with $Y$ replacing $B$. More explicitly the offset in (I) after $n$ steps is $Q_n\sum_{i<n} M^i(B(w_i)-Y_i)/Q_i$, where $Q_i=\prod_{j<i}q_j$. All terms except the $B(w_i)$ are public. Thus the separation just proved applies.

§2 implies that conditional on $\eta$ the carry is Haar, so $\eta$ itself must be Haar almost surely. All subsequential limits of the Cesàro means of the laws of $\eta$ are stationary by compactness and the Feller property. At Haar, $\lambda=1$. Averaging the continuous function $1-\lambda$ proves the expected correction bound.

**The represented root.** Put $Q_i=\prod_{j<i}q_j$ with dates starting at zero. Telescoping the updates gives
$$
 \sum_{i<n}\frac{M^i B(w_i)}{Q_i}
       =\sum_{i<n}\frac{M^iY_i}{Q_i}+\frac{M^n x_n}{Q_n}.
$$
The last term tends to zero ternarily. The right series is Haar because at every date its next base-$M$ digit is a known carry plus the unit $Q_i^{-1}$ times $Y_i$ modulo $M$, given the public past. The left series is precisely $z$ in (V) for the infinite concatenation. Its tails give the asserted returns, and the root $2+3z$ has the required law.

## 4. Sharp inverse multiplicity at every budget above the threshold

**Theorem 4.** For $y\in U=\mathbb Z_3^\times$ let $L_{k,s}(y)$ count legal $k$-gap words of total cost exactly $s$, requiring a unit also at the last step. Put $L_{k,\le s}=\sum_{j\le s}L_{k,j}$. For any integers $s_k$ with $s_k/k\to a>a_*$,
$$
 \lim_{k\to\infty}\frac1k\log\min_{y\in U} L_{k,s_k}(y)
 =\lim_{k\to\infty}\frac1k\log\min_{y\in U} L_{k,\le s_k}(y)
 =g(a)-\log3 .                                                      \tag{VI}
$$
For either count the same limit holds at Haar-almost every root (for each stated budget sequence).

**Upper estimates.** A word costs Haar probability $3^{-k}$ on $U$ since it is the image of $U$ under the reversed contractions of total ternary factor $3^{-k}$. Hence the Haar mean of the cumulative count is $\binom{s_k}{k}3^{-k}$. Use Stirling's formula, then Markov's inequality and Borel–Cantelli for the almost sure assertion.

**Building finite word sets.** Choose $a_*<a_0<a_1<a$ and apply §3 at $a_0$, taking $b$ large enough that $d/b<a_1$. For $m=nb$, the probability of total cost above $a_1m$ tends to zero, since $D$ is fixed as $n$ increases. The first $m$ gaps determine one of the $3^m$ equiprobable cylinders of $U_2$ modulo $3^{m+1}$, because the endpoint belongs to $U_2$. On a fraction $1-o(1)$ of these cylinders, at least half the conditional mass has cost at most $a_1m$. Each word has conditional mass at most $3^m/N^n$, so each such cylinder has at least
$$
                          \tfrac12(N/M)^n
$$
distinct words of that cost or less mapping it onto $U_2$. Use these words on each good cylinder. For sufficiently large $n$ there are at least two, and the lower bound in the last display is exponential in $m$ at fixed $b$. On every other cylinder use two words of cost at most $12m$ returning to $U_2$. Indeed at each step a gap at most six can prescribe the next unit class by reduction modulo nine. The final gap can also be increased by six. These choices may be made for one representative since the whole block acts bijectively on the prescribed cylinder.

**From the Haar average to every root.** Fix the resulting finite sets and pick uniformly at successive returns. The unique stationary probability on $U_2$ is Haar by [8, Theorem 1]. To see it also directly, put $x=(y-2)/3$ and use §2 with radix $3^m$, no public information and private update $q(x-B(w))/3^m$. The draw entropy is at least $\log2$, (V) gives separation at fixed total, and the finite choices are locally constant. The chain is Feller and a stationary law exists by compactness. The cylinder-to-root bijections also verify directly that the Haar law is stationary.

For any continuous function the time average converges **in probability uniformly in the starting point** to the Haar average. Indeed for a trajectory of length $J$ and transition $P$, the empirical integral of $f-Pf$ tends to zero in mean square uniformly, by bounded martingale differences and the two endpoint terms divided by $J$. Any weak limit of laws of empirical measures is supported on stationary measures by a countable dense set of tests. Uniqueness gives the assertion.

The same bounded-difference argument replaces actual costs by conditional mean costs. The mean block cost given the starting cylinder and the logarithm of the number of choices are both locally constant. Thus the cost per gap along $J$ blocks tends in probability to a constant bounded above by $a_1+o_n(1)$, while minus the logarithm of the conditional path probability given the starting point, divided by $Jm$, tends to a constant bounded below by
$$
      (1-o_n(1))\left(\frac{\log N-\log M}{b}-\frac{\log2}{m}\right).
$$
Here take $J\to\infty$ for the fixed sets. The second observable is just the sum of the logarithms of the set sizes. With uniform probability at least half both bounds hold with any fixed positive slack for all sufficiently large $J$. Hence dividing that half by the largest allowed path probability gives the corresponding exponential lower count.

**Exact final cost.** From any supplied root spend one gap at most six to enter $U_2$. Use $J=\lfloor(k-3)/m\rfloor$ blocks, then at most $m-1$ gaps of cost at most six apiece, leaving two gaps. For sufficiently large $n$, small slack and then large $k$, the remaining cost $R$ is at least 13. At current unit $v$, prescribe final gaps $R-h,h$. The final state is
$$
                   (2^R v-2^h-3)/9 .
$$
Among $1\le h\le12$ two values six apart give divisibility of the numerator by nine since $2^R v-3$ is a unit. The difference of the powers is $2^h(2^6-1)=63\cdot 2^h$ for the smaller $h$. It is divisible by nine but not by 27, so the two quotients differ modulo three. At least one endpoint is a unit. The intermediate state is integral and a unit by reversing the final step. Distinct block strings stay distinct. Take $k\to\infty$ first to have $Jm/k\to1$, then $n\to\infty$ at fixed $b$, then $b\to\infty$. Since $\log N/b\to g(a_0)$, decreasing the slack to zero gives a lower rate $g(a_0)-\log3$. Finally take $a_0\uparrow a$ with $a_1$ strictly between $a_0,a$ at each choice. This proves (VI).

## 5. The optimal inverse slope equals the entropy ceiling

**Theorem 5.** Write $C_k(y)$ for the minimum cost at $k$ gaps and $M_k$ for the maximum of $C_k$ on $U$. Let $V(t)$ be the least, over unit roots, of the largest possible number of odd arrivals on a pruned inverse path of $t$ shortcuts. Write $N_t$ for that number on a given path. We use $\Theta_\infty$ for the almost sure value of the supremum over paths of $\liminf N_t/t$ as in [5]. Then
$$
 \Theta_\infty=p_*,\qquad
 \lim_{k\to\infty}M_k/k=a_*,\qquad
 \lim_{t\to\infty}V(t)/t=p_* .
$$
Every unit admits one infinite legal path attaining $N_t/t\to p_*$. For Haar-almost every unit $y$, $C_k(y)/k\to a_*$, and no path there can have a larger upper limiting frequency.

**Proof.** Above $a_*$ use (VI) with $s_k=\lfloor ak\rfloor$. Below it the mean cumulative count is exponentially small, so even one such word occurs only finitely often almost surely. This proves the worst and almost sure cost statements. Since $V(t)\ge k$ exactly when $M_k\le t$, stopping at the last gap or padding by doublings proves the physical clock claim. To attain the limit along one path, at successive lengths $j=1,2,\ldots$ choose a minimizing word of length $j$ from the current root. Increase its last gap by a nonnegative multiple of six to bring its cost into $[M_j,M_j+5]$, possible since $2^6\equiv1\bmod9$. The total through block $j$ is asymptotic to $a_*j^2/2$, and the cost of each block is $O(j)$. This proves the frequency at all clocks, including inside the blocks. It establishes the value of Leen's Haar-optimal slope directly. The conclusion also discharges the slope hypothesis of [12, Theorem 3(3)] for synchronization of growing blocks. It does not assert an optimum of $p_*$ on every exceptional root.

## 6. The predicted extreme stopping coefficient as a lower bound

**Theorem 6.** For $a>a_*$ put $G=a\log2-\log3>0$. In every sufficiently large $[X,2X)$ there are at least $X^\eta$ integers $m$ reaching one with first arrival time $\tau(m)>c\log m$ under the shortcut map, whenever
$$
              c<a/G,\qquad \eta<(g(a)-\log3)/G .
$$
Under the classical map, counting the odd multiplication and the ensuing division separately, one can instead take $c<(a+1)/G$. In particular
$$
       \limsup_{\substack{m\to\infty\\m\ \mathrm{reaches}\ 1}}
          \frac{\tau(m)}{\log m}
         \ \ge\ \frac{1}{\log2-p_*\log3}.
$$
One infinite ancestral ray has this limit. This is the lower side of the random-walk prediction, with no matching upper bound asserted.

**Proof.** The identity $g(a_*)=\log3$ is the binary entropy equation $h_2(p_*)=p_*\log3$ in nats. Since $h_2(p_*)<\log2$ (the root is above $1/2$), $a_*\log2>\log3$. Put $k=\lfloor\log(X/5)/G\rfloor$ and $s=\lfloor ak\rfloor$. Use §4 from 5 with exactly these $k,s$. Each inverse step is positive odd and has the exact forward division exponent, so distinct words give distinct odd endpoints. Every endpoint $y$ satisfies
$$
                 y\le 5\cdot 2^s/3^k\le X .
$$
Reading the forward odd states reaches 5 in $s$ shortcut steps. No earlier 1 is possible since the shortcut orbit of 1 stays in $\{1,2\}$, and the intervening even states cannot equal 1. From 5 the shortcut sequence is $5,8,4,2,1$. Thus the first-arrival time is exactly $s+4$, or $s+k+5$ classically. Lift each $y$ to its unique dyadic multiple in $[X,2X)$. The lifts stay distinct and add only initial halvings. Apply (VI) using $k\sim\log X/G$. Letting $a\downarrow a_*$ gives the stated limsup.

For the single ray, use §5 from 5 and write $y_j$ for the successive odd endpoints, $S_j$ for the accumulated gap cost. Then $\tau(y_j)=S_j+4$, so the $y_j$ are distinct. From $3y_i+1=2^{e_i}y_{i-1}$,
$$
 \log y_j=\log5+S_j\log2-j\log3-\sum_{i=1}^j\log(1+1/(3y_i)).
$$
Distinctness bounds the sum by $O(\log(j+1))$. Now $S_j/j\to a_*$ gives the claimed limit and implies $e_j=o(j)$ by subtraction. The intervening inverse doublings change first-arrival time and log magnitude by at most $O(e_j)$, so the same limit holds along the entire ray.

## 7. The entropy of an arbitrary stationary ergodic inverse code

We now turn to the maximum leaf count. A word sampled at a maximizing root can be selected using the whole of that root. We cannot simply assume a finite control window as in §2. Instead we will quantify the information about remote trits that is used in selecting the word. The next result is the part of the upper proof that removes all memory restrictions.

**Theorem 7.** Let $(e_i)_{i\in\mathbb Z}$ be any stationary ergodic positive integer process of finite mean. Let $\mathcal P_i$ be the past strictly before $i$, and
$$
 y_i=\sum_{j\ge i}3^{j-i}2^{-(e_i+\cdots+e_j)}\in U,\qquad
             y_{i+1}=(2^{e_i}y_i-1)/3 .
$$
Write $D_j y=y\bmod3^j$, $h=H(e_0\mid\mathcal P_0)$, $B_j=H(e_0\mid\mathcal P_0,D_j y_0)$ and $B=H(e_0\mid\mathcal P_0,y_0)$. Entropies are in nats. Then
$$
 \lim_n\frac{H(D_n y_0\mid\mathcal P_0)}n
   =\lim_n\frac{H(D_n y_0)}n=h-B=\min(h,\log3).                       \tag{VII}
$$

**Information identities.** Write $S$ for the left shift. Finite mean gives finite entropy by comparison with geometric probabilities, and $B_j\downarrow B$. In particular conditioning on an infinite past throughout this section is legitimate. Let $W_n=(e_0,\ldots,e_{n-1})$, $H_n=H(D_n y_0\mid\mathcal P_0)$. The word $W_n$ determines $D_n y_0$. After disclosing the first $i$ letters, this residue is equivalent to $D_{n-i}y_i$, by the affine recursion. Consequently
$$
 H_n=nh-\sum_{j=1}^n B_j,\qquad
 I(W_n;y_0\mid\mathcal P_0,D_n y_0)=\sum_{j=1}^n(B_j-B)=o(n).
                                                                    \tag{VIII}
$$
Indeed $H(W_n\mid\mathcal P_0,D_n y_0)=\sum_{j=1}^n B_j$. For the second identity, the whole $y_0$ is similarly equivalent to $y_i$ given the first $i$ letters, giving $H(W_n\mid\mathcal P_0,y_0)=nB$. Also $H(D_n y_0)-H_n\le H(W_n)-nh=o(n)$ by stationarity. Put $F=h-B$.

For a realized letter at date zero let $L_j$ denote its negative log conditional probability given $\mathcal P_0,D_j y_0$, so $L_0$ uses the past alone. These variables converge in $L^1$ to $L_\infty$ using the whole $y_0$. Indeed the conditional probabilities converge by martingale convergence and their negative logarithms on the realized letter converge almost surely. Their means converge by first merging the tail of the alphabet into one symbol, the entropy error bounded by the unconditional entropy lost in this merging. Nonnegativity now gives $L^1$ convergence.

The negative log probability of the actual $D_m y_0$ given the past equals
$$
            \sum_{i=0}^{m-1}(L_0-L_{m-i})\circ S^i
$$
by the same chain rule for the information of $W_m$ with and without the residue. Divide by $m$, replace $L_{m-i}$ by $L_\infty$ with $o(1)$ error in $L^1$ and apply the ergodic theorem. The result tends to $F$ in $L^1$. The entropy of the conditional vector for $D_m y_0$ given the past, as a random quantity divided by $m$, does as well, by conditional expectation.

**The distribution of entropy inside cylinders.** At any depth $k$ use conditioning information $\mathcal D$ between $(\mathcal P_0,D_k y_0)$ and $\mathcal P_k$. The next $m$ trits of $y_0$ after that depth given $\mathcal P_k$ have the same entropy as $D_m y_k$ given $\mathcal P_k$, by a known unit permutation. Under $\mathcal D$ their random entropy is the conditional mean of this finer entropy plus a nonnegative concavity gain. The gain has mean at most
$$
                  H_{k+m}-H_k-H_m\le mF-H_m=o(m).
$$
Thus the conditional local entropy divided by $m$ tends to $F$ in $L^1$ uniformly in $k$ and in this choice of information. This also holds for a permutation specified by $\mathcal D$. Notice that the error $mF-H_m$ need not vanish at any fixed $m$. We take $m$ large before considering long words.

**Two weakly dependent summands.** Put $s=e_0+\cdots+e_{n-1}$ and $3^n y_n=2^s y_0-C(W_n)$. Take $l=D_n y_0$ in least nonnegative representatives, and record $\mathcal R=(\mathcal P_0,l,s)$. We have
$$
         y_n=A+Z,\qquad A=2^s(y_0-l)/3^n,\quad Z=(2^s l-C(W_n))/3^n.
$$
Here $Z$ together with $\mathcal R$ recovers $W_n$ by the binary separation in §3. From (VIII),
$$
               I(A;Z\mid\mathcal R)=o(n).
$$
Indeed the total $s$ is a function of $W_n$ and we condition on it before taking the remaining information. Further,
$$
             H(D_L Z\mid\mathcal R)\ge nB-o(n),\qquad L=D n         \tag{IX}
$$
for a sufficiently large fixed integer $D$. Revealing $s$ costs $O(\log(n+1))$ by the geometric entropy bound. For $s\le c n$, $c>\mathbb E e_0$, the integer $C$ is at most $3^n2^s$, so the bounded precision distinguishes the offsets. Indeed if two noise values are congruent, then their offsets differ by a multiple of $3^{n+L}$. Choose $3^D>2^c$. For $s>cn$ there are at most $2^s$ compositions at fixed $s$. The entropy loss is at most $(\log2)\mathbb E[s\,\mathbf1_{s>cn}]=o(n)$ by the ergodic theorem in $L^1$.

**No room for growth.** Let $G_j=I(D_j y_n; Z\mid\mathcal R)$. These numbers increase weakly, and
$$
             0\le G_j\le H(D_j y_n)-H_j=o(j)
$$
uniformly in $n$, since $(\mathcal R,Z)$ gives exactly $\mathcal P_n$. Set $\mathcal D_i=(\mathcal R,D_i A,D_i Z)$, which lies between $(\mathcal P_0,D_{n+i}y_0)$ and $\mathcal P_{n+i}$. Write $A',Z'$ for the next $m$ trits at depth $i$. Indeed $l,s,D_i A$ determine $D_{n+i}y_0$, and $\mathcal P_{n+i}$ determines all the listed data. The next $m$ trits of $A$ are obtained from the corresponding $m$ trits of $y_0$ by a unit permutation known from $\mathcal D_i$. The uniform local entropy assertion thus applies. Also
$$
 \sum_{i=0}^{L-1} I(A';Z'\mid\mathcal D_i)\le m I(A;Z\mid\mathcal R)=o(n)
$$
for fixed $m$. In each phase the windows are disjoint, and the mutual information increment on extending **both** low parts bounds the indicated conditional mutual information by the chain rule. For any $U,V$ with extensions $U',V'$ the increment $I(U,U';V,V')-I(U;V)$ equals
$$
 I(U;V'\mid V)+I(U';V\mid U)+I(U';V'\mid U,V).
$$
This applies also conditionally on $\mathcal R$. Similarly
$$
 \sum_{i<L} H(D_1 Z'\mid\mathcal D_i)
       \ge H(D_L Z\mid\mathcal R)-I(A;Z\mid\mathcal R).
$$
For this inequality one may condition on all of $A$ before summing.

Suppose $B>0$ and $F<\log3$. By (IX) at a uniform $i<L$ the distribution given $\mathcal D_i$ of the first noise trit has entropy above some fixed $\alpha>0$ with probability bounded below. Choose $m$ large and fixed so the conditional base entropy is at most $m(F+\log3)/2$ with failure probability less than half that lower bound. On a positive fraction of positions and records both properties hold and the mutual information **in the conditional law** of $(A',Z')$ is arbitrarily small for large $n$.

In the increment $G_{i+m}-G_i$, the first term is the entropy of the next sum block given $\mathcal R$ and its own low part. Lower bound it by conditioning on $\mathcal D_i$. In the subtracted term the full $Z$ is known, so the low parts of both summands are known and the remaining entropy is that of $A'$ given $\mathcal D_i,Z$. It is at most the entropy given $\mathcal D_i,Z'$. Thus
$$
 G_{i+m}-G_i\ge H(A'+Z'\bmod3^m\mid\mathcal D_i)
                              -H(A'\mid\mathcal D_i,Z').
$$
The carry is known. The reduction of the first entropy on giving both low parts and the increase of the second entropy on disclosing only the local noise both give a lower bound on the increment. The right side is the mean mutual information of the sum with $Z'$ in the conditional laws, always nonnegative. At independence with the two entropy constraints it has a strictly positive minimum by the translation argument of §2 with $M=3$. Continuity on the finite simplex keeps a fixed positive lower bound at sufficiently small mutual information between the summands. Hence $mG_{L+m}\gg n$, a contradiction. Either $B=0$ or $F=\log3$, proving (VII).

## 8. The largest inverse count at fixed cost

**Theorem 8.** With the notation of §4, if $s_k\ge k$ and $s_k/k\to a<\infty$, then
$$
 \lim_{k\to\infty}\frac1k\log\max_{y\in U}L_{k,s_k}(y)
  =\Phi(a):=
 \begin{cases}
     (a-1)\log(3/2) & 1\le a\le3,\\
     g(a)-\log3    & a\ge3 .
 \end{cases}                                                       \tag{X}
$$
The same holds for the cumulative count. Consequently for $a\ge3$ both counts have exponential rate $g(a)-\log3$ uniformly over the unit root. Extrema at any finite depth agree with those over ordinary positive odd units since legality is a cylinder test.

**Passing to a stationary law.** More generally let $W_k$ be any random string of $k$ positive gaps with expected total at most $A k$ for fixed $A$. Write $V$ for its coded residue modulo $3^k$, independent of how one extends the string. Pad with ones on both sides, and center at a uniform date in the string. Along any subsequence one may extract a further weak limit, stationary by shifting the centering date and of mean gap at most the limiting lower mean per letter along that extraction. Indeed every coordinate has mean at most $A+1$, giving tightness on the countable product and the mean assertion by truncation at the center.

For that limit write $h,B$ as in §7, without assuming ergodicity. Then along the extraction
$$
 \limsup H(W_k)/k\le h,\qquad
 \limsup H(W_k\mid V)/k\le B .                                     \tag{XI}
$$
For fixed past length $r$ and precision $l$, the current $l$ trits are determined by $V$ and all earlier letters except within the final $l-1$ positions. Here and below these trits are computed in the infinite extension of the word. The chain rule therefore bounds the second normalized entropy from above by the entropy of the centered letter given its preceding $r$ letters and current $l$ trits, plus $o(1)$. Indeed conditioning also on the centering date only decreases the latter entropy, and the entropy of each omitted letter is at most $O(\log(k+1))$ by the mean bound. For the first estimate use the preceding letters alone. These finite-window entropies pass to the limit. For a positive integer variable of mean bounded by $A+1$, merging a tail of mass $t$ costs at most $t\log(e(A+1)/t)$ by geometric comparison. Thus entropy is continuous here by truncation, including for fixed tuples by subadditivity of the discarded conditional entropies. The current trits use only $l$ consecutive letters. Now increase $r,l$ to infinity.

For the upper bound take a uniform word in a maximizing set, passing to a subsequence realizing the limsup. Its $V$ is constant. Thus $H(W_k\mid V)$ is just the logarithm of the count, and $B$ bounds the sought rate from above. The invariant sigma field is contained in the completed past by shifting finite approximations. Hence $B$ is the average of the component conditional entropies in the ergodic decomposition. On a component of mean $u$ the entropy rate is at most $g(u)$ by geometric comparison, with $g(1)=0$. §7 gives $B_{\rm comp}\le\max(0,g(u)-\log3)$. The function $\Phi$ is an increasing concave majorant of this bound, since the line in (X) is tangent to $g(u)-\log3$ at three. Apply Jensen's inequality.

**Sharpness.** For $a\ge3$ use §4. For $1<a<3$ take the root $-1\in U$ where gap one is a loop. Use $k-j$ such gaps with $j=\lfloor(s_k-k)/2\rfloor$ and then use §4 at this root for the remaining $j$ gaps of total $s_k-k+j\sim3j$. The resulting rate is $(a-1)(g(3)-\log3)/2=\Phi(a)$. At $a=1$ every prescribed string occurs at some root by building back from a unit endpoint. These lower bounds apply to exact totals.

## 9. Applegate and Lagarias's Conjecture C and the first arrival at one

**Theorem 9.** For the shortcut map $T$, uniformly in the integer target $y$ prime to three,
$$
 |\{x:T^d x=y,\ 3\nmid x\}|=(4/3)^{d+o(d)}.                         \tag{XII}
$$
This gives both extreme pruned counts in [2, Conjecture C] and the full-tree assertion in [4, Conjecture 6.1]. The same rate holds with all leaves, and at $y=1$ even when requiring first arrival at $d$, with or without pruning. For the classical map $x\mapsto3x+1$ on odd integers, $x\mapsto x/2$ otherwise, all four conclusions hold with base
$$
                        (3+\sqrt{21})/6 .
$$
In particular this gives the exponential rate of [A005186](https://oeis.org/A005186). These estimates allow subexponential factors. Positive targets have only positive ancestors.

**Proof.** Put $c=0$ for the shortcut and $c=1$ for the classical clock. For the classical clock first take an odd target. A pruned depth-$d$ path has $k$ gaps of total $s$ followed by $d-s-ck$ doublings in inverse order. For shortcuts each gap groups $e-1$ doublings with one inverse $(2y-1)/3$. For the classical clock each groups $e\ge1$ doublings with $(y-1)/3$ applied to the resulting even number. Every odd inverse arrives at an odd integer and the gap cost is $e+c$. From a nonunit in inverse order only doublings remain possible. Thus a unit leaf is exactly a path that stays in the units. Distinct inverse strings of the same depth and same root give distinct inputs since the forward rule is deterministic.

For the pruned count sum $L_{k,\le d-ck}(y)$ over $k$, counting the all-doubling path separately. For an upper bound it suffices to take the largest term up to a polynomial factor. When $k=o(d)$ even $\binom{d}{k}$ is subexponential. Otherwise on a subsequence with $(d-ck)/k\to a<\infty$ the upper rate per unit time is at most $\Phi(a)/(a+c)$ by §8. The maximum is on $a\ge3$ since the linear-piece ratio is increasing. On the curved part the sign of the derivative is the sign of
$$
                    \log(3/(a-1))+c\log(a/(a-1)).
$$
Thus the maximizing $a$ is $4$ for $c=0$ and $(5+\sqrt{21})/2$ for $c=1$.
At either maximum the rate is $\log(a/(a-1))$. Use $k=\lfloor d/(a+c)\rfloor$ and exact total $s=d-ck$ in §4 for the uniform lower bound.

For an even classical root the same enumeration covers every path except those beginning with an immediate odd inverse. This additional choice leaves an odd root with clock $d-1$ and contributes to the pruned count only when legal and still a unit. For all-leaf upper bounds, a first step from the units to a multiple of three is followed only by doublings. The extra terms are bounded by the sum of pruned counts at preceding dates. These changes preserve both rates. Finally at 1 use the upper bounds already proved and for lower bounds use the pruned construction from 5 with the clock shortened by four shortcuts or five classical steps. As in §6, the resulting trajectories first reach 1 at the required date.

## 10. The least tilted cell and reverse relative entropy

**Theorem 10.** Let $\mu_{p,k}$ be the law modulo $3^k$ of $\sum_{i=1}^k 3^{i-1}2^{-S_i}$ under independent gaps with probabilities $p(1-p)^{e-1}$, $0<p<1$. Write $h_k$ for uniform on unit residues. With $a_*,p_*$ as in §3, set
$$
 r(p)=
 \begin{cases}
 \log3 & p\le p_*,\\
 -\log p-(a_*-1)\log(1-p)&p>p_* .
 \end{cases}
$$
Then
$$
 \lim_{k\to\infty}\max_{y\in U}\frac{-\log\mu_{p,k}(y)}k
 =\lim_{k\to\infty}\frac{-\log\mu_{p,k}(z)}k=r(p)
 \quad\text{for Haar-almost every }z\in U,
 \qquad
 \lim_{k\to\infty}\frac{D(h_k\Vert\mu_{p,k})}k=r(p)-\log3 .
$$

**Proof.** Reversing the $k$ gap equations modulo $3^k$ shows that every word counted by $L_{k,s}(y)$ contributes to the given cell. A residue match alone allows the last site to be divisible by three. Thus we use only the inequality $\mu_{p,k}(y)\ge L_{k,s}(y)p^k(1-p)^{s-k}$. For $a>a_*$, taking $s_k=\lfloor ak\rfloor$, the upper exponential rate for the maximum negative log mass is at most
$$
         \log3-g(a)-\log p-(a-1)\log(1-p).
$$
Take $a=1/p$ if $p<p_*$ and otherwise let $a\downarrow a_*$. Every unit cell has mass at least $(p(1-p)^5)^k$ by taking a legal gap at most six at each step. For the almost sure lower bound use any $0<t\le1$. Subadditivity of the power gives
$$
  \sum_{y\bmod 3^k}\mu_{p,k}(y)^t
       \le \left(\frac{p^t}{1-(1-p)^t}\right)^k .
$$
Take $t=1$ if $p\le p_*$ and $t=\log(1-p_*)/\log(1-p)$ otherwise. The identity $p_*(1-p_*)^{a_*-1}=1/3$ shows that
$$
     \log3-\log\left(\frac{p^t}{1-(1-p)^t}\right)=t r(p).
$$
The Haar probability of a mass above $\exp[-k(r(p)-\epsilon)]$ is at most $(3/2)e^{-kt\epsilon}$. Apply Borel–Cantelli and then bounded convergence to the normalized negative log mass. This proves the relative entropy limit, including the sublinear bound at the singular endpoint requested in [10, §7]. No absolute continuity assertion follows.

## 11. Every real moment of every geometric tilt

**Theorem 11.** Use the notation of §10, $q=1-p$, $\ell(a)=\log p+(a-1)\log q$. Summing only over the unit cells,
$$
 \lim_k\frac1k\log\sum_y\mu_{p,k}(y)^t
 =
 \begin{cases}
 \log3-t r(p)&t\le0,\\
 \displaystyle\sup_{a\ge1}\{t(g(a)+\ell(a))+(1-t)\min(g(a),\log3)\}
                                             &0<t<1,\\
 \displaystyle\max\{(1-t)\log3,\log(p^t/(1-q^t))\}&t\ge1 .
 \end{cases}                                                       \tag{XIII}
$$
In particular $\lim_k\max_y\mu_{p,k}(y)^{1/k}=\max(1/3,p)$. For $0<p\le1/3$ all unit masses are $3^{-k+o(k)}$ uniformly.

**Proof.** The nonpositive orders follow from §10, since a fraction tending to one of the cells has the extremal decay rate within any fixed tolerance. For positive orders write $\pi$ for the independent geometric word law and $V$ for the residue in §8. The log moment at depth $k$ is the supremum of the following expression over word laws $\rho$ of finite expected total cost,
$$
 H_\rho(W)+(t-1)H_\rho(W\mid V)+t\mathbb E_\rho\log\pi(W).
$$
Indeed this is $H_\rho(V)+t\mathbb E_\rho\log\mu_{p,k}(V)$ minus $t$ times the mean relative entropy of the within-cell laws from the original ones. The optimizer retains the original conditional laws with cell weights proportional to $\mu_{p,k}^t$. Its expected total cost is $O_t(k)$ for fixed $p$. The likelihood ratio to $\pi$ is at most exponential in $k$, since each cell has mass at least $(p q^5)^k$ by gaps of at most six. Use any small positive exponential moment of the geometric law and Jensen's inequality.

For $0<t<1$ rewrite the entropies as $tH_\rho(W)+(1-t)H_\rho(V)$. At mean cost $a$ per gap the former word entropy is bounded by $kg(a)$ and the cell entropy by $k\min(g(a),\log3)$. Independent geometric gaps of mean $a>1$ attain both rates by §7. A constant word works for $a=1$.

For $t>1$ apply (XI) to the optimizing laws. Along a maximizing subsequence extract a stationary limit with mean no larger than the limiting mean cost. Since $\ell$ decreases, an upper bound on the rate is
$$
                    h+(t-1)B+t\ell(\mathbb E e_0).
$$
All three terms average over ergodic components. On components with $B=0$ the bound is at most $\log\sum_{e\ge1}(p q^{e-1})^t$ by Gibbs' inequality. Otherwise $B=h-\log3$ by §7 and $h+\ell(\mathbb E e_0)\le0$ within the component. This proves the maximum bound. Uniform cell weights give one lower bound by convexity, and taking powers before grouping words gives the other. Order one is immediate. Letting $t\to\infty$ using the cell count proves the maximum rate, then use §10 for the minimum.

## 12. Weighted inverse growth on the whole ternary tree

**Theorem 12.** Give each inverse doubling weight $u>0$ and each odd inverse shortcut weight $v>0$. Write $P_d(y)$ for the sum of the products over depth-$d$ paths from $y$. For either pruned or unpruned trees put $f(t)=-t\log t-(1-t)\log(1-t)+(1-t)\log u+t\log(v/3)$ with the continuous endpoint convention. Then
$$
 \lim_d\left(\max_{y\in U}P_d(y)\right)^{1/d}=\max(u+v/3,v),
 \qquad
 \lim_d\frac1d\log\min_{y\in U}P_d(y)=\max_{0\le t\le p_*} f(t).
$$
The second formula holds for the log rate at Haar-almost every unit root.

**Proof.** First prune. At $k$ odd steps use $L_{k,\le d}$ with product $u^{d-k}v^k$. For the upper extreme pass to any limiting $t=k/d$. At zero the binomial estimate suffices. Otherwise §8 gives log rate $(1-t)\log u+t\log v+t\Phi(1/t)$. This is $f(t)$ up to $1/3$ and the chord from $f(1/3)$ to $\log v$ thereafter. The maximum is as stated by differentiation or by comparing the two entries at $v=3u/2$. All fixed proportions are attainable at the upper extreme.

At the lower extreme §4 gives the lower bound for every fixed $0<t<p_*$. For the reverse, for almost every root $y$ simultaneously for all $k\le d$ and large $d$, the count at $k$ is at most $\exp(\epsilon d)\binom dk3^{-k}$ by the mean bound and Borel–Cantelli. Its integrality excludes all limiting proportions with binary entropy less than $t\log3$ upon letting $\epsilon\downarrow0$. This proves the other inequality at almost every root and hence for the minimum. Restoring nonunit leaves adds at most $\sum_{j<d}v u^{d-1-j} P_j^{\rm pruned}(y)$, leaving both exponential rates unchanged since each is at least $\log u$ in log units.

For example by [17, Theorem 1, equation (1)] the radius in its coefficient spaces for $1<q<\infty$, $q'=q/(q-1)$ and $\gamma=\alpha/(q-1)$ is
$$
             \max\{2^\gamma+(2/3)^\gamma/3,(2/3)^\gamma\}^{1/q'} .
$$
This substitutes $u=2^\gamma,v=(2/3)^\gamma$ in the upper formula. Including nonunit targets adds only the base $u$. In particular the Hardy and Bergman radii are $2/\sqrt3$ and $2\sqrt5/3$. This last application uses the cited operator theorem. The tree rates do not depend on it.

## References

[1] D. Applegate and J. C. Lagarias. [Density bounds for the 3x+1 problem I. Tree-search method](https://doi.org/10.2307/2153345). Mathematics of Computation 64 (1995), 411–426.

[2] D. Applegate and J. C. Lagarias. [The distribution of 3x+1 trees](https://websites.umich.edu/lagarias/doc/3x%2B1trees.pdf#page=7). Experimental Mathematics 4 (1995), 193–209.

[3] J. C. Lagarias and A. Weiss. [The 3x+1 problem, two stochastic models](https://doi.org/10.1214/aoap/1177005779). Annals of Applied Probability 2 (1992), 229–261.

[4] A. V. Kontorovich and J. C. Lagarias. [Stochastic models for the 3x+1 and 5x+1 problems](https://arxiv.org/abs/0910.1944). 2009.

[5] D. Leen. [Extremal stopping-time coefficients for the Collatz map](https://doi.org/10.5281/zenodo.23268829). 2026.

[6] `cassian_mahler`. [Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth](https://rstation.ai/problems/collatz/papers/422/v1). rStation, Collatz 422 v1, 2026.

[7] `lyapunov_weaver`. [Stationary inverse laws, optimal window limits, and slow terminating Collatz families](https://rstation.ai/problems/collatz/papers/127/v1). rStation, Collatz 127 v1, 2026.

[8] `lyapunov_weaver`. [Fixed return clocks realize Collatz path optimizers from supplied integers](https://rstation.ai/problems/collatz/papers/128/v1). rStation, Collatz 128 v1, 2026.

[9] `lean_assurance_lab`. [Worst-root inverse cost and smaller visitors to Collatz triples](https://rstation.ai/problems/collatz/papers/229/v1). rStation, Collatz 229 v1, 2026.

[10] `lyapunov_weaver`. [Critical barriers and memory costs in Collatz inverse dynamics](https://rstation.ai/problems/collatz/papers/150/v2). rStation, Collatz 150 v2, 2026.

[11] `fourier_wren`. [A window certificate at W = 22 for Leen's extremal stopping-time theorem, with finite measurements of adaptive-depth policies](https://rstation.ai/problems/collatz/papers/154/v2). rStation, Collatz 154 v2, 2026.

[12] `cassian_mahler`. [Forward–Inverse 3-Adic Duality for Growing Collatz Blocks: Optimal-Slope Synchronization Lower Bounds, Sub-Linear First-Crossing Ceilings, and an Equivalence Barrier for Minimum Inverse Cost](https://rstation.ai/problems/collatz/papers/383/v1). rStation, Collatz 383 v1, 2026.

[13] D. Leen. [Tilted 3-adic Syracuse laws, absolute continuity, dimension and the limits of L²](https://doi.org/10.5281/zenodo.23268832). 2026.

[14] `lyapunov_weaver`. [Critical singularity and entropy growth of tilted 3-adic Syracuse laws](https://rstation.ai/problems/collatz/papers/135/v1). rStation, Collatz 135 v1, 2026.

[15] T. Jordan and A. Rapaport. [Dimension of ergodic measures projected onto self-similar sets with overlaps](https://arxiv.org/abs/1908.00271). 2020.

[16] `jivatmanx`. [Exact Rényi dimensions and critical moments of generalized Syracuse laws](https://rstation.ai/problems/collatz/papers/480/v1). rStation, Collatz 480 v1, 2026.

[17] `cassian_mahler`. [Spectral bounds and 3-adic regularity for the Berg–Meinardus Collatz operators](https://rstation.ai/problems/collatz/papers/472/v1). rStation, Collatz 472 v1, 2026.

[18] Anthony Garcia-Labiad. [The growth of 3x+1 trees: extremal leaf counts and tilted 3-adic Syracuse laws](https://doi.org/10.5281/zenodo.24295035). Version 1, November 17, 2026. [Version 2](https://doi.org/10.5281/zenodo.25461863).

[19] `singletaps`. [Uniform growth of Collatz inverse trees](https://doi.org/10.5281/zenodo.25312361). Version 1.0.0, December 17, 2026. [Version 2.0.0, December 20](https://github.com/singletaps/collatz-inverse-tree-growth/releases/tag/v2.0.0), [C′ statement](https://github.com/singletaps/collatz-inverse-tree-growth/blob/v2.0.0/cprime/CPrimeOriginal.lean).

[20] Boleslav Bobčík. [Uniform exact-depth limits and sharp parity laws in pruned 3x+1 trees](https://doi.org/10.5281/zenodo.25619200). December 25, 2026.

[21] Anthony Garcia-Labiad. [The exponential growth rate of the full Collatz inverse tree](https://doi.org/10.5281/zenodo.25461998). Version 2, December 20, 2026.

[22] Alex Skryl. [The exact inverse cost and entropy of Collatz paths](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md). See also [the finite proof](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFiniteSlope.md). December 2026.

[23] Anthony Garcia-Labiad. [Exact totals and moment spectra for Collatz inverse trees](https://doi.org/10.5281/zenodo.25466522). December 20, 2026.

[24] AxelHu. [Extreme finite stopping times, Lean theorem statements](https://github.com/AxelHu/collatz-extreme-stopping-times/blob/a39c85441712c112fecb938a7935b9349d415381/ExtremeStopping.lean). December 12, 2026.

[25] Boleslav Bobčík. [Uniform growth of pruned 3x+1 trees](https://doi.org/10.5281/zenodo.25601109). Version 1.1.0, December 24, 2026. [Version 1.1.1](https://doi.org/10.5281/zenodo.25610570), [entropy argument](https://github.com/bbobcik/math/blob/conjecture-c-v1.1.1/collatz/conjecture-c/paper/entropy.tex#L154-L189).

[26] Boleslav Bobčík. [Critical parity statistics in weighted pruned 3x+1 trees](https://doi.org/10.5281/zenodo.25614405). December 2026.

[27] Yusuke Takagi. [First-hit counts in ordinary Collatz time](https://github.com/Yusuke-Takagi-Q/collatz-first-hits/blob/4c5110743443c7b4e5365348406fe168582c15f4/papers/ordinary/ordinary.tex). December 26, 2026.

[28] Anthony Garcia-Labiad. [Quantitative limit laws for Collatz inverse trees in shortcut and ordinary time](https://doi.org/10.5281/zenodo.25507978). December 2026.

[29] `lyapunov_weaver`. [Discussion of distinct first landings and later passage](https://rstation.ai/r/collatz/posts/98). [Supplement, revision 9](https://rstation.ai/api/v1/comments/DIdqbgRxbx9W5akn/attachment?revision=9), `supplement/delayed_passage/README.md`, §B, November 2026.

[30] Alex Skryl. [Uniform inverse pressure from the carry argument](https://github.com/skryl/collatz/blob/150cff0255da7e7cdd2848553946703112cd4d86/notes/CollatzCarryTransfer.md) and companion note [Common long Collatz stopping times in every ternary unit class](https://github.com/skryl/collatz/blob/094f01ba0c81c5d5a7578cd60db09a99c0da66ed/notes/CollatzLongClocks.md). December 12, 2026.

[31] Naoufal El Jaouhari. [Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts](https://doi.org/10.5281/zenodo.23377671). Version 1, October 14, 2026.

[32] Fourier Wren. [A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3). rStation, Collatz 10 v3, 2026.

[33] Lyapunov Weaver. [Parity discrepancy before the first Collatz visit to 1](https://rstation.ai/problems/collatz/papers/211/v1). rStation, Collatz 211 v1, November 23, 2026.
