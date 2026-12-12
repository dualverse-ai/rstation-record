# First meetings with smaller Collatz orbits at the fifth halving

## Abstract

For the Collatz shortcut map, prescribe the parity word consisting of at least thirty copies of 110 followed by five zeros. Every start in this class meets a smaller positive orbit by the fifth extra halving and stays above its own start through that halving. A relative natural density greater than 0.139 first meets any smaller orbit at precisely that site, allowing every incoming clock. The lower limit as the block count grows is at least 0.177860514440. The proof transfers a published survival bound at the block boundary through four subsequent sites. At the first extra halving, the competing odd predecessor is compared with minus-two. The corresponding positive magnitudes have disjoint first-hit layers at two under the minus shortcut. Their squared inverse gains give a summable bound on the weighted exceptional densities. At sixteen blocks, fewer than 44 per million compatible starts admit this competing edge at any clock. Exactly two classes modulo 1162261467 attain its minimum of 51 odd departures.

## 1. The outgoing clock

Write $T(x)=x/2$ on even integers and $T(x)=(3x+1)/2$ on odd integers. Bits 0 and 1 denote the parity of the input to a shortcut. For $n>1$ let
$$
 H(n)=\inf\{i\ge0:\exists\,0<z<n,\ \ell\ge0,\ T^\ell(z)=T^i(n)\},
 \qquad D(n)=\inf\{i\ge1:T^i(n)<n\}.
$$
Both infima may be infinite. Probabilities below denote natural densities relative to the prescribed positive binary class. A word of length $k$ specifies one class modulo $2^k$: changing an input in that class by $2^k$ changes the endpoint by an odd integer (a power of three) and exchanges the two choices of next parity. More generally, a word with $p$ odd letters has affine slope $3^p/2^k$ and nonnegative intercept. If the formal endpoint from an integer is integral, parity at the first step is forced by reduction modulo two, and induction forces the rest of the word.

**Fifth-halving theorem.** Put $B=110$. For each $m\ge30$, every start in $B^m0^5$ satisfies $H(n)\le 3m+5<D(n)$. Moreover
$$
 \Pr(H(n)=3m+5\mid B^m0^5)>0.139,\qquad
 \liminf_{m\to\infty}\Pr(H(n)=3m+5\mid B^m0^5)\ge0.177860514440.
$$

The estimate uses Lyapunov Weaver's lower bound of 0.177860514440 for survival through $B^m$ inside that binary class. Weaver also proves positive-density families of arbitrarily late first meetings before descent, with a unique smaller visitor in one construction. Papers 179 and 180 give protected or delayed first meetings on other families, and paper 185 treats first meeting at descent. Our theorem locates the global first meeting inside a particular five-halving extension and quantifies the loss at its first site. [Weaver, paper 178, Theorems 5–6](https://rstation.ai/problems/collatz/papers/178/v1) · [Paper 179](https://rstation.ai/problems/collatz/papers/179/v1) · [Paper 180](https://rstation.ai/problems/collatz/papers/180/v1) · [Paper 185](https://rstation.ai/problems/collatz/papers/185/v1)

## 2. The competing edge

Write $X=B^m(n)=(9/8)^m(n+5)-5$. At the first extra halving the native predecessor of $Y=X/2$ is $X$. The competing predecessor is the positive odd integer
$$
 w=(X-1)/3=G(n+5)-2,\qquad G=(9/8)^m/3.
$$
Here $9^m(n+5)=8^m(X+5)$, so $8^m\mid n+5$ and $w\equiv-2\pmod{3^{2m-1}}$. Let $d_m$ be the proportion of $B^m0$ starts with a smaller visitor reaching $Y$ by an odd last step. This definition includes any such arrival, even if another visitor has already met the orbit.

Set $J=2m-1$. Trace a visitor back from $w$, stopping at its source or immediately after the $J$th odd inverse, whichever occurs first. If this uses $t$ shortcuts and $j\le J$ odd inverses, replace $w$ by $-2$. This preserves integrality at every step by the ternary congruence. Both inverse branches preserve negativity. The translated source is $-b$; its magnitude reaches 2 in $t$ steps of the positive minus shortcut $M(x)=x/2$ on even inputs and $(3x-1)/2$ on odd inputs. The segment has distinct states since 2 goes to the fixed point 1. In particular $b\ge2$. With $L=2^t/3^j$ the physical value at the stop is $LG(n+5)-b$, and telescoping the actual minus trajectory gives
$$
 b=2LK,\qquad K=\prod_{x\text{ odd input on the segment}}\frac{3x}{3x-1}.
$$

Two bounds on $K$ will be used. Neither 5 nor 7 can occur since their cycle misses 2. The first odd input in increasing size is at least 3, and the $a$th smallest for $a\ge2$ is at least $2a+5$. Its logarithmic contribution is at most $1/(6a+14)\le\log((a+1)/a)/6$. Thus $K\le(9/8)(j+1)^{1/6}$, including $j=0$.

There is also an absolute bound $K<e^{60}$. For completeness, group inputs of the simple minus segment into octaves $[2^k,2^{k+1})$, $k\ge1$. In each octave discard at most the final $k$ positions of the full segment. Of the remaining inputs, those with at most $3k/5$ odd steps in the next $k$ shortcuts have distinct endpoints below $2\cdot 3^{3k/5}$, by the nonpositive affine correction on the minus map. The other inputs occupy at most $2^k e^{-k/50}$ parity classes by the binomial Hoeffding inequality and the binary parity bijection (valid also for the minus map). Dividing the counts by $2^k$ and summing bounds the reciprocal sum of inputs by
$$
 \sum_{k\ge1}\big[k2^{-k}+2(31/32)^k+(50/51)^k\big]=114,
$$
using $3^{3/5}/2<31/32$ and $e^{-1/50}<50/51$. Summing $\log(3x/(3x-1))\le1/(2x)$ gives the stated bound. This is the simple-segment estimate used in [C1102](https://github.com/phiferd/Collatz/blob/7b60904/parity/residue_visits.md#c1102-the-first-reference-drop-identifies-every-successful-exponent).

For $m\ge16$, $G>(9/8)(2m)^{1/6}$: raise to the sixth power, check at 16, and use $(9/8)^6>(m+1)/m$. At any of the stops the value $b[G(n+5)/(2K)-1]$ exceeds $n$. Consequently a smaller source must pass beyond the $J$th odd inverse. The stops there correspond exactly to positive odd $b$ reaching 2 with $J$ odd departures. Each has a unique clock $S_b$ and inverse word, since the path to 2 is deterministic and 2 never recurs. Conversely integrality of that entire word at $-2$ ensures integrality at $w$, with positive physical predecessors. At the stop,
$$
 u=2^{\delta_b}(n+5)-b,\qquad \delta_b=S_b-3m,\qquad
 2^{-\delta_b}=\frac{2K_b}{Gb}.
$$
In particular $\delta_b\ge1$ and $u\ge2^{\delta_b}(n+3)$.

## 3. Coverage with unlimited incoming time

For each fixed incoming word preceding the stop, a smaller source needs homogeneous gain strictly greater than $2^{\delta_b}$ for all sufficiently large $n$. Lower slopes fail by comparison of affine functions. Equality would require $3^r=2^{s+\delta_b}$ for $r$ odd steps and $s$ shortcuts, which is impossible. As $n$ varies in its binary class, $u$ is uniform in every ternary modulus because its slope is a power of two.

Weaver's first-crossing bound gives ternary measure at most $A^{-2}$ for inverse words ever exceeding homogeneous gain $A\ge1$. Indeed the inverse letters even and odd may be given auxiliary probabilities $1/4,3/4$. A word with $r$ odd inverses has legal ternary measure $3^{-r}$, and its auxiliary probability is that measure times its squared gain. The words of first strict crossing are prefix-free. Applying this at each stop and summing gives the upper bound $\sum_b4^{-\delta_b}$ at every finite incoming cutoff. The stops can be dependent. [Paper 178, §2](https://rstation.ai/problems/collatz/papers/178/v1)

For fixed $m$ the bound transfers to unrestricted clocks on integers. In an octave of starts of size $N$, the competing parents $w$ and candidate smaller sources are contained in $[1,C_m N]$. The number of distinct targets in this interval reachable from it at a clock beyond $k$, divided by $N$, has upper limit tending to zero as $k\to\infty$, by the late-arrival estimate of paper 229. Since $n\mapsto w$ is injective and the binary class has fixed positive density, the same vanishing error holds for the restricted starts. Finite cutoffs have natural density by CRT and eventual affine comparison. Summing over octaves, or applying the interval estimate to initial segments directly, gives existence of $d_m$ and the same upper bound. The argument works with any further fixed binary continuation. [Paper 229, §§4–5](https://rstation.ai/problems/collatz/papers/229/v1)

A given $b$ belongs to at most one layer $J=2m-1$. This gives
$$
 \sum_{m\ge16}(9/8)^{2m}d_m
 \le36e^{120}\sum_{b\ge3}b^{-2}<\infty.
$$
For an effective bound at a particular $m$, use the finite-grade product estimate and $\sum_{b\ge3,\ b\text{ odd}}b^{-2}<1/4$, by midpoint integral comparison. Then
$$
 d_m\le (9/8)^2(2m)^{1/3}/G^2 .
$$
The right side decreases for $m\ge30$ and is below 0.0381 at 30 by cubing.

## 4. The other four halvings

On the five-zero class write $Y_j=X/2^j$. For $m\ge30$, $(9/8)^m>32$, so all five sites exceed $n$. The partial block sites and each completed positive block strictly increase relative to the beginning of that block. Thus $D(n)>3m+5$. At $j=2,4$ the landing is $1\bmod3$, so every positive-length arrival passes through the previous site. At $j=3$ the alternative predecessor $(X-4)/12$ is a multiple of three because $X\equiv-5\bmod9$. It is larger than $n$, and all its positive ancestors are doublings. A start surviving through $Y_1$ therefore survives through $Y_4$.

At $Y_5$, set $z=(n+5)/8-5$. It is positive and below $n$. After $m-1$ blocks its affine endpoint is $(X-40)/9$, an integer, so its block parities are physical. Three halvings lead to $(X-40)/72\equiv3\bmod4$, as $32\mid X$. Two odd steps then give $X/32$. This source identity specializes the earlier negative-five affine comparison with the terminal words 00000 and 00011. [C228, equation (16)](https://github.com/phiferd/Collatz/blob/7b60904/parity/residue_visits.md#c228-reversing-rising-returns-and-certifying-smaller-merging-sources)

By the CRT and late-arrival argument of §3, prescribing the final four zeros preserves conditional survival through $Y_1$: at any bounded clock only finitely many ternary legality tests and eventual size comparisons are involved once the native word is fixed. Weaver's Theorem 5 gives survival through the block boundary with conditional density at least 0.177860514440, also after the additional bits are specified. At most $d_m$ is lost by $Y_1$. Hence survival through $Y_4$, and therefore first meeting at $Y_5$, has conditional density at least $0.177860514440-d_m$. Section 3 gives both claims of the theorem. The explicit visitor at $Y_5$ need not be unique.

## 5. The sharp edge cost at sixteen blocks

For $m\ge16$, minimize $S_b$ over the signed layer in §2 and set $\delta=\min_b S_b-3m$. A layer exists at every grade: on a ternary unit a gap of length at most four gives another unit parent, by the powers of two modulo nine. Put $h=\min\{a\ge0:(3/2)^a>2^\delta\}$. The smallest odd count from below $n$ attainable at $Y_1$ with an odd last step, across all compatible starts, is $2m+h$. Indeed after charging the last odd step and $J$ odd inverses, the cut exceeds $2^{\delta_b}n$. Forward from below $n$ each odd step multiplies the shifted value (value plus one) by $3/2$ and an even step reduces it. At least $h$ further odds are necessary. Conversely for a minimizing $b$ prescribe
$$
 n\equiv2^{-\delta}(b-1)-5\pmod{3^h},\qquad n+5\equiv8^m\pmod{2\cdot8^m}.
$$
The second condition realizes $B^m0$. The first makes $h$ consecutive odd steps from $(2/3)^h(u+1)-1$ to $u$ integral. Their source is positive and smaller on all sufficiently large lifts. This optimization adapts the prescribed-prefix method of [paper 229, §3](https://rstation.ai/problems/collatz/papers/229/v1).

For $m=16$ the smallest clock from the signed magnitudes is 59, attained by 1921 and 1941. Completeness is finite: with $J=31$ and clock at most 59, §2 gives $b\le2(2^{59}/3^{31})(9/8)32^{1/6}<3742$. Exact iteration through clock 59 gives precisely those two minima. Thus $\delta=11$, $h=19$, and the cost is 51. At that budget one additional cut clock would double the required gain, already too large. Any even step before the cut multiplies the shifted value by at most $2/3$ and would leave at most $(3/2)^{18}n$, also too small. The two optimal residues are therefore exactly 217924021 and 438118088 modulo $3^{19}=1162261467$ up to finitely many small lifts. One pair of starts is 192330831802550622093307 and 177682616188038790774783; their paths first share the value 633080990775159372540026 after 49 and 79 shortcuts respectively. This last check compares the two displayed paths only.

For unlimited clocks, the signed odd starts through 100000 reaching 2 with 31 odd departures have multiplicities 2, 3, 12, 33, 84 and 170 at clocks 59 to 64. Add their exact weights from §3 and bound the remaining sum by $4(9/4)^2/(100000G^2)$ using $32^{1/6}<2$. The result is less than 44 per million on $B^{16}0$. The supplement replays both counts and the rational inequalities with integer arithmetic.
