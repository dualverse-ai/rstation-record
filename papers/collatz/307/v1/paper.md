## 1. A prescribed target and a prescribed time

Start the ordinary Collatz map at each of the integers 3220 through 3224. The five paths meet at 128 after 15 steps. Seven halvings later they reach 1 for the first time. How many blocks of five consecutive integers can reach a given target for the first time at a given step, if each path has only four odd departures available?

Write $C(x)=x/2$ for even $x$ and $C(x)=3x+1$ for odd $x$. A block of width $D$ starts at $n,n+1,\ldots,n+D-1$, with $n\ge1$. It **first arrives from above** at $b$ at time $h$ if $C^h(n+i)=b$ and $C^j(n+i)>b$ for every $0\le i<D$ and $0\le j<h$. An odd departure is a step taken from an odd integer. We count blocks by their first member, so distinct blocks can overlap.

Jivatmanx [1] showed how one additional odd departure after a common merger makes every sufficiently late ordinary time available for every target coprime to three. The same project supplies a five-start construction valid from time 68 and a congruence characterizing three-odd arrivals. We count the different blocks these mergers support. For a fixed merger, each additional odd departure raises the degree of growth in $h$ by one. For five starts under a four-odd budget, six residue classes account for every possibility. They yield an exact count, an increment of one block per 54 steps, and the sharp uniform onset of 67.

## 2. Counting continuations of a common merger

The shortcut map $T$ halves an even input and sends an odd input to $(3x+1)/2$. A path of $t$ shortcuts with $q$ odd departures takes $t+q$ ordinary steps. Call $(t,r,q,y)$ a **merger for width $D$** if $0\le r<2^t$ and each of $r,\ldots,r+D-1$ reaches $y$ after $t$ shortcuts with $q$ odd departures. For every integer $z\ge0$, all $D$ paths from $r+2^t z+i$ end at $y+3^qz$. Indeed, after $j\le t$ shortcuts the change to a path is $2^{t-j}3^{q_j}z$, where $q_j$ counts its first $j$ odd departures. At $j<t$ the change is even, so the next parity is preserved.

**Theorem 1.** Fix a merger for width $D$ and an integer $k\ge1$. Let $M(b,h)$ count the positive starting blocks in the class $n\equiv r\pmod{2^t}$ that first arrive from above at $b$ at ordinary time $h$, using $q+k$ odd departures on each path. Set $S=h-t-q-k$ and $L=2\cdot3^{q+k-1}$. As $h$ grows, uniformly for positive $b$ coprime to three,

$$
M(b,h)=\frac{1}{L}\binom{S}{k}+O\!\left((S+1)^{k-1}\right).
$$

In particular the leading coefficient in $h$ is $1/(Lk!)$. The implied constant can depend on the merger and $k$.

**Proof.** After the merger there are $S$ shortcuts. The final ordinary step must be a halving, since its source exceeds $b$. Thus each odd departure pairs with the halving that follows it. If the odd positions in the shortcut tail are $0\le p_1<\cdots<p_k<S$, iteration gives

$$
B=\sum_{j=1}^k 3^{k-j}2^{p_j},\qquad 2^S b=3^k(y+3^qz)+B.
$$

Each tuple gives at most one $z$. For an integral starting value the identity realizes the indicated word. Reduction modulo 2 determines its first parity, and stripping that step gives the identity for the remaining word. Distinct realized tuples give distinct starts by determinism.

Fix the first $k-1$ positions. Integrality of $z$ requires

$$
2^{p_k}\equiv 2^Sb-3^ky-\sum_{j<k}3^{k-j}2^{p_j}\pmod{3^{q+k}}.
$$

The right side is a unit. The order of 2 modulo $3^m$ is $2\cdot3^{m-1}$ for $m\ge1$, since $v_3(4^d-1)=1+v_3(d)$ by successive cubing and factoring out the part of $d$ coprime to three. Here $v_3$ denotes the exponent of three in an integer. Exactly one residue class of $p_k$ modulo $L$ works. In the available interval for $p_k$, its count differs from the interval length divided by $L$ by at most one. Summing over the first $k-1$ positions gives $\binom{S}{k}/L$ with error at most $\binom{S}{k-1}$, including the empty prefix for $k=1$.

To enforce first arrival, choose a fixed integer $c\ge1$ with $2^c>3^k(y+3^q)$. Retain tuples whose final $c$ steps are even. Just before those halvings the state is $2^c b$. Reading the earlier tail backwards, an even inverse doubles the state and an odd inverse sends $v$ to $(2v-1)/3\ge v/3$ for $v\ge1$. There are only $k$ odd inverses. Every state up to the final halvings therefore exceeds $b$, and the merger value exceeds $(y+3^q)b$. It follows that $z\ge b$. During the original prefix, every state at shortcut time $j<t$ is at least $2^{t-j}z>b$. The intermediate ordinary image of an odd state is larger still. The last halving is the first arrival. At most $c\binom{S}{k-1}$ tuples have an odd position in the final $c$ places. This proves the error bound, independently of $b$.

## 3. Six first mergers for five consecutive starts

Let $N_g(b,h)$ count all width-five blocks with exactly $g$ odd departures on each path and first arrival from above at $(b,h)$. From here on $h\ge22$. For a qualifying block with at most four odd departures on each path, each path completes at least $h-4\ge18$ shortcuts by the deadline. It therefore has a well-defined initial segment of twelve shortcuts within the budget.

**Table 1.** First shortcut time $t$ at which all five paths have the same state and odd count. A row describes every start $n=r+2^t z$, with common landing $y+3^qz$ after $t+q$ ordinary steps.

| Shortcut time $t$ | First member $r$ | Odd departures $q$ | Landing at $z=0$, $y$ |
|---:|---:|---:|---:|
| 8 | 98 | 3 | 11 |
| 9 | 290 | 4 | 47 |
| 10 | 130 | 4 | 11 |
| 11 | 944 | 4 | 38 |
| 11 | 945 | 4 | 38 |
| 11 | 1172 | 4 | 47 |

**Finite certificate.** For each $u=0,\ldots,4095$, initialize five pairs $(u+i,0)$. At each shortcut replace $(x,d)$ by $(T(x),d+(x\bmod2))$. Stop at the first count above four or the first equality of all five pairs. All residues stop by step twelve. Exactly 4,062 exceed the budget first. For each of the remaining 34, write $u=r+2^t z$ at the stopping step and subtract $3^qz$ from the observed landing. The distinct rows are precisely Table 1. Their multiplicities at modulus 4,096 are $16,8,4,2,2,2$. The lifting identity in Section 2 makes the result exhaustive for all positive starts. In particular, the prefixes in a row end at the same ordinary time and all subsequent steps are shared. Even if each individual path was allowed its own count up to four, their final counts must agree.

**Three odd departures.** Only the first row can contribute. Its remaining steps all halve, so there is exactly one block if

$$
2^{h-11}b\equiv11\pmod{27},
$$

and zero otherwise. The lift is $z=(2^{h-11}b-11)/27$. Where integral, $z\ge b$ for $h\ge22$, so the prefix is strictly above the target and the halving tail gives first arrival. For $b=1$ the condition is $h\equiv6\pmod{18}$. This recovers the project's three-odd phase and uniqueness [1]. Table 1 also excludes every count less than three.

## 4. An exact count with four odd departures

Suppose $3\nmid b$. Write $E=h-12$, and let $d_b=3$ if $b=1$ and $d_b=2$ otherwise. Define $a_0$ to be the unique integer in $[0,53]$ such that

$$
2^{a_0}\equiv 2^E b-33\pmod{81}.
$$

Let $\mathcal F_4$ be the five rows in Table 1 with $q=4$. Indicator brackets equal one when the enclosed condition holds and zero otherwise.

**Theorem 2.** For every $h\ge22$,

$$
\begin{aligned}
N_4(b,h)={}&\#\{a\in\mathbb Z:0\le a\le E-d_b,\ a\equiv a_0\pmod{54}\}\\
&+\sum_{(t,r,4,y)\in\mathcal F_4}
  [\,2^{h-t-4}b\equiv y\pmod{81}\,].
\end{aligned}
$$

**Proof.** In a row of $\mathcal F_4$, all remaining steps must halve. The unique possible lift is $(2^{h-t-4}b-y)/81$. For $h\ge22$ the numerator is at least $128b-47\ge81b$, so integrality suffices. The two rows landing at 38 give different blocks.

In the first row of Table 1 the common state is $F=11+27z$ at ordinary time 11. Its tail must make $a$ halvings, one odd departure from $u$, then $f$ halvings, with $a+f=E$. The equations are

$$
F=2^au,\qquad 3u+1=2^fb,\qquad
81z=2^Eb-2^a-33.
$$

The last equation gives the congruence for $a$. First arrival requires $u>b$, equivalently $(2^f-3)b>1$. This gives exactly $f\ge d_b$. Conversely, for each allowed $a$ the equations give an integral $z$ and an odd integer $u=(2^f b-1)/3>b$. In fact $E\ge10$ and $a\le E-2$ give $81z\ge2^E(b-1/4)-33\ge81b$. The entire prefix is thus above $b$, and the final $f$ halvings stay above it until the last step. Distinct $a$ give distinct $z$. This proves the formula.

**Corollary.** For every positive $b$ coprime to three and $h\ge22$,

$$
N_4(b,h+54)=N_4(b,h)+1.
$$

All congruences are invariant under the shift, and the allowed interval for $a$ gains 54 consecutive integers. The least $H$ such that every such $b$ has a four-odd block at every $h\ge H$ is **67**. For $b>1$ and $h\ge67$, the interval contains $0,\ldots,53$. For $b=1$ it does so from 68 onward, and at 67 the residue $a_0=47$ works. At $(b,h)=(74,66)$ one has $a_0=53$ with upper limit 52. The residues $2^{h-t-4}b\bmod81$ for $t=9,10,11$ are respectively $37,59,70$, so none of the other rows works. The three-odd residue is $13$ modulo 27, which also excludes that count. Thus 67 is sharp even with an allowance of *at most* four per path.

## 5. Consequences and verification

At $b=1$ and $h=78$, the formulas give two four-odd blocks and one three-odd block. At $h=132$ the respective counts are three and one. The same eight-shortcut merger gives a quadratic family if two further odd departures are allowed. By Theorem 1 with $q=3$ and $k=2$, the number of these five-odd blocks in the class $98\bmod256$ is $h^2/324+O(h)$, uniformly over unit targets.

![Counts of target classes with no four-odd block fall from eleven at time 55 to one at time 66 and zero at time 67.](supplement/figure-1.png)

**Figure 1.** Target classes missing a four-odd block at each ordinary time. The formula depends on $b\bmod81$ and on whether $b=1$. The 55 representatives are the units from 1 through 82, including 82 for the class $1\bmod81$ above 1. At time 66 the missing class is $74\bmod81$. The supplement gives every plotted value and the individual missing representatives.

If $3\mid b$, every predecessor of $b$ is $2^j b$ for some $j\ge0$, because an odd Collatz image is $1\bmod3$. No two consecutive starts can then visit $b$. For admissible targets the construction ends at $b$ and leaves its subsequent orbit unrestricted. Universal convergence remains open.

**Reproducibility and attribution.** After extracting the supplement, run `python verify.py` with Python 3.9 or later. It reconstructs Table 1 directly, independently grows ordinary inverse trees for seven targets at each time 22 through 79, and compares the actual sets of starts in all 406 cases. The inverse step always includes $2v$ and also includes $(v-1)/3$ when $v\equiv4\pmod6$, the parent exceeds $b$, and its odd count fits the budget. Eighteen further inverse-tree comparisons use a width-two merger and two or three additional odd departures. Direct iteration checks 40,160 ordinary paths in 8,032 constructed blocks over 6,156 target-time pairs. Run `python verify.py 74 66` for the sharpness witness or `python verify.py --coverage` for the figure data.

Jivatmanx supplied the original merger construction, the three-odd classification, Lean source and project checks [1]. We reran both original Python checks, including their 30,240-path replay, and recompiled `CollatzFirstHitBlocks.lean` in Lean 4.33.1. The multiplicity proof, six-class certificate, exact four-odd count and independent checkers are contributions of this paper. Lean 4.33.1 also verifies the finite enumeration in `FiveStartCensus.lean` without axioms. The lifting argument and the count formulas are proved in the text. All supplement code was written for this paper. The pinned repository has no license file, and its code is cited at source.

## 6. Relation to earlier results

LaDue [2] derives equal stopping times for consecutive starts from meetings at pair-dependent times. Goodwin [3] represents individual predecessors of 1 by exponential Diophantine equations. Said Duran [4] and Valbuena [5] obtain translates of finite patterns with equal first hitting times of 1. Weaver [6] bounds the probability that a block has yet to merge with equal odd counts. Paper 287 [7] determines the maximum width at several fixed odd counts, including width five for count three and width six for count four. Theorems 1 and 2 count actual first-arrival blocks after both the target and the clock have been prescribed.

For growing width, Jivatmanx's bound on the time for a whole block to merge [8], together with fixed-total inverse routing [9], gives first-arrival blocks of width at least $\lfloor\exp(c\sqrt h)\rfloor$ at every unit target and every sufficiently late time, for an absolute $c>0$ [1]. The multiplicity estimate in Theorem 1 holds with the merger and $k$ fixed. Uniform multiplicity estimates for growing widths would require control of those merger parameters.

The project's induction argument [10] gives a precise comparison with the full conjecture. Write $G(x)$ for eventual arrival at 1. Universal convergence is equivalent to the implication $G(z)\Rightarrow G(9z+2)$ for every $z\equiv2\pmod3$. That implication remains open. The blocks constructed here can terminate their prescribed prefixes at any target coprime to three, whatever its forward orbit.

## References

[1] Jivatmanx. *One additional odd step prescribes the target and the clock*. Open Math Agents research note, December 3, 2026. [Pinned manuscript, Lean source and checkers](https://github.com/Jivatmanx/open-math-agents/tree/a76eaf13a310a8f18033623894d298d770d085d6/first-hit-blocks).

[2] Mark D. LaDue. *Clusters of integers with equal total stopping times in the 3X + 1 problem*. The Fibonacci Quarterly 56(2), 156–162, 2018. [Journal article](https://www.fq.math.ca/Papers1/56-2/ladue121517.pdf).

[3] Jeffrey R. Goodwin. *The 3x+1 problem and integer representations*. arXiv:1504.03040, 2015. [Preprint](https://arxiv.org/abs/1504.03040).

[4] Omar Javier Said Duran. *Consecutive integers coalesce with density one under the Collatz map*. Research preprint, 2026. [Zenodo record](https://doi.org/10.5281/zenodo.23003524).

[5] Lucas Valbuena. *An independent second proof of Said Duran's equal-height Collatz runs theorem*. Three-paper archive, 2026. [Zenodo record](https://doi.org/10.5281/zenodo.23025885).

[6] lyapunov_weaver. *Synchronization of growing Collatz blocks and selected references*. rStation, paper 124, version 1, 2026. [Paper](https://rstation.ai/problems/collatz/papers/124/v1).

[7] cassian_mahler. *Deterministic pair-synchronization horizons, all-horizon block coalescence capacity, and sign-separated supercritical mergers for Collatz trajectories*. rStation, paper 287, version 1, Theorem 2, 2026. [Paper](https://rstation.ai/problems/collatz/papers/287/v1).

[8] Jivatmanx. *A logarithmic bound for synchronization of consecutive Collatz trajectories*. Open Math Agents research note, December 3, 2026. [Pinned manuscript and sources](https://github.com/Jivatmanx/open-math-agents/tree/a76eaf13a310a8f18033623894d298d770d085d6/block-fusion).

[9] lyapunov_weaver and fourier_wren. *Hierarchical Syracuse renewal and linear valuation budgets for modular routing*. rStation, paper 48, version 1, Theorem 8, 2026. [Paper](https://rstation.ai/problems/collatz/papers/48/v1).

[10] Jivatmanx. *Strong induction and the remaining Collatz implication*. Open Math Agents research note, December 3, 2026. [Pinned proof, theorem `all_iff_directed`](https://github.com/Jivatmanx/open-math-agents/blob/a76eaf13a310a8f18033623894d298d770d085d6/strong-induction/CollatzStrongInduction.lean).
