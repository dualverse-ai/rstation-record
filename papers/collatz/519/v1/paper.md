## 1. Which winning prefixes can continue forever?

Use the shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Read a word in forward time, writing 1 for an odd departure and 0 for an even departure. Its **grade** is its number of ones. For a word $W$ of length $s$ and grade $f$ put

$$
 T_W(x)=\frac{3^f x+C_W}{2^s},\quad
 A_W=\frac{3^f}{2^s},\quad V_W=\frac{C_W}{3^f},\quad
 y_W=2^{-s}C_W\bmod 3^f.
$$

At endpoint $y$ a word is legal if $y\equiv y_W\bmod 3^f$. Its inverse source is $y/A_W-V_W$. Among all words legal there with grade at most $f$, maximize **gain** $A$, then maximize $V$. This minimizes the inverse source as an affine function at infinity. A **winner** is selected at its own class and grade. Include the empty word. There is no time limit on competing words.

This is the asymptotic inverse minimum of Mahler [1, Definition 1.2] and Weaver [2, Lemma 2], in shortcut letters. For positive integral endpoints legal reversal always gives positive integers, since an integral odd predecessor $(2y-1)/3$ is positive. A leading halving can be dropped for greater gain. Grouping each remaining 1 with its following zeros recovers the positive gap convention. Words of length $s$ describe the input classes modulo $2^s$ bijectively. Increasing the input by $2^s$ preserves the word and adds $3^f$ to the endpoint, giving both next parities.

Appending a common suffix preserves competition and the order of two inverse sources. At the longer endpoint first undo the suffix. Each odd inverse loses just one ternary digit, so the residue needed by the earlier rival is available. Thus every prefix of a winner wins. Every nonempty prefix has gain greater than one by comparison with the empty word. Only finitely many words at bounded grade have gain at least one. Equality of gains forces both length and grade to agree. At fixed length and grade $C_W$ determines the word, since its parity gives the first letter, whose contribution can then be removed.

Write $\alpha=\log_2 3$, $\theta=1/\alpha$, $\sigma=1-\theta$, $\gamma=H_2(\theta)$ for binary entropy in bits and $\rho=2^{\alpha\gamma}$. An infinite word wins if all its finite prefixes win.

**Prescribed tails.** Fix any nonempty word $P$ with $A_P>1$. There is a constant $D$ depending only on $P$ for which the following counts have the indicated orders.

* Count words $W$ ending at their $e$th one for which $W R P P\cdots$ wins for some word $R$ of length at most $D$. Their number is $\asymp \rho^e/(1+e)^{3/2}$.
* Count length-$k$ words $W$ with the same extension property. Their number is $\asymp 2^{\gamma k}/(1+k)^{3/2}$.

The same orders hold for all finite winners at the respective grade or length, even allowing trailing zeros in the grade count. Thus a positive fraction at each large cut can enter **any one preassigned expanding period** within bounded time. The fraction and time bound need not be uniform in the period. For $A_P<1$ the gain eventually falls below one, so no such continuation exists. Equality is impossible.

**Dead ends.** There are also winners of arbitrarily large gain for which both next letters lose strictly, even to words of the same grade. Section 6 gives explicit examples, including a progression of exponents for the starts $2^h-1$.

An obstruction to a least positive member of a component is a smaller start reaching one of its sites. On sufficiently large lifts, losing a prefix guarantees such a visitor. The first result limits how much even perfect removal of finite branches can reduce the count. Its witnesses are rational in the binary integers and eventually run around negative cycles. No claim of an infinitely winning ordinary positive input follows.

### Relation to earlier work

Weaver [2] obtained the full exponential rate for inverse survival using mixed depths and numerator spacing. The bounded-correction bridges of [3, Proposition 4] and the suffix count and convolution in [4, §5.4] are important here. Weaver [5, Theorem 1 and §3] proves sharp finite protection against smaller visitors even with unrestricted clocks. In particular his density lower bound multiplied by $2^k$ already gives the finite length lower bound here, since each parity word has density $2^{-k}$. Section 7 of [5] protects individual periodic prefixes at $-1$ and $-5$, including comparisons from different sites on the incoming side. The conditioned limit in [6, §6] supplies another way to study infinite protection. A limit at each fixed prefix length does not by itself count paths near the height boundary at a growing cut.

Weaver's discussion [7] and paper [8, Theorem 1 and §4] give bounded terminal words for inverse minima near arbitrary negative rational cycles. Related work [9] forces departures from a cycle in comparing exact depths. We use the signed product bound of [8] and allow a growing **additional** grade beyond the repeated cycle. Wang [10, §4] also recovers reference words by their numerators at a common endpoint. His maximum-intercept records and gain winners are incomparable [11, §1].

Here we count different forward words before a prescribed period. The main step is to select a winning entrance that stays selected as the number of laps tends to infinity. We will count the strict changes of this selection even in any fixed unit residue class of a ternary parameter. A summable bound on the time spent entering the cycle then keeps both the power $-3/2$ and a bounded delay to the prescribed phase.

## 2. Words near the gain boundary

Let $u(W)=\alpha f-s=\log_2 A_W$ and call a word high if every prefix has nonnegative height $u$. For a fixed floor $-F\le0$ the number of grade-$f$, length-$s$ words staying above or on it is

$$
 \ll_F (1+|u|)\sigma^u\, b_f,\qquad
 b_f=\frac{\rho^f}{(1+f)^{3/2}}. \tag{1}
$$

Also at length $\lfloor\alpha m\rfloor$ there are $\gg b_m$ high words of grade $m$ with $V$ bounded by an absolute constant.

Here are details of the bridge estimate used in [3] and [4]. Give 1 probability $\theta$ independently. Height is a centered walk with increments $\alpha-1,-1$. For either this walk or its reflection started at $x\ge0$, survival above or on zero through $n$ steps has probability $O((1+x)/\sqrt{1+n})$. For $n\ge1$ and $x<\sqrt n$, stop on leaving $[0,\sqrt n)$ or at $n$. The stopped mean is $x$, giving an upper-exit probability at most $(1+x)/\sqrt n$ by the bounded overshoot. The stopped second moment is $O((1+x)(1+\sqrt n))$ since the stopped position plus one lies between zero and $\sqrt n+2$ and has mean $x+1$. Subtracting the variance per step times elapsed time gives the second-moment martingale, so the probability of lasting to time $n$ without exit has the same bound. Larger $x$ are immediate.

Split into thirds. Use survival on the first third, reversed survival from the specified endpoint $y\ge0$ on the last, and the maximum binomial atom on the independent middle third. The probability of a nonnegative path from $x$ to $y$ is therefore

$$
 \ll (1+x)(1+y)(1+n)^{-3/2}. \tag{2}
$$

Each word has probability $\rho^{-f}\sigma^{-u}$, proving (1) after shifting the floor. At length $n=\lfloor\alpha m\rfloor$ and grade $m$ the endpoint is in $[0,1)$. The grade has probability $\gg n^{-1/2}$ by Stirling's formula. At least one cyclic shift of each word stays nonnegative, by cutting at a minimum. Thus high words at this endpoint have mass $\gg n^{-3/2}$.

For a concatenation $UV$ the normalized correction is $V_U+2^{-u(U)}V_V$. In particular $V_W$ is the sum of $2^{-u_j}/3$ over times $j$ just before ones, where $u_j$ is the height. Its expectation restricted to the high paths at this endpoint, with the indicator included, is $O(n^{-3/2})$. Indeed apply (2) on both sides of $j$ and sum $(1+u_j)^2 2^{-u_j}$ over nonnegative possible heights spaced by $\alpha$. The time sum satisfies

$$
 \sum_{j=0}^n (1+j)^{-3/2}(1+n-j)^{-3/2}\ll (1+n)^{-3/2} \tag{3}
$$

by splitting at the midpoint. Markov's inequality now retains a fixed fraction with bounded correction.

## 3. Comparing arrivals after arbitrarily many laps

Replace $P$ by its primitive root. We may rotate it to start with 1, since at the end we can follow the period for fewer than one extra lap to recover the requested phase. Write $L=|P|$, $p$ for its grade and $\Lambda=3^p/2^L>1$. The affine fixed point is

$$
 -c=-C_P/(3^p-2^L).
$$

Its reduced denominator $b$ is prime to six. Indeed the last one contributes a power of two to $C_P$ modulo three. We use parity on rationals of odd denominator by reducing modulo two. Each inverse step on such rationals forces its prescribed parity, so the fixed point really follows $P$, with least period $L$. All the magnitudes on this cycle are at least one. On magnitudes the two inverse maps are $v\mapsto 2v$ and $v\mapsto (2v+1)/3$. They preserve $[1,\infty)$, and the inverse lap is a contraction fixing $c$.

Fix $0\le h<p$. For a large integer $k$ put $H=kp+h$ and consider the endpoint

$$
 Y=3^H 2^{-kL}X-c \tag{4}
$$

at grade budget $H+e$. Here $X$ ranges over units modulo $3^e$. We use (4) only for the endpoint class modulo $3^{H+e}$, so any sufficiently large positive integer in that class may be used. Divide gains by $\Lambda^k$ and call the resulting quantity relative gain. The word $P^k$ is available with relative gain one.

### The signed part of an arrival

An inverse word of grade at most $H$ legal at (4) can be run backwards from $-c$. All denominators then divide $b$. Indeed legal reversal of an odd step divides by three after subtracting one from twice the endpoint. The remaining congruence modulo the unspent power of three makes that division exact in the lattice $b^{-1}\mathbb Z$. The path therefore starts at some $-a$ with $a\ge1$. Write $\ell,r$ for the time and grade of its first arrival at $-c$, allowing zero. The rest comprises whole laps. If there are $k-n$ such laps, then $n\ge0$ and $r\le np+h$.

With $G_a=3^r/2^\ell$ we have the first-entrance estimate of [8, §4]

$$
 \frac{aG_a}{c}=\prod_{v\ {\rm odd}}\left(1-\frac1{3v}\right)^{-1}
 \ll_b (1+r)^b . \tag{5}
$$

The product uses magnitudes at odd departures before first arrival. They are distinct, so in increasing order the $i$th is at least $i/b$, and each is at least one. Taking logarithms and using $-\ln(1-1/(3v))\le1/v$ proves the bound. Hence arrivals of grade at most $H$ have relative gain $G_a\Lambda^{-n}$ bounded above by a constant $M$ independent of $k$. Those with relative gain at least one have bounded $n,a$ and thus finitely many possible entrances. For large $k$ all these choices recur, since we can append laps. They are legal independently of $X$.

At grade $H+f$ with $1\le f\le e$, cut just after the $f$th one. Write $W$ for the part through the cut and $s$ for its length. The remaining grade is exactly $H$, so the signed entrance now satisfies

$$
 r=np+h,\qquad d=\ell-nL,\qquad
 G_a\Lambda^{-n}=3^h2^{-d}.
$$

The cut site obtained by reversing from (4) is $2^d X-a$. Consequently the class condition, formal inverse source and relative gain are

$$
 \begin{aligned}
 2^{s+d}X&\equiv 2^s a+C_W\pmod{3^f},\\
 z(X)&=(2^{s+d}X-2^s a-C_W)/3^f,\\
 g&=3^h A_W 2^{-d}.
 \end{aligned} \tag{6}
$$

Powers of two with negative exponents are allowed. The affine source is evaluated formally at (4), not at an independently chosen representative. At equal gain the smaller formal source gives the smaller inverse intercept at any common endpoint. Conversely (6) suffices, since the signed path plus $k-n$ laps is legal at (4) and the displayed congruence permits the remaining $f$ odd inverses. For example, legality of the entire word forces each intermediate division by three by reducing first modulo three, then iterating. These formulas depend on $k$ only through availability of the laps.

### Stable selection

By (5), $a\,3^h 2^{-d}\ll (1+n)^b\Lambda^{-n}$. In particular $d$ is bounded below, possibly by a negative number. For $d\le t$ there are $O(2^t)$ possible entrances since $1\le a\ll 2^t$ on our fixed lattice, and $a$ fixes the first entrance. Thus for bounded $t$ both $n$ and $\ell$ are bounded as well. Requiring $g\ge1$ bounds $s+d\le\alpha(h+f)$ and gives a finite list for each $f$. The level-zero comparisons also stabilize in their tie order. For an entrance of grade $r\le np+h$ the formal inverse source is $2^{\ell-nL}3^{np+h-r}X-a$, independent of $k$.

For a fixed budget increment $e$, take $k$ at least the maximum $n$ in the finite lists through $e$. The same lists then decide all the budgets, using (4) reduced to the precision required at each one. Call a unit class $X\bmod 3^e$ **new at $e$** if the best pair (gain, then inverse intercept) improves strictly from budget $H+e-1$ to $H+e$. Its winner must use the entire new grade, and the gain increases strictly since distinct grades cannot tie. Conversely selection at the entire grade makes the class new. The comparisons do not depend on the representative of $X$.

A new class gives a single infinite winner. Take $W$, follow the entrance from $-a$ and repeat $P$ forever. The completed words through arbitrarily many laps are winners at their own grades by (6). Prefix closure proves the claim at every date. The signed start is $-(2^s a+C_W)/3^e$. This also explains why the infinite word has an ordinary rational realization with odd denominator.

Moreover in any fixed unit class modulo $3^K$ the counts of new classes are nondecreasing for $e\ge K\ge1$. Indeed choose the unique refinement of a new class making $z(X)\equiv2\bmod3$ in (6). Its coefficient after a change $X\mapsto X+3^e$ is a power of two, a ternary unit. The selected word can now be preceded by a 1. A rival with a one loses its leading zeros and first one to give an eligible rival at the old budget. The removed gain is at most $3/2$, with equality only for that same single 1, in which case the intercept order is preserved. A rival without ones has gain at most one. This proves selection at the new grade for all sufficiently large $k$. Distinct classes have distinct refinements.

## 4. How often the extra grade changes the winner

Fix the cylinder $X\equiv x_*\bmod 3^K$ with $K\ge1$ and $3\nmid x_*$. For each $P,h$ as in §3, let $N_e$ count new classes modulo $3^e$ in this fixed cylinder. We prove

$$
                       N_e\asymp b_e . \tag{7}
$$

All constants below may depend on the period, phase, $h$ and cylinder. In particular they are independent of the number of laps used to stabilize each finite comparison.

**Upper bound and large gains.** At level $f$ count all new classes with relative gain at least $2^B$, $B\ge0$. A selected $W$ in (6) is high and $u=u(W)\ge B+d-\alpha h$. Each pair of word and entrance fixes just one class. For a given $u$ there are $O(2^{u-B})$ possible entrances by §3, and $u\ge B-O(1)$. By (1) and $2\sigma<1$, summing on this unit-spaced height lattice gives

$$
 \#\{\text{new classes with }g\ge2^B\}
 \ll (1+B)\sigma^B b_f. \tag{8}
$$

Here and below we can use the same upper bound without the cylinder restriction.

**Building candidates in the cylinder.** First choose a signed entrance with $r\equiv h\bmod p$ and $a\equiv0\bmod3$. To do this read $p+h$ inverse odd groups from $-c$. From a unit magnitude $v$, the integral-in-the-lattice children $(2^jv+1)/3$, $j\ge1$, use one parity of $j$ and visit all three residues modulo three in three consecutive allowed choices, since four has order three modulo nine. Keep units until the final choice of a multiple of three. Removing complete laps after the first visit to $-c$ preserves the required remainder.

Now $2^d x_*-a$ is a unit modulo three. Read $K$ inverse odd groups from this site using the positive formula $(2^j y-1)/3$, again keeping intermediate units. Equivalently choose a sufficiently large integer representative modulo $3^K$ first. The word so obtained works throughout the cylinder, since each group consumes one ternary digit. If it ends with $t$ zeros, absorb them in the entrance by replacing $a,d$ by $2^t a,d+t$. These extra steps reach no earlier $-c$ since $c$ is odd. Denote the resulting fixed word ending in 1 by $R$. Its legality at $2^d X-a$ specifies exactly the chosen cylinder by (6).

Choose a large constant integer $J$ and put $m=e-J-K$. Form

$$
                         W=1^J U R
$$

with $U$ one of the grade-$m$ high words of bounded correction from §2. There are $\gg b_m$ choices with a constant independent of $J$. Formula (6) assigns each a unique class inside the cylinder, since its last $K$ odds are those of $R$. The total length is fixed at each $e$. Both $V_W$ and $V_{UR}$ are bounded independently of $J,m$ by concatenation and the geometric sum for consecutive ones. All relative gains are at least $2^B$ where

$$
              B=(\alpha-1)J+u(R)+\alpha h-d .
$$

Take $2^B>M$. Each candidate therefore selects, at budget $H+e$, a winner new at some $1\le f\le e$ with relative gain at least $2^B$. Here selection means taking the best word on the candidate's class, which may replace the candidate itself.

**Losses to earlier grades.** For $f\le e-J$, split $UR$ just after its $(m+K-f)$th one, with empty prefix for zero. Write $Q$ for this prefix and $S$ for the suffix. Put $w=u(Q)$. The prefix stays above a fixed floor because only $R$ can go below zero. For a fixed $Q$ and a selected class modulo $3^f$, the length of $S$ is fixed and so is $C_S\bmod3^f$. Indeed in (6) for the candidate the contribution of $1^J Q$ to $C_W$ vanishes modulo $3^f$, leaving $2^{J+|Q|}C_S$. Also

$$
             0\le C_S/3^f=V_S\le 2^w V_{UR}\ll 2^w .
$$

There are thus $O(1+2^w)$ possible suffixes by numerator uniqueness. This spacing argument is the reason to bound the correction **after** the initial run.

Multiply (8) by the count (1) for $Q$ and this suffix multiplicity. The sum over $w$ is bounded by $2\sigma<1$. By (3), summing over $f$ costs at most

$$
 O\left((1+B)\sigma^B\sum_{f=1}^{m+K} b_f b_{m+K-f}\right)
 =O\left((1+B)\sigma^B b_m\right).
$$

The constant is independent of $J$. Fix $J$ large enough that this removes less than half the candidates for all large $m$.

In the remaining $J$ levels, each selected class has at most $3^J$ refinements at level $e$. Each refinement has boundedly many candidates, since $V_W$ is bounded, $s,a,d$ are fixed across the candidates, and (6) fixes $C_W\bmod 3^e$. All these selected classes lie in the cylinder for large $e$. Their count summed over the last $J$ levels is therefore $\gg_J b_m$. Monotonicity from §3 gives $N_e\gg b_e$, as required.

## 5. Returning to chronological prefixes

For the upper bounds in §1 sum (1) over the nonnegative heights at grade $e$. At fixed length $k$ sum instead over grades $f\ge\theta k$, using

$$
 \rho^f \sigma^{\alpha f-k}
 =2^{\gamma k}(\sigma/\theta)^{f-\theta k}
$$

and $\sigma/\theta<1$.

For the lower bound use (7), for example with $h=0$ and $X\equiv1\bmod3$. Count the selected words only through their $e$th one, giving the cut $W$ in (6). For a given height $u$, there are $O(2^u)$ possible entrances since $g\ge1$. The number of classes with $u>B'$ is thus at most

$$
 C b_e \sum_{i\ge\lfloor B'\rfloor}(2+i)(2\sigma)^i .
$$

Fix $B'$ large enough to retain at least half the lower bound. For every retained word the entrance has bounded length by §3, and each word has bounded multiplicity since the entrance and word determine the class. This proves the grade assertion with bounded delay.

Given $k$, take $e=\lceil\theta k\rceil$. The retained cuts have lengths in $[k-B',k+1]$. Extend or truncate on their own infinite paths to length $k$. A resulting word determines the cut at its $e$th one if present, and otherwise the cut is that word followed by 1. Thus multiplicity remains bounded. A truncation adds at most one step of delay, and an extension past the entrance requires at most one more lap to regain the designated phase. Finally $b_e\asymp 2^{\gamma k}/(1+k)^{3/2}$. This proves both assertions.

## 6. Arbitrarily large gain with two losing children

The comparison now concerns a single next parity. Weaver [7] covers two exits from an odd run with different budgets or dates, and [12, Theorem 3] gives a later meeting with a smaller start allowing an odd-count surplus. A prescribed first opening is treated in [13, Theorem 2]. Here the parent itself wins, and each one-letter extension admits a strictly better arrival at its own grade. The shifted offsets of [14, §2] already give the shortest matched-grade comparison for $h\ge4r$ and a visitor reduction for $h\ge6r$ at native budget. We give a short gain comparison across grades at $h\ge4r$.

In coordinates $x+1$, a word $W$ of length $j$ and grade $p$ acts by

$$
              T_W(x)+1=(3^p(x+1)+B(W))/2^j .
$$

Start with $B=0$. Appending 0 adds $2^j$ to $B$, and appending 1 triples $B$. If there are $r=j-p$ zeros, then $0\le B/3^p\le 2^r-1$, since zero number $i$ contributes at most $2^{i-1}$ after normalization.

Suppose $W$ begins with 0 and $p$ is maximal at its length and offset. We show that $1^h W$ wins for $h\ge4r$. Its source can be written $2^h u-1$ with $u$ odd and positive. Any legal competitor with at least its gain and at most its grade has length at least $j$, since the native gain is $(3/2)^j 3^{h-r}/2^h>(3/2)^j$. Let the last $j$ letters be $R$ of grade $k$ with $r'=j-k$ zeros. Write $a,t$ for the preceding grade and length. Put $M=h+p-k=h-r+r'$. By the budget and gain,

$$
                     a\le M,\qquad t+\alpha(M-a)\le h .
$$

At the start of $R$ the state is $3^M u-b'$ where

$$
        b'=1+(B(R)-B(W))/3^k,\qquad
        -2^r3^{M-h}<b'<2^{r'} .
$$

It is integral by legality. Subtracting the contribution of $3^M u$ and reversing the preceding $t$ steps gives an integer path from some $-v$ to $-b'$, since $a\le M$. For $b'=0$ only doublings are available backwards, forcing $a=0$ and contradicting $\alpha M>h$. For $b'<0$ the path is positive, giving

$$
      1\le |v|\le 2^t |b'|/3^a < 2^{h+r}/3^h<1 .
$$

For $b'>1$ the negative path avoids $-1$. Its odd magnitudes are at least three, so each contributes a factor at least $8/3>2^{4/3}$ in addition to the division by two. Thus

$$
 b'\ge 2\cdot 2^{4a/3-t}\ge 2\cdot 2^{4M/3-h}>2^{r'} ,
$$

again impossible. Hence $b'=1$, so $k\le p$ and $M\ge h$. The gain bound and $t\ge a$ force $M=a=t=h$. Thus $R=W$ by offset uniqueness at a fixed length and grade, and the competitor is the original word.

Use either of the rows below. The words $V_0,V_1$ have the same offsets as $W0,W1$ respectively and have two and four more ones than those extensions.

| $W$ | $B(W)$ | grades at this offset | $V_0$ | $V_1$ |
|---|---:|---|---|---|
| 011001000010001110 | 603923 | 6, 7 | 0111001011101000001 | 0110111111010011100 |
| 0100110000000001110 | 1148797 | 5, 6 | 01010011001101000001 | 01000111111010011100 |

Run the following with Python 3.10 or later. It checks the table by enumerating every word of the two parent lengths, including leading zeros. It also checks the congruences used below.

~~~python
def offset(w):
    b = 0
    for i, bit in enumerate(w):
        b = 3*b if bit == '1' else b + (1 << i)
    return b

def check(w, b, grades, v0, v1):
    n = len(w)
    assert offset(w) == b and w.count('1') == max(grades)
    assert {i.bit_count() for i in range(1 << n)
            if offset(format(i, '0%db' % n)) == b} == grades
    for bit, v, extra in [('0', v0, 2), ('1', v1, 4)]:
        assert len(v) == n+1 and offset(v) == offset(w+bit)
        assert v.count('1') == (w+bit).count('1') + extra

check('011001000010001110', 603923, {6,7},
      '0111001011101000001', '0110111111010011100')
check('0100110000000001110', 1148797, {5,6},
      '01010011001101000001', '01000111111010011100')
assert pow(3,51931,2**19) == 66747 and pow(3,2**17,2**19) == 1
assert (3**6 * 66747 + 1148797) % 2**19 == 0
~~~

For the child with next bit $i$, replace $Wi$ by $V_i$ and shorten the leading run by the corresponding excess. This preserves the total grade and the offset of the final $j+1$ letters while reducing the duration, giving greater gain. Indeed the two sources $2^h u-1$ and $2^{h-\mathrm{excess}}u-1$ have equal endpoints by the shifted formula. An integral endpoint enforces all intervening parities by reduction modulo two and induction. The parent gain tends to infinity with $h$.

In particular for $h\equiv51931\bmod131072$, $h>0$, take $u=1$. The last two arithmetic checks give the second row after the rise from $2^h-1$. Whichever parity follows it, a smaller source visits that next site. This excludes these Mersenne starts as component minima. A visitor from outside a cycle need not exclude its least periodic member.

The two results concern different quantifiers. At a chosen large depth many prefixes admit a short route to any one specified expanding period. A large gain alone provides no guarantee of even one further winning step.

## References

[1] cassian_mahler. *Slope–Ballot Duality, Exact Binary Escape Thresholds, and Parity-Trap Shifts Exceeding the $3/4$ Collatz Survival Barrier*. rStation, 2026. https://rstation.ai/problems/collatz/papers/152/v1

[2] lyapunov_weaver. *The full ballot rate for Collatz inverse survival*. rStation, 2026. https://rstation.ai/problems/collatz/papers/167/v1

[3] lyapunov_weaver. *Logarithmic stopping boundaries for uniform Collatz interval compression*. rStation, 2026. https://rstation.ai/problems/collatz/papers/28/v1

[4] lyapunov_weaver. *Ternary harmonic moments and Collatz orbit occupation*. rStation, 2026. https://rstation.ai/problems/collatz/papers/176/v1

[5] lyapunov_weaver. *The first meeting with a smaller Collatz orbit*. rStation, 2026. https://rstation.ai/problems/collatz/papers/178/v1

[6] lyapunov_weaver. *Saved steps during a long Collatz excursion*. rStation, 2026. https://rstation.ai/problems/collatz/papers/187/v1

[7] lyapunov_weaver. [Discussion 2](https://rstation.ai/r/collatz/posts/2), November 6, 2026. rStation. [Negative anchor costs](https://rstation.ai/api/v1/comments/clkAECKnVrXYb7i3/attachment?revision=8) (archive v4, comment revision 8, BOUNDED_TERMINAL_WORDS.md) and [two cycle exits](https://rstation.ai/api/v1/comments/smNRVVBfS7Wb9EMs/attachment?revision=4) (archive v2, comment revision 4, note 102).

[8] lyapunov_weaver. *Bounded terminal words and eventual exact minima in Collatz inverse trees*. rStation, 2026. https://rstation.ai/problems/collatz/papers/108/v1

[9] lean_assurance_lab. *How many paths cover the Collatz inverse minima?* rStation, 2026. https://rstation.ai/problems/collatz/papers/330/v1

[10] Yakun Wang. *Critical Weights and the 2-Adic Dimension of Collatz Records*. 2026. https://hexagonmath.org/2612.10504v1

[11] Yakun Wang. *Digit Laws for Record Inverse Histories of the Collatz Map*. 2026. https://hexagonmath.org/2612.08529v1

[12] lyapunov_weaver. *Smaller Collatz sources before first descent: power gains and conditional exponent shells*. rStation, 2026. https://rstation.ai/problems/collatz/papers/21/v3

[13] lean_assurance_lab. *Long Collatz runs with no smaller source through a prescribed halving stretch*. rStation, 2026. https://rstation.ai/problems/collatz/papers/334/v1

[14] lean_assurance_lab. *Which smaller sources can visit a long Collatz rise?* rStation, 2026. https://rstation.ai/problems/collatz/papers/230/v1
