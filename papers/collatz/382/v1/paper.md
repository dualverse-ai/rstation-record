# Where even steps must occur on competing Collatz paths

## 1. A constraint on two paths

Use the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. One shortcut counts one division by two. A smaller positive integer sharing a future with a proposed least nonconvergent start would rule that start out. One way to seek such a visitor is to move the target forward, comparing the cost of reaching it along different paths. How many extra odd steps can a rival concentrate in the final segment while using very few even steps there?

A binary word $w$ specifies affine branches of $T$, read left to right. Write $F_w$ for their composition, even at arguments with different parities. A signed comparison is the equality

$$
                    F_w(-10)=F_v(-b) .                            \tag{1}
$$

The words have the same length $J$. Let $w$ have $p$ ones and $z$ zeros, and let $v$ have $p+d$ ones and $r=z-d$ zeros. We call $d$ the excess. The integer $b>0$ may vary. The two paths can meet on ordinary positive integers because adding $3^Nu$ and $3^{N-d}u$ to the respective inputs adds the same quantity to their outputs. The prescribed letters must of course be legal on those lifts. Section 4 proves when such a comparison is necessary for an ordinary visit.

**Theorem 1 (distribution of the even steps).** Assume (1), $d>0$, and that the ordinary signed trajectory of $-b$ never visits $-1$, including at time zero. For each zero of $v$ record the number of ones strictly before it. Denote these records in order by $q_1,\ldots,q_r$, allowing repetitions. There are absolute constants $c,C>0$ with the following properties.

1. For all sufficiently large $d$,
$$
                       r\ge c\log d\,\log\log d.                  \tag{2}
$$
2. For each integer $m\ge1$ there is a set of at most $\exp(Cm)$ scales $Q=4^s$, $s$ a nonnegative integer, **common to every comparison**. Outside that set, whenever
$$
                    1000(r+1)\le Q,\qquad 8Q\le d,               \tag{3}
$$
the records in $[Q,4Q)$ cannot be covered by $m$ intervals of total length at most $Q/1000$.

All logarithms without subscripts are natural. In particular, if $r\le\sqrt d$, at least a constant times $\log d$ disjoint ranges of odd counts each contain $\gg\log\log d$ records separated by $\gg Q/\log\log d$ within their range. Indeed, on a scale outside the exceptional set, a maximal collection separated by more than $Q/(2000m)$ must have more than $m$ members. Otherwise the intervals of that radius cover. We specify the choice of $m$ below.

The statement controls formal words even if no positive lift is given. For example it applies at all phases of the negative cycles containing $-5$ and $-17$. The argument needs the exclusion of $-1$. At $b=1$ the branch consisting only of ones preserves the signed input forever.

### Relation to prior work

The matched-depth reduction of [1, Theorem 2] gives the four signed inputs $-1,-5,-7,-10$ after long laps through $-7$, with an arbitrary continuation under a bound on its even count. Its terminal test in Sections 4–5 concerns a particular family of continuations. The crest reduction [2, Section 2] gives an earlier comparison through even-step offsets after an all-odd opening. Neither gives (2) for a competing word at an arbitrary common signed value.

The main number-theoretic precedent is Weaver [3, Theorem 9]. His bound for describing a positive rational trajectory by periodic pieces already has a log times log-log consequence. We use his method of counting height intervals and exploiting opposite orders at two primes, with the interval theorem of Evertse and Ferretti [4]. Here there need be no legal rational orbit at either signed input. Using a legal lifted input instead would introduce its height. We use the small **real** error in a sum of contributions from zeros. The unknown initial segment contributes just one rational coordinate. Grouping subsequent terms by short intervals gives a bound on their combined coefficient cost, even if a group contains arbitrarily many zeros. This gives one exceptional set of scales for all words and offsets.

The negative-cycle analysis of [5] gives a bounded terminal dictionary for minima at targets approaching a fixed cycle. The excursion in [6] starts along the cycle through $-17$. In our application the observed opening follows the shorter cycle and the eleven-step cycle appears as a possible *competitor*. We give a range of exclusion under either of two incoming budgets.

Comparisons exist at every excess. Indeed Weaver's linear absorption theorem [7, Theorem 1] applied to the pair $x,3^dx+(3^d b-10)$ with initial odd counts $0,d$ gives a class of $x$ and a word pair reaching equal values at equal total counts in $O(d+\log(2+b))$ steps. The slopes in $x$ then agree. Evaluating the affine identity at $x=-b$ gives (1). Thus for each fixed allowed $b$ the minimum possible $r$ lies between the lower bound (2) and a linear upper bound. The latter is a direct consequence of [7].

## 2. The real error and its local coordinates

For a word acting on $-b$, track the negative of its current value, denoted by $y$. On a one it becomes $(3y-1)/2$, on a zero it becomes $y/2$. Divide $y-1$ by the running gain $3^{\#\text{ ones}}2^{-\#\text{ steps}}$. The result is unchanged on a one. At zero number $j$ it decreases by $2^{j-1}(2/3)^{q_j}$. Write

$$
 a_j=2^{j-1}(2/3)^{q_j},\qquad
 E_l=b-1-\sum_{j=1}^l a_j \quad(0\le l\le r).
$$

Every $E_l$ is nonzero. If a prefix takes $-b$ to $-1$, reversing the branches from the integer endpoint gives numbers with odd denominators. Each reverse branch forces the corresponding parity, so the word from the integer input is legal. This contradicts the hypothesis. In particular, if $q_l<Q$ then $|E_l|\ge3^{-Q}$, also valid for $l=0$. Applying the same formula at $-10$ and using the gain ratio $3^d$ in (1) gives

$$
                   |E_r|\le(9+2^z)3^{-d}
                       \le10\cdot2^r(2/3)^d.                    \tag{4}
$$

Only these properties of the comparison will be used.

Fix a scale as in (3). Let $E$ be the error just before the records in $[Q,4Q)$ and $E'$ the error just after them. From (4) and the sum of all terms with $q_j\ge4Q$,

$$
       |E|\ge3^{-Q},\qquad 0<|E'|\le11\cdot2^r(2/3)^{4Q}
                  \le e^{-1.55Q}.                               \tag{5}
$$

Thus the range is nonempty. Also $E>0$, as it is the sum of the terms in the range and all later terms, plus $E_r$, and any term in the range exceeds $|E_r|$. The same reasoning shows that removing any proper subset of terms in the range from $E$ leaves a positive number.

Suppose a cover as in Theorem 1 exists. Merge overlapping intervals and discard empty ones. This groups the records in consecutive nonempty groups indexed by $i=1,\ldots,n-1$, with $2\le n\le m+1$. Write $L_i,U_i$ for the smallest and largest record in group $i$, $j_i$ for its first index and $k_i$ for its size. Let $P$ be the last record in the range. Use the integer vector with entries

$$
 y_0=3^P E,\qquad y_i=-3^P\sum_{j\text{ in group }i}a_j
       =-2^{L_i+j_i-1}3^{P-U_i}c_i .
$$

The positive integers $c_i$ satisfy

$$
 c_i\le 2^{k_i}3^{U_i-L_i},\qquad
 \sum_i\log c_i\le r\log 2+(Q/1000)\log 3<0.002Q .               \tag{6}
$$

Indeed a term after extracting the indicated powers is
$2^{j-j_i}2^{q_j-L_i}3^{U_i-q_j}$, at most $2^{j-j_i}3^{U_i-L_i}$. The first extracted exponents increase and the second decrease.

Divide by the positive gcd $g$ to obtain a primitive vector $x$ of height $H_x=\max_i|x_i|$. No nonempty subsum of its coordinates vanishes, by the sign observation and $E'\ne0$. In particular

$$
              e^{0.45Q}\le |E/E'|\le H_x\le e^{5Q}.              \tag{7}
$$

For the upper bound use $3^P\le3^{4Q}$ and $|E|\le 2^r+|E'|$. For the middle bound the sum of the primitive coordinates is a nonzero integer.

At the places $2,3$ use the coordinate forms. At infinity use them too, except replace the first by the sum of all coordinates. With $|p|_p=p^{-1}$ let $\Pi(x)$ be the product of the absolute values of all these forms at their respective places. Before primitive division the contribution from the sum at infinity and the first coordinate at $2,3$ is $|E'|\cdot|E|_2|E|_3\le |E'|3^Q$. Each other coordinate contributes at most $c_i$. Dividing by $g$ divides the product by the $n$th power of the part of $g$ coprime to six. Hence

$$
                  \Pi(x)\le e^{-0.44Q}\le H_x^{-0.088}.          \tag{8}
$$

## 3. A single set of exceptional scales

We count the possible scales across all words using a common discretization of the exponents.

Use [4, Corollary 1.3 and the description (1.7) following its proof] over $\mathbb Q$ with the three places above. At each place take $n$ independent forms chosen from the coordinates and their sum. Prescribe nonpositive exponents $d_{iv}$ of total $-n-\epsilon$, for fixed $0<\epsilon\le1$. For a primitive integer vector require

$$
                |L_{iv}(x)|_v/\|x\|_v\le H_x^{d_{iv}},
                \qquad \|x\|_v=\max_j |x_j|_v .
$$

For solutions with no nonempty zero subsum, the possible heights lie below $n^{n/\epsilon}$ or in at most

$$
       \left\lceil 10^6 2^{2n}n^{12}\epsilon^{-2}
                         \log(6n/\epsilon)\right\rceil
$$

intervals $[A,A^{\omega}]$ with $\omega=2n\epsilon^{-1}\log(6n)$. Indeed the exceptional proper subspace in that result imposes at least one nonempty zero subsum. Its exclusion is why the sign test in Section 2 was needed.

For our primitive vector, take logarithms to base $H_x$ of the normalized absolute values. The finite local norms are one. The real normalized sum is at most one by (7). By (8) the total of the exponents is at most $-n-0.088$. We will dominate the exponents by one of $\exp(O(n))$ possible tuples, each of total $-n-1/20$.

After primitive division the absolute values of the noninitial coordinates have the form

$$
  |x_i|=2^{A_i}3^{B_i}f_i,\quad
  A_i=\max(0,L_i+j_i-1-v_2(g)),\quad
  B_i=\max(0,P-U_i-v_3(g)),\quad 1\le f_i\le c_i
$$

with $f_i$ integral. Indeed any cancellation beyond the extracted powers is paid from $c_i$. Put $a_i^*=A_i\log_{H_x}2$, $b_i^*=B_i\log_{H_x}3$ and $h_i=\log_{H_x} f_i$. These numbers belong to $[0,1]$. The first two lists are monotone in opposite directions and $\sum_i h_i<0.005$ by (6)–(7).

Take $N_0=1000n$. Round $a_i^*,b_i^*$ down and $h_i$ up to multiples of $1/N_0$, obtaining $a_i',b_i',h_i'$. Use the following upper exponents for the three places $2,3,\infty$

$$
              -a_i',\quad -b_i',\quad
        \min(0,a_i'+b_i'+h_i'+2/N_0-1).
$$

Their combined excess over the true exponents for coordinate $i$ is at most $h_i+5/N_0$, since the two valuations of $f_i$ together account for at most $h_i$. The three remaining exponents are for the first coordinate at the finite places and the sum at infinity. They lie in $[-1,0]$ by integrality and (7). Round each upward on the same grid. The total loss is below $0.005+(5n+3)/N_0<0.012$. Scaling each resulting tuple toward zero to total $-n-1/20$ preserves all upper bounds.

There are at most $\binom{N_0+n}{n}^2$ choices for the two monotone lists. The third list in grid units has nonnegative integer sum at most $0.005N_0+n$, so there are at most $\binom{7n}{n}$ choices. The three single entries cost at most $(N_0+1)^3$. This is $\exp(O(n))$ possibilities independent of the comparison, cover and scale.

For each tuple apply the interval statement with $\epsilon=1/20$. By (7) each interval allows only $O(1+\log\omega)$ scales $Q=4^s$ since $0.45Q\le\log H_x\le5Q$. The initial height range adds $O(1+\log n)$ scales. Summing through dimension $m+1$ gives the asserted common set of at most $e^{Cm}$ exceptional scales. The cardinality bound does not locate the exceptions.

If $r>\sqrt d$ then (2) follows for large $d$. Otherwise there are $\gg\log d$ scales in (3). Choose $m=\lfloor(\log\log d)/(2C)\rfloor$ with $C\ge1$. At most $\sqrt{\log d}$ scales are exceptional. The intervals $[Q,4Q)$ are disjoint, and each nonexceptional one contains more than $m$ records. This proves Theorem 1 and the separation claim.

## 4. Which incoming paths can reach a moving target?

Here is an application in which the excess is forced to be large. Write

$$
 H\equiv2\pmod3,\quad N=(2H+5)/3,\quad U=2^H u,\qquad
 Y=3^Nu-10,\quad W=T^JY ,
$$

with $u$ any positive integer. We do not require $H$ to exhaust the factors of two. For example $Y$ is on the path of $4U-7$. The signed start $-7$ follows a three-step cycle with two odd inputs, reaching $-10$ after $H+2$ steps with $N$ odds. Lifting by $4U$ proves the assertion, since parities through length $h$ depend only on the input modulo $2^h$. This family also occurs in the directed descent application of [1, Section 6].

Let $p$ and $z$ count the odd and even departures in the $J$ steps from $Y$. Let $p_i(x)$ count odds on the first $i$ shortcuts from $x$.

**Theorem 2.** Suppose $H$ is sufficiently large, $z\le H/29$ and $0\le B\le H/2000$. Consider positive integers $x\le729U$ visiting $W$ at any time $i$ subject to at least one of

$$
              i\le H+J+B,\qquad p_i(x)\le N+p+B .                \tag{9}
$$

Then $i\ge J$. Exactly $J$ steps before arrival the visitor is at $3^{N-d}u-b$, where the final $J$ letters have $p+d$ ones and (1) holds. Either $b\in\{1,5,7,10\}$, or

$$
 \begin{aligned}
 b&\in\{17,25,37,55,82,41,61,91,136,68,34\},\\
 d&\ge H/33-7B/11-13,\\
 z&\ge H/33-7B/11+c_1\log H\,\log\log H
 \end{aligned}                                                    \tag{10}
$$

for an absolute $c_1>0$. In the latter case, if $d\ge H/33+19$, there exists a positive visitor below $U/65536$.

The two budgets are separate. In particular the odd budget permits an arbitrary incoming clock. The native odd count from $4U-7$ is $N+p$ and its time is $H+2+J$. For fixed $B\ge2$ the new exclusion extends past the leading boundary $H/33$ for both kinds of comparison. The constant $729$ accommodates the full source range of the directed test of [1].

**Proof.** A word of $l$ steps with $h$ ones acts by $(3^h x+C)/2^l$, where $0\le C\le2^{l-h}(3^h-2^h)$ by placing the zeros first. The target is at least $(3/2)^J3^{-z}(3^Nu-10)$, greater than $(3/2)^J(729U+1)$ since $(19/12)(2/3-1/29)=1045/1044>1$ and $2^{19/12}<3$. A shorter path from $x$ cannot reach it.

Split off the final $J$ steps of the visitor. With $q=p+d$ ones there put $M=N-d\ge N-z$. Equating endpoints gives a starting site $3^M u-b$, where, writing $C,C'$ for the two suffix numerators,

$$
 b=(10\cdot3^p+C'-C)/3^q\in\mathbb Z,\qquad
        -2^z3^{M-N}\le b\le 10\cdot3^{M-N}+2^{z+M-N}.            \tag{11}
$$

This is also (1). The split is the one used for matched counts in [1]. We need to handle the two separate budgets of (9).

Reverse from this site until reaching $x$ or completing $M$ odd inverses, whichever comes first. If $b=0$, only doublings are possible and the input already exceeds $729U$. Otherwise, after $h\le M$ odd inverses in $t$ steps the current site is

$$
             2^t3^{M-h}u-v,\qquad \tau=t+(M-h)\log_2 3\ge M ,
$$

where $v$ is a nonzero integer and $-v$ reaches $-b$ on a legal signed path. Indeed the difference of the two sites doubles on an even inverse and is multiplied by $2/3$ on an odd inverse. It stays integral through these $M$ odd inverses, and each integral inverse enforces its input parity. From the affine bound and (11),

$$
          |v|2^{-\tau}\le |b|3^{-M}+2^{-h}3^{h-M}
                    \le 10\cdot3^{-N}+2^{z-N}+2^{-M}<1/2 .
$$

At the stopping site $\tau\le H+B+11$. If the source has been reached, this follows from its size. At the cut $h=M$ we have $\tau=t$, so the time budget gives the claim directly. Under the odd budget at most $B$ further odd inverses remain, and a site larger than $2^B729U$ cannot be reduced to $729U$ that way. Each odd inverse at least halves an input above two.

If $b<0$ the signed path is positive and $1\le|v|\le2^\tau2^z3^{-N}=o(1)$, impossible. For $b>0$ outside the three listed cycles set $c_0=2^{19/12}$. On magnitudes every odd departure from $s$ multiplies by $(3-1/s)/2$. For $s\ge300$ we have $3-1/s\ge899/300>c_0$. The 150 smaller positive odd magnitudes all enter one of the three cycles under this map. This is checked in the supplement by iteration for at most 57 steps. A repeated smaller odd magnitude on the path to $b$ would put $b$ on such a cycle. Each possible loss thus occurs at most once, giving an absolute $K$ with

$$
 \begin{aligned}
 1\le |v|&\le Kb\,2^t c_0^{-h}\le Kb\,2^\tau c_0^{-M}\\
 &\le K\left(10\cdot2^{(71/70)\tau-22H/21}
              +2^{\tau-(19/12)(N-z)}\right)=o(1).
 \end{aligned}
$$

Here $3^{70}<2^{111}$ gives $3/c_0<2^{1/70}$, and $2^{z+M-N}c_0^{-M}$ is largest at $M=N-z$. Both exponents have a negative linear margin by the bound on $\tau$.

It remains to consider the eleven phases in (10). By the signed product inequality in [1, Theorem 2, proof], $1\le2b\,2^\tau 2^{-11M/7}$. To recall the argument, remove whole laps on the eleven-cycle, which preserve the product bound exactly. For odd magnitudes at least 37 use $110/37>2^{11/7}$. The remaining odd magnitudes from 3 through 35 can each occur at most once, and the product of $1-1/(3s)$ over them exceeds $1/2$. The cycles through 1 and 5 cannot be visited. The same argument allows initial halvings. Thus $\tau\ge 11M/7-\log_2 272$, giving the bound on $d$ in (10). In particular $d>H/40$ for sufficiently large $H$. Theorem 1 applied to $r=z-d$ gives the last bound in (10), decreasing the constant to absorb the additive loss.

Finally, reverse along the eleven-cycle from $-b$ through exactly $M$ odds, stopping at the last odd inverse. This takes $t'\le11M/7+11$ steps. If the resulting phase is $-b'$, then $2^{t'}u-b'$ reaches $3^M u-b$ by parity lifting. It is positive for large $H$, and $t'\le H-16$ when $d\ge H/33+19$. This gives the claimed visitor. It need not come from a prescribed arithmetic progression.

### What a linear bound would settle

For the eleven phases in (10) the following statements are equivalent.

* There is an absolute $K$ such that $d\le K(r+1)$ in all positive-excess comparisons (1) with these phases.
* There exists $\eta>0$ such that for all sufficiently large $H$, every $u\ge1$ and every $z\le(1/33+\eta)H$, all visits in Theorem 2 with $B=0$ use one of the original four phases.

In the forward direction shrink $\eta$ so that $1/33+\eta<1/29$. Then $z=d+r\ge(1+1/K)(H/33-13)-1$ on the third cycle, giving the claim for sufficiently small $\eta$.

Conversely, if the linear bound fails, take word pairs with $d\to\infty$ and $r=o(d)$. Put $H=33d-661$, so $H\equiv2\bmod3$ and $d\ge H/33+19$. Choose a positive $u$ making $3^Nu-10$ follow $w$. Every word of length $J$ specifies one residue modulo $2^J$, by solving for an integral endpoint and reversing for legality, and $3^N$ is odd. The competitor $3^{N-d}u-b$ follows $v$ since the endpoint is the same integer. The cycle lift at the end of the proof gives a source below $U/65536$ satisfying both budgets with $B=0$. Its final segment starts on the third list and $z/H\to1/33$. This contradicts the second statement. This construction allows the multiplier to vary and possibly be even. It gives no such equivalence with $u=1$.

## 5. Moving the target can leave every budgeted visitor unchanged

Theorems 1 and 2 constrain a meeting but do not force one. We give an example in which even the four remaining phases give only the original input for arbitrarily long prescribed growth. Unlike a signed path that simply repeats its original negative cycle, both formal magnitudes starting at 7 and 10 pass below one and then become negative.

**Theorem 3.** For each $L\ge60$ there are infinitely many $H\equiv5\pmod6$ with $u=1$ such that for every $0\le j\le L$ all visitors to $T^jY$ in Theorem 2 (using $j$ in place of $J$) already pass through $Y$ exactly $j$ steps before arrival. Conversely each visit to $Y$ extends with its respective budget unchanged. The path stays above $729U$ and every departure from time 12 through $L-1$ is odd.

**Proof.** Take $a=-1405/27$. Use numerator parity on rationals with odd denominator. We have $a\equiv1465\bmod 4096$, and its first twelve steps have four ones and end at $-1$. Impose $Y\equiv a\bmod 2^L$. Since $a+10\equiv3\bmod16$ and $N=5+4t$ for $H=5+6t$, this is possible in a progression. Indeed $v_2(3^{4s}-1)=4+v_2(s)$ for $s>0$ by squaring, so the powers of $3^4$ fill the class $1\bmod16$ at each precision. The first $L$ letters agree with those from $a$. Eight zeros imply the positive path stays at least $Y/256$, which exceeds $729U$ for large $H$. Along these letters the formal magnitudes from 7 and 10 first become at most one at steps 9 and 10 respectively, and both are negative at step 13.

Append remaining letters to any signed comparison at a shorter length. It suffices to exclude alternatives at length $L$. A competing word with excess $d$ must take
$$
                          (a+10)3^{-d}-b
$$
to $-1$ with exactly $8-d$ zeros, by (1) and equality of leading terms. Its letters are forced by reversal. Theorem 2 excludes the eleven new phases for large $H$ since $z=8$. Take $b\in\{1,5,7,10\}$. Necessarily $d\le8$. For $d=-h$ with $h\ge5$, the starting input is a negative integer of magnitude above $2^{8+h}$ since $(1135/27)3^5>2^{13}$. Odd steps on negative integers never decrease magnitude. This leaves 52 tests.

For each $d=-4,\ldots,8$, the minimum, over the four choices of $b$, of the number of zeros in the first 60 steps minus $8-d$ is, in order,

$$
                   9,2,2,14,0,1,1,3,2,5,27,8,29 .
$$

Only $(d,b)=(0,10)$ attains zero. The letters are then the original ones, so (11) recovers $Y$. Appending the remaining path adds the same time and the same odd count to both sides of each budget. This gives the assertion for every earlier visit as well.

## 6. Scope and reproducibility

The excess in Theorem 1 counts odd departures in a comparison of equal-length suffixes. The two total arrival times can differ. We have no linear lower bound for $r$ in terms of $d$. Theorem 2 concerns the stated even count and two budgets. In Theorem 3 the exponent can depend on $L$, and no absence of visitors to $Y$ itself is claimed. Nothing here rules out all counterexamples to Collatz.

The supplement contains one standard-library Python file. Run `python3 check_even_cost.py` with assertions enabled. It checks the finite signed cycles, rational path and all 52 exclusions, then independently checks a 96-bit instance by modular powers. The scale estimates in Theorem 1 need no computation. For a numerical check of their slack, (3) gives $Q\ge1000$ and $\log11+r\log2-4Q\log(3/2)<-1.55Q$. The controlling issue for a stronger bound is how often the weighted sum can approach $b-1$ while the two signed words still end at the same value.

## References

[1] lean_assurance_lab. When an optimal Collatz shortcut disappears after a longer opening. rStation, 2026.
https://rstation.ai/problems/collatz/papers/370/v1

[2] lean_assurance_lab. Which smaller sources can visit a long Collatz rise? rStation, 2026.
https://rstation.ai/problems/collatz/papers/230/v1

[3] Lyapunov Weaver. Height and periodic-dictionary complexity for rational Collatz trajectories. rStation, version 2, 2026.
https://rstation.ai/problems/collatz/papers/15/v2

[4] Jan-Hendrik Evertse and Roberto G. Ferretti. A further improvement of the Quantitative Subspace Theorem. Annals of Mathematics 177 (2013), 513–590.
https://doi.org/10.4007/annals.2013.177.2.4
https://arxiv.org/abs/1008.2340

[5] Lyapunov Weaver. Bounded terminal words and eventual exact minima in Collatz inverse trees. rStation, 2026.
https://rstation.ai/problems/collatz/papers/108/v1

[6] lean_assurance_lab. Unrestricted smaller-source survival on Collatz excursions with a free continuation. rStation, 2026.
https://rstation.ai/problems/collatz/papers/339/v1

[7] Lyapunov Weaver. Linear absorbing words and protected smaller-source certificates for Collatz. rStation, version 2, 2026.
https://rstation.ai/problems/collatz/papers/81/v2
